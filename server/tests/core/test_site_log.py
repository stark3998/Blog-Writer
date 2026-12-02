"""The site's crawl log: one ``site_request`` line per request for a site host (path without
its query, status, bytes, duration, referer host, the AI assistant a visitor came from, bot
label, ``bot_verified``), never the client address, a query string or a header value; Blog
Writer's own requests keep ``http_request``."""

from __future__ import annotations

import ipaddress
import json
import logging
import time
from collections.abc import AsyncIterator, Iterator
from typing import override

import httpx
import pytest
from fastapi import APIRouter, FastAPI
from starlette.types import Message, Receive, Scope, Send

from blogwriter.core.app import create_app
from blogwriter.core.bots import BotRanges, NetworkSet, RangeList, bot_ranges_installed
from blogwriter.core.logging import JsonFormatter
from blogwriter.core.site import (
    MAX_LOGGED_PATH_CHARS,
    SITE_REQUEST_FIELDS,
    SiteGateway,
    SiteGatewayMiddleware,
    assistant_referral,
    loggable_path,
    referer_host,
)
from blogwriter.core.testing import OWNER_OID, asgi_client, make_settings, principal_headers

SITE = "https://example.com"
WWW = "https://www.example.com"
UPSTREAM = "http://127.0.0.1:3000"
PAGE = b"<!doctype html><title>Site</title><main>page</main>"
GOOGLEBOT = (
    "Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Googlebot/2.1; "
    "+http://www.google.com/bot.html) Chrome/131.0.6778.204 Safari/537.36"
)
BROWSER = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/131.0.0.0 Safari/537.36 SECRET-AGENT-DETAIL"
)
GOOGLE_IP = "66.249.64.9"
OTHER_IP = "8.8.8.8"
SHAPE = {"ts", "level", "logger", "event", "request_id", *SITE_REQUEST_FIELDS}


class Capture(logging.Handler):
    """Formats records with the production JSON formatter and keeps the raw lines."""

    def __init__(self) -> None:
        super().__init__(level=logging.DEBUG)
        self.setFormatter(JsonFormatter())
        self.lines: list[str] = []

    @override
    def emit(self, record: logging.LogRecord) -> None:
        self.lines.append(self.format(record))

    @property
    def text(self) -> str:
        return "\n".join(self.lines)

    def events(self, event: str) -> list[dict[str, object]]:
        parsed: list[dict[str, object]] = [json.loads(line) for line in self.lines]
        return [line for line in parsed if line["event"] == event]


@pytest.fixture
def capture() -> Iterator[Capture]:
    handler = Capture()
    root = logging.getLogger()
    root.addHandler(handler)
    try:
        yield handler
    finally:
        root.removeHandler(handler)


class Upstream:
    """A fake portfolio: a streamed page, or a page cut off after its first chunk."""

    def __init__(self) -> None:
        self.cut = False
        self.status = 200

    async def handler(self, request: httpx.Request) -> httpx.Response:
        cut = self.cut

        async def chunks() -> AsyncIterator[bytes]:
            yield PAGE[:20]
            if cut:
                raise httpx.ReadError("connection reset")
            yield PAGE[20:]

        return httpx.Response(self.status, headers={"content-type": "text/html"}, content=chunks())


@pytest.fixture
def upstream() -> Upstream:
    return Upstream()


def echo_router() -> APIRouter:
    router = APIRouter()

    async def echo(item_id: str) -> dict[str, int]:
        return {"length": len(item_id)}

    router.add_api_route("/api/echo/{item_id}", echo, methods=["GET"])
    return router


@pytest.fixture
def app(upstream: Upstream) -> FastAPI:
    settings = make_settings(site_hosts="example.com,www.example.com", site_upstream=UPSTREAM)
    return create_app(
        settings, routers=[echo_router()], site_transport=httpx.MockTransport(upstream.handler)
    )


def google_ranges(*, fresh_for: float = 3600.0) -> BotRanges:
    blocks = NetworkSet(
        ipaddress.ip_network(cidr) for cidr in ("66.249.64.0/27", "2001:4860:4801:10::/64")
    )
    return BotRanges({"googlebot": RangeList(blocks, time.time() + fresh_for)})


async def test_a_page_logs_one_site_request_line_and_no_http_request(
    app: FastAPI, capture: Capture
) -> None:
    headers = {
        "User-Agent": BROWSER,
        "Referer": "https://news.example.org/threads/SECRET-REFERER-PATH?q=SECRET-REFERER-QUERY",
        "X-Forwarded-For": f"203.0.113.77, {OTHER_IP}",
        "Cookie": "session=SECRET-COOKIE",
    }
    async with asgi_client(app, base_url=SITE) as client:
        response = await client.get("/blog/a%20b?utm_source=SECRET-QUERY&x=1", headers=headers)
    assert response.status_code == 200
    assert capture.events("http_request") == []
    (line,) = capture.events("site_request")
    assert set(line) == SHAPE
    assert line == {
        "ts": line["ts"],
        "level": "INFO",
        "logger": "blogwriter.core.access",
        "event": "site_request",
        "request_id": response.headers["x-request-id"],
        "method": "GET",
        "site_host": "example.com",
        "site_path": "/blog/a%20b",
        "status": 200,
        "size_bytes": len(PAGE),
        "duration_ms": line["duration_ms"],
        "referer_host": "news.example.org",
        "ai_referrer": None,
        "bot": "human",
        "bot_verified": None,
        "feed_subscribers": None,
    }
    assert isinstance(line["duration_ms"], float)
    # Never the client address, the query string, a header value or the referer's path.
    for secret in ("SECRET", OTHER_IP, "203.0.113.77", "utm_source", "Mozilla", "Chrome"):
        assert secret not in capture.text, secret


async def test_writer_and_api_requests_keep_the_http_request_line(
    app: FastAPI, capture: Capture, caplog: pytest.LogCaptureFixture
) -> None:
    owner = principal_headers(OWNER_OID)
    headers = {**owner, "User-Agent": GOOGLEBOT, "X-Forwarded-For": GOOGLE_IP}
    with caplog.at_level(logging.DEBUG, logger="blogwriter.core.access"):  # health is DEBUG
        async with asgi_client(app) as client:  # Blog Writer's own host
            ok = await client.get("/api/echo/item-1?token=SECRET-QUERY", headers=headers)
        async with asgi_client(app, base_url=SITE) as client:  # the app's health, any host
            health = await client.get("/api/health", headers=headers)
    assert (ok.status_code, health.status_code) == (200, 200)
    assert capture.events("site_request") == []
    lines = {line["request_id"]: line for line in capture.events("http_request")}
    echo = lines[ok.headers["x-request-id"]]
    assert echo == {
        "ts": echo["ts"],
        "level": "INFO",
        "logger": "blogwriter.core.access",
        "event": "http_request",
        "request_id": ok.headers["x-request-id"],
        "method": "GET",
        "route": "/api/echo/{item_id}",
        "status": 200,
        "duration_ms": echo["duration_ms"],
    }
    assert lines[health.headers["x-request-id"]]["route"] == "/api/health"
    assert "SECRET" not in capture.text
    assert GOOGLE_IP not in capture.text


@pytest.mark.parametrize(
    ("forwarded", "verified"),
    [
        ([GOOGLE_IP], True),
        (["2001:4860:4801:10::5"], True),
        ([OTHER_IP], False),
        ([f"{GOOGLE_IP}, {OTHER_IP}"], False),  # a client-written Googlebot address on the left
        ([], None),  # no address: cannot tell
    ],
)
async def test_googlebot_is_verified_against_the_installed_ranges(
    app: FastAPI, capture: Capture, forwarded: list[str], verified: bool | None
) -> None:
    headers = [("user-agent", GOOGLEBOT), *(("x-forwarded-for", value) for value in forwarded)]
    with bot_ranges_installed(google_ranges()):
        async with asgi_client(app, base_url=SITE) as client:
            await client.get("/blog/post", headers=headers)
    (line,) = capture.events("site_request")
    assert (line["bot"], line["bot_verified"]) == ("googlebot", verified)
    for value in (GOOGLE_IP, OTHER_IP, "2001:4860"):
        assert value not in capture.text


async def test_verification_is_null_without_fresh_ranges_or_a_published_list(
    app: FastAPI, capture: Capture
) -> None:
    ccbot = "CCBot/2.0 (https://commoncrawl.org/faq/)"
    async with asgi_client(app, base_url=SITE) as client:
        await client.get("/", headers={"User-Agent": GOOGLEBOT, "X-Forwarded-For": GOOGLE_IP})
        with bot_ranges_installed(google_ranges(fresh_for=-1.0)):
            await client.get("/", headers={"User-Agent": GOOGLEBOT, "X-Forwarded-For": GOOGLE_IP})
        with bot_ranges_installed(google_ranges()):
            await client.get("/", headers={"User-Agent": ccbot, "X-Forwarded-For": GOOGLE_IP})
    lines = capture.events("site_request")
    assert [(line["bot"], line["bot_verified"]) for line in lines] == [
        ("googlebot", None),  # nothing loaded
        ("googlebot", None),  # stale
        ("ccbot", None),  # no published list
    ]


@pytest.mark.parametrize(
    ("referer", "query", "label"),
    [
        (None, b"utm_source=chatgpt.com&utm_medium=referral", "chatgpt"),
        (None, b"utm_source=ChatGPT.com", "chatgpt"),
        (None, b"x=1&utm_source=perplexity", "perplexity"),
        (None, "utm_source=claude.ai", "claude"),
        (None, b"UTM_SOURCE=chatgpt.com", None),  # parameter names are case-sensitive
        (None, b"utm_source=newsletter", None),
        (None, b"utm_source=", None),
        (None, b"", None),
        (None, b"&".join(b"f%d=1" % i for i in range(100)) + b"&utm_source=chatgpt.com", None),
        ("https://chatgpt.com/", b"", "chatgpt"),
        ("https://chat.openai.com/c/abc", b"", "chatgpt"),
        ("https://claude.ai/chat/abc", b"", "claude"),
        ("https://www.perplexity.ai/search?q=x", b"", "perplexity"),
        ("https://copilot.microsoft.com/chats/x", b"", "copilot"),
        ("https://gemini.google.com/app", b"", "gemini"),
        ("https://notchatgpt.com/", b"", None),
        ("https://chatgpt.com.example.net/", b"", None),
        ("https://claude.com/blog", b"", None),  # Anthropic's site, not an answer
        ("https://www.google.com/", b"", None),  # AI Overviews look like search
        ("https://www.bing.com/chat", b"", None),
        ("https://www.google.com/", b"utm_source=chatgpt.com", "chatgpt"),
    ],
)
def test_the_assistant_a_visitor_came_from(
    referer: str | None, query: bytes | str, label: str | None
) -> None:
    assert assistant_referral(referer, query) == label


async def test_visits_from_ai_answers_log_the_assistant_and_nothing_else(
    app: FastAPI, capture: Capture
) -> None:
    async with asgi_client(app, base_url=SITE) as client:
        await client.get(
            "/blog/post?utm_source=chatgpt.com&utm_campaign=SECRET-CAMPAIGN",
            headers={"User-Agent": BROWSER},
        )
        await client.get(
            "/blog/post",
            headers={"User-Agent": BROWSER, "Referer": "https://claude.ai/chat/SECRET-CHAT"},
        )
        await client.get("/blog/post?utm_source=SECRET-SOURCE", headers={"User-Agent": BROWSER})
    lines = capture.events("site_request")
    assert [(line["ai_referrer"], line["referer_host"]) for line in lines] == [
        ("chatgpt", None),
        ("claude", "claude.ai"),
        (None, None),
    ]
    assert "SECRET" not in capture.text
    assert "utm_" not in capture.text


async def test_feed_readers_log_their_subscriber_count(app: FastAPI, capture: Capture) -> None:
    feedly = (
        "Feedly/1.0 (+http://www.feedly.com/fetcher.html; 42 subscribers; like FeedFetcher-Google)"
    )
    async with asgi_client(app, base_url=SITE) as client:
        await client.get("/blog/rss.xml", headers={"User-Agent": feedly})
    (line,) = capture.events("site_request")
    assert (line["bot"], line["feed_subscribers"], line["site_path"]) == (
        "feed-feedly",
        42,
        "/blog/rss.xml",
    )
    assert line["bot_verified"] is None


async def test_gateway_answers_are_logged_too(app: FastAPI, capture: Capture) -> None:
    async with asgi_client(app, base_url=WWW) as client:
        redirect = await client.get("/blog/x?y=SECRET-QUERY")
    async with asgi_client(app, base_url=SITE) as client:
        head = await client.head("/blog")
        refused = await client.post("/blog", content=b"{}")
        internal = await client.get("/_bw/revalidate")
        studio = await client.get("/studio")
    assert [r.status_code for r in (redirect, head, refused, internal, studio)] == [
        301,
        200,
        405,
        404,
        302,
    ]
    lines = capture.events("site_request")
    assert [
        (line["site_host"], line["method"], line["site_path"], line["status"]) for line in lines
    ] == [
        ("www.example.com", "GET", "/blog/x", 301),
        ("example.com", "HEAD", "/blog", 200),
        ("example.com", "POST", "/blog", 405),
        ("example.com", "GET", "/_bw/revalidate", 404),
        ("example.com", "GET", "/studio", 302),
    ]
    assert lines[1]["size_bytes"] == 0  # HEAD: no body
    assert lines[0]["bot"] == "other-bot"  # httpx's own User-Agent
    assert all(line["level"] == "INFO" for line in lines)
    assert capture.events("http_request") == []
    assert "SECRET" not in capture.text


async def test_server_errors_log_at_error(
    app: FastAPI, upstream: Upstream, capture: Capture
) -> None:
    upstream.status = 503
    async with asgi_client(app, base_url=SITE) as client:
        unavailable = await client.get("/")
    assert unavailable.status_code == 503
    (line,) = capture.events("site_request")
    assert (line["level"], line["status"], line["size_bytes"]) == ("ERROR", 503, len(PAGE))
    assert "aborted" not in line


async def test_a_response_cut_short_is_logged_as_aborted(
    upstream: Upstream, capture: Capture
) -> None:
    """The site drops the connection mid-body: the client got the headers and a truncated body
    (called without an HTTP client, which refuses an incomplete response)."""
    upstream.cut = True
    gateway = SiteGateway(
        ["example.com"], UPSTREAM, transport=httpx.MockTransport(upstream.handler)
    )

    async def never_called(scope: Scope, receive: Receive, send: Send) -> None:
        raise AssertionError("a site request never reaches Blog Writer")

    middleware = SiteGatewayMiddleware(never_called, gateway=gateway, hsts=False)
    scope: Scope = {
        "type": "http",
        "method": "GET",
        "path": "/cut",
        "raw_path": b"/cut",
        "query_string": b"",
        "headers": [(b"host", b"example.com"), (b"user-agent", GOOGLEBOT.encode())],
        "client": ("127.0.0.1", 50000),
    }
    sent: list[Message] = []

    async def receive() -> Message:
        return {"type": "http.request", "body": b"", "more_body": False}

    async def send(message: Message) -> None:
        sent.append(message)

    try:
        await middleware(scope, receive, send)
    finally:
        await gateway.aclose()
    assert [message["type"] for message in sent] == ["http.response.start", "http.response.body"]
    assert scope["blogwriter.access_logged"] is True  # the access log writes no second line
    (line,) = capture.events("site_request")
    assert (line["level"], line["status"], line["size_bytes"], line["aborted"]) == (
        "ERROR",
        200,
        None,
        True,
    )
    assert line["bot"] == "googlebot"
    (failure,) = capture.events("site_upstream_failed")
    assert failure["site_error"] == "interrupted"


@pytest.mark.parametrize(
    ("path", "logged"),
    [
        ("/", "/"),
        ("/blog/entra-agent-id", "/blog/entra-agent-id"),
        ("/blog/a b", "/blog/a%20b"),
        ("/a~b", "/a~b"),
        ("/café", "/caf%C3%A9"),
        ("/x\ny", "/x%0Ay"),
        ("/q?not-a-query", "/q%3Fnot-a-query"),  # a decoded "?" is part of the path
        ("/%", "/%25"),
        ("", "/"),
    ],
)
def test_logged_paths_are_encoded_one_way(path: str, logged: str) -> None:
    assert loggable_path(path) == logged


def test_logged_paths_are_capped_outside_an_escape() -> None:
    assert loggable_path("/" + "a" * 600) == "/" + "a" * (MAX_LOGGED_PATH_CHARS - 1)
    cut = loggable_path("/" + "a" * (MAX_LOGGED_PATH_CHARS - 3) + "é")
    assert cut == "/" + "a" * (MAX_LOGGED_PATH_CHARS - 3)  # "%C3%A9" would not fit whole
    assert len(cut) <= MAX_LOGGED_PATH_CHARS


@pytest.mark.parametrize(
    ("referer", "host"),
    [
        ("https://www.google.com/", "www.google.com"),
        ("https://News.Example.org:8443/a/b?c=d#e", "news.example.org"),
        ("https://user:secret@t.co/x", "t.co"),
        ("android-app://com.google.android.gm/", "com.google.android.gm"),
        ("https://example.com./", "example.com"),
        ("https://192.0.2.10/page", None),
        ("http://[2001:db8::1]/", None),
        ("https://localhost:3000/", None),
        ("/relative/path", None),
        ("about:blank", None),
        ("https://exa mple.com/", None),
        ("http://[broken/", None),
        ("", None),
        (None, None),
    ],
)
def test_referers_are_logged_as_host_names_only(referer: str | None, host: str | None) -> None:
    assert referer_host(referer) == host
