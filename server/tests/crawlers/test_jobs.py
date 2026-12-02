"""The ``crawlers.refresh-ranges`` job on a real JobRunner with a fake egress: every list stored
and installed, a failed list keeps its last good copy, a stale one fails the job, and lists
that left the sources are dropped."""

from __future__ import annotations

import ipaddress
import logging
from datetime import timedelta

import pytest

from blogwriter.core.bots import RANGE_SOURCES, current_bot_ranges
from blogwriter.crawlers import STALE_AFTER, register_jobs
from blogwriter.domain.base import to_iso
from blogwriter.domain.crawlers import CrawlerRangeList, CrawlerRanges
from blogwriter.domain.docstore import create_doc, read_singleton
from blogwriter.domain.jobtypes import CRAWLERS_REFRESH_RANGES
from blogwriter.domain.ports import services_installed
from blogwriter.domain.testing import FakeServices, make_services
from blogwriter.jobs import Job, JobRegistry, JobRunner
from blogwriter.jobs.testing import eventually, fast_settings

from .conftest import BLOCKS, INSIDE, range_list, serve_every_list


def registry() -> JobRegistry:
    built = JobRegistry()
    register_jobs(built)
    return built


async def run_refresh(services: FakeServices) -> Job:
    job = await services.jobs.enqueue(CRAWLERS_REFRESH_RANGES, None)
    runner = JobRunner(services.store, registry(), settings=fast_settings(), clock=services.clock)
    with services_installed(services):
        await runner.start()
        try:

            async def finished() -> bool:
                return (await services.jobs.get(job.id)).is_terminal

            await eventually(finished, within=15)
        finally:
            await runner.stop()
    return await services.jobs.get(job.id)


async def stored(services: FakeServices) -> CrawlerRanges:
    doc, etag = await read_singleton(
        services.store, CrawlerRanges, now=to_iso(services.clock.now())
    )
    assert etag is not None
    return doc


def verified(key: str, address: str, services: FakeServices) -> bool | None:
    return current_bot_ranges().verify(
        key, ipaddress.ip_address(address), now=services.clock.now().timestamp()
    )


async def test_the_refresh_stores_and_installs_every_list() -> None:
    services = make_services()
    serve_every_list(services.egress)
    done = await run_refresh(services)
    assert done.status == "succeeded"
    assert done.result == {
        "updated": sorted(RANGE_SOURCES),
        "failed": {},
        "prefixes": {key: len(BLOCKS[key]) for key in RANGE_SOURCES},
    }
    assert services.egress.requested == list(RANGE_SOURCES.values())
    doc = await stored(services)
    assert doc.refreshed_at == to_iso(services.clock.now())
    assert set(doc.lists) == set(RANGE_SOURCES)
    google = doc.lists["googlebot"]
    assert (google.url, google.fetched_at) == (RANGE_SOURCES["googlebot"], doc.refreshed_at)
    assert google.prefixes == list(BLOCKS["googlebot"])
    assert google.creation_time == "2026-11-25T07:18:51.504798"
    # The gateway uses them at once.
    for key, inside in INSIDE.items():
        assert verified(key, inside, services) is True, key
        assert verified(key, "8.8.8.8", services) is False, key


async def test_a_failed_list_keeps_its_last_good_copy(caplog: pytest.LogCaptureFixture) -> None:
    services = make_services()
    serve_every_list(services.egress)
    assert (await run_refresh(services)).status == "succeeded"
    first = await stored(services)
    services.clock.advance(timedelta(days=1))
    del services.egress.responses[RANGE_SOURCES["googlebot"]]  # now a 404
    services.egress.add(RANGE_SOURCES["bingbot"], b"<html>maintenance</html>")
    services.egress.add(RANGE_SOURCES["gptbot"], range_list(["132.196.87.0/24"]))
    caplog.clear()  # only the second run's lines (other tests may have lowered the root level)
    with caplog.at_level(logging.INFO, logger="blogwriter.crawlers.jobs"):
        done = await run_refresh(services)
    assert done.status == "succeeded"
    assert done.result is not None
    assert isinstance(done.result, dict)
    assert done.result["failed"] == {"bingbot": "invalid_json", "googlebot": "http_status"}
    doc = await stored(services)
    assert doc.lists["googlebot"] == first.lists["googlebot"]
    assert doc.lists["bingbot"] == first.lists["bingbot"]
    assert doc.lists["gptbot"].prefixes == ["132.196.87.0/24"]
    assert doc.lists["gptbot"].fetched_at == to_iso(services.clock.now())
    assert verified("googlebot", INSIDE["googlebot"], services) is True  # the kept copy
    assert verified("gptbot", "132.196.87.1", services) is True
    assert verified("gptbot", INSIDE["gptbot"], services) is False  # the old block is gone
    failures = [r for r in caplog.records if r.getMessage() == "crawler_ranges_fetch_failed"]
    assert sorted(
        (getattr(r, "range_list", None), getattr(r, "reason", None), getattr(r, "status", None))
        for r in failures
    ) == [("bingbot", "invalid_json", None), ("googlebot", "http_status", 404)]
    (summary,) = [r for r in caplog.records if r.getMessage() == "crawler_ranges_refreshed"]
    assert getattr(summary, "failed_lists", None) == ["bingbot", "googlebot"]
    assert getattr(summary, "stale_lists", None) == []


async def test_a_list_without_a_good_copy_for_two_weeks_fails_the_job() -> None:
    services = make_services()
    serve_every_list(services.egress)
    assert (await run_refresh(services)).status == "succeeded"
    services.clock.advance(STALE_AFTER + timedelta(hours=1))
    del services.egress.responses[RANGE_SOURCES["applebot"]]
    done = await run_refresh(services)
    assert done.status == "failed"
    assert done.error is not None
    assert done.error.code == "ranges_stale"
    # Everything else was still saved and installed; Applebot cannot be verified any more.
    doc = await stored(services)
    assert doc.lists["googlebot"].fetched_at == to_iso(services.clock.now())
    assert verified("googlebot", INSIDE["googlebot"], services) is True
    assert verified("applebot", INSIDE["applebot"], services) is None


async def test_lists_that_left_the_sources_are_dropped() -> None:
    services = make_services()
    now = to_iso(services.clock.now())
    retired = CrawlerRangeList(
        url="https://example.org/retired.json", fetched_at=now, prefixes=["198.51.0.0/16"]
    )
    old = CrawlerRanges.default(now).model_copy(update={"lists": {"retired-bot": retired}})
    await create_doc(services.store, old)
    serve_every_list(services.egress)
    assert (await run_refresh(services)).status == "succeeded"
    assert set((await stored(services)).lists) == set(RANGE_SOURCES)


async def test_nothing_reachable_is_not_a_failure_on_the_first_days() -> None:
    """The first refresh after a deploy with no list reachable: saved, nothing to verify."""
    services = make_services()
    done = await run_refresh(services)
    assert done.status == "succeeded"
    assert isinstance(done.result, dict)
    assert done.result["updated"] == []
    failed = done.result["failed"]
    assert isinstance(failed, dict)
    assert set(failed) == set(RANGE_SOURCES)
    assert (await stored(services)).lists == {}
    assert verified("googlebot", INSIDE["googlebot"], services) is None
