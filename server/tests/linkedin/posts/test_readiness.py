"""Approval readiness: the one next step between a draft post and its approval, from what is
stored on it (``linkedin.posts.readiness``), in the order the approve route checks it. Today
shows it on every draft, so "ready" must mean the approve route accepts the post."""

from __future__ import annotations

from typing import cast

import httpx

from blogwriter.ai.types import Task
from blogwriter.domain.articles import Article, ArticleMeta
from blogwriter.domain.base import to_iso
from blogwriter.domain.common import Finding
from blogwriter.domain.confidentiality import BLOCKLIST_NOT_CONFIGURED_CODE
from blogwriter.domain.docstore import create_doc, read_doc, upsert_doc
from blogwriter.domain.posts import ApprovalReadiness, CheckState, Post, Slot
from blogwriter.domain.states import ArticleStatus
from blogwriter.domain.testing import FakeServices, ScriptedModelRunner, sample_document
from blogwriter.linkedin.posts import approval_readiness
from blogwriter.linkedin.posts.checks import (
    ClaimCheck,
    check_post,
    claims_content_sha256,
    confirm_claim,
    lint_content_sha256,
    near_duplicate_content_sha256,
)
from blogwriter.linkedin.posts.jobs import check_and_save
from blogwriter.linkedin.posts.readiness import MAX_BLOCKERS
from blogwriter.linkedin.posts.serialize import serialize
from blogwriter.linkedin.posts.testing import (
    CLEAN_BODY,
    T0,
    claims_reply,
    seed_settings,
    usable_story,
)

STORY_ID = "story-0193f00000000000000000000001"
TAGS = ["AISecurity"]
FIRST = "So I started at the gateway."
SECOND = "No one was named to stop an agent."
WITH_NUMBER = "We moved 2,000 apps in a weekend."
"""Its number is in the story, so only the claim blocks; it has digits, so it never confirms."""
STAMP = to_iso(T0)
ZONE = "America/New_York"
AHEAD = Slot.at("2026-12-01", "10:00", ZONE)
PASSED = Slot.at("2026-11-25", "10:00", ZONE)
TUESDAY = {"localDate": "2026-12-01", "localTime": "10:00"}


def post_with(text: str, /, **fields: object) -> Post:
    display, payload = serialize(text, TAGS)
    values: dict[str, object] = {
        "display_text": display,
        "payload": payload,
        "hashtags": TAGS,
        "pillar": "agents",
        "lane": "native",
        "story_ids": [STORY_ID],
        **fields,
    }
    return sample_document(Post, **values)


def unsupported(*quotes: str) -> list[ClaimCheck]:
    return [ClaimCheck(quote=quote, supported=False) for quote in quotes]


async def checked(services: FakeServices, text: str, *claims: ClaimCheck, **fields: object) -> Post:
    """``text`` as a native draft with its three checks run (the checker answers ``claims``)."""
    await seed_settings(services)
    await usable_story(services, STORY_ID)
    runner = services.ai
    assert isinstance(runner, ScriptedModelRunner)
    runner.add(Task.FACT_CHECK, claims_reply(*claims))
    return await check_post(services, post_with(text, **fields), origin="owner", job_id=None)


def readiness(
    post: Post,
    *,
    article_status: ArticleStatus | None = None,
    blocklist: bool = True,
    ai_use: bool = True,
) -> ApprovalReadiness:
    return approval_readiness(
        post,
        now=T0,
        article_status=article_status,
        blocklist_configured=blocklist,
        ai_use_confirmed=ai_use,
    )


def confirmed(post: Post, *quotes: str) -> Post:
    for quote in quotes:
        post = confirm_claim(post, field="displayText", quote=quote, now=STAMP)
    return post


def failed(sha: str, *codes: str) -> CheckState:
    findings = [Finding(code=code, severity="block", message="Blocks.") for code in codes]
    return CheckState(ran_at=STAMP, content_sha256=sha, passed=False, findings=findings)


# --------------------------------------------------------------------------------------------
# Ready, and the slot
# --------------------------------------------------------------------------------------------


async def test_a_clean_checked_post_is_ready_until_its_slot_passes(services: FakeServices) -> None:
    post = await checked(services, CLEAN_BODY, slot=AHEAD)
    assert readiness(post) == ApprovalReadiness(state="ready")
    assert readiness(post.model_copy(update={"slot": None})).state == "ready"
    assert readiness(post.model_copy(update={"slot": PASSED})) == ApprovalReadiness(
        state="slot_passed"
    )


# --------------------------------------------------------------------------------------------
# Sentences only the owner can confirm
# --------------------------------------------------------------------------------------------


async def test_unconfirmed_sentences_are_counted_until_the_owner_confirms_them(
    services: FakeServices,
) -> None:
    post = await checked(
        services, f"{CLEAN_BODY}\n\n{FIRST} {SECOND}", *unsupported(FIRST, SECOND), slot=AHEAD
    )
    assert readiness(post) == ApprovalReadiness(state="needs_confirmation", to_confirm=2)
    once = confirmed(post, FIRST)
    assert readiness(once) == ApprovalReadiness(state="needs_confirmation", to_confirm=1)
    both = confirmed(once, SECOND)
    assert readiness(both) == ApprovalReadiness(state="ready")
    # Confirming comes before the time: a passed slot is the step after.
    late = post.model_copy(update={"slot": PASSED})
    assert readiness(late).state == "needs_confirmation"
    assert readiness(confirmed(late, FIRST, SECOND)).state == "slot_passed"


async def test_a_cut_result_of_blockers_only_still_blocks_after_confirming(
    services: FakeServices,
) -> None:
    post = await checked(services, f"{CLEAN_BODY}\n\n{FIRST}", *unsupported(FIRST))
    assert post.derived_claims is not None
    cut = post.derived_claims.model_copy(update={"truncated": 2})
    after = confirmed(post.model_copy(update={"derived_claims": cut}), FIRST)
    assert readiness(after) == ApprovalReadiness(
        state="blocked", blockers=("More claims than the check could list",), fix="edit"
    )


# --------------------------------------------------------------------------------------------
# What only an edit, a setting, a new run or another slot clears
# --------------------------------------------------------------------------------------------


async def test_numbers_and_sources_block_with_short_reasons_and_no_content(
    services: FakeServices,
) -> None:
    text = f"{CLEAN_BODY}\n\n{FIRST}\n\n{WITH_NUMBER}\n\nWe paused 7 waves."
    post = await checked(
        services, text, *unsupported(FIRST, WITH_NUMBER, "A sentence the post does not hold.")
    )
    result = readiness(post)
    assert (result.state, result.fix) == ("blocked", "edit")
    assert result.to_confirm == 1  # FIRST, still to confirm once the rest is fixed
    assert set(result.blockers) == {
        "1 sentence with a number not in the material",
        "1 claim not in the material",
        "1 number not in the material",
    }
    words = " ".join(result.blockers)
    for sentence in (FIRST, WITH_NUMBER, "7 waves"):
        assert sentence not in words
    # Confirming what can be confirmed leaves what only an edit clears.
    assert readiness(confirmed(post, FIRST)).blockers == result.blockers
    missing = "story-0193f0000000000000000000dead"
    gone = await checked(services, CLEAN_BODY, story_ids=[STORY_ID, missing])
    assert readiness(gone).blockers == ("A source no longer exists",)


async def test_current_lint_and_duplicate_failures_block_stale_ones_do_not(
    services: FakeServices,
) -> None:
    post = await checked(services, CLEAN_BODY)
    linted = post.model_copy(
        update={"lint": failed(lint_content_sha256(post), "ai-tell", "hype-word")}
    )
    assert readiness(linted) == ApprovalReadiness(
        state="blocked", blockers=("2 problems in the text",), fix="edit"
    )
    twin = post.model_copy(
        update={"near_duplicate": failed(near_duplicate_content_sha256(post), "near-duplicate")}
    )
    assert readiness(twin).blockers == ("Too close to a recent post",)
    # Lint and near-duplicates run again at approval: an old result blocks nothing here.
    old = post.model_copy(
        update={"lint": failed("0" * 64, "ai-tell"), "near_duplicate": failed("0" * 64, "x")}
    )
    assert readiness(old) == ApprovalReadiness(state="ready")


async def test_settings_the_payload_and_expiry_block(services: FakeServices) -> None:
    post = await checked(services, CLEAN_BODY, slot=AHEAD)
    assert readiness(post, blocklist=False) == ApprovalReadiness(
        state="blocked", blockers=("Save your blocklist first",), fix="settings"
    )
    assert readiness(post.model_copy(update={"payload": "Something else"})) == ApprovalReadiness(
        state="blocked", blockers=("Save the text again",), fix="edit"
    )
    expiring = post.model_copy(
        update={"time_sensitive": True, "expires_at": "2026-11-30T12:00:00.000000Z"}
    )
    assert readiness(expiring) == ApprovalReadiness(
        state="blocked", blockers=("It expires before its slot",), fix="slot"
    )


async def test_an_unsaved_blocklist_asks_for_the_blocklist_never_an_edit(
    services: FakeServices,
) -> None:
    """The checks fail closed while the blocklist is not saved: the claims check with
    ``blocklist-not-configured`` and the lint with its own note. Neither is a match or a
    problem in the text: the post waits on the setting, then on a new run of the checks."""
    await seed_settings(services, blocklist_configured=False)
    await usable_story(services, STORY_ID)
    post = await check_post(services, post_with(CLEAN_BODY), origin="owner", job_id=None)
    assert post.derived_claims is not None
    assert post.lint is not None
    assert BLOCKLIST_NOT_CONFIGURED_CODE in {f.code for f in post.derived_claims.findings}
    assert BLOCKLIST_NOT_CONFIGURED_CODE in {f.code for f in post.lint.findings}
    assert readiness(post, blocklist=False) == ApprovalReadiness(
        state="blocked", blockers=("Save your blocklist first",), fix="settings"
    )
    # Saved since the checks ran: the claims check runs again (the lint runs at approval).
    assert readiness(post, blocklist=True) == ApprovalReadiness(
        state="blocked",
        blockers=("Claims checked before the blocklist was saved",),
        fix="run_checks",
    )


async def test_ai_use_not_confirmed_asks_for_the_policy_then_a_new_run(
    services: FakeServices,
) -> None:
    await seed_settings(services, ai_use_confirmed=False)
    await usable_story(services, STORY_ID)
    post = await check_post(services, post_with(CLEAN_BODY), origin="owner", job_id=None)
    assert readiness(post, ai_use=False) == ApprovalReadiness(
        state="blocked", blockers=("Confirm the AI-use policy",), fix="settings"
    )
    assert readiness(post, ai_use=True) == ApprovalReadiness(
        state="blocked",
        blockers=("Claims checked before AI use was confirmed",),
        fix="run_checks",
    )


def test_checks_that_did_not_finish_ask_for_a_new_run() -> None:
    post = post_with(CLEAN_BODY)
    claims_sha = claims_content_sha256(post)
    for code in ("claims-unavailable", "claims-check-failed"):
        unfinished = post.model_copy(update={"derived_claims": failed(claims_sha, code)})
        assert readiness(unfinished) == ApprovalReadiness(
            state="blocked", blockers=("The claims check did not finish",), fix="run_checks"
        )
    passed = CheckState(ran_at=STAMP, content_sha256=claims_sha, passed=True)
    lint = failed(lint_content_sha256(post), "slop-unavailable")
    near = failed(near_duplicate_content_sha256(post), "near-duplicate-unavailable")
    both = post.model_copy(update={"derived_claims": passed, "lint": lint, "near_duplicate": near})
    assert readiness(both) == ApprovalReadiness(
        state="blocked",
        blockers=("The lint did not finish", "The duplicate check did not run"),
        fix="run_checks",
    )


def test_what_clears_blockers_first_leads() -> None:
    """A setting first (every draft waits on it), then an edit, a new run, another slot."""
    post = post_with(CLEAN_BODY, slot=AHEAD, time_sensitive=True)
    claims = failed(claims_content_sha256(post), "claims-check-failed", "source-missing")
    mixed = post.model_copy(
        update={"derived_claims": claims, "expires_at": "2026-11-30T12:00:00.000000Z"}
    )
    assert readiness(mixed) == ApprovalReadiness(
        state="blocked",
        blockers=(
            "A source no longer exists",
            "The claims check did not finish",
            "It expires before its slot",
        ),
        fix="edit",
    )
    assert readiness(mixed, blocklist=False) == ApprovalReadiness(
        state="blocked",
        blockers=(
            "Save your blocklist first",
            "A source no longer exists",
            "The claims check did not finish",
            "It expires before its slot",
        ),
        fix="settings",
    )


def test_blockers_are_capped() -> None:
    post = post_with(CLEAN_BODY)
    codes = ("claims-blocklist-hit", "ai-use-not-confirmed", "empty-text", "source-missing")
    many = post.model_copy(
        update={
            "derived_claims": failed(claims_content_sha256(post), *codes, "claims-check-failed"),
            "lint": failed(lint_content_sha256(post), "ai-tell"),
            "near_duplicate": failed(near_duplicate_content_sha256(post), "near-duplicate"),
            "payload": "Something else",
        }
    )
    result = readiness(many, blocklist=False, ai_use=False)
    assert (result.state, result.fix) == ("blocked", "settings")
    assert len(result.blockers) == MAX_BLOCKERS
    assert result.blockers[:2] == ("Save your blocklist first", "Confirm the AI-use policy")


# --------------------------------------------------------------------------------------------
# Stale checks, rendering, the article
# --------------------------------------------------------------------------------------------


async def test_claims_not_checked_on_the_current_text_are_stale(services: FakeServices) -> None:
    assert readiness(post_with(CLEAN_BODY)) == ApprovalReadiness(state="checks_stale")
    post = await checked(services, f"{CLEAN_BODY}\n\n{FIRST}", *unsupported(FIRST))
    display, payload = serialize(f"{CLEAN_BODY}\n\nSo I started with the traces.", TAGS)
    edited = post.model_copy(update={"display_text": display, "payload": payload})
    # The old findings no longer count: nothing to confirm until the checks run again.
    assert readiness(edited) == ApprovalReadiness(state="checks_stale")


def test_slides_or_a_card_not_rendered_need_a_render() -> None:
    card = post_with(CLEAN_BODY, format="image_card")
    passed = CheckState(ran_at=STAMP, content_sha256=claims_content_sha256(card), passed=True)
    assert readiness(card.model_copy(update={"derived_claims": passed})) == ApprovalReadiness(
        state="needs_render"
    )


async def test_a_derivative_waits_for_its_article(services: FakeServices) -> None:
    article = sample_document(
        Article,
        status=ArticleStatus.IN_REVIEW,
        meta=ArticleMeta(title="Sequencing a migration", pillar="identity"),
        markdown="Sort the inventory by the oddest dependency first.",
        version=1,
    )
    await create_doc(services.store, article)
    post = await checked(services, CLEAN_BODY, lane="derivative", article_id=article.id)
    assert readiness(post, article_status=ArticleStatus.IN_REVIEW) == ApprovalReadiness(
        state="needs_article"
    )
    for status in (ArticleStatus.APPROVED, ArticleStatus.PUBLISHING, ArticleStatus.PUBLISHED):
        assert readiness(post, article_status=status).state == "ready"
    assert readiness(post, article_status=None) == ApprovalReadiness(
        state="blocked", blockers=("Its article no longer exists",), fix="edit"
    )
    # The article comes first; what else stands in the way is still listed.
    blocked = readiness(post, article_status=ArticleStatus.IN_REVIEW, blocklist=False)
    assert (blocked.state, blocked.blockers, blocked.fix) == (
        "needs_article",
        ("Save your blocklist first",),
        "settings",
    )


# --------------------------------------------------------------------------------------------
# The approve route agrees
# --------------------------------------------------------------------------------------------


async def test_ready_means_the_approve_route_accepts_the_post(
    client: httpx.AsyncClient,
    services: FakeServices,
    read_headers: dict[str, str],
    write_headers: dict[str, str],
) -> None:
    await seed_settings(services)
    await usable_story(services, STORY_ID)
    draft = post_with(f"{CLEAN_BODY}\n\n{FIRST}")
    await upsert_doc(services.store, draft)
    runner = services.ai
    assert isinstance(runner, ScriptedModelRunner)
    runner.add(Task.FACT_CHECK, claims_reply(*unsupported(FIRST)))
    assert await check_and_save(services, draft.id, origin="owner", job_id="job-test")
    stored = (await read_doc(services.store, Post, draft.id)).doc
    assert readiness(stored) == ApprovalReadiness(state="needs_confirmation", to_confirm=1)

    url = f"/api/posts/{draft.id}"
    etag = cast(str, (await client.get(url, headers=read_headers)).json()["etag"])
    refused = await client.post(
        f"{url}/approve", json={"slot": TUESDAY}, headers={**write_headers, "If-Match": etag}
    )
    assert (refused.status_code, refused.json()["code"]) == (409, "checks_failing")

    confirm = await client.post(
        f"{url}/claims/confirm", json={"quote": FIRST}, headers={**write_headers, "If-Match": etag}
    )
    assert confirm.status_code == 200, confirm.text
    assert readiness((await read_doc(services.store, Post, draft.id)).doc).state == "ready"
    approved = await client.post(
        f"{url}/approve",
        json={"slot": TUESDAY},
        headers={**write_headers, "If-Match": confirm.json()["etag"]},
    )
    assert approved.status_code == 200, approved.text
