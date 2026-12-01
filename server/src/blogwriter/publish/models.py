"""Request and response models of the publish routes (``domain.api.ApiModel``: camelCase,
unknown input refused)."""

from __future__ import annotations

from typing import Literal, Self

from pydantic import AwareDatetime, Field, field_validator, model_validator

from blogwriter.domain.api import ApiModel, Versioned
from blogwriter.domain.articles import (
    MAX_ILLUSTRATION_ALT,
    MAX_SEO_DESCRIPTION,
    MAX_SEO_TITLE,
    Article,
    PublishState,
    is_plain_line,
)
from blogwriter.domain.base import Slug
from blogwriter.domain.states import ArticleStatus

__all__ = [
    "ApprovalOut",
    "ApproveIn",
    "PublishJobView",
    "PublishNowIn",
    "PublishStatusOut",
    "PublishStepView",
    "PublishedMetaIn",
    "PublishedMetaOut",
    "RerenderIn",
    "SiteRefresh",
]


class ApproveIn(ApiModel):
    """``POST /api/articles/{id}/approve``.

    ``publishAt`` defaults to the cadence's next article publish time (Monday 09:00 local).
    ``correctionNote`` is required for a live article (a correction) and becomes a dated note
    on the published page. ``slug`` confirms the slug: it must equal the article's; renaming a
    published slug (which leaves a redirect stub at the old one) requires it.
    ``overrideRateLimit`` lets this publish go out even when
    ``CadenceSettings.maxNewArticlesPerWeek`` first publishes went out in the last 7 days (the
    job's ``publish_rate_limited`` hold); it only matters for a first publish.
    """

    publish_at: AwareDatetime | None = None
    correction_note: str | None = Field(default=None, min_length=1, max_length=1000)
    slug: Slug | None = None
    minor: bool | None = None
    """A minor republish (an added credit or link, a typo fix): the published
    ``contentModifiedAt`` stays where it was, with or without a correction note. Stored on the
    article (``publish.minor``). ``null`` or left out: not minor on approve; on a publish-now of
    an approved article or a retry after a failed publish, the choice stored at approval."""
    override_rate_limit: bool = False


class PublishNowIn(ApiModel):
    """``POST /api/articles/{id}/publish-now`` (optional body): as approve, at once."""

    correction_note: str | None = Field(default=None, min_length=1, max_length=1000)
    slug: Slug | None = None
    minor: bool | None = None
    """As :attr:`ApproveIn.minor`: left out, a publish-now of an approved article (a scheduled
    correction) or a retry after a failed publish keeps the owner's choice from the approval."""
    override_rate_limit: bool = False


class ApprovalOut(ApiModel):
    article: Versioned[Article]
    job_id: str


def _plain_line(value: str | None) -> str | None:
    if value is not None and not is_plain_line(value):
        raise ValueError(
            "must be one line of plain text: no '<', line breaks or control characters, and no "
            "spaces at the start or end"
        )
    return value


class PublishedMetaIn(ApiModel):
    """``PATCH /api/articles/{id}/published-meta`` (If-Match): refresh a live article's search
    metadata, content-modified date and hero alt text in place.

    Only the fields sent change. ``seoTitle`` or ``seoDescription`` set to ``null`` clears it
    (readers fall back to the title and the excerpt). ``contentModifiedAt`` (ISO-8601 with an
    offset) lies between the first publication and now, at second precision; it cannot be
    ``null`` (send the publication time to say the content never changed). ``heroAlt`` is the
    alt text of the owner's hero image (an illustration or an upload; the typographic card's is
    the title): one line of plain text, at most 300 characters, never ``null``.
    """

    seo_title: str | None = Field(default=None, min_length=1, max_length=MAX_SEO_TITLE)
    seo_description: str | None = Field(default=None, min_length=1, max_length=MAX_SEO_DESCRIPTION)
    content_modified_at: AwareDatetime | None = None
    hero_alt: str | None = Field(default=None, min_length=1, max_length=MAX_ILLUSTRATION_ALT)

    @field_validator("seo_title", "seo_description", "hero_alt")
    @classmethod
    def _plain(cls, value: str | None) -> str | None:
        return _plain_line(value)

    @model_validator(mode="after")
    def _something_to_change(self) -> Self:
        if not self.model_fields_set:
            raise ValueError("send seoTitle, seoDescription, contentModifiedAt or heroAlt")
        for name, label in (("content_modified_at", "contentModifiedAt"), ("hero_alt", "heroAlt")):
            if name in self.model_fields_set and getattr(self, name) is None:
                raise ValueError(f"{label} cannot be null")
        return self


type SiteRefresh = Literal["revalidated", "build_dispatched", "not_configured", "failed"]
"""What happened to the live site after a metadata refresh: the portfolio in this replica
dropped its cached pages, a GitHub build was dispatched, publishing is not configured, or the
call failed (the document is updated either way; the next build or revalidation shows it)."""


class PublishedMetaOut(ApiModel):
    """The refreshed article, the live document's new etag and what the site and IndexNow were
    told."""

    article: Versioned[Article]
    document_etag: str
    site: SiteRefresh
    indexnow: str
    """The IndexNow outcome (``blogwriter.publish.indexnow.Outcome``)."""


class RerenderIn(ApiModel):
    """``POST /api/articles/{id}/rerender`` (optional body, If-Match): render a live article
    again in place, for the content it was last published with (no new version, no correction
    note).

    ``dryRun`` writes the re-rendered document to ``published-blogs-staging`` instead of the
    live one, so the hero, the Open Graph card and the diagrams can be looked at first."""

    dry_run: bool = False


class PublishStepView(ApiModel):
    name: str
    status: str


class PublishJobView(ApiModel):
    id: str
    type: str
    status: str
    steps: list[PublishStepView]
    error_code: str | None = None
    awaiting: str | None = None
    """The key the job waits for (``portfolio`` while publishing is not configured)."""


class PublishStatusOut(ApiModel):
    """``GET /api/articles/{id}/publish-status``."""

    status: ArticleStatus
    publish: PublishState
    last_error: str | None = None
    job: PublishJobView | None = None
