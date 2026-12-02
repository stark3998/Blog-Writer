"""Fixtures for blogwriter.core tests."""

from __future__ import annotations

import os
from collections.abc import Iterator

import pytest

from blogwriter.core.bots import EMPTY_RANGES, bot_ranges_installed


@pytest.fixture(autouse=True)
def isolated_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """Hide the developer's BW_* variables and the Container Apps marker from every test."""
    for name in list(os.environ):
        if name.startswith("BW_") or name == "CONTAINER_APP_NAME":
            monkeypatch.delenv(name)


@pytest.fixture(autouse=True)
def no_bot_ranges() -> Iterator[None]:
    """Every test starts without crawler ranges (they are installed process-wide)."""
    with bot_ranges_installed(EMPTY_RANGES):
        yield
