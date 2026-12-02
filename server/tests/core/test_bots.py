"""Tests for blogwriter.core.bots: User-Agent labels, the client address from X-Forwarded-For
and the crawler IP range checks behind the site's crawl log."""

from __future__ import annotations

import ipaddress
import time

import pytest

from blogwriter.core.bots import (
    EMPTY_RANGES,
    RANGE_SOURCES,
    BotMatch,
    BotRanges,
    NetworkSet,
    RangeList,
    bot_ranges_installed,
    classify_user_agent,
    client_address,
    current_bot_ranges,
    install_bot_ranges,
    parse_address,
    uninstall_bot_ranges,
)

# Real User-Agent strings as the operators document them (versions vary).
CHROME_LIKE = (
    "AppleWebKit/537.36 (KHTML, like Gecko; compatible; {}) Chrome/131.0.0.0 Safari/537.36"
)

AGENTS: list[tuple[str | None, BotMatch]] = [
    (
        "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Googlebot/2.1; "
        "+http://www.google.com/bot.html) Chrome/131.0.6778.204 Safari/537.36",
        BotMatch("googlebot", "googlebot"),
    ),
    (
        "Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, "
        "like Gecko) Chrome/131.0.6778.204 Mobile Safari/537.36 (compatible; Googlebot/2.1; "
        "+http://www.google.com/bot.html)",
        BotMatch("googlebot", "googlebot"),
    ),
    ("Googlebot-Image/1.0", BotMatch("googlebot", "googlebot")),
    ("Mozilla/5.0 (compatible; GoogleOther)", BotMatch("google-other", "googlebot")),
    ("GoogleOther-Image/1.0", BotMatch("google-other", "googlebot")),
    (
        "Mozilla/5.0 (Linux; Android 6.0.1; Nexus 5X Build/MMB29P) AppleWebKit/537.36 (KHTML, "
        "like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36 "
        "(compatible; Google-InspectionTool/1.0;)",
        BotMatch("google-other", "googlebot"),
    ),
    ("Google-Extended", BotMatch("google-other", "googlebot")),
    ("Google-CloudVertexBot", BotMatch("google-other", "googlebot")),
    # Google's special-case crawlers and user-triggered fetchers: their lists are not loaded.
    ("AdsBot-Google (+http://www.google.com/adsbot.html)", BotMatch("google-other")),
    ("Mediapartners-Google", BotMatch("google-other")),
    ("FeedFetcher-Google; (+http://www.google.com/feedfetcher.html)", BotMatch("google-other")),
    (
        "GoogleProducer; (+https://developers.google.com/search/docs/crawling-indexing/"
        "google-producer)",
        BotMatch("google-other"),
    ),
    (
        "Mozilla/5.0 " + CHROME_LIKE.format("bingbot/2.0; +http://www.bing.com/bingbot.htm"),
        BotMatch("bingbot", "bingbot"),
    ),
    ("msnbot/2.0b (+http://search.msn.com/msnbot.htm)", BotMatch("bingbot", "bingbot")),
    (
        "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; OAI-SearchBot/1.0; "
        "+https://openai.com/searchbot",
        BotMatch("oai-searchbot", "oai-searchbot"),
    ),
    (
        "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; GPTBot/1.2; "
        "+https://openai.com/gptbot",
        BotMatch("gptbot", "gptbot"),
    ),
    (
        "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; "
        "+https://openai.com/bot",
        BotMatch("chatgpt-user", "chatgpt-user"),
    ),
    (
        "Mozilla/5.0 " + CHROME_LIKE.format("ClaudeBot/1.0; +claudebot@anthropic.com"),
        BotMatch("claudebot", "anthropic"),
    ),
    (
        "Mozilla/5.0 "
        + CHROME_LIKE.format("Claude-SearchBot/1.0; +Claude-SearchBot@anthropic.com"),
        BotMatch("claude-searchbot", "anthropic"),
    ),
    (
        "Mozilla/5.0 " + CHROME_LIKE.format("Claude-User/1.0; +Claude-User@anthropic.com"),
        BotMatch("claude-user", "anthropic"),
    ),
    (
        "Mozilla/5.0 "
        + CHROME_LIKE.format("PerplexityBot/1.0; +https://perplexity.ai/perplexitybot"),
        BotMatch("perplexitybot", "perplexitybot"),
    ),
    (
        "Mozilla/5.0 "
        + CHROME_LIKE.format("Perplexity-User/1.0; +https://perplexity.ai/perplexity-user"),
        BotMatch("perplexity-user", "perplexity-user"),
    ),
    (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_5) AppleWebKit/605.1.15 (KHTML, like Gecko) "
        "Version/13.1.1 Safari/605.1.15 (Applebot/0.1; +http://www.apple.com/go/applebot)",
        BotMatch("applebot", "applebot"),
    ),
    ("DuckDuckBot/1.1; (+http://duckduckgo.com/duckduckbot.html)", BotMatch("duckduckbot")),
    (
        "DuckAssistBot/1.2; (+http://duckduckgo.com/duckassistbot.html)",
        BotMatch("duckduckbot"),
    ),
    ("Mozilla/5.0 (compatible; YandexBot/3.0; +http://yandex.com/bots)", BotMatch("yandexbot")),
    (
        "Mozilla/5.0 (compatible; YandexImages/3.0; +http://yandex.com/bots)",
        BotMatch("yandexbot"),
    ),
    ("CCBot/2.0 (https://commoncrawl.org/faq/)", BotMatch("ccbot")),
    # Feed readers: Feedly says "like FeedFetcher-Google", which never makes it Google.
    (
        "Feedly/1.0 (+http://www.feedly.com/fetcher.html; 42 subscribers; like FeedFetcher-Google)",
        BotMatch("feed-feedly", subscribers=42),
    ),
    ("Mozilla/5.0 (compatible; inoreader.com; 3 subscribers)", BotMatch("feed-inoreader", None, 3)),
    (
        "NewsBlur Feed Fetcher - 1 subscriber - https://www.newsblur.com/site/1234/example "
        "(Mozilla/5.0 (Macintosh; Intel Mac OS X 10_13_1) AppleWebKit/603.3.8 (KHTML, like Gecko) "
        "Version/11.0.1 Safari/603.3.8)",
        BotMatch("feed-newsblur", subscribers=1),
    ),
    ("Feedbin feed-id:1373711 - 7 subscribers", BotMatch("feed-feedbin", subscribers=7)),
    (
        "Mozilla/5.0 (compatible; theoldreader.com; 5 subscribers; feed-id=abc)",
        BotMatch("feed-theoldreader", subscribers=5),
    ),
    ("Mozilla/5.0 (compatible; Miniflux/2.2.3; +https://miniflux.app)", BotMatch("feed-miniflux")),
    ("NetNewsWire (RSS Reader; https://netnewswire.com/)", BotMatch("feed-netnewswire")),
    ("SomeReader/2.0 (12 subscribers)", BotMatch("feed-other", subscribers=12)),
    ("Python-feedparser/6.0.11 +https://github.com/kurtmckee/feedparser/", BotMatch("feed-other")),
    # Other bots and scripted clients.
    (
        "Mozilla/5.0 (compatible; AhrefsBot/7.0; +http://ahrefs.com/robot/)",
        BotMatch("other-bot"),
    ),
    ("Mozilla/5.0 (compatible; Bytespider; spider-feedback@bytedance.com)", BotMatch("other-bot")),
    (
        "facebookexternalhit/1.1 (+http://www.facebook.com/externalhit_uatext.php)",
        BotMatch("other-bot"),
    ),
    (
        "meta-externalagent/1.1 (+https://developers.facebook.com/docs/sharing/webmasters/crawler)",
        BotMatch("other-bot"),
    ),
    ("python-requests/2.32.3", BotMatch("other-bot")),
    ("curl/8.7.1", BotMatch("other-bot")),
    (
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) "
        "HeadlessChrome/131.0.0.0 Safari/537.36",
        BotMatch("other-bot"),
    ),
    ("Mozilla/5.0 (compatible; MyBot/1.0; like Googlebot)", BotMatch("other-bot")),
    (None, BotMatch("other-bot")),
    ("", BotMatch("other-bot")),
    ("-", BotMatch("other-bot")),
    # People.
    (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36",
        BotMatch("human"),
    ),
    (
        "Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 "
        "(KHTML, like Gecko) Version/18.1 Mobile/15E148 Safari/604.1",
        BotMatch("human"),
    ),
    (
        "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Mobile Safari/537.36 DuckDuckGo/5",
        BotMatch("human"),
    ),
    (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 14.7; rv:133.0) Gecko/20100101 Firefox/133.0",
        BotMatch("human"),
    ),
]


@pytest.mark.parametrize(
    ("agent", "expected"), AGENTS, ids=[f"{i}-{m.label}" for i, (_, m) in enumerate(AGENTS)]
)
def test_user_agent_labels(agent: str | None, expected: BotMatch) -> None:
    assert classify_user_agent(agent) == expected


def test_every_range_key_a_label_names_is_a_published_list() -> None:
    keys = {match.ranges for _, match in AGENTS if match.ranges is not None}
    assert keys == set(RANGE_SOURCES)
    assert all(url.startswith("https://") for url in RANGE_SOURCES.values())


def test_subscriber_counts_are_bounded_and_overlong_agents_are_cut() -> None:
    assert classify_user_agent("Feedly/1.0 (1234567890 subscribers)").subscribers is None
    assert classify_user_agent("Feedly/1.0 (123456789 subscribers)").subscribers == 123456789
    padded = "Mozilla/5.0 " + "x" * 600 + " Googlebot/2.1"
    assert classify_user_agent(padded).label == "human"  # only the first 512 characters count


# ---------------------------------------------------------------------------- client address


@pytest.mark.parametrize(
    ("forwarded", "peer", "expected"),
    [
        # Container Apps: the peer is the ingress or a sidecar; the ingress appended the client.
        (["66.249.66.1"], "127.0.0.1", "66.249.66.1"),
        (["66.249.66.1"], "100.100.4.7", "66.249.66.1"),
        # A client-written entry to the left is never taken.
        (["66.249.66.1, 8.8.8.8"], "10.0.0.4", "8.8.8.8"),
        (["66.249.66.1", "8.8.8.8"], "10.0.0.4", "8.8.8.8"),  # two header lines, in order
        # Private hops after the ingress (a sidecar appending its peer) are skipped.
        (["66.249.66.1, 8.8.8.8, 10.1.2.3"], "127.0.0.1", "8.8.8.8"),
        (["garbage, 8.8.8.8"], "10.0.0.4", "8.8.8.8"),
        # Not what the ingress writes: nothing can be trusted.
        (["8.8.8.8, garbage"], "10.0.0.4", None),
        (["8.8.8.8, "], "10.0.0.4", None),
        (["10.0.0.9, 192.168.1.1"], "10.0.0.4", None),
        ([], "10.0.0.4", None),
        ([], None, None),
        # A public peer is the client itself; its X-Forwarded-For is its own text.
        (["66.249.66.1"], "8.8.4.4", "8.8.4.4"),
        ([], "8.8.4.4", "8.8.4.4"),
        # Forms proxies write.
        (["66.249.66.1:51234"], "127.0.0.1", "66.249.66.1"),
        (["[2001:4860:4801:10::1]:443"], "127.0.0.1", "2001:4860:4801:10::1"),
        (["2001:4860:4801:10::1"], "::1", "2001:4860:4801:10::1"),
        (["::ffff:66.249.66.1"], "127.0.0.1", "66.249.66.1"),
    ],
)
def test_client_address_is_the_entry_the_ingress_appended(
    forwarded: list[str], peer: str | None, expected: str | None
) -> None:
    address = client_address(forwarded, peer)
    assert (str(address) if address is not None else None) == expected


def test_only_the_last_entries_are_read() -> None:
    chain = ["66.249.66.1, " + ", ".join(["10.0.0.1"] * 40)]
    assert client_address(chain, "10.0.0.4") is None


@pytest.mark.parametrize(
    "text",
    [
        "",
        "unknown",
        "_hidden",
        "1.2.3",
        "[::1",
        "[::1]x",
        "[::1]:",
        "[::1]:https",
        "1.2.3.4:",
        "1.2.3.4:x",
        "1.2.3.4:123456",
        "1.2.3.4:x:y",
        "x" * 65,
    ],
)
def test_parse_address_refuses_anything_else(text: str) -> None:
    assert parse_address(text) is None


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        (" 66.249.66.1 ", "66.249.66.1"),
        ("66.249.66.1:443", "66.249.66.1"),
        ("[2001:db8::1]", "2001:db8::1"),
        ("[2001:db8::1]:8443", "2001:db8::1"),
        ("2001:db8::1", "2001:db8::1"),
        ("::ffff:192.0.2.1", "192.0.2.1"),
    ],
)
def test_parse_address_reads_what_proxies_write(text: str, expected: str) -> None:
    assert str(parse_address(text)) == expected


# ---------------------------------------------------------------------------- ranges


def networks(*cidrs: str) -> NetworkSet:
    return NetworkSet(ipaddress.ip_network(cidr) for cidr in cidrs)


def address(text: str) -> ipaddress.IPv4Address | ipaddress.IPv6Address:
    return ipaddress.ip_address(text)


def test_network_set_matches_v4_and_v6_blocks_exactly() -> None:
    blocks = networks(
        "66.249.64.0/27", "66.249.64.32/27", "66.249.79.0/27", "2001:4860:4801:10::/64"
    )
    assert len(blocks) == 4
    for inside in ("66.249.64.0", "66.249.64.31", "66.249.64.32", "66.249.64.63", "66.249.79.17"):
        assert address(inside) in blocks, inside
    for outside in ("66.249.63.255", "66.249.64.64", "66.249.78.255", "66.249.79.32", "8.8.8.8"):
        assert address(outside) not in blocks, outside
    assert address("2001:4860:4801:10::1") in blocks
    assert address("2001:4860:4801:10:ffff:ffff:ffff:ffff") in blocks
    assert address("2001:4860:4801:11::") not in blocks
    assert address("2001:4860:4801:f::ffff") not in blocks
    assert address("::ffff:66.249.64.5") in blocks  # IPv4-mapped is judged as IPv4
    assert "66.249.64.5" not in blocks  # only addresses are members
    assert blocks.covers(4)
    assert blocks.covers(6)
    assert not networks("66.249.64.0/27").covers(6)


def test_network_set_merges_overlaps() -> None:
    blocks = networks("17.0.0.0/8", "17.241.208.160/27", "17.0.0.0/16")
    assert address("17.255.255.255") in blocks
    assert address("18.0.0.0") not in blocks
    assert address("16.255.255.255") not in blocks


def test_verify_answers_true_false_or_none() -> None:
    now = time.time()
    ranges = BotRanges(
        {
            "googlebot": RangeList(networks("66.249.64.0/27", "2001:4860:4801:10::/64"), now + 60),
            "bingbot": RangeList(networks("157.55.39.0/24"), now + 60),
            "gptbot": RangeList(networks("132.196.86.0/24"), now - 1),  # stale
        }
    )
    assert ranges.verify("googlebot", address("66.249.64.9"), now=now) is True
    assert ranges.verify("googlebot", address("2001:4860:4801:10::9"), now=now) is True
    assert ranges.verify("googlebot", address("8.8.8.8"), now=now) is False
    assert ranges.verify("bingbot", address("66.249.64.9"), now=now) is False
    # No list of that IP version, a stale list, no list, no key, no address: cannot tell.
    assert ranges.verify("bingbot", address("2001:4860:4801:10::9"), now=now) is None
    assert ranges.verify("gptbot", address("132.196.86.1"), now=now) is None
    assert ranges.verify("applebot", address("17.241.208.161"), now=now) is None
    assert ranges.verify(None, address("66.249.64.9"), now=now) is None
    assert ranges.verify("googlebot", None, now=now) is None
    assert ranges.fresh(now=now) == ("bingbot", "googlebot")
    assert EMPTY_RANGES.verify("googlebot", address("66.249.64.9"), now=now) is None


def test_ranges_are_installed_for_the_process() -> None:
    ranges = BotRanges({"googlebot": RangeList(networks("66.249.64.0/27"), time.time() + 60)})
    assert current_bot_ranges() is EMPTY_RANGES  # the conftest starts every test without
    with bot_ranges_installed(ranges):
        assert current_bot_ranges() is ranges
        other = BotRanges()
        install_bot_ranges(other)
        assert current_bot_ranges() is other
        uninstall_bot_ranges()
        assert current_bot_ranges() is EMPTY_RANGES
    assert current_bot_ranges() is EMPTY_RANGES
