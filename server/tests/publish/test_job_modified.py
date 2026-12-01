"""The honest modified date (``contentModifiedAt``): the first publication, then only republishes
whose content changed and that the owner did not mark minor; a correction note alone, a minor
fix and the search metadata leave it where it was; an auto-publish is never minor."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import Any

import pytest

from blogwriter.articles import owner_save, transition
from blogwriter.core.testing import asgi_client
from blogwriter.db import Store
from blogwriter.domain.articles import Article, PublishState, VetoNotice
from blogwriter.domain.base import to_iso
from blogwriter.domain.docstore import read_doc, save_singleton, update_doc
from blogwriter.domain.jobtypes import PUBLISH_ARTICLE, PublishInput, publish_job_id
from blogwriter.domain.settings import AutonomySettings, Calibration, JudgeCalibration
from blogwriter.domain.states import ArticleStatus
from blogwriter.domain.testing import sample_document
from blogwriter.publish.contract import validate_published_doc
from blogwriter.publish.document import contract_time
from blogwriter.publish.state import content_modified_at
from blogwriter.publish.testing import (
    PublishHarness,
    article_body,
    make_harness,
    owner_headers,
    passing_report,
    publish_app,
    seed_article,
)

S = ArticleStatus
SLUG = "scope-every-tool-call"
MONDAY = datetime(2026, 11, 30, 14, 0, tzinfo=UTC)
TUESDAY = MONDAY + timedelta(days=1)
WEDNESDAY = MONDAY + timedelta(days=2)


@pytest.fixture
def harness() -> PublishHarness:
    return make_harness()


async def article_of(store: Store, article_id: str) -> Article:
    return (await read_doc(store, Article, article_id)).doc


async def live_doc(store: Store) -> dict[str, Any]:
    return (await store.read("published-blogs", SLUG)).body


async def publish_first(harness: PublishHarness, article: Article) -> None:
    etag = (await read_doc(harness.services.store, Article, article.id)).etag
    async with asgi_client(publish_app(harness)) as client:
        response = await client.post(
            f"/api/articles/{article.id}/approve", json={}, headers=owner_headers(etag)
        )
    assert response.status_code == 200, response.text
    harness.services.clock.set(MONDAY)
    job = await harness.run_job(response.json()["jobId"])
    assert job.status == "succeeded", job.error


async def republish(
    harness: PublishHarness, article_id: str, *, at: datetime, extra: str | None, minor: bool
) -> dict[str, Any]:
    """A correction published now: back to review, ``extra`` appended to the body (``None``:
    no edit), gates again, publish-now with a note and ``minor``. Returns the job input."""
    services = harness.services
    store = services.store
    services.clock.set(at)
    await transition(store, article_id, S.IN_REVIEW, actor="owner", now=at)
    if extra is not None:
        current = await read_doc(store, Article, article_id)
        await owner_save(
            store,
            article_id,
            if_match=current.etag,
            base_version=current.doc.version,
            meta=current.doc.meta,
            markdown=article_body(extra=extra),
            now=at,
        )

    def gated(doc: Article) -> Article:
        return doc.model_copy(update={"gates": passing_report(doc, at=to_iso(at))})

    await update_doc(store, Article, article_id, gated)
    etag = (await read_doc(store, Article, article_id)).etag
    body = {"correctionNote": "Credited the OWASP project.", "minor": minor}
    async with asgi_client(publish_app(harness)) as client:
        response = await client.post(
            f"/api/articles/{article_id}/publish-now", json=body, headers=owner_headers(etag)
        )
    assert response.status_code == 200, response.text
    job = await harness.run_job(response.json()["jobId"])
    assert job.status == "succeeded", job.error
    assert isinstance(job.input, dict)
    return job.input


# --------------------------------------------------------------------------------------------
# The rule
# --------------------------------------------------------------------------------------------


def test_the_rule_moves_only_for_a_changed_content_that_is_not_minor() -> None:
    published, modified = to_iso(MONDAY), to_iso(MONDAY + timedelta(hours=5))
    base = sample_document(Article, markdown="Body.\n")
    sha = base.compute_sha256()
    live = base.model_copy(
        update={
            "publish": PublishState(
                published_at=published, content_modified_at=modified, last_published_sha256=sha
            )
        }
    )
    edited = live.model_copy(update={"markdown": "Body, corrected.\n"})
    assert content_modified_at(base, TUESDAY, minor=False) == to_iso(TUESDAY)  # first publication
    assert content_modified_at(base, TUESDAY, minor=True) == to_iso(TUESDAY)
    assert content_modified_at(edited, TUESDAY, minor=False) == to_iso(TUESDAY)
    assert content_modified_at(edited, TUESDAY, minor=True) == modified
    assert content_modified_at(live, TUESDAY, minor=False) == modified  # same content
    searchable = live.model_copy(
        update={"meta": live.meta.model_copy(update={"seo_title": "Entra ID: a search title"})}
    )
    assert content_modified_at(searchable, TUESDAY, minor=False) == modified  # not content
    untracked = edited.model_copy(
        update={"publish": live.publish.model_copy(update={"content_modified_at": None})}
    )
    assert content_modified_at(untracked, TUESDAY, minor=True) == published
    unfinished = edited.model_copy(  # a first publication that wrote its page, then failed
        update={"publish": live.publish.model_copy(update={"last_published_sha256": None})}
    )
    assert content_modified_at(unfinished, TUESDAY, minor=False) == modified


# --------------------------------------------------------------------------------------------
# Through the publish job
# --------------------------------------------------------------------------------------------


async def test_the_first_publication_is_the_content_modified_date(
    harness: PublishHarness,
) -> None:
    services = harness.services
    article = await seed_article(services)
    await publish_first(harness, article)
    stored = await article_of(services.store, article.id)
    assert stored.publish.content_modified_at == stored.publish.published_at == to_iso(MONDAY)
    doc = await live_doc(services.store)
    assert doc["contentModifiedAt"] == doc["publishedAt"] == "2026-11-30T14:00:00Z"
    assert validate_published_doc(doc, now=MONDAY + timedelta(hours=1)) == []


async def test_a_changed_content_moves_it_unless_the_owner_marks_it_minor(
    harness: PublishHarness,
) -> None:
    services = harness.services
    article = await seed_article(services)
    await publish_first(harness, article)

    inputs = await republish(
        harness, article.id, at=TUESDAY, extra=" Then the mail tool.", minor=False
    )
    assert "minor" not in inputs  # left out when false: inputs serialize as before
    stored = await article_of(services.store, article.id)
    assert stored.publish.content_modified_at == to_iso(TUESDAY)
    doc = await live_doc(services.store)
    assert doc["contentModifiedAt"] == "2026-12-01T14:00:00Z"
    assert doc["publishedAt"] == "2026-11-30T14:00:00Z"
    assert doc["contentModifiedAt"] <= doc["updatedAt"]

    inputs = await republish(harness, article.id, at=WEDNESDAY, extra=" And a credit.", minor=True)
    assert inputs["minor"] is True
    stored = await article_of(services.store, article.id)
    assert stored.publish.content_modified_at == to_iso(TUESDAY)  # a minor fix: unchanged
    assert stored.publish.last_published_sha256 == stored.compute_sha256()
    doc = await live_doc(services.store)
    assert doc["contentModifiedAt"] == "2026-12-01T14:00:00Z"
    assert doc["updatedAt"] >= "2026-12-02T14:00:00Z"  # the write moved, the date did not
    assert [item["date"] for item in doc["corrections"]] == ["2026-12-01", "2026-12-02"]


async def test_a_republish_of_the_same_content_keeps_it(harness: PublishHarness) -> None:
    services = harness.services
    article = await seed_article(services)
    await publish_first(harness, article)
    await republish(harness, article.id, at=TUESDAY, extra=None, minor=False)
    stored = await article_of(services.store, article.id)
    assert stored.publish.content_modified_at == to_iso(MONDAY)
    assert stored.publish.last_published_at is not None
    assert stored.publish.last_published_at >= to_iso(TUESDAY)
    doc = await live_doc(services.store)
    assert doc["contentModifiedAt"] == doc["publishedAt"]
    assert doc["corrections"] == [{"date": "2026-12-01", "note": "Credited the OWASP project."}]


async def test_an_auto_publish_is_never_minor(harness: PublishHarness) -> None:
    services = harness.services
    store = services.store
    stamp = to_iso(services.clock.now())
    autonomy = AutonomySettings.default(stamp).model_copy(
        update={
            "auto_publish_enabled": True,
            "calibration": Calibration(clean_streak=6),
            "judge": JudgeCalibration(as_is_rate=0.95, sample_size=12, checked_at=stamp),
        }
    )
    await save_singleton(store, autonomy, if_match=None)
    notice = datetime(2026, 11, 27, 17, 0, tzinfo=UTC)
    published = to_iso(datetime(2026, 11, 2, 9, 0, tzinfo=UTC))
    article = await seed_article(
        services,
        status=S.APPROVED,
        publish=PublishState(
            slug=SLUG,
            live=True,
            published_at=published,
            content_modified_at=published,
            last_published_sha256="0" * 64,  # an older content went out last time
            publish_at=to_iso(MONDAY),
            auto=True,
        ),
        veto=VetoNotice(
            sent_at=to_iso(notice),
            delivered=True,
            receipt_at=to_iso(notice + timedelta(seconds=2)),
        ),
    )
    payload = PublishInput(
        article_id=article.id, version=1, publish_at=to_iso(MONDAY), auto=True, minor=True
    )
    job_id = publish_job_id(article.id, 1)
    await services.jobs.enqueue(PUBLISH_ARTICLE, payload.to_json(), job_id=job_id, run_after=MONDAY)
    services.clock.set(MONDAY)
    job = await harness.run_job(job_id)
    assert job.status == "succeeded", job.error
    stored = await article_of(store, article.id)
    assert stored.publish.content_modified_at == to_iso(MONDAY)
    doc = await live_doc(store)
    assert doc["contentModifiedAt"] == contract_time(MONDAY)
    assert doc["publishedAt"] == contract_time(published)


# --------------------------------------------------------------------------------------------
# The owner's minor choice is stored on the article
# --------------------------------------------------------------------------------------------


async def correct(harness: PublishHarness, article_id: str, *, at: datetime, extra: str) -> None:
    """Back to review, ``extra`` appended to the body and the gates passed again, at ``at``."""
    store = harness.services.store
    harness.services.clock.set(at)
    await transition(store, article_id, S.IN_REVIEW, actor="owner", now=at)
    current = await read_doc(store, Article, article_id)
    await owner_save(
        store,
        article_id,
        if_match=current.etag,
        base_version=current.doc.version,
        meta=current.doc.meta,
        markdown=article_body(extra=extra),
        now=at,
    )

    def gated(doc: Article) -> Article:
        return doc.model_copy(update={"gates": passing_report(doc, at=to_iso(at))})

    await update_doc(store, Article, article_id, gated)


async def post(harness: PublishHarness, article_id: str, action: str, body: object) -> str:
    """POST ``action`` as the Studio does and return the publish job's id."""
    etag = (await read_doc(harness.services.store, Article, article_id)).etag
    async with asgi_client(publish_app(harness)) as client:
        response = await client.post(
            f"/api/articles/{article_id}/{action}", json=body, headers=owner_headers(etag)
        )
    assert response.status_code == 200, response.text
    return str(response.json()["jobId"])


async def test_a_scheduled_minor_correction_published_now_stays_minor(
    harness: PublishHarness,
) -> None:
    """Approved as a minor fix for later, then "Publish now" (which does not ask again)."""
    services = harness.services
    article = await seed_article(services)
    await publish_first(harness, article)
    await correct(harness, article.id, at=TUESDAY, extra=" And a credit.")
    note = "Credited the OWASP project."
    scheduled = await post(
        harness,
        article.id,
        "approve",
        {"correctionNote": note, "minor": True, "publishAt": "2026-12-04T14:00:00Z"},
    )
    approved = await article_of(services.store, article.id)
    assert (approved.status, approved.publish.minor) == (S.APPROVED, True)

    job_id = await post(harness, article.id, "publish-now", {"overrideRateLimit": False})
    assert job_id != scheduled
    job = await harness.run_job(job_id)
    assert job.status == "succeeded", job.error
    assert isinstance(job.input, dict)
    assert job.input["minor"] is True
    stored = await article_of(services.store, article.id)
    assert stored.publish.content_modified_at == to_iso(MONDAY)  # kept: the owner said minor
    assert stored.publish.minor is None  # cleared once the publish is recorded
    assert "minor" not in stored.to_document()["publish"]
    assert (await live_doc(services.store))["contentModifiedAt"] == "2026-11-30T14:00:00Z"


async def test_publish_now_can_say_otherwise(harness: PublishHarness) -> None:
    services = harness.services
    article = await seed_article(services)
    await publish_first(harness, article)
    await correct(harness, article.id, at=TUESDAY, extra=" Then the mail tool.")
    body = {"correctionNote": "Added the mail tool.", "minor": True}
    await post(harness, article.id, "approve", {**body, "publishAt": "2026-12-04T14:00:00Z"})
    job = await harness.run_job(await post(harness, article.id, "publish-now", {"minor": False}))
    assert job.status == "succeeded", job.error
    stored = await article_of(services.store, article.id)
    assert stored.publish.content_modified_at == to_iso(TUESDAY)


async def test_a_retry_after_a_failed_minor_publish_stays_minor(harness: PublishHarness) -> None:
    services = harness.services
    article = await seed_article(services)
    await publish_first(harness, article)
    await correct(harness, article.id, at=TUESDAY, extra=" And a credit.")
    harness.portfolio.conclusion = "failure"
    body = {"correctionNote": "Credited the OWASP project.", "minor": True}
    failed = await harness.run_job(await post(harness, article.id, "publish-now", body))
    assert failed.error is not None
    assert failed.error.code == "build_failed"
    stored = await article_of(services.store, article.id)
    assert (stored.status, stored.publish.minor) == (S.PUBLISH_FAILED, True)

    harness.portfolio.conclusion = "success"
    services.clock.set(WEDNESDAY)
    retry = await post(harness, article.id, "publish-now", {"overrideRateLimit": False})
    retried = await harness.run_job(retry)  # "Retry publishing"
    assert retried.status == "succeeded", retried.error
    assert isinstance(retried.input, dict)
    assert retried.input["minor"] is True
    stored = await article_of(services.store, article.id)
    assert stored.status is S.PUBLISHED
    assert stored.publish.content_modified_at == to_iso(MONDAY)
    assert (await live_doc(services.store))["contentModifiedAt"] == "2026-11-30T14:00:00Z"


async def test_a_new_approval_never_inherits_an_old_choice(harness: PublishHarness) -> None:
    """From review the owner decides again: left out is not minor."""
    services = harness.services
    article = await seed_article(services)
    await publish_first(harness, article)
    await correct(harness, article.id, at=TUESDAY, extra=" And a credit.")
    body = {"correctionNote": "Credited the OWASP project.", "minor": True}
    await post(harness, article.id, "approve", {**body, "publishAt": "2026-12-04T14:00:00Z"})
    await transition(services.store, article.id, S.IN_REVIEW, actor="owner", now=TUESDAY)
    again = await post(harness, article.id, "publish-now", {"correctionNote": "Added a credit."})
    job = await harness.run_job(again)
    assert job.status == "succeeded", job.error
    assert isinstance(job.input, dict)
    assert "minor" not in job.input
    stored = await article_of(services.store, article.id)
    assert stored.publish.content_modified_at == to_iso(TUESDAY)


async def test_publish_now_never_takes_a_minor_choice_from_an_auto_approval(
    harness: PublishHarness,
) -> None:
    """Only an owner's approval leaves a choice to keep: an auto-publish is never minor, even
    when an older owner approval left the flag behind."""
    services = harness.services
    article = await seed_article(
        services,
        status=S.APPROVED,
        publish=PublishState(auto=True, minor=True, publish_at=to_iso(MONDAY)),
    )
    job = await services.jobs.get(await post(harness, article.id, "publish-now", {}))
    assert isinstance(job.input, dict)
    assert "minor" not in job.input
    stored = await article_of(services.store, article.id)
    assert (stored.publish.auto, stored.publish.minor) == (False, None)
