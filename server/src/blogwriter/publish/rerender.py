"""The owner's in-place re-render of a live article (``POST /api/articles/{id}/rerender``, job
``publish.rerender``).

For a fresh render of a live article whose content did not change (the renderer, the diagrams
or the image variants did): no correction note, no calibration record, no gate run, no new
article version and no status change. The live page keeps its ``publishedAt``,
``contentModifiedAt``, correction notes, search metadata, title, excerpt, tags and series; only
what a render produces is replaced.

1. **The route** (owner, If-Match: 412 otherwise) writes nothing to the article. The article is
   ``published`` and live (409 ``publish_in_progress`` while a publish or unpublish runs, 409
   ``not_live`` otherwise: :func:`~.metadata.live_slug`), its content is the one last published
   (``compute_sha256() == publish.lastPublishedSha256`` and ``version ==
   publish.lastPublishedVersion``, else 409 ``not_in_sync``: publish it as a correction), no
   re-render of that content is active (409 ``rerender_in_progress`` with its ``jobId``) and
   publishing is configured (409 ``portfolio_not_configured``). It queues ``publish.rerender``
   (:class:`~blogwriter.domain.jobtypes.RerenderInput`, with the article's content hash,
   version and ``publish.lastPublishedAt``) under ``rerender-<articleId>-<sha16>``, re-runs
   ``-r<n>``, and answers 202 ``{jobId}``.
2. **The job** (:mod:`.jobs`): ``render`` (the article is still published at the job's
   content, version and last publication, else ``superseded``; it pins the render of the live
   page it replaces, :func:`render_digest`, in its output; the assets as a publish renders
   them, uploaded under content-hashed names), ``upsert`` (below), ``refresh`` (the portfolio in
   this replica revalidates the article; else the GitHub build, awaited), ``verify`` (the page
   carries the written ``updatedAt``, or a later one whose document still carries this render;
   then IndexNow hears about the article URL only) and ``finalize`` (``entity.changed``, push).
   When the live page carried this render already (``changed: false``), ``refresh``,
   ``verify`` (and IndexNow) and the push are skipped. A failure fails the job with the
   ``publish_failed`` alert and a push (a dry run's: a push only); ``superseded`` (the article
   moved on: a correction or an unpublish took over) is only logged, but a live page that no
   longer matches an article still published in sync fails ``page_mismatch`` and alerts, so no
   re-render is skipped silently. The article stays published, and the live page keeps its old
   render unless ``upsert`` already wrote the new one.
3. **The merge** (:func:`merge_render`). The live document is replaced with a compare-and-swap
   (:func:`~.published.update_published`), re-checked against the article right before, and
   only while it is still the page being re-rendered: ``status: published``, the same
   ``mdxContent`` and correction notes as the freshly composed document, and the render the
   ``render`` step pinned (else ``superseded`` or ``page_mismatch``, above). A page that
   already carries this render (every :data:`RENDERED_FIELDS` value, the hero's ``alt`` aside)
   is left as it is, so a step resumed after a crash writes nothing twice. Otherwise only
   :data:`RENDERED_FIELDS` are replaced, the hero keeping the live page's ``alt`` while it shows
   the same image (``PATCH .../published-meta`` may have refreshed it; a new hero image, such as
   the owner's image instead of the card, comes with its own), and ``updatedAt`` moves to the
   write instant, read at the write and always after the page's last write, so the page's
   marker names this write alone. The article's ``publish.assets`` follow by compare-and-swap
   while it is still published at that content; nothing else of the article changes
   (``lastPublished*``, ``publishedAt``, ``contentModifiedAt``, the correction notes and the
   version stay).
4. **The text guard** (:func:`same_text`). A re-render must not change what readers read: the
   old and the new ``htmlContent`` with tags dropped (image ``alt`` and ``title`` attributes
   with them), ``<figcaption>`` text left out, entities decoded and white space runs read as
   one space must be the same text. Otherwise the step fails with ``rerender_text_changed`` and
   writes nothing; its output (``textChanged``: :func:`text_drift`) shows the first passages
   that differ. It runs in a worker thread, before the compare-and-swap, which then only accepts
   the page it checked (the pinned render).
5. **The dry run** (``{"dryRun": true}``) runs the same steps on the same checks, but ``upsert``
   writes the merged document to ``published-blogs-staging`` (the staging previews' container)
   instead of the live one, so nothing live and nothing on the article changes. ``refresh``
   dispatches the preview workflow when one is configured (``BW_PUBLISH_PREVIEW_WORKFLOW``),
   ``verify`` has nothing to check, and the job's result names the staged document and the Blob
   names (container ``published``) of every asset it shows: the hero, the Open Graph card, the
   diagrams and the images. A failed dry run sends no alert, only its own push.
"""

from __future__ import annotations

import copy
import difflib
import html as html_lib
import json
import logging
import re
from collections.abc import Mapping
from datetime import UTC, datetime, timedelta
from typing import Any, Final, cast

from pydantic import JsonValue

from blogwriter.articles import StaleArticle
from blogwriter.core.errors import ProblemError
from blogwriter.core.logging import register_log_fields
from blogwriter.db import Conflict, NotFound, StoreError
from blogwriter.domain.articles import Article
from blogwriter.domain.base import sha256_hex
from blogwriter.domain.docstore import read_doc
from blogwriter.domain.jobflow import MAX_RERUNS, rerun_job_id
from blogwriter.domain.jobtypes import PUBLISH_RERENDER, RerenderInput, rerender_job_id
from blogwriter.domain.ports import JobQueue, Services, ServiceUnavailable
from blogwriter.publish.document import contract_time
from blogwriter.publish.metadata import live_slug
from blogwriter.publish.settings import PublishSettings

__all__ = [
    "MAX_DIFF_PASSAGES",
    "MAX_PASSAGE_CHARS",
    "RENDERED_FIELDS",
    "RenderSuperseded",
    "TextChanged",
    "carries_render",
    "merge_render",
    "render_digest",
    "same_text",
    "start_rerender",
    "text_drift",
    "visible_words",
]

RENDERED_FIELDS: Final = (
    "schemaVersion",
    "htmlContent",
    "heroImage",
    "ogImage",
    "assets",
    "readingTimeMinutes",
    "wordCount",
    "toc",
    "citations",
)
"""What a render produces in a published document; a re-render copies these and nothing else."""
MAX_DIFF_PASSAGES: Final = 5
"""Passages :func:`text_drift` shows (it counts them all)."""
MAX_PASSAGE_CHARS: Final = 160
_CONTEXT_WORDS: Final = 6

# Sanitized HTML (nh3/html5ever) quotes every attribute value; a ">" may sit inside one.
_TAG_RE: Final = re.compile(r"""<(?:[^"'>]|"[^"]*"|'[^']*')*>""")
_FIGCAPTION_RE: Final = re.compile(
    r"""<figcaption\b(?:[^"'>]|"[^"]*"|'[^']*')*>.*?</figcaption\s*>""", re.IGNORECASE | re.DOTALL
)

_logger: Final = logging.getLogger("blogwriter.publish.rerender")
register_log_fields("article_id", "job_id", "dry_run")


class RenderSuperseded(Exception):
    """The live document is no longer the page being re-rendered (unpublished, published again
    with other content or another correction note, or carrying another render than the one the
    job replaces): nothing was written."""


class TextChanged(Exception):
    """The new render would change the article's text (``old``: the live ``htmlContent``)."""

    def __init__(self, old: str) -> None:
        super().__init__("the new render changes the text")
        self.old = old


# --------------------------------------------------------------------------------------------
# The route
# --------------------------------------------------------------------------------------------


def _not_in_sync() -> ProblemError:
    return ProblemError(
        409,
        code="not_in_sync",
        detail=(
            "The article changed since it was last published. Publish it as a correction instead."
        ),
    )


def _in_progress(job_id: str) -> ProblemError:
    return ProblemError(
        409,
        code="rerender_in_progress",
        detail="A re-render of this article is still running. Wait for it to finish.",
        extensions={"jobId": job_id},
    )


def _portfolio_not_configured() -> ProblemError:
    return ProblemError(
        409,
        code="portfolio_not_configured",
        detail="Publishing to the portfolio is not configured.",
    )


def _jobs_unavailable() -> ProblemError:
    return ProblemError(
        503,
        code="jobs_unavailable",
        detail="The job could not be queued. Nothing changed; try again.",
        headers={"Retry-After": "5"},
    )


async def _free_job_id(jobs: JobQueue, base: str) -> str:
    """The first ``base``/``base-r<n>`` id no job has yet; 409 ``rerender_in_progress`` while
    the re-render under one of them is active (one at a time)."""
    for candidate in [base, *(rerun_job_id(base, run) for run in range(1, MAX_RERUNS + 1))]:
        try:
            existing = await jobs.get(candidate)
        except NotFound:
            return candidate
        if existing.type != PUBLISH_RERENDER:
            raise ValueError(f"job id {candidate} belongs to a {existing.type} job")
        if existing.is_active:
            raise _in_progress(existing.id)
    raise ProblemError(
        409, code="too_many_runs", detail="This version was re-rendered too many times."
    )


async def start_rerender(
    services: Services,
    article_id: str,
    *,
    if_match: str,
    dry_run: bool,
    settings: PublishSettings,
) -> str:
    """Check the article (module docs, step 1) and queue ``publish.rerender``; returns the job
    id. Writes nothing to the article. Raises the article and store errors
    ``article_problems()`` maps, plus problems for the publish codes."""
    store, jobs = services.store, services.jobs
    current = await read_doc(store, Article, article_id)
    if current.etag != if_match:
        raise StaleArticle(current)
    article = current.doc
    live_slug(article)
    sha = article.compute_sha256()
    publish = article.publish
    if sha != publish.last_published_sha256 or article.version != publish.last_published_version:
        raise _not_in_sync()
    job_id = await _free_job_id(jobs, rerender_job_id(article.id, sha))
    if not settings.portfolio_configured:
        raise _portfolio_not_configured()
    payload = RerenderInput(
        article_id=article.id,
        version=article.version,
        content_sha256=sha,
        last_published_at=publish.last_published_at,
        dry_run=dry_run,
        origin="owner",
    ).to_json()
    try:
        await jobs.enqueue(PUBLISH_RERENDER, payload, job_id=job_id)
    except Conflict:
        raise _in_progress(job_id) from None  # a request racing this one queued it first
    except (ValueError, StoreError, ServiceUnavailable, TimeoutError):
        _logger.warning("rerender_enqueue_failed", extra={"article_id": article.id})
        raise _jobs_unavailable() from None
    _logger.info(
        "rerender_queued", extra={"article_id": article.id, "job_id": job_id, "dry_run": dry_run}
    )
    return job_id


# --------------------------------------------------------------------------------------------
# The merge and the text guard (pure; CPU-bound on long pages: call them in a worker thread)
# --------------------------------------------------------------------------------------------


def visible_words(fragment: str) -> list[str]:
    """The words of an HTML fragment as readers read them: tags dropped (every attribute with
    them, image ``alt`` and ``title`` included), ``<figcaption>`` text left out, entities
    decoded."""
    without = _FIGCAPTION_RE.sub(" ", fragment)
    return html_lib.unescape(_TAG_RE.sub(" ", without)).split()


def same_text(old: str, new: str) -> bool:
    """Whether two HTML fragments read the same (:func:`visible_words` joined by single spaces:
    where the markup breaks a line does not count, but words that run together or come apart
    do)."""
    return " ".join(visible_words(old)) == " ".join(visible_words(new))


def _clip(words: list[str]) -> str:
    text = " ".join(words)
    if len(text) <= MAX_PASSAGE_CHARS:
        return text
    return text[: MAX_PASSAGE_CHARS - 1].rstrip() + "…"


def text_drift(old: str, new: str) -> dict[str, JsonValue]:
    """What changed between the text of two HTML fragments, for the job output: how many
    passages differ and the first :data:`MAX_DIFF_PASSAGES` of them (the words before each,
    the old words and the new ones, cut to :data:`MAX_PASSAGE_CHARS`)."""
    before, after = visible_words(old), visible_words(new)
    matcher = difflib.SequenceMatcher(None, before, after, autojunk=False)
    passages: list[JsonValue] = []
    count = 0
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            continue
        count += 1
        if len(passages) < MAX_DIFF_PASSAGES:
            passages.append(
                {
                    "context": _clip(before[max(0, i1 - _CONTEXT_WORDS) : i1]),
                    "old": _clip(before[i1:i2]),
                    "new": _clip(after[j1:j2]),
                }
            )
    return {"passages": count, "diff": passages}


def _render_part(doc: Mapping[str, Any]) -> dict[str, Any]:
    """``doc``'s render: its :data:`RENDERED_FIELDS`, the hero without its ``alt`` (``PATCH
    .../published-meta`` refreshes that in place, and a re-render keeps it)."""
    part = {key: doc[key] for key in RENDERED_FIELDS if key in doc}
    hero = part.get("heroImage")
    if isinstance(hero, dict):
        image = cast("dict[str, Any]", hero)
        part["heroImage"] = {key: value for key, value in image.items() if key != "alt"}
    return part


def carries_render(page: Mapping[str, Any], rendered: Mapping[str, Any]) -> bool:
    """Whether ``page`` already shows ``rendered``'s render: every :data:`RENDERED_FIELDS` value
    the same, the hero's ``alt`` aside."""
    return _render_part(page) == _render_part(rendered)


def render_digest(doc: Mapping[str, Any]) -> str:
    """The SHA-256 of a document's render (every :data:`RENDERED_FIELDS` value, the hero's
    ``alt`` aside): what the job's outputs keep to recognise a render, never the content
    itself."""
    text = json.dumps(_render_part(doc), sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return sha256_hex(text.encode("utf-8"))


def _write_instant(page: Mapping[str, Any], now: datetime) -> str:
    """``updatedAt`` of a write at ``now`` (contract format, so the strings compare in time
    order): never before the page's first publication, and after its last write, a second
    after it when that write was in this second or later, so the page's version marker names
    this write alone (a ``PATCH .../published-meta`` that landed just before never shares it)."""
    stamp = contract_time(now)
    published = page.get("publishedAt")
    if isinstance(published, str):
        stamp = max(stamp, published)
    previous = page.get("updatedAt")
    if isinstance(previous, str) and stamp <= previous:
        try:
            last = datetime.strptime(previous, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
        except ValueError:  # not a contract instant: the contract check refuses the page
            return previous
        stamp = contract_time(last + timedelta(seconds=1))
    return stamp


def merge_render(
    page: dict[str, Any],
    rendered: Mapping[str, Any],
    *,
    base: str,
    now: datetime,
    text_checked: bool = False,
) -> dict[str, Any] | None:
    """``page`` (a copy of the live document) with ``rendered``'s render (module docs, steps 3
    and 4), or ``None`` when it carries that render already. ``rendered`` is the document a
    publish would write now (with the article's correction notes); ``base`` the
    :func:`render_digest` of the page the job replaces (pinned by its ``render`` step); ``now``
    the instant of the write. ``text_checked``: the text guard already passed for the page
    whose render is ``base`` (the same merge ran on it in a worker thread), so the regular
    expressions are not run again on that page (inside the compare-and-swap, on the event loop).

    Raises :class:`RenderSuperseded` and :class:`TextChanged` (nothing may be written then)."""
    if (
        page.get("status") != "published"
        or page.get("mdxContent") != rendered.get("mdxContent")
        or page.get("corrections") != rendered.get("corrections")
    ):
        raise RenderSuperseded()
    current = render_digest(page)
    if current == render_digest(rendered):
        return None
    if current != base:  # another render replaced the one this job replaces
        raise RenderSuperseded()
    old, new = page.get("htmlContent"), rendered.get("htmlContent")
    if not text_checked and (
        not isinstance(old, str) or not isinstance(new, str) or not same_text(old, new)
    ):
        raise TextChanged(old if isinstance(old, str) else "")
    live_hero = page.get("heroImage")
    live = cast("dict[str, Any]", live_hero) if isinstance(live_hero, dict) else {}
    for key in RENDERED_FIELDS:
        if key in rendered:
            page[key] = copy.deepcopy(rendered[key])
        else:
            page.pop(key, None)
    hero = page.get("heroImage")
    alt = live.get("alt")
    if isinstance(hero, dict) and isinstance(alt, str) and alt:
        image = cast("dict[str, Any]", hero)
        if image.get("url") == live.get("url"):  # the same image: the live alt text stays
            image["alt"] = alt
    page["updatedAt"] = _write_instant(page, now)
    return page
