"""Owner confirmations of unsupported claims.

A sentence the claims check could not map to the material, with no digits, is overridable: the
owner is the only authority on their own experience. ``POST /api/posts/{id}/claims/confirm``
records a confirmation bound to the SHA-256 of exactly that text in its field; the derived-claims
check then stops blocking approval while that text stays. Numbers, sources, attributions and the
fail-closed findings are never the owner's to confirm.
"""

from __future__ import annotations

import logging
from typing import Any, cast

import httpx
import pytest

from blogwriter.ai.types import Task
from blogwriter.domain.base import sha256_hex, to_iso
from blogwriter.domain.common import Finding, blocking
from blogwriter.domain.docstore import read_doc, upsert_doc
from blogwriter.domain.posts import CheckState, ClaimConfirmation, Post
from blogwriter.domain.states import PostStatus
from blogwriter.domain.testing import FakeServices, ScriptedModelRunner, sample_document
from blogwriter.linkedin.posts._material import neutral
from blogwriter.linkedin.posts.checks import (
    UNSUPPORTED_CLAIM,
    ClaimCheck,
    ClaimRefused,
    check_post,
    claim_confirmable,
    claims_content_sha256,
    claims_resolved,
    confirm_claim,
    failing_checks,
    numerals,
    published_texts,
)
from blogwriter.linkedin.posts.jobs import check_and_save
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
FIRST = "So I started with the logs."
SECOND = "Nobody owned the rollback."
WITH_NUMBER = "We moved 2,000 apps in a weekend."
"""A claim the checker cannot support whose number is in the material (so only the claim
blocks): it has digits, so it is never the owner's to confirm."""
STAMP = to_iso(T0)
LATER = "2026-11-26T13:00:00.000000Z"
TUESDAY = {"localDate": "2026-12-01", "localTime": "10:00"}


def runner(services: FakeServices) -> ScriptedModelRunner:
    assert services.ai is not None
    return services.ai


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
    """``text`` as a native post with the three checks run (the checker answers ``claims``)."""
    await seed_settings(services)
    await usable_story(services, STORY_ID)
    runner(services).add(Task.FACT_CHECK, claims_reply(*claims))
    return await check_post(services, post_with(text, **fields), origin="owner", job_id=None)


def confirmed(post: Post, *quotes: str, field: str = "displayText") -> Post:
    for quote in quotes:
        post = confirm_claim(post, field=field, quote=quote, now=STAMP)
    return post


def legacy_state(post: Post, sentence: str, /, **finding: object) -> CheckState:
    """A failed claims result as stored before claim findings carried a quote or
    ``overridable``: one unsupported claim on ``sentence`` in the display text (``finding``
    sets more fields)."""
    start = post.display_text.index(sentence)
    values: dict[str, object] = {
        "code": UNSUPPORTED_CLAIM,
        "severity": "block",
        "message": "This claim does not match the article, brief or a story entry exactly.",
        "start": start,
        "end": start + len(sentence),
        "field": "displayText",
        **finding,
    }
    return CheckState(
        ran_at=STAMP,
        content_sha256=claims_content_sha256(post),
        passed=False,
        findings=[Finding.model_validate(values)],
    )


# --------------------------------------------------------------------------------------------
# Which findings the owner may confirm
# --------------------------------------------------------------------------------------------


def test_numerals_include_every_kind_of_digit() -> None:
    assert not numerals("Nobody owned the rollback.")
    for text in ("Version 2 shipped.", "About ½ of them.", "Ⅻ teams.", "٣ waves."):
        assert numerals(text), text


async def test_unsupported_sentences_without_digits_are_overridable(
    services: FakeServices,
) -> None:
    text = f"{CLEAN_BODY}\n\n{FIRST}\n\n{WITH_NUMBER}"
    post = await checked(
        services, text, *unsupported(FIRST, WITH_NUMBER, "A sentence the post does not hold.")
    )
    claims = post.derived_claims
    assert claims is not None
    assert not claims.passed
    found = {f.quote: f for f in claims.findings if f.code == UNSUPPORTED_CLAIM}
    display = post.display_text
    start = display.index(FIRST)
    first = found[FIRST]
    assert (first.severity, first.overridable, first.field, first.start, first.end) == (
        "block",
        True,
        "displayText",
        start,
        start + len(FIRST),
    )
    assert "confirm" in first.message
    number = found[WITH_NUMBER]
    assert (number.overridable, number.start) == (False, display.index(WITH_NUMBER))
    assert "number" in number.message
    unlocated = found["A sentence the post does not hold."]
    assert (unlocated.overridable, unlocated.start, unlocated.field) == (False, None, "displayText")
    # 2,000 is in the story: only the claim blocks, not the number check.
    assert "unsupported-number" not in {f.code for f in claims.findings}
    assert failing_checks(post) == ["derived_claims"]
    texts = dict(published_texts(post))
    assert claim_confirmable(first, texts) == FIRST
    assert claim_confirmable(number, texts) is None
    assert claim_confirmable(unlocated, texts) is None


async def test_a_sentence_with_angle_brackets_is_located_and_confirmable(
    services: FakeServices,
) -> None:
    """The checker reads the post with ``<`` and ``>`` swapped for look-alikes (one character
    for one) and quotes what it read: the finding is still located, and holds the post's own
    text, so the owner can confirm it."""
    arrow = "We moved batch -> streaming without a freeze."
    seen = neutral(arrow)
    assert seen != arrow
    post = await checked(services, f"{CLEAN_BODY}\n\n{arrow}", *unsupported(seen))
    claims = post.derived_claims
    assert claims is not None
    [finding] = [f for f in claims.findings if f.code == UNSUPPORTED_CLAIM]
    start = post.display_text.index(arrow)
    assert (finding.field, finding.start, finding.end, finding.quote, finding.overridable) == (
        "displayText",
        start,
        start + len(arrow),
        arrow,
        True,
    )
    assert claim_confirmable(finding, dict(published_texts(post))) == arrow
    assert failing_checks(post) == ["derived_claims"]
    assert failing_checks(confirmed(post, arrow)) == []
    # A quote of the raw text (the checker undid the look-alikes) is located the same way.
    runner(services).add(Task.FACT_CHECK, claims_reply(*unsupported(arrow)))
    again = await check_post(services, post, origin="owner", job_id=None)
    assert again.derived_claims is not None
    assert again.derived_claims.findings == claims.findings


# --------------------------------------------------------------------------------------------
# failing_checks with and without confirmations
# --------------------------------------------------------------------------------------------


async def test_confirmed_sentences_let_the_claims_check_pass(services: FakeServices) -> None:
    post = await checked(services, f"{CLEAN_BODY}\n\n{FIRST} {SECOND}", *unsupported(FIRST, SECOND))
    assert failing_checks(post) == ["derived_claims"]
    once = confirmed(post, FIRST)
    assert once.claim_confirmations == [
        ClaimConfirmation(field="displayText", quote_sha256=sha256_hex(FIRST), confirmed_at=STAMP)
    ]
    assert once.updated_at == STAMP
    assert failing_checks(once) == ["derived_claims"]
    both = confirmed(once, SECOND)
    assert failing_checks(both) == []
    # Confirming changes neither the stored result, nor what the check read, nor the approval.
    assert both.derived_claims == post.derived_claims
    assert claims_content_sha256(both) == claims_content_sha256(post)
    assert both.compute_approval_hash() == post.compute_approval_hash()
    # Confirming a confirmed sentence again changes nothing.
    assert confirm_claim(both, field="displayText", quote=SECOND, now=LATER) is both
    # The same text in another field is another sentence.
    moved = both.model_copy(
        update={
            "claim_confirmations": [
                c.model_copy(update={"field": "documentTitle"}) for c in both.claim_confirmations
            ]
        }
    )
    assert failing_checks(moved) == ["derived_claims"]
    # The confirmation is stored as a hash, never as the sentence.
    stored = both.to_document()
    assert FIRST not in str(stored["claimConfirmations"])


async def test_a_changed_sentence_voids_its_confirmation(services: FakeServices) -> None:
    post = confirmed(
        await checked(services, f"{CLEAN_BODY}\n\n{FIRST}", *unsupported(FIRST)), FIRST
    )
    assert failing_checks(post) == []
    edited_sentence = "So I started with the traces."
    display, payload = serialize(f"{CLEAN_BODY}\n\n{edited_sentence}", TAGS)
    edited = post.model_copy(update={"display_text": display, "payload": payload})
    assert "derived_claims" in failing_checks(edited)
    with pytest.raises(ClaimRefused) as stale:
        confirm_claim(edited, field="displayText", quote=edited_sentence, now=STAMP)
    assert (stale.value.code, stale.value.status) == ("claims_check_stale", 409)
    runner(services).add(Task.FACT_CHECK, claims_reply(*unsupported(edited_sentence)))
    rechecked = await check_post(services, edited, origin="owner", job_id=None)
    assert rechecked.claim_confirmations == post.claim_confirmations
    assert failing_checks(rechecked) == ["derived_claims"]
    # An edit that keeps the sentence keeps its confirmation through the next check.
    display, payload = serialize(f"{CLEAN_BODY}\n\nOne more plain line.\n\n{FIRST}", TAGS)
    kept = post.model_copy(update={"display_text": display, "payload": payload})
    runner(services).add(Task.FACT_CHECK, claims_reply(*unsupported(FIRST)))
    again = await check_post(services, kept, origin="owner", job_id=None)
    assert failing_checks(again) == []


def test_a_finding_whose_quote_is_no_longer_at_its_span_never_resolves() -> None:
    """A confirmation counts only while the flagged text is still exactly where it was."""
    post = post_with(f"{CLEAN_BODY}\n\n{FIRST}")
    state = legacy_state(post, FIRST, quote="So I started with the traces.", overridable=True)
    stored = post.model_copy(update={"derived_claims": state})
    with pytest.raises(ClaimRefused) as refused:
        confirm_claim(stored, field="displayText", quote=FIRST, now=STAMP)
    assert refused.value.code == "claim_not_confirmable"
    forged = stored.model_copy(
        update={
            "claim_confirmations": [
                ClaimConfirmation(
                    field="displayText", quote_sha256=sha256_hex(FIRST), confirmed_at=STAMP
                )
            ]
        }
    )
    assert claim_confirmable(state.findings[0], dict(published_texts(post))) is None
    assert not claims_resolved(forged, state)
    assert "derived_claims" in failing_checks(forged)


def test_results_stored_before_confirmations_existed_resolve_by_their_text() -> None:
    """Findings stored before this change (no quote, ``overridable`` false) qualify by their
    text: the owner confirms them without paying for a new check."""
    post = post_with(f"{CLEAN_BODY}\n\n{FIRST}")
    state = legacy_state(post, FIRST)
    stored = post.model_copy(update={"derived_claims": state})
    assert "derived_claims" in failing_checks(stored)
    after = confirmed(stored, FIRST)
    assert claims_resolved(after, state)
    assert "derived_claims" not in failing_checks(after)


def test_a_cut_result_of_blockers_only_does_not_resolve() -> None:
    """``truncated`` with only blockers stored: a blocker the owner never saw may be cut."""
    post = post_with(f"{CLEAN_BODY}\n\n{FIRST}")
    cut = legacy_state(post, FIRST).model_copy(update={"truncated": 3})
    after = confirmed(post.model_copy(update={"derived_claims": cut}), FIRST)
    assert not claims_resolved(after, cut)
    note = Finding(code="note", severity="warn", message="A note.")
    kept_all_blockers = cut.model_copy(update={"findings": [*cut.findings, note]})
    assert claims_resolved(
        after.model_copy(update={"derived_claims": kept_all_blockers}), kept_all_blockers
    )


# --------------------------------------------------------------------------------------------
# What is never the owner's to confirm
# --------------------------------------------------------------------------------------------


async def test_numbers_are_never_confirmable(services: FakeServices) -> None:
    text = f"{CLEAN_BODY}\n\n{WITH_NUMBER}\n\nWe paused 7 waves."
    post = await checked(services, text, *unsupported(WITH_NUMBER))
    assert post.derived_claims is not None
    assert {(f.code, f.overridable) for f in blocking(post.derived_claims.findings)} == {
        (UNSUPPORTED_CLAIM, False),
        ("unsupported-number", False),
    }
    with pytest.raises(ClaimRefused) as number_claim:
        confirm_claim(post, field="displayText", quote=WITH_NUMBER, now=STAMP)
    assert (number_claim.value.code, number_claim.value.status) == ("claim_not_confirmable", 422)
    with pytest.raises(ClaimRefused) as number:
        confirm_claim(post, field="displayText", quote="7", now=STAMP)
    assert (number.value.code, number.value.status) == ("claim_not_flagged", 422)
    # A confirmation written some other way does not count either.
    forged = post.model_copy(
        update={
            "claim_confirmations": [
                ClaimConfirmation(
                    field="displayText", quote_sha256=sha256_hex(q), confirmed_at=STAMP
                )
                for q in (WITH_NUMBER, "7")
            ]
        }
    )
    assert failing_checks(forged) == ["derived_claims"]


async def test_other_claims_blockers_stay_after_confirming(services: FakeServices) -> None:
    missing = "story-0193f0000000000000000000dead"
    post = await checked(
        services,
        f"{CLEAN_BODY}\n\n{FIRST}",
        *unsupported(FIRST),
        story_ids=[STORY_ID, missing],
    )
    assert post.derived_claims is not None
    assert "source-missing" in {f.code for f in post.derived_claims.findings}
    after = confirmed(post, FIRST)
    assert failing_checks(after) == ["derived_claims"]
    # A check that could not run has nothing to confirm.
    await seed_settings(services, ai_use_confirmed=False)
    closed = await check_post(
        services, post_with(f"{CLEAN_BODY}\n\n{FIRST}"), origin="owner", job_id=None
    )
    assert closed.derived_claims is not None
    assert {f.code for f in blocking(closed.derived_claims.findings)} == {"ai-use-not-confirmed"}
    with pytest.raises(ClaimRefused) as refused:
        confirm_claim(closed, field="displayText", quote=FIRST, now=STAMP)
    assert refused.value.code == "claim_not_flagged"


# --------------------------------------------------------------------------------------------
# The route
# --------------------------------------------------------------------------------------------


async def stored_checked(services: FakeServices, text: str, *claims: ClaimCheck) -> Post:
    """A stored native draft whose checks ran (the checker answers ``claims``)."""
    await seed_settings(services)
    await usable_story(services, STORY_ID)
    post = post_with(text)
    await upsert_doc(services.store, post)
    runner(services).add(Task.FACT_CHECK, claims_reply(*claims))
    assert await check_and_save(services, post.id, origin="owner", job_id="job-test")
    return (await read_doc(services.store, Post, post.id)).doc


async def etag_of(client: httpx.AsyncClient, post_id: str, headers: dict[str, str]) -> str:
    response = await client.get(f"/api/posts/{post_id}", headers=headers)
    assert response.status_code == 200, response.text
    return cast(str, response.json()["etag"])


def problem(response: httpx.Response) -> dict[str, Any]:
    return cast(dict[str, Any], response.json())


async def test_the_owner_confirms_flagged_sentences_then_approves(
    client: httpx.AsyncClient,
    services: FakeServices,
    read_headers: dict[str, str],
    write_headers: dict[str, str],
    caplog: pytest.LogCaptureFixture,
) -> None:
    post = await stored_checked(
        services, f"{CLEAN_BODY}\n\n{FIRST} {SECOND}", *unsupported(FIRST, SECOND)
    )
    url = f"/api/posts/{post.id}"
    etag = await etag_of(client, post.id, read_headers)
    refused = await client.post(
        f"{url}/approve", json={"slot": TUESDAY}, headers={**write_headers, "If-Match": etag}
    )
    assert (refused.status_code, problem(refused)["code"]) == (409, "checks_failing")
    assert problem(refused)["failing"] == ["derived_claims"]

    with caplog.at_level(logging.INFO, logger="blogwriter.linkedin.posts"):
        first = await client.post(
            f"{url}/claims/confirm",
            json={"field": "displayText", "quote": FIRST},
            headers={**write_headers, "If-Match": etag},
        )
    assert first.status_code == 200, first.text
    item = first.json()["item"]
    assert item["status"] == "draft"
    assert item["claimConfirmations"] == [
        {"field": "displayText", "quoteSha256": sha256_hex(FIRST), "confirmedAt": STAMP}
    ]
    assert first.headers["ETag"] == first.json()["etag"] != etag
    events = [r for r in caplog.records if r.getMessage() == "posts_claim_confirmed"]
    assert [getattr(r, "post_id", None) for r in events] == [post.id]
    assert all(FIRST not in str(vars(r)) for r in caplog.records)

    still = await client.post(
        f"{url}/approve",
        json={"slot": TUESDAY},
        headers={**write_headers, "If-Match": first.json()["etag"]},
    )
    assert (still.status_code, problem(still)["failing"]) == (409, ["derived_claims"])

    # The field defaults to the post text.
    second = await client.post(
        f"{url}/claims/confirm",
        json={"quote": SECOND},
        headers={**write_headers, "If-Match": first.json()["etag"]},
    )
    assert second.status_code == 200, second.text
    assert len(second.json()["item"]["claimConfirmations"]) == 2
    # Confirming again writes nothing.
    again = await client.post(
        f"{url}/claims/confirm",
        json={"quote": SECOND},
        headers={**write_headers, "If-Match": second.json()["etag"]},
    )
    assert again.status_code == 200, again.text
    assert again.json()["etag"] == second.json()["etag"]

    approved = await client.post(
        f"{url}/approve",
        json={"slot": TUESDAY},
        headers={**write_headers, "If-Match": again.json()["etag"]},
    )
    assert approved.status_code == 200, approved.text
    saved = (await read_doc(services.store, Post, post.id)).doc
    assert saved.status is PostStatus.APPROVED
    assert saved.approval is not None
    assert saved.approval.sha256 == saved.compute_approval_hash()
    assert saved.approval_current
    assert saved.derived_claims == post.derived_claims


async def test_confirm_refusals(
    client: httpx.AsyncClient,
    services: FakeServices,
    read_headers: dict[str, str],
    write_headers: dict[str, str],
) -> None:
    post = await stored_checked(
        services, f"{CLEAN_BODY}\n\n{FIRST}\n\n{WITH_NUMBER}", *unsupported(FIRST, WITH_NUMBER)
    )
    url = f"/api/posts/{post.id}/claims/confirm"
    etag = await etag_of(client, post.id, read_headers)
    headers = {**write_headers, "If-Match": etag}

    missing = await client.post(url, json={"quote": FIRST}, headers=write_headers)
    assert (missing.status_code, problem(missing)["code"]) == (428, "if_match_required")
    stale = await client.post(
        url, json={"quote": FIRST}, headers={**write_headers, "If-Match": '"stale"'}
    )
    assert stale.status_code == 412
    assert problem(stale)["current"]["etag"] == etag
    number = await client.post(url, json={"quote": WITH_NUMBER}, headers=headers)
    assert (number.status_code, problem(number)["code"]) == (422, "claim_not_confirmable")
    unknown = await client.post(url, json={"quote": "Not in the post."}, headers=headers)
    assert (unknown.status_code, problem(unknown)["code"]) == (422, "claim_not_flagged")
    other_field = await client.post(
        url, json={"field": "documentTitle", "quote": FIRST}, headers=headers
    )
    assert (other_field.status_code, problem(other_field)["code"]) == (422, "claim_not_flagged")
    extra = await client.post(url, json={"quote": FIRST, "start": 0}, headers=headers)
    assert extra.status_code == 422
    assert (await read_doc(services.store, Post, post.id)).doc.claim_confirmations == []

    # After an edit the check no longer covers the text: run it again first.
    edit = await client.put(
        f"/api/posts/{post.id}",
        json={"displayText": f"{CLEAN_BODY}\n\n{FIRST}\n\nA new closing line."},
        headers=headers,
    )
    assert edit.status_code == 200, edit.text
    after_edit = await client.post(
        url, json={"quote": FIRST}, headers={**write_headers, "If-Match": edit.json()["etag"]}
    )
    assert (after_edit.status_code, problem(after_edit)["code"]) == (409, "claims_check_stale")

    # States the transport owns are read-only.
    kit = post.model_copy(
        update={"id": "post-0193f0000000000000000000beef", "status": PostStatus.KIT}
    )
    await upsert_doc(services.store, kit)
    read_only = await client.post(
        f"/api/posts/{kit.id}/claims/confirm",
        json={"quote": FIRST},
        headers={**write_headers, "If-Match": await etag_of(client, kit.id, read_headers)},
    )
    assert (read_only.status_code, problem(read_only)["code"]) == (409, "read_only_state")
