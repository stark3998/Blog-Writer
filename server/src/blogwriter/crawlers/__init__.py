"""blogwriter.crawlers: the crawler IP range lists behind the site's crawl log.

The site gateway logs every request for a site host as ``site_request``, with a bot label from
the User-Agent and ``bot_verified`` (:mod:`blogwriter.core.site`, :mod:`blogwriter.core.bots`).
This package keeps the lists ``bot_verified`` checks client addresses against, the ones the
operators publish (:data:`~blogwriter.core.bots.RANGE_SOURCES`: Googlebot and Google's common
crawlers, Bingbot, OpenAI's three agents, PerplexityBot, Applebot):

- ``crawlers.refresh-ranges`` (:mod:`.jobs`; schedule item ``sched-crawlers-ranges``, daily at
  04:20 in the cadence time zone) fetches every list through the egress helper, keeps the last
  good copy of each in :class:`~blogwriter.domain.crawlers.CrawlerRanges` (``settings``) and
  installs them for the gateway (:mod:`.ranges` parses and checks them);
- :class:`CrawlersLifecycle` installs the stored copies at startup, so a restart does not start
  empty.

The gateway only ever reads the installed copy in memory: no request waits for, or causes, a
fetch. A list that cannot be fetched keeps its previous copy; one without a good copy for
:data:`STALE_AFTER` stops counting (its bots log ``bot_verified: null``) and fails the job
``ranges_stale``, which alerts the owner.

Wiring (``blogwriter.main``): :func:`register_jobs`, :func:`schedule_entries`,
:class:`CrawlersLifecycle`. No routes and no settings.
"""

from __future__ import annotations

from blogwriter.crawlers.jobs import REFRESH_STEPS, register_jobs
from blogwriter.crawlers.lifecycle import CrawlersLifecycle
from blogwriter.crawlers.ranges import (
    MAX_LIST_BYTES,
    STALE_AFTER,
    RangeListError,
    bot_ranges_from,
    fetch_range_list,
    load_stored_ranges,
    parse_range_list,
    stale_lists,
)
from blogwriter.crawlers.schedule import RANGES_SCHEDULE_ID, schedule_entries

__all__ = [
    "MAX_LIST_BYTES",
    "RANGES_SCHEDULE_ID",
    "REFRESH_STEPS",
    "STALE_AFTER",
    "CrawlersLifecycle",
    "RangeListError",
    "bot_ranges_from",
    "fetch_range_list",
    "load_stored_ranges",
    "parse_range_list",
    "register_jobs",
    "schedule_entries",
    "stale_lists",
]
