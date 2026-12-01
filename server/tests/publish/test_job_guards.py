"""Guards on a first publish (``publish.article``'s ``check`` step), which holds it (approved
-> in_review, ``lastError``, alert, push) when ``CadenceSettings.maxNewArticlesPerWeek``
articles already went live for the first time in the last 7 days or reserved to
(``publish_rate_limited``; the owner's ``overrideRateLimit`` lifts it for one publish) and when
it overlaps a live article or another first publish under way that no override of gate 4 covers
(``overlap_live_article``). Both are decided in one serialized step, the reservation in the
ledger of first publishes (``settings/first-publishes``): two first publishes due together never
both pass. Republishes and corrections are never held by either; the auto path never overrides
(``test_job_auto``)."""

from __future__ import annotations

import asyncio
import logging
from collections.abc import Awaitable, Callable, Mapping, Sequence
from datetime import UTC, datetime, timedelta
from typing import Any, override

import httpx
import pytest

from blogwriter.articles import owner_save, transition
from blogwriter.core.testing import asgi_client
from blogwriter.db import Doc, Filter, MemoryStore, OrderBy, Store
from blogwriter.domain.articles import (
    Article,
    GateName,
    GateOverride,
    GateResult,
    GateVerdict,
    PublishState,
)
from blogwriter.domain.base import to_iso
from blogwriter.domain.common import Finding
from blogwriter.domain.docstore import (
    read_doc,
    read_singleton,
    save_singleton,
    update_doc,
    update_singleton,
)
from blogwriter.domain.ports import RenderFailed
from blogwriter.domain.publishing import FirstPublish, FirstPublishLedger
from blogwriter.domain.settings import CadenceSettings
from blogwriter.domain.states import ArticleStatus
from blogwriter.domain.testing import FakeClock, make_services
from blogwriter.jobs import Job
from blogwriter.jobs.testing import DelegatingStore
from blogwriter.publish.overlap import FINDING_CODE, article_terms
from blogwriter.publish.rate import reserve_first_publish
from blogwriter.publish.recovery import after_cancel, after_quarantine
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
MONDAY = datetime(2026, 11, 30, 14, 0, tzinfo=UTC)
"""When an approval on the fake clock's Thursday publishes (the next article slot)."""
LIVE_SLUG = "per-call-scopes-for-agents"


@pytest.fixture
def harness() -> PublishHarness:
    return make_harness()


async def stored(store: Store, article_id: str) -> Article:
    return (await read_doc(store, Article, article_id)).doc


async def post(
    harness: PublishHarness, article: Article, action: str, body: dict[str, Any] | None = None
) -> httpx.Response:
    etag = (await read_doc(harness.services.store, Article, article.id)).etag
    async with asgi_client(publish_app(harness)) as client:
        return await client.post(
            f"/api/articles/{article.id}/{action}", json=body, headers=owner_headers(etag)
        )


async def publish(
    harness: PublishHarness, article: Article, action: str = "approve", **body: object
) -> Job:
    """Approve (or publish now) and run the publish job on Monday."""
    response = await post(harness, article, action, dict(body))
    assert response.status_code == 200, response.text
    harness.services.clock.set(max(MONDAY, harness.services.clock.now()))
    return await harness.run_job(str(response.json()["jobId"]))


async def first_published(
    harness: PublishHarness, at: datetime, *, status: ArticleStatus = S.PUBLISHED
) -> Article:
    """Another article, first published at ``at`` (it counts; nothing of it is on the site)."""
    slug = f"other-{int(at.timestamp())}-{status.value}"
    return await seed_article(
        harness.services,
        status=status,
        meta={"slug": slug, "title": f"Another subject {slug}"},
        publish=PublishState(slug=slug, live=True, published_at=to_iso(at)),
    )


async def reserve(
    harness: PublishHarness,
    article: Article,
    at: datetime,
    *,
    job_id: str | None = None,
    slug: str | None = None,
) -> FirstPublish:
    """``article``'s first publish, reserved at ``at`` (as its ``check`` step reserves it; under
    ``slug``, the one it had then, when given)."""
    reserved_slug = slug or article.meta.slug
    assert reserved_slug is not None
    terms = article_terms(article)
    entry = FirstPublish(
        article_id=article.id,
        job_id=job_id or f"publish-{article.id}-v00001",
        reserved_at=to_iso(at),
        slug=reserved_slug,
        title_words=sorted(terms.title),
        heading_words=sorted(terms.headings),
    )

    def add(ledger: FirstPublishLedger) -> FirstPublishLedger:
        return ledger.model_copy(update={"reservations": [*ledger.reservations, entry]})

    stamp = to_iso(harness.services.clock.now())
    await update_singleton(harness.services.store, FirstPublishLedger, add, now=stamp)
    return entry


async def reservations(harness: PublishHarness) -> list[FirstPublish]:
    stamp = to_iso(harness.services.clock.now())
    ledger, _ = await read_singleton(harness.services.store, FirstPublishLedger, now=stamp)
    return ledger.reservations


async def going_live(
    harness: PublishHarness,
    *,
    reserved_at: datetime | None = None,
    meta: dict[str, object] | None = None,
) -> Article:
    """Another article whose first publish is under way (``publishing`` under its run, page not
    written yet; the run's check step reserved it an hour before Monday's slot, or at
    ``reserved_at``)."""
    values = meta or {"slug": "under-way", "title": "Under way"}
    job_id = f"publish-{values['slug']}-run"
    article = await seed_article(
        harness.services,
        status=S.PUBLISHING,
        meta=values,
        publish=PublishState(job_id=job_id, last_operation="publish"),
    )
    await reserve(harness, article, reserved_at or MONDAY - timedelta(hours=1), job_id=job_id)
    return article


async def live_copy(harness: PublishHarness) -> None:
    """Another live article on the seeded article's subject (its title and headings)."""
    await harness.services.store.create(
        "published-blogs",
        {
            "id": LIVE_SLUG,
            "slug": LIVE_SLUG,
            "schemaVersion": 2,
            "status": "published",
            "title": "Scope every tool call, not every agent",
            "toc": [
                {"id": "why-scope-per-call", "text": "Why scope per call", "level": 2},
                {"id": "what-to-do-next", "text": "What to do next", "level": 2},
            ],
        },
    )


async def set_limit(harness: PublishHarness, limit: int) -> None:
    stamp = to_iso(harness.services.clock.now())
    cadence = CadenceSettings.default(stamp).model_copy(update={"max_new_articles_per_week": limit})
    await save_singleton(harness.services.store, cadence, if_match=None)


async def override_gate_4(harness: PublishHarness, article: Article, *refs: str) -> None:
    """The owner overrode gate 4 for overlaps with ``refs`` (as the gates reported them)."""
    stamp = to_iso(harness.services.clock.now())
    findings = [
        Finding(code=FINDING_CODE, severity="block", message="Overlaps.", ref=ref, overridable=True)
        for ref in refs
    ]
    originality = GateResult(
        gate=GateName.ORIGINALITY,
        verdict=GateVerdict.FAIL,
        findings=findings,
        ran_at=stamp,
        override=GateOverride(reason="A different angle: the incident runbook.", at=stamp),
    )

    def mutate(doc: Article) -> Article:
        report = passing_report(doc, at=stamp)
        results = [originality if r.gate is GateName.ORIGINALITY else r for r in report.results]
        return doc.model_copy(update={"gates": report.model_copy(update={"results": results})})

    await update_doc(harness.services.store, Article, article.id, mutate)


def alerts(caplog: pytest.LogCaptureFixture, kind: str) -> list[str]:
    return [
        str(getattr(record, "ref_id", ""))
        for record in caplog.records
        if record.getMessage() == "alert_event" and getattr(record, "alert_kind", "") == kind
    ]


class SlowStore(DelegatingStore):
    """Every read and write takes a few milliseconds, like a round trip to Cosmos, so the steps
    of two jobs that run at once interleave the way they do in production."""

    DELAY = 0.003

    @override
    async def read(self, container: str, id: str, *, partition_key: str | None = None) -> Doc:
        await asyncio.sleep(self.DELAY)
        return await super().read(container, id, partition_key=partition_key)

    @override
    async def find(
        self,
        container: str,
        filters: Sequence[Filter] = (),
        *,
        order_by: OrderBy | None = None,
        limit: int | None = None,
        partition_key: str | None = None,
        fields: Sequence[str] | None = None,
    ) -> list[Doc]:
        await asyncio.sleep(self.DELAY)
        return await super().find(
            container,
            filters,
            order_by=order_by,
            limit=limit,
            partition_key=partition_key,
            fields=fields,
        )

    @override
    async def create(self, container: str, body: Mapping[str, Any]) -> Doc:
        await asyncio.sleep(self.DELAY)
        return await super().create(container, body)

    @override
    async def replace(
        self, container: str, body: Mapping[str, Any], *, if_match: str | None = None
    ) -> Doc:
        await asyncio.sleep(self.DELAY)
        return await super().replace(container, body, if_match=if_match)


class TakenOverAfterReserving(DelegatingStore):
    """Right after the first reservation is written, a newer publish takes the article over (it
    names another job), as a publish-now does."""

    def __init__(self, inner: Store) -> None:
        super().__init__(inner)
        self.article_id: str | None = None
        self.taken_over = False

    async def _take_over(self, container: str, body: Mapping[str, Any]) -> None:
        if self.taken_over or self.article_id is None or container != "settings":
            return
        if body.get("id") != FirstPublishLedger.SINGLETON_ID or not body.get("reservations"):
            return
        self.taken_over = True
        raw = await self.inner.read("articles", self.article_id)
        publish = {**raw.body["publish"], "jobId": "publish-newer-run"}
        await self.inner.replace("articles", {**raw.body, "publish": publish}, if_match=raw.etag)

    @override
    async def create(self, container: str, body: Mapping[str, Any]) -> Doc:
        created = await super().create(container, body)
        await self._take_over(container, body)
        return created

    @override
    async def replace(
        self, container: str, body: Mapping[str, Any], *, if_match: str | None = None
    ) -> Doc:
        replaced = await super().replace(container, body, if_match=if_match)
        await self._take_over(container, body)
        return replaced


LIVE_PAGE: dict[str, Any] = {
    "id": LIVE_SLUG,
    "slug": LIVE_SLUG,
    "schemaVersion": 2,
    "status": "published",
    "title": "Scope every tool call, not every agent",
    "toc": [
        {"id": "why-scope-per-call", "text": "Why scope per call", "level": 2},
        {"id": "what-to-do-next", "text": "What to do next", "level": 2},
    ],
}
"""The page of an article on the seeded article's subject (its title and headings)."""


class PageLandsAfterFirstRead(DelegatingStore):
    """Another first publish's upsert step (its page, then its ``publishedAt``) completes right
    after the first query of the reservation, whatever it reads first."""

    def __init__(self, inner: Store) -> None:
        super().__init__(inner)
        self.other_id: str | None = None

    @override
    async def find(
        self,
        container: str,
        filters: Sequence[Filter] = (),
        *,
        order_by: OrderBy | None = None,
        limit: int | None = None,
        partition_key: str | None = None,
        fields: Sequence[str] | None = None,
    ) -> list[Doc]:
        found = await super().find(
            container,
            filters,
            order_by=order_by,
            limit=limit,
            partition_key=partition_key,
            fields=fields,
        )
        other_id, self.other_id = self.other_id, None
        if other_id is not None:
            await self.inner.upsert("published-blogs", LIVE_PAGE)

            def written(doc: Article) -> Article:
                publish = doc.publish.model_copy(
                    update={"slug": LIVE_SLUG, "live": True, "published_at": to_iso(MONDAY)}
                )
                return doc.model_copy(update={"publish": publish})

            await update_doc(self.inner, Article, other_id, written)
        return found


class AfterArticleQuery(DelegatingStore):
    """Runs ``action`` once, right after the reservation's ``nth`` query of the articles (1: the
    recent first publishes, 2: the runs the reserved articles name), as another job's step that
    lands between the reads would."""

    def __init__(self, inner: Store, nth: int) -> None:
        super().__init__(inner)
        self.nth = nth
        self.seen = 0
        self.action: Callable[[], Awaitable[None]] | None = None

    @override
    async def find(
        self,
        container: str,
        filters: Sequence[Filter] = (),
        *,
        order_by: OrderBy | None = None,
        limit: int | None = None,
        partition_key: str | None = None,
        fields: Sequence[str] | None = None,
    ) -> list[Doc]:
        found = await super().find(
            container,
            filters,
            order_by=order_by,
            limit=limit,
            partition_key=partition_key,
            fields=fields,
        )
        if container == "articles":
            self.seen += 1
            if self.seen == self.nth and self.action is not None:
                action, self.action = self.action, None
                await action()
        return found


def slow_harness() -> PublishHarness:
    return make_harness(make_services(store=SlowStore(MemoryStore()), clock=FakeClock()))


async def due_together(harness: PublishHarness, *articles: Article) -> list[Job]:
    """Approve ``articles`` for the default slot (each gets the same next article publish), then
    run the runner (two jobs at once) until every job is done."""
    job_ids: list[str] = []
    for article in articles:
        response = await post(harness, article, "approve", {})
        assert response.status_code == 200, response.text
        job_ids.append(str(response.json()["jobId"]))
    harness.services.clock.set(MONDAY)

    async def settled() -> bool:
        jobs = [await harness.job(job_id) for job_id in job_ids]
        return all(job.is_terminal for job in jobs)

    await harness.run_until(settled, within=60.0)
    return [await harness.job(job_id) for job_id in job_ids]


async def one_live_one_held(
    harness: PublishHarness, jobs: Sequence[Job], articles: Sequence[Article], code: str
) -> None:
    """Exactly one of the two went live; the other was held with ``code`` and gave its place."""
    store = harness.services.store
    statuses = [(await stored(store, article.id)).status for article in articles]
    assert sorted(status.value for status in statuses) == ["in_review", "published"], statuses
    live = statuses.index(S.PUBLISHED)
    held = 1 - live
    job = jobs[held]
    assert job.error is not None
    assert job.error.code == code
    current = await stored(store, articles[held].id)
    assert (current.last_error, current.publish.published_at) == (code, None)
    assert [item.article_id for item in await reservations(harness)] == [articles[live].id]
    pages = [doc.id for doc in await store.find("published-blogs")]
    assert pages == [articles[live].meta.slug]


async def assert_held(harness: PublishHarness, job: Job, article: Article, code: str) -> None:
    assert job.status == "failed"
    assert job.error is not None
    assert job.error.code == code
    current = await stored(harness.services.store, article.id)
    assert current.status is S.IN_REVIEW
    assert current.last_error == code
    assert current.publish.last_error == code
    assert current.publish.published_at is None
    assert harness.portfolio.runs == {}
    assert harness.services.notifier.sent[-1][0].title.startswith("Publish held: ")


# --------------------------------------------------------------------------------------------
# New articles per 7 days
# --------------------------------------------------------------------------------------------


async def test_the_third_new_article_in_seven_days_holds(
    harness: PublishHarness, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    await first_published(harness, MONDAY - timedelta(days=1))
    await first_published(harness, MONDAY - timedelta(days=6, hours=23))
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    await assert_held(harness, job, article, "publish_rate_limited")
    assert await harness.services.store.find("published-blogs") == []
    assert alerts(caplog, "needs_attention") == [article.id]


async def test_only_the_last_seven_days_count(harness: PublishHarness) -> None:
    await first_published(harness, MONDAY - timedelta(days=7, seconds=1))
    await first_published(harness, MONDAY - timedelta(days=2))
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error
    assert (await stored(harness.services.store, article.id)).status is S.PUBLISHED


async def test_an_article_that_was_unpublished_still_counts(harness: PublishHarness) -> None:
    await first_published(harness, MONDAY - timedelta(days=1), status=S.UNPUBLISHED)
    await first_published(harness, MONDAY - timedelta(days=3))
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    await assert_held(harness, job, article, "publish_rate_limited")


async def test_a_first_publish_under_way_counts(harness: PublishHarness) -> None:
    await first_published(harness, MONDAY - timedelta(days=1))
    await going_live(harness)
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    await assert_held(harness, job, article, "publish_rate_limited")
    assert [item.slug for item in await reservations(harness)] == ["under-way"]


async def test_a_first_publish_stranded_for_seven_days_no_longer_counts(
    harness: PublishHarness,
) -> None:
    """Stranded in ``publishing`` without a page (its job died for good): it counts through its
    reservation only, which expires with the window."""
    await set_limit(harness, 1)
    stranded = await going_live(harness, reserved_at=MONDAY - timedelta(days=7, seconds=1))
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error
    assert (await stored(harness.services.store, stranded.id)).status is S.PUBLISHING
    assert [item.article_id for item in await reservations(harness)] == [article.id]


async def test_a_published_article_counts_once_however_many_runs_reserved_it(
    harness: PublishHarness,
) -> None:
    await set_limit(harness, 2)
    other = await first_published(harness, MONDAY - timedelta(days=1))
    await reserve(harness, other, MONDAY - timedelta(days=1, minutes=5), job_id="publish-a-v00001")
    await reserve(harness, other, MONDAY - timedelta(days=1), job_id="publish-a-v00001-r1")
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error


async def test_a_rerun_of_the_check_does_not_count_its_own_reservation(
    harness: PublishHarness,
) -> None:
    """The step reserved, then the process died before the article moved on: the re-run
    replaces its reservation instead of counting it."""
    await set_limit(harness, 1)
    article = await seed_article(harness.services)
    response = await post(harness, article, "approve", {})
    assert response.status_code == 200, response.text
    job_id = str(response.json()["jobId"])
    await reserve(harness, article, MONDAY - timedelta(seconds=30), job_id=job_id)
    harness.services.clock.set(MONDAY)
    job = await harness.run_job(job_id)
    assert job.status == "succeeded", job.error
    reserved = await reservations(harness)
    assert [(item.article_id, item.job_id) for item in reserved] == [(article.id, job_id)]
    assert reserved[0].reserved_at == to_iso(MONDAY)


async def test_a_first_publish_that_fails_releases_its_place(harness: PublishHarness) -> None:
    await set_limit(harness, 1)
    render = harness.services.render
    assert render is not None
    render.fail_with = RenderFailed("mermaid_error")
    failed = await seed_article(harness.services)
    first = await publish(harness, failed)
    assert first.error is not None
    assert first.error.code == "render_mermaid_error"
    assert (await stored(harness.services.store, failed.id)).status is S.PUBLISH_FAILED
    assert await reservations(harness) == []

    render.fail_with = None
    other = await seed_article(
        harness.services,
        meta={"slug": "rotate-signing-keys", "title": "Rotate signing keys on every deploy"},
        body=article_body().replace("## Why scope per call", "## Why rotation matters"),
    )
    job = await publish(harness, other)
    assert job.status == "succeeded", job.error

    # A System retry of the failed run reserves again first: the place is taken now.
    await harness.services.jobs.retry(first.id)
    retried = await harness.run_job(first.id)
    assert retried.error is not None
    assert retried.error.code == "publish_rate_limited"
    current = await stored(harness.services.store, failed.id)
    assert current.status is S.PUBLISH_FAILED
    assert current.publish.last_error == "publish_rate_limited"
    assert current.publish.published_at is None
    assert [item.article_id for item in await reservations(harness)] == [other.id]


async def test_a_system_retry_of_a_failed_first_publish_reserves_again(
    harness: PublishHarness,
) -> None:
    render = harness.services.render
    assert render is not None
    render.fail_with = RenderFailed("mermaid_error")
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    assert job.status == "failed"
    assert await reservations(harness) == []
    render.fail_with = None
    await harness.services.jobs.retry(job.id)
    job = await harness.run_job(job.id)
    assert job.status == "succeeded", job.error
    assert (await stored(harness.services.store, article.id)).status is S.PUBLISHED
    assert [(item.article_id, item.job_id) for item in await reservations(harness)] == [
        (article.id, job.id)
    ]


async def test_a_reservation_whose_article_was_taken_over_is_released() -> None:
    """Reserved, then a newer publish took the article over before it moved to publishing (the
    step stops ``superseded``): the place goes back."""
    store = TakenOverAfterReserving(MemoryStore())
    harness = make_harness(make_services(store=store, clock=FakeClock()))
    await set_limit(harness, 1)
    article = await seed_article(harness.services)
    store.article_id = article.id
    response = await post(harness, article, "approve", {})
    harness.services.clock.set(MONDAY)
    job = await harness.run_job(str(response.json()["jobId"]))
    assert job.error is not None
    assert job.error.code == "superseded"
    assert store.taken_over
    assert await reservations(harness) == []


async def test_a_quarantined_run_that_reserved_gives_its_place_back(
    harness: PublishHarness,
) -> None:
    services = harness.services
    await set_limit(harness, 1)
    article = await seed_article(services)
    response = await post(harness, article, "approve", {})
    job_id = str(response.json()["jobId"])
    await reserve(harness, article, MONDAY, job_id=job_id)  # then the process kept crashing
    raw = await services.store.read("jobs", job_id)
    await services.store.replace("jobs", {**raw.body, "status": "quarantined"}, if_match=raw.etag)
    assert await after_quarantine(services, job_id) is None  # approved: nothing stranded
    assert await reservations(harness) == []


async def test_a_system_cancel_gives_the_place_back(harness: PublishHarness) -> None:
    """Cancelled from System after its check reserved, before the article moved on."""
    services = harness.services
    article = await seed_article(services)
    response = await post(harness, article, "approve", {})
    job_id = str(response.json()["jobId"])
    await reserve(harness, article, MONDAY, job_id=job_id)
    raw = await services.store.read("jobs", job_id)
    await services.store.replace("jobs", {**raw.body, "status": "cancelled"}, if_match=raw.etag)
    assert await after_cancel(services, job_id, wait_seconds=0) is None  # approved: not stranded
    assert await reservations(harness) == []


async def test_a_check_that_stops_gives_back_the_place_an_earlier_attempt_reserved(
    harness: PublishHarness,
) -> None:
    """An attempt reserved and died before the article moved; the next attempt holds before it
    reaches the ledger (the app was down past the publish time): the place goes back, so it
    blocks no one."""
    await set_limit(harness, 1)
    article = await seed_article(harness.services)
    response = await post(harness, article, "approve", {})
    job_id = str(response.json()["jobId"])
    await reserve(harness, article, MONDAY, job_id=job_id)
    harness.services.clock.set(MONDAY + timedelta(hours=2))
    job = await harness.run_job(job_id)
    await assert_held(harness, job, article, "publish_late")
    assert await reservations(harness) == []
    same_subject = await seed_article(harness.services, meta={"slug": LIVE_SLUG})
    job = await publish(harness, same_subject, "publish-now")
    assert job.status == "succeeded", job.error


@pytest.mark.parametrize("moved_on", ["back_to_review", "replaced"])
async def test_a_reservation_whose_run_no_longer_publishes_its_article_holds_nothing(
    harness: PublishHarness, moved_on: str
) -> None:
    """The run reserved, then was cancelled where no hook gives the place back (a pull back or a
    veto, which move the article back to review; a publish-now that replaced the run): the
    reservation stays in the ledger until it expires, but it is not in force: it neither counts
    nor is compared."""
    services = harness.services
    await set_limit(harness, 1)
    stuck = await seed_article(
        services,
        status=S.APPROVED,
        meta={"slug": LIVE_SLUG},
        publish=PublishState(job_id="publish-stuck-run", publish_at=to_iso(MONDAY)),
    )
    await reserve(harness, stuck, MONDAY - timedelta(minutes=5), job_id="publish-stuck-run")
    now = services.clock.now()
    if moved_on == "replaced":  # its new run has not reserved yet

        def replaced(doc: Article) -> Article:
            publish = doc.publish.model_copy(update={"job_id": "publish-stuck-run-r1"})
            return doc.model_copy(update={"publish": publish})

        await update_doc(services.store, Article, stuck.id, replaced)
    else:  # both move it back to review
        await transition(services.store, stuck.id, S.IN_REVIEW, actor="owner", now=now)
    article = await seed_article(services)  # the same subject, under the limit only without it
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error
    reserved = [item.article_id for item in await reservations(harness)]
    assert reserved == [stuck.id, article.id]


async def test_an_old_reservation_of_the_article_itself_is_never_compared_with_it(
    harness: PublishHarness,
) -> None:
    """An earlier run reserved it under the slug it had then and never gave the place back; the
    owner renamed it and approves again: it is not its own overlap (gate 4 could not name it),
    it does not count against itself, and the left-over reservation goes."""
    await set_limit(harness, 1)
    article = await seed_article(harness.services)  # scope-every-tool-call now
    await reserve(
        harness,
        article,
        MONDAY - timedelta(days=1),
        job_id="publish-old-run",
        slug="old-slug-for-scopes",
    )
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error
    reserved = [(item.article_id, item.job_id, item.slug) for item in await reservations(harness)]
    assert reserved == [(article.id, job.id, "scope-every-tool-call")]


async def test_a_publish_that_fails_after_writing_its_page_keeps_its_place(
    harness: PublishHarness,
) -> None:
    """The page went up (and with it ``publishedAt``, which may not be recorded yet when a
    failure stops the upsert itself): the article went live, so it keeps counting."""
    await set_limit(harness, 1)
    harness.portfolio.conclusion = "failure"
    article = await seed_article(harness.services)
    failed = await publish(harness, article)
    assert failed.error is not None
    assert failed.error.code == "build_failed"
    assert (await stored(harness.services.store, article.id)).status is S.PUBLISH_FAILED
    reserved = [(item.article_id, item.job_id) for item in await reservations(harness)]
    assert reserved == [(article.id, failed.id)]


async def test_an_unreadable_ledger_holds_every_first_publish_until_it_is_repaired(
    harness: PublishHarness, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    services = harness.services
    stamp = to_iso(services.clock.now())
    await services.store.create(
        "settings",
        {
            "id": FirstPublishLedger.SINGLETON_ID,
            "kind": FirstPublishLedger.KIND,
            "schemaVersion": 1,
            "createdAt": stamp,
            "updatedAt": stamp,
            "reservations": [{"articleId": "art-x", "slug": "Not A Slug"}],
        },
    )
    article = await seed_article(services)
    job = await publish(harness, article)
    await assert_held(harness, job, article, "ledger_unreadable")
    assert alerts(caplog, "needs_attention") == [article.id]
    # The documented repair: delete the ledger; the next first publish starts a new one.
    await services.store.delete("settings", FirstPublishLedger.SINGLETON_ID)
    job = await publish(harness, article, "publish-now")
    assert job.status == "succeeded", job.error
    assert [item.article_id for item in await reservations(harness)] == [article.id]


async def test_the_owner_sets_the_limit(harness: PublishHarness) -> None:
    await set_limit(harness, 1)
    await first_published(harness, MONDAY - timedelta(days=1))
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    await assert_held(harness, job, article, "publish_rate_limited")

    more = make_harness()
    await set_limit(more, 3)
    await first_published(more, MONDAY - timedelta(days=1))
    await first_published(more, MONDAY - timedelta(days=2))
    job = await publish(more, await seed_article(more.services))
    assert job.status == "succeeded", job.error


async def test_the_owner_lifts_the_limit_for_one_publish(harness: PublishHarness) -> None:
    await first_published(harness, MONDAY - timedelta(days=1))
    await first_published(harness, MONDAY - timedelta(days=2))
    article = await seed_article(harness.services)
    job = await publish(harness, article, overrideRateLimit=True)
    assert job.status == "succeeded", job.error
    assert isinstance(job.input, dict)
    assert job.input["overrideRateLimit"] is True
    assert (await stored(harness.services.store, article.id)).status is S.PUBLISHED
    reserved = await reservations(harness)
    assert [(item.article_id, item.rate_limit_overridden) for item in reserved] == [
        (article.id, True)
    ]


async def test_a_held_article_goes_out_with_publish_now_past_the_limit(
    harness: PublishHarness,
) -> None:
    await first_published(harness, MONDAY - timedelta(days=1))
    await first_published(harness, MONDAY - timedelta(days=2))
    article = await seed_article(harness.services)
    held = await publish(harness, article)
    await assert_held(harness, held, article, "publish_rate_limited")
    again = await publish(harness, article, "publish-now")  # still over the limit
    await assert_held(harness, again, article, "publish_rate_limited")
    job = await publish(harness, article, "publish-now", overrideRateLimit=True)
    assert job.status == "succeeded", job.error
    current = await stored(harness.services.store, article.id)
    assert current.status is S.PUBLISHED
    assert current.last_error is None


async def test_two_first_publishes_due_together_never_both_pass_the_limit() -> None:
    """Approved in one week for the same slot, both jobs check at the same moment: the count and
    the claim are one step, so the second counts the first."""
    harness = slow_harness()
    await set_limit(harness, 1)
    first = await seed_article(harness.services)
    second = await seed_article(
        harness.services,
        meta={"slug": "rotate-signing-keys", "title": "Rotate signing keys on every deploy"},
        body=article_body().replace("## Why scope per call", "## Why rotation matters"),
    )
    jobs = await due_together(harness, first, second)
    await one_live_one_held(harness, jobs, [first, second], "publish_rate_limited")


# --------------------------------------------------------------------------------------------
# Overlap with live articles and first publishes under way
# --------------------------------------------------------------------------------------------


async def test_a_first_publish_that_overlaps_a_live_article_holds(
    harness: PublishHarness,
) -> None:
    await live_copy(harness)  # went live after the gates ran: the report does not name it
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    await assert_held(harness, job, article, "overlap_live_article")
    published = await harness.services.store.find("published-blogs")
    assert [doc.id for doc in published] == [LIVE_SLUG]


async def test_an_overlap_the_owner_overrode_gate_4_for_goes_out(harness: PublishHarness) -> None:
    await live_copy(harness)
    article = await seed_article(harness.services)
    await override_gate_4(harness, article, "another-live-article")
    job = await publish(harness, article)
    await assert_held(harness, job, article, "overlap_live_article")  # not this overlap

    await override_gate_4(harness, article, LIVE_SLUG)
    job = await publish(harness, article, "publish-now")
    assert job.status == "succeeded", job.error
    assert (await stored(harness.services.store, article.id)).status is S.PUBLISHED


@pytest.mark.parametrize("page_lands", [False, True])
async def test_a_first_publish_whose_page_lands_mid_decision_is_still_compared(
    page_lands: bool,
) -> None:
    """The other article's upsert writes its page, then its ``publishedAt``. Read the recent
    first publishes first and the live pages second, and it is seen whenever that happens: as a
    reservation under way before, as a live page after (it is never in the one read and missing
    from the other)."""
    store = PageLandsAfterFirstRead(MemoryStore())
    harness = make_harness(make_services(store=store, clock=FakeClock()))
    article = await seed_article(harness.services)
    other = await going_live(harness, meta={"slug": LIVE_SLUG})
    store.other_id = other.id if page_lands else None
    decision = await reserve_first_publish(
        store, article, job_id="publish-mine", now=MONDAY, limit=7, override=False
    )
    assert decision.hold == "overlap_live_article"
    assert store.other_id is None


async def test_a_first_publish_that_finishes_mid_decision_still_counts() -> None:
    """Another first publish records its ``publishedAt`` and leaves ``publishing`` right after
    the count was read: its reservation still holds its place (its article names the run and has
    gone live), so the limit holds."""
    store = AfterArticleQuery(MemoryStore(), nth=1)
    harness = make_harness(make_services(store=store, clock=FakeClock()))
    article = await seed_article(harness.services)
    other = await going_live(harness)

    async def finished() -> None:
        def published(doc: Article) -> Article:
            publish = doc.publish.model_copy(
                update={"slug": "under-way", "live": True, "published_at": to_iso(MONDAY)}
            )
            return doc.model_copy(update={"status": S.PUBLISHED, "publish": publish})

        await update_doc(store.inner, Article, other.id, published)

    store.seen, store.action = 0, finished
    decision = await reserve_first_publish(
        store, article, job_id="publish-mine", now=MONDAY, limit=1, override=False
    )
    assert store.action is None
    assert decision.hold == "publish_rate_limited"


async def test_a_run_that_replaced_another_mid_decision_still_counts() -> None:
    """A publish-now replaces another article's run right after the runs were read, and the new
    run reserves first: that reservation was not in the ledger as read, so its run is current
    and it holds its place."""
    store = AfterArticleQuery(MemoryStore(), nth=2)
    harness = make_harness(make_services(store=store, clock=FakeClock()))
    article = await seed_article(harness.services)
    other = await going_live(harness)
    [old] = await reservations(harness)
    newer = "publish-under-way-newer-run"

    async def replaced() -> None:
        def names(doc: Article) -> Article:
            return doc.model_copy(
                update={"publish": doc.publish.model_copy(update={"job_id": newer})}
            )

        await update_doc(store.inner, Article, other.id, names)
        entry = old.model_copy(update={"job_id": newer, "reserved_at": to_iso(MONDAY)})

        def swap(ledger: FirstPublishLedger) -> FirstPublishLedger:
            return ledger.model_copy(update={"reservations": [entry]})

        await update_singleton(store.inner, FirstPublishLedger, swap, now=to_iso(MONDAY))

    store.seen, store.action = 0, replaced
    decision = await reserve_first_publish(
        store, article, job_id="publish-mine", now=MONDAY, limit=1, override=False
    )
    assert store.action is None
    assert decision.hold == "publish_rate_limited"


async def test_two_overlapping_drafts_due_together_never_both_go_live() -> None:
    """Neither is live when the other checks, so only the ledger shows the one under way."""
    harness = slow_harness()
    first = await seed_article(harness.services)
    second = await seed_article(harness.services, meta={"slug": LIVE_SLUG})  # the same subject
    jobs = await due_together(harness, first, second)
    await one_live_one_held(harness, jobs, [first, second], "overlap_live_article")


async def test_a_first_publish_under_way_is_compared_and_an_override_can_name_it(
    harness: PublishHarness,
) -> None:
    await going_live(harness, reserved_at=MONDAY - timedelta(minutes=5), meta={"slug": LIVE_SLUG})
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    await assert_held(harness, job, article, "overlap_live_article")

    await override_gate_4(harness, article, LIVE_SLUG)
    job = await publish(harness, article, "publish-now")
    assert job.status == "succeeded", job.error
    assert (await stored(harness.services.store, article.id)).status is S.PUBLISHED


async def test_a_reserved_article_that_went_live_and_down_again_is_not_under_way(
    harness: PublishHarness,
) -> None:
    """Once its page was written it is compared as a live document, so not at all after an
    unpublish (it still counts toward the limit)."""
    gone = await seed_article(
        harness.services,
        status=S.UNPUBLISHED,
        meta={"slug": LIVE_SLUG},
        publish=PublishState(slug=LIVE_SLUG, published_at=to_iso(MONDAY - timedelta(days=1))),
    )
    await reserve(harness, gone, MONDAY - timedelta(days=1, minutes=5))
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error


# --------------------------------------------------------------------------------------------
# Never for a republish or a correction
# --------------------------------------------------------------------------------------------


async def test_corrections_are_never_limited_or_compared(harness: PublishHarness) -> None:
    services = harness.services
    store = services.store
    article = await seed_article(services)
    assert (await publish(harness, article)).status == "succeeded"
    services.clock.set(MONDAY + timedelta(days=1))
    await first_published(harness, MONDAY - timedelta(hours=1))
    await first_published(harness, MONDAY + timedelta(hours=1))
    await live_copy(harness)

    now = services.clock.now()
    await transition(store, article.id, S.IN_REVIEW, actor="owner", now=now)
    found = await read_doc(store, Article, article.id)
    await owner_save(
        store,
        article.id,
        if_match=found.etag,
        base_version=found.doc.version,
        meta=found.doc.meta,
        markdown=article_body(extra=" Corrected."),
        now=now,
    )

    def gated(doc: Article) -> Article:
        return doc.model_copy(update={"gates": passing_report(doc, at=to_iso(now))})

    await update_doc(store, Article, article.id, gated)
    job = await publish(harness, article, "publish-now", correctionNote="Fixed the example.")
    assert job.status == "succeeded", job.error
    current = await stored(store, article.id)
    assert current.status is S.PUBLISHED
    assert current.publish.published_at == to_iso(MONDAY)  # the first publication
