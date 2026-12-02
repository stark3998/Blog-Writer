"""The crawlers schedule item (contract section 8): the daily range refresh at 04:20."""

from __future__ import annotations

from datetime import timedelta
from typing import Final

from blogwriter.domain.jobtypes import CRAWLERS_REFRESH_RANGES
from blogwriter.domain.ports import ScheduleEntry
from blogwriter.domain.settings import CadenceSettings
from blogwriter.jobs import daily

__all__ = ["RANGES_MAX_LATENESS", "RANGES_SCHEDULE_ID", "RANGES_TIME", "schedule_entries"]

RANGES_SCHEDULE_ID: Final = "sched-crawlers-ranges"
RANGES_TIME: Final = "04:20"
RANGES_MAX_LATENESS: Final = timedelta(hours=24)
"""A missed slot is at most a day old, so a refresh after downtime always runs (never parked)."""


def schedule_entries(cadence: CadenceSettings) -> list[ScheduleEntry]:
    """``sched-crawlers-ranges``: ``daily("04:20")`` in the cadence time zone (pure)."""
    return [
        ScheduleEntry(
            id=RANGES_SCHEDULE_ID,
            name="Refresh the crawler IP range lists",
            job_type=CRAWLERS_REFRESH_RANGES,
            rule=daily(RANGES_TIME),
            timezone=cadence.timezone,
            job_input=None,
            max_lateness=RANGES_MAX_LATENESS,
        )
    ]
