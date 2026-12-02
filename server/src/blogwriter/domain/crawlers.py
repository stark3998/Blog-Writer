"""The crawler IP range lists the site's crawl log checks bots against (owner: crawlers).

:class:`CrawlerRanges` (in ``settings``) keeps the last good copy of each published list
(``blogwriter.core.bots.RANGE_SOURCES``), refreshed daily by ``crawlers.refresh-ranges``, so a
restart starts from it instead of empty. A cache: the owner never edits it, and it holds public
data only (the operators' published CIDR blocks).
"""

from __future__ import annotations

import ipaddress
from typing import Annotated, ClassVar, Final

from pydantic import AfterValidator, Field, StringConstraints

from blogwriter.domain.base import (
    SLUG_PATTERN,
    DomainModel,
    HttpsUrl,
    SingletonDocument,
    Timestamp,
)

__all__ = [
    "MAX_RANGE_LISTS",
    "MAX_RANGE_PREFIXES",
    "CrawlerRangeList",
    "CrawlerRanges",
]

MAX_RANGE_PREFIXES: Final = 4096
"""Blocks one list may hold (the largest published list has a few hundred)."""
MAX_RANGE_LISTS: Final = 20


def _check_cidr(value: str) -> str:
    try:
        network = ipaddress.ip_network(value)
    except ValueError:
        raise ValueError("prefixes are CIDR blocks such as 192.0.2.0/24") from None
    if str(network) != value:
        raise ValueError("prefixes are written in their canonical form")
    return value


type Cidr = Annotated[str, Field(max_length=49), AfterValidator(_check_cidr)]
type RangeKey = Annotated[str, StringConstraints(pattern=SLUG_PATTERN, max_length=40)]


class CrawlerRangeList(DomainModel):
    """The last good copy of one published list."""

    url: HttpsUrl
    fetched_at: Timestamp
    """When this copy was fetched (the last successful refresh of the list)."""
    creation_time: str | None = Field(default=None, max_length=40)
    """The list's own ``creationTime``, as published."""
    prefixes: list[Cidr] = Field(min_length=1, max_length=MAX_RANGE_PREFIXES)


class CrawlerRanges(SingletonDocument):
    """Every list's last good copy, by ``RANGE_SOURCES`` key (``googlebot``, ``gptbot``...)."""

    KIND: ClassVar[str] = "crawler_ranges"
    SINGLETON_ID: ClassVar[str] = "crawler-ranges"
    OWNER: ClassVar[str] = "crawlers"

    lists: dict[RangeKey, CrawlerRangeList] = Field(
        default_factory=dict[str, CrawlerRangeList], max_length=MAX_RANGE_LISTS
    )
    refreshed_at: Timestamp | None = None
    """The last refresh run, whatever its outcome."""
