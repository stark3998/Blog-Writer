"""IndexNow pings (``blogwriter.publish.indexnow``): once a publish is verified, the article,
the home page, the blog index, the sitemap, every hub that lists it (as the portfolio decides:
pillar or tags) and the previous slugs that now redirect; once an unpublish is verified, the same
pages; only URLs on the site origin's host, each once, at most IndexNow's limit; best effort (one
retry, a 429 respected, never a failed job); no key, no ping; the key is never logged or
stored."""

from __future__ import annotations

import json
import logging
from datetime import UTC, datetime, timedelta
from typing import Any

import pytest
from pydantic import JsonValue

from blogwriter.articles import owner_save, transition
from blogwriter.core.egress import EgressBlockedError, EgressTimeoutError, EgressTransportError
from blogwriter.core.logging import JsonFormatter
from blogwriter.core.testing import asgi_client
from blogwriter.db import Store
from blogwriter.domain.articles import Article, ArticleMeta
from blogwriter.domain.base import to_iso
from blogwriter.domain.docstore import read_doc, update_doc
from blogwriter.domain.states import ArticleStatus
from blogwriter.jobs import Job
from blogwriter.publish.indexnow import (
    INDEXNOW_ENDPOINT,
    MAX_URLS,
    RETRY_DELAY_SECONDS,
    TOPIC_TAGS,
    is_ignite_2026,
    normalize_tag,
    on_site,
    payload,
    publish_urls,
    topic_hubs,
    unpublish_urls,
)
from blogwriter.publish.testing import (
    SITE,
    TEST_INDEXNOW_KEY,
    PublishHarness,
    article_body,
    make_harness,
    make_publish_settings,
    owner_headers,
    passing_report,
    publish_app,
    seed_article,
)

S = ArticleStatus
KEY = TEST_INDEXNOW_KEY
MONDAY = datetime(2026, 11, 30, 14, 0, tzinfo=UTC)
SLUG = "scope-every-tool-call"
ARTICLE_URL = f"{SITE}/blog/{SLUG}"
LISTS = [f"{SITE}/", f"{SITE}/blog", f"{SITE}/sitemap.xml"]
AGENTS_HUB = f"{SITE}/topics/agents"
IDENTITY_HUB = f"{SITE}/topics/identity"
PUBLISHED_URLS = [ARTICLE_URL, *LISTS, AGENTS_HUB, IDENTITY_HUB]
"""What a publish of the seeded article changes (pillar ``agents``, tags ``mcp`` and
``identity``)."""


@pytest.fixture
def harness() -> PublishHarness:
    return make_harness(settings=make_publish_settings(indexnow_key=KEY))


async def article_of(store: Store, article_id: str) -> Article:
    return (await read_doc(store, Article, article_id)).doc


async def post(
    harness: PublishHarness, article: Article, action: str, body: dict[str, Any] | None = None
) -> Job:
    """POST an owner action on ``article`` and run the job it started to the end."""
    etag = (await read_doc(harness.services.store, Article, article.id)).etag
    async with asgi_client(publish_app(harness)) as client:
        response = await client.post(
            f"/api/articles/{article.id}/{action}", json=body, headers=owner_headers(etag)
        )
    assert response.status_code in (200, 202), response.text
    return await harness.run_job(str(response.json()["jobId"]))


async def publish(harness: PublishHarness, article: Article) -> Job:
    """Approve ``article`` and run its publish job to the end."""
    etag = (await read_doc(harness.services.store, Article, article.id)).etag
    async with asgi_client(publish_app(harness)) as client:
        response = await client.post(
            f"/api/articles/{article.id}/approve", json={}, headers=owner_headers(etag)
        )
    assert response.status_code == 200, response.text
    harness.services.clock.set(MONDAY)
    return await harness.run_job(str(response.json()["jobId"]))


async def unpublish(harness: PublishHarness, article: Article) -> Job:
    return await post(harness, article, "unpublish", {})


async def rename(harness: PublishHarness, article: Article, slug: str) -> Job:
    """A correction of the published ``article`` that moves it to ``slug``, published now."""
    store = harness.services.store
    now = harness.services.clock.now()
    await transition(store, article.id, S.IN_REVIEW, actor="owner", now=now)
    found = await read_doc(store, Article, article.id)
    meta = ArticleMeta.model_validate({**found.doc.meta.model_dump(), "slug": slug})
    await owner_save(
        store,
        article.id,
        if_match=found.etag,
        base_version=found.doc.version,
        meta=meta,
        markdown=article_body(extra=" Renamed."),
        now=now,
    )

    def gated(doc: Article) -> Article:
        return doc.model_copy(update={"gates": passing_report(doc, at=to_iso(now))})

    await update_doc(store, Article, article.id, gated)
    return await post(
        harness, article, "publish-now", {"correctionNote": "New address.", "slug": slug}
    )


def indexnow_of(job: Job) -> JsonValue:
    step = job.step("verify")
    assert step is not None
    assert isinstance(step.output, dict)
    return step.output.get("indexnow")


def pings(harness: PublishHarness) -> list[dict[str, JsonValue]]:
    assert all(url == INDEXNOW_ENDPOINT for url, _ in harness.portfolio.posted)
    return [body for _, body in harness.portfolio.posted]


def expected_body(urls: list[str]) -> dict[str, Any]:
    return {
        "host": "site.test",
        "key": KEY,
        "keyLocation": f"https://site.test/{KEY}.txt",
        "urlList": urls,
    }


# --------------------------------------------------------------------------------------------
# The request
# --------------------------------------------------------------------------------------------


def test_the_payload_names_the_host_the_key_and_where_the_site_serves_it() -> None:
    assert payload(SITE, KEY, [ARTICLE_URL, f"{SITE}/blog"]) == expected_body(
        [ARTICLE_URL, f"{SITE}/blog"]
    )


def test_only_urls_on_the_site_origin_host_are_sent() -> None:
    urls = [
        ARTICLE_URL,
        "https://www.site.test/blog",  # another host of the same site
        "http://site.test/blog",  # not https
        "https://site.test.example.net/blog",
        "https://user@site.test/blog",  # credentials
        "https://site.test:8443/blog",  # another port
        "https://other.test/blog/scope-every-tool-call",
        "//site.test/blog",  # no scheme
        "https://[::1/blog",  # unparseable
        f"{SITE}/sitemap.xml",
        ARTICLE_URL,  # each URL once
    ]
    assert on_site(urls, SITE) == [ARTICLE_URL, f"{SITE}/sitemap.xml"]


def test_a_request_names_at_most_indexnow_s_limit_of_urls() -> None:
    urls = [f"{SITE}/blog/post-{index}" for index in range(MAX_URLS + 5)]
    kept = on_site(["https://other.test/", ARTICLE_URL, ARTICLE_URL, *urls], SITE)
    assert len(kept) == MAX_URLS == 10_000
    assert kept[:2] == [ARTICLE_URL, urls[0]]


def test_a_publish_names_the_article_the_lists_and_its_hubs() -> None:
    settings = make_publish_settings()
    meta = ArticleMeta(title="Scoped tokens", slug=SLUG, pillar="agents", tags=["mcp"])
    assert publish_urls(settings, SLUG, meta) == [ARTICLE_URL, *LISTS, AGENTS_HUB]
    ignite = meta.model_copy(update={"tags": ["mcp", "ignite-2026"]})
    assert publish_urls(settings, SLUG, ignite) == [
        ARTICLE_URL,
        *LISTS,
        AGENTS_HUB,
        f"{SITE}/ignite-2026",
    ]
    tagged = meta.model_copy(update={"tags": ["mcp", "conditional-access", "azure-policy"]})
    assert publish_urls(settings, SLUG, tagged) == [
        ARTICLE_URL,
        *LISTS,
        AGENTS_HUB,
        IDENTITY_HUB,
        f"{SITE}/topics/governance",
    ]
    renamed = publish_urls(settings, SLUG, meta, previous_slugs=["old-slug", SLUG, "older"])
    assert renamed == [
        ARTICLE_URL,
        *LISTS,
        AGENTS_HUB,
        f"{SITE}/blog/old-slug",
        f"{SITE}/blog/older",
    ]
    assert publish_urls(make_publish_settings(site_origin=None), SLUG, meta) == []


def test_an_unpublish_names_the_same_pages() -> None:
    settings = make_publish_settings()
    meta = ArticleMeta(title="Scoped tokens", slug=SLUG, pillar="agents", tags=["ignite"])
    gone = unpublish_urls(settings, SLUG, meta, previous_slugs=["old-slug"])
    assert gone == [
        ARTICLE_URL,
        *LISTS,
        AGENTS_HUB,
        f"{SITE}/ignite-2026",
        f"{SITE}/blog/old-slug",
    ]
    assert gone == publish_urls(settings, SLUG, meta, previous_slugs=["old-slug"])


def test_the_topic_hubs_mirror_the_portfolio() -> None:
    """The portfolio's TOPIC_IDS and TOPICS[].tags (src/lib/topics.ts), in its order: change
    both sides together."""
    assert list(TOPIC_TAGS) == ["agents", "identity", "governance"]
    assert TOPIC_TAGS["agents"] == {
        "agents",
        "ai-agents",
        "agentic-ai",
        "mcp",
        "copilot-studio",
        "agent-365",
        "hosted-agents",
    }
    assert TOPIC_TAGS["identity"] == {
        "identity",
        "entra",
        "entra-id",
        "entra-agent-id",
        "entra-external-id",
        "microsoft-entra",
        "azure-entra",
        "workload-identity-federation",
        "identity-governance",
        "identity-and-access-management",
        "conditional-access",
        "pim",
    }
    assert TOPIC_TAGS["governance"] == {
        "governance",
        "ai-governance",
        "agent-governance",
        "cloud-governance",
        "azure-policy",
        "compliance",
        "sovereign-cloud",
        "digital-sovereignty",
    }


@pytest.mark.parametrize(
    ("pillar", "tags", "expected"),
    [
        ("agents", [], ["agents"]),
        ("identity", ["mcp"], ["agents", "identity"]),  # pillar or a tag, in the hubs' order
        ("security", ["entra-agent-id", "compliance"], ["identity", "governance"]),
        ("security", ["zero-trust"], []),  # no hub for the pillar, no hub tag
        (None, ["Azure Policy", "Conditional_Access", " PIM "], ["identity", "governance"]),
        (None, ["entra-agent"], []),  # whole tags only
    ],
)
def test_a_post_is_on_every_hub_its_pillar_or_a_tag_names(
    pillar: str | None, tags: list[str], expected: list[str]
) -> None:
    assert topic_hubs(pillar, tags) == expected


@pytest.mark.parametrize(
    ("tag", "expected"),
    [("Azure Policy", "azure-policy"), (" conditional__access ", "conditional-access")],
)
def test_tags_normalize_like_the_portfolio(tag: str, expected: str) -> None:
    assert normalize_tag(tag) == expected


@pytest.mark.parametrize(
    ("title", "tags", "expected"),
    [
        ("What Agent 365 changes after Ignite 2026", [], True),
        ("IGNITE2026 recap", [], True),
        ("What shipped", ["ignite"], True),
        ("What shipped", ["ignite-2026"], True),
        ("What shipped", ["microsoft-ignite"], True),
        ("What shipped", ["ignite-2025"], False),  # another event
        ("Lessons from Ignite 2025", ["ignite"], False),  # the title names another year
        ("What shipped", ["agents", "mcp"], False),
        (None, [], False),
    ],
)
def test_ignite_2026_articles_match_the_portfolio_hub(
    title: str | None, tags: list[str], expected: bool
) -> None:
    assert is_ignite_2026(title, tags) is expected


# --------------------------------------------------------------------------------------------
# After a verified publish or unpublish
# --------------------------------------------------------------------------------------------


async def test_a_verified_publish_pings_the_changed_pages_once(harness: PublishHarness) -> None:
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error
    assert pings(harness) == [expected_body(PUBLISHED_URLS)]
    assert indexnow_of(job) == {"outcome": "sent", "urls": 6, "attempts": 1, "status": 200}
    assert (await article_of(harness.services.store, article.id)).status is S.PUBLISHED


async def test_an_ignite_2026_article_also_pings_the_ignite_hub(harness: PublishHarness) -> None:
    article = await seed_article(harness.services, meta={"tags": ["mcp", "ignite-2026"]})
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error
    (body,) = pings(harness)
    assert body["urlList"] == [ARTICLE_URL, *LISTS, AGENTS_HUB, f"{SITE}/ignite-2026"]


async def test_a_renamed_article_also_pings_its_old_address(harness: PublishHarness) -> None:
    article = await seed_article(harness.services)
    assert (await publish(harness, article)).status == "succeeded"
    harness.services.clock.set(MONDAY + timedelta(days=1))
    job = await rename(harness, article, "scoped-tool-calls")
    assert job.status == "succeeded", job.error
    new_url = f"{SITE}/blog/scoped-tool-calls"
    assert pings(harness)[1:] == [
        expected_body([new_url, *LISTS, AGENTS_HUB, IDENTITY_HUB, ARTICLE_URL])  # it redirects
    ]

    gone = await unpublish(harness, article)
    assert gone.status == "succeeded", gone.error
    assert pings(harness)[2:] == [
        expected_body([new_url, *LISTS, AGENTS_HUB, IDENTITY_HUB, ARTICLE_URL])
    ]


async def test_nothing_is_pinged_until_the_live_page_shows_the_new_version(
    harness: PublishHarness,
) -> None:
    harness.portfolio.deploy_builds = False  # builds succeed, the old site stays
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    assert job.status == "failed"
    assert job.error is not None
    assert job.error.code == "verify_timeout"
    assert harness.portfolio.posted == []


async def test_a_verified_unpublish_pings_the_article_and_the_pages_that_listed_it(
    harness: PublishHarness,
) -> None:
    article = await seed_article(harness.services)
    assert (await publish(harness, article)).status == "succeeded"
    job = await unpublish(harness, article)
    assert job.status == "succeeded", job.error
    assert pings(harness)[1:] == [expected_body(PUBLISHED_URLS)]
    assert indexnow_of(job) == {"outcome": "sent", "urls": 6, "attempts": 1, "status": 200}
    assert (await article_of(harness.services.store, article.id)).status is S.UNPUBLISHED


async def test_without_a_key_nothing_is_sent() -> None:
    harness = make_harness()  # BW_PUBLISH_INDEXNOW_KEY unset
    article = await seed_article(harness.services)
    published = await publish(harness, article)
    unpublished = await unpublish(harness, article)
    assert (published.status, unpublished.status) == ("succeeded", "succeeded")
    assert harness.portfolio.posted == []
    assert indexnow_of(published) == {"outcome": "not_configured"}
    assert indexnow_of(unpublished) == {"outcome": "not_configured"}


# --------------------------------------------------------------------------------------------
# Best effort
# --------------------------------------------------------------------------------------------


async def test_a_failed_ping_is_retried_once_and_the_publish_still_succeeds(
    harness: PublishHarness, caplog: pytest.LogCaptureFixture
) -> None:
    caplog.set_level(logging.INFO, logger="blogwriter.publish.indexnow")
    slept: list[float] = []
    harness.sleep_hooks.append(slept.append)
    harness.portfolio.set_post_replies(INDEXNOW_ENDPOINT, EgressTransportError("connect_failed"))
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error
    assert [step.status for step in job.steps] == ["succeeded"] * 7
    assert (await article_of(harness.services.store, article.id)).status is S.PUBLISHED
    assert len(pings(harness)) == 2  # the request and one retry, no more
    assert RETRY_DELAY_SECONDS in slept
    assert indexnow_of(job) == {
        "outcome": "failed",
        "urls": 6,
        "attempts": 2,
        "reason": "connect_failed",
    }
    (warning,) = [record for record in caplog.records if record.getMessage() == "indexnow_failed"]
    assert warning.levelno == logging.WARNING
    assert getattr(warning, "indexnow_outcome", None) == "failed"


@pytest.mark.parametrize(
    ("replies", "posts", "expected"),
    [
        ((503, 202), 2, {"outcome": "sent", "urls": 6, "attempts": 2, "status": 202}),
        ((500,), 2, {"outcome": "failed", "urls": 6, "attempts": 2, "status": 500}),
        (
            (EgressTimeoutError("timeout"), 200),
            2,
            {"outcome": "sent", "urls": 6, "attempts": 2, "status": 200},
        ),
        ((429,), 1, {"outcome": "rate_limited", "urls": 6, "attempts": 1, "status": 429}),
        ((503, 429), 2, {"outcome": "rate_limited", "urls": 6, "attempts": 2, "status": 429}),
        ((403,), 1, {"outcome": "rejected", "urls": 6, "attempts": 1, "status": 403}),
        ((422,), 1, {"outcome": "rejected", "urls": 6, "attempts": 1, "status": 422}),
        (
            (EgressBlockedError("address_private"),),
            1,
            {"outcome": "failed", "urls": 6, "attempts": 1, "reason": "address_private"},
        ),
        ((RuntimeError("unexpected"),), 1, {"outcome": "failed", "reason": "error"}),
    ],
)
async def test_answers_and_failures_never_fail_the_job(
    harness: PublishHarness,
    replies: tuple[int | Exception, ...],
    posts: int,
    expected: dict[str, JsonValue],
) -> None:
    harness.portfolio.set_post_replies(INDEXNOW_ENDPOINT, *replies)
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error
    assert (await article_of(harness.services.store, article.id)).status is S.PUBLISHED
    assert len(pings(harness)) == posts
    assert indexnow_of(job) == expected


async def test_a_failed_unpublish_ping_never_fails_the_unpublish(
    harness: PublishHarness,
) -> None:
    article = await seed_article(harness.services)
    assert (await publish(harness, article)).status == "succeeded"
    harness.portfolio.set_post_replies(INDEXNOW_ENDPOINT, 429)
    job = await unpublish(harness, article)
    assert job.status == "succeeded", job.error
    assert indexnow_of(job) == {"outcome": "rate_limited", "urls": 6, "attempts": 1, "status": 429}
    assert (await article_of(harness.services.store, article.id)).status is S.UNPUBLISHED


@pytest.mark.parametrize("reply", [200, EgressTransportError("connect_failed")])
async def test_the_key_is_never_logged_or_stored(
    harness: PublishHarness, caplog: pytest.LogCaptureFixture, reply: int | Exception
) -> None:
    caplog.set_level(logging.DEBUG)
    harness.portfolio.set_post_replies(INDEXNOW_ENDPOINT, reply)
    article = await seed_article(harness.services)
    job = await publish(harness, article)
    assert job.status == "succeeded", job.error
    assert pings(harness)  # the key went to IndexNow, and nowhere else
    events = [record.getMessage() for record in caplog.records]
    assert ("indexnow_sent" in events) is (reply == 200)
    assert ("indexnow_failed" in events) is (reply != 200)
    formatter = JsonFormatter()
    for record in caplog.records:
        assert KEY not in formatter.format(record)
        assert KEY not in repr(record.__dict__)
    stored = json.dumps((await harness.services.store.read("jobs", job.id)).body)
    assert KEY not in stored
    assert KEY not in repr(harness.settings)
