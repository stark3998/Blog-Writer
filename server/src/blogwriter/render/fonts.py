"""Embedded fonts, inlined as ``data:`` URIs.

The renderer never loads fonts from disk paths, URLs or the OS: every face is read from this
package, checked against the SHA-256 pinned in ``fonts/manifest.json`` and emitted as an
``@font-face`` rule. The CSS families use private names (``BW Text`` / ``BW Display``) so a locally
installed Inter can never mask a broken embed; the fallback stack is deliberately generic so a
failure is visible in review.

Article diagrams embed **subsets** (:func:`subset_font_face_css`): each face cut down by fontTools
to the glyphs the diagram's text needs, plus the spaces and the auto-hinter's reference letters,
as WOFF2 (a diagram draws about 40 distinct characters; a full face is about 110 KB, a subset
3-5 KB). A subset keeps the kept glyphs' outlines, advances and kerning, the OpenType features
Chromium applies by default (:data:`SUBSET_FEATURES`), no hinting (Inter ships none) and the
face's own timestamp, so the same face and code points always give the same bytes. Pages that
lay text out (the Mermaid page, the slides) always load the full faces: no layout depends on a
subset.

Reading the files is blocking I/O: :func:`verify_fonts` (run in a worker thread at start-up)
warms every cache, so later calls on the event loop are memory-only. Subsetting is CPU-bound
(about 0.2 s per face): call it from a worker thread.
"""

from __future__ import annotations

import base64
import hashlib
import importlib
import io
import threading
from collections.abc import Iterable
from dataclasses import dataclass
from functools import cache, lru_cache
from importlib import resources
from typing import Any, Final

from pydantic import BaseModel, ValidationError

from blogwriter.render.errors import AssetIntegrityError

__all__ = [
    "ALWAYS_DRAWN",
    "DISPLAY_FAMILY",
    "HINTING_REFERENCE",
    "SUBSET_FEATURES",
    "TEXT_FAMILY",
    "FontFace",
    "font_face_css",
    "font_faces",
    "subset_font_face_css",
    "subset_woff2",
    "verify_fonts",
]

TEXT_FAMILY: Final = "BW Text"
DISPLAY_FAMILY: Final = "BW Display"
_PACKAGE: Final = "blogwriter.render"

#: OpenType features a subset keeps: those Chromium applies to Latin text by default, except
#: ``calt`` (off wherever these fonts are drawn: its alternates reach PDF text layers as Private
#: Use Area code points). Inter has no ``liga`` lookups; a face that has them keeps them.
SUBSET_FEATURES: Final = ("kern", "liga", "ccmp", "locl", "mark", "mkmk")
#: Name records a subset keeps: the basic names (copyright, family, subfamily, unique id, full
#: name, version, PostScript name) and the licence notice and URL, which the OFL asks every copy
#: to carry.
_SUBSET_NAME_IDS: Final = (0, 1, 2, 3, 4, 5, 6, 13, 14)
#: Always in a subset: SVG text collapses white space to U+0020, and labels may hold U+00A0.
ALWAYS_DRAWN: Final = frozenset({0x20, 0xA0})
#: Also always in a subset: the reference letters of FreeType's auto-hinter for Latin, every
#: letter of its blue strings (``afblue.dat``: capital top ``THEZOCQS`` and bottom ``HEZLOCUS``,
#: ascender ``fijkdbh``, small top ``uvxzoesc`` and bottom ``nrxzoesc``, descender ``pqgjy``),
#: whose ``o`` also gives its standard stem width. Browsers on Linux hint web fonts with it,
#: measuring these glyphs, so a subset without them would be hinted unlike the full face. A few
#: hundred bytes per face.
_BLUE_STRINGS: Final = ("THEZOCQS", "HEZLOCUS", "fijkdbh", "uvxzoesc", "nrxzoesc", "pqgjy")
HINTING_REFERENCE: Final = frozenset(ord(char) for blue in _BLUE_STRINGS for char in blue)
_SUBSET_CACHE_SIZE: Final = 128
"""Subsets kept in memory (a few KB each), so a diagram rendered again is not cut again."""
_SUBSET_LOCK: Final = threading.Lock()


@dataclass(frozen=True, slots=True)
class FontFace:
    file: str
    css_family: str
    weight: int
    sha256: str


class _ManifestFace(BaseModel):
    file: str
    css_family: str
    weight: int
    sha256: str


class _Manifest(BaseModel):
    faces: list[_ManifestFace]


@cache
def _manifest() -> tuple[FontFace, ...]:
    raw = resources.files(_PACKAGE).joinpath("fonts/manifest.json").read_text(encoding="utf-8")
    try:
        manifest = _Manifest.model_validate_json(raw)
    except ValidationError as exc:
        raise AssetIntegrityError("fonts/manifest.json is malformed") from exc
    return tuple(
        FontFace(file=f.file, css_family=f.css_family, weight=f.weight, sha256=f.sha256)
        for f in manifest.faces
    )


@cache
def _font_bytes(file: str, expected_sha256: str) -> bytes:
    try:
        blob = resources.files(_PACKAGE).joinpath(f"fonts/{file}").read_bytes()
    except FileNotFoundError as exc:  # pragma: no cover - packaging error
        raise AssetIntegrityError(f"font {file} is missing from the package") from exc
    digest = hashlib.sha256(blob).hexdigest()
    if digest != expected_sha256:
        raise AssetIntegrityError(f"font {file} sha256 mismatch: {digest}")
    if blob[:4] != b"wOF2":
        raise AssetIntegrityError(f"font {file} is not WOFF2")
    return blob


def font_faces(families: frozenset[str] | None = None) -> list[FontFace]:
    """The manifest's faces of ``families`` (all of them by default), in manifest order."""
    faces = [f for f in _manifest() if families is None or f.css_family in families]
    if not faces:
        raise AssetIntegrityError("no font faces matched")
    return faces


def _face_rule(face: FontFace, blob: bytes) -> str:
    payload = base64.b64encode(blob).decode("ascii")
    return (
        "@font-face{"
        f"font-family:'{face.css_family}';"
        f"src:url(data:font/woff2;base64,{payload}) format('woff2');"
        f"font-weight:{face.weight};font-style:normal;font-display:block"
        "}"
    )


def _checked(css: str) -> str:
    # The CSS is injected into <style> as trusted markup; prove it cannot terminate the element.
    if "<" in css or ">" in css:  # pragma: no cover - the base64 alphabet has neither
        raise AssetIntegrityError("font CSS contains markup characters")
    return css


@cache
def font_face_css(families: frozenset[str] | None = None) -> str:
    """``@font-face`` rules for the requested CSS families (all of them by default)."""
    faces = font_faces(families)
    return _checked("".join(_face_rule(f, _font_bytes(f.file, f.sha256)) for f in faces))


@cache
def _fonttools() -> tuple[Any, Any]:
    """fontTools' ``subset`` and ``ttLib`` modules (untyped), imported on first use: the import
    takes about 0.3 s and only article diagrams need it."""
    return importlib.import_module("fontTools.subset"), importlib.import_module("fontTools.ttLib")


@cache
def _face_codepoints(face: FontFace) -> frozenset[int]:
    """Every code point ``face`` has a glyph for."""
    _, ttlib = _fonttools()
    font = ttlib.TTFont(io.BytesIO(_font_bytes(face.file, face.sha256)))
    try:
        cmap: dict[int, str] = font.getBestCmap() or {}
        return frozenset(cmap)
    finally:
        font.close()


def _subset_options() -> Any:
    subset, _ = _fonttools()
    options = subset.Options()
    options.flavor = "woff2"
    options.layout_features = list(SUBSET_FEATURES)
    options.hinting = False
    options.notdef_glyph = True
    options.notdef_outline = True
    options.name_IDs = list(_SUBSET_NAME_IDS)
    # The pure-Python table packer always: uharfbuzz, when installed, packs GSUB/GPOS differently.
    options.harfbuzz_repacker = False
    return options


@lru_cache(maxsize=_SUBSET_CACHE_SIZE)
def subset_woff2(face: FontFace, codepoints: frozenset[int]) -> bytes:
    """``face`` as WOFF2 holding only the glyphs ``codepoints`` need (with ``.notdef`` and what
    the kept features reach from them). Deterministic: the same face and code points always give
    the same bytes. CPU-bound; one subset at a time per process (fontTools is not documented as
    thread-safe, and the GIL leaves little to gain)."""
    subset, _ = _fonttools()
    present = sorted(codepoints & _face_codepoints(face))
    with _SUBSET_LOCK:
        options = _subset_options()
        font = subset.load_font(io.BytesIO(_font_bytes(face.file, face.sha256)), options)
        try:
            subsetter = subset.Subsetter(options=options)
            # Only code points the face has: fontTools would log the others (label text).
            subsetter.populate(unicodes=present)
            subsetter.subset(font)
            out = io.BytesIO()
            subset.save_font(font, out, options)
        finally:
            font.close()
    data = out.getvalue()
    if data[:4] != b"wOF2":  # pragma: no cover - fontTools wrote another flavour
        raise AssetIntegrityError(f"subset of font {face.file} is not WOFF2")
    return data


def subset_font_face_css(families: frozenset[str], codepoints: Iterable[int]) -> str:
    """``@font-face`` rules for ``families`` whose faces hold only the glyphs ``codepoints`` draw
    (with :data:`ALWAYS_DRAWN` and :data:`HINTING_REFERENCE`). Every face gets all the code
    points: which weight draws which text is not known here. CPU-bound."""
    wanted = frozenset(codepoints) | ALWAYS_DRAWN | HINTING_REFERENCE
    faces = font_faces(families)
    return _checked("".join(_face_rule(f, subset_woff2(f, wanted)) for f in faces))


def verify_fonts() -> None:
    """Fail fast (at start-up, in a worker thread) if any bundled face is missing or tampered
    with, and warm the caches the templates and the diagram subsets use."""
    for face in _manifest():
        _font_bytes(face.file, face.sha256)
    font_face_css()
    font_face_css(frozenset({TEXT_FAMILY}))
    for face in font_faces(frozenset({TEXT_FAMILY})):
        _face_codepoints(face)
