"""Internal links: the site's live articles, and which links to the site's articles resolve.

The portfolio serves an article at ``<site origin>/blog/<slug>``. An article is **live** when its
published-blogs document has ``status: published`` and its ``publishedAt`` has passed: redirect
stubs, unpublished tombstones and future-dated documents are not (contract invariants 2 and 4).

- :func:`live_articles` reads them: a projection of what a link needs (slug, title, excerpt,
  pillar, tags, ``publishedAt``), never the content. The pipeline offers the most related ones
  to the drafter and the reviser as link targets (:mod:`blogwriter.pipeline.links`).
- :class:`SiteLinks` tells a link to one of the site's articles (site-relative
  ``/blog/<slug>``, or an https URL on the site's host or its ``www.`` name) from any other link,
  and whether that article is live. The dialect linter (``link-not-live``) and gate 7
  (``outbound-not-live``) flag the links whose article is not. The site's hubs
  (``/topics/<pillar>``, ``/ignite-2026``), the ``/blog`` index and its other pages are not
  article links and are left to the other link rules.
"""

from __future__ import annotations

import re
from collections.abc import Collection, Mapping
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Final, cast
from urllib.parse import urlsplit

from blogwriter.db import Filter, Store
from blogwriter.domain.base import SLUG_PATTERN
from blogwriter.publish.document import contract_time
from blogwriter.publish.published import PUBLISHED_CONTAINER
from blogwriter.publish.settings import ARTICLE_PATH

__all__ = ["LiveArticle", "SiteLinks", "live_articles", "site_links"]

_FIELDS: Final = ("slug", "title", "excerpt", "pillar", "tags", "publishedAt")
_SLUG_RE: Final = re.compile(SLUG_PATTERN)
_INSTANT_RE: Final = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
_WWW: Final = "www."


@dataclass(frozen=True, slots=True)
class LiveArticle:
    """A live article of the site: what a link to it needs, never its content."""

    slug: str
    title: str
    excerpt: str
    pillar: str | None
    tags: tuple[str, ...]
    published_at: str
    """``publishedAt`` in the contract's ``YYYY-MM-DDTHH:MM:SSZ`` form."""


async def live_articles(store: Store, *, now: datetime | str) -> list[LiveArticle]:
    """The site's live articles at ``now``, newest first (then by slug).

    A document that does not look published is left out, since a link to it could not resolve:
    a slug that is not its id or not a dialect slug, no title, or a ``publishedAt`` that is
    missing, malformed or after ``now``."""
    cutoff = contract_time(now)
    docs = await store.find(
        PUBLISHED_CONTAINER, [Filter("status", "==", "published")], fields=list(_FIELDS)
    )
    found = [article for doc in docs if (article := _live(doc.id, doc.body, cutoff)) is not None]
    found.sort(key=lambda article: article.slug)
    found.sort(key=lambda article: article.published_at, reverse=True)
    return found


def _live(doc_id: str, body: Mapping[str, Any], cutoff: str) -> LiveArticle | None:
    slug: object = body.get("slug")
    title: object = body.get("title")
    published: object = body.get("publishedAt")
    if not isinstance(slug, str) or slug != doc_id or _SLUG_RE.fullmatch(slug) is None:
        return None
    if not isinstance(title, str) or not title.strip():
        return None
    if not isinstance(published, str) or _INSTANT_RE.fullmatch(published) is None:
        return None
    if published > cutoff:  # fixed-width UTC instants: string order is time order
        return None
    excerpt: object = body.get("excerpt")
    pillar: object = body.get("pillar")
    tags: object = body.get("tags")
    return LiveArticle(
        slug=slug,
        title=title.strip(),
        excerpt=excerpt.strip() if isinstance(excerpt, str) else "",
        pillar=pillar if isinstance(pillar, str) and pillar else None,
        tags=tuple(tag for tag in cast(list[object], tags) if isinstance(tag, str))
        if isinstance(tags, list)
        else (),
        published_at=published,
    )


@dataclass(frozen=True, slots=True)
class SiteLinks:
    """Which links point at one of the site's articles, and which of those articles are live.

    ``host`` is the site's host name (``BW_GATES_SITE_ORIGIN``): an https link there, or on its
    ``www.`` name, is on the site. Without a host only site-relative links are."""

    host: str | None
    live: frozenset[str]

    def article_slug(self, href: str) -> str | None:
        """The slug a link to one of the site's articles names (``/blog/<slug>``, with an
        optional trailing ``/``, query or fragment), or ``None`` for any other link (the
        ``/blog`` index, the feed, a hub, another page, another site)."""
        path = self._site_path(href.strip())
        if path is None or not path.startswith(ARTICLE_PATH):
            return None
        slug = path[len(ARTICLE_PATH) :].removesuffix("/")
        # A slug never has a dot; the only other page under /blog/ is the feed (/blog/rss.xml).
        return slug if slug and "." not in slug else None

    def not_live(self, href: str) -> str | None:
        """The slug a link to one of the site's articles names when that article is not live
        (``None``: a live article, or not a link to an article of the site)."""
        slug = self.article_slug(href)
        return slug if slug is not None and slug not in self.live else None

    def _site_path(self, href: str) -> str | None:
        """The path of a link on the site (site-relative, or https on the site's host)."""
        try:
            parts = urlsplit(href)
        except ValueError:
            return None
        if href.startswith("/") and not href.startswith("//"):
            return parts.path
        if parts.scheme.lower() != "https" or self.host is None:
            return None
        name = (parts.hostname or "").rstrip(".")
        if not name or name.removeprefix(_WWW) != self.host.removeprefix(_WWW):
            return None
        return parts.path or "/"


def site_links(host: str | None, live: Collection[str] | None) -> SiteLinks | None:
    """:class:`SiteLinks` for ``host`` and the live slugs, or ``None`` when the live articles
    were not read (then nothing judges whether an article link resolves)."""
    if live is None:
        return None
    return SiteLinks(host=host.lower() if host else None, live=frozenset(live))
