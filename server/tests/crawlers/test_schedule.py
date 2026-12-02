"""The crawlers schedule item and the package's wiring facts."""

from __future__ import annotations

from datetime import timedelta

from blogwriter.crawlers import RANGES_SCHEDULE_ID, register_jobs, schedule_entries
from blogwriter.domain.jobtypes import (
    ALL_JOB_TYPES,
    CRAWLERS_REFRESH_RANGES,
    SCHEDULED_JOB_TYPES,
    generates_content,
)
from blogwriter.domain.settings import CadenceSettings
from blogwriter.domain.testing import SAMPLE_NOW
from blogwriter.jobs import DailyRule, JobRegistry


def test_the_refresh_runs_daily_in_the_cadence_time_zone() -> None:
    cadence = CadenceSettings.default(SAMPLE_NOW)
    berlin = cadence.model_copy(update={"timezone": "Europe/Berlin"})
    for settings in (cadence, berlin):
        (entry,) = schedule_entries(settings)
        assert entry.id == RANGES_SCHEDULE_ID == "sched-crawlers-ranges"
        assert entry.job_type == CRAWLERS_REFRESH_RANGES
        assert entry.rule == DailyRule(at="04:20")
        assert entry.timezone == settings.timezone
        assert entry.job_input is None
        # A daily item's missed slot is at most a day old: after downtime it always runs.
        assert entry.max_lateness == timedelta(hours=24)


def test_the_job_type_is_scheduled_registered_and_not_content() -> None:
    assert CRAWLERS_REFRESH_RANGES in ALL_JOB_TYPES
    assert CRAWLERS_REFRESH_RANGES in SCHEDULED_JOB_TYPES
    assert not generates_content(CRAWLERS_REFRESH_RANGES)
    registry = JobRegistry()
    register_jobs(registry)
    assert registry.names() == (CRAWLERS_REFRESH_RANGES,)
