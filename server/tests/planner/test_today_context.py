"""Today items say what they are about, so the owner can tell them apart without opening them.

Posts carry their hook, pillar, format, lane and slot, and a draft its approval readiness (when
the wiring passes the posts package's check) with a link to the step it needs. Articles carry
their title, pillar, format, words, status, since when and their gates on the current text;
interviews the piece they belong to and their open questions; proposed plans their posts and
flagship. Without the check, drafts carry no readiness and link to the post as before.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from datetime import UTC, datetime
from typing import Any, Literal, cast

import httpx
import pytest

from blogwriter.core.testing import asgi_client
from blogwriter.domain.articles import (
    GATE_ORDER,
    Article,
    ArticleMeta,
    GateName,
    GateReport,
    GateResult,
    GateVerdict,
)
from blogwriter.domain.common import Finding
from blogwriter.domain.docstore import create_doc
from blogwriter.domain.planner import FlagshipPlan
from blogwriter.domain.posts import CheckState, Post, Slot
from blogwriter.domain.settings import CadenceSettings
from blogwriter.domain.states import ArticleStatus, InterviewStatus, PostStatus
from blogwriter.domain.stories import Interview
from blogwriter.domain.testing import SAMPLE_NOW, FakeServices, make_app, sample_document
from blogwriter.linkedin.posts import approval_readiness
from blogwriter.linkedin.posts.checks import claims_content_sha256, lint_content_sha256
from blogwriter.linkedin.posts.serialize import serialize
from blogwriter.planner import get_router, reminders_for_go_live
from blogwriter.planner.slots import slot_at
from blogwriter.planner.testing import planned_slot, save_plan, seed_policy

from .conftest import SETTINGS

CADENCE = CadenceSettings.default(SAMPLE_NOW)
TAGS = ["AISecurity"]
HOOK = (
    "So I started at the gateway: every call an agent makes passes through it, so that is "
    "where an honest inventory of what our agents actually do had to begin."
)
SENTENCE = "Nobody owned the off switch."
BODY = f"{HOOK}\n\nWe logged each call for a week.\n\n{SENTENCE}"
CUT_HOOK = (
    "So I started at the gateway: every call an agent makes passes through it, so that is "
    "where an honest inventory of what our agents actually…"
)
"""The hook cut at the last word boundary within 140 characters."""
FRIDAY = slot_at(CADENCE, "2026-11-27", "10:00")
EARLY = slot_at(CADENCE, "2026-11-26", "06:00")
"""Thursday 06:00 in New York: an hour before the clock (07:00), so passed."""

type Claims = Literal["passed", "confirm", "none"]


@pytest.fixture
async def wired(services: FakeServices) -> AsyncIterator[httpx.AsyncClient]:
    """The planner as :mod:`blogwriter.main` wires it: with the posts package's check."""
    router = get_router(readiness=approval_readiness)
    async with asgi_client(make_app(services, routers=[router], settings=SETTINGS)) as http:
        yield http


type Item = dict[str, Any]


async def items_of(client: httpx.AsyncClient, headers: dict[str, str]) -> dict[str, Item]:
    response = await client.get("/api/today", headers=headers)
    assert response.status_code == 200, response.text
    items = cast(list[Item], response.json()["items"])
    return {item["id"]: item for item in items}


def claims_state(post: Post, claims: Claims) -> CheckState | None:
    sha = claims_content_sha256(post)
    if claims == "passed":
        return CheckState(ran_at=SAMPLE_NOW, content_sha256=sha, passed=True)
    if claims == "confirm":
        start = post.display_text.index(SENTENCE)
        finding = Finding(
            code="unsupported-claim",
            severity="block",
            message="Not in the material.",
            start=start,
            end=start + len(SENTENCE),
            field="displayText",
            quote=SENTENCE,
            overridable=True,
        )
        return CheckState(ran_at=SAMPLE_NOW, content_sha256=sha, passed=False, findings=[finding])
    return None


async def draft(
    services: FakeServices,
    *,
    slot: Slot | None = FRIDAY,
    claims: Claims = "passed",
    text: str = BODY,
    **fields: object,
) -> Post:
    """A stored draft whose claims check passed, flagged one sentence, or never ran."""
    display, payload = serialize(text, TAGS)
    values: dict[str, object] = {
        "status": PostStatus.DRAFT,
        "slot": slot,
        "lane": "native",
        "pillar": "agents",
        "format": "text",
        "display_text": display,
        "payload": payload,
        "hashtags": TAGS,
        **fields,
    }
    post = sample_document(Post, **values)
    post = post.model_copy(update={"derived_claims": claims_state(post, claims)})
    return (await create_doc(services.store, post)).doc


def results(failing: set[GateName]) -> list[GateResult]:
    return [
        GateResult(
            gate=gate,
            verdict=GateVerdict.FAIL if gate in failing else GateVerdict.PASS,
            ran_at=SAMPLE_NOW,
        )
        for gate in GATE_ORDER
    ]


async def in_review(
    services: FakeServices,
    title: str,
    *,
    gates: Literal["none", "passed", "failing", "stale"] = "none",
) -> Article:
    article = sample_document(
        Article,
        status=ArticleStatus.IN_REVIEW,
        meta=ArticleMeta(title=title, pillar="identity", format="deep-explainer"),
        markdown="The body of the article.",
        version=1,
        word_count=1840,
    )
    if gates != "none":
        failing: set[GateName] = (
            {GateName.RUBRIC, GateName.OWNER_SIGNAL} if gates == "failing" else set()
        )
        sha = "0" * 64 if gates == "stale" else article.compute_sha256()
        report = GateReport(
            content_sha256=sha, version=1, ran_at=SAMPLE_NOW, results=results(failing)
        )
        article = article.model_copy(update={"gates": report})
    return (await create_doc(services.store, article)).doc


# --------------------------------------------------------------------------------------------
# Posts
# --------------------------------------------------------------------------------------------


async def test_a_draft_names_its_hook_pillar_format_lane_and_slot(
    services: FakeServices, client: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    post = await draft(services)
    items = await items_of(client, read_headers)
    item = items[f"approve_post:{post.id}"]
    assert item["title"] == "Approve the native post for Fri 10:00"
    assert item["post"] == {
        "hook": CUT_HOOK,
        "pillar": "agents",
        "pillarName": "AI agents & security",
        "format": "text",
        "lane": "native",
        "slot": {"utc": FRIDAY.utc, "label": "Fri Nov 27 at 10:00"},
    }
    assert len(CUT_HOOK) <= 140
    # Without the posts package's check (not wired), no readiness and the plain link.
    assert item["href"] == f"/studio/{post.id}/posts?post={post.id}"
    for key in ("article", "interview", "plan"):
        assert key not in item


async def test_drafts_carry_their_next_step_and_link_to_it(
    services: FakeServices, wired: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    await seed_policy(services)
    ready = await draft(services)
    confirm = await draft(services, claims="confirm")
    stale = await draft(services, claims="none")
    late = await draft(services, slot=EARLY)
    card = await draft(services, format="image_card")
    linted = await draft(services)
    failed_lint = CheckState(
        ran_at=SAMPLE_NOW,
        content_sha256=lint_content_sha256(linted),
        passed=False,
        findings=[Finding(code="ai-tell", severity="block", message="An AI tell.")],
    )
    await services.store.upsert(
        "posts", linted.model_copy(update={"lint": failed_lint}).to_document()
    )
    flagship = await in_review(services, "Scope agent tokens per tool call")
    derived = await draft(services, lane="derivative", article_id=flagship.id)

    items = await items_of(wired, read_headers)

    def approval(post: Post) -> object:
        item = items[f"approve_post:{post.id}"]
        post_view = item["post"]
        return post_view["approval"]

    def href(post: Post) -> object:
        return items[f"approve_post:{post.id}"]["href"]

    base = "/studio/{0}/posts?post={0}&focus="
    assert approval(ready) == {"state": "ready", "toConfirm": 0, "blockers": []}
    assert href(ready) == base.format(ready.id) + "approval"
    assert approval(confirm) == {"state": "needs_confirmation", "toConfirm": 1, "blockers": []}
    # The sentences to confirm, not the top of the checks.
    assert href(confirm) == base.format(confirm.id) + "claims"
    assert approval(stale) == {"state": "checks_stale", "toConfirm": 0, "blockers": []}
    assert href(stale) == base.format(stale.id) + "checks"
    assert approval(late) == {"state": "slot_passed", "toConfirm": 0, "blockers": []}
    assert href(late) == base.format(late.id) + "approval"
    assert items[f"approve_post:{late.id}"]["priority"] == "high"
    assert approval(card) == {"state": "needs_render", "toConfirm": 0, "blockers": []}
    assert href(card) == base.format(card.id) + "slides"
    assert approval(linted) == {
        "state": "blocked",
        "toConfirm": 0,
        "blockers": ["1 problem in the text"],
        "fix": "edit",
    }
    assert href(linted) == base.format(linted.id) + "checks"
    # A derivative waits for its article: the link opens the article's review.
    assert approval(derived) == {"state": "needs_article", "toConfirm": 0, "blockers": []}
    assert href(derived) == f"/studio/{flagship.id}/draft"
    derived_post = items[f"approve_post:{derived.id}"]["post"]
    assert derived_post["lane"] == "derivative"


async def test_an_unsaved_blocklist_blocks_every_draft(
    services: FakeServices, wired: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    post = await draft(services)
    items = await items_of(wired, read_headers)
    item = items[f"approve_post:{post.id}"]
    assert item["post"]["approval"] == {
        "state": "blocked",
        "toConfirm": 0,
        "blockers": ["Save your blocklist first"],
        "fix": "settings",
    }
    # Only the setting clears it: the link opens Settings > Policy, not the post.
    assert item["href"] == "/settings/policy"


async def test_a_blocked_draft_links_to_what_clears_it_first(
    services: FakeServices, wired: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    await seed_policy(services)
    unfinished = await draft(services)
    failed_claims = CheckState(
        ran_at=SAMPLE_NOW,
        content_sha256=claims_content_sha256(unfinished),
        passed=False,
        findings=[Finding(code="claims-check-failed", severity="block", message="No answer.")],
    )
    await services.store.upsert(
        "posts", unfinished.model_copy(update={"derived_claims": failed_claims}).to_document()
    )
    expiring = await draft(services, time_sensitive=True, expires_at="2026-11-26T20:00:00.000000Z")
    items = await items_of(wired, read_headers)
    base = "/studio/{0}/posts?post={0}&focus="

    def approval(post: Post) -> object:
        return items[f"approve_post:{post.id}"]["post"]["approval"]

    assert approval(unfinished) == {
        "state": "blocked",
        "toConfirm": 0,
        "blockers": ["The claims check did not finish"],
        "fix": "run_checks",
    }
    assert items[f"approve_post:{unfinished.id}"]["href"] == base.format(unfinished.id) + "checks"
    assert approval(expiring) == {
        "state": "blocked",
        "toConfirm": 0,
        "blockers": ["It expires before its slot"],
        "fix": "slot",
    }
    assert items[f"approve_post:{expiring.id}"]["href"] == base.format(expiring.id) + "approval"


# --------------------------------------------------------------------------------------------
# Owner inputs
# --------------------------------------------------------------------------------------------


async def test_owner_inputs_say_what_to_do(
    services: FakeServices, client: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    items = await items_of(client, read_headers)
    inputs = {key: item for key, item in items.items() if item["kind"] == "owner_input"}
    assert inputs["owner_input:blocklist"]["title"] == (
        "Save your blocklist of client and internal project names"
    )
    assert inputs["owner_input:ai_use_confirmed"]["title"] == "Confirm the employer AI-use policy"
    assert inputs["owner_input:linkedin_connected"]["title"] == "Connect LinkedIn"
    assert inputs["owner_input:stories_approved"]["title"] == (
        "Approve stories for the writer to draw on (0 of 10)"
    )
    # Nothing waits on them yet: quiet setup items.
    assert {item["priority"] for item in inputs.values()} == {"low"}
    assert all(len(item["title"]) <= 80 for item in inputs.values())


async def test_settings_every_draft_waits_on_rise_while_there_are_drafts(
    services: FakeServices, client: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    await draft(services)
    await draft(services, claims="none")
    items = await items_of(client, read_headers)
    blocklist = items["owner_input:blocklist"]
    assert (blocklist["title"], blocklist["priority"], blocklist["href"]) == (
        "Save your blocklist: 2 draft posts wait on it",
        "high",
        "/settings/policy",
    )
    ai_use = items["owner_input:ai_use_confirmed"]
    assert (ai_use["title"], ai_use["priority"]) == (
        "Confirm the employer AI-use policy: the claims check waits on it",
        "high",
    )
    # Inputs no draft waits on stay quiet.
    assert items["owner_input:linkedin_connected"]["priority"] == "low"
    await seed_policy(services)
    saved = await items_of(client, read_headers)
    assert "owner_input:blocklist" not in saved
    assert "owner_input:ai_use_confirmed" not in saved


async def test_go_live_items_and_reminders_name_their_post(
    services: FakeServices, client: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    display, payload = serialize(BODY, TAGS)
    text = {"display_text": display, "payload": payload, "hashtags": TAGS}
    soon = sample_document(
        Post,
        status=PostStatus.STAGED,
        slot=slot_at(CADENCE, "2026-11-26", "08:30"),
        lane="native",
        pillar="governance",
        format="text",
        **text,
    )
    await create_doc(services.store, soon)
    live = sample_document(
        Post,
        status=PostStatus.POSTED,
        lane="native",
        pillar="identity",
        format="carousel",
        posted_at="2026-12-01T15:00:00.000000Z",
        **text,
    )
    await create_doc(services.store, live)
    items = await items_of(client, read_headers)
    publish = items[f"publish_post:{soon.id}"]["post"]
    assert (publish["hook"], publish["pillarName"], publish["slot"]) == (
        CUT_HOOK,
        "AI governance",
        {"utc": soon.slot.utc if soon.slot else None, "label": "Thu Nov 26 at 08:30"},
    )
    assert "approval" not in publish

    for reminder in reminders_for_go_live(
        live, CADENCE, "2026-12-01T15:00:00.000000Z", now=datetime(2026, 12, 1, 15, tzinfo=UTC)
    ):
        await create_doc(services.store, reminder)
    services.clock.set(datetime(2026, 12, 1, 15, 20, tzinfo=UTC))
    later = await items_of(client, read_headers)
    [reply] = [item for item in later.values() if item["kind"] == "reply"]
    assert reply["post"] == {
        "hook": CUT_HOOK,
        "pillar": "identity",
        "pillarName": "Identity modernization",
        "format": "carousel",
        "lane": "native",
        "slot": None,
    }


# --------------------------------------------------------------------------------------------
# Articles, interviews and plans
# --------------------------------------------------------------------------------------------


async def test_an_article_in_review_names_itself_and_its_gates(
    services: FakeServices, client: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    unrun = await in_review(services, "Okta to Entra field notes")
    passed = await in_review(services, "Agent identity in MCP servers", gates="passed")
    failing = await in_review(services, "Risk tiers for agents", gates="failing")
    stale = await in_review(services, "Sponsors before policies", gates="stale")
    items = await items_of(client, read_headers)
    view = items[f"review_article:{unrun.id}"]["article"]
    assert view == {
        "title": "Okta to Entra field notes",
        "pillar": "identity",
        "pillarName": "Identity modernization",
        "format": "deep-explainer",
        "formatName": "Deep explainer",
        "wordCount": 1840,
        "status": "in_review",
        "since": SAMPLE_NOW,
        "lastError": None,
        "gates": {"state": "not_run", "failing": []},
    }

    def gates(article: Article) -> object:
        context = items[f"review_article:{article.id}"]["article"]
        return context["gates"]

    assert gates(passed) == {"state": "passed", "failing": []}
    assert gates(failing) == {"state": "failing", "failing": ["rubric", "owner_signal"]}
    assert gates(stale) == {"state": "stale", "failing": []}


async def test_the_veto_window_names_its_article(
    services: FakeServices, client: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    article = sample_document(
        Article,
        status=ArticleStatus.APPROVED,
        meta=ArticleMeta(title="Agent identity in MCP servers", pillar="agents"),
        version=1,
        publish={"publishAt": "2026-11-30T14:00:00.000000Z", "auto": True},
    )
    await create_doc(services.store, article)
    items = await items_of(client, read_headers)
    view = items[f"veto_window:{article.id}"]["article"]
    assert (view["title"], view["status"], view["pillarName"], view["format"]) == (
        "Agent identity in MCP servers",
        "approved",
        "AI agents & security",
        None,
    )


async def test_an_interview_names_its_piece_and_open_questions(
    services: FakeServices, client: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    article = await in_review(services, "Okta to Entra field notes")
    questions = [
        {"id": "q1", "text": "What broke first?"},
        {"id": "q2", "text": "Who decided the order?"},
    ]
    for_article = sample_document(
        Interview,
        article_id=article.id,
        questions=questions,
        due_at="2026-11-26T23:00:00.000000Z",
    )
    await create_doc(services.store, for_article)
    take = await draft(services)
    for_post = sample_document(Interview, post_id=take.id, status=InterviewStatus.EXPIRED)
    await create_doc(services.store, for_post)
    items = await items_of(client, read_headers)
    item = items[f"answer_interview:{for_article.id}"]
    assert item["title"] == "Answer 2 quick questions"
    assert item["interview"] == {
        "title": "Okta to Entra field notes",
        "questions": 2,
        "status": "pending",
    }
    assert item["dueAt"] == "2026-11-26T23:00:00.000000Z"
    # Past its due time the piece went on without the answers: still listed, no longer pressing.
    expired = items[f"answer_interview:{for_post.id}"]
    assert expired["interview"] == {"title": CUT_HOOK, "questions": 1, "status": "expired"}
    assert expired["priority"] == "normal"


async def test_a_proposed_plan_says_how_many_posts_and_its_flagship(
    services: FakeServices, client: httpx.AsyncClient, read_headers: dict[str, str]
) -> None:
    flagship = FlagshipPlan(
        title="Scope agent tokens per tool call", pillar="agents", format="deep-explainer"
    )
    await save_plan(
        services,
        "2026-11-30",
        [planned_slot("s1", "2026-12-01"), planned_slot("s2", "2026-12-03")],
        flagship=flagship,
    )
    items = await items_of(client, read_headers)
    assert items["approve_plan:plan-2026-11-30"]["plan"] == {
        "weekStart": "2026-11-30",
        "posts": 2,
        "flagship": "Scope agent tokens per tool call",
    }
