"""Shared fixtures for the crawlers tests: no crawler ranges or services left installed, and the
published range lists as the operators serve them."""

from __future__ import annotations

import json
from collections.abc import Iterator, Sequence

import pytest

from blogwriter.core.bots import EMPTY_RANGES, RANGE_SOURCES, bot_ranges_installed
from blogwriter.domain.ports import uninstall_services
from blogwriter.domain.testing import StaticHttp

#: One block per list (Google's with an IPv6 block too), inside the operators' real space.
BLOCKS: dict[str, tuple[str, ...]] = {
    "googlebot": ("2001:4860:4801:10::/64", "66.249.64.0/27", "66.249.79.0/27"),
    "bingbot": ("157.55.39.0/24",),
    "oai-searchbot": ("104.210.140.128/28",),
    "gptbot": ("132.196.86.0/24",),
    "chatgpt-user": ("104.208.184.192/28",),
    "anthropic": ("216.73.216.0/22",),
    "perplexitybot": ("107.20.236.150/32",),
    "perplexity-user": ("18.97.43.80/32",),
    "applebot": ("17.241.208.160/27",),
}
"""An address inside each list: the first usable address of its first IPv4 block."""
INSIDE: dict[str, str] = {
    "googlebot": "66.249.64.9",
    "bingbot": "157.55.39.10",
    "oai-searchbot": "104.210.140.130",
    "gptbot": "132.196.86.7",
    "chatgpt-user": "104.208.184.200",
    "anthropic": "216.73.216.10",
    "perplexitybot": "107.20.236.150",
    "perplexity-user": "18.97.43.80",
    "applebot": "17.241.208.170",
}


def range_list(prefixes: Sequence[str], *, created: str = "2026-11-25T07:18:51.504798") -> bytes:
    """A list in the operators' format (``ipv4Prefix``/``ipv6Prefix`` objects)."""
    items = [{"ipv6Prefix" if ":" in prefix else "ipv4Prefix": prefix} for prefix in prefixes]
    return json.dumps({"creationTime": created, "prefixes": items}, indent=2).encode()


def serve_every_list(egress: StaticHttp) -> None:
    for key, url in RANGE_SOURCES.items():
        egress.add(url, range_list(BLOCKS[key]), content_type="application/json")


@pytest.fixture(autouse=True)
def isolated_ranges() -> Iterator[None]:
    """Every test starts without crawler ranges and leaves none (they are process-wide)."""
    with bot_ranges_installed(EMPTY_RANGES):
        yield


@pytest.fixture(autouse=True)
def no_services_left() -> Iterator[None]:
    yield
    uninstall_services()
