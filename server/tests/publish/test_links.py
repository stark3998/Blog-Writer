"""Internal links: which published-blogs documents are live articles, and which links name one."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from blogwriter.db import MemoryStore
from blogwriter.domain.base import to_iso
from blogwriter.publish.document import redirect_stub, tombstone
from blogwriter.publish.links import LiveArticle, SiteLinks, live_articles, site_links
from blogwriter.publish.testing import live_doc, seed_published

NOW = datetime(2026, 11, 30, 14, 0, tzinfo=UTC)
HOST = "owner-site.example"
SITE = SiteLinks(host=HOST, live=frozenset({"live-one"}))


async def test_live_articles_are_published_documents_whose_time_has_come() -> None:
    store = MemoryStore()
    legacy = live_doc("legacy-post")
    del legacy["status"], legacy["schemaVersion"]
    renamed = live_doc("renamed-post")
    renamed["slug"] = "another-slug"
    untitled = live_doc("untitled-post")
    untitled["title"] = " "
    offset = live_doc("offset-post", published_at="2026-11-20T09:00:00+00:00")
    await seed_published(
        store,
        live_doc(
            "scoped-tokens",
            title="Scope agent tokens per tool call",
            excerpt="Why a shared principal turns one injection into a tenant incident.",
            pillar="agents",
            tags=["mcp", "entra-id"],
            published_at="2026-11-20T09:00:00Z",
        ),
        live_doc("newest", published_at="2026-11-30T14:00:00Z"),  # exactly now: live
        live_doc("same-day-b", published_at="2026-11-25T08:00:00Z"),
        live_doc("same-day-a", published_at="2026-11-25T08:00:00Z"),
        live_doc("scheduled", published_at="2026-11-30T14:00:01Z"),  # not yet
        redirect_stub("old-slug", "scoped-tokens", now=NOW),
        tombstone("withdrawn", now=NOW),
        legacy,
        renamed,
        untitled,
        offset,
    )
    found = await live_articles(store, now=NOW)
    assert [article.slug for article in found] == [
        "newest",
        "same-day-a",
        "same-day-b",
        "scoped-tokens",
    ]
    assert found[-1] == LiveArticle(
        slug="scoped-tokens",
        title="Scope agent tokens per tool call",
        excerpt="Why a shared principal turns one injection into a tenant incident.",
        pillar="agents",
        tags=("mcp", "entra-id"),
        published_at="2026-11-20T09:00:00Z",
    )
    assert await live_articles(store, now=to_iso(NOW)) == found  # a domain timestamp works too
    assert await live_articles(MemoryStore(), now=NOW) == []


async def test_optional_listing_fields_fall_back() -> None:
    store = MemoryStore()
    doc = live_doc("scoped-tokens")
    doc["tags"] = ["mcp", 7, None]
    del doc["excerpt"], doc["pillar"]
    await seed_published(store, doc)
    (article,) = await live_articles(store, now=NOW)
    assert (article.excerpt, article.pillar, article.tags) == ("", None, ("mcp",))


@pytest.mark.parametrize(
    ("href", "slug"),
    [
        ("/blog/live-one", "live-one"),
        ("/blog/live-one/", "live-one"),
        ("/blog/live-one#setup", "live-one"),
        ("/blog/live-one?ref=feed", "live-one"),
        (f"https://{HOST}/blog/live-one", "live-one"),
        (f"https://www.{HOST}/blog/live-one", "live-one"),
        ("https://Owner-Site.Example./blog/live-one", "live-one"),
        (f"https://{HOST}/blog/draft-only", "draft-only"),
        (f"  https://{HOST}/blog/draft-only  ", "draft-only"),
        ("/blog/nested/path", "nested/path"),
        ("/blog/Live-One", "Live-One"),
        ("/blog", None),
        ("/blog/", None),
        (f"https://{HOST}/blog", None),
        (f"https://{HOST}/topics/agents", None),
        (f"https://{HOST}/ignite-2026", None),
        (f"https://{HOST}/", None),
        ("/blog-media/live-one/hero.png", None),
        ("/blog/rss.xml", None),
        (f"https://{HOST}/blog/rss.xml", None),
        ("https://other.example/blog/live-one", None),
        (f"https://writer.{HOST}/blog/live-one", None),
        (f"http://{HOST}/blog/live-one", None),
        (f"//{HOST}/blog/live-one", None),
        ("#blog", None),
        (f"mailto:me@{HOST}", None),
        ("https://[::1/blog/x", None),
    ],
)
def test_links_to_the_sites_articles(href: str, slug: str | None) -> None:
    assert SITE.article_slug(href) == slug
    assert SITE.not_live(href) == (None if slug in (None, "live-one") else slug)


def test_without_a_host_only_site_relative_links_are_on_the_site() -> None:
    relative = SiteLinks(host=None, live=frozenset())
    assert relative.article_slug("/blog/draft-only") == "draft-only"
    assert relative.article_slug(f"https://{HOST}/blog/draft-only") is None


def test_site_links_need_the_live_articles() -> None:
    assert site_links(HOST, None) is None
    assert site_links("Owner-Site.Example", ["a", "b"]) == SiteLinks(
        host=HOST, live=frozenset({"a", "b"})
    )
    assert site_links(None, ()) == SiteLinks(host=None, live=frozenset())
