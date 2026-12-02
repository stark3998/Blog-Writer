"""Bot labels, the client address and the crawler IP ranges behind the site's crawl log.

The site gateway (:mod:`blogwriter.core.site`) logs one ``site_request`` line per request for a
site host. This module gives it, in memory and without any I/O:

* :func:`classify_user_agent`: a bot label from the ``User-Agent`` header, which itself is never
  logged. ``googlebot``; ``google-other`` (GoogleOther, Google-InspectionTool, Google-Extended and
  Google's other agents); ``bingbot``; ``oai-searchbot``, ``gptbot``, ``chatgpt-user``;
  ``claudebot``, ``claude-searchbot``, ``claude-user``; ``perplexitybot``, ``perplexity-user``;
  ``applebot``; ``duckduckbot``; ``yandexbot``; ``ccbot``; feed readers as ``feed-<reader>``
  (``feed-feedly``, ``feed-inoreader``, ``feed-newsblur``... ``feed-other``) with the subscriber
  count the reader reports; ``other-bot`` for any other bot, crawler, spider or scripted client
  and for a missing header; else ``human``. A ``like <agent>`` phrase never counts (``like
  Gecko``, Feedly's ``like FeedFetcher-Google``).
* :func:`client_address`: the client's address. Azure Container Apps ingress appends the address
  it saw to ``X-Forwarded-For``; whatever stands to its left came from the client and is never
  trusted. The rightmost public entry is taken (private hops such as a sidecar are skipped), or
  the peer itself when it is public (nothing in front of the app). Used for the range check
  only; it is never logged.
* :class:`BotRanges`: the IP ranges the operators publish (:data:`RANGE_SOURCES`), loaded and
  refreshed daily by :mod:`blogwriter.crawlers` and installed for the process with
  :func:`install_bot_ranges`. :meth:`BotRanges.verify` answers ``True`` or ``False``, or ``None``
  (fail open) when the label has no published list, its list is not loaded or is stale, the
  list has no range of the address's IP version, or the client address is unknown.
"""

from __future__ import annotations

import ipaddress
import re
from bisect import bisect_right
from collections.abc import Generator, Iterable, Mapping, Sequence
from contextlib import contextmanager
from dataclasses import dataclass
from types import MappingProxyType
from typing import Final

__all__ = [
    "EMPTY_RANGES",
    "FEED_PREFIX",
    "HUMAN",
    "OTHER_BOT",
    "RANGE_SOURCES",
    "BotMatch",
    "BotRanges",
    "IPAddress",
    "IPNetwork",
    "NetworkSet",
    "RangeList",
    "bot_ranges_installed",
    "classify_user_agent",
    "client_address",
    "current_bot_ranges",
    "install_bot_ranges",
    "parse_address",
    "uninstall_bot_ranges",
]

type IPAddress = ipaddress.IPv4Address | ipaddress.IPv6Address
type IPNetwork = ipaddress.IPv4Network | ipaddress.IPv6Network

HUMAN: Final = "human"
OTHER_BOT: Final = "other-bot"
FEED_PREFIX: Final = "feed-"
"""Every feed reader's label starts with it (``feed-feedly``; ``feed-other`` when unnamed)."""

RANGE_SOURCES: Final[Mapping[str, str]] = MappingProxyType(
    {
        "googlebot": "https://developers.google.com/static/search/apis/ipranges/googlebot.json",
        "bingbot": "https://www.bing.com/toolbox/bingbot.json",
        "oai-searchbot": "https://openai.com/searchbot.json",
        "gptbot": "https://openai.com/gptbot.json",
        "chatgpt-user": "https://openai.com/chatgpt-user.json",
        "anthropic": "https://claude.com/crawling/bots.json",
        "perplexitybot": "https://www.perplexity.ai/perplexitybot.json",
        "perplexity-user": "https://www.perplexity.ai/perplexity-user.json",
        "applebot": "https://search.developer.apple.com/applebot.json",
    }
)
"""The published IP range lists, by the key :attr:`BotMatch.ranges` names. Each is JSON:
``{"creationTime": ..., "prefixes": [{"ipv4Prefix": "66.249.64.0/27"}, {"ipv6Prefix": ...}]}``.
Google's ``googlebot.json`` covers its common crawlers (Googlebot, GoogleOther,
Google-InspectionTool...); its special-case crawlers and user-triggered fetchers have lists of
their own, which are not loaded. Anthropic publishes one list for all of its crawlers and
fetchers (ClaudeBot, Claude-SearchBot, Claude-User)."""

_MAX_AGENT_CHARS: Final = 512
_MAX_ADDRESS_CHARS: Final = 64
_MAX_FORWARDED_ENTRIES: Final = 16
_PORT: Final = re.compile(r"[0-9]{1,5}")

# "like Gecko", "like FeedFetcher-Google": a comparison, never the agent's own name.
_LIKE_PHRASE: Final = re.compile(r"\blike\s+[\w.-]+")
_SUBSCRIBERS: Final = re.compile(r"\b(\d{1,9})\s+(?:subscribers?|readers?)\b", re.IGNORECASE)
_WORD: Final = re.compile(r"[a-z]{3}")

#: Feed readers by the name in their User-Agent (lowercase token, label suffix). Checked first:
#: their agents mention other crawlers ("like FeedFetcher-Google") and say "bot" or "fetcher".
_FEED_READERS: Final = (
    ("feedly", "feedly"),
    ("inoreader", "inoreader"),
    ("newsblur", "newsblur"),
    ("feedbin", "feedbin"),
    ("theoldreader", "theoldreader"),
    ("bazqux", "bazqux"),
    ("netvibes", "netvibes"),
    ("feedspot", "feedspot"),
    ("miniflux", "miniflux"),
    ("netnewswire", "netnewswire"),
    ("freshrss", "freshrss"),
    ("tiny tiny rss", "ttrss"),
    ("tt-rss", "ttrss"),
    ("superfeedr", "superfeedr"),
    ("feedbro", "feedbro"),
)

#: Named crawlers (lowercase token, label, range list key), first match wins. Google's specific
#: agents come before "googlebot"; "chatgpt-user" and "oai-searchbot" before "gptbot".
_CRAWLERS: Final[tuple[tuple[str, str, str | None], ...]] = (
    # Google's common crawlers: googlebot.json lists their addresses too.
    ("googleother", "google-other", "googlebot"),
    ("google-inspectiontool", "google-other", "googlebot"),
    ("google-cloudvertexbot", "google-other", "googlebot"),
    ("storebot-google", "google-other", "googlebot"),
    ("google-extended", "google-other", "googlebot"),
    ("googlebot", "googlebot", "googlebot"),
    ("bingbot", "bingbot", "bingbot"),
    ("msnbot", "bingbot", "bingbot"),
    ("oai-searchbot", "oai-searchbot", "oai-searchbot"),
    ("chatgpt-user", "chatgpt-user", "chatgpt-user"),
    ("gptbot", "gptbot", "gptbot"),
    ("claude-searchbot", "claude-searchbot", "anthropic"),
    ("claude-user", "claude-user", "anthropic"),
    ("claude-web", "claude-user", "anthropic"),
    ("claudebot", "claudebot", "anthropic"),
    ("anthropic-ai", "claudebot", "anthropic"),
    ("perplexity-user", "perplexity-user", "perplexity-user"),
    ("perplexitybot", "perplexitybot", "perplexitybot"),
    ("applebot", "applebot", "applebot"),
    ("duckduckbot", "duckduckbot", None),
    ("duckassistbot", "duckduckbot", None),
    ("duckduckgo-favicons-bot", "duckduckbot", None),
    ("yandexbot", "yandexbot", None),
    ("yandex.com/bots", "yandexbot", None),
    ("ccbot", "ccbot", None),
)
# Google's special-case crawlers and user-triggered fetchers (AdsBot-Google, Mediapartners-Google,
# FeedFetcher-Google, Google-Site-Verification, Google-Read-Aloud...).
_GOOGLE_AGENT: Final = re.compile(r"\bgoogle-[a-z]|[a-z]-google\b")
_FEED_AGENT: Final = re.compile(
    r"feed ?(?:fetcher|reader|parser)|rss ?(?:reader|bot|fetcher|parser)|news ?reader"
)
_OTHER_BOT: Final = re.compile(
    r"bot|crawl|spider|slurp|scrap|fetch|preview|archiv|inspect|monitor|check|headless"
    r"|lighthouse|python|curl|wget|go-http|java/|okhttp|axios|node-fetch|undici|libwww"
    r"|httpclient|postman|facebookexternalhit|meta-external|whatsapp|zgrab|masscan|nmap"
)


@dataclass(frozen=True, slots=True)
class BotMatch:
    """What a User-Agent says about its sender."""

    label: str
    """``googlebot``, ``feed-feedly``, ``other-bot``, ``human``... (module documentation)."""
    ranges: str | None = None
    """The :data:`RANGE_SOURCES` key whose list can verify the label, if the operator has one."""
    subscribers: int | None = None
    """The subscriber count a feed reader reports in its User-Agent."""


def classify_user_agent(user_agent: str | None) -> BotMatch:
    """The bot label of a ``User-Agent`` header (see the module documentation)."""
    original = (user_agent or "").strip()[:_MAX_AGENT_CHARS]
    agent = _LIKE_PHRASE.sub(" ", original.lower())
    if not _WORD.search(agent):
        return BotMatch(OTHER_BOT)  # missing, empty or not words at all: never a browser
    found = _SUBSCRIBERS.search(original)
    subscribers = int(found.group(1)) if found is not None else None
    for token, reader in _FEED_READERS:
        if token in agent:
            return BotMatch(f"{FEED_PREFIX}{reader}", subscribers=subscribers)
    if subscribers is not None:
        return BotMatch(f"{FEED_PREFIX}other", subscribers=subscribers)
    for token, label, ranges in _CRAWLERS:
        if token in agent:
            return BotMatch(label, ranges=ranges)
    if _GOOGLE_AGENT.search(agent):
        return BotMatch("google-other")
    if _FEED_AGENT.search(agent):
        return BotMatch(f"{FEED_PREFIX}other")
    if _OTHER_BOT.search(agent):
        return BotMatch(OTHER_BOT)
    return BotMatch(HUMAN)


# ----------------------------------------------------------------------------------------------
# The client address
# ----------------------------------------------------------------------------------------------


def parse_address(text: str) -> IPAddress | None:
    """An address as proxies write it (``192.0.2.1``, ``192.0.2.1:443``, ``2001:db8::1``,
    ``[2001:db8::1]:443``), IPv4-mapped IPv6 as IPv4; ``None`` for anything else."""
    value = text.strip()
    if not value or len(value) > _MAX_ADDRESS_CHARS:
        return None
    port = ""
    if value.startswith("["):  # [IPv6] or [IPv6]:port
        value, closed, rest = value[1:].partition("]")
        if not closed or (rest and not rest.startswith(":")):
            return None
        port = rest[1:] if rest else ""
        if rest and not port:
            return None
    elif value.count(":") == 1:  # IPv4:port
        value, _, port = value.partition(":")
        if not port:
            return None
    if port and not _PORT.fullmatch(port):
        return None
    try:
        address = ipaddress.ip_address(value)
    except ValueError:
        return None
    if isinstance(address, ipaddress.IPv6Address) and address.ipv4_mapped is not None:
        return address.ipv4_mapped
    return address


def client_address(forwarded_for: Sequence[str], peer: str | None) -> IPAddress | None:
    """The client's address for the range check (see the module documentation).

    ``forwarded_for`` holds the ``X-Forwarded-For`` header values in order, ``peer`` the address
    of the connection (ASGI ``client``). A public peer is the client itself: nothing stands in
    front of the app and every header value is the client's own text. Otherwise the entries are
    read from the right, skipping private hops; the first public one is the address the ingress
    saw. An entry that is not an address stops the search (``None``): the chain is not what the
    ingress writes, so nothing further left can be trusted.
    """
    if peer is not None:
        own = parse_address(peer)
        if own is not None and own.is_global:
            return own
    entries = ",".join(forwarded_for).split(",")
    for entry in reversed(entries[-_MAX_FORWARDED_ENTRIES:]):
        address = parse_address(entry)
        if address is None:
            return None
        if address.is_global:
            return address
    return None


# ----------------------------------------------------------------------------------------------
# Ranges
# ----------------------------------------------------------------------------------------------


type _Intervals = tuple[tuple[int, ...], tuple[int, ...]]


def _intervals(blocks: Iterable[tuple[int, int]]) -> _Intervals:
    """Sorted, merged ``[first, last]`` integer intervals as (starts, ends)."""
    merged: list[list[int]] = []
    for first, last in sorted(blocks):
        if merged and first <= merged[-1][1] + 1:
            merged[-1][1] = max(merged[-1][1], last)
        else:
            merged.append([first, last])
    return tuple(item[0] for item in merged), tuple(item[1] for item in merged)


def _contains(intervals: _Intervals, value: int) -> bool:
    starts, ends = intervals
    index = bisect_right(starts, value) - 1
    return index >= 0 and value <= ends[index]


class NetworkSet:
    """CIDR blocks as merged, sorted integer intervals: membership is a binary search."""

    __slots__ = ("_count", "_v4", "_v6")

    def __init__(self, networks: Iterable[IPNetwork]) -> None:
        v4: list[tuple[int, int]] = []
        v6: list[tuple[int, int]] = []
        for network in networks:
            block = (int(network.network_address), int(network.broadcast_address))
            (v4 if network.version == 4 else v6).append(block)
        self._count = len(v4) + len(v6)
        self._v4 = _intervals(v4)
        self._v6 = _intervals(v6)

    def __len__(self) -> int:
        """How many blocks it was built from."""
        return self._count

    def __contains__(self, address: object) -> bool:
        if isinstance(address, ipaddress.IPv6Address) and address.ipv4_mapped is not None:
            address = address.ipv4_mapped
        if isinstance(address, ipaddress.IPv4Address):
            return _contains(self._v4, int(address))
        if isinstance(address, ipaddress.IPv6Address):
            return _contains(self._v6, int(address))
        return False

    def covers(self, version: int) -> bool:
        """Whether it has any block of IP version ``version`` (4 or 6)."""
        return bool((self._v4 if version == 4 else self._v6)[0])


@dataclass(frozen=True, slots=True)
class RangeList:
    """One loaded list: its blocks and the moment it stops counting (epoch seconds)."""

    networks: NetworkSet
    fresh_until: float


class BotRanges:
    """An immutable snapshot of the loaded range lists, by :data:`RANGE_SOURCES` key."""

    __slots__ = ("_lists",)

    def __init__(self, lists: Mapping[str, RangeList] | None = None) -> None:
        self._lists: Mapping[str, RangeList] = MappingProxyType(dict(lists or {}))

    @property
    def lists(self) -> Mapping[str, RangeList]:
        return self._lists

    def fresh(self, *, now: float) -> tuple[str, ...]:
        """The keys whose list counts at ``now`` (epoch seconds), sorted."""
        return tuple(sorted(key for key, item in self._lists.items() if now < item.fresh_until))

    def verify(self, key: str | None, address: IPAddress | None, *, now: float) -> bool | None:
        """Whether ``address`` is in the list ``key`` at ``now`` (epoch seconds): ``None`` when
        the label has no list, the list is not loaded or stale, it has no block of the address's
        IP version, or the address is unknown."""
        if key is None or address is None:
            return None
        item = self._lists.get(key)
        if item is None or now >= item.fresh_until or not item.networks.covers(address.version):
            return None
        return address in item.networks


EMPTY_RANGES: Final = BotRanges()

_installed: list[BotRanges] = []


def install_bot_ranges(ranges: BotRanges) -> None:
    """Make ``ranges`` what :func:`current_bot_ranges` returns (the crawlers lifecycle and the
    refresh job)."""
    _installed[:] = [ranges]


def uninstall_bot_ranges() -> None:
    """Forget the installed ranges: every check answers ``None`` again."""
    _installed.clear()


def current_bot_ranges() -> BotRanges:
    """The installed ranges, or an empty snapshot (every check ``None``) before any is."""
    return _installed[0] if _installed else EMPTY_RANGES


@contextmanager
def bot_ranges_installed(ranges: BotRanges) -> Generator[BotRanges]:
    """Install ``ranges`` for the duration of a ``with`` block (tests)."""
    previous = list(_installed)
    install_bot_ranges(ranges)
    try:
        yield ranges
    finally:
        _installed[:] = previous
