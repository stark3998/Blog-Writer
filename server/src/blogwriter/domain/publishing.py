"""The ledger of first publishes (owner: publish): one singleton in ``settings``.

A first publish (an article that never went live) reserves its place here in the ``check`` step
of its ``publish.article`` job, before the article moves to ``publishing``
(:mod:`blogwriter.publish.rate`). Reserving is one If-Match replace of this document, so the
limit of new articles per 7 days and the overlap check with the other first publishes under way
are decided on one serialized state: two jobs that check at the same moment cannot both pass on
the same count, and the later one sees what the earlier one reserved.

A reservation is keyed by article and job (a re-run of the step replaces its own; two runs for
one article count once), keeps what the overlap check compares (the slug, the words of the title
and of the H2 headings, never the text) and expires 7 days after it was made: the next
reservation drops it, so one that was never released stops counting by itself.
"""

from __future__ import annotations

from typing import Annotated, ClassVar, Final

from pydantic import Field, StringConstraints

from blogwriter.domain.base import DocId, DomainModel, SingletonDocument, Slug, Timestamp

__all__ = [
    "MAX_HEADING_WORDS",
    "MAX_RESERVATIONS",
    "MAX_TITLE_WORDS",
    "MAX_WORD_CHARS",
    "FirstPublish",
    "FirstPublishLedger",
]

MAX_RESERVATIONS: Final = 100
"""Reservations kept (the newest): far more first publishes than any week sees."""
MAX_TITLE_WORDS: Final = 40
MAX_HEADING_WORDS: Final = 200
MAX_WORD_CHARS: Final = 32
"""Longer words are not kept (they would hardly ever meet another article's)."""

type Word = Annotated[str, StringConstraints(min_length=1, max_length=MAX_WORD_CHARS)]


class FirstPublish(DomainModel):
    """A first publish reserved by a ``publish.article`` job (its ``check`` step)."""

    article_id: DocId
    job_id: str = Field(min_length=1, max_length=200)
    reserved_at: Timestamp
    """When the job reserved it (just before the article moved to ``publishing``); it counts
    for 7 days from here."""
    slug: Slug
    title_words: list[Word] = Field(default_factory=list[str], max_length=MAX_TITLE_WORDS)
    """The compared words of the title and the slug (``publish.overlap.words``), sorted."""
    heading_words: list[Word] = Field(default_factory=list[str], max_length=MAX_HEADING_WORDS)
    """The compared words of the H2 headings, sorted."""
    rate_limit_overridden: bool = False
    """It went over the limit of new articles per 7 days because the owner lifted it for this
    publish (``overrideRateLimit``)."""


class FirstPublishLedger(SingletonDocument):
    """The first publishes of the last 7 days, under way or done (module docs)."""

    KIND: ClassVar[str] = "first_publishes"
    SINGLETON_ID: ClassVar[str] = "first-publishes"
    OWNER: ClassVar[str] = "publish"

    reservations: list[FirstPublish] = Field(
        default_factory=list[FirstPublish], max_length=MAX_RESERVATIONS
    )
    """Oldest first."""
