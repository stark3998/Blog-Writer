"""The crawl log's queries: ``scripts/crawl-report.sh`` runs exactly the KQL that
``docs/v2/build/integration.md`` (section 6) documents, the queries read only fields the
``site_request`` line has, and neither file holds an Azure ID."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import Final

import pytest

from blogwriter.core.site import SITE_REQUEST_EVENT, SITE_REQUEST_FIELDS

REPO_DIR: Final = Path(__file__).resolve().parents[3]
SCRIPT: Final = REPO_DIR / "scripts" / "crawl-report.sh"
DOC: Final = REPO_DIR / "docs" / "v2" / "build" / "integration.md"
QUERIES: Final = ("hits", "first-fetch", "errors", "feeds", "ai")
_BLOCK: Final = re.compile(r"<!-- crawl-query: ([a-z-]+) -->\n```kql\n(.*?)\n```", re.DOTALL)
_ENTRY_FIELD: Final = re.compile(r"\bentry\.([a-z_]+)")
_GUID: Final = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I)


def documented() -> dict[str, str]:
    return dict(_BLOCK.findall(DOC.read_text(encoding="utf-8")))


def printed(name: str, *options: str) -> str:
    bash = shutil.which("bash")
    if bash is None:  # pragma: no cover - every CI image and developer machine has bash
        pytest.skip("bash is not installed")
    completed = subprocess.run(  # noqa: S603 - bash and our own script with fixed arguments
        [bash, str(SCRIPT), *options, "--print", name],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
        env={"PATH": os.environ.get("PATH", "")},  # no RESOURCE_GROUP or CONTAINER_APP
    )
    assert completed.returncode == 0, completed.stderr
    return completed.stdout.removesuffix("\n")


def test_the_documented_queries_are_the_ones_the_script_runs() -> None:
    docs = documented()
    assert sorted(docs) == sorted(QUERIES)
    for name in QUERIES:
        assert printed(name) == docs[name], name


def test_the_script_sets_only_the_two_parameters() -> None:
    query = printed("errors", "--days", "3", "--app", "another-app")
    first, second, *body = query.splitlines()
    assert (first, second) == ('let app = "another-app";', "let lookback = 3d;")
    assert body == documented()["errors"].splitlines()[2:]


def test_the_queries_read_only_what_the_site_request_line_has() -> None:
    queries = documented()
    used = {field for query in queries.values() for field in _ENTRY_FIELD.findall(query)}
    assert used <= {"event", "aborted", *SITE_REQUEST_FIELDS}
    assert {"bot", "bot_verified", "site_path", "status", "feed_subscribers", "ai_referrer"} <= used
    for name, query in queries.items():
        assert f'tostring(entry.event) == "{SITE_REQUEST_EVENT}"' in query, name


def test_no_azure_ids_are_stored() -> None:
    assert _GUID.search(SCRIPT.read_text(encoding="utf-8")) is None
    section = DOC.read_text(encoding="utf-8").partition("## 6. Site crawl log")[2]
    assert section
    assert _GUID.search(section) is None
