"""The owner's in-place refresh of a live article's search metadata, content-modified date and
hero alt text (``PATCH /api/articles/{id}/published-meta``).

For backfills and fixes on published articles without a republish: no new article version, no
correction note, no gate run, and no change to ``publishedAt``, ``htmlContent`` or the gate
report. Neither the search metadata nor the media are in the content hash, so the gate report,
the clearance attestation and ``publish.lastPublishedSha256`` stay valid.

1. **The article.** Its etag is the request's If-Match (412 otherwise) and it is ``published``
   (409 ``publish_in_progress`` while a publish or unpublish runs, 409 ``not_live`` otherwise).
   A ``contentModifiedAt`` lies between the first publication and now, at the contract's second
   precision (422 ``invalid_content_modified_at``). A ``heroAlt`` needs the owner's hero image
   (an illustration or an upload, :func:`~.assets.owner_hero_media`, as the publish job picks
   it), on the article and on the live page: the typographic card's alt text is the title (409
   ``no_hero_image``).
2. **The blocklist and the forbidden topics.** New search and alt text leaves the app without a
   gate run, so the current blocklist screens it first (422 ``confidential_text``, 409
   ``blocklist_not_configured``), then the employer policy's forbidden topics (422
   ``forbidden_topic`` unless the owner's override of gate 3 acknowledged the topic; the detail
   names each kind of text that touches one), as approving does.
3. **The live document** gets the sent ``seo`` fields (``null`` removes one), the
   ``contentModifiedAt`` when sent, the ``heroImage.alt`` when sent and a new ``updatedAt`` (the
   write instant). It is checked against the contract before anything is written (409
   ``contract_invalid``).
4. **The writes.** The article first (``meta``, ``publish.contentModifiedAt`` and the alt text
   of the hero media and of the illustration it came from, with the If-Match), then the
   document (a compare-and-swap on its etag:
   :func:`~blogwriter.publish.published.update_published`). When the document write fails after
   the article's, the same request again (with the article's new etag) finishes it.
5. **The site.** The portfolio in this replica revalidates the article, like the publish job's
   ``dispatch`` step; without one the GitHub build is dispatched (not awaited). Then IndexNow
   hears about the article URL. Both are best effort: the answer says what happened.
"""

from __future__ import annotations

import asyncio
import copy
import logging
from collections.abc import Awaitable, Callable, Generator, Mapping, Sequence
from contextlib import contextmanager
from datetime import datetime
from typing import Any, Final, cast

from blogwriter.articles import StaleArticle
from blogwriter.core.errors import ProblemError
from blogwriter.core.logging import register_log_fields
from blogwriter.db import NotFound, PreconditionFailed
from blogwriter.domain.articles import Article
from blogwriter.domain.base import to_iso
from blogwriter.domain.common import Finding, MediaRef
from blogwriter.domain.confidentiality import check_texts
from blogwriter.domain.deps import versioned
from blogwriter.domain.docstore import Stored, read_doc, read_singleton, replace_doc
from blogwriter.domain.ports import Services
from blogwriter.domain.settings import Blocklist, EmployerPolicy
from blogwriter.domain.states import ArticleStatus
from blogwriter.publish.assets import owner_hero_media
from blogwriter.publish.contract import ContractUnavailableError
from blogwriter.publish.document import contract_time, modified_instant
from blogwriter.publish.indexnow import ping as ping_indexnow
from blogwriter.publish.models import PublishedMetaIn, PublishedMetaOut, SiteRefresh
from blogwriter.publish.portfolio import PortfolioClient, PortfolioError, correlation_id
from blogwriter.publish.published import (
    PUBLISHED_CONTAINER,
    ContractViolation,
    update_published,
    validate_document,
)
from blogwriter.publish.recovery import STRANDABLE, publish_in_progress
from blogwriter.publish.screen import (
    acknowledged_topics,
    forbidden_topic_problem,
    search_texts,
    search_topic_findings,
)
from blogwriter.publish.settings import PublishSettings
from blogwriter.publish.site import LocalSiteClient

__all__ = ["live_slug", "refresh_published_meta"]

_logger: Final = logging.getLogger("blogwriter.publish.metadata")
register_log_fields("article_id", "site_refresh", "indexnow_outcome")

_SEO_KEYS: Final = {"seo_title": "metaTitle", "seo_description": "metaDescription"}
"""Request field -> key of the published ``seo`` object."""
_HERO_ALT_FIELD: Final = "heroAlt"
"""The field name screening findings use for the new hero alt text."""


class _NotLive(Exception):
    """The stored document is not a published page (a stub, a tombstone or nothing)."""


class _NoHeroImage(Exception):
    """The live page shows the typographic card as its hero (its alt text is the title)."""


def _not_live() -> ProblemError:
    return ProblemError(
        409,
        code="not_live",
        detail="Only a published article's live page can be refreshed. Edit the draft instead.",
    )


def _contract_invalid() -> ProblemError:
    return ProblemError(
        409,
        code="contract_invalid",
        detail="The refreshed page would break the published-blogs contract.",
    )


def _no_hero_image() -> ProblemError:
    return ProblemError(
        409,
        code="no_hero_image",
        detail=(
            "This article's hero is the typographic card, whose alt text is the title. Only an "
            "illustration or an uploaded hero image has its own alt text."
        ),
    )


@contextmanager
def _document_problems() -> Generator[None]:
    """The published document's errors as problems: gone or not a published page (409
    ``not_live``), a card for a hero (409 ``no_hero_image``), a contract violation (409
    ``contract_invalid``), no contract (503)."""
    try:
        yield
    except (NotFound, _NotLive):
        raise _not_live() from None
    except _NoHeroImage:
        raise _no_hero_image() from None
    except ContractViolation:
        raise _contract_invalid() from None
    except ContractUnavailableError:
        raise ProblemError(503, code="contract_unavailable", headers={"Retry-After": "5"}) from None


def live_slug(article: Article) -> tuple[str, str]:
    """The slug and first publication of a published, live article; the problem otherwise (409
    ``publish_in_progress`` while a publish or unpublish runs, 409 ``not_live``)."""
    if article.status in STRANDABLE:
        raise publish_in_progress()
    publish = article.publish
    if (
        article.status is not ArticleStatus.PUBLISHED
        or not publish.live
        or publish.slug is None
        or publish.published_at is None
    ):
        raise _not_live()
    return publish.slug, publish.published_at


def _topic_texts(findings: Mapping[str, Sequence[Finding]]) -> tuple[str, bool]:
    """What touches a forbidden topic, for the problem's detail: the hero alt text, the search
    metadata or both (``True``: more than one)."""
    hero = _HERO_ALT_FIELD in findings
    search = any(name != _HERO_ALT_FIELD for name in findings)
    if hero and search:
        return "The search title or description and the hero alt text", True
    return ("The hero alt text" if hero else "The search title or description"), False


def _with_hero_alt(article: Article, hero: MediaRef, alt: str) -> dict[str, object]:
    """The article fields that carry the hero's alt text, set to ``alt``: the hero media (the
    publish job's ``heroImage.alt``) and the illustration it was chosen from, if any (its alt
    text, which an insert into the body would use)."""
    media = [
        item.model_copy(update={"alt_text": alt})
        if item.role == "hero_image" and item.container == "media" and item.name == hero.name
        else item
        for item in article.media
    ]
    illustrations = [
        item.model_copy(update={"alt_text": alt}) if item.media.name == hero.name else item
        for item in article.illustrations
    ]
    return {"media": media, "illustrations": illustrations}


def _requested_modified(value: datetime, *, published_at: str, now: datetime) -> str:
    """``contentModifiedAt`` as a domain timestamp, between the first publication and now at
    second precision (the contract's); 422 otherwise."""
    earliest, latest = contract_time(published_at), contract_time(now)
    if not earliest <= contract_time(value) <= latest:
        raise ProblemError(
            422,
            code="invalid_content_modified_at",
            detail="Pick a time between the first publication and now.",
            extensions={"earliest": earliest, "latest": latest},
        )
    return max(to_iso(value), published_at)


def _patch_document(
    body: dict[str, Any],
    *,
    seo: Mapping[str, str | None],
    modified: str | None,
    hero_alt: str | None,
    now: datetime,
) -> dict[str, Any]:
    """The live document with the sent ``seo`` fields (``None`` removes one), the new
    ``contentModifiedAt`` and hero alt text (when sent) and ``updatedAt`` now. Everything else
    stays."""
    published_at = body.get("publishedAt")
    if body.get("status") != "published" or not isinstance(published_at, str):
        raise _NotLive()
    previous = body.get("updatedAt")
    updated_at = max(contract_time(now), published_at)
    if isinstance(previous, str):
        updated_at = max(updated_at, previous)  # the last write instant never goes back
    if seo:
        raw = body.get("seo")
        block: dict[str, Any] = dict(cast("dict[str, Any]", raw)) if isinstance(raw, dict) else {}
        for key, value in seo.items():
            if value is None:
                block.pop(key, None)
            else:
                block[key] = value
        if block:
            body["seo"] = block
        else:
            body.pop("seo", None)
    if hero_alt is not None:
        hero, card = body.get("heroImage"), body.get("ogImage")
        if not isinstance(hero, dict):
            raise _NoHeroImage()
        image = cast("dict[str, Any]", hero)
        if isinstance(card, dict) and image.get("url") == cast("dict[str, Any]", card).get("url"):
            raise _NoHeroImage()
        image["alt"] = hero_alt
    body["updatedAt"] = updated_at
    if modified is not None:
        body["contentModifiedAt"] = modified_instant(
            modified, published_at=published_at, updated_at=updated_at
        )
    return body


async def _write_article(
    services: Services, current: Stored[Article], changed: Article, *, if_match: str
) -> Stored[Article]:
    if changed == current.doc:
        return current  # a retry after a failed document write: the article is done
    try:
        return await replace_doc(services.store, changed, if_match=if_match)
    except PreconditionFailed:
        raise StaleArticle(await read_doc(services.store, Article, changed.id)) from None


async def _refresh_site(
    settings: PublishSettings,
    slug: str,
    *,
    site: Callable[[PublishSettings], LocalSiteClient],
    portfolio: Callable[[PublishSettings], PortfolioClient],
    article_id: str,
    stamp: str,
) -> SiteRefresh:
    """Revalidate the portfolio in this replica, or dispatch the GitHub build (best effort)."""
    try:
        if settings.local_site:
            async with site(settings) as client:
                await client.revalidate([slug])
            return "revalidated"
        workflow = settings.portfolio_workflow
        if not settings.portfolio_configured or workflow is None:
            return "not_configured"
        async with portfolio(settings) as client:
            await client.dispatch(
                workflow,
                ref=settings.portfolio_ref,
                correlation_id=correlation_id(f"published-meta-{article_id}", stamp),
            )
        return "build_dispatched"
    except PortfolioError:
        return "failed"


async def refresh_published_meta(
    services: Services,
    article_id: str,
    *,
    if_match: str,
    request: PublishedMetaIn,
    settings: PublishSettings,
    site: Callable[[PublishSettings], LocalSiteClient] = LocalSiteClient.from_settings,
    portfolio: Callable[[PublishSettings], PortfolioClient] = PortfolioClient.from_settings,
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep,
) -> PublishedMetaOut:
    """Refresh a live article's search metadata, content-modified date and hero alt text in
    place (see the module documentation). Raises the article and store errors
    ``article_problems()`` maps, plus problems for the publish codes."""
    store = services.store
    now = services.clock.now()
    stamp = to_iso(now)
    current = await read_doc(store, Article, article_id)
    if current.etag != if_match:
        raise StaleArticle(current)
    article = current.doc
    slug, published_at = live_slug(article)
    sent = request.model_fields_set

    seo: dict[str, str | None] = {}
    meta_changes: dict[str, object] = {}
    for name, key in _SEO_KEYS.items():
        if name in sent:
            value: str | None = getattr(request, name)
            seo[key] = value
            meta_changes[name] = value
    modified: str | None = None
    if request.content_modified_at is not None:
        modified = _requested_modified(
            request.content_modified_at, published_at=published_at, now=now
        )
    hero_alt = request.hero_alt
    hero = owner_hero_media(article)
    if hero_alt is not None and hero is None:
        raise _no_hero_image()

    new_texts = search_texts(seo.get("metaTitle"), seo.get("metaDescription"))
    if hero_alt is not None:
        new_texts[_HERO_ALT_FIELD] = hero_alt
    if new_texts:
        blocklist, _ = await read_singleton(store, Blocklist, now=stamp)
        check_texts(new_texts, blocklist)
        policy, _ = await read_singleton(store, EmployerPolicy, now=stamp)
        topics = search_topic_findings(
            new_texts, policy, acknowledged=acknowledged_topics(article.gates)
        )
        if topics:
            what, plural = _topic_texts(topics)
            raise forbidden_topic_problem(topics, what=what, plural=plural)

    def patch(body: dict[str, Any]) -> dict[str, Any]:
        return _patch_document(body, seo=seo, modified=modified, hero_alt=hero_alt, now=now)

    with _document_problems():  # checked before anything is written
        live = await store.read(PUBLISHED_CONTAINER, slug)
        await validate_document(patch(copy.deepcopy(live.body)), now=now)

    publish = article.publish
    if modified is not None:
        publish = publish.model_copy(update={"content_modified_at": modified})
    changes: dict[str, object] = {
        "meta": article.meta.model_copy(update=meta_changes),
        "publish": publish,
    }
    if hero_alt is not None and hero is not None:
        changes.update(_with_hero_alt(article, hero, hero_alt))
    changed = article.model_copy(update=changes)
    if changed != article:
        changed = changed.model_copy(update={"updated_at": stamp, "updated_by": "owner"})
    stored = await _write_article(services, current, changed, if_match=if_match)

    with _document_problems():
        written = await update_published(store, PUBLISHED_CONTAINER, slug, patch, now=now)

    refreshed = await _refresh_site(
        settings, slug, site=site, portfolio=portfolio, article_id=article.id, stamp=stamp
    )
    urls = [settings.article_url(slug)] if settings.site_origin is not None else []
    indexnow = await ping_indexnow(
        services, settings, urls, sleep=sleep, job_id=None, operation="published_meta"
    )
    _logger.info(
        "published_meta_refreshed",
        extra={
            "article_id": article.id,
            "site_refresh": refreshed,
            "indexnow_outcome": indexnow.outcome,
        },
    )
    return PublishedMetaOut(
        article=versioned(stored),
        document_etag=written.etag,
        site=refreshed,
        indexnow=indexnow.outcome,
    )
