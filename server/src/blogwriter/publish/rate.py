"""The first publishes of the last 7 days: the publish-rate guard and the overlap check with the
first publishes under way, decided in one serialized step.

A burst of new articles reads as scaled content to search engines, so the publish job holds a
first publish once :attr:`~blogwriter.domain.settings.CadenceSettings.max_new_articles_per_week`
articles first went live in the rolling :data:`RATE_WINDOW` (``publish_rate_limited``; the owner
may override it per publish, auto-publish never does). Republishes, corrections and unpublishes
are never limited.

**One serialized step.** The job runner runs several jobs at once, and every approval without a
chosen time gets the same next article slot, so the first publishes approved in one week run
their ``check`` step together. Counting first and moving the article to ``publishing`` later
would let each pass on a count none of the others is in yet. So the count and the claim are one
compare-and-swap of the ledger of first publishes
(:class:`~blogwriter.domain.publishing.FirstPublishLedger`, ``settings/first-publishes``):
:func:`reserve_first_publish` drops the reservations older than :data:`RATE_WINDOW`, decides on
what is left, and writes this article's reservation (or only the pruning, when it holds) with
If-Match. A lost race (412) decides again on the stored ledger, so no two jobs ever decide on
the same state, and the later one counts and compares the earlier one.

**What counts.** The other articles whose reservation is **in force**, plus the articles first
published in the window (``publish.publishedAt``: set right after the upsert step writes the
page, kept through corrections and an unpublish; it covers the articles published before the
ledger existed, and those whose reservation was released after the page went up). An article
counts once, however many runs reserved for it. A reservation is in force while its article
still names the run that made it and may still go live (approved, publishing, or publish_failed:
a run that failed after writing its page keeps its place); one whose run was replaced (a
publish-now), pulled back, vetoed, held or cancelled without its release is not, and the
reservations made since the ledger was read are (their runs are current). A few point reads of
the articles the ledger names decide it, bounded by the ledger's size. Whatever stays behind
expires with the window, so an article stranded in ``publishing`` stops counting 7 days after it
reserved.

**The overlap check, in the same step.** The live check of :mod:`blogwriter.publish.overlap`
sees only ``published-blogs``, and a render, upsert, build and verification take minutes, so
another first publish under way (or due in the same slot) is invisible to it. The reservation
keeps what the comparison needs (the slug and the words of the title and the H2 headings), and
the article is compared with the live articles and the reservations in force of the other
articles whose page is not written yet: an overlap the owner's override of gate 4 does not name
holds it (``overlap_live_article``), before the rate is counted. The article's own reservations
(another run's, an older slug's) are never compared with it. The recent first publishes are read
before the live documents: the upsert step writes the page and then ``publishedAt``, so an
article read as published is always in the live read too.

**Idempotent, released, expiring.** A reservation is keyed by article and job: a re-run of the
step replaces its own, and when the article still names this run its other reservations are
left over (an article names one run) and are dropped. The run's reservation is released
(:func:`release_first_publish`, best effort, idempotent) whenever its ``check`` step stops
without moving the article on, when the publish fails before the page is written, when a
publish-now or a re-approval replaces the run, and when the System cancel or the quarantine hook
ends it before then (:mod:`blogwriter.publish.recovery`). A System retry of a failed first
publish reserves again before it goes on.

**A ledger that cannot be read** (:class:`LedgerUnreadable`) decides nothing: the publish job
holds ``ledger_unreadable``. Deleting ``settings/first-publishes`` repairs it: the next first
publish starts an empty ledger, and the articles already live still count through
``publishedAt``.
"""

from __future__ import annotations

import asyncio
from collections.abc import Callable, Collection, Iterable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Final

from pydantic import Field

from blogwriter.db import Filter, Store
from blogwriter.domain.articles import Article, PublishState
from blogwriter.domain.base import DocId, DomainModel, parse_iso, to_iso
from blogwriter.domain.docstore import (
    InvalidDocumentWrite,
    InvalidStoredDocument,
    find_docs,
    read_singleton,
    update_singleton,
)
from blogwriter.domain.publishing import (
    MAX_HEADING_WORDS,
    MAX_RESERVATIONS,
    MAX_TITLE_WORDS,
    MAX_WORD_CHARS,
    FirstPublish,
    FirstPublishLedger,
)
from blogwriter.domain.states import ArticleStatus
from blogwriter.publish.overlap import (
    Compared,
    Terms,
    acknowledged_overlaps,
    article_terms,
    compare,
    overlap_ref,
    own_slugs,
    read_live_articles,
)

__all__ = [
    "IN_FORCE_STATUSES",
    "RATE_WINDOW",
    "LedgerUnreadable",
    "Reservation",
    "recent_first_publishes",
    "release_first_publish",
    "reserve_first_publish",
]

RATE_WINDOW: Final = timedelta(days=7)
IN_FORCE_STATUSES: Final = frozenset(
    {ArticleStatus.APPROVED, ArticleStatus.PUBLISHING, ArticleStatus.PUBLISH_FAILED}
)
"""The statuses in which an article's reservation holds its place (when the article still names
the run that made it)."""


class LedgerUnreadable(Exception):
    """The stored ledger of first publishes no longer fits its model, so no first publish can be
    decided (the publish job holds ``ledger_unreadable``). Repair: delete
    ``settings/first-publishes``."""


@dataclass(frozen=True, slots=True)
class Reservation:
    """What :func:`reserve_first_publish` decided."""

    hold: str | None
    """``overlap_live_article`` or ``publish_rate_limited``; ``None``: reserved."""
    overridden: bool = False
    """Reserved over the limit because the owner lifted it for this publish."""


class _PublishRow(DomainModel):
    """What the count reads of an article (a projection of ``Article``)."""

    id: DocId


class _ReservedRow(DomainModel):
    """What deciding whether a reservation is in force reads of its article (a projection of
    ``Article``)."""

    id: DocId
    status: ArticleStatus = ArticleStatus.PLANNED
    publish: PublishState = Field(default_factory=PublishState)


async def recent_first_publishes(store: Store, *, now: datetime, exclude: str) -> list[str]:
    """The ids of the articles (other than ``exclude``) first published in the
    :data:`RATE_WINDOW` before ``now``. A stored article the count cannot read fails it
    (``InvalidStoredDocument``): the guard fails closed."""
    since = to_iso(now - RATE_WINDOW)
    published = await find_docs(
        store,
        Article,
        [Filter("publish.publishedAt", ">=", since)],
        fields=_PublishRow,
        strict=True,
    )
    return sorted({row.doc.id for row in published} - {exclude})


async def _named_runs(store: Store, ids: Collection[str]) -> dict[str, str | None]:
    """For each stored article of ``ids``: the publish run it names while it may still go live
    (:data:`IN_FORCE_STATUSES`) or once it has gone live (a first publish that finished after
    the count was read still holds its place), else ``None``. A deleted article is left out (its
    reservations are not in force); one that cannot be read fails the decision
    (``InvalidStoredDocument``)."""
    if not ids:
        return {}
    rows = await find_docs(
        store, Article, [Filter("id", "in", sorted(ids))], fields=_ReservedRow, strict=True
    )
    return {
        row.doc.id: row.doc.publish.job_id
        if row.doc.status in IN_FORCE_STATUSES or row.doc.publish.published_at is not None
        else None
        for row in rows
    }


def _current(ledger: FirstPublishLedger, since: datetime) -> list[FirstPublish]:
    """The reservations still in the window."""
    return [item for item in ledger.reservations if parse_iso(item.reserved_at) >= since]


def _kept(found: Iterable[str], limit: int) -> list[str]:
    return sorted(word for word in found if len(word) <= MAX_WORD_CHARS)[:limit]


def _under_way(reservations: Sequence[FirstPublish], *, skip: Collection[str]) -> list[Compared]:
    """The first publishes whose page is not written yet, one per article (its latest
    reservation), minus the slugs in ``skip`` (the article's own, and the live ones: compared
    through their documents)."""
    latest: dict[str, FirstPublish] = {}
    for item in reservations:
        if item.slug not in skip:
            latest[item.article_id] = item
    return [
        Compared(item.slug, "", Terms(frozenset(item.title_words), frozenset(item.heading_words)))
        for item in latest.values()
    ]


def _in_force(
    looked_up: Collection[tuple[str, str]], named: Mapping[str, str | None]
) -> Callable[[FirstPublish], bool]:
    """Whether a reservation of another article holds its place: its article (``named``: the run
    it names) still names the run that made it and may still go live, or has gone live. A
    reservation not in the ledger as it was read (``looked_up``: its (article, run) pairs) was
    made after that read, so its run is current; one of a deleted article holds nothing."""

    def check(item: FirstPublish) -> bool:
        if (item.article_id, item.job_id) not in looked_up:
            return True
        return named.get(item.article_id) == item.job_id

    return check


async def _read_ledger(store: Store, *, now: str) -> FirstPublishLedger:
    try:
        ledger, _ = await read_singleton(store, FirstPublishLedger, now=now)
    except InvalidStoredDocument:
        raise LedgerUnreadable("settings/first-publishes does not fit its model") from None
    return ledger


async def reserve_first_publish(
    store: Store,
    article: Article,
    *,
    job_id: str,
    now: datetime,
    limit: int,
    override: bool,
) -> Reservation:
    """Reserve ``article``'s first publish for ``job_id``, or say why it must wait (module
    docs). ``limit`` is ``maxNewArticlesPerWeek``; ``override``: the owner lifted it for this
    publish (the reservation records when that was needed). Raises :class:`LedgerUnreadable`,
    the store's errors (``PreconditionFailed`` after losing every CAS round) and
    ``InvalidStoredDocument`` when an article the decision reads does not fit: the guard fails
    closed."""
    slug = article.meta.slug
    if slug is None:
        raise ValueError("a first publish needs a slug")
    stamp = to_iso(now)
    since = now - RATE_WINDOW
    own = own_slugs(article)
    covered = acknowledged_overlaps(article.gates)
    # Published first, live second: a page is written before its article's publishedAt.
    published = frozenset(await recent_first_publishes(store, now=now, exclude=article.id))
    live = await read_live_articles(store, exclude=own)
    ledger = await _read_ledger(store, now=stamp)
    pairs = {(item.article_id, item.job_id) for item in _current(ledger, since)}
    met = {article_id for article_id, _ in pairs} - published
    named = await _named_runs(store, met | {article.id})
    mine = named.get(article.id) == job_id  # then its other reservations are left over
    in_force = _in_force(pairs, named)

    def prepare() -> tuple[Terms, list[Compared]]:
        return article_terms(article), [item.compared() for item in live]

    terms, compared = await asyncio.to_thread(prepare)
    skip = frozenset({*own, *(item.slug for item in compared)})
    entry = FirstPublish(
        article_id=article.id,
        job_id=job_id,
        reserved_at=stamp,
        slug=slug,
        title_words=_kept(terms.title, MAX_TITLE_WORDS),
        heading_words=_kept(terms.headings, MAX_HEADING_WORDS),
    )
    decided: list[Reservation] = []

    def decide(strangers: Sequence[FirstPublish]) -> Reservation:
        holding = [
            item for item in strangers if item.article_id not in published and in_force(item)
        ]
        overlaps = compare(terms, [*compared, *_under_way(holding, skip=skip)])
        if any(overlap_ref(overlap.slug) not in covered for overlap in overlaps):
            return Reservation("overlap_live_article")
        counted = {item.article_id for item in holding}
        if len(counted | published) < limit:
            return Reservation(None)
        if override:
            return Reservation(None, overridden=True)
        return Reservation("publish_rate_limited")

    def mutate(stored: FirstPublishLedger) -> FirstPublishLedger | None:
        current = _current(stored, since)
        strangers = [item for item in current if item.article_id != article.id]
        decision = decide(strangers)
        decided[:] = [decision]
        if mine:
            kept = strangers
        else:  # a run the article no longer names: leave the others' reservations alone
            kept = [i for i in current if not (i.article_id == article.id and i.job_id == job_id)]
        if decision.hold is None:
            reserved = entry.model_copy(update={"rate_limit_overridden": decision.overridden})
            kept = [*kept, reserved][-MAX_RESERVATIONS:]
        if kept == stored.reservations:
            return None
        return stored.model_copy(update={"reservations": kept, "updated_at": stamp})

    try:
        await update_singleton(store, FirstPublishLedger, mutate, now=stamp)
    except InvalidDocumentWrite:
        raise
    except InvalidStoredDocument:
        raise LedgerUnreadable("settings/first-publishes does not fit its model") from None
    return decided[0]


async def release_first_publish(
    store: Store, article_id: str, *, job_id: str, now: datetime
) -> bool:
    """Drop the reservation ``job_id`` made for ``article_id`` (and the expired ones); whether
    there was one. Idempotent. Raises the store's errors (``InvalidStoredDocument`` for a ledger
    that cannot be read): callers release best effort (a reservation never released stops being
    in force once its article moves on, and expires with the window)."""
    stamp = to_iso(now)
    since = now - RATE_WINDOW
    released: list[bool] = [False]

    def mutate(ledger: FirstPublishLedger) -> FirstPublishLedger | None:
        current = _current(ledger, since)
        kept = [
            item
            for item in current
            if not (item.article_id == article_id and item.job_id == job_id)
        ]
        released[0] = len(kept) < len(current)
        if kept == ledger.reservations:
            return None
        return ledger.model_copy(update={"reservations": kept, "updated_at": stamp})

    await update_singleton(store, FirstPublishLedger, mutate, now=stamp)
    return released[0]
