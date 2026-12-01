"""The deterministic step and the live editor lint."""

from __future__ import annotations

from typing import Any

import pytest

from blogwriter.domain.articles import GateName, GateVerdict, OwnerSignalRef, PublishState
from blogwriter.domain.base import parse_iso
from blogwriter.domain.settings import PillarSettings, StandardsCatalog
from blogwriter.domain.testing import SAMPLE_NOW, FakeSlopChecker, make_services
from blogwriter.gates import SlopDetectors, lint_text
from blogwriter.gates.deterministic import deterministic_checks
from blogwriter.gates.inputs import load_inputs
from blogwriter.gates.results import finalize
from blogwriter.gates.settings import gates_settings
from blogwriter.gates.testing import (
    BLOCKED_TERM,
    SAMPLE_BODY,
    SAMPLE_META,
    gate_world,
    sample_brief,
    stored_article,
)
from blogwriter.jobs.testing import FakeClock
from blogwriter.publish.document import redirect_stub, tombstone
from blogwriter.publish.testing import live_doc, seed_published

PILLARS = PillarSettings.default(SAMPLE_NOW)
CATALOG = StandardsCatalog.default(SAMPLE_NOW)
SITE = "owner-site.example"
LINKED_BODY = SAMPLE_BODY.replace(
    "## What I would change",
    f"I wrote up [how the attribute diff worked](https://{SITE}/blog/attribute-diff) and "
    "[what the pilot group taught me](/blog/pilot-group).\n\n## What I would change",
)


def test_lint_text_on_a_clean_article_is_quiet() -> None:
    findings = lint_text(
        SAMPLE_META,
        SAMPLE_BODY,
        brief=sample_brief(),
        catalog=CATALOG,
        pillars=PILLARS,
        slop=SlopDetectors(),
    )
    assert findings == []


def test_lint_text_reports_each_gate_family_sorted_by_position() -> None:
    body = (
        "Security isn't a tool, it's a mindset. OWASP LLM11 covers it.[^src-ghost]\n\n"
        "See [the guide](https://random.example.net/x?utm_source=feed).\n\n"
        "[^src-ghost]: Somebody. *Something*.\n"
    )
    findings = lint_text(
        SAMPLE_META,
        body,
        brief=sample_brief(),
        catalog=CATALOG,
        pillars=PILLARS,
        slop=SlopDetectors(),
    )
    codes = [finding.code for finding in findings]
    for code in (
        "isnt-x-its-y",
        "standard-id-unknown",
        "citation-not-in-brief",
        "citation-unknown-source",
        "outbound-domain",
        "tracking-parameter",
    ):
        assert code in codes, code
    starts = [finding.start if finding.start is not None else -1 for finding in findings]
    assert starts == sorted(starts)


def test_the_live_lint_warns_about_the_search_metadata() -> None:
    missing = SAMPLE_META.model_copy(update={"seo_title": None, "seo_description": None})
    findings = lint_text(
        missing,
        SAMPLE_BODY,
        brief=sample_brief(),
        catalog=CATALOG,
        pillars=PILLARS,
        slop=SlopDetectors(),
    )
    assert [(f.code, f.severity, f.start) for f in findings] == [
        ("seo-description-missing", "warn", None),
        ("seo-title-missing", "warn", None),
    ]
    long = SAMPLE_META.model_copy(update={"seo_title": "t" * 61})
    codes = [
        f.code
        for f in lint_text(
            long,
            SAMPLE_BODY,
            brief=sample_brief(),
            catalog=CATALOG,
            pillars=PILLARS,
            slop=SlopDetectors(),
        )
    ]
    assert codes == ["seo-title-long"]


def test_lint_text_without_a_brief_does_not_judge_sources() -> None:
    body = "A claim.[^src-ghost]\n\n[^src-ghost]: Somebody. *Something*.\n"
    findings = lint_text(
        SAMPLE_META, body, brief=None, catalog=CATALOG, pillars=PILLARS, slop=FakeSlopChecker()
    )
    codes = [finding.code for finding in findings]
    assert "citation-unknown-source" not in codes
    assert "citation-not-in-brief" not in codes


async def test_the_deterministic_step_fills_six_gates_and_flags_the_blocklist() -> None:
    w = await gate_world()
    inputs = await load_inputs(w.services.store, w.article, now=SAMPLE_NOW, site=True)
    clean = deterministic_checks(
        w.article,
        inputs,
        slop=SlopDetectors(),
        site_host=None,
        content_sha256=w.article.compute_sha256(),
        now=FakeClock().now(),
    )
    assert set(clean.drafts) == set(GateName) - {GateName.RUBRIC}
    assert not clean.blocklist_hit
    assert all(not draft.findings for draft in clean.drafts.values())
    assert clean.measure.words > 100
    leaked = stored_article(
        markdown=SAMPLE_BODY.replace("Last March", f"Last March, at {BLOCKED_TERM},"),
        owner_signals=[OwnerSignalRef(kind="story", id=w.story.id)],
    )
    hit = deterministic_checks(
        leaked,
        inputs,
        slop=SlopDetectors(),
        site_host=None,
        content_sha256=leaked.compute_sha256(),
        now=FakeClock().now(),
    )
    assert hit.blocklist_hit
    assert [f.code for f in hit.drafts[GateName.CONFIDENTIALITY].findings] == ["blocklisted-term"]
    unsearchable = w.article.model_copy(
        update={"meta": w.article.meta.model_copy(update={"seo_description": "Too short."})}
    )
    warned = deterministic_checks(
        unsearchable,
        inputs,
        slop=SlopDetectors(),
        site_host=None,
        content_sha256=unsearchable.compute_sha256(),
        now=FakeClock().now(),
    )
    lint = warned.drafts[GateName.LINT]
    assert [(f.code, f.severity) for f in lint.findings] == [("seo-description-length", "warn")]
    assert not lint.blocked  # a warning: gate 5 passes with warnings


def _published(slug: str, **fields: Any) -> dict[str, Any]:
    return {"id": slug, "slug": slug, "schemaVersion": 2, **fields}


async def test_before_a_first_publish_gate_4_names_the_live_articles_it_overlaps() -> None:
    w = await gate_world()
    store = w.services.store
    toc = [
        {"id": "what-broke-first", "text": "What broke first", "level": 2},
        {"id": "what-i-would-change", "text": "What I would change", "level": 2},
    ]
    same = "Moving 2,000 apps from Okta to Entra ID"
    await store.create(
        "published-blogs", _published("okta-lessons", status="published", title=same, toc=toc)
    )
    await store.create(
        "published-blogs", _published("okta-moved", status="redirect", redirectTo="okta-lessons")
    )
    await store.create("published-blogs", _published("okta-gone", status="unpublished"))
    await store.create(
        "published-blogs", _published("okta-to-entra", status="published", title=same)
    )
    await store.create(
        "published-blogs", _published("passkeys", status="published", title="Passkeys for admins")
    )
    inputs = await load_inputs(store, w.article, now=SAMPLE_NOW, site=True)
    assert {item.slug for item in inputs.live_articles} == {"okta-lessons", "passkeys"}
    checks = deterministic_checks(
        w.article,
        inputs,
        slop=SlopDetectors(),
        site_host=None,
        content_sha256=w.article.compute_sha256(),
        now=FakeClock().now(),
    )
    draft = checks.drafts[GateName.ORIGINALITY]
    assert [(f.code, f.severity, f.overridable, f.ref) for f in draft.findings] == [
        ("overlap-live-article", "block", True, "okta-lessons")
    ]
    result = finalize(draft, ran_at=SAMPLE_NOW)
    assert (result.verdict, result.overridable) == (GateVerdict.FAIL, True)
    others = {gate: d for gate, d in checks.drafts.items() if gate is not GateName.ORIGINALITY}
    assert all(not d.findings for d in others.values())

    published = w.article.model_copy(
        update={"publish": PublishState(slug="okta-to-entra", published_at=SAMPLE_NOW)}
    )
    assert (await load_inputs(store, published, now=SAMPLE_NOW, site=True)).live_articles == ()
    evaluation = w.article.model_copy(update={"purpose": "eval"})
    assert (await load_inputs(store, evaluation, now=SAMPLE_NOW, site=True)).live_articles == ()
    # The model steps never read the site's documents.
    model_step = await load_inputs(store, w.article, now=SAMPLE_NOW)
    assert (model_step.live_articles, model_step.live_slugs) == ((), None)


async def test_gates_5_and_7_judge_links_to_the_sites_articles_against_the_live_ones() -> None:
    w = await gate_world()
    moment = parse_iso(SAMPLE_NOW)
    await seed_published(
        w.services.store,
        live_doc("attribute-diff", pillar="identity"),
        live_doc("next-week", published_at="2026-12-01T09:00:00Z"),  # scheduled, not live yet
        redirect_stub("pilot-group", "attribute-diff", now=moment),
        tombstone("withdrawn", now=moment),
    )
    inputs = await load_inputs(w.services.store, w.article, now=SAMPLE_NOW, site=True)
    assert inputs.live_slugs == frozenset({"attribute-diff"})
    article = stored_article(
        markdown=LINKED_BODY, owner_signals=[OwnerSignalRef(kind="story", id=w.story.id)]
    )
    checks = deterministic_checks(
        article,
        inputs,
        slop=SlopDetectors(),
        site_host=SITE,
        content_sha256=article.compute_sha256(),
        now=FakeClock().now(),
    )
    assert [f.code for f in checks.drafts[GateName.LINT].findings] == ["link-not-live"]
    (outbound,) = checks.drafts[GateName.OUTBOUND].findings
    assert (outbound.code, outbound.ref) == ("outbound-not-live", "/blog/pilot-group")
    fixed = stored_article(
        markdown=LINKED_BODY.replace(
            "/blog/pilot-group", f"https://www.{SITE}/blog/attribute-diff"
        ),
        owner_signals=[OwnerSignalRef(kind="story", id=w.story.id)],
    )
    clean = deterministic_checks(
        fixed,
        inputs,
        slop=SlopDetectors(),
        site_host=SITE,
        content_sha256=fixed.compute_sha256(),
        now=FakeClock().now(),
    )
    assert clean.drafts[GateName.LINT].findings == []
    assert clean.drafts[GateName.OUTBOUND].findings == []


def test_lint_text_judges_links_to_the_sites_articles_when_given_the_live_ones(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("BW_GATES_SITE_ORIGIN", f"https://{SITE}")
    gates_settings.cache_clear()

    def codes(live: set[str] | None) -> list[str]:
        findings = lint_text(
            SAMPLE_META,
            LINKED_BODY,
            brief=sample_brief(),
            catalog=CATALOG,
            pillars=PILLARS,
            slop=SlopDetectors(),
            live_slugs=live,
        )
        return [finding.code for finding in findings]

    assert codes({"attribute-diff", "pilot-group"}) == []
    assert codes({"attribute-diff"}) == ["link-not-live", "outbound-not-live"]
    assert codes(None) == []


async def test_inputs_skip_unreadable_owner_material() -> None:
    services = make_services()
    article = stored_article(
        owner_signals=[OwnerSignalRef(kind="story", id="story-missing")], brief_id="brief-missing"
    )
    inputs = await load_inputs(services.store, article, now=SAMPLE_NOW)
    assert inputs.stories == ()
    assert inputs.brief is None
    assert inputs.citation_ids == frozenset()
    assert inputs.catalog.families["owasp_llm"]  # the seeds, even before the first refresh
