"""``POST /api/articles/{id}/rerender`` and ``publish.rerender``: a live article rendered again in
place (no new version, no correction note, no calibration record, no status change; only what a
render produces is replaced on the live page), with the route's refusals, the superseded,
page-mismatch and text guards, the restart-safe upsert, the site refresh and IndexNow (skipped
when nothing changed), and the dry run into the staging container."""

from __future__ import annotations

import dataclasses
import json
import logging
from collections.abc import AsyncIterator, Awaitable, Callable, Mapping, Sequence
from datetime import UTC, datetime, timedelta
from typing import Any, Final, override

import httpx
import pytest

from blogwriter.articles import transition
from blogwriter.core.testing import (
    OTHER_OID,
    OWNER_OID,
    asgi_client,
    make_settings,
    principal_headers,
    write_headers,
)
from blogwriter.db import Doc, MemoryStore, Store, StoreUnavailable
from blogwriter.domain.articles import Article
from blogwriter.domain.base import to_iso
from blogwriter.domain.common import MediaRef
from blogwriter.domain.docstore import read_doc, update_doc
from blogwriter.domain.jobtypes import PUBLISH_RERENDER, RerenderInput, rerender_job_id
from blogwriter.domain.states import ArticleStatus
from blogwriter.domain.testing import FakeClock, FakeServices, make_services
from blogwriter.jobs import Job
from blogwriter.jobs.testing import DelegatingStore
from blogwriter.publish import jobs as jobs_module
from blogwriter.publish.assets import PreparedAssets
from blogwriter.publish.contract import validate_published_doc
from blogwriter.publish.document import contract_time, tombstone
from blogwriter.publish.indexnow import INDEXNOW_ENDPOINT
from blogwriter.publish.renderer import RenderedArticle
from blogwriter.publish.rerender import (
    RENDERED_FIELDS,
    RenderSuperseded,
    TextChanged,
    carries_render,
    merge_render,
    render_digest,
    same_text,
    text_drift,
)
from blogwriter.publish.settings import PublishSettings
from blogwriter.publish.site import LocalSiteClient
from blogwriter.publish.testing import (
    SITE,
    TEST_INDEXNOW_KEY,
    PublishHarness,
    make_harness,
    make_publish_settings,
    owner_headers,
    owner_hero,
    publish_app,
    seed_article,
)

S = ArticleStatus
SLUG: Final = "scope-every-tool-call"
ARTICLE_URL: Final = f"{SITE}/blog/{SLUG}"
UPSTREAM: Final = "http://127.0.0.1:3000"
MONDAY: Final = datetime(2026, 11, 30, 14, 0, tzinfo=UTC)
"""The first publication."""
LATER: Final = datetime(2026, 12, 3, 9, 30, tzinfo=UTC)
"""When the owner asks for the re-render."""
NEW_SVG: Final = (
    b'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360">'
    b'<rect width="640" height="360"/></svg>'
)
"""What the diagram renderer draws after its change (a new layout)."""
LIVE_STATIC: Final = frozenset({*RENDERED_FIELDS, "updatedAt"})
"""Fields a re-render may change on the live page; everything else stays."""
DIAGRAM_ALT: Final = 'alt="Flowchart: Agent → Gateway → Tool"'
"""The article's diagram as the live page describes it (derived from its source)."""


# --------------------------------------------------------------------------------------------
# Fakes and helpers
# --------------------------------------------------------------------------------------------


class FakeSite:
    """The portfolio server in this replica: pages rendered from ``published-blogs`` as of its
    last revalidation. ``before_page`` runs once before the next page is served (a concurrent
    writer)."""

    def __init__(self) -> None:
        self.store: Store | None = None
        self.pages: dict[str, tuple[int, str]] = {}
        self.revalidated: list[list[str]] = []
        self.before_page: Callable[[], Awaitable[None]] | None = None

    async def handle(self, request: httpx.Request) -> httpx.Response:
        if request.method == "POST" and request.url.path == "/_bw/revalidate":
            body: Any = json.loads(request.content)
            self.revalidated.append(list(body["slugs"]))
            await self.render()
            return httpx.Response(200, json={"revalidated": body["slugs"]})
        if request.method == "GET" and request.url.path.startswith("/blog/"):
            hook, self.before_page = self.before_page, None
            if hook is not None:
                await hook()
            status, page = self.pages.get(request.url.path[len("/blog/") :], (404, "Not Found"))
            return httpx.Response(status, text=page)
        return httpx.Response(404)

    async def render(self) -> None:
        assert self.store is not None
        self.pages = {}
        for doc in await self.store.find("published-blogs"):
            if doc.body.get("status") == "published":
                marker = doc.body["updatedAt"]
                self.pages[doc.id] = (
                    200,
                    f'<html><head><meta name="bw-updated-at" content="{marker}"></head>'
                    f"<body>{doc.body.get('htmlContent', '')}</body></html>",
                )

    def client(self, settings: PublishSettings) -> LocalSiteClient:
        return LocalSiteClient.from_settings(settings, transport=httpx.MockTransport(self.handle))


class HookedStore(DelegatingStore):
    """Runs ``on_read`` / ``on_replace`` once before the next read or replace of a live page (a
    concurrent writer), and loses the response of a replace when ``lose_replace`` is set (a
    crash right after the write)."""

    def __init__(self, inner: Store) -> None:
        super().__init__(inner)
        self.on_read: Callable[[], Awaitable[None]] | None = None
        self.on_replace: Callable[[], Awaitable[None]] | None = None
        self.lose_replace = False
        self.page_replaces = 0

    @override
    async def read(self, container: str, id: str, *, partition_key: str | None = None) -> Doc:
        if container == "published-blogs" and self.on_read is not None:
            hook, self.on_read = self.on_read, None
            await hook()
        return await super().read(container, id, partition_key=partition_key)

    @override
    async def replace(
        self, container: str, body: Mapping[str, Any], *, if_match: str | None = None
    ) -> Doc:
        if container != "published-blogs":
            return await super().replace(container, body, if_match=if_match)
        if self.on_replace is not None:
            hook, self.on_replace = self.on_replace, None
            await hook()
        written = await super().replace(container, body, if_match=if_match)
        self.page_replaces += 1
        if self.lose_replace:
            self.lose_replace = False
            raise StoreUnavailable("response lost")
        return written


def local_settings(**overrides: object) -> PublishSettings:
    """The portfolio runs in this replica (``BW_PUBLISH_SITE_UPSTREAM``), IndexNow is on."""
    values: dict[str, object] = {
        "site_upstream": UPSTREAM,
        "portfolio_repository": None,
        "portfolio_workflow": None,
        "portfolio_token": None,
        "preview_workflow": None,
        "indexnow_key": TEST_INDEXNOW_KEY,
    }
    values.update(overrides)
    return make_publish_settings(**values)


@pytest.fixture
def store() -> HookedStore:
    return HookedStore(MemoryStore())


@pytest.fixture
def site() -> FakeSite:
    return FakeSite()


@pytest.fixture
def harness(store: HookedStore, site: FakeSite) -> PublishHarness:
    services = make_services(store=store, clock=FakeClock())
    site.store = services.store
    return make_harness(services, settings=local_settings(), site=site.client)


@pytest.fixture
async def client(harness: PublishHarness) -> AsyncIterator[httpx.AsyncClient]:
    async with asgi_client(publish_app(harness)) as http:
        yield http


async def etag_of(store: Store, article_id: str) -> str:
    return (await read_doc(store, Article, article_id)).etag


async def published(
    harness: PublishHarness, client: httpx.AsyncClient, *, media: Sequence[MediaRef] = ()
) -> Article:
    """An article (with ``media``) published through the job at :data:`MONDAY`, then the clock
    at :data:`LATER`."""
    services = harness.services
    article = await seed_article(services, media=list(media))
    response = await client.post(
        f"/api/articles/{article.id}/approve",
        json={},
        headers=owner_headers(await etag_of(services.store, article.id)),
    )
    assert response.status_code == 200, response.text
    services.clock.set(MONDAY)
    job = await harness.run_job(response.json()["jobId"])
    assert job.status == "succeeded", job.error
    services.clock.set(LATER)
    return (await read_doc(services.store, Article, article.id)).doc


def new_renderer(services: FakeServices) -> None:
    """The diagram renderer changed since the article went live (the content did not)."""
    render = services.render
    assert render is not None
    render.SVG = NEW_SVG


async def rerender(
    client: httpx.AsyncClient,
    article_id: str,
    etag: str | None,
    body: Mapping[str, object] | None = None,
    *,
    headers: Mapping[str, str] | None = None,
) -> httpx.Response:
    sent = dict(headers) if headers is not None else owner_headers(etag)
    return await client.post(
        f"/api/articles/{article_id}/rerender",
        json=dict(body) if body is not None else None,
        headers=sent,
    )


async def started(harness: PublishHarness, client: httpx.AsyncClient, article_id: str) -> str:
    response = await rerender(client, article_id, await etag_of(harness.services.store, article_id))
    assert response.status_code == 202, response.text
    return str(response.json()["jobId"])


async def live_page(store: Store) -> Doc:
    return await store.read("published-blogs", SLUG)


def indexnow_posts(harness: PublishHarness) -> list[dict[str, Any]]:
    return [payload for url, payload in harness.portfolio.posted if url == INDEXNOW_ENDPOINT]


def alerts(caplog: pytest.LogCaptureFixture, kind: str) -> list[str]:
    return [
        str(getattr(record, "ref_id", ""))
        for record in caplog.records
        if record.getMessage() == "alert_event" and getattr(record, "alert_kind", "") == kind
    ]


def static_part(body: Mapping[str, Any]) -> dict[str, Any]:
    return {key: value for key, value in body.items() if key not in LIVE_STATIC}


def output(job: Job, step: str) -> dict[str, Any]:
    state = job.step(step)
    assert state is not None
    assert isinstance(state.output, dict)
    return dict(state.output)


def error_code(job: Job) -> str | None:
    return job.error.code if job.error is not None else None


def pushes(services: FakeServices) -> list[str]:
    return [payload.title for payload, _ in services.notifier.sent]


async def published_again(store: Store, article_id: str) -> None:
    """What a later publish of the same content records on the article: a new
    ``lastPublishedAt`` (a correction cycle that changed no content keeps the version, the hash
    and the status)."""

    def again(doc: Article) -> Article:
        publish = doc.publish.model_copy(update={"last_published_at": to_iso(LATER)})
        return doc.model_copy(update={"publish": publish})

    await update_doc(store, Article, article_id, again)


# --------------------------------------------------------------------------------------------
# The job
# --------------------------------------------------------------------------------------------


async def test_a_live_article_is_rerendered_in_place(
    harness: PublishHarness, site: FakeSite, client: httpx.AsyncClient
) -> None:
    services = harness.services
    store = services.store
    article = await published(harness, client)
    before = await read_doc(store, Article, article.id)
    page_before = await live_page(store)
    versions_before = len(await store.find("article-versions"))
    settings_before = [doc.body for doc in await store.find("settings")]
    posts_before = len(indexnow_posts(harness))
    new_renderer(services)

    response = await rerender(client, article.id, before.etag)
    assert response.status_code == 202, response.text
    job_id = response.json()["jobId"]
    assert job_id == rerender_job_id(article.id, article.compute_sha256())
    assert job_id == f"rerender-{article.id}-{article.compute_sha256()[:16]}"
    assert await etag_of(store, article.id) == before.etag  # the route writes nothing
    queued = await harness.job(job_id)
    assert queued.type == PUBLISH_RERENDER
    assert RerenderInput.from_json(queued.input).content_sha256 == article.compute_sha256()

    job = await harness.run_job(job_id)
    assert job.status == "succeeded", job.error
    assert [step.name for step in job.steps] == [
        "render",
        "upsert",
        "refresh",
        "verify",
        "finalize",
    ]

    page = await live_page(store)
    assert page.body["htmlContent"] != page_before.body["htmlContent"]
    assert page.body["assets"] != page_before.body["assets"]
    new_diagram = [a for a in page.body["assets"] if a["path"].rsplit("/", 1)[-1][:8] == "diagram-"]
    assert len(new_diagram) == 1
    assert new_diagram[0]["path"] in page.body["htmlContent"]
    assert 'width="640"' in page.body["htmlContent"]
    assert static_part(page.body) == static_part(page_before.body)  # dates, notes, seo, title...
    assert page.body["heroImage"] == page_before.body["heroImage"]
    assert page.body["updatedAt"] == contract_time(LATER)
    assert page.body["publishedAt"] == page_before.body["publishedAt"]
    assert page.body["contentModifiedAt"] == page_before.body["contentModifiedAt"]
    assert validate_published_doc(page.body, now=LATER) == []
    assert services.blobs is not None
    assert ("published", new_diagram[0]["blob"]) in services.blobs.blobs

    after = (await read_doc(store, Article, article.id)).doc
    old = before.doc
    assert after.status is S.PUBLISHED
    assert after.version == old.version
    assert after.compute_sha256() == old.compute_sha256() == after.publish.last_published_sha256
    assert after.gates == old.gates
    assert after.corrections == old.corrections
    assert after.publish.model_dump(exclude={"assets"}) == old.publish.model_dump(
        exclude={"assets"}
    )
    assert [asset.model_dump(mode="json") for asset in after.publish.assets] == page.body["assets"]
    assert len(await store.find("article-versions")) == versions_before
    assert [doc.body for doc in await store.find("settings")] == settings_before  # no calibration

    assert site.revalidated[-1] == [SLUG]
    posts = indexnow_posts(harness)
    assert len(posts) == posts_before + 1
    assert posts[-1]["urlList"] == [ARTICLE_URL]  # the article URL only
    assert job.result == {
        "articleId": article.id,
        "slug": SLUG,
        "changed": True,
        "updatedAt": contract_time(LATER),
    }
    assert any(event.type == "entity.changed" for event in job.events)
    assert services.notifier.sent[-1][0].title.startswith("Re-rendered: ")


async def test_a_render_that_changes_nothing_writes_nothing(
    harness: PublishHarness, site: FakeSite, client: httpx.AsyncClient
) -> None:
    services = harness.services
    store = services.store
    article = await published(harness, client)
    page_before = await live_page(store)
    article_etag = await etag_of(store, article.id)
    revalidations, sent = len(site.revalidated), pushes(services)
    posts = len(indexnow_posts(harness))
    job = await harness.run_job(await started(harness, client, article.id))
    assert job.status == "succeeded", job.error
    assert (await live_page(store)).etag == page_before.etag
    assert await etag_of(store, article.id) == article_etag
    assert output(job, "upsert")["changed"] is False
    assert output(job, "upsert")["updatedAt"] == page_before.body["updatedAt"]
    assert job.result is not None
    assert isinstance(job.result, dict)
    assert job.result["changed"] is False
    # Nothing changed, so nothing to tell anyone: no revalidation, no IndexNow ping, no push.
    assert output(job, "refresh") == {"skipped": "unchanged"}
    assert output(job, "verify") == {"skipped": "unchanged"}
    assert len(site.revalidated) == revalidations
    assert len(indexnow_posts(harness)) == posts
    assert pushes(services) == sent


async def test_an_upsert_resumed_after_its_write_writes_nothing_twice(
    harness: PublishHarness, store: HookedStore, client: httpx.AsyncClient
) -> None:
    article = await published(harness, client)
    new_renderer(harness.services)
    job_id = await started(harness, client, article.id)
    writes = store.page_replaces
    store.lose_replace = True  # the write lands, then the step dies before it is committed
    job = await harness.run_job(job_id)
    assert job.status == "succeeded", job.error
    upsert = job.step("upsert")
    assert upsert is not None
    assert upsert.runs == 2
    assert store.page_replaces == writes + 1  # the second run found the page already done
    page = await live_page(store)
    assert output(job, "upsert")["updatedAt"] == page.body["updatedAt"] == contract_time(LATER)
    assert output(job, "upsert")["changed"] is True  # its first run changed the page
    assert output(job, "refresh") == {"revalidated": [SLUG]}  # so the site still hears of it
    stored = (await read_doc(store, Article, article.id)).doc
    assert [asset.model_dump(mode="json") for asset in stored.publish.assets] == page.body["assets"]


async def test_the_live_hero_alt_text_is_kept(
    harness: PublishHarness, store: HookedStore, client: httpx.AsyncClient
) -> None:
    services = harness.services
    ref, data = owner_hero(alt="A hand-drawn gateway")
    assert services.blobs is not None
    await services.blobs.put("media", ref.name, data, content_type="image/png")
    article = await published(harness, client, media=[ref])
    page_before = await live_page(store)
    assert page_before.body["heroImage"]["alt"] == "A hand-drawn gateway"

    def refreshed(doc: dict[str, Any]) -> dict[str, Any]:
        return {**doc, "heroImage": {**doc["heroImage"], "alt": "Keys handed out one by one"}}

    await store.upsert("published-blogs", refreshed(page_before.body))  # PATCH heroAlt did this
    new_renderer(services)
    job = await harness.run_job(await started(harness, client, article.id))
    assert job.status == "succeeded", job.error
    page = (await live_page(store)).body
    assert page["heroImage"] == {
        **page_before.body["heroImage"],
        "alt": "Keys handed out one by one",
    }
    assert page["htmlContent"] != page_before.body["htmlContent"]


# --------------------------------------------------------------------------------------------
# Superseded: a correction or an unpublish took over
# --------------------------------------------------------------------------------------------


async def test_a_correction_started_meanwhile_supersedes_the_rerender(
    harness: PublishHarness, client: httpx.AsyncClient, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO)
    store = harness.services.store
    article = await published(harness, client)
    page_before = await live_page(store)
    new_renderer(harness.services)
    job_id = await started(harness, client, article.id)
    await transition(store, article.id, S.IN_REVIEW, actor="owner", now=LATER)
    job = await harness.run_job(job_id)
    assert job.status == "failed"
    assert error_code(job) == "superseded"
    assert (await live_page(store)).etag == page_before.etag
    assert alerts(caplog, "publish_failed") == []  # not a failure the owner must act on


async def test_a_correction_that_lands_first_supersedes_the_rerender(
    harness: PublishHarness, store: HookedStore, client: httpx.AsyncClient
) -> None:
    article = await published(harness, client)
    new_renderer(harness.services)
    job_id = await started(harness, client, article.id)

    async def correction_published() -> None:  # between the article check and the page read
        page = await store.inner.read("published-blogs", SLUG)
        body = dict(page.body)
        body["mdxContent"] = f"{body['mdxContent']}\nA corrected sentence.\n"
        body["corrections"] = [{"date": "2026-12-03", "note": "Corrected a sentence."}]
        await store.inner.upsert("published-blogs", body)
        await published_again(store.inner, article.id)

    store.on_read = correction_published
    writes = store.page_replaces
    job = await harness.run_job(job_id)
    assert error_code(job) == "superseded"
    page = (await live_page(store)).body
    assert page["corrections"] == [{"date": "2026-12-03", "note": "Corrected a sentence."}]
    assert page["mdxContent"].endswith("A corrected sentence.\n")
    assert store.page_replaces == writes  # theirs stays


async def test_a_correction_note_written_during_the_swap_supersedes_the_rerender(
    harness: PublishHarness, store: HookedStore, client: httpx.AsyncClient
) -> None:
    article = await published(harness, client)
    new_renderer(harness.services)
    job_id = await started(harness, client, article.id)
    note = {"date": "2026-12-03", "note": "Clarified the token lifetime."}

    async def same_content_correction() -> None:  # right before the compare-and-swap
        page = await store.inner.read("published-blogs", SLUG)
        await store.inner.upsert("published-blogs", {**page.body, "corrections": [note]})
        await published_again(store.inner, article.id)

    store.on_replace = same_content_correction
    page_before = (await live_page(store)).body
    job = await harness.run_job(job_id)
    assert error_code(job) == "superseded"
    page = (await live_page(store)).body
    assert page["corrections"] == [note]
    assert page["htmlContent"] == page_before["htmlContent"]  # the old render stays


async def test_a_republish_that_changes_no_content_supersedes_the_rerender(
    harness: PublishHarness, client: httpx.AsyncClient, caplog: pytest.LogCaptureFixture
) -> None:
    """A correction cycle that changes no content keeps the version and the content hash, but
    the route pinned the publication the re-render was asked for (``lastPublishedAt``)."""
    caplog.set_level(logging.INFO)
    store = harness.services.store
    article = await published(harness, client)
    new_renderer(harness.services)
    job_id = await started(harness, client, article.id)
    queued = RerenderInput.from_json((await harness.job(job_id)).input)
    assert queued.last_published_at == article.publish.last_published_at is not None
    await published_again(store, article.id)
    page_before = await live_page(store)
    job = await harness.run_job(job_id)
    assert error_code(job) == "superseded"
    assert job.error is not None
    assert job.error.step == "render"
    assert (await live_page(store)).etag == page_before.etag
    assert alerts(caplog, "publish_failed") == []


@pytest.mark.parametrize("moved_on", [True, False])
async def test_a_page_whose_render_changed_after_it_was_pinned_is_left_alone(
    harness: PublishHarness,
    store: HookedStore,
    client: httpx.AsyncClient,
    caplog: pytest.LogCaptureFixture,
    moved_on: bool,
) -> None:
    """The render step pinned the render it replaces; another one written before the upsert
    (the same content, so the merge's other checks pass) is never written over: ``superseded``
    when the article was published again, else ``page_mismatch`` with an alert."""
    caplog.set_level(logging.INFO)
    services = harness.services
    article = await published(harness, client)
    new_renderer(services)
    job_id = await started(harness, client, article.id)
    theirs = {"wordCount": 7}

    async def rendered_again() -> None:  # the upsert's read of the page
        page = await store.inner.read("published-blogs", SLUG)
        await store.inner.upsert("published-blogs", {**page.body, **theirs})
        if moved_on:
            await published_again(store.inner, article.id)

    async def arm() -> None:  # the render step's read pins the page as it was
        store.on_read = rendered_again

    store.on_read = arm
    writes = store.page_replaces
    job = await harness.run_job(job_id)
    assert error_code(job) == ("superseded" if moved_on else "page_mismatch")
    assert job.error is not None
    assert job.error.step == "upsert"
    assert store.page_replaces == writes
    assert (await live_page(store)).body["wordCount"] == 7  # theirs stays
    assert alerts(caplog, "publish_failed") == ([] if moved_on else [article.id])


@pytest.mark.parametrize("drift", ["mdxContent", "corrections", "unpublished"])
async def test_a_live_page_that_no_longer_matches_its_article_fails_and_alerts(
    harness: PublishHarness, client: httpx.AsyncClient, caplog: pytest.LogCaptureFixture, drift: str
) -> None:
    """The article is still published in sync, but its page is not what publishing it wrote:
    a rollout must hear about it (``page_mismatch``, alert, push), never skip it silently."""
    caplog.set_level(logging.INFO)
    services = harness.services
    store = services.store
    article = await published(harness, client)
    page = (await live_page(store)).body
    match drift:
        case "mdxContent":  # the article no longer composes the same document
            changed = {**page, "mdxContent": page["mdxContent"].replace("---\n", "---\n\n", 1)}
        case "corrections":  # a note written another way
            changed = {**page, "corrections": [{"date": "2026-12-02", "note": "Hand-edited."}]}
        case _:
            changed = tombstone(SLUG, now=LATER)
    await store.upsert("published-blogs", changed)
    page_before = await live_page(store)
    new_renderer(services)
    job = await harness.run_job(await started(harness, client, article.id))
    assert job.status == "failed"
    assert error_code(job) == "page_mismatch"
    assert job.error is not None
    assert job.error.step == ("render" if drift == "unpublished" else "upsert")
    assert (await live_page(store)).etag == page_before.etag
    assert (await read_doc(store, Article, article.id)).doc.status is S.PUBLISHED
    assert alerts(caplog, "publish_failed") == [article.id]
    assert pushes(services)[-1].startswith("Re-render failed: ")


async def test_an_unpublish_that_lands_first_supersedes_the_rerender(
    harness: PublishHarness, store: HookedStore, client: httpx.AsyncClient
) -> None:
    article = await published(harness, client)
    new_renderer(harness.services)
    job_id = await started(harness, client, article.id)

    async def unpublished() -> None:  # the unpublish route moves the article first
        await transition(store.inner, article.id, S.UNPUBLISHING, actor="owner", now=LATER)
        await store.inner.upsert("published-blogs", tombstone(SLUG, now=LATER))

    store.on_read = unpublished
    job = await harness.run_job(job_id)
    assert error_code(job) == "superseded"
    assert job.error is not None
    assert job.error.step == "render"  # where the job first reads the page
    assert (await live_page(store)).body["status"] == "unpublished"


async def test_an_unpublish_started_meanwhile_supersedes_the_rerender(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    page_before = await live_page(store)
    new_renderer(harness.services)
    job_id = await started(harness, client, article.id)
    await transition(store, article.id, S.UNPUBLISHING, actor="owner", now=LATER)
    job = await harness.run_job(job_id)
    assert error_code(job) == "superseded"
    assert job.error is not None
    assert job.error.step == "render"
    assert (await live_page(store)).etag == page_before.etag


# --------------------------------------------------------------------------------------------
# The text guard
# --------------------------------------------------------------------------------------------


def drifting(
    change: Callable[[str], str],
) -> Callable[[str, PreparedAssets], RenderedArticle]:
    real = jobs_module.render_published

    def render(document: str, prepared: PreparedAssets) -> RenderedArticle:
        rendered = real(document, prepared)
        return dataclasses.replace(rendered, html=change(rendered.html))

    return render


async def test_a_render_that_changes_the_text_writes_nothing(
    harness: PublishHarness,
    client: httpx.AsyncClient,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    services = harness.services
    store = services.store
    article = await published(harness, client)
    page_before = await live_page(store)
    article_etag = await etag_of(store, article.id)
    new_renderer(services)
    monkeypatch.setattr(
        jobs_module,
        "render_published",
        drifting(lambda html: html.replace("blast radius", "blast zone")),
    )
    job = await harness.run_job(await started(harness, client, article.id))
    assert job.status == "failed"
    assert error_code(job) == "rerender_text_changed"
    assert job.error is not None
    assert job.error.step == "upsert"
    drift = output(job, "upsert")["textChanged"]
    assert drift["passages"] == 1
    assert [(item["old"], item["new"]) for item in drift["diff"]] == [("radius", "zone")]
    assert drift["diff"][0]["context"].endswith("limits the blast")
    assert (await live_page(store)).etag == page_before.etag
    assert await etag_of(store, article.id) == article_etag
    stored = (await read_doc(store, Article, article.id)).doc
    assert stored.status is S.PUBLISHED  # the article stays published
    assert alerts(caplog, "publish_failed") == [article.id]
    assert services.notifier.sent[-1][0].title.startswith("Re-render failed: ")


async def test_an_unexpected_error_fails_the_job_on_its_last_attempt(
    harness: PublishHarness,
    client: httpx.AsyncClient,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    services = harness.services
    store = services.store
    article = await published(harness, client)
    page_before = await live_page(store)
    new_renderer(services)

    def broken(doc: Mapping[str, Any]) -> str:
        raise RuntimeError("boom")

    monkeypatch.setattr(jobs_module, "render_digest", broken)
    job = await harness.run_job(await started(harness, client, article.id))
    assert job.status == "failed"
    assert error_code(job) == "rerender_error"
    assert job.attempt == job.max_attempts
    assert (await live_page(store)).etag == page_before.etag
    assert (await read_doc(store, Article, article.id)).doc.status is S.PUBLISHED
    assert alerts(caplog, "publish_failed") == [article.id]
    assert services.notifier.sent[-1][0].title.startswith("Re-render failed: ")


async def test_alt_text_and_captions_are_not_text_changes(
    harness: PublishHarness, client: httpx.AsyncClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    assert DIAGRAM_ALT in (await live_page(store)).body["htmlContent"]
    described = 'alt="Agent, gateway and tool" title="How one call flows"'
    monkeypatch.setattr(
        jobs_module,
        "render_published",
        drifting(lambda html: html.replace(DIAGRAM_ALT, described)),
    )
    job = await harness.run_job(await started(harness, client, article.id))
    assert job.status == "succeeded", job.error
    assert output(job, "upsert")["changed"] is True
    assert described in (await live_page(store)).body["htmlContent"]


def test_the_text_guard_reads_the_text_readers_read() -> None:
    old = (
        '<p>Scope <em>every</em> call.</p>\n<figure class="mermaid"><img src="/a.svg" '
        'alt="Diagram" width="10" height="10"></figure>\n<p>Tom &amp; Jerry.</p>'
    )
    captioned = (
        '<p>Scope <em>every</em> call.</p><figure class="mermaid"><img src="/b.svg" '
        'alt="Agent > gateway" title="A > B" width="640" height="360">'
        "<figcaption>How a call flows</figcaption></figure><p>Tom &#38; Jerry.</p>"
    )
    assert same_text(old, captioned)
    assert not same_text(old, old.replace("every", "each"))
    assert not same_text(old, old.replace("Jerry", "Jerry, again"))
    drift = text_drift(old, old.replace("every", "each").replace("Jerry", "Spike"))
    assert drift["passages"] == 2
    assert drift["diff"] == [
        {"context": "Scope", "old": "every", "new": "each"},
        {"context": "Scope every call. Tom &", "old": "Jerry.", "new": "Spike."},
    ]


# --------------------------------------------------------------------------------------------
# The merge
# --------------------------------------------------------------------------------------------


def page_doc() -> dict[str, Any]:
    return {
        "id": SLUG,
        "status": "published",
        "title": "Scope every tool call",
        "mdxContent": "---\ntitle: x\n---\n\nBody.\n",
        "htmlContent": '<p>Body.</p><figure class="mermaid"><img src="/d-1.svg" alt="D"></figure>',
        "assets": [{"path": "/blog-media/s/d-1.svg", "blob": "s/d-1.svg", "sha256": "1" * 64}],
        "heroImage": {
            "url": "/blog-media/s/hero-1.png",
            "alt": "Live alt",
            "width": 1,
            "height": 1,
        },
        "publishedAt": "2026-11-30T14:00:00Z",
        "updatedAt": "2026-12-04T00:00:00Z",
        "contentModifiedAt": "2026-11-30T14:00:00Z",
        "corrections": [{"date": "2026-12-01", "note": "Fixed a typo."}],
        "seo": {"metaTitle": "Scope tool calls"},
        "wordCount": 1,
    }


def render_doc() -> dict[str, Any]:
    page = page_doc()
    return {
        **page,
        "title": "A newer title the page does not show yet",
        "htmlContent": '<p>Body.</p><figure class="mermaid"><img src="/d-2.svg" alt="E"></figure>',
        "assets": [{"path": "/blog-media/s/d-2.svg", "blob": "s/d-2.svg", "sha256": "2" * 64}],
        "heroImage": {
            "url": "/blog-media/s/hero-2.png",
            "alt": "Article alt",
            "width": 2,
            "height": 2,
        },
        "updatedAt": "2026-12-03T09:30:00Z",
        "wordCount": 2,
    }


BASE: Final = render_digest(page_doc())
"""The render of :func:`page_doc`, as the job's ``render`` step pins it."""


def test_the_merge_copies_only_what_the_render_produces() -> None:
    page, rendered = page_doc(), render_doc()
    merged = merge_render(page_doc(), rendered, base=BASE, now=LATER)
    assert merged is not None
    assert merged["htmlContent"] == rendered["htmlContent"]
    assert merged["assets"] == rendered["assets"]
    assert merged["wordCount"] == 2
    assert merged["heroImage"] == rendered["heroImage"]  # another image: its own alt text
    for key in ("title", "seo", "corrections", "publishedAt", "contentModifiedAt", "mdxContent"):
        assert merged[key] == page[key]
    assert merged["updatedAt"] == "2026-12-04T00:00:01Z"  # after the page's last write
    later = merge_render(page_doc(), rendered, base=BASE, now=LATER + timedelta(days=2))
    assert later is not None
    assert later["updatedAt"] == "2026-12-05T09:30:00Z"
    assert carries_render(merged, rendered)
    assert merge_render(merged, rendered, base=BASE, now=LATER) is None


def test_the_hero_keeps_its_live_alt_text_while_it_shows_the_same_image() -> None:
    page = page_doc()
    rendered = {**render_doc(), "heroImage": {**page["heroImage"], "alt": "Article alt"}}
    merged = merge_render(page_doc(), rendered, base=BASE, now=LATER)
    assert merged is not None
    assert merged["heroImage"] == page["heroImage"]  # PATCH .../published-meta wrote "Live alt"
    card = {"url": "/blog-media/s/og-1.png", "alt": "The title", "width": 1200, "height": 630}
    switched = merge_render(page_doc(), {**render_doc(), "heroImage": card}, base=BASE, now=LATER)
    assert switched is not None
    assert switched["heroImage"] == card  # the card's alt text is the title, never "Live alt"


@pytest.mark.parametrize(
    "change",
    [
        {"heroImage": {"url": "/blog-media/s/hero-1.png", "alt": "Live alt", "width": 3}},
        {"ogImage": {"url": "/blog-media/s/og-2.png", "width": 1200, "height": 630}},
        {"toc": [{"id": "body", "text": "Body", "level": 2}]},
        {"citations": [{"id": "src-1", "number": 1, "url": "https://example.com/"}]},
        {"wordCount": 3},
        {"readingTimeMinutes": 2},
        {"schemaVersion": 3},
    ],
)
def test_a_render_that_changes_only_what_lies_beside_the_html_is_written(
    change: dict[str, object],
) -> None:
    page = page_doc()
    rendered = {**page, **change}
    assert not carries_render(page, rendered)
    assert render_digest(page) != render_digest(rendered)
    merged = merge_render(page_doc(), rendered, base=BASE, now=LATER)
    assert merged is not None
    for key, value in change.items():
        assert merged[key] == value
    # Only the hero's alt text is not part of the render (``PATCH .../published-meta``).
    retitled = {**page, "heroImage": {**page["heroImage"], "alt": "Another alt"}}
    assert carries_render(page, retitled)
    assert render_digest(page) == render_digest(retitled)
    assert merge_render(page_doc(), retitled, base=BASE, now=LATER) is None


@pytest.mark.parametrize(
    "change",
    [
        {"status": "unpublished"},
        {"mdxContent": "---\ntitle: x\n---\n\nAnother body.\n"},
        {"corrections": [{"date": "2026-12-03", "note": "Another note."}]},
        {"wordCount": 5},  # another render than the one the job pinned and replaces
    ],
)
def test_the_merge_refuses_a_page_that_moved_on(change: dict[str, object]) -> None:
    with pytest.raises(RenderSuperseded):
        merge_render({**page_doc(), **change}, render_doc(), base=BASE, now=LATER)


def test_the_merge_refuses_a_text_change() -> None:
    page = page_doc()
    rendered = {**render_doc(), "htmlContent": "<p>Another body.</p>"}
    with pytest.raises(TextChanged) as caught:
        merge_render(page_doc(), rendered, base=BASE, now=LATER)
    assert caught.value.old == page["htmlContent"]
    # Inside the compare-and-swap the pinned page was checked already (in a worker thread).
    assert merge_render(page_doc(), rendered, base=BASE, now=LATER, text_checked=True)


def test_a_write_in_the_second_of_the_last_one_still_moves_the_marker() -> None:
    """A ``PATCH .../published-meta`` that wrote ``updatedAt`` this very second never shares
    its version marker with the re-render's write."""
    page = {**page_doc(), "updatedAt": contract_time(LATER)}
    merged = merge_render(page, render_doc(), base=render_digest(page), now=LATER)
    assert merged is not None
    assert merged["updatedAt"] == contract_time(LATER + timedelta(seconds=1))
    assert not same_text("<p>the cat</p>", "<p>thecat</p>")  # words that run together differ


# --------------------------------------------------------------------------------------------
# refresh and verify
# --------------------------------------------------------------------------------------------


async def test_a_later_write_that_keeps_the_render_still_verifies(
    harness: PublishHarness, site: FakeSite, store: HookedStore, client: httpx.AsyncClient
) -> None:
    article = await published(harness, client)
    new_renderer(harness.services)
    later = contract_time(LATER + timedelta(minutes=1))

    async def metadata_refreshed() -> None:  # PATCH .../published-meta after the upsert
        page = await store.inner.read("published-blogs", SLUG)
        body = {**page.body, "seo": {"metaTitle": "Per-call scopes"}, "updatedAt": later}
        await store.inner.upsert("published-blogs", body)
        await site.render()

    site.before_page = metadata_refreshed
    job = await harness.run_job(await started(harness, client, article.id))
    assert job.status == "succeeded", job.error
    assert output(job, "upsert")["updatedAt"] == contract_time(LATER)
    assert (await live_page(store)).body["updatedAt"] == later


async def test_a_page_taken_down_before_it_verifies_supersedes_the_rerender(
    harness: PublishHarness, site: FakeSite, store: HookedStore, client: httpx.AsyncClient
) -> None:
    article = await published(harness, client)
    new_renderer(harness.services)

    async def taken_down() -> None:  # the unpublish route moves the article first
        await transition(store.inner, article.id, S.UNPUBLISHING, actor="owner", now=LATER)
        await store.inner.upsert("published-blogs", tombstone(SLUG, now=LATER))
        await site.render()

    site.before_page = taken_down
    job = await harness.run_job(await started(harness, client, article.id))
    assert error_code(job) == "superseded"
    assert job.error is not None
    assert job.error.step == "verify"


@pytest.mark.parametrize("moved_on", [True, False])
async def test_a_later_write_with_another_render_stops_the_verification(
    harness: PublishHarness,
    site: FakeSite,
    store: HookedStore,
    client: httpx.AsyncClient,
    caplog: pytest.LogCaptureFixture,
    moved_on: bool,
) -> None:
    """After the upsert the page was written again with another render (a republish): the job
    never waits for its own render. ``superseded`` when the article was published again,
    else ``page_mismatch`` with an alert."""
    caplog.set_level(logging.INFO)
    article = await published(harness, client)
    new_renderer(harness.services)
    later = contract_time(LATER + timedelta(minutes=1))

    async def republished() -> None:  # after the upsert, before the site shows it
        page = await store.inner.read("published-blogs", SLUG)
        body = {**page.body, "wordCount": page.body["wordCount"] + 1, "updatedAt": later}
        await store.inner.upsert("published-blogs", body)
        if moved_on:
            await published_again(store.inner, article.id)
        await site.render()

    site.before_page = republished
    job = await harness.run_job(await started(harness, client, article.id))
    assert error_code(job) == ("superseded" if moved_on else "page_mismatch")
    assert job.error is not None
    assert job.error.step == "verify"
    assert output(job, "upsert")["changed"] is True
    assert (await live_page(store)).body["updatedAt"] == later  # theirs stays
    assert alerts(caplog, "publish_failed") == ([] if moved_on else [article.id])


async def test_without_the_local_site_the_build_is_dispatched_and_awaited() -> None:
    harness = make_harness(settings=make_publish_settings(indexnow_key=TEST_INDEXNOW_KEY))
    async with asgi_client(publish_app(harness)) as client:
        article = await published(harness, client)
        runs_before = len(harness.portfolio.runs)
        new_renderer(harness.services)
        job = await harness.run_job(await started(harness, client, article.id))
    assert job.status == "succeeded", job.error
    assert [run.workflow for run in harness.portfolio.dispatches[runs_before:]] == ["deploy.yml"]
    assert output(job, "refresh")["conclusion"] == "success"
    assert indexnow_posts(harness)[-1]["urlList"] == [ARTICLE_URL]
    page = (await live_page(harness.services.store)).body
    assert 'width="640"' in page["htmlContent"]


# --------------------------------------------------------------------------------------------
# The dry run
# --------------------------------------------------------------------------------------------


async def test_a_dry_run_renders_into_the_staging_container_only(
    harness: PublishHarness, site: FakeSite, client: httpx.AsyncClient
) -> None:
    services = harness.services
    store = services.store
    article = await published(harness, client)
    page_before = await live_page(store)
    article_etag = await etag_of(store, article.id)
    revalidations = len(site.revalidated)
    posts_before = len(indexnow_posts(harness))
    new_renderer(services)

    response = await rerender(client, article.id, article_etag, {"dryRun": True})
    assert response.status_code == 202, response.text
    job = await harness.run_job(response.json()["jobId"])
    assert job.status == "succeeded", job.error
    assert RerenderInput.from_json(job.input).dry_run

    staged = (await store.read("published-blogs-staging", SLUG)).body
    assert 'width="640"' in staged["htmlContent"]
    assert static_part(staged) == static_part(page_before.body)
    assert validate_published_doc(staged, now=LATER) == []
    assert (await live_page(store)).etag == page_before.etag  # nothing live changes
    assert await etag_of(store, article.id) == article_etag  # nor the article
    assert len(site.revalidated) == revalidations
    assert len(indexnow_posts(harness)) == posts_before

    result = job.result
    assert isinstance(result, dict)
    assert result["dryRun"] is True
    assert result["container"] == "published-blogs-staging"
    assert result["documentId"] == SLUG
    assert result["preview"] == "not_configured"
    blobs = result["blobs"]
    assert isinstance(blobs, list)
    assert sorted(str(blob) for blob in blobs) == sorted(a["blob"] for a in staged["assets"])
    assert services.blobs is not None
    for blob in blobs:
        assert ("published", blob) in services.blobs.blobs
    assert services.notifier.sent[-1][0].title.startswith("Re-render preview ready: ")

    # The real run afterwards gets the next id and writes the same render live.
    response = await rerender(client, article.id, article_etag)
    assert response.json()["jobId"] == f"{job.id}-r1"
    real = await harness.run_job(response.json()["jobId"])
    assert real.status == "succeeded", real.error
    assert (await live_page(store)).body["htmlContent"] == staged["htmlContent"]


async def test_a_failed_dry_run_sends_no_alert(
    harness: PublishHarness,
    client: httpx.AsyncClient,
    monkeypatch: pytest.MonkeyPatch,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Nothing live changes in a dry run, so its failure is no incident: no ``publish_failed``
    alert (an email), only a push of its own."""
    caplog.set_level(logging.INFO)
    services = harness.services
    store = services.store
    article = await published(harness, client)
    page_before = await live_page(store)
    new_renderer(services)
    monkeypatch.setattr(
        jobs_module,
        "render_published",
        drifting(lambda html: html.replace("blast radius", "blast zone")),
    )
    etag = await etag_of(store, article.id)
    response = await rerender(client, article.id, etag, {"dryRun": True})
    assert response.status_code == 202, response.text
    job = await harness.run_job(response.json()["jobId"])
    assert job.status == "failed"
    assert error_code(job) == "rerender_text_changed"
    assert output(job, "upsert")["textChanged"]["passages"] == 1
    assert alerts(caplog, "publish_failed") == []
    assert pushes(services)[-1].startswith("Re-render preview failed: ")
    assert not await store.find("published-blogs-staging")  # nothing staged
    assert (await live_page(store)).etag == page_before.etag


async def test_a_dry_run_dispatches_the_preview_workflow_when_there_is_one() -> None:
    harness = make_harness()
    async with asgi_client(publish_app(harness)) as client:
        article = await published(harness, client)
        new_renderer(harness.services)
        etag = await etag_of(harness.services.store, article.id)
        response = await rerender(client, article.id, etag, {"dryRun": True})
        assert response.status_code == 202, response.text
        job = await harness.run_job(response.json()["jobId"])
    assert job.status == "succeeded", job.error
    assert job.result is not None
    assert isinstance(job.result, dict)
    assert job.result["preview"] == "dispatched"
    assert harness.portfolio.dispatches[-1].workflow == "preview.yml"


# --------------------------------------------------------------------------------------------
# The route
# --------------------------------------------------------------------------------------------


async def test_it_needs_a_current_if_match_and_the_owner(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    etag = await etag_of(store, article.id)
    assert (await rerender(client, article.id, None)).status_code == 428
    stale = await rerender(client, article.id, '"stale"')
    assert stale.status_code == 412
    assert stale.json()["current"]["etag"] == etag
    anonymous = await rerender(client, article.id, etag, headers={"If-Match": etag})
    assert anonymous.status_code == 401
    stranger = {**principal_headers(OTHER_OID), **write_headers(make_settings()), "If-Match": etag}
    assert (await rerender(client, article.id, etag, headers=stranger)).status_code == 403
    no_csrf = {**principal_headers(OWNER_OID), "If-Match": etag}
    assert (await rerender(client, article.id, etag, headers=no_csrf)).status_code == 403
    unknown = await rerender(client, article.id, etag, {"dryRun": True, "force": True})
    assert unknown.status_code == 422
    assert not [doc for doc in await store.find("jobs") if doc.body.get("type") == PUBLISH_RERENDER]


@pytest.mark.parametrize(
    ("setup", "code"),
    [
        ("draft", "not_live"),
        ("publishing", "publish_in_progress"),
        ("unpublishing", "publish_in_progress"),
        ("correction", "not_live"),
        ("not_live", "not_live"),
        ("edited", "not_in_sync"),
        ("version", "not_in_sync"),
        ("never_recorded", "not_in_sync"),
    ],
)
async def test_articles_that_cannot_be_rerendered_are_refused(
    harness: PublishHarness, client: httpx.AsyncClient, setup: str, code: str
) -> None:
    store = harness.services.store
    if setup == "draft":
        article = await seed_article(harness.services)  # in review, never published
    else:
        article = await published(harness, client)

    def change(doc: Article) -> Article:
        match setup:
            case "publishing":
                return doc.model_copy(update={"status": S.PUBLISHING})
            case "unpublishing":
                return doc.model_copy(update={"status": S.UNPUBLISHING})
            case "correction":
                return doc.model_copy(update={"status": S.IN_REVIEW})
            case "not_live":
                return doc.model_copy(
                    update={"publish": doc.publish.model_copy(update={"live": False})}
                )
            case "edited":
                return doc.model_copy(update={"markdown": f"{doc.markdown}\nOne more line.\n"})
            case "version":
                return doc.model_copy(update={"version": doc.version + 1})
            case "never_recorded":
                publish = doc.publish.model_copy(update={"last_published_sha256": None})
                return doc.model_copy(update={"publish": publish})
            case _:
                return doc

    await update_doc(store, Article, article.id, change)
    etag = await etag_of(store, article.id)
    response = await rerender(client, article.id, etag)
    assert response.status_code == 409, response.text
    assert response.json()["code"] == code
    assert await etag_of(store, article.id) == etag
    assert not [doc for doc in await store.find("jobs") if doc.body.get("type") == PUBLISH_RERENDER]


async def test_one_rerender_runs_at_a_time(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    first = await started(harness, client, article.id)
    busy = await rerender(client, article.id, await etag_of(store, article.id))
    assert busy.status_code == 409
    assert busy.json()["code"] == "rerender_in_progress"
    assert busy.json()["jobId"] == first
    assert (await harness.run_job(first)).status == "succeeded"
    again = await started(harness, client, article.id)
    assert again == f"{first}-r1"


async def test_publishing_must_be_configured(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    article = await published(harness, client)
    harness.set_settings(local_settings(site_origin=None))
    response = await rerender(client, article.id, await etag_of(harness.services.store, article.id))
    assert response.status_code == 409
    assert response.json()["code"] == "portfolio_not_configured"
