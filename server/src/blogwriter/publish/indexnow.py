"""IndexNow pings once a publish or unpublish is verified (best effort).

With ``BW_PUBLISH_INDEXNOW_KEY`` set, the publish job tells IndexNow which pages changed as soon
as the change is live, so search engines recrawl them: ``publish.article``'s ``verify`` step,
once the page carries the new version, sends the article, ``/blog``, ``/sitemap.xml``, the
article's topic hub ``/topics/<pillar>`` and, for an article about Microsoft Ignite 2026,
``/ignite-2026`` (:func:`publish_urls`); ``publish.unpublish``'s ``verify`` step, once the page
is gone, sends the article URL.

The request is the protocol's JSON ``POST`` to :data:`INDEXNOW_ENDPOINT` (the shared endpoint,
which forwards to every participating search engine) through the egress helper
(``services.egress.post_json``): ``host``, ``key``, ``keyLocation`` and ``urlList``
(:func:`payload`). The portfolio serves the key at ``<site origin>/<key>.txt`` from its own
``INDEXNOW_KEY``, so both must hold the same value. Only URLs on the site origin's host are sent
(:func:`on_site`): IndexNow refuses a request that names another host.

Best effort: :func:`ping` never raises (cancellation aside) and never fails the job. A transport
failure or a 5xx answer is retried once after :data:`RETRY_DELAY_SECONDS`; a 429 (too many
requests) and every other answer are final. The outcome goes into the step output as
``indexnow`` (:class:`IndexNowResult`) and into the log: ``indexnow_sent``, or a warning
``indexnow_failed``. The key appears in neither, nor in any error.
"""

from __future__ import annotations

import logging
import re
from collections.abc import Awaitable, Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import Final, Literal
from urllib.parse import urlsplit

from pydantic import JsonValue

from blogwriter.core.egress import EgressError, EgressTimeoutError, EgressTransportError
from blogwriter.core.logging import register_log_fields
from blogwriter.domain.articles import ArticleMeta
from blogwriter.domain.ports import HttpPoster, Services, ServiceUnavailable
from blogwriter.publish.settings import PublishSettings

__all__ = [
    "BLOG_PATH",
    "IGNITE_PATH",
    "INDEXNOW_ENDPOINT",
    "MAX_ATTEMPTS",
    "RETRY_DELAY_SECONDS",
    "SITEMAP_PATH",
    "TOPICS_PATH",
    "IndexNowResult",
    "Outcome",
    "is_ignite_2026",
    "on_site",
    "payload",
    "ping",
    "publish_urls",
]

INDEXNOW_ENDPOINT: Final = "https://api.indexnow.org/indexnow"
BLOG_PATH: Final = "/blog"
SITEMAP_PATH: Final = "/sitemap.xml"
TOPICS_PATH: Final = "/topics/"
"""The portfolio's topic hubs: ``/topics/<pillar>``."""
IGNITE_PATH: Final = "/ignite-2026"
"""The portfolio's Microsoft Ignite 2026 hub."""
MAX_ATTEMPTS: Final = 2
"""The request and at most one retry."""
RETRY_DELAY_SECONDS: Final = 5.0
MAX_ANSWER_BYTES: Final = 64 * 1024

type Outcome = Literal["not_configured", "no_urls", "sent", "rate_limited", "rejected", "failed"]
"""``not_configured`` (no key: nothing sent), ``no_urls`` (none on the site's host), ``sent``
(a 2xx), ``rate_limited`` (429), ``rejected`` (another 3xx or 4xx: the key file, a URL or the
body), ``failed`` (a 5xx or no answer, after the retry where one applies, or an error before
sending)."""

_logger: Final = logging.getLogger("blogwriter.publish.indexnow")
register_log_fields("indexnow_outcome", "url_count", "attempts", "job_id", "operation")

# The portfolio's rule for its /ignite-2026 hub (isIgnite2026 in its src/lib/topics.ts).
_IGNITE_2026_TITLE: Final = re.compile(r"ignite\s*2026", re.IGNORECASE)
_IGNITE_YEAR_TITLE: Final = re.compile(r"ignite\s*((?:19|20)[0-9]{2})", re.IGNORECASE)
_IGNITE: Final = re.compile("ignite", re.IGNORECASE)
_YEAR: Final = re.compile(r"(?:19|20)[0-9]{2}")


def is_ignite_2026(title: str | None, tags: Iterable[str]) -> bool:
    """Whether the portfolio lists the article on its Ignite 2026 hub: the title says "Ignite
    2026", or a tag contains "ignite" and names no year or 2026. A title that names another
    Ignite year ("at Ignite 2025") never counts."""
    text = title or ""
    if _IGNITE_2026_TITLE.search(text):
        return True
    other = _IGNITE_YEAR_TITLE.search(text)
    if other is not None and other.group(1) != "2026":
        return False
    for tag in tags:
        if _IGNITE.search(tag) is None:
            continue
        years = _YEAR.findall(tag)
        if not years or "2026" in years:
            return True
    return False


def publish_urls(settings: PublishSettings, slug: str, meta: ArticleMeta) -> list[str]:
    """The pages a publish of ``slug`` changes: the article, the blog index, the sitemap, the
    article's topic hub and, for an Ignite 2026 article, the Ignite hub (``[]`` without a site
    origin)."""
    origin = settings.site_origin
    if origin is None:
        return []
    urls = [settings.article_url(slug), f"{origin}{BLOG_PATH}", f"{origin}{SITEMAP_PATH}"]
    if meta.pillar is not None:
        urls.append(f"{origin}{TOPICS_PATH}{meta.pillar}")
    if is_ignite_2026(meta.title, meta.tags):
        urls.append(f"{origin}{IGNITE_PATH}")
    return urls


def on_site(urls: Iterable[str], site_origin: str) -> list[str]:
    """The ``urls`` on the site origin's host, each once and in order: ``https``, exactly the
    origin's host and port, no credentials. Anything else is dropped."""
    host = urlsplit(site_origin).netloc
    kept: list[str] = []
    for url in urls:
        try:
            parts = urlsplit(url)
        except ValueError:
            continue
        if parts.scheme == "https" and parts.netloc == host and url not in kept:
            kept.append(url)
    return kept


def payload(site_origin: str, key: str, urls: Sequence[str]) -> dict[str, JsonValue]:
    """The IndexNow request body. ``keyLocation`` is where the portfolio serves the key."""
    return {
        "host": urlsplit(site_origin).netloc,
        "key": key,
        "keyLocation": f"{site_origin}/{key}.txt",
        "urlList": list[JsonValue](urls),
    }


@dataclass(frozen=True, slots=True)
class IndexNowResult:
    """What a ping did (the step output's ``indexnow``). Never holds the key."""

    outcome: Outcome
    urls: int = 0
    """How many URLs the request named."""
    attempts: int = 0
    """Requests made: 0 (nothing sent), 1, or 2 with the retry."""
    status: int | None = None
    """IndexNow's answer to the last request."""
    reason: str | None = None
    """Why the last request has no answer (an egress reason such as ``timeout``), or why
    nothing was sent (``egress_unavailable``, ``error``)."""

    def to_json(self) -> dict[str, JsonValue]:
        data: dict[str, JsonValue] = {"outcome": self.outcome}
        if self.attempts:
            data["urls"] = self.urls
            data["attempts"] = self.attempts
        if self.status is not None:
            data["status"] = self.status
        if self.reason is not None:
            data["reason"] = self.reason
        return data


def _outcome(status: int | None) -> Outcome:
    if status is None or status >= 500:
        return "failed"
    if status == 429:
        return "rate_limited"
    return "sent" if 200 <= status < 300 else "rejected"


async def _submit(
    egress: HttpPoster,
    body: Mapping[str, JsonValue],
    count: int,
    sleep: Callable[[float], Awaitable[None]],
) -> IndexNowResult:
    """POST ``body``, retrying once after a transport failure or a 5xx (never after a 429)."""
    attempts = 0
    while True:
        attempts += 1
        status: int | None = None
        reason: str | None = None
        retry = False
        try:
            answer = await egress.post_json(INDEXNOW_ENDPOINT, body, max_bytes=MAX_ANSWER_BYTES)
        except (EgressTransportError, EgressTimeoutError) as exc:
            reason, retry = exc.reason, True
        except EgressError as exc:  # refused by the egress policy, or an unreadable answer
            reason = exc.reason
        else:
            status = answer.status
            retry = status >= 500
        if not retry or attempts >= MAX_ATTEMPTS:
            return IndexNowResult(
                _outcome(status), urls=count, attempts=attempts, status=status, reason=reason
            )
        await sleep(RETRY_DELAY_SECONDS)


async def ping(
    services: Services,
    settings: PublishSettings,
    urls: Sequence[str],
    *,
    sleep: Callable[[float], Awaitable[None]],
    job_id: str,
    operation: str,
) -> IndexNowResult:
    """Tell IndexNow that ``urls`` changed, when the key is set (see the module documentation).

    Never raises (cancellation aside): a verified publish or unpublish never fails here."""
    key = settings.indexnow_key
    origin = settings.site_origin
    if key is None or origin is None:
        return IndexNowResult("not_configured")
    listed: list[str] = []
    try:
        listed = on_site(urls, origin)
        if listed:
            body = payload(origin, key.get_secret_value(), listed)
            result = await _submit(services.egress, body, len(listed), sleep)
        else:
            result = IndexNowResult("no_urls")
    except ServiceUnavailable:
        result = IndexNowResult("failed", urls=len(listed), reason="egress_unavailable")
    except Exception as exc:  # best effort: an unexpected error must not fail the job
        _logger.warning(
            "indexnow_error",
            extra={"job_id": job_id, "operation": operation, "error_type": type(exc).__name__},
        )
        result = IndexNowResult("failed", urls=len(listed), reason="error")
    fields: dict[str, object] = {
        "job_id": job_id,
        "operation": operation,
        "indexnow_outcome": result.outcome,
        "url_count": result.urls,
        "attempts": result.attempts,
        "status": result.status,
        "reason": result.reason,
    }
    if result.outcome == "sent":
        _logger.info("indexnow_sent", extra=fields)
    else:
        _logger.warning("indexnow_failed", extra=fields)
    return result
