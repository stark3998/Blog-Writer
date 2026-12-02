"""The published crawler IP range lists: parse, fetch, check for staleness, load.

Each list of :data:`~blogwriter.core.bots.RANGE_SOURCES` is JSON::

    {"creationTime": "2026-12-01T15:46:02.000000",
     "prefixes": [{"ipv6Prefix": "2001:4860:4801:10::/64"}, {"ipv4Prefix": "66.249.64.0/27"}]}

:func:`parse_range_list` keeps the blocks in canonical form, once each. It refuses a list that
is not JSON or not that shape, names a block that is not a public network or is wider than
``/8`` (IPv4) or ``/16`` (IPv6), or holds no block or more than
:data:`~blogwriter.domain.crawlers.MAX_RANGE_PREFIXES`: a damaged list that would make every
address "verified" is never loaded. Items with other keys are skipped (a format extension).

:func:`fetch_range_list` gets one list through the egress helper (``GET``, at most
:data:`MAX_LIST_BYTES`, redirects followed under the egress policy). Every failure is a
:class:`RangeListError` with a stable ``reason``: ``http_status`` (with the status), an egress
reason (``timeout``, ``connect_failed``, ``too_large``...) or a parse reason.

A stored copy counts for :data:`STALE_AFTER` after its fetch (:func:`bot_ranges_from`); after
that its bots log ``bot_verified: null`` and :func:`stale_lists` names it.
"""

from __future__ import annotations

import asyncio
import ipaddress
import json
from collections.abc import Mapping
from datetime import datetime, timedelta
from types import MappingProxyType
from typing import Final, cast

from blogwriter.core.bots import RANGE_SOURCES, BotRanges, IPNetwork, NetworkSet, RangeList
from blogwriter.core.egress import EgressError
from blogwriter.db import Store
from blogwriter.domain.base import parse_iso, to_iso
from blogwriter.domain.crawlers import MAX_RANGE_PREFIXES, CrawlerRangeList, CrawlerRanges
from blogwriter.domain.docstore import read_singleton
from blogwriter.domain.ports import HttpGetter

__all__ = [
    "MAX_LIST_BYTES",
    "MIN_PREFIX_LENGTH",
    "STALE_AFTER",
    "RangeListError",
    "bot_ranges_from",
    "fetch_range_list",
    "load_stored_ranges",
    "parse_range_list",
    "stale_lists",
]

MAX_LIST_BYTES: Final = 1024 * 1024
"""Body cap of one list (the largest published list is about 30 KB)."""
STALE_AFTER: Final = timedelta(days=14)
"""How long a copy counts after its fetch: a daily refresh with room for two weeks of failures."""
MIN_PREFIX_LENGTH: Final[Mapping[int, int]] = MappingProxyType({4: 8, 6: 16})
"""The widest block a list may name, by IP version."""

_PREFIX_KEYS: Final = (("ipv4Prefix", 4), ("ipv6Prefix", 6))
_MAX_PREFIX_CHARS: Final = 49
_MAX_CREATION_CHARS: Final = 40


class RangeListError(Exception):
    """A list could not be fetched or used. ``reason`` is a stable code (never content);
    ``status`` is the HTTP status when the list's server answered."""

    def __init__(self, reason: str, *, status: int | None = None) -> None:
        super().__init__(reason)
        self.reason = reason
        self.status = status


def _network(value: object, version: int) -> IPNetwork:
    if not isinstance(value, str) or len(value) > _MAX_PREFIX_CHARS:
        raise RangeListError("invalid_prefix")
    try:
        network = ipaddress.ip_network(value.strip(), strict=False)
    except ValueError:
        raise RangeListError("invalid_prefix") from None
    if (
        network.version != version
        or network.prefixlen < MIN_PREFIX_LENGTH[version]
        or not network.network_address.is_global
    ):
        raise RangeListError("invalid_prefix")
    return network


def parse_range_list(content: bytes) -> tuple[str | None, list[str]]:
    """``(creationTime, blocks)`` of a published list (see the module documentation), or
    :class:`RangeListError`. CPU-bound for a large list: call it through ``asyncio.to_thread``."""
    try:
        data: object = json.loads(content)
    except (ValueError, RecursionError):  # not JSON, not UTF-8, or nested absurdly deep
        raise RangeListError("invalid_json") from None
    if not isinstance(data, dict):
        raise RangeListError("invalid_format")
    body = cast(dict[str, object], data)
    items = body.get("prefixes")
    if not isinstance(items, list):
        raise RangeListError("invalid_format")
    blocks: dict[str, None] = {}  # canonical text, in the list's order, once each
    for item in cast(list[object], items):
        if not isinstance(item, dict):
            raise RangeListError("invalid_format")
        entry = cast(dict[str, object], item)
        for key, version in _PREFIX_KEYS:
            if key in entry:
                blocks[str(_network(entry[key], version))] = None
        if len(blocks) > MAX_RANGE_PREFIXES:
            raise RangeListError("too_many_prefixes")
    if not blocks:
        raise RangeListError("no_prefixes")
    created = body.get("creationTime")
    creation = (
        created[:_MAX_CREATION_CHARS]
        if isinstance(created, str) and created.isascii() and created.isprintable()
        else None
    )
    return creation, list(blocks)


async def fetch_range_list(egress: HttpGetter, url: str, *, now: datetime) -> CrawlerRangeList:
    """Fetch and parse the list at ``url``: a copy stamped ``now``, or :class:`RangeListError`."""
    try:
        response = await egress.get(
            url, headers={"accept": "application/json"}, max_bytes=MAX_LIST_BYTES
        )
    except EgressError as exc:
        raise RangeListError(exc.reason) from None
    if response.status != 200:
        raise RangeListError("http_status", status=response.status)
    creation, prefixes = await asyncio.to_thread(parse_range_list, response.content)
    return CrawlerRangeList(
        url=url, fetched_at=to_iso(now), creation_time=creation, prefixes=prefixes
    )


def bot_ranges_from(doc: CrawlerRanges) -> BotRanges:
    """The in-memory ranges of the stored copies; each counts until :data:`STALE_AFTER` after
    its fetch. CPU-bound for many blocks: call it through ``asyncio.to_thread``."""
    lists: dict[str, RangeList] = {}
    for key, item in doc.lists.items():
        networks = NetworkSet(ipaddress.ip_network(prefix) for prefix in item.prefixes)
        fresh_until = (parse_iso(item.fetched_at) + STALE_AFTER).timestamp()
        lists[key] = RangeList(networks, fresh_until)
    return BotRanges(lists)


def stale_lists(doc: CrawlerRanges, now: datetime) -> list[str]:
    """The :data:`~blogwriter.core.bots.RANGE_SOURCES` keys without a copy fetched within
    :data:`STALE_AFTER` before ``now``. A list that was never fetched counts once the refresh
    has been failing it for that long (since the document was created)."""
    cutoff = now - STALE_AFTER
    stale: list[str] = []
    for key in RANGE_SOURCES:
        item = doc.lists.get(key)
        fetched = item.fetched_at if item is not None else doc.created_at
        if parse_iso(fetched) < cutoff:
            stale.append(key)
    return stale


async def load_stored_ranges(store: Store, now: datetime) -> tuple[CrawlerRanges, BotRanges]:
    """The stored copies (an empty document while the refresh never ran) and their ranges."""
    doc, _ = await read_singleton(store, CrawlerRanges, now=to_iso(now))
    return doc, await asyncio.to_thread(bot_ranges_from, doc)
