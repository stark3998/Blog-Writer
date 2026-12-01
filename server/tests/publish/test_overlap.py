"""Overlap with the live articles before a first publish (``blogwriter.publish.overlap``): the
words compared, what counts as live, the comparison (also through the words a reservation of a
first publish under way keeps), its calibration on the 22 live articles of 2026-11-30
(``data/overlap-live.json``), gate 4's findings and the owner's override."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import pytest

from blogwriter.db import MemoryStore
from blogwriter.domain.articles import (
    Article,
    ArticleMeta,
    GateName,
    GateOverride,
    GateReport,
    GateResult,
    GateVerdict,
    PublishState,
)
from blogwriter.domain.common import FINDING_REF_PATTERN, Finding
from blogwriter.domain.testing import SAMPLE_NOW, sample_document
from blogwriter.publish.overlap import (
    FINDING_CODE,
    MAX_OVERLAPS,
    OVERLAP_THRESHOLD,
    Compared,
    LiveArticle,
    Terms,
    acknowledged_overlaps,
    article_headings,
    compare,
    find_overlaps,
    live_articles,
    overlap_findings,
    overlap_ref,
    own_slugs,
    read_live_articles,
    words,
)

DATA = Path(__file__).parent / "data" / "overlap-live.json"
DEFENDER = "local-ai-agent-enforcement-with-defender-for-endpoint"
INTUNE = "intune-mxc-defender-runtime-protection-before-go-live"
KNOWN_OVERLAPS = {
    frozenset({DEFENDER, INTUNE}),
    frozenset(
        {
            "foundry-hosted-agent-egress-and-tool-permissions",
            "foundry-hosted-agent-egress-is-not-mcp-authorization",
        }
    ),
    frozenset(
        {
            "entra-agent-users-and-per-tool-access-controls",
            "tool-access-and-identity-cutoffs-for-unattended-mcp-agents",
        }
    ),
}
"""The overlaps the owner found among the live articles."""
SAME_FEATURE = {
    frozenset(
        {
            "proving-purview-network-dlp-on-entra-global-secure-access",
            "scoping-agent-egress-with-entra-global-secure-access",
        }
    )
}
"""The one other pair that trips: two articles on agent traffic through Entra Global Secure
Access."""


def calibration_articles() -> list[LiveArticle]:
    data: dict[str, Any] = json.loads(DATA.read_text(encoding="utf-8"))
    return [
        LiveArticle(slug=item["slug"], title=item["title"], headings=tuple(item["h2"]))
        for item in data["articles"]
    ]


def overlapping_pairs(threshold: float) -> dict[frozenset[str], float]:
    """Every pair of calibration articles at or above ``threshold`` (each article compared with
    the 21 others, as a first publish would be), with its similarity."""
    articles = calibration_articles()
    found: dict[frozenset[str], float] = {}
    for item in articles:
        others = [other for other in articles if other.slug != item.slug]
        for overlap in find_overlaps(
            item.title, item.slug, item.headings, others, threshold=threshold
        ):
            found[frozenset({item.slug, overlap.slug})] = overlap.similarity
    return found


def article(markdown: str = "", **fields: object) -> Article:
    values: dict[str, object] = {
        "status": "in_review",
        "meta": ArticleMeta(title="Scope every tool call", slug="scope-every-tool-call"),
        "markdown": markdown,
        "version": 1,
    }
    values.update(fields)
    return sample_document(Article, **values)


def body(headings: list[str] | tuple[str, ...]) -> str:
    return "\n\n".join(f"## {heading}\n\nText." for heading in headings) + "\n"


# --------------------------------------------------------------------------------------------
# Words and headings
# --------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (
            "Prove Defender blocks the prompt injection before go-live",
            ["defender", "block", "prompt", "inject"],
        ),
        ("Blocking, blocked and blocks", ["block", "block", "block"]),
        ("Scoped policies for identities", ["scop", "policy", "identity"]),
        ("Monday checklist: how to test what", []),  # formula words only
        ("Community perspectives and References", []),
        ("Entra Agent ID: enforce per-tool access", ["entra", "agent", "id", "tool", "access"]),
    ],
)
def test_words_drop_stopwords_and_formula_words_and_meet_across_inflections(
    text: str, expected: list[str]
) -> None:
    assert words(text) == expected


def test_the_headings_are_the_body_h2s_as_the_toc_writes_them() -> None:
    markdown = (
        "Intro.[^src-a]\n"
        "\n"
        "## A **bold** [link](https://x.test/page) and `code`\n"
        "\n"
        "### A subsection\n"
        "\n"
        "Second heading\n"
        "--------------\n"
        "\n"
        "```\n"
        "## Not a heading in code\n"
        "```\n"
        "\n"
        "[^src-a]: Source. [example](https://example.test)\n"
    )
    assert article_headings(markdown) == ["A bold link and code", "Second heading"]


# --------------------------------------------------------------------------------------------
# What is live
# --------------------------------------------------------------------------------------------


def test_only_published_and_legacy_documents_are_live() -> None:
    toc = [
        {"id": "first", "text": "First", "level": 2},
        {"id": "deeper", "text": "Deeper", "level": 3},
        {"id": "second", "text": "Second", "level": 2},
    ]
    docs: list[dict[str, Any]] = [
        {
            "id": "live",
            "slug": "live",
            "schemaVersion": 2,
            "status": "published",
            "title": "Live",
            "toc": toc,
        },
        {
            "id": "moved",
            "slug": "moved",
            "schemaVersion": 2,
            "status": "redirect",
            "redirectTo": "live",
        },
        {"id": "gone", "slug": "gone", "schemaVersion": 2, "status": "unpublished"},
        {"id": "legacy", "slug": "legacy", "title": "From v1"},  # no schemaVersion: still rendered
        {"id": "mine", "slug": "mine", "schemaVersion": 2, "status": "published", "title": "Mine"},
        {"id": "no-title", "schemaVersion": 2, "status": "published", "toc": "broken"},
    ]
    assert live_articles(docs, exclude={"mine"}) == [
        LiveArticle(slug="live", title="Live", headings=("First", "Second")),
        LiveArticle(slug="legacy", title="From v1"),
        LiveArticle(slug="no-title", title=""),
    ]


async def test_the_live_articles_are_read_from_published_blogs() -> None:
    store = MemoryStore()
    await store.create(
        "published-blogs",
        {
            "id": "live",
            "slug": "live",
            "schemaVersion": 2,
            "status": "published",
            "title": "Live",
            "htmlContent": "<p>Never read.</p>",
            "toc": [{"id": "first", "text": "First", "level": 2}],
        },
    )
    await store.create(
        "published-blogs",
        {
            "id": "old",
            "slug": "old",
            "schemaVersion": 2,
            "status": "redirect",
            "redirectTo": "live",
        },
    )
    await store.create(
        "published-blogs-staging", {"id": "draft", "slug": "draft", "title": "Draft"}
    )
    assert await read_live_articles(store, exclude={"old"}) == [
        LiveArticle(slug="live", title="Live", headings=("First",))
    ]


def test_an_article_s_own_slugs_are_never_compared() -> None:
    published = article(
        meta=ArticleMeta(title="T", slug="new-slug"),
        publish=PublishState(slug="old-slug", previous_slugs=["oldest-slug"]),
    )
    assert own_slugs(published) == {"new-slug", "old-slug", "oldest-slug"}


# --------------------------------------------------------------------------------------------
# The comparison
# --------------------------------------------------------------------------------------------


def test_an_article_overlaps_a_near_copy_and_not_an_unrelated_article() -> None:
    headings = ("Why scope per call", "The gateway issues one token per tool call")
    copy = LiveArticle("scoped-tool-calls", "Scope every tool call, not every agent", headings)
    unrelated = LiveArticle(
        "entra-backup-premium", "Entra Backup Premium for deleted users", ("Restore a user",)
    )
    found = find_overlaps(
        "Scope every tool call", "scope-every-tool-call", headings, [copy, unrelated]
    )
    assert [(item.slug, item.title) for item in found] == [
        ("scoped-tool-calls", "Scope every tool call, not every agent")
    ]
    assert found[0].similarity > 0.8
    assert find_overlaps("Scope every tool call", "scope-every-tool-call", headings, []) == []


def test_the_most_similar_come_first_and_at_most_ten() -> None:
    headings = ("Why scope per call", "The gateway issues one token per tool call")
    live = [
        LiveArticle(f"copy-{index:02d}", "Scope every tool call", headings[: 1 + index % 2])
        for index in range(MAX_OVERLAPS + 3)
    ]
    found = find_overlaps("Scope every tool call", "scope-every-tool-call", headings, live)
    assert len(found) == MAX_OVERLAPS == 10
    assert [item.similarity for item in found] == sorted(
        (item.similarity for item in found), reverse=True
    )
    assert found[0].slug == "copy-01"  # the full copies first, ties by slug


def test_the_calibration_trips_the_known_overlaps_and_spares_the_rest() -> None:
    tripped = overlapping_pairs(OVERLAP_THRESHOLD)
    assert tripped.keys() >= KNOWN_OVERLAPS
    assert tripped.keys() - KNOWN_OVERLAPS == SAME_FEATURE  # 4 of the 231 pairs
    near = overlapping_pairs(0.0)  # each article's 10 nearest
    assert min(near[pair] for pair in KNOWN_OVERLAPS) >= OVERLAP_THRESHOLD + 0.02
    spared = [score for pair, score in near.items() if pair not in tripped]
    assert max(spared) <= OVERLAP_THRESHOLD - 0.015


def test_an_article_is_compared_through_its_markdown_headings() -> None:
    articles = {item.slug: item for item in calibration_articles()}
    defender = articles[DEFENDER]
    draft = article(
        body(defender.headings),
        meta=ArticleMeta(title=defender.title, slug=defender.slug),
    )
    live = [item for slug, item in articles.items() if slug != DEFENDER]
    findings = overlap_findings(draft, live)
    assert [finding.ref for finding in findings] == [INTUNE]


# --------------------------------------------------------------------------------------------
# Gate 4 and the owner's override
# --------------------------------------------------------------------------------------------


def test_gate_4_names_each_live_article_an_article_overlaps() -> None:
    headings = ["Why scope per call", "The gateway issues one token per tool call"]
    draft = article(body(headings))
    live = [
        LiveArticle("scoped-tool-calls", "Scope every tool call, not every agent", tuple(headings))
    ]
    (finding,) = overlap_findings(draft, live)
    assert (finding.code, finding.severity, finding.overridable, finding.ref) == (
        FINDING_CODE,
        "block",
        True,
        "scoped-tool-calls",
    )
    assert '"Scope every tool call, not every agent" (/blog/scoped-tool-calls)' in finding.message
    assert f"limit {OVERLAP_THRESHOLD:.2f}" in finding.message
    published = draft.model_copy(update={"publish": PublishState(published_at=SAMPLE_NOW)})
    assert overlap_findings(published, live) == []  # a republish or a correction
    assert overlap_findings(draft.model_copy(update={"purpose": "eval"}), live) == []


def test_a_legacy_id_that_cannot_be_a_ref_gets_a_stand_in_an_override_covers() -> None:
    """A ref is printable ASCII without quotes (``FINDING_REF_PATTERN``): a legacy id that is
    not gets a stable stand-in, so the owner's override of gate 4 still covers its overlap and
    the publish check does not hold it forever."""
    headings = ["Why scope per call", "The gateway issues one token per tool call"]
    legacy = LiveArticle('Scope "every" call', "Scope every tool call", tuple(headings))
    (finding,) = overlap_findings(article(body(headings)), [legacy])
    assert finding.ref == overlap_ref('Scope "every" call')
    assert finding.ref is not None
    assert re.fullmatch(FINDING_REF_PATTERN, finding.ref)
    assert finding.ref.startswith("slug-sha256-")
    assert overlap_ref('Scope "every" call') == finding.ref  # stable
    assert overlap_ref("Scope every call") != finding.ref
    assert overlap_ref("scoped-tool-calls") == "scoped-tool-calls"
    assert '/blog/Scope "every" call' in finding.message
    overridden = GateResult(
        gate=GateName.ORIGINALITY,
        verdict=GateVerdict.FAIL,
        findings=[finding],
        ran_at=SAMPLE_NOW,
        override=GateOverride(reason="Another angle.", at=SAMPLE_NOW),
    )
    assert acknowledged_overlaps(_report(overridden)) == {overlap_ref(legacy.slug)}


def test_a_first_publish_under_way_compares_through_the_words_it_keeps() -> None:
    """A reservation keeps the words of the title, slug and H2 headings (sorted lists), never
    the text: comparing through them gives what comparing the live document would."""
    articles = {item.slug: item for item in calibration_articles()}
    defender = articles[DEFENDER]
    intune = articles[INTUNE]
    terms = Terms.of(intune.title, intune.slug, intune.headings)
    kept = Compared(
        intune.slug, "", Terms(frozenset(sorted(terms.title)), frozenset(terms.headings))
    )
    others = [item.compared() for slug, item in articles.items() if slug not in (DEFENDER, INTUNE)]
    own = Terms.of(defender.title, defender.slug, defender.headings)
    as_live = compare(own, [*others, intune.compared()])
    under_way = compare(own, [*others, kept])
    assert [item.slug for item in under_way] == [item.slug for item in as_live] == [INTUNE]
    assert under_way[0].similarity == pytest.approx(as_live[0].similarity)
    assert under_way[0].title == ""


def _report(originality: GateResult) -> GateReport:
    results = [
        originality
        if gate is GateName.ORIGINALITY
        else GateResult(gate=gate, verdict=GateVerdict.PASS, ran_at=SAMPLE_NOW)
        for gate in GateName
    ]
    return GateReport(content_sha256="0" * 64, version=1, ran_at=SAMPLE_NOW, results=results)


def test_the_publish_check_lets_through_only_the_overlaps_the_owner_overrode() -> None:
    finding = Finding(
        code=FINDING_CODE,
        severity="block",
        message="Overlaps.",
        ref="scoped-tool-calls",
        overridable=True,
    )
    other = Finding(code="slop-over-threshold", severity="block", message="Slop.", overridable=True)
    failed = GateResult(
        gate=GateName.ORIGINALITY,
        verdict=GateVerdict.FAIL,
        findings=[finding, other],
        ran_at=SAMPLE_NOW,
    )
    assert acknowledged_overlaps(None) == frozenset()
    assert acknowledged_overlaps(_report(failed)) == frozenset()
    overridden = failed.model_copy(
        update={"override": GateOverride(reason="Another angle.", at=SAMPLE_NOW)}
    )
    assert acknowledged_overlaps(_report(overridden)) == {"scoped-tool-calls"}
