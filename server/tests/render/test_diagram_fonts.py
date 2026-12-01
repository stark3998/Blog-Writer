"""Font subsets for article diagrams, without a browser: what a subset holds, that it is
byte-stable (golden hashes), what the finished SVG embeds and when the full faces stay.

The goldens pin fontTools 4.69.1 and brotli 1.2.1 (``uv.lock``): a deliberate upgrade that
changes them re-renders every published diagram once, so update them together with that.
"""

from __future__ import annotations

import hashlib
from importlib import resources
from pathlib import Path
from typing import Final

import pytest

from blogwriter.render._xml import parse_xml
from blogwriter.render.fonts import (
    ALWAYS_DRAWN,
    HINTING_REFERENCE,
    SUBSET_FEATURES,
    TEXT_FAMILY,
    FontFace,
    font_face_css,
    font_faces,
    subset_font_face_css,
    subset_woff2,
)
from blogwriter.render.mermaid import (
    _finish_svg,  # pyright: ignore[reportPrivateUsage]
    drawn_codepoints,
    needs_full_faces,
)
from blogwriter.render.svg_sanitize import assert_svg_safe
from blogwriter.render.testing import embedded_fonts, font_facts

FIXTURE: Final = Path(__file__).parent / "fixtures" / "article-diagram.svg"
"""A sanitised Mermaid 12.3.0 flowchart (16 px, before finishing), with ``accTitle`` and
``accDescr``: labels with accents, dashes, curly quotes, an ellipsis and a Mermaid entity."""
TEXT: Final = "Agent → Gateway → Tool API"
KEPT: Final = ALWAYS_DRAWN | HINTING_REFERENCE
"""In every subset, whatever the text (``subset_font_face_css``)."""
#: SHA-256 of the WOFF2 subsets of the two text faces for ``TEXT`` (and ``KEPT``).
SUBSET_SHA256: Final = {
    "Inter-Regular.woff2": "642d3407609721a4f89286a413491771bccb309490aeac514b74f84a811196e5",
    "Inter-SemiBold.woff2": "d52fb5f323dce6995e76947fc72f5fb03873b64dd66f448a639b63919ba936ad",
}
#: SHA-256 of the finished article SVG of ``FIXTURE`` (fonts subset and embedded).
FINISHED_SHA256: Final = "e0bff44013a46744aa5092af159a9ca53cd225fa1645d4f44b6ccf1ee9ad5fc1"
MAX_ARTICLE_SVG_BYTES: Final = 60_000


def text_faces() -> list[FontFace]:
    return font_faces(frozenset({TEXT_FAMILY}))


def original(face: FontFace) -> bytes:
    return resources.files("blogwriter.render").joinpath(f"fonts/{face.file}").read_bytes()


def codepoints(text: str) -> frozenset[int]:
    return frozenset(ord(char) for char in text)


def test_a_subset_maps_exactly_the_code_points_it_was_cut_for() -> None:
    wanted = codepoints(TEXT) | ALWAYS_DRAWN
    for face in text_faces():
        facts = font_facts(subset_woff2(face, wanted))
        assert facts.codepoints == wanted
        assert facts.glyphs == len(wanted) + 1  # and .notdef
        # Code points the face lacks are left out (fontTools would log them).
        assert font_facts(subset_woff2(face, wanted | {0x1F512})).codepoints == wanted


def test_a_subset_keeps_the_default_features_names_and_timestamp_and_drops_hinting() -> None:
    for face in text_faces():
        full = font_facts(original(face))
        facts = font_facts(subset_woff2(face, codepoints(TEXT)))
        assert facts.gpos_features == {"kern"}  # Inter's pairs among the kept glyphs
        assert (facts.gsub_features | facts.gpos_features) <= set(SUBSET_FEATURES)
        assert "calt" not in facts.gsub_features
        assert facts.name_ids == {0, 1, 2, 3, 4, 5, 6, 13, 14}  # basic names and the OFL notice
        assert not facts.tables & {"fpgm", "prep", "cvt ", "hdmx", "VDMX"}
        assert facts.modified == full.modified  # the subset never stamps the current time


def test_every_subset_keeps_the_spaces_and_the_auto_hinters_reference_letters() -> None:
    assert codepoints(" \u00a0") == ALWAYS_DRAWN  # a space and a no-break space
    # Every letter of FreeType's Latin blue strings (afblue.dat), capital, ascender, small
    # top and bottom, descender: the auto-hinter measures them.
    assert codepoints("THEZOCQS HEZLOCUS fijkdbh uvxzoesc nrxzoesc pqgjy") == (
        HINTING_REFERENCE | {ord(" ")}
    )
    css = subset_font_face_css(frozenset({TEXT_FAMILY}), codepoints("1"))
    for face in embedded_fonts(css):
        assert font_facts(face).codepoints == KEPT | codepoints("1")


def test_subsets_are_byte_stable_and_pinned() -> None:
    wanted = codepoints(TEXT) | KEPT  # as subset_font_face_css cuts them
    for face in text_faces():
        first = subset_woff2(face, wanted)
        subset_woff2.cache_clear()
        again = subset_woff2(face, wanted)
        assert first == again
        assert first[:4] == b"wOF2"
        assert hashlib.sha256(first).hexdigest() == SUBSET_SHA256[face.file]


def test_the_finished_article_svg_embeds_only_what_it_draws() -> None:
    raw = FIXTURE.read_bytes()
    assert not needs_full_faces(parse_xml(raw))  # Mermaid's own styles never ask for more
    drawn = drawn_codepoints(parse_xml(raw))
    assert {"é", "—", "“", "”", "…", "#"} <= {chr(c) for c in drawn}
    assert "§" not in {chr(c) for c in drawn}  # only in <desc>, which is never drawn
    svg, width, height = _finish_svg(raw, 16, subset_fonts=True)
    assert (width, height) == (438, 598)
    assert len(svg) < MAX_ARTICLE_SVG_BYTES
    assert_svg_safe(svg)
    faces = embedded_fonts(svg)
    assert len(faces) == 2  # BW Text 400 and 600, the same code points each
    for face in faces:
        mapped = font_facts(face).codepoints
        assert mapped == drawn | KEPT  # every drawn character, and nothing else
        assert ord("§") not in mapped
    assert hashlib.sha256(svg).hexdigest() == FINISHED_SHA256
    assert _finish_svg(raw, 16, subset_fonts=True)[0] == svg


def test_slides_keep_the_full_faces() -> None:
    """The carousel's diagrams are untouched: full faces, exactly as before."""
    svg, _, _ = _finish_svg(FIXTURE.read_bytes(), 26)
    assert font_face_css(frozenset({TEXT_FAMILY})).encode() in svg
    assert len(svg) > 200_000


def svg_with(text: str, *, style: str = "", attrs: str = "") -> bytes:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
        f"<style>{style}</style><title>Ωmega title</title><desc>Δ description</desc>"
        f"<g><text{attrs}><tspan>{text}</tspan> tail</text></g></svg>"
    ).encode()


def test_drawn_text_skips_what_is_never_drawn() -> None:
    drawn = drawn_codepoints(parse_xml(svg_with("Abc")))
    assert drawn == codepoints("Abc tail")


@pytest.mark.parametrize(
    ("style", "attrs"),
    [(".label{text-transform:uppercase}", ""), ("", ' style="TEXT-TRANSFORM: capitalize"')],
)
def test_a_style_that_changes_case_keeps_both_cases(style: str, attrs: str) -> None:
    drawn = drawn_codepoints(parse_xml(svg_with("Straße", style=style, attrs=attrs)))
    assert codepoints("STRASSEstraße tailTAIL") <= drawn


@pytest.mark.parametrize(
    ("style", "attrs"),
    [
        (".label{font-variant:small-caps}", ""),
        ("", " style=\"font-feature-settings:'tnum'\""),
        ("", ' font-variant="small-caps"'),
    ],
)
def test_a_style_that_needs_more_features_keeps_the_full_faces(style: str, attrs: str) -> None:
    raw = svg_with("Abc", style=style, attrs=attrs)
    assert needs_full_faces(parse_xml(raw))
    svg, _, _ = _finish_svg(raw, 16, subset_fonts=True)
    assert font_face_css(frozenset({TEXT_FAMILY})).encode() in svg


def test_subset_css_is_safe_to_inline() -> None:
    css = subset_font_face_css(frozenset({TEXT_FAMILY}), codepoints(TEXT))
    assert css.count("@font-face") == 2
    assert "font-weight:400" in css
    assert "font-weight:600" in css
    assert "<" not in css
    assert ">" not in css
