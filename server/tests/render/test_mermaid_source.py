"""Mermaid without a browser: source neutralisation, turning sideways flowcharts, label sizes in
the phone column, unsupported types, the locked configuration, the pinned bundle and the raster
budget."""

from __future__ import annotations

import base64
import hashlib
import re
from pathlib import Path

import pytest

from blogwriter.render import BrandColors, MermaidError, OutputLimitError
from blogwriter.render.errors import AssetIntegrityError
from blogwriter.render.mermaid import (
    MAX_RASTER_PIXELS,
    MIN_PHONE_LABEL_PX,
    PHONE_COLUMN_PX,
    MermaidBundle,
    MermaidResult,
    check_raster_size,
    column_label_px,
    load_bundle,
    mermaid_config,
    neutralise_source,
    top_to_bottom,
    unsupported_reason,
)
from blogwriter.render.service import (
    _hard_to_read,  # pyright: ignore[reportPrivateUsage]
    _readable_drawing,  # pyright: ignore[reportPrivateUsage]
)
from blogwriter.render.settings import MERMAID_TINY_SHA256, MERMAID_VERSION

HOSTILE = """---
config:
  securityLevel: loose
  flowchart:
    htmlLabels: true
---
%%{init: {"securityLevel": "loose", "htmlLabels": true, "themeCSS": "* {background: url(https://evil.example/x.png)}"}}%%
flowchart TD
  A["<script>alert(1)</script>"] --> B["<img src=x onerror=alert(2)>"]
  B --> C[Callback target]
  C --> D["<a href='javascript:alert(3)'>link</a>"]
  click A call alert(4)
  click B callback "tooltip"
  click C href "javascript:alert(5)" "Tooltip" _blank
  click D "https://evil.example/" _blank
  style D fill:url(https://evil.example/fill.png)
"""


def test_neutralise_removes_config_and_interaction_and_reports_it() -> None:
    clean, warnings = neutralise_source(HOSTILE)
    assert "config:" not in clean
    assert "securityLevel" not in clean
    assert "%%{" not in clean
    assert not re.search(r"(?im)^\s*click\b", clean)
    assert "url(" not in clean
    assert len(warnings) == 4
    assert clean.splitlines()[0] == "flowchart TD"


def test_neutralise_keeps_ordinary_diagrams_intact() -> None:
    src = "flowchart LR\n  linkStyle default stroke:#333\n  A[clicker] --> B[link to docs]\n"
    clean, warnings = neutralise_source(src)
    assert warnings == []
    assert clean == src


def test_class_diagram_link_and_callback_lines_are_removed() -> None:
    src = (
        'classDiagram\n  class Agent\n  link Agent "https://evil.example"\n'
        '  callback Agent "fn" "tip"\n'
    )
    clean, warnings = neutralise_source(src)
    assert "evil" not in clean
    assert "callback" not in clean
    assert warnings


@pytest.mark.parametrize(
    ("source", "turned"),
    [
        ("flowchart LR\n  A --> B\n", "flowchart TB\n  A --> B\n"),
        ("graph RL;A-->B\n", "graph TB;A-->B\n"),
        ("%% why\n\nflowchart LR\n  A --> B\n", "%% why\n\nflowchart TB\n  A --> B\n"),
        (
            "flowchart LR\n  subgraph S\n    direction RL\n    A --> B\n  end\n"
            "  subgraph T\n    direction TB\n    C --> D\n  end\n  B --> C\n",
            "flowchart TB\n  subgraph S\n    direction TB\n    A --> B\n  end\n"
            "  subgraph T\n    direction TB\n    C --> D\n  end\n  B --> C\n",
        ),
        # Labels and edge texts that say LR are text, never directions.
        (
            "flowchart LR\n  A[direction LR] -->|LR| B[graph LR]\n",
            "flowchart TB\n  A[direction LR] -->|LR| B[graph LR]\n",
        ),
        ("flowchart TD\n  subgraph S\n    direction LR\n    A --> B\n  end\n", None),
        ("flowchart\n  A --> B\n", None),
        ("flowchart lr\n  A --> B\n", None),  # Mermaid's directions are case-sensitive
        ("flowchart LRX\n  A --> B\n", None),
        ("sequenceDiagram\n  A->>B: LR\n", None),
        ("stateDiagram-v2\n  direction LR\n  [*] --> A\n", None),
        ("classDiagram\n  direction RL\n  A <|-- B\n", None),
    ],
)
def test_a_sideways_flowchart_can_be_turned_top_to_bottom(source: str, turned: str | None) -> None:
    assert top_to_bottom(source) == turned


def test_labels_shrink_with_the_column_and_never_grow() -> None:
    assert PHONE_COLUMN_PX == 309
    assert MIN_PHONE_LABEL_PX == 12.0
    assert column_label_px(16.0, 200) == 16.0
    assert column_label_px(16.0, 309) == 16.0
    assert column_label_px(16.0, 618) == 8.0
    assert column_label_px(16.0, 1257) == pytest.approx(3.933, abs=1e-3)
    assert column_label_px(16.0, 1200, column_px=600) == 8.0


@pytest.mark.parametrize(
    ("width", "label_px", "hard"),
    [
        (309, 16.0, False),  # fits the phone column as it is
        (412, 16.0, False),  # exactly 12 px there: the lint's threshold is not crossed
        (456, 16.0, True),  # two boxes side by side: under 11 px on a phone
        (1257, None, False),  # no text to read
        (200, 11.0, True),  # small text, even unscaled
    ],
)
def test_a_drawing_is_hard_to_read_where_the_lint_warns(
    width: int, label_px: float | None, hard: bool
) -> None:
    drawing = MermaidResult(svg=b"<svg/>", width=width, height=100, font_size=16)
    assert _hard_to_read(drawing, label_px) is hard


@pytest.mark.parametrize(
    ("widths", "measured", "chosen"),
    [
        ((1257, 723), {0: 16.0, 1: 16.0}, 1),  # turned is narrower: larger labels on a phone
        ((700, 1300), {0: 16.0, 1: 16.0}, 0),  # turned is wider: the author's stays
        ((700, 700), {0: 16.0, 1: 16.0}, 0),  # a tie keeps the author's
        ((700, 600), {0: 16.0, 1: 12.0}, 0),  # smaller text in the turned drawing
        ((700, 600), {0: 16.0}, 1),  # no measured text: the font size counts
        ((700,), {0: 16.0}, 0),  # nothing to turn
    ],
)
def test_the_drawing_with_larger_phone_labels_wins(
    widths: tuple[int, ...], measured: dict[int, float], chosen: int
) -> None:
    drawings = {
        index: MermaidResult(svg=b"<svg/>", width=width, height=100, font_size=16)
        for index, width in enumerate(widths)
    }
    assert _readable_drawing(drawings, measured) == chosen


@pytest.mark.parametrize(
    ("source", "unsupported"),
    [
        ("flowchart TD\n  A --> B", False),
        ("sequenceDiagram\n  A->>B: hi", False),
        ("mindmap\n  root((Identity))", True),
        ("architecture-beta\n  service api(server)[API]", True),
        ("flowchart TD\n  A[$$x^2$$] --> B", True),
    ],
)
def test_types_only_the_full_build_has_are_refused(source: str, unsupported: bool) -> None:
    assert (unsupported_reason(source) is not None) is unsupported


def test_locked_configuration() -> None:
    config = mermaid_config(BrandColors(), 26)
    assert config["securityLevel"] == "strict"
    assert config["htmlLabels"] is False
    assert config["flowchart"]["htmlLabels"] is False
    assert config["fontSize"] == 26
    assert config["themeVariables"]["fontSize"] == "26px"
    for key in ("securityLevel", "htmlLabels", "themeCSS", "flowchart", "sequence", "secure"):
        assert key in config["secure"]
    assert config["maxTextSize"] == 4000
    assert config["maxEdges"] == 200


def test_bundle_integrity_mismatch_is_refused(tmp_path: Path) -> None:
    fake = tmp_path / "mermaid.tiny.js"
    fake.write_text("globalThis.mermaid = {render(){}}")
    with pytest.raises(AssetIntegrityError, match="sha256 mismatch"):
        load_bundle(fake, MERMAID_TINY_SHA256)
    with pytest.raises(AssetIntegrityError, match="not found"):
        load_bundle(tmp_path / "missing.js", MERMAID_TINY_SHA256)


def test_bundle_csp_hash_is_the_script_text_hash(tmp_path: Path) -> None:
    source = "globalThis.mermaid = {};\n"
    path = tmp_path / "bundle.js"
    path.write_text(source, encoding="utf-8")
    digest = hashlib.sha256(source.encode()).hexdigest()
    loaded = load_bundle(path, digest)
    expected = base64.b64encode(hashlib.sha256(source.encode()).digest()).decode()
    assert loaded.csp_hash == f"sha256-{expected}"
    assert loaded.sha256 == digest


def test_pinned_bundle_matches_settings(bundle: MermaidBundle) -> None:
    """Needs ``npm ci --ignore-scripts`` in server/vendor (skips with that reason otherwise)."""
    assert bundle.sha256 == MERMAID_TINY_SHA256
    assert bundle.csp_hash.startswith("sha256-")
    assert 'globalThis["mermaid"]' in bundle.source
    assert len(bundle.source) < 3_500_000  # the tiny build (~2.85 MB), not the full 5.5 MB one


def test_vendor_lockfile_pins_the_same_release() -> None:
    vendor = Path(__file__).resolve().parents[2] / "vendor"
    assert f'"@mermaid-js/tiny": "{MERMAID_VERSION}"' in (vendor / "package.json").read_text()
    lock = (vendor / "package-lock.json").read_text()
    assert f"@mermaid-js/tiny/-/tiny-{MERMAID_VERSION}.tgz" in lock
    assert "node_modules/mermaid" not in lock  # only the tiny build is shipped


def test_raster_budget_boundaries() -> None:
    check_raster_size(4000, 3000)  # 12 MP: allowed
    with pytest.raises(OutputLimitError, match="too large to rasterise"):
        check_raster_size(4002, 3000)
    with pytest.raises(OutputLimitError, match="per side"):
        check_raster_size(16_386, 20)  # tiny area, but too wide for Chromium's capture
    assert MAX_RASTER_PIXELS == 4000 * 3000


def test_mermaid_error_is_a_render_error() -> None:
    from blogwriter.render import RenderError

    assert issubclass(MermaidError, RenderError)
