"""The ``crawlers.refresh-ranges`` job (daily, schedule item ``sched-crawlers-ranges``).

One step, ``refresh``:

1. fetches every list of :data:`~blogwriter.core.bots.RANGE_SOURCES` through ``services.egress``
   (:func:`~blogwriter.crawlers.ranges.fetch_range_list`, one after the other). A list that
   fails keeps its previous copy and logs ``crawler_ranges_fetch_failed`` (the list's key, the
   reason code and the HTTP status);
2. saves the good copies in :class:`~blogwriter.domain.crawlers.CrawlerRanges`
   (``update_singleton``; lists that left ``RANGE_SOURCES`` are dropped);
3. installs the saved copies for the site gateway
   (:func:`~blogwriter.core.bots.install_bot_ranges`), so ``bot_verified`` uses them at once;
4. logs ``crawler_ranges_refreshed`` and returns ``{"updated", "failed", "prefixes"}`` (keys,
   reason codes and counts only).

When a list has had no good copy for :data:`~blogwriter.crawlers.ranges.STALE_AFTER` the job
fails ``ranges_stale`` after saving and installing the rest: that list's bots log
``bot_verified: null`` until it is fixed, and the job failure alerts the owner. Running the step
again is harmless (it fetches again). No model call, and nothing here runs on the request path.
"""

from __future__ import annotations

import asyncio
import logging
from typing import Final

from pydantic import JsonValue

from blogwriter.core.bots import RANGE_SOURCES, install_bot_ranges
from blogwriter.core.logging import register_log_fields
from blogwriter.crawlers.ranges import (
    RangeListError,
    bot_ranges_from,
    fetch_range_list,
    stale_lists,
)
from blogwriter.domain.base import to_iso
from blogwriter.domain.crawlers import CrawlerRangeList, CrawlerRanges
from blogwriter.domain.docstore import update_singleton
from blogwriter.domain.jobflow import step_services
from blogwriter.domain.jobtypes import CRAWLERS_REFRESH_RANGES
from blogwriter.jobs import JobFailed, JobRegistry, Step, StepContext

__all__ = ["REFRESH_STEPS", "STALE_DETAIL", "refresh_step", "register_jobs"]

STALE_DETAIL: Final = (
    "Some crawler IP range lists could not be refreshed for two weeks, so the site's crawl log "
    "cannot verify those crawlers (bot_verified is null). See the job's log lines for the reason."
)

_logger: Final = logging.getLogger("blogwriter.crawlers.jobs")
register_log_fields("job_id", "range_list", "updated_lists", "failed_lists", "stale_lists")


async def refresh_step(ctx: StepContext) -> JsonValue:
    services = step_services()
    now = services.clock.now()
    fetched: dict[str, CrawlerRangeList] = {}
    failed: dict[str, JsonValue] = {}
    for key, url in RANGE_SOURCES.items():
        try:
            fetched[key] = await fetch_range_list(services.egress, url, now=now)
        except RangeListError as exc:
            failed[key] = exc.reason
            _logger.warning(
                "crawler_ranges_fetch_failed",
                extra={
                    "job_id": ctx.job_id,
                    "range_list": key,
                    "reason": exc.reason,
                    "status": exc.status,
                },
            )
    stamp = to_iso(now)

    def mutate(current: CrawlerRanges) -> CrawlerRanges:
        merged = {**current.lists, **fetched}
        lists = {key: item for key, item in merged.items() if key in RANGE_SOURCES}
        return current.model_copy(update={"lists": lists, "refreshed_at": stamp}).touched(stamp)

    doc, _ = await update_singleton(services.store, CrawlerRanges, mutate, now=stamp)
    install_bot_ranges(await asyncio.to_thread(bot_ranges_from, doc))
    stale = stale_lists(doc, now)
    _logger.info(
        "crawler_ranges_refreshed",
        extra={
            "job_id": ctx.job_id,
            "updated_lists": sorted(fetched),
            "failed_lists": sorted(failed),
            "stale_lists": stale,
        },
    )
    if stale:
        raise JobFailed("ranges_stale", STALE_DETAIL)
    prefixes: dict[str, JsonValue] = {key: len(item.prefixes) for key, item in doc.lists.items()}
    return {"updated": list[JsonValue](sorted(fetched)), "failed": failed, "prefixes": prefixes}


REFRESH_STEPS: Final = (Step("refresh", refresh_step),)


def register_jobs(registry: JobRegistry) -> None:
    """Register ``crawlers.refresh-ranges`` (the only job type of the package)."""
    registry.register(CRAWLERS_REFRESH_RANGES, list(REFRESH_STEPS))
