"""The crawlers lifecycle: the stored copies are installed at startup (a restart does not start
empty), a missing store or a failed read never stops the boot, shutdown uninstalls."""

from __future__ import annotations

import ipaddress
import logging
from datetime import timedelta

import pytest
from fastapi import FastAPI

from blogwriter.core.bots import EMPTY_RANGES, RANGE_SOURCES, current_bot_ranges
from blogwriter.crawlers import CrawlersLifecycle
from blogwriter.db import Doc, MemoryStore, StoreUnavailable
from blogwriter.domain.base import to_iso
from blogwriter.domain.crawlers import CrawlerRangeList, CrawlerRanges
from blogwriter.domain.docstore import create_doc
from blogwriter.jobs.testing import DelegatingStore, FakeClock

from .conftest import BLOCKS, INSIDE

CLOCK = FakeClock()


class UnreachableStore(DelegatingStore):
    async def read(self, container: str, id: str, *, partition_key: str | None = None) -> Doc:
        raise StoreUnavailable("read settings: unreachable")


def app_with(store: object) -> FastAPI:
    app = FastAPI()
    app.state.store = store
    return app


def google_check() -> bool | None:
    address = ipaddress.ip_address(INSIDE["googlebot"])
    return current_bot_ranges().verify("googlebot", address, now=CLOCK.now().timestamp())


async def test_startup_installs_the_stored_copies(caplog: pytest.LogCaptureFixture) -> None:
    store = MemoryStore()
    now = CLOCK.now()
    fetched = {
        "googlebot": to_iso(now - timedelta(days=1)),
        "bingbot": to_iso(now - timedelta(days=20)),  # stale
    }
    lists = {
        key: CrawlerRangeList(url=RANGE_SOURCES[key], fetched_at=at, prefixes=list(BLOCKS[key]))
        for key, at in fetched.items()
    }
    doc = CrawlerRanges.default(to_iso(now - timedelta(days=30)))
    await create_doc(store, doc.model_copy(update={"lists": lists}))
    lifecycle = CrawlersLifecycle(clock=CLOCK)
    app = app_with(store)
    with caplog.at_level(logging.INFO, logger="blogwriter.crawlers.lifecycle"):
        await lifecycle.startup(app)
    assert google_check() is True
    (loaded,) = [r for r in caplog.records if r.getMessage() == "crawler_ranges_loaded"]
    assert getattr(loaded, "loaded_lists", None) == ["googlebot"]
    assert getattr(loaded, "stale_lists", None) == [k for k in RANGE_SOURCES if k != "googlebot"]
    await lifecycle.shutdown(app)
    assert current_bot_ranges() is EMPTY_RANGES
    assert google_check() is None


async def test_a_never_refreshed_store_installs_nothing_to_verify() -> None:
    lifecycle = CrawlersLifecycle(clock=CLOCK)
    app = app_with(MemoryStore())
    await lifecycle.startup(app)
    assert current_bot_ranges().lists == {}
    assert google_check() is None
    await lifecycle.shutdown(app)


async def test_a_failed_read_never_stops_the_boot(caplog: pytest.LogCaptureFixture) -> None:
    lifecycle = CrawlersLifecycle(clock=CLOCK)
    app = app_with(UnreachableStore(MemoryStore()))
    with caplog.at_level(logging.INFO, logger="blogwriter.crawlers.lifecycle"):
        await lifecycle.startup(app)
    (failed,) = [r for r in caplog.records if r.getMessage() == "crawler_ranges_load_failed"]
    assert getattr(failed, "error_type", None) == "blogwriter.db.base.StoreUnavailable"
    assert current_bot_ranges() is EMPTY_RANGES
    await lifecycle.shutdown(app)
    assert current_bot_ranges() is EMPTY_RANGES  # the conftest's, left in place


async def test_without_a_store_nothing_happens() -> None:
    lifecycle = CrawlersLifecycle(clock=CLOCK)
    app = FastAPI()
    await lifecycle.startup(app)
    await lifecycle.shutdown(app)
    assert current_bot_ranges() is EMPTY_RANGES
