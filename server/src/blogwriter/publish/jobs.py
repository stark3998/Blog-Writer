"""Job types of the publish package (contract W-B2, section 7).

``publish.article`` (input :class:`~blogwriter.domain.jobtypes.PublishInput`, id
``publish_job_id(articleId, version)``, re-runs ``-r<n>``; remote ids ``correlation``, ``run``):

==============  ==============================================================================
step            what it does
==============  ==============================================================================
``check``       the article is approved, at the job's version and names this job (else
                ``superseded``: a later run took over). **Holds** (approved -> in_review,
                ``lastError``, ``needs_attention`` alert, push) when the job starts more than
                ``PUBLISH_MAX_LATENESS`` after ``publishAt`` (``publish_late``), when the gates,
                clearance, metadata or brand no longer allow it, when the **current** blocklist
                hits what would ship (``blocklist_hit``), when the search title or description
                touch a forbidden topic no override of gate 3 acknowledged (``forbidden_topic``:
                not content, so an edit after the gates ran leaves the report valid), when the
                slug belongs to another document (``slug_taken``), and on the auto path unless
                autonomy is not paused, the autonomy decision allows it, the draft is not
                review-only and the veto notice was sent **for this approval** (at or after the
                article became approved) at least ``minVetoLeadHours`` ahead with a push
                **delivery receipt** and not vetoed.
                Without the portfolio settings it stops in a **waiting state** (alert and push,
                ``waiting_input`` key ``portfolio``; publish-now replaces it once configured).
                A **first publish** then reserves its place in the ledger of first publishes
                (``settings/first-publishes``, one If-Match write: :mod:`blogwriter.publish.rate`)
                or holds: when it overlaps a live article, or another first publish under way,
                that no override of gate 4 covers (``overlap_live_article``: articles may have
                gone live since the gates ran; :mod:`blogwriter.publish.overlap`), and when
                ``maxNewArticlesPerWeek`` articles went live for the first time in the last 7
                days or reserved to (``publish_rate_limited``) unless the owner's publish says
                ``overrideRateLimit`` (never on the auto path), and when the ledger cannot be
                read (``ledger_unreadable``: delete it to repair). Then approved -> publishing
                (``lastOperation: publish``). A check that stops without moving the article on
                (any hold, ``superseded``, a failed move) releases the run's reservation.
``render``      ``compose_document``, ``render_article``; diagrams (``render_mermaid_svg``), the
                1200x630 OG PNG, the hero (the owner's ``hero_image`` media, else the OG PNG) and
                the article's own images to Blob ``published/<slug>/`` with content-hashed names;
                builds and validates the document once (fail early)
``upsert``      the second render pass, the document validated again, then written to
                ``published-blogs`` (create when the slug is new to the article: a ``Conflict``
                is ``slug_taken``); slug ownership, ``live``, the content-modified date
                (``publish.state.content_modified_at``: moved only by a changed content that is
                not a minor republish) and pending correction notes (dated today) recorded on
                the article; redirect stubs for every previous slug
``dispatch``    record ``correlation`` first, dispatch the portfolio workflow, record
                ``dispatched``, find the run by its name, record ``run``
``wait_build``  poll the run until it concludes (``build_failed``, ``build_timeout``)
``verify``      egress GET ``<site>/blog/<slug>`` until the page carries the version marker of
                the upserted ``updatedAt`` (``has_published_marker``): a 200 with the old page is
                not enough (``verify_timeout``). Then, with ``BW_PUBLISH_INDEXNOW_KEY``, tell
                IndexNow about the article, the home page, ``/blog``, ``/sitemap.xml``, its hubs
                and the previous slugs that now redirect (best effort,
                :mod:`blogwriter.publish.indexnow`; outcome ``indexnow``)
``finalize``    publishing -> published with the ``publish`` fields, ``entity.changed``, push
==============  ==============================================================================

``publish.unpublish`` (``ArticleJobInput``, random id): ``upsert`` (tombstone ``status:
unpublished``, ``live`` false), ``dispatch``, ``wait_build``, ``verify`` (the page is gone: 404
or 410; then the IndexNow ping of the article URL, its previous slugs, the home page,
``/blog``, ``/sitemap.xml`` and its hubs), ``finalize`` (unpublished).
``publish.staging`` (``ArticleJobInput``): ``render``, ``upsert``
(``published-blogs-staging``; the same ``slug_taken`` check), ``dispatch`` (the preview
workflow; ``correlation`` only).

``publish.rerender`` (``RerenderInput``, id ``rerender_job_id(articleId, sha)``, re-runs
``-r<n>``): a live article rendered again in place (:mod:`blogwriter.publish.rerender`), never
moving the article. ``render`` (still published at the job's content, version and last
publication, else ``superseded``; the render of the live page it replaces pinned in its output;
the assets as above), ``upsert`` (the merge of the live document with the new render:
superseded, text guard, compare-and-swap; ``published-blogs-staging`` on a dry run),
``refresh`` (revalidate the portfolio in this replica, else dispatch the build and wait for it;
the preview workflow on a dry run), ``verify`` (the page carries the written ``updatedAt``, or a
later one whose document still carries this render; then IndexNow for the article URL),
``finalize`` (``entity.changed``, push). A live page that already carried the render
(``changed: false``) skips the refresh, the verification, IndexNow and the push. Its failures
alert (``publish_failed``; a dry run's do not) and push; ``superseded`` (the article moved on)
is only logged, ``page_mismatch`` (the live page no longer matches the article, still
published in sync) alerts; the article stays published.

**Any failure** after ``check`` (a ``JobFailed``, or an error on the last attempt) moves the
article publishing/unpublishing -> publish_failed with ``lastError``, emits
``emit_alert("publish_failed", articleId)``, pushes and releases the run's first-publish
reservation unless the run already wrote the page (the article went live: it keeps counting).
The owner retries with publish-now or unpublish (a fresh run), or retries the job
from System: a run resumes at its failed step, reserves a first publish again (or stays
publish_failed with the hold code), moves the article back, re-dispatches a build whose run
failed and restarts a timed-out wait.

Steps are re-entrant: remote ids are recorded before awaiting the remote work and re-attached
on resume (a crash between the dispatch and the run lookup never dispatches twice); job inputs
and step outputs hold references, never content. Nothing here calls a model.
"""

from __future__ import annotations

import asyncio
import copy
import logging
from collections.abc import Awaitable, Callable, Sequence
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Any, Final, Literal, cast

from pydantic import JsonValue, ValidationError

from blogwriter.articles import transition
from blogwriter.core.egress import EgressBlockedError, EgressError
from blogwriter.core.logging import register_log_fields
from blogwriter.db import Conflict, NotFound, Store, StoreError
from blogwriter.domain.articles import (
    Article,
    Correction,
    PublishedAsset,
    has_published_marker,
)
from blogwriter.domain.base import parse_iso, to_iso
from blogwriter.domain.common import Citation as SourceCitation
from blogwriter.domain.compose import (
    FrontmatterError,
    MetaIncomplete,
    compose_document,
    to_frontmatter,
)
from blogwriter.domain.confidentiality import (
    BlocklistNotConfigured,
    ConfidentialText,
    check_texts,
)
from blogwriter.domain.docstore import (
    InvalidStoredDocument,
    Stored,
    read_doc,
    read_singleton,
    update_doc,
)
from blogwriter.domain.jobflow import (
    JobDeferred,
    past_max_lateness,
    require_service,
    step_services,
)
from blogwriter.domain.jobtypes import (
    ENTITY_CHANGED,
    PUBLISH_ARTICLE,
    PUBLISH_MAX_LATENESS,
    PUBLISH_RERENDER,
    PUBLISH_STAGING,
    PUBLISH_UNPUBLISH,
    ArticleJobInput,
    PublishInput,
    RerenderInput,
    entity_changed,
)
from blogwriter.domain.ports import RenderFailed, ScheduleEntry, Services
from blogwriter.domain.research import Brief
from blogwriter.domain.settings import (
    AutonomySettings,
    Blocklist,
    BrandKit,
    CadenceSettings,
    EmployerPolicy,
    PillarSettings,
    auto_publish_decision,
)
from blogwriter.domain.states import ArticleStatus, TransitionError, TransitionRefused
from blogwriter.jobs import ClaimLost, JobFailed, JobRegistry, Step, StepContext
from blogwriter.notify import emit_alert
from blogwriter.publish.assets import (
    AssetError,
    PreparedAssets,
    hero_alt,
    prepare_assets,
    render_published,
)
from blogwriter.publish.contract import ContractUnavailableError
from blogwriter.publish.dialect import SourceTooLargeError
from blogwriter.publish.document import (
    PublishedImage,
    build_published_document,
    redirect_stub,
    tombstone,
)
from blogwriter.publish.indexnow import ping as ping_indexnow
from blogwriter.publish.indexnow import publish_urls, unpublish_urls
from blogwriter.publish.overlap import first_publish
from blogwriter.publish.portfolio import PortfolioClient, PortfolioError, correlation_id
from blogwriter.publish.published import (
    PUBLISHED_CONTAINER,
    STAGING_CONTAINER,
    ContractViolation,
    PublishedContainer,
    read_published,
    update_published,
    validate_document,
    write_published,
)
from blogwriter.publish.rate import (
    LedgerUnreadable,
    release_first_publish,
    reserve_first_publish,
)
from blogwriter.publish.renderer import RenderedArticle, render_article
from blogwriter.publish.rerender import (
    RenderSuperseded,
    TextChanged,
    merge_render,
    render_digest,
    text_drift,
)
from blogwriter.publish.screen import (
    FORBIDDEN_TOPIC_PROBLEM,
    acknowledged_topics,
    article_texts,
    cleared_title,
    document_texts,
    search_texts,
    search_topic_findings,
)
from blogwriter.publish.settings import ARTICLE_PATH, PublishSettings, publish_settings
from blogwriter.publish.site import LocalSiteClient
from blogwriter.publish.state import (
    content_modified_at,
    dated_corrections,
    push_notice,
    studio_path,
)

__all__ = [
    "FIND_RUN_GRACE",
    "FIND_RUN_TIMEOUT",
    "PORTFOLIO_PROMPT",
    "PUBLISH_STEPS",
    "RERENDER_STEPS",
    "STAGING_STEPS",
    "UNPUBLISH_STEPS",
    "PublishRuntime",
    "register_jobs",
    "schedule_entries",
]

S = ArticleStatus
PUBLISH_STEPS: Final = ("check", "render", "upsert", "dispatch", "wait_build", "verify", "finalize")
UNPUBLISH_STEPS: Final = ("upsert", "dispatch", "wait_build", "verify", "finalize")
STAGING_STEPS: Final = ("render", "upsert", "dispatch")
RERENDER_STEPS: Final = ("render", "upsert", "refresh", "verify", "finalize")
FIND_RUN_TIMEOUT: Final = timedelta(minutes=5)
"""How long ``dispatch`` looks for the run GitHub creates for a dispatch."""
FIND_RUN_GRACE: Final = timedelta(minutes=1)
"""After a crash between the dispatch and its receipt, look this long before dispatching again."""
FIND_RUN_POLL_SECONDS: Final = 5.0
MAX_PREVIOUS_SLUGS: Final = 20
PORTFOLIO_PROMPT: Final = "Publishing waits for the portfolio settings."
_GONE: Final = frozenset({404, 410})

type Operation = Literal["publish", "unpublish"]

_logger: Final = logging.getLogger("blogwriter.publish.jobs")
register_log_fields(
    "article_id",
    "job_id",
    "publish_code",
    "run_id",
    "assets",
    "operation",
    "polls",
    "dry_run",
    "changed",
    "passages",
)

_HOLD_DETAIL: Final[dict[str, str]] = {
    "publish_late": "The publish time passed while the app was down. Approve again.",
    "meta_incomplete": "The article details are incomplete.",
    "report_stale": "The gate report is for an older version.",
    "gates_blocking": "Some gates block publishing.",
    "clearance_required": "The clearance attestation is missing for this version.",
    "blocklist_hit": (
        "The article matches the blocklist (a term added after the gates ran). Run the gates "
        "again to see where."
    ),
    "blocklist_not_configured": "Save the blocklist once in Settings > Policy first.",
    "forbidden_topic": (
        "The search title or description touches a topic your employer policy forbids (it "
        "changed after the gates ran). Change it, or run the gates and override "
        "Confidentiality with a reason."
    ),
    "brand_incomplete": "Set the author name in the brand kit first.",
    "slug_taken": "Another published page already uses this slug.",
    "autonomy_paused": "Autonomy is paused.",
    "auto_publish_not_allowed": "Auto-publish is not allowed right now.",
    "review_only": "The draft is review-only.",
    "vetoed": "The auto-publish was vetoed.",
    "veto_notice_missing": "No veto notice was sent for this auto-publish.",
    "veto_not_delivered": "The veto notice has no delivery receipt.",
    "veto_notice_late": "The veto notice went out too late.",
    "overlap_live_article": (
        "It overlaps a live article, or one being published, that the gate report does not "
        "cover. Run the gates again to see which (one being published shows once it is live); "
        "override the originality gate with a reason to publish it anyway."
    ),
    "publish_rate_limited": (
        "The limit of new articles per 7 days is reached (Settings > Slots). Publish it later, "
        "or publish it now with the limit overridden."
    ),
    "ledger_unreadable": (
        "The record of first publishes (settings/first-publishes) cannot be read, so no new "
        "article can go out. Delete that document to repair it, then approve again."
    ),
    "portfolio_not_configured": "Publishing to the portfolio is not configured.",
}
_SUPERSEDED_PAGE: Final = (
    "The live page no longer holds the article's last published content (a correction or an "
    "unpublish took over, or the page was written another way). Nothing was written."
)
_REPLACED_PAGE: Final = (
    "The page was taken down or published again before it showed the new render (an unpublish "
    "or a correction took over)."
)
_PAGE_MISMATCH: Final = (
    "The live page does not hold what publishing this article wrote, though the article is "
    "still published at that content (the page was written another way, or the article no "
    "longer composes the same document). Nothing was written; publish the article again to "
    "bring its page back in line."
)


@dataclass(frozen=True, slots=True)
class PublishRuntime:
    """What the steps use besides the services (tests replace these)."""

    settings: Callable[[], PublishSettings] = publish_settings
    portfolio: Callable[[PublishSettings], PortfolioClient] = field(
        default=PortfolioClient.from_settings
    )
    site: Callable[[PublishSettings], LocalSiteClient] = field(
        default=LocalSiteClient.from_settings
    )
    sleep: Callable[[float], Awaitable[None]] = asyncio.sleep


class _Superseded(Exception):
    """The article no longer names this job (raised inside a CAS mutation)."""


@dataclass(frozen=True, slots=True)
class _Env:
    services: Services
    settings: PublishSettings
    now: datetime

    @property
    def store(self) -> Store:
        return self.services.store


def register_jobs(registry: JobRegistry, *, runtime: PublishRuntime | None = None) -> None:
    """Register ``publish.article``, ``publish.unpublish``, ``publish.staging`` and
    ``publish.rerender``."""
    jobs = _PublishJobs(runtime or PublishRuntime())
    registry.register(
        PUBLISH_ARTICLE,
        [
            Step("check", jobs.check),
            Step("render", jobs.guarded("publish", jobs.render)),
            Step("upsert", jobs.guarded("publish", jobs.upsert)),
            Step("dispatch", jobs.guarded("publish", jobs.dispatch_publish)),
            Step("wait_build", jobs.guarded("publish", jobs.wait_build_publish)),
            Step("verify", jobs.guarded("publish", jobs.verify)),
            Step("finalize", jobs.guarded("publish", jobs.finalize)),
        ],
    )
    registry.register(
        PUBLISH_UNPUBLISH,
        [
            Step("upsert", jobs.guarded("unpublish", jobs.unpublish_upsert)),
            Step("dispatch", jobs.guarded("unpublish", jobs.dispatch_unpublish)),
            Step("wait_build", jobs.guarded("unpublish", jobs.wait_build_unpublish)),
            Step("verify", jobs.guarded("unpublish", jobs.unpublish_verify)),
            Step("finalize", jobs.guarded("unpublish", jobs.unpublish_finalize)),
        ],
    )
    registry.register(
        PUBLISH_STAGING,
        [
            Step("render", jobs.staging_render),
            Step("upsert", jobs.staging_upsert),
            Step("dispatch", jobs.staging_dispatch),
        ],
    )
    registry.register(
        PUBLISH_RERENDER,
        [
            Step("render", jobs.rerender_guarded(jobs.rerender_render)),
            Step("upsert", jobs.rerender_guarded(jobs.rerender_upsert)),
            Step("refresh", jobs.rerender_guarded(jobs.rerender_refresh)),
            Step("verify", jobs.rerender_guarded(jobs.rerender_verify)),
            Step("finalize", jobs.rerender_guarded(jobs.rerender_finalize)),
        ],
    )


def schedule_entries(cadence: CadenceSettings) -> list[ScheduleEntry]:
    """None: publishes are delayed jobs started by owner actions (contract section 8)."""
    return []


# --------------------------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------------------------


def _article_id(ctx: StepContext) -> str:
    try:
        return ArticleJobInput.from_json(ctx.input).article_id
    except (ValueError, ValidationError):
        raise JobFailed("invalid_input") from None


def _publish_input(ctx: StepContext) -> PublishInput:
    try:
        return PublishInput.from_json(ctx.input)
    except (ValueError, ValidationError):
        raise JobFailed("invalid_input") from None


def _rerender_input(ctx: StepContext) -> RerenderInput:
    try:
        return RerenderInput.from_json(ctx.input)
    except (ValueError, ValidationError):
        raise JobFailed("invalid_input") from None


def _rerender_ready(article: Article, inp: RerenderInput) -> bool:
    """Whether ``article`` is still published and live at the content and version a re-render
    was asked for, that content is the one last published (nothing waits for a correction) and
    it was not published again since (a correction cycle that changed no content included)."""
    publish = article.publish
    sha = article.compute_sha256()
    return (
        article.status is S.PUBLISHED
        and publish.live
        and publish.slug is not None
        and publish.slug == article.meta.slug
        and publish.published_at is not None
        and article.version == inp.version == publish.last_published_version
        and sha == inp.content_sha256 == publish.last_published_sha256
        and publish.last_published_at == inp.last_published_at
    )


def _minor(ctx: StepContext) -> bool:
    """Whether the owner marked this publish minor (an auto-publish never is)."""
    inp = _publish_input(ctx)
    return inp.minor and not inp.auto


def _output(ctx: StepContext, step: str) -> dict[str, JsonValue]:
    value = ctx.outputs.get(step)
    if not isinstance(value, dict):
        raise JobFailed("invalid_state", f"The {step} step left no result.")
    return value


def _checkpoint(ctx: StepContext) -> dict[str, JsonValue]:
    value = ctx.output
    return dict(value) if isinstance(value, dict) else {}


def _page_written(ctx: StepContext) -> bool:
    """Whether this run's ``upsert`` step wrote the published page: it finished, or it
    checkpointed ``created`` the moment the page existed (``publishedAt`` is recorded after)."""
    return "upsert" in ctx.outputs or _checkpoint(ctx).get("created") is not None


def _text(value: JsonValue, name: str) -> str:
    if not isinstance(value, str) or not value:
        raise JobFailed("invalid_state", f"The step result has no {name}.")
    return value


async def _read_article(store: Store, article_id: str) -> Stored[Article]:
    try:
        return await read_doc(store, Article, article_id)
    except NotFound:
        raise JobFailed("article_missing") from None
    except InvalidStoredDocument:
        raise JobFailed("article_unreadable") from None


async def _compose(article: Article) -> str:
    try:
        return await asyncio.to_thread(compose_document, article.meta, article.markdown)
    except (MetaIncomplete, FrontmatterError):
        raise JobFailed("meta_incomplete") from None


async def _first_pass(document: str) -> RenderedArticle:
    try:
        return await asyncio.to_thread(render_article, document)
    except SourceTooLargeError:
        raise JobFailed("markdown_too_large") from None
    except FrontmatterError:
        raise JobFailed("meta_incomplete") from None
    except ContractUnavailableError:
        raise JobFailed("contract_unavailable") from None


def _render_failure(exc: RenderFailed) -> JobFailed:
    code = f"render_{exc.code}" if exc.code.isidentifier() else "render_failed"
    return JobFailed(code[:64], "A publish asset could not be rendered.")


def _portfolio_failure(exc: PortfolioError) -> Exception:
    """Transient GitHub trouble is retried by the runner; the rest fails the publish."""
    if exc.transient:
        return exc
    if exc.code == "not_configured":
        return JobFailed("portfolio_not_configured", _HOLD_DETAIL["portfolio_not_configured"])
    return JobFailed(f"portfolio_{exc.code}", "The portfolio build could not be started.")


def _previous_slugs(article: Article, slug: str) -> list[str]:
    old = [*article.publish.previous_slugs]
    if article.publish.slug is not None:
        old.append(article.publish.slug)
    return [item for item in dict.fromkeys(old) if item != slug]


def _updated_at(doc: dict[str, object]) -> str:
    value = doc.get("updatedAt")
    if not isinstance(value, str):
        raise JobFailed("invalid_state", "The document has no updatedAt.")
    return value


def _article_url(settings: PublishSettings, slug: str) -> str:
    try:
        return settings.article_url(slug)
    except ValueError:
        raise JobFailed(
            "portfolio_not_configured", _HOLD_DETAIL["portfolio_not_configured"]
        ) from None


def _compact(stamp: str) -> str:
    return "".join(char for char in stamp if char.isdigit())


def _blocklist_code(texts: dict[str, str], blocklist: Blocklist) -> str | None:
    """``blocklist_hit`` / ``blocklist_not_configured`` when ``texts`` may not leave the app."""
    try:
        check_texts(texts, blocklist)
    except BlocklistNotConfigured:
        return "blocklist_not_configured"
    except ConfidentialText:
        return "blocklist_hit"
    return None


# --------------------------------------------------------------------------------------------
# The job steps
# --------------------------------------------------------------------------------------------


class _PublishJobs:
    def __init__(self, runtime: PublishRuntime) -> None:
        self.runtime = runtime

    def _env(self) -> _Env:
        services = step_services()
        return _Env(services=services, settings=self.runtime.settings(), now=services.clock.now())

    def _now(self, env: _Env) -> datetime:
        return env.services.clock.now()

    async def _changed(self, ctx: StepContext, article_id: str) -> None:
        await ctx.emit(ENTITY_CHANGED, entity_changed("article", article_id))

    async def _title(self, env: _Env, article: Article) -> str | None:
        """The article title for a push, only when the current blocklist clears it."""
        try:
            blocklist, _ = await read_singleton(env.store, Blocklist, now=to_iso(env.now))
        except (StoreError, InvalidStoredDocument):
            return None
        return cleared_title(article.meta.title, blocklist)

    async def _push(
        self, env: _Env, prefix: str, article: Article, *, url: str | None = None
    ) -> None:
        await push_notice(
            env.services.notifier,
            prefix,
            await self._title(env, article),
            url=url or studio_path(article.id),
            tag=f"publish:{article.id}",
            article_id=article.id,
        )

    async def _screen(self, env: _Env, texts: Callable[[], dict[str, str]]) -> str | None:
        """The current blocklist over ``texts()`` (built in a thread): a hold or failure code,
        or ``None`` when everything may leave the app."""
        blocklist, _ = await read_singleton(env.store, Blocklist, now=to_iso(env.now))

        def check() -> str | None:
            return _blocklist_code(texts(), blocklist)

        return await asyncio.to_thread(check)

    async def _disclaimer(self, env: _Env) -> str | None:
        policy, _ = await read_singleton(env.store, EmployerPolicy, now=to_iso(env.now))
        return policy.disclaimer_long

    # ---------------------------------------------------------------------- failure handling

    def guarded(
        self, operation: Operation, step: Callable[[StepContext], Awaitable[JsonValue]]
    ) -> Callable[[StepContext], Awaitable[JsonValue]]:
        """Run ``step``; on a failure move the article to publish_failed and alert."""

        async def run(ctx: StepContext) -> JsonValue:
            try:
                return await step(ctx)
            except JobFailed as exc:
                if exc.code != "superseded":
                    await self._fail(ctx, operation, exc.code)
                elif operation == "publish":
                    await self._release(ctx)
                raise
            except (ClaimLost, JobDeferred):
                raise
            except Exception as exc:
                if not await self._last_attempt(ctx):
                    raise
                code = f"{operation}_error"
                _logger.warning(
                    "publish_step_error",
                    extra={
                        "job_id": ctx.job_id,
                        "publish_code": code,
                        "error_type": type(exc).__name__,
                    },
                )
                await self._fail(ctx, operation, code)
                raise JobFailed(code, "Publishing hit an unexpected error.") from None

        return run

    async def _last_attempt(self, ctx: StepContext) -> bool:
        try:
            job = await step_services().jobs.get(ctx.job_id)
        except Exception:  # cannot tell: let the runner retry
            return False
        return ctx.attempt >= job.max_attempts

    async def _release(self, ctx: StepContext) -> None:
        """Release the first-publish reservation this run made, if it made one (best effort:
        one never released expires with the window, :mod:`blogwriter.publish.rate`)."""
        try:
            article_id = _article_id(ctx)
            services = step_services()
            released = await release_first_publish(
                services.store, article_id, job_id=ctx.job_id, now=services.clock.now()
            )
        except (JobFailed, JobDeferred, StoreError):
            _logger.warning("publish_reservation_not_released", extra={"job_id": ctx.job_id})
            return
        if released:
            _logger.info(
                "publish_reservation_released",
                extra={"article_id": article_id, "job_id": ctx.job_id},
            )

    async def _fail(self, ctx: StepContext, operation: Operation, code: str) -> None:
        """publishing/unpublishing -> publish_failed (if the article is still this job's),
        then the ``publish_failed`` alert, a push and the release of this run's first-publish
        reservation, unless the run wrote the page (:func:`_page_written`: the article went
        live, and its ``publishedAt`` may not be recorded yet). Never hides the original
        failure."""
        try:
            article_id: str | None = _article_id(ctx)
        except JobFailed:
            article_id = None
        if article_id is None:
            emit_alert("publish_failed", None)
            return
        if operation == "publish" and not _page_written(ctx):
            await self._release(ctx)
        try:
            env = self._env()
            article = (await _read_article(env.store, article_id)).doc
        except (JobFailed, JobDeferred, StoreError):
            emit_alert("publish_failed", article_id)
            return
        active = S.PUBLISHING if operation == "publish" else S.UNPUBLISHING
        if article.status is active and article.publish.job_id == ctx.job_id:

            def update(doc: Article) -> Article:
                if doc.publish.job_id != ctx.job_id:
                    raise _Superseded()
                publish = doc.publish.model_copy(update={"last_error": code})
                return doc.model_copy(update={"publish": publish})

            try:
                await transition(
                    env.store,
                    article.id,
                    S.PUBLISH_FAILED,
                    actor="system",
                    now=self._now(env),
                    reason=code,
                    update=update,
                )
            except (_Superseded, TransitionError, TransitionRefused):
                pass
            except StoreError:
                _logger.error("publish_failure_not_recorded", extra={"article_id": article.id})
            else:
                await self._changed(ctx, article.id)
        emit_alert("publish_failed", article.id)
        prefix = "Publish failed: " if operation == "publish" else "Unpublish failed: "
        await self._push(env, prefix, article)
        _logger.warning(
            "publish_failed",
            extra={
                "article_id": article.id,
                "job_id": ctx.job_id,
                "publish_code": code,
                "operation": operation,
            },
        )

    async def _job_active(self, env: _Env, job_id: str) -> bool:
        try:
            job = await env.services.jobs.get(job_id)
        except NotFound:
            return False
        return job.is_active

    async def _stale_job(self, ctx: StepContext, env: _Env, article: Article) -> str | None:
        """The job id the article names when it is another job that has finished (a reference
        left by an earlier publish, the pipeline's auto path does not set it): not a rival."""
        named = article.publish.job_id
        if named is None or named == ctx.job_id:
            return None
        return None if await self._job_active(env, named) else named

    # ---------------------------------------------------------------------- article ownership

    async def _to_operation(
        self,
        ctx: StepContext,
        env: _Env,
        article_id: str,
        operation: Operation,
        *,
        version: int | None = None,
        stale: str | None = None,
    ) -> Stored[Article]:
        target = S.PUBLISHING if operation == "publish" else S.UNPUBLISHING

        def update(doc: Article) -> Article:
            if doc.publish.job_id not in (None, ctx.job_id, stale):
                raise _Superseded()
            if version is not None and doc.version != version:
                raise _Superseded()
            publish = doc.publish.model_copy(
                update={"last_operation": operation, "job_id": ctx.job_id, "last_error": None}
            )
            return doc.model_copy(update={"publish": publish, "last_error": None})

        try:
            stored = await transition(
                env.store, article_id, target, actor="system", now=self._now(env), update=update
            )
        except TransitionRefused as exc:
            raise JobFailed(exc.code) from None
        except (_Superseded, TransitionError):
            raise JobFailed("superseded", "A newer publish took over.") from None
        await self._changed(ctx, article_id)
        return stored

    async def _owned(self, ctx: StepContext, env: _Env, operation: Operation) -> Stored[Article]:
        """The article while this job owns it; a run retried from publish_failed takes it back
        (a first publish reserves its place again first: its failure released it)."""
        stored = await _read_article(env.store, _article_id(ctx))
        article = stored.doc
        active = S.PUBLISHING if operation == "publish" else S.UNPUBLISHING
        ours = article.publish.job_id == ctx.job_id
        if article.status is active and ours:
            return stored
        retried = (
            article.status is S.PUBLISH_FAILED
            and article.publish.last_operation == operation
            and ours
        )
        if not retried:
            raise JobFailed("superseded", "A newer publish took over.")
        if operation == "publish" and first_publish(article):
            code = await self._reserve(ctx, env, article, _publish_input(ctx))
            if code is not None:
                await self._failed_again(ctx, env, article.id, code)
                raise JobFailed(code, _HOLD_DETAIL.get(code))
        return await self._to_operation(ctx, env, article.id, operation)

    async def _failed_again(self, ctx: StepContext, env: _Env, article_id: str, code: str) -> None:
        """A retried run that may not go on: record ``code`` on the publish_failed article (both
        ``lastError`` fields, as a failure records them)."""
        stamp = to_iso(self._now(env))

        def mutate(doc: Article) -> Article:
            if doc.status is not S.PUBLISH_FAILED or doc.publish.job_id != ctx.job_id:
                raise _Superseded()
            publish = doc.publish.model_copy(update={"last_error": code})
            return doc.model_copy(
                update={
                    "publish": publish,
                    "last_error": code,
                    "updated_at": stamp,
                    "updated_by": "system",
                }
            )

        try:
            await update_doc(env.store, Article, article_id, mutate)
        except _Superseded:
            raise JobFailed("superseded", "A newer publish took over.") from None
        await self._changed(ctx, article_id)

    async def _update_publish(
        self, ctx: StepContext, env: _Env, article_id: str, operation: Operation, **changes: object
    ) -> Stored[Article]:
        """Write publish fields while this job owns the article (no status change)."""
        active = S.PUBLISHING if operation == "publish" else S.UNPUBLISHING
        stamp = to_iso(self._now(env))
        corrections = changes.pop("corrections", None)

        def mutate(doc: Article) -> Article:
            if doc.status is not active or doc.publish.job_id != ctx.job_id:
                raise _Superseded()
            update: dict[str, object] = {
                "publish": doc.publish.model_copy(update=changes),
                "updated_at": stamp,
                "updated_by": "system",
            }
            if corrections is not None:
                update["corrections"] = corrections
            return doc.model_copy(update=update)

        try:
            return await update_doc(env.store, Article, article_id, mutate)
        except _Superseded:
            raise JobFailed("superseded", "A newer publish took over.") from None

    # ---------------------------------------------------------------------- publish.article

    async def check(self, ctx: StepContext) -> JsonValue:
        """The ``check`` step (module docs). A run that stops here without moving the article
        on (a hold, ``superseded``, the portfolio hold, a failed move, an error on its last
        attempt) releases the first-publish reservation it holds: one an earlier attempt made
        before it died stays for the next attempt, and the next attempt may stop earlier."""
        try:
            return await self._check(ctx)
        except JobFailed:
            await self._release(ctx)
            raise
        except (ClaimLost, JobDeferred):
            raise  # the step runs again (here or on another replica): the reservation holds
        except Exception:
            if await self._last_attempt(ctx):
                await self._release(ctx)
            raise

    async def _check(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        inp = _publish_input(ctx)
        stored = await _read_article(env.store, inp.article_id)
        article = stored.doc
        if article.status is S.PUBLISHING and article.publish.job_id == ctx.job_id:
            return {"articleId": article.id, "version": article.version}
        retry = (
            article.status is S.PUBLISH_FAILED
            and article.publish.last_operation == "publish"
            and article.publish.job_id == ctx.job_id
        )
        stale = await self._stale_job(ctx, env, article)
        current = article.status is S.APPROVED and article.publish.job_id in (
            None,
            ctx.job_id,
            stale,
        )
        if not (retry or current) or article.version != inp.version:
            raise JobFailed("superseded", "The article changed or a newer publish took over.")
        code = await self._hold_reason(env, article, inp)
        if code is not None:
            await self._hold(ctx, env, article, code)
            raise JobFailed(code, _HOLD_DETAIL.get(code))
        if not env.settings.portfolio_configured:
            await self._wait_for_portfolio(ctx, env, article, stale=stale)
            if not self.runtime.settings().portfolio_configured:
                await self._hold(ctx, env, article, "portfolio_not_configured")
                raise JobFailed(
                    "portfolio_not_configured", _HOLD_DETAIL["portfolio_not_configured"]
                )
        if first_publish(article):
            code = await self._reserve(ctx, env, article, inp)
            if code is not None:
                await self._hold(ctx, env, article, code)
                raise JobFailed(code, _HOLD_DETAIL.get(code))
        moved = await self._to_operation(
            ctx, env, article.id, "publish", version=inp.version, stale=stale
        )
        _logger.info("article_publishing", extra={"article_id": article.id, "job_id": ctx.job_id})
        return {"articleId": article.id, "version": moved.doc.version}

    async def _hold_reason(self, env: _Env, article: Article, inp: PublishInput) -> str | None:
        """Why this publish must not go ahead now (``None``: it may)."""
        stamp = to_iso(env.now)
        if past_max_lateness(inp.publish_at, env.now, PUBLISH_MAX_LATENESS):
            return "publish_late"
        meta = article.meta
        if meta.missing_for_publish():
            return "meta_incomplete"
        try:
            to_frontmatter(meta)
        except (MetaIncomplete, FrontmatterError):
            return "meta_incomplete"
        sha = article.compute_sha256()
        report = article.gates
        if report is None or report.content_sha256 != sha:
            return "report_stale"
        auto = inp.auto or article.publish.auto
        if (auto and not report.auto_publish_ready) or (not auto and report.blocking()):
            return "gates_blocking"
        if not article.clearance.valid_for(sha):
            return "clearance_required"
        policy, _ = await read_singleton(env.store, EmployerPolicy, now=stamp)
        disclaimer = policy.disclaimer_long
        corrections = dated_corrections(article, env.now)
        blocked = await self._screen(
            env,
            lambda: article_texts(article, corrections=corrections, disclaimer=disclaimer),
        )
        if blocked is not None:
            return blocked
        search = search_texts(meta.seo_title, meta.seo_description)
        if search_topic_findings(search, policy, acknowledged=acknowledged_topics(report)):
            return FORBIDDEN_TOPIC_PROBLEM
        brand, _ = await read_singleton(env.store, BrandKit, now=stamp)
        if not brand.complete:
            return "brand_incomplete"
        if auto:
            reason = await self._auto_reason(env, article, inp)
            if reason is not None:
                return reason
        slug = meta.slug
        if slug is None:
            return "meta_incomplete"
        existing = await read_published(env.store, PUBLISHED_CONTAINER, slug)
        if existing is not None and not article.owns_slug(slug):
            return "slug_taken"
        return None

    async def _reserve(
        self, ctx: StepContext, env: _Env, article: Article, inp: PublishInput
    ) -> str | None:
        """A first publish reserves its place in the ledger of first publishes, or the code it
        holds on (:func:`~blogwriter.publish.rate.reserve_first_publish`: no overlap with a live
        article or another first publish under way beyond what the owner overrode gate 4 for,
        and under the limit of new articles per 7 days unless the owner lifted it for this
        publish, never on the auto path). A ledger that cannot be read holds
        ``ledger_unreadable``: nothing can be decided until the owner repairs it."""
        auto = inp.auto or article.publish.auto
        now = self._now(env)
        cadence, _ = await read_singleton(env.store, CadenceSettings, now=to_iso(now))
        try:
            reservation = await reserve_first_publish(
                env.store,
                article,
                job_id=ctx.job_id,
                now=now,
                limit=cadence.max_new_articles_per_week,
                override=inp.override_rate_limit and not auto and inp.origin == "owner",
            )
        except LedgerUnreadable:
            _logger.error(
                "publish_ledger_unreadable", extra={"article_id": article.id, "job_id": ctx.job_id}
            )
            return "ledger_unreadable"
        if reservation.overridden:  # recorded on the reservation too (rateLimitOverridden)
            _logger.info(
                "publish_rate_limit_overridden",
                extra={"article_id": article.id, "job_id": ctx.job_id},
            )
        return reservation.hold

    async def _auto_reason(self, env: _Env, article: Article, inp: PublishInput) -> str | None:
        """The auto path: not paused, allowed, not review-only, veto notice delivered in time."""
        stamp = to_iso(env.now)
        autonomy, _ = await read_singleton(env.store, AutonomySettings, now=stamp)
        if autonomy.paused:
            return "autonomy_paused"
        if not auto_publish_decision(autonomy, now=env.now).allowed:
            return "auto_publish_not_allowed"
        flags = article.calibration
        if article.review_only or (flags is not None and flags.review_only):
            return "review_only"
        veto = article.veto
        # Only a notice (or a veto) given for this approval counts: an approved article's
        # ``statusChangedAt`` is the approval, and a notice from an earlier approval of the same
        # article (pulled back, vetoed, re-run) says nothing about this content.
        approved_at = parse_iso(article.status_changed_at) if article.status is S.APPROVED else None

        def current(stamp: str | None) -> bool:
            return stamp is not None and (approved_at is None or parse_iso(stamp) >= approved_at)

        if veto is not None and current(veto.vetoed_at):
            return "vetoed"
        sent_at = veto.sent_at if veto is not None else None
        if veto is None or sent_at is None or not current(sent_at):
            return "veto_notice_missing"
        if veto.delivered is not True:
            return "veto_not_delivered"
        cadence, _ = await read_singleton(env.store, CadenceSettings, now=stamp)
        lead = timedelta(hours=cadence.min_veto_lead_hours)
        if parse_iso(sent_at) > parse_iso(inp.publish_at) - lead:
            return "veto_notice_late"
        return None

    async def _hold(self, ctx: StepContext, env: _Env, article: Article, code: str) -> None:
        """approved (or publish_failed) -> in_review with ``lastError``, alert and push."""

        def update(doc: Article) -> Article:
            publish = doc.publish.model_copy(update={"last_error": code})
            return doc.model_copy(update={"publish": publish, "last_error": code})

        try:
            await transition(
                env.store,
                article.id,
                S.IN_REVIEW,
                actor="system",
                now=self._now(env),
                reason=code,
                update=update,
            )
        except (TransitionError, TransitionRefused):
            return
        await self._changed(ctx, article.id)
        emit_alert("needs_attention", article.id)
        await self._push(env, "Publish held: ", article)
        _logger.warning(
            "publish_held",
            extra={"article_id": article.id, "job_id": ctx.job_id, "publish_code": code},
        )

    async def _wait_for_portfolio(
        self, ctx: StepContext, env: _Env, article: Article, *, stale: str | None
    ) -> None:
        """Stop in a visible waiting state until the portfolio is configured (never silently):
        the first time, record ``lastError``, alert and push; then ``waiting_input``."""
        if _checkpoint(ctx).get("waiting") != "portfolio":
            code = "portfolio_not_configured"
            stamp = to_iso(self._now(env))

            def mutate(doc: Article) -> Article:
                if doc.publish.job_id not in (None, ctx.job_id, stale):
                    raise _Superseded()
                publish = doc.publish.model_copy(update={"last_error": code, "job_id": ctx.job_id})
                return doc.model_copy(update={"publish": publish, "updated_at": stamp})

            try:
                await update_doc(env.store, Article, article.id, mutate)
            except _Superseded:
                raise JobFailed("superseded", "A newer publish took over.") from None
            await self._changed(ctx, article.id)
            emit_alert("needs_attention", article.id)
            await push_notice(
                env.services.notifier,
                "Publishing waits for portfolio settings: ",
                await self._title(env, article),
                url="/settings/integrations",
                tag=f"publish:{article.id}",
                article_id=article.id,
            )
            _logger.warning(
                "publish_waiting_for_portfolio",
                extra={"article_id": article.id, "job_id": ctx.job_id},
            )
            await ctx.checkpoint({"waiting": "portfolio"})
        missing = ", ".join(env.settings.missing_for_publish())
        await ctx.wait_for_input(f"{PORTFOLIO_PROMPT} Missing: {missing}.", key="portfolio")

    async def _prepare(self, env: _Env, article: Article) -> PreparedAssets:
        blobs = require_service(env.services.blobs, "storage")
        renderer = require_service(env.services.render, "render")
        document = await _compose(article)
        first = await _first_pass(document)
        stamp = to_iso(env.now)
        brand, _ = await read_singleton(env.store, BrandKit, now=stamp)
        pillars, _ = await read_singleton(env.store, PillarSettings, now=stamp)
        try:
            return await prepare_assets(
                article,
                first_pass=first,
                blobs=blobs,
                render=renderer,
                brand=brand,
                pillars=pillars,
            )
        except AssetError as exc:
            raise JobFailed(exc.code, "A publish asset could not be prepared.") from None
        except RenderFailed as exc:
            if exc.code == "timeout":
                raise
            raise _render_failure(exc) from None

    async def _sources(self, store: Store, article: Article) -> dict[str, SourceCitation]:
        if article.brief_id is None:
            return {}
        try:
            brief = (await read_doc(store, Brief, article.brief_id)).doc
        except (NotFound, InvalidStoredDocument):
            return {}
        return {citation.id: citation for citation in brief.citations}

    async def _build(
        self,
        env: _Env,
        article: Article,
        prepared: PreparedAssets,
        *,
        corrections: Sequence[Correction],
        modified_at: str,
    ) -> dict[str, object]:
        """The validated published document (second render pass); ``modified_at`` is its
        content-modified date (:func:`~blogwriter.publish.state.content_modified_at`)."""
        site = env.settings.site_origin
        if site is None:
            raise JobFailed("portfolio_not_configured", _HOLD_DETAIL["portfolio_not_configured"])
        document = await _compose(article)
        try:
            rendered = await asyncio.to_thread(render_published, document, prepared)
        except AssetError as exc:
            raise JobFailed(exc.code, "The rendered assets no longer match the article.") from None
        except SourceTooLargeError:
            raise JobFailed("markdown_too_large") from None
        except ContractUnavailableError:
            raise JobFailed("contract_unavailable") from None
        hero = prepared.hero
        doc = build_published_document(
            article,
            rendered,
            prepared.assets,
            now=env.now,
            site_origin=site,
            hero=PublishedImage(hero.url, hero.width, hero.height, hero_alt(article, prepared)),
            sources=await self._sources(env.store, article),
            markdown=document,
            corrections=corrections,
            disclaimer=await self._disclaimer(env),
            content_modified_at=modified_at,
        )
        try:
            await validate_document(doc, now=env.now)
        except ContractViolation:
            raise JobFailed(
                "contract_invalid", "The published document breaks the contract."
            ) from None
        except ContractUnavailableError:
            raise JobFailed("contract_unavailable") from None
        blocked = await self._screen(env, lambda: document_texts(doc))
        if blocked is not None:
            raise JobFailed(blocked, _HOLD_DETAIL[blocked])
        return doc

    async def render(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        article = (await self._owned(ctx, env, "publish")).doc
        prepared = await self._prepare(env, article)
        await self._build(
            env,
            article,
            prepared,
            corrections=dated_corrections(article, env.now),
            modified_at=content_modified_at(article, env.now, minor=_minor(ctx)),
        )
        _logger.info(
            "publish_assets_ready",
            extra={"article_id": article.id, "job_id": ctx.job_id, "assets": len(prepared.assets)},
        )
        return prepared.to_json()

    def _prepared(self, ctx: StepContext, article: Article) -> PreparedAssets:
        try:
            prepared = PreparedAssets.from_json(ctx.outputs.get("render"))
        except (ValueError, ValidationError):
            raise JobFailed("invalid_state", "The render step left no assets.") from None
        if (
            prepared.content_sha256 != article.compute_sha256()
            or prepared.version != article.version
        ):
            raise JobFailed(
                "content_changed", "The article changed after its assets were rendered."
            )
        return prepared

    async def upsert(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        article = (await self._owned(ctx, env, "publish")).doc
        prepared = self._prepared(ctx, article)
        slug = prepared.slug
        corrections = dated_corrections(article, env.now)
        modified_at = content_modified_at(article, env.now, minor=_minor(ctx))
        doc = await self._build(
            env, article, prepared, corrections=corrections, modified_at=modified_at
        )
        previous = _previous_slugs(article, slug)
        if len(previous) > MAX_PREVIOUS_SLUGS:
            raise JobFailed("too_many_redirects", "This article was renamed too often.")
        await self._write_owned(ctx, env, article, slug, doc, PUBLISHED_CONTAINER)
        await self._update_publish(
            ctx,
            env,
            article.id,
            "publish",
            slug=slug,
            previous_slugs=previous,
            live=True,
            published_at=article.publish.published_at or to_iso(env.now),
            content_modified_at=modified_at,
            assets=list(prepared.assets),
            corrections=corrections,
        )
        for old in previous:
            stub = redirect_stub(old, slug, now=env.now)
            try:
                await write_published(
                    env.store, PUBLISHED_CONTAINER, stub, now=env.now, mode="upsert"
                )
            except ContractViolation:
                raise JobFailed(
                    "contract_invalid", "A redirect stub breaks the contract."
                ) from None
        await self._changed(ctx, article.id)
        return {
            "slug": slug,
            "updatedAt": _updated_at(doc),
            "previousSlugs": cast(JsonValue, previous),
        }

    async def _write_owned(
        self,
        ctx: StepContext,
        env: _Env,
        article: Article,
        slug: str,
        doc: dict[str, object],
        container: PublishedContainer,
    ) -> None:
        """Write the document under ``slug``: overwrite when the article owns it (or this step
        created it before a crash), else create it, so a slug that another document took in the
        meantime is ``slug_taken``, never overwritten."""
        created = _checkpoint(ctx).get("created") == slug
        if article.owns_slug(slug) or created:
            await self._write(env, container, doc, "upsert")
            return
        try:
            await self._write(env, container, doc, "create")
        except Conflict:
            existing = await read_published(env.store, container, slug)
            mine = existing is not None and existing.get("mdxContent") == doc.get("mdxContent")
            if not mine:
                raise JobFailed("slug_taken", _HOLD_DETAIL["slug_taken"]) from None
            await self._write(env, container, doc, "upsert")
        await ctx.checkpoint({"created": slug})

    async def _write(
        self,
        env: _Env,
        container: PublishedContainer,
        doc: dict[str, object],
        mode: Literal["create", "upsert"],
    ) -> None:
        try:
            await write_published(env.store, container, doc, now=env.now, mode=mode)
        except ContractViolation:
            raise JobFailed(
                "contract_invalid", "The published document breaks the contract."
            ) from None
        except ContractUnavailableError:
            raise JobFailed("contract_unavailable") from None

    # ---------------------------------------------------------------------- dispatch and build

    def _client(self, settings: PublishSettings) -> PortfolioClient:
        try:
            return self.runtime.portfolio(settings)
        except PortfolioError as exc:
            raise _portfolio_failure(exc) from None

    def _site(self, settings: PublishSettings) -> LocalSiteClient:
        try:
            return self.runtime.site(settings)
        except PortfolioError as exc:
            raise _portfolio_failure(exc) from None

    async def _revalidate(self, ctx: StepContext, env: _Env) -> JsonValue:
        """The portfolio runs in this replica: drop its cached copies of the changed pages (the
        article, its old slugs and the lists that show it). Idempotent, so a resumed step just
        asks again."""
        upserted = _output(ctx, "upsert")
        slugs = [_text(upserted.get("slug"), "slug")]
        previous = upserted.get("previousSlugs")
        if isinstance(previous, list):
            slugs.extend(item for item in previous if isinstance(item, str) and item not in slugs)
        async with self._site(env.settings) as site:
            try:
                await site.revalidate(slugs)
            except PortfolioError as exc:
                raise _portfolio_failure(exc) from None
        _logger.info("portfolio_revalidated", extra={"job_id": ctx.job_id})
        return {"revalidated": cast(JsonValue, slugs)}

    async def _find_run(
        self,
        env: _Env,
        client: PortfolioClient,
        workflow: str,
        correlation: str,
        *,
        within: timedelta,
    ) -> int | None:
        deadline = self._now(env) + within
        pause = min(env.settings.poll_seconds, FIND_RUN_POLL_SECONDS)
        while True:
            try:
                found = await client.find_run(workflow, correlation)
            except PortfolioError as exc:
                if not exc.transient:
                    raise _portfolio_failure(exc) from None
                found = None
            if found is not None:
                return found
            if self._now(env) >= deadline:
                return None
            await self.runtime.sleep(pause)

    async def _dispatch_run(
        self,
        ctx: StepContext,
        env: _Env,
        client: PortfolioClient,
        workflow: str,
        *,
        find: bool,
        suffix: str = "",
    ) -> int | None:
        """Dispatch once and (with ``find``) return the run: ``correlation`` is recorded
        before the dispatch, ``dispatched`` after it and ``run`` once found, so a resumed step
        re-attaches instead of dispatching again.

        A step resumed between the dispatch and its receipt (a crash, a lost answer) looks for
        the run first, for every workflow (staging previews too): GitHub may have it already.
        Without ``find`` the run found that way is recorded but not returned."""
        key_correlation, key_sent, key_run = (
            f"correlation{suffix}",
            f"dispatched{suffix}",
            f"run{suffix}",
        )
        remote = dict(ctx.remote_ids)
        if key_run in remote:
            return int(remote[key_run]) if find else None
        correlation = remote.get(key_correlation)
        resumed = correlation is not None
        if correlation is None:
            correlation = correlation_id(ctx.job_id, suffix)
            await ctx.record_remote_id(key_correlation, correlation)
        if key_sent not in remote:
            if resumed:
                found = await self._find_run(
                    env, client, workflow, correlation, within=FIND_RUN_GRACE
                )
                if found is not None:
                    await ctx.record_remote_id(key_run, str(found))
                    return found if find else None
            try:
                await client.dispatch(
                    workflow, ref=env.settings.portfolio_ref, correlation_id=correlation
                )
            except PortfolioError as exc:
                raise _portfolio_failure(exc) from None
            await ctx.record_remote_id(key_sent, "yes")
        if not find:
            return None
        found = await self._find_run(env, client, workflow, correlation, within=FIND_RUN_TIMEOUT)
        if found is None:
            raise JobFailed("run_not_found", "The portfolio build did not start.")
        await ctx.record_remote_id(key_run, str(found))
        _logger.info("portfolio_run_found", extra={"job_id": ctx.job_id, "run_id": found})
        return found

    async def _dispatch_step(self, ctx: StepContext, operation: Operation) -> JsonValue:
        env = self._env()
        article = (await self._owned(ctx, env, operation)).doc
        settings = env.settings
        if settings.local_site:
            return await self._revalidate(ctx, env)
        workflow = settings.portfolio_workflow
        if not settings.portfolio_configured or workflow is None:
            raise JobFailed("portfolio_not_configured", _HOLD_DETAIL["portfolio_not_configured"])
        async with self._client(settings) as client:
            run_id = await self._dispatch_run(ctx, env, client, workflow, find=True)
        if run_id is None:
            raise JobFailed("run_not_found", "The portfolio build did not start.")
        await self._update_publish(ctx, env, article.id, operation, portfolio_run_id=str(run_id))
        return {"runId": run_id}

    async def dispatch_publish(self, ctx: StepContext) -> JsonValue:
        return await self._dispatch_step(ctx, "publish")

    async def dispatch_unpublish(self, ctx: StepContext) -> JsonValue:
        return await self._dispatch_step(ctx, "unpublish")

    async def _wait_build(self, ctx: StepContext, operation: Operation) -> JsonValue:
        env = self._env()
        article = (await self._owned(ctx, env, operation)).doc
        settings = env.settings
        if settings.local_site:
            return {"local": True}  # nothing to build: the site renders from the document
        workflow = settings.portfolio_workflow
        if not settings.portfolio_configured or workflow is None:
            raise JobFailed("portfolio_not_configured", _HOLD_DETAIL["portfolio_not_configured"])
        state: dict[str, JsonValue] = _checkpoint(ctx)
        dispatched = _output(ctx, "dispatch").get("runId")
        run_value = state.get("runId", dispatched)
        if not isinstance(run_value, int):
            raise JobFailed("invalid_state", "The dispatch step left no run.")

        async def redispatched(run_id: int) -> None:
            await self._update_publish(
                ctx, env, article.id, operation, portfolio_run_id=str(run_id)
            )

        async with self._client(settings) as client:
            return await self._await_build(
                ctx, env, client, workflow, state, run_value, redispatched=redispatched
            )

    async def _await_build(
        self,
        ctx: StepContext,
        env: _Env,
        client: PortfolioClient,
        workflow: str,
        state: dict[str, JsonValue],
        run_id: int,
        *,
        redispatched: Callable[[int], Awaitable[None]] | None = None,
    ) -> JsonValue:
        """Poll the portfolio build ``run_id`` until it concludes (``build_failed``,
        ``build_timeout``; ``state`` is the step's checkpoint). A step retried after its build
        failed or timed out dispatches the build again first (``redispatched`` hears of it)."""
        settings = env.settings
        if state.get("failed"):
            # The job was retried after its build failed or timed out: build again.
            count = state.get("redispatches", 0)
            attempt = (count if isinstance(count, int) else 0) + 1
            found = await self._dispatch_run(
                ctx, env, client, workflow, find=True, suffix=f"-{attempt}"
            )
            if found is None:
                raise JobFailed("run_not_found", "The portfolio build did not start.")
            run_id = found
            state = {
                "runId": run_id,
                "startedAt": to_iso(self._now(env)),
                "redispatches": attempt,
            }
            await ctx.checkpoint(state)
            if redispatched is not None:
                await redispatched(run_id)
        elif "startedAt" not in state:
            state = {"runId": run_id, "startedAt": to_iso(self._now(env))}
            await ctx.checkpoint(state)
        started = _text(state.get("startedAt"), "startedAt")
        deadline = parse_iso(started) + timedelta(seconds=settings.build_timeout_seconds)
        while True:
            try:
                status, conclusion = await client.run_status(run_id)
            except PortfolioError as exc:
                if not exc.transient:
                    raise _portfolio_failure(exc) from None
                status, conclusion = "unknown", None
            if status == "completed":
                if conclusion == "success":
                    return {"runId": run_id, "conclusion": "success"}
                await ctx.checkpoint({**state, "failed": "build_failed"})
                raise JobFailed("build_failed", "The portfolio build failed.")
            if self._now(env) >= deadline:
                await ctx.checkpoint({**state, "failed": "build_timeout"})
                raise JobFailed("build_timeout", "The portfolio build took too long.")
            await self.runtime.sleep(settings.poll_seconds)

    async def wait_build_publish(self, ctx: StepContext) -> JsonValue:
        return await self._wait_build(ctx, "publish")

    async def wait_build_unpublish(self, ctx: StepContext) -> JsonValue:
        return await self._wait_build(ctx, "unpublish")

    async def _poll_page(
        self,
        ctx: StepContext,
        env: _Env,
        url: str,
        slug: str,
        done: Callable[[int, bytes], Awaitable[bool]],
    ) -> None:
        """GET the article page (cache-busted) until ``done(status, body)`` or the verify
        timeout: from the portfolio in this replica when it runs here, else ``url`` (the public
        site) through the egress helper. ``done`` may raise ``JobFailed`` to stop."""
        state: dict[str, JsonValue] = _checkpoint(ctx)
        if state.get("failed") or "startedAt" not in state:
            state = {"startedAt": to_iso(self._now(env))}
            await ctx.checkpoint(state)
        started = _text(state.get("startedAt"), "startedAt")
        deadline = parse_iso(started) + timedelta(seconds=env.settings.verify_timeout_seconds)
        site = self._site(env.settings) if env.settings.local_site else None
        polls = 0
        try:
            while True:
                polls += 1
                stamp = _compact(to_iso(self._now(env)))
                answer: tuple[int, bytes] | None
                if site is not None:
                    answer = await site.page(f"{ARTICLE_PATH}{slug}?bw-verify={stamp}")
                else:
                    try:
                        response = await env.services.egress.get(f"{url}?bw-verify={stamp}")
                    except EgressBlockedError:
                        raise JobFailed(
                            "verify_blocked", "The site address is not allowed."
                        ) from None
                    except EgressError:
                        response = None
                    answer = None if response is None else (response.status, response.content)
                if answer is not None and await done(*answer):
                    _logger.info("publish_verified", extra={"job_id": ctx.job_id, "polls": polls})
                    return
                if self._now(env) >= deadline:
                    await ctx.checkpoint({**state, "failed": "verify_timeout"})
                    raise JobFailed("verify_timeout", "The site did not show the change in time.")
                await self.runtime.sleep(env.settings.poll_seconds)
        finally:
            if site is not None:
                await site.aclose()

    async def verify(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        article = (await self._owned(ctx, env, "publish")).doc
        upserted = _output(ctx, "upsert")
        slug = _text(upserted.get("slug"), "slug")
        updated_at = _text(upserted.get("updatedAt"), "updatedAt")
        url = _article_url(env.settings, slug)

        async def live(status: int, body: bytes) -> bool:
            return status == 200 and has_published_marker(body, updated_at)

        await self._poll_page(ctx, env, url, slug, live)
        verified_at = to_iso(self._now(env))
        previous = upserted.get("previousSlugs")
        old_slugs = (
            [item for item in previous if isinstance(item, str)]
            if isinstance(previous, list)
            else []
        )
        urls = publish_urls(env.settings, slug, article.meta, previous_slugs=old_slugs)
        indexnow = await self._indexnow(ctx, env, urls, "publish")
        return {"url": url, "verifiedAt": verified_at, "indexnow": indexnow}

    async def _indexnow(
        self, ctx: StepContext, env: _Env, urls: Sequence[str], operation: str
    ) -> JsonValue:
        """Tell IndexNow which pages the verified change touched: best effort, never raises
        (a resumed step may ping again, which is harmless)."""
        result = await ping_indexnow(
            env.services,
            env.settings,
            urls,
            sleep=self.runtime.sleep,
            job_id=ctx.job_id,
            operation=operation,
        )
        return result.to_json()

    async def finalize(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        stored = await _read_article(env.store, _article_id(ctx))
        article = stored.doc
        verified = _output(ctx, "verify")
        url = _text(verified.get("url"), "url")
        slug = _text(_output(ctx, "upsert").get("slug"), "slug")
        if article.status is S.PUBLISHED and article.publish.job_id == ctx.job_id:
            return {"articleId": article.id, "slug": slug, "version": article.version}
        article = (await self._owned(ctx, env, "publish")).doc
        stamp = to_iso(self._now(env))

        def update(doc: Article) -> Article:
            if doc.publish.job_id != ctx.job_id:
                raise _Superseded()
            publish = doc.publish.model_copy(
                update={
                    "live": True,
                    "slug": slug,
                    "url": url,
                    "verified_at": stamp,
                    "last_published_at": stamp,
                    "last_published_version": doc.version,
                    "last_published_sha256": doc.compute_sha256(),
                    "published_at": doc.publish.published_at or stamp,
                    "minor": None,
                    "last_error": None,
                }
            )
            return doc.model_copy(update={"publish": publish, "last_error": None})

        try:
            moved = await transition(
                env.store,
                article.id,
                S.PUBLISHED,
                actor="system",
                now=self._now(env),
                update=update,
            )
        except (_Superseded, TransitionError):
            raise JobFailed("superseded", "A newer publish took over.") from None
        await self._changed(ctx, article.id)
        await self._push(env, "Published: ", moved.doc)
        _logger.info(
            "article_published",
            extra={"article_id": article.id, "job_id": ctx.job_id, "operation": "publish"},
        )
        return {"articleId": article.id, "slug": slug, "version": moved.doc.version}

    # ---------------------------------------------------------------------- publish.unpublish

    async def unpublish_upsert(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        article = (await self._owned(ctx, env, "unpublish")).doc
        slug = article.publish.slug
        if slug is None:
            raise JobFailed("not_published", "This article has no published page.")
        doc = tombstone(slug, now=env.now)
        await self._write(env, PUBLISHED_CONTAINER, doc, "upsert")
        await self._update_publish(ctx, env, article.id, "unpublish", live=False)
        await self._changed(ctx, article.id)
        return {"slug": slug, "updatedAt": _updated_at(doc)}

    async def unpublish_verify(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        article = (await self._owned(ctx, env, "unpublish")).doc
        slug = _text(_output(ctx, "upsert").get("slug"), "slug")
        url = _article_url(env.settings, slug)

        async def gone(status: int, body: bytes) -> bool:
            return status in _GONE

        await self._poll_page(ctx, env, url, slug, gone)
        verified_at = to_iso(self._now(env))
        urls = unpublish_urls(
            env.settings, slug, article.meta, previous_slugs=article.publish.previous_slugs
        )
        indexnow = await self._indexnow(ctx, env, urls, "unpublish")
        return {"url": url, "verifiedAt": verified_at, "indexnow": indexnow}

    async def unpublish_finalize(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        stored = await _read_article(env.store, _article_id(ctx))
        article = stored.doc
        if article.status is S.UNPUBLISHED and article.publish.job_id == ctx.job_id:
            return {"articleId": article.id}
        article = (await self._owned(ctx, env, "unpublish")).doc
        stamp = to_iso(self._now(env))

        def update(doc: Article) -> Article:
            if doc.publish.job_id != ctx.job_id:
                raise _Superseded()
            publish = doc.publish.model_copy(
                update={"live": False, "url": None, "verified_at": stamp, "last_error": None}
            )
            return doc.model_copy(update={"publish": publish, "last_error": None})

        try:
            moved = await transition(
                env.store,
                article.id,
                S.UNPUBLISHED,
                actor="system",
                now=self._now(env),
                update=update,
            )
        except (_Superseded, TransitionError):
            raise JobFailed("superseded", "A newer operation took over.") from None
        await self._changed(ctx, article.id)
        await self._push(env, "Unpublished: ", moved.doc)
        _logger.info(
            "article_unpublished",
            extra={"article_id": article.id, "job_id": ctx.job_id, "operation": "unpublish"},
        )
        return {"articleId": article.id}

    # ---------------------------------------------------------------------- publish.staging

    async def _staging_article(self, env: _Env, ctx: StepContext) -> Article:
        article = (await _read_article(env.store, _article_id(ctx))).doc
        if article.purpose == "eval":
            raise JobFailed("eval_article", "Eval articles are never published.")
        return article

    async def staging_render(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        article = await self._staging_article(env, ctx)
        prepared = await self._prepare(env, article)
        await self._build(
            env,
            article,
            prepared,
            corrections=dated_corrections(article, env.now),
            modified_at=content_modified_at(article, env.now, minor=False),
        )
        return prepared.to_json()

    async def staging_upsert(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        article = await self._staging_article(env, ctx)
        prepared = self._prepared(ctx, article)
        slug = prepared.slug
        existing = await read_published(env.store, PUBLISHED_CONTAINER, slug)
        if existing is not None and not article.owns_slug(slug):
            raise JobFailed("slug_taken", _HOLD_DETAIL["slug_taken"])
        corrections = dated_corrections(article, env.now)
        modified_at = content_modified_at(article, env.now, minor=False)
        doc = await self._build(
            env, article, prepared, corrections=corrections, modified_at=modified_at
        )
        await self._write(env, STAGING_CONTAINER, doc, "upsert")
        return {"slug": slug, "updatedAt": _updated_at(doc)}

    async def staging_dispatch(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        settings = env.settings
        workflow = settings.preview_workflow
        if not settings.preview_configured or workflow is None:
            raise JobFailed("portfolio_not_configured", _HOLD_DETAIL["portfolio_not_configured"])
        async with self._client(settings) as client:
            await self._dispatch_run(ctx, env, client, workflow, find=False)
        correlation = ctx.remote_ids.get("correlation")
        return {"correlationId": correlation}

    # ---------------------------------------------------------------------- publish.rerender

    def rerender_guarded(
        self, step: Callable[[StepContext], Awaitable[JsonValue]]
    ) -> Callable[[StepContext], Awaitable[JsonValue]]:
        """Run a ``publish.rerender`` step; on a failure alert and push (:meth:`_rerender_failed`).
        The article is never moved: it stays published. ``superseded`` (a correction or an
        unpublish took over) is only logged."""

        async def run(ctx: StepContext) -> JsonValue:
            try:
                return await step(ctx)
            except JobFailed as exc:
                if exc.code == "superseded":
                    _logger.info("rerender_superseded", extra={"job_id": ctx.job_id})
                else:
                    await self._rerender_failed(ctx, exc.code)
                raise
            except (ClaimLost, JobDeferred):
                raise
            except Exception as exc:
                if not await self._last_attempt(ctx):
                    raise
                code = "rerender_error"
                _logger.warning(
                    "publish_step_error",
                    extra={
                        "job_id": ctx.job_id,
                        "publish_code": code,
                        "error_type": type(exc).__name__,
                    },
                )
                await self._rerender_failed(ctx, code)
                raise JobFailed(code, "Re-rendering hit an unexpected error.") from None

        return run

    async def _rerender_failed(self, ctx: StepContext, code: str) -> None:
        """The ``publish_failed`` alert and a push for a failed re-render (best effort, never
        hides the failure). A dry run changed nothing live: no alert, a push of its own."""
        try:
            inp: RerenderInput | None = _rerender_input(ctx)
        except JobFailed:
            inp = None
        article_id = inp.article_id if inp is not None else None
        dry_run = inp is not None and inp.dry_run
        if not dry_run:
            emit_alert("publish_failed", article_id)
        _logger.warning(
            "rerender_failed",
            extra={
                "article_id": article_id,
                "job_id": ctx.job_id,
                "publish_code": code,
                "dry_run": dry_run,
            },
        )
        if article_id is None:
            return
        try:
            env = self._env()
            article = (await _read_article(env.store, article_id)).doc
        except (JobFailed, JobDeferred, StoreError):
            return
        await self._push(
            env, "Re-render preview failed: " if dry_run else "Re-render failed: ", article
        )

    async def _rerender_article(self, env: _Env, inp: RerenderInput) -> Article:
        """The article while it is still published at the content being re-rendered
        (:func:`_rerender_ready`), else ``superseded``."""
        article = (await _read_article(env.store, inp.article_id)).doc
        if not _rerender_ready(article, inp):
            raise JobFailed(
                "superseded",
                "The article changed, was published again or was unpublished after the "
                "re-render was asked for.",
            )
        return article

    async def _page_moved(self, env: _Env, inp: RerenderInput, detail: str) -> JobFailed:
        """The live page is not the one being re-rendered: ``superseded`` (``detail``) when the
        article moved on too (a correction or an unpublish took over, nothing to tell), else
        ``page_mismatch``: the article is still published in sync, yet its page is not what
        publishing it wrote (written another way, or the article no longer composes the same
        document). That fails with an alert, so a re-render is never skipped silently."""
        article = (await _read_article(env.store, inp.article_id)).doc
        if not _rerender_ready(article, inp):
            return JobFailed("superseded", detail)
        _logger.warning("rerender_page_mismatch", extra={"article_id": inp.article_id})
        return JobFailed("page_mismatch", _PAGE_MISMATCH)

    async def _live_render(self, env: _Env, inp: RerenderInput, article: Article) -> str:
        """The render (:func:`render_digest`) of the live page a re-render replaces."""
        slug = article.publish.slug
        page = await read_published(env.store, PUBLISHED_CONTAINER, slug) if slug else None
        if page is None or page.get("status") != "published":
            raise await self._page_moved(env, inp, _SUPERSEDED_PAGE)
        return await asyncio.to_thread(render_digest, page)

    async def _rerendered(
        self, env: _Env, article: Article, prepared: PreparedAssets
    ) -> dict[str, object]:
        """The document a publish of ``article`` would write now, validated and screened: the
        render merged into the live page."""
        return await self._build(
            env,
            article,
            prepared,
            corrections=article.corrections,
            # The content is the one last published: the recorded date stands.
            modified_at=content_modified_at(article, env.now, minor=True),
        )

    async def _text_changed(
        self, ctx: StepContext, slug: str, old: str, rendered: dict[str, object]
    ) -> JobFailed:
        """Record where the new render's text differs in the step output; the failure."""
        new = rendered.get("htmlContent")
        drift = await asyncio.to_thread(text_drift, old, new if isinstance(new, str) else "")
        await ctx.checkpoint({"slug": slug, "textChanged": drift})
        _logger.warning(
            "rerender_text_changed",
            extra={"job_id": ctx.job_id, "passages": drift.get("passages")},
        )
        return JobFailed(
            "rerender_text_changed",
            "The new render would change the article's text, so nothing was written. The upsert "
            "step's output shows the first differences.",
        )

    async def _record_assets(
        self, env: _Env, inp: RerenderInput, assets: list[PublishedAsset]
    ) -> None:
        """``publish.assets`` follow the live page, by compare-and-swap and only while the
        article is still published at the re-rendered content (nothing else of it changes)."""
        stamp = to_iso(self._now(env))

        def mutate(doc: Article) -> Article | None:
            if doc.publish.assets == assets or not _rerender_ready(doc, inp):
                return None
            publish = doc.publish.model_copy(update={"assets": assets})
            return doc.model_copy(
                update={"publish": publish, "updated_at": stamp, "updated_by": "system"}
            )

        await update_doc(env.store, Article, inp.article_id, mutate)

    async def rerender_render(self, ctx: StepContext) -> JsonValue:
        """The assets of the new render, and the render of the live page it replaces (``base``,
        :func:`render_digest`): the upsert writes over that page only."""
        env = self._env()
        inp = _rerender_input(ctx)
        article = await self._rerender_article(env, inp)
        base = await self._live_render(env, inp, article)
        prepared = await self._prepare(env, article)
        await self._rerendered(env, article, prepared)  # fail early
        _logger.info(
            "rerender_assets_ready",
            extra={"article_id": article.id, "job_id": ctx.job_id, "assets": len(prepared.assets)},
        )
        return {**prepared.to_json(), "base": base}

    async def rerender_upsert(self, ctx: StepContext) -> JsonValue:
        """The merge of the live page with the new render (:mod:`blogwriter.publish.rerender`),
        written in place by compare-and-swap, or to the staging container on a dry run.
        ``changed`` says whether the live page showed another render when the job began (a step
        resumed after its write still says so)."""
        env = self._env()
        inp = _rerender_input(ctx)
        article = await self._rerender_article(env, inp)
        prepared = self._prepared(ctx, article)
        base = _text(_output(ctx, "render").get("base"), "base")
        rendered = await self._rerendered(env, article, prepared)
        ours = await asyncio.to_thread(render_digest, rendered)
        slug = prepared.slug
        try:
            live = await env.store.read(PUBLISHED_CONTAINER, slug)
        except NotFound:
            raise await self._page_moved(env, inp, _SUPERSEDED_PAGE) from None

        def merge(body: dict[str, Any], *, text_checked: bool = False) -> dict[str, Any] | None:
            # The write instant is read at the write (the compare-and-swap may run it again).
            return merge_render(
                body, rendered, base=base, now=self._now(env), text_checked=text_checked
            )

        try:
            merged = await asyncio.to_thread(merge, copy.deepcopy(live.body))
        except RenderSuperseded:
            raise await self._page_moved(env, inp, _SUPERSEDED_PAGE) from None
        except TextChanged as exc:
            raise await self._text_changed(ctx, slug, exc.old, rendered) from None
        if merged is not None:
            screened = merged
            blocked = await self._screen(env, lambda: document_texts(screened))
            if blocked is not None:
                raise JobFailed(blocked, _HOLD_DETAIL[blocked])
        result: dict[str, JsonValue] = {"slug": slug, "changed": base != ours, "render": ours}
        if inp.dry_run:
            staged = merged if merged is not None else copy.deepcopy(live.body)
            await self._write(env, STAGING_CONTAINER, staged, "upsert")
            blobs: list[JsonValue] = [asset.blob for asset in prepared.assets]
            result.update(
                {
                    "updatedAt": _updated_at(staged),
                    "dryRun": True,
                    "container": STAGING_CONTAINER,
                    "blobs": blobs,
                }
            )
            return result
        written: dict[str, Any] = live.body
        if merged is not None:
            await self._rerender_article(env, inp)  # still ours right before the write

            def swap(body: dict[str, Any]) -> dict[str, Any] | None:
                # On the event loop: only the page checked above (its render is ``base``) is
                # written over, so its text guard is not run again.
                return merge(body, text_checked=True)

            try:
                stored = await update_published(
                    env.store, PUBLISHED_CONTAINER, slug, swap, now=self._now(env)
                )
            except (NotFound, RenderSuperseded):
                raise await self._page_moved(env, inp, _SUPERSEDED_PAGE) from None
            except ContractViolation:
                raise JobFailed(
                    "contract_invalid", "The published document breaks the contract."
                ) from None
            except ContractUnavailableError:
                raise JobFailed("contract_unavailable") from None
            written = stored.body
        await self._record_assets(env, inp, list(prepared.assets))
        result["updatedAt"] = _updated_at(written)
        _logger.info(
            "rerender_written",
            extra={"article_id": article.id, "job_id": ctx.job_id, "changed": base != ours},
        )
        return result

    async def rerender_refresh(self, ctx: StepContext) -> JsonValue:
        """Make the site show the new render: the portfolio in this replica revalidates the
        article, else the GitHub build is dispatched and awaited (a retry after a failed build
        builds again); nothing when the live page carried it already. A dry run dispatches the
        preview workflow when one is configured."""
        env = self._env()
        inp = _rerender_input(ctx)
        settings = env.settings
        if inp.dry_run:
            preview = settings.preview_workflow
            if not settings.preview_configured or preview is None:
                return {"preview": "not_configured"}
            async with self._client(settings) as client:
                await self._dispatch_run(ctx, env, client, preview, find=False)
            return {"preview": "dispatched", "correlationId": ctx.remote_ids.get("correlation")}
        if _output(ctx, "upsert").get("changed") is not True:
            return {"skipped": "unchanged"}
        if settings.local_site:
            return await self._revalidate(ctx, env)
        workflow = settings.portfolio_workflow
        if not settings.portfolio_configured or workflow is None:
            raise JobFailed("portfolio_not_configured", _HOLD_DETAIL["portfolio_not_configured"])
        async with self._client(settings) as client:
            dispatched = await self._dispatch_run(ctx, env, client, workflow, find=True)
            if dispatched is None:
                raise JobFailed("run_not_found", "The portfolio build did not start.")
            state: dict[str, JsonValue] = _checkpoint(ctx)
            run_value = state.get("runId", dispatched)
            if not isinstance(run_value, int):
                raise JobFailed("invalid_state", "The refresh step lost its run.")
            return await self._await_build(ctx, env, client, workflow, state, run_value)

    async def rerender_verify(self, ctx: StepContext) -> JsonValue:
        """The page carries the written ``updatedAt``, or a later one (an in-place metadata
        refresh after it) whose document still carries this render; then IndexNow hears about
        the article URL. Nothing to check on a dry run, or when the live page carried the render
        already (no IndexNow ping either: nothing changed)."""
        env = self._env()
        inp = _rerender_input(ctx)
        if inp.dry_run:
            return {"dryRun": True}
        upserted = _output(ctx, "upsert")
        if upserted.get("changed") is not True:
            return {"skipped": "unchanged"}
        slug = _text(upserted.get("slug"), "slug")
        updated_at = _text(upserted.get("updatedAt"), "updatedAt")
        ours = _text(upserted.get("render"), "render")
        url = _article_url(env.settings, slug)

        async def live(status: int, body: bytes) -> bool:
            if status == 200 and has_published_marker(body, updated_at):
                return True
            stored = await read_published(env.store, PUBLISHED_CONTAINER, slug)
            if stored is None or stored.get("status") != "published":
                raise await self._page_moved(env, inp, _REPLACED_PAGE)
            later = stored.get("updatedAt")
            if not isinstance(later, str) or later <= updated_at:
                return False
            if render_digest(stored) != ours:
                raise await self._page_moved(env, inp, _REPLACED_PAGE)
            return status == 200 and has_published_marker(body, later)

        await self._poll_page(ctx, env, url, slug, live)
        verified_at = to_iso(self._now(env))
        indexnow = await self._indexnow(ctx, env, [url], "rerender")
        return {"url": url, "verifiedAt": verified_at, "indexnow": indexnow}

    async def rerender_finalize(self, ctx: StepContext) -> JsonValue:
        env = self._env()
        inp = _rerender_input(ctx)
        article = (await _read_article(env.store, inp.article_id)).doc
        upserted = _output(ctx, "upsert")
        slug = _text(upserted.get("slug"), "slug")
        result: dict[str, JsonValue] = {
            "articleId": article.id,
            "slug": slug,
            "changed": upserted.get("changed") is True,
            "updatedAt": upserted.get("updatedAt"),
        }
        if inp.dry_run:
            result.update(
                {
                    "dryRun": True,
                    "container": STAGING_CONTAINER,
                    "documentId": slug,
                    "blobs": upserted.get("blobs"),
                    "preview": _output(ctx, "refresh").get("preview"),
                }
            )
            await self._push(env, "Re-render preview ready: ", article)
            return result
        await self._changed(ctx, article.id)
        if result["changed"]:  # nothing to tell when the page carried the render already
            await self._push(env, "Re-rendered: ", article)
        _logger.info(
            "article_rerendered",
            extra={
                "article_id": article.id,
                "job_id": ctx.job_id,
                "changed": result["changed"],
                "operation": "rerender",
            },
        )
        return result
