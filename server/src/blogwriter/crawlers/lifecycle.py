"""The crawlers lifecycle: the stored crawler IP ranges are installed at startup.

The app restarts on every deploy (the portfolio's too: both run in one container app), so the
site gateway would otherwise verify nothing until the next daily refresh.
"""

from __future__ import annotations

import logging
from typing import Final

from fastapi import FastAPI

from blogwriter.core.bots import install_bot_ranges, uninstall_bot_ranges
from blogwriter.core.logging import describe_exception, register_log_fields
from blogwriter.crawlers.ranges import load_stored_ranges, stale_lists
from blogwriter.db import Store
from blogwriter.jobs.clock import SYSTEM_CLOCK, Clock

__all__ = ["CrawlersLifecycle"]

_logger: Final = logging.getLogger("blogwriter.crawlers.lifecycle")
register_log_fields("loaded_lists", "stale_lists")


class CrawlersLifecycle:
    """Startup: read :class:`~blogwriter.domain.crawlers.CrawlerRanges` from
    ``app.state.store`` and install it for the site gateway
    (:func:`~blogwriter.core.bots.install_bot_ranges`); logs ``crawler_ranges_loaded`` with the
    lists that count and the stale ones. It never stops the boot: without a store, or when the
    read fails (``crawler_ranges_load_failed``), nothing is installed and ``bot_verified`` stays
    null until the next refresh. Start it after ``db``; it needs nothing else.

    Shutdown: uninstalls the ranges (the stored copy, or a later refresh's).
    """

    def __init__(self, *, clock: Clock = SYSTEM_CLOCK) -> None:
        self._clock = clock
        self._installed = False

    async def startup(self, app: FastAPI) -> None:
        store: object = getattr(app.state, "store", None)
        if not isinstance(store, Store):
            return
        now = self._clock.now()
        try:
            doc, ranges = await load_stored_ranges(store, now)
        except Exception as exc:  # a cache: the boot goes on, bot_verified is null meanwhile
            _logger.warning("crawler_ranges_load_failed", extra=describe_exception(exc))
            return
        install_bot_ranges(ranges)
        self._installed = True
        _logger.info(
            "crawler_ranges_loaded",
            extra={
                "loaded_lists": list(ranges.fresh(now=now.timestamp())),
                "stale_lists": stale_lists(doc, now),
            },
        )

    async def shutdown(self, app: FastAPI) -> None:
        del app
        if self._installed:
            uninstall_bot_ranges()
            self._installed = False
