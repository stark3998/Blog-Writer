"""Internal link targets for the drafter and the reviser: the site's live articles most related to
the article, and its hubs (the drafting and revise prompts allow 2 to 5 in-body links to listed
articles plus at most one hub link, and nothing else on the site).

:func:`link_targets` ranks the live articles (``publish.links.live_articles``) by relevance to
the article: a shared pillar and shared tags first, then shared title words, then the newest.
It never offers the article itself (its slug, its published slug or an old one), nor an article
whose title, excerpt, slug or tags the blocklist matches (this text goes to a model, so one such
article would refuse the whole request). At most :data:`MAX_LINK_TARGETS`, each with its title,
URL, a trimmed excerpt, pillar and tags. The hubs: the topic hub ``/topics/<pillar>`` and, for a
Microsoft Ignite 2026 article (``publish.indexnow.is_ignite_2026``), ``/ignite-2026``. Without
any live article to offer there is nothing to link (no hubs either).

URLs are absolute on gate 7's site origin (``BW_GATES_SITE_ORIGIN``, the same value as
``BW_PUBLISH_SITE_ORIGIN``), so every URL offered passes gate 7; without an origin they are
site-relative (``/blog/<slug>``), which gate 7 accepts too. Pure: the step reads the articles.
"""

from __future__ import annotations

import re
from collections.abc import Collection, Sequence
from dataclasses import dataclass
from typing import Final

from blogwriter.domain.confidentiality import blocklist_hit
from blogwriter.domain.settings import Blocklist
from blogwriter.pipeline.text import clip
from blogwriter.publish.indexnow import IGNITE_PATH, TOPICS_PATH, is_ignite_2026
from blogwriter.publish.links import LiveArticle
from blogwriter.publish.settings import ARTICLE_PATH

__all__ = ["EXCERPT_CHARS", "MAX_LINK_TARGETS", "LinkTarget", "LinkTargets", "link_targets"]

MAX_LINK_TARGETS: Final = 20
EXCERPT_CHARS: Final = 200
_WORD_RE: Final = re.compile(r"[a-z0-9]+")
_STOP_WORD_TEXT: Final = """
    about after an and are as at be before by can do does for from how in into is it its not of
    on or our per than that the their this to vs was we what when where which who why with
    without you your
"""
_STOP_WORDS: Final = frozenset(_STOP_WORD_TEXT.split())


@dataclass(frozen=True, slots=True)
class LinkTarget:
    """A live article the article may link to."""

    url: str
    title: str
    excerpt: str
    """Trimmed to :data:`EXCERPT_CHARS`."""
    pillar: str | None
    tags: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class LinkTargets:
    """The internal links an article may make: live articles, most related first, and hubs."""

    articles: tuple[LinkTarget, ...] = ()
    topic_hub: str | None = None
    ignite_hub: str | None = None


def _words(text: str | None) -> frozenset[str]:
    """The title words that say something (lowercase, no stop words, no single letters)."""
    if not text:
        return frozenset()
    return frozenset(
        word for word in _WORD_RE.findall(text.lower()) if len(word) > 1 and word not in _STOP_WORDS
    )


def _url(origin: str | None, path: str) -> str:
    return f"{origin.rstrip('/')}{path}" if origin else path


def link_targets(
    live: Sequence[LiveArticle],
    *,
    title: str | None,
    slug: str | None,
    pillar: str,
    tags: Sequence[str],
    blocklist: Blocklist,
    origin: str | None,
    exclude: Collection[str] = (),
    limit: int = MAX_LINK_TARGETS,
) -> LinkTargets:
    """The live articles the article (``title``, ``slug``, ``pillar``, ``tags``) may link to,
    most related first, and its hubs; empty without a live article to offer. ``exclude``: more
    slugs of the article itself (its published slug, old slugs)."""
    own = {value for value in (slug, *exclude) if value}
    candidates = [
        article
        for article in live
        if article.slug not in own
        and not blocklist_hit(
            [article.title, article.excerpt, article.slug, *article.tags], blocklist
        )
    ]
    if not candidates:
        return LinkTargets()
    shared_tags = set(tags)
    words = _words(title)

    def relevance(article: LiveArticle) -> tuple[int, int]:
        topical = int(article.pillar == pillar) + len(shared_tags.intersection(article.tags))
        return topical, len(words & _words(article.title))

    ranked = sorted(candidates, key=lambda article: article.slug)
    ranked.sort(key=lambda article: article.published_at, reverse=True)
    ranked.sort(key=relevance, reverse=True)  # stable: equally related ones stay newest first
    targets = tuple(
        LinkTarget(
            url=_url(origin, f"{ARTICLE_PATH}{article.slug}"),
            title=article.title,
            excerpt=clip(article.excerpt, EXCERPT_CHARS),
            pillar=article.pillar,
            tags=article.tags,
        )
        for article in ranked[: max(0, limit)]
    )
    return LinkTargets(
        articles=targets,
        topic_hub=_url(origin, f"{TOPICS_PATH}{pillar}"),
        ignite_hub=_url(origin, IGNITE_PATH) if is_ignite_2026(title, tags) else None,
    )
