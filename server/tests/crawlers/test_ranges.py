"""The published crawler IP range lists: parsing (format, canonical blocks, refusals), the fetch
through the egress helper, staleness and the in-memory ranges built from the stored copies."""

from __future__ import annotations

import ipaddress
import json
from collections.abc import Mapping
from datetime import UTC, datetime, timedelta

import pytest

from blogwriter.core.bots import RANGE_SOURCES
from blogwriter.core.egress import EgressResponse, EgressTimeoutError, EgressTooLargeError
from blogwriter.crawlers import (
    MAX_LIST_BYTES,
    STALE_AFTER,
    RangeListError,
    bot_ranges_from,
    fetch_range_list,
    parse_range_list,
    stale_lists,
)
from blogwriter.domain.base import to_iso
from blogwriter.domain.crawlers import MAX_RANGE_PREFIXES, CrawlerRangeList, CrawlerRanges
from blogwriter.domain.testing import StaticHttp

from .conftest import BLOCKS, INSIDE, range_list

NOW = datetime(2026, 12, 1, 9, 20, tzinfo=UTC)
GOOGLEBOT_URL = RANGE_SOURCES["googlebot"]


def test_a_published_list_is_read_in_canonical_form() -> None:
    body = {
        "creationTime": "2026-12-01T15:46:02.000000",
        "prefixes": [
            {"ipv6Prefix": "2001:4860:4801:10::/64"},
            {"ipv4Prefix": "66.249.64.0/27"},
            {"ipv4Prefix": " 66.249.64.17/27 "},  # host bits and spaces: the same block
            {"ipv6Prefix": "2001:4860:4801:0010:0000::/64"},  # the same block, long form
            {"ipv4Prefix": "157.55.39.0/24"},
            {"comment": "a future format extension"},
        ],
    }
    created, blocks = parse_range_list(json.dumps(body).encode())
    assert created == "2026-12-01T15:46:02.000000"
    assert blocks == ["2001:4860:4801:10::/64", "66.249.64.0/27", "157.55.39.0/24"]


def test_creation_time_is_optional_and_bounded() -> None:
    plain = json.dumps({"prefixes": [{"ipv4Prefix": "66.249.64.0/27"}]}).encode()
    assert parse_range_list(plain)[0] is None
    odd = {"creationTime": "2026-12-01\n", "prefixes": [{"ipv4Prefix": "66.249.64.0/27"}]}
    assert parse_range_list(json.dumps(odd).encode())[0] is None
    long = {"creationTime": "2" * 99, "prefixes": [{"ipv4Prefix": "66.249.64.0/27"}]}
    assert parse_range_list(json.dumps(long).encode())[0] == "2" * 40


def _prefixes(*items: Mapping[str, object]) -> bytes:
    return json.dumps({"creationTime": "t", "prefixes": list(items)}).encode()


@pytest.mark.parametrize(
    ("content", "reason"),
    [
        (b"<html>not json</html>", "invalid_json"),
        (b"\xff\xfe\xfa", "invalid_json"),
        (b"[" * 100_000 + b"]" * 100_000, "invalid_json"),
        (b"[]", "invalid_format"),
        (b'{"creationTime": "t"}', "invalid_format"),
        (b'{"prefixes": {"ipv4Prefix": "66.249.64.0/27"}}', "invalid_format"),
        (b'{"prefixes": [{"ipv4Prefix": "66.249.64.0/27"}, "66.249.79.0/27"]}', "invalid_format"),
        (_prefixes({"ipv4Prefix": "66.249.64.0/33"}), "invalid_prefix"),
        (_prefixes({"ipv4Prefix": "not an address"}), "invalid_prefix"),
        (_prefixes({"ipv4Prefix": 1123631104}), "invalid_prefix"),
        (_prefixes({"ipv4Prefix": "2001:4860:4801:10::/64"}), "invalid_prefix"),  # wrong key
        (_prefixes({"ipv6Prefix": "66.249.64.0/27"}), "invalid_prefix"),
        # Ranges that would make every address, or a private network, "verified".
        (_prefixes({"ipv4Prefix": "0.0.0.0/0"}), "invalid_prefix"),
        (_prefixes({"ipv4Prefix": "32.0.0.0/3"}), "invalid_prefix"),
        (_prefixes({"ipv6Prefix": "::/0"}), "invalid_prefix"),
        (_prefixes({"ipv6Prefix": "2000::/3"}), "invalid_prefix"),
        (_prefixes({"ipv4Prefix": "10.0.0.0/8"}), "invalid_prefix"),
        (_prefixes({"ipv4Prefix": "127.0.0.1/32"}), "invalid_prefix"),
        (_prefixes({"ipv6Prefix": "fd00::/8"}), "invalid_prefix"),
        (_prefixes(), "no_prefixes"),
        (_prefixes({"comment": "nothing usable"}), "no_prefixes"),
    ],
)
def test_damaged_lists_are_refused(content: bytes, reason: str) -> None:
    with pytest.raises(RangeListError) as caught:
        parse_range_list(content)
    assert caught.value.reason == reason


def test_lists_are_bounded() -> None:
    def addresses(count: int) -> list[str]:
        start = int(ipaddress.IPv4Address("20.0.0.0"))
        return [f"{ipaddress.IPv4Address(start + 256 * i)}/24" for i in range(count)]

    assert len(parse_range_list(range_list(addresses(MAX_RANGE_PREFIXES)))[1]) == MAX_RANGE_PREFIXES
    with pytest.raises(RangeListError) as caught:
        parse_range_list(range_list(addresses(MAX_RANGE_PREFIXES + 1)))
    assert caught.value.reason == "too_many_prefixes"


# ---------------------------------------------------------------------------- fetch


class RecordingEgress:
    """An egress fake that records the call's options and answers or raises as told."""

    def __init__(self, answer: EgressResponse | Exception) -> None:
        self.answer = answer
        self.calls: list[tuple[str, Mapping[str, str] | None, int | None, bool]] = []

    async def get(
        self,
        url: str,
        *,
        allow_http: bool = False,
        headers: Mapping[str, str] | None = None,
        max_bytes: int | None = None,
    ) -> EgressResponse:
        self.calls.append((url, headers, max_bytes, allow_http))
        if isinstance(self.answer, Exception):
            raise self.answer
        return self.answer


async def test_a_fetched_list_becomes_a_stamped_copy() -> None:
    egress = StaticHttp()
    egress.add(GOOGLEBOT_URL, range_list(BLOCKS["googlebot"]), content_type="application/json")
    copy = await fetch_range_list(egress, GOOGLEBOT_URL, now=NOW)
    assert copy == CrawlerRangeList(
        url=GOOGLEBOT_URL,
        fetched_at=to_iso(NOW),
        creation_time="2026-11-25T07:18:51.504798",
        prefixes=list(BLOCKS["googlebot"]),
    )
    assert egress.requested == [GOOGLEBOT_URL]


async def test_the_fetch_is_a_capped_https_get() -> None:
    answer = EgressResponse(
        url=GOOGLEBOT_URL,
        status=200,
        content_type="application/octet-stream",  # OpenAI serves its lists like this
        content=range_list(BLOCKS["googlebot"]),
    )
    egress = RecordingEgress(answer)
    await fetch_range_list(egress, GOOGLEBOT_URL, now=NOW)
    assert egress.calls == [(GOOGLEBOT_URL, {"accept": "application/json"}, MAX_LIST_BYTES, False)]


@pytest.mark.parametrize(
    ("answer", "reason", "status"),
    [
        (
            EgressResponse(url=GOOGLEBOT_URL, status=404, content_type=None, content=b""),
            "http_status",
            404,
        ),
        (
            EgressResponse(url=GOOGLEBOT_URL, status=503, content_type=None, content=b"{}"),
            "http_status",
            503,
        ),
        (
            EgressResponse(url=GOOGLEBOT_URL, status=200, content_type=None, content=b"oops"),
            "invalid_json",
            None,
        ),
        (EgressTimeoutError("timeout"), "timeout", None),
        (EgressTooLargeError("too_large"), "too_large", None),
    ],
)
async def test_fetch_failures_have_stable_reasons(
    answer: EgressResponse | Exception, reason: str, status: int | None
) -> None:
    with pytest.raises(RangeListError) as caught:
        await fetch_range_list(RecordingEgress(answer), GOOGLEBOT_URL, now=NOW)
    assert (caught.value.reason, caught.value.status) == (reason, status)


# ---------------------------------------------------------------------------- stored copies


def stored(*, fetched: dict[str, datetime], created: datetime = NOW) -> CrawlerRanges:
    lists = {
        key: CrawlerRangeList(
            url=RANGE_SOURCES[key], fetched_at=to_iso(moment), prefixes=list(BLOCKS[key])
        )
        for key, moment in fetched.items()
    }
    return CrawlerRanges.default(to_iso(created)).model_copy(update={"lists": lists})


def test_stored_copies_verify_until_they_are_stale() -> None:
    fetched = NOW - timedelta(days=3)
    ranges = bot_ranges_from(stored(fetched=dict.fromkeys(BLOCKS, fetched)))
    for key, inside in INSIDE.items():
        assert ranges.verify(key, ipaddress.ip_address(inside), now=NOW.timestamp()) is True, key
        assert ranges.verify(key, ipaddress.ip_address("8.8.8.8"), now=NOW.timestamp()) is False
    google_v6 = ipaddress.ip_address("2001:4860:4801:10::1")
    assert ranges.verify("googlebot", google_v6, now=NOW.timestamp()) is True
    stale_moment = (fetched + STALE_AFTER).timestamp()
    google = ipaddress.ip_address(INSIDE["googlebot"])
    assert ranges.verify("googlebot", google, now=stale_moment - 1) is True
    assert ranges.verify("googlebot", google, now=stale_moment) is None
    assert ranges.fresh(now=stale_moment) == ()


def test_stale_lists_count_from_the_last_good_copy() -> None:
    old = NOW - STALE_AFTER - timedelta(seconds=1)
    fresh = NOW - STALE_AFTER + timedelta(hours=1)
    doc = stored(fetched={"googlebot": old, "bingbot": fresh}, created=old)
    # googlebot is too old; the five never fetched count since the document exists.
    assert stale_lists(doc, NOW) == [key for key in RANGE_SOURCES if key != "bingbot"]
    young = stored(fetched={"googlebot": old}, created=NOW - timedelta(days=1))
    assert stale_lists(young, NOW) == ["googlebot"]  # the others have not failed for long
    assert stale_lists(CrawlerRanges.default(to_iso(NOW)), NOW) == []
