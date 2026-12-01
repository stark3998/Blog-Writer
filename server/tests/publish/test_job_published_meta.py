"""``PATCH /api/articles/{id}/published-meta``: a live article's search metadata,
content-modified date and hero alt text refreshed in place (no new version, no correction note, no
gate run, ``publishedAt`` and ``htmlContent`` untouched, the content hash unchanged), then the site
revalidated (or its build dispatched) and IndexNow told; If-Match, owner only, live articles only,
``contentModifiedAt`` between the first publication and now, new search and alt text screened
against the blocklist and the forbidden topics."""

from __future__ import annotations

import json
from collections.abc import AsyncIterator, Mapping
from datetime import UTC, datetime
from typing import Any, Final

import httpx
import pytest

from blogwriter.core.testing import (
    OTHER_OID,
    OWNER_OID,
    asgi_client,
    make_settings,
    principal_headers,
    write_headers,
)
from blogwriter.db import Doc, Store, StoreUnavailable
from blogwriter.domain.articles import Article, Illustration, PublishState
from blogwriter.domain.base import to_iso
from blogwriter.domain.common import MediaRef
from blogwriter.domain.docstore import read_doc, save_singleton, update_doc
from blogwriter.domain.settings import EmployerPolicy
from blogwriter.domain.states import ArticleStatus
from blogwriter.publish import published as published_module
from blogwriter.publish.contract import ContractError, validate_published_doc
from blogwriter.publish.document import contract_time, tombstone
from blogwriter.publish.indexnow import INDEXNOW_ENDPOINT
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
    save_blocklist,
    seed_article,
)

S = ArticleStatus
SLUG: Final = "scope-every-tool-call"
ARTICLE_URL: Final = f"{SITE}/blog/{SLUG}"
UPSTREAM: Final = "http://127.0.0.1:3000"
MONDAY: Final = datetime(2026, 11, 30, 14, 0, tzinfo=UTC)
"""The first publication."""
LATER: Final = datetime(2026, 12, 3, 9, 30, tzinfo=UTC)
"""When the owner refreshes the metadata."""
TITLE: Final = "Microsoft Entra Agent ID: scope agent tokens per call"
DESCRIPTION: Final = (
    "Microsoft Entra Agent ID scopes each agent token to one tool call, so a prompt injection "
    "never spends a whole tenant's access."
)
HERO_ALT: Final = "A gateway hands each agent a key that opens one tool"


class FakeSite:
    """The portfolio server in this replica: records what it is asked to revalidate."""

    def __init__(self) -> None:
        self.revalidated: list[list[str]] = []
        self.statuses: list[int] = []

    async def handle(self, request: httpx.Request) -> httpx.Response:
        if request.method == "POST" and request.url.path == "/_bw/revalidate":
            if self.statuses:
                return httpx.Response(self.statuses.pop(0))
            body: Any = json.loads(request.content)
            self.revalidated.append(list(body["slugs"]))
            return httpx.Response(200, json={"revalidated": body["slugs"]})
        return httpx.Response(404)


def local_settings() -> PublishSettings:
    """The portfolio runs in this replica (``BW_PUBLISH_SITE_UPSTREAM``), IndexNow is on."""
    return make_publish_settings(
        site_upstream=UPSTREAM,
        portfolio_repository=None,
        portfolio_workflow=None,
        portfolio_token=None,
        preview_workflow=None,
        indexnow_key=TEST_INDEXNOW_KEY,
    )


@pytest.fixture
def site() -> FakeSite:
    return FakeSite()


@pytest.fixture
def harness(site: FakeSite) -> PublishHarness:
    def factory(settings: PublishSettings) -> LocalSiteClient:
        return LocalSiteClient.from_settings(settings, transport=httpx.MockTransport(site.handle))

    return make_harness(site=factory)


@pytest.fixture
async def client(harness: PublishHarness) -> AsyncIterator[httpx.AsyncClient]:
    async with asgi_client(publish_app(harness)) as http:
        yield http


async def published(
    harness: PublishHarness,
    client: httpx.AsyncClient,
    *,
    then: PublishSettings | None = None,
    hero: tuple[list[MediaRef], list[Illustration]] | None = None,
) -> Article:
    """An article (with ``hero``: its media and illustrations) published through the job
    (GitHub build), then the settings ``then`` (default: the local site) and the clock at
    :data:`LATER`."""
    services = harness.services
    media, illustrations = hero if hero is not None else ([], [])
    article = await seed_article(services, media=media, illustrations=illustrations)
    etag = (await read_doc(services.store, Article, article.id)).etag
    response = await client.post(
        f"/api/articles/{article.id}/approve", json={}, headers=owner_headers(etag)
    )
    assert response.status_code == 200, response.text
    services.clock.set(MONDAY)
    job = await harness.run_job(response.json()["jobId"])
    assert job.status == "succeeded", job.error
    harness.set_settings(then if then is not None else local_settings())
    services.clock.set(LATER)
    return (await read_doc(services.store, Article, article.id)).doc


async def etag_of(store: Store, article_id: str) -> str:
    return (await read_doc(store, Article, article_id)).etag


async def patch(
    client: httpx.AsyncClient,
    article_id: str,
    body: Mapping[str, object],
    etag: str | None,
    *,
    headers: Mapping[str, str] | None = None,
) -> httpx.Response:
    sent = dict(headers) if headers is not None else owner_headers(etag)
    return await client.patch(
        f"/api/articles/{article_id}/published-meta", json=dict(body), headers=sent
    )


async def live_doc(store: Store) -> Doc:
    return await store.read("published-blogs", SLUG)


def indexnow_posts(harness: PublishHarness) -> list[dict[str, Any]]:
    return [payload for url, payload in harness.portfolio.posted if url == INDEXNOW_ENDPOINT]


# --------------------------------------------------------------------------------------------
# The happy path
# --------------------------------------------------------------------------------------------


async def test_the_live_page_is_refreshed_in_place(
    harness: PublishHarness, site: FakeSite, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    before = await read_doc(store, Article, article.id)
    page_before = await live_doc(store)
    versions_before = len(await store.find("article-versions"))
    posts_before = len(indexnow_posts(harness))

    response = await patch(
        client,
        article.id,
        {
            "seoTitle": TITLE,
            "seoDescription": DESCRIPTION,
            "contentModifiedAt": "2026-11-30T10:30:00-05:00",
        },
        before.etag,
    )
    assert response.status_code == 200, response.text
    body = response.json()
    item = body["article"]["item"]
    assert item["meta"]["seoTitle"] == TITLE
    assert item["meta"]["seoDescription"] == DESCRIPTION
    assert item["publish"]["contentModifiedAt"] == "2026-11-30T15:30:00.000000Z"
    assert response.headers["ETag"] == body["article"]["etag"]

    after = await read_doc(store, Article, article.id)
    assert after.etag == body["article"]["etag"]
    doc = after.doc
    assert doc.version == before.doc.version  # no new version
    assert len(await store.find("article-versions")) == versions_before
    assert doc.content_sha256 == before.doc.content_sha256 == doc.compute_sha256()
    assert doc.gates == before.doc.gates  # the gate report stays valid
    assert doc.gates is not None
    assert doc.gates.content_sha256 == doc.compute_sha256()
    assert doc.corrections == before.doc.corrections == []  # no correction note
    assert doc.status is S.PUBLISHED
    assert doc.publish.published_at == before.doc.publish.published_at
    assert doc.publish.last_published_sha256 == doc.compute_sha256()
    assert doc.updated_by == "owner"

    page = await live_doc(store)
    assert body["documentEtag"] == page.etag != page_before.etag
    assert page.body["seo"] == {"metaTitle": TITLE, "metaDescription": DESCRIPTION}
    assert page.body["contentModifiedAt"] == "2026-11-30T15:30:00Z"
    assert page.body["updatedAt"] == contract_time(LATER)
    unchanged = {"seo", "contentModifiedAt", "updatedAt"}
    assert {k: v for k, v in page.body.items() if k not in unchanged} == {
        k: v for k, v in page_before.body.items() if k not in unchanged
    }
    assert validate_published_doc(page.body, now=LATER) == []

    assert body["site"] == "revalidated"
    assert site.revalidated == [[SLUG]]
    assert body["indexnow"] == "sent"
    posts = indexnow_posts(harness)
    assert len(posts) == posts_before + 1
    assert posts[-1]["urlList"] == [ARTICLE_URL]


async def test_without_the_local_site_the_build_is_dispatched(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    article = await published(harness, client, then=make_publish_settings())
    builds = len(harness.portfolio.runs)
    response = await patch(
        client, article.id, {"seoTitle": TITLE}, await etag_of(harness.services.store, article.id)
    )
    assert response.status_code == 200, response.text
    assert response.json()["site"] == "build_dispatched"
    assert len(harness.portfolio.runs) == builds + 1
    assert response.json()["indexnow"] == "not_configured"  # no key: no ping


async def test_a_site_that_cannot_revalidate_is_reported_not_fatal(
    harness: PublishHarness, site: FakeSite, client: httpx.AsyncClient
) -> None:
    article = await published(harness, client)
    site.statuses = [500]
    response = await patch(
        client,
        article.id,
        {"seoDescription": DESCRIPTION},
        await etag_of(harness.services.store, article.id),
    )
    assert response.status_code == 200, response.text
    assert response.json()["site"] == "failed"
    page = await live_doc(harness.services.store)
    assert page.body["seo"] == {"metaDescription": DESCRIPTION}  # the document is updated


async def test_null_clears_a_search_field(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    both = await patch(
        client,
        article.id,
        {"seoTitle": TITLE, "seoDescription": DESCRIPTION},
        await etag_of(store, article.id),
    )
    assert both.status_code == 200, both.text
    title_cleared = await patch(
        client, article.id, {"seoTitle": None}, both.json()["article"]["etag"]
    )
    assert title_cleared.status_code == 200, title_cleared.text
    assert "seoTitle" not in title_cleared.json()["article"]["item"]["meta"]
    assert (await live_doc(store)).body["seo"] == {"metaDescription": DESCRIPTION}
    all_cleared = await patch(
        client, article.id, {"seoDescription": None}, title_cleared.json()["article"]["etag"]
    )
    assert all_cleared.status_code == 200, all_cleared.text
    page = (await live_doc(store)).body
    assert "seo" not in page  # the contract wants at least one property
    assert validate_published_doc(page, now=LATER) == []


async def test_only_the_modified_date_can_be_backfilled(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    response = await patch(
        client,
        article.id,
        {"contentModifiedAt": "2026-12-01T08:00:00Z"},
        await etag_of(store, article.id),
    )
    assert response.status_code == 200, response.text
    page = (await live_doc(store)).body
    assert page["contentModifiedAt"] == "2026-12-01T08:00:00Z"
    assert "seo" not in page
    stored = (await read_doc(store, Article, article.id)).doc
    assert stored.publish.content_modified_at == "2026-12-01T08:00:00.000000Z"
    assert stored.meta.search_meta() == (None, None)


async def test_a_failed_page_write_is_finished_by_the_same_request_again(
    harness: PublishHarness, client: httpx.AsyncClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    page_before = await live_doc(store)
    real_replace = store.replace
    failures = [StoreUnavailable("throttled")]

    async def flaky(container: str, body: Mapping[str, Any], *, if_match: str | None = None) -> Doc:
        if container == "published-blogs" and failures:
            raise failures.pop()
        return await real_replace(container, body, if_match=if_match)

    monkeypatch.setattr(store, "replace", flaky)
    first = await patch(client, article.id, {"seoTitle": TITLE}, await etag_of(store, article.id))
    assert first.status_code == 503
    assert first.json()["code"] == "store_unavailable"
    assert (await live_doc(store)).etag == page_before.etag
    saved = await read_doc(store, Article, article.id)
    assert saved.doc.meta.seo_title == TITLE  # the article was written first
    again = await patch(client, article.id, {"seoTitle": TITLE}, saved.etag)
    assert again.status_code == 200, again.text
    assert again.json()["article"]["etag"] == saved.etag  # nothing left to write on the article
    assert (await live_doc(store)).body["seo"] == {"metaTitle": TITLE}


# --------------------------------------------------------------------------------------------
# Refusals
# --------------------------------------------------------------------------------------------


async def test_it_needs_a_current_if_match(
    harness: PublishHarness, site: FakeSite, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    etag = await etag_of(store, article.id)
    page = await live_doc(store)
    missing = await patch(client, article.id, {"seoTitle": TITLE}, None)
    assert missing.status_code == 428
    stale = await patch(client, article.id, {"seoTitle": TITLE}, '"stale"')
    assert stale.status_code == 412
    assert stale.json()["code"] == "etag_mismatch"
    assert stale.json()["current"]["etag"] == etag
    assert stale.json()["current"]["status"] == "published"
    assert await etag_of(store, article.id) == etag  # nothing written
    assert (await live_doc(store)).etag == page.etag
    assert site.revalidated == []


async def test_it_is_for_the_owner_only(harness: PublishHarness, client: httpx.AsyncClient) -> None:
    store = harness.services.store
    article = await published(harness, client)
    etag = await etag_of(store, article.id)
    anonymous = await patch(
        client, article.id, {"seoTitle": TITLE}, etag, headers={"If-Match": etag}
    )
    assert anonymous.status_code == 401
    stranger = {**principal_headers(OTHER_OID), **write_headers(make_settings()), "If-Match": etag}
    assert (
        await patch(client, article.id, {"seoTitle": TITLE}, etag, headers=stranger)
    ).status_code == 403
    no_csrf = {**principal_headers(OWNER_OID), "If-Match": etag}
    forged = await patch(client, article.id, {"seoTitle": TITLE}, etag, headers=no_csrf)
    assert forged.status_code == 403
    assert await etag_of(store, article.id) == etag


async def test_articles_that_are_not_live_are_refused(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    draft = await seed_article(harness.services)  # in review, never published
    response = await patch(client, draft.id, {"seoTitle": TITLE}, await etag_of(store, draft.id))
    assert response.status_code == 409
    assert response.json()["code"] == "not_live"

    article = await published(harness, client)

    def publishing(doc: Article) -> Article:
        return doc.model_copy(update={"status": S.PUBLISHING})

    await update_doc(store, Article, article.id, publishing)
    running = await patch(client, article.id, {"seoTitle": TITLE}, await etag_of(store, article.id))
    assert running.status_code == 409
    assert running.json()["code"] == "publish_in_progress"

    def correcting(doc: Article) -> Article:  # a correction in progress: the editor owns it
        return doc.model_copy(update={"status": S.IN_REVIEW})

    await update_doc(store, Article, article.id, correcting)
    editing = await patch(client, article.id, {"seoTitle": TITLE}, await etag_of(store, article.id))
    assert editing.status_code == 409
    assert editing.json()["code"] == "not_live"


async def test_a_page_that_is_no_longer_published_is_refused(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    await store.upsert("published-blogs", tombstone(SLUG, now=LATER))
    etag = await etag_of(store, article.id)
    response = await patch(client, article.id, {"seoTitle": TITLE}, etag)
    assert response.status_code == 409
    assert response.json()["code"] == "not_live"
    assert await etag_of(store, article.id) == etag  # checked before the article is written


@pytest.mark.parametrize(
    "value",
    [
        "2026-11-30T13:59:59Z",  # a second before the first publication
        "2026-12-03T09:30:01Z",  # a second after now
        "2026-11-30T14:00:00",  # no offset
    ],
)
async def test_the_modified_date_lies_between_the_first_publication_and_now(
    harness: PublishHarness, client: httpx.AsyncClient, value: str
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    etag = await etag_of(store, article.id)
    response = await patch(client, article.id, {"contentModifiedAt": value}, etag)
    assert response.status_code == 422
    if value.endswith("Z"):
        assert response.json()["code"] == "invalid_content_modified_at"
        assert response.json()["earliest"] == "2026-11-30T14:00:00Z"
        assert response.json()["latest"] == "2026-12-03T09:30:00Z"
    assert await etag_of(store, article.id) == etag


async def test_the_bounds_are_inclusive_at_second_precision(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)

    def first_published_mid_second(doc: Article) -> Article:
        publish = doc.publish.model_copy(
            update={"published_at": to_iso(MONDAY).replace(".000000", ".250000")}
        )
        return doc.model_copy(update={"publish": publish})

    await update_doc(store, Article, article.id, first_published_mid_second)
    earliest = await patch(
        client,
        article.id,
        {"contentModifiedAt": "2026-11-30T14:00:00Z"},
        await etag_of(store, article.id),
    )
    assert earliest.status_code == 200, earliest.text
    stored = (await read_doc(store, Article, article.id)).doc
    assert stored.publish.content_modified_at == "2026-11-30T14:00:00.250000Z"  # never before it
    latest = await patch(
        client, article.id, {"contentModifiedAt": to_iso(LATER)}, await etag_of(store, article.id)
    )
    assert latest.status_code == 200, latest.text
    assert (await live_doc(store)).body["contentModifiedAt"] == contract_time(LATER)


@pytest.mark.parametrize(
    "body",
    [
        {},
        {"contentModifiedAt": None},
        {"seoTitle": "Has a <tag>"},
        {"seoTitle": "t" * 71},
        {"seoDescription": "Two\nlines"},
        {"seoDescription": "d" * 171},
        {"title": "Not refreshable here"},
        {"heroAlt": None},
        {"heroAlt": ""},
        {"heroAlt": "Two\nlines"},
        {"heroAlt": "A <b>bold</b> hero"},
        {"heroAlt": " padded"},
        {"heroAlt": "h" * 301},
    ],
)
async def test_bad_requests_are_422(
    harness: PublishHarness, client: httpx.AsyncClient, body: dict[str, object]
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    etag = await etag_of(store, article.id)
    response = await patch(client, article.id, body, etag)
    assert response.status_code == 422
    assert await etag_of(store, article.id) == etag


async def test_a_refresh_that_would_break_the_contract_writes_nothing(
    harness: PublishHarness, client: httpx.AsyncClient, monkeypatch: pytest.MonkeyPatch
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    etag = await etag_of(store, article.id)
    page = await live_doc(store)

    def refuse(doc: Mapping[str, object], *, now: datetime | None = None) -> list[ContractError]:
        return [ContractError("schema-max-length", "/seo/metaTitle", "too long")]

    monkeypatch.setattr(published_module, "validate_published_doc", refuse)
    response = await patch(client, article.id, {"seoTitle": TITLE}, etag)
    assert response.status_code == 409
    assert response.json()["code"] == "contract_invalid"
    assert await etag_of(store, article.id) == etag
    assert (await live_doc(store)).etag == page.etag


async def test_new_search_text_is_screened_against_the_blocklist(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)
    await save_blocklist(store, ["Contoso"], now=to_iso(LATER))
    etag = await etag_of(store, article.id)
    page = await live_doc(store)
    response = await patch(client, article.id, {"seoTitle": "How Contoso moved to Entra"}, etag)
    assert response.status_code == 422
    assert response.json()["code"] == "confidential_text"
    assert "Contoso" not in response.text
    assert [finding["field"] for finding in response.json()["findings"]] == ["meta.seoTitle"]
    assert await etag_of(store, article.id) == etag
    assert (await live_doc(store)).etag == page.etag


async def test_new_search_text_is_screened_for_forbidden_topics(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    """No gate runs here, so the employer policy's forbidden topics are checked too."""
    store = harness.services.store
    article = await published(harness, client)
    policy = EmployerPolicy.default(to_iso(LATER)).model_copy(
        update={"forbidden_topics": ["layoffs"]}
    )
    await save_singleton(store, policy, if_match=None)
    etag = await etag_of(store, article.id)
    page = await live_doc(store)
    body = {"seoDescription": "What the layoffs meant for scoping every agent token."}
    response = await patch(client, article.id, body, etag)
    assert response.status_code == 422
    assert response.json()["code"] == "forbidden_topic"
    assert "layoffs" not in response.text
    assert [(f["field"], f["ref"]) for f in response.json()["findings"]] == [
        ("meta.seoDescription", "topic-1")
    ]
    assert await etag_of(store, article.id) == etag
    assert (await live_doc(store)).etag == page.etag


async def test_the_publish_state_needs_a_first_publication(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)

    def lost_its_dates(doc: Article) -> Article:
        return doc.model_copy(update={"publish": PublishState(slug=SLUG, live=True)})

    await update_doc(store, Article, article.id, lost_its_dates)
    response = await patch(
        client, article.id, {"seoTitle": TITLE}, await etag_of(store, article.id)
    )
    assert response.status_code == 409
    assert response.json()["code"] == "not_live"


# --------------------------------------------------------------------------------------------
# The hero alt text
# --------------------------------------------------------------------------------------------


def illustration(media: MediaRef, alt: str, *, at: str) -> Illustration:
    return Illustration(
        id=Illustration.id_for(media.sha256),
        role="hero",
        media=media.model_copy(update={"role": "image", "alt_text": alt}),
        alt_text=alt,
        prompt_summary="A gateway handing out small keys",
        job_id="illustrations-test-1",
        created_at=at,
    )


async def illustrated(harness: PublishHarness) -> tuple[list[MediaRef], list[Illustration]]:
    """The media and illustrations of an article whose hero is an AI illustration (the hero
    media and its candidate), next to an unused candidate."""
    services = harness.services
    hero, data = owner_hero(alt="A hand-drawn gateway")
    assert services.blobs is not None
    await services.blobs.put("media", hero.name, data, content_type="image/png")
    stamp = to_iso(services.clock.now())
    unused = hero.model_copy(
        update={"name": "articles/x/unused.webp", "sha256": "e" * 64, "content_type": "image/webp"}
    )
    return [hero], [
        illustration(hero, "A hand-drawn gateway", at=stamp),
        illustration(unused, "An unused sketch", at=stamp),
    ]


async def test_the_hero_alt_text_is_refreshed_in_place(
    harness: PublishHarness, site: FakeSite, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client, hero=await illustrated(harness))
    before = await read_doc(store, Article, article.id)
    page_before = await live_doc(store)
    assert page_before.body["heroImage"]["alt"] == "A hand-drawn gateway"
    versions_before = len(await store.find("article-versions"))

    response = await patch(client, article.id, {"heroAlt": HERO_ALT}, before.etag)
    assert response.status_code == 200, response.text
    after = await read_doc(store, Article, article.id)
    assert response.json()["article"]["etag"] == after.etag
    doc, old = after.doc, before.doc
    hero = doc.hero_media()
    assert hero is not None
    assert hero.alt_text == HERO_ALT
    assert [item.alt_text for item in doc.illustrations] == [HERO_ALT, "An unused sketch"]
    assert doc.markdown == old.markdown
    assert doc.version == old.version  # no new version
    assert doc.compute_sha256() == old.compute_sha256() == doc.publish.last_published_sha256
    assert doc.content_sha256 == old.content_sha256
    assert doc.gates == old.gates
    assert doc.publish == old.publish
    assert len(await store.find("article-versions")) == versions_before

    page = await live_doc(store)
    assert response.json()["documentEtag"] == page.etag
    assert page.body["heroImage"] == {**page_before.body["heroImage"], "alt": HERO_ALT}
    assert page.body["updatedAt"] == contract_time(LATER)
    unchanged = {"heroImage", "updatedAt"}
    assert {k: v for k, v in page.body.items() if k not in unchanged} == {
        k: v for k, v in page_before.body.items() if k not in unchanged
    }
    assert validate_published_doc(page.body, now=LATER) == []
    assert site.revalidated == [[SLUG]]
    assert indexnow_posts(harness)[-1]["urlList"] == [ARTICLE_URL]


async def test_a_new_hero_alt_text_is_screened(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client, hero=await illustrated(harness))
    await save_blocklist(store, ["Contoso"], now=to_iso(LATER))
    policy = EmployerPolicy.default(to_iso(LATER)).model_copy(
        update={"forbidden_topics": ["layoffs"]}
    )
    await save_singleton(store, policy, if_match=None)
    etag = await etag_of(store, article.id)
    page = await live_doc(store)

    blocked = await patch(client, article.id, {"heroAlt": "Contoso's gateway at night"}, etag)
    assert blocked.status_code == 422
    assert blocked.json()["code"] == "confidential_text"
    assert "Contoso" not in blocked.text
    assert [finding["field"] for finding in blocked.json()["findings"]] == ["heroAlt"]

    forbidden = await patch(client, article.id, {"heroAlt": "A gateway after the layoffs"}, etag)
    assert forbidden.status_code == 422
    assert forbidden.json()["code"] == "forbidden_topic"
    assert forbidden.json()["detail"].startswith("The hero alt text ")
    assert "layoffs" not in forbidden.text
    assert [(f["field"], f["ref"]) for f in forbidden.json()["findings"]] == [
        ("heroAlt", "topic-1")
    ]
    both = await patch(
        client,
        article.id,
        {"heroAlt": "A gateway after the layoffs", "seoTitle": "What the layoffs meant"},
        etag,
    )
    assert both.status_code == 422
    assert both.json()["detail"].startswith(
        "The search title or description and the hero alt text touch a topic "
    )
    assert [(f["field"], f["ref"]) for f in both.json()["findings"]] == [
        ("meta.seoTitle", "topic-1"),
        ("heroAlt", "topic-1"),
    ]
    assert await etag_of(store, article.id) == etag
    assert (await live_doc(store)).etag == page.etag


async def test_the_typographic_card_has_no_alt_text_of_its_own(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client)  # no hero image: the card, alt = the title
    etag = await etag_of(store, article.id)
    page = await live_doc(store)
    response = await patch(client, article.id, {"heroAlt": HERO_ALT}, etag)
    assert response.status_code == 409
    assert response.json()["code"] == "no_hero_image"
    assert await etag_of(store, article.id) == etag
    assert (await live_doc(store)).etag == page.etag


async def test_a_live_page_that_shows_the_card_is_not_given_the_alt_text(
    harness: PublishHarness, client: httpx.AsyncClient
) -> None:
    store = harness.services.store
    article = await published(harness, client, hero=await illustrated(harness))
    live = await live_doc(store)
    card = {**live.body["ogImage"], "alt": live.body["title"]}
    await store.upsert("published-blogs", {**live.body, "heroImage": card})
    etag = await etag_of(store, article.id)
    response = await patch(client, article.id, {"heroAlt": HERO_ALT}, etag)
    assert response.status_code == 409
    assert response.json()["code"] == "no_hero_image"
    assert await etag_of(store, article.id) == etag  # checked before the article is written
