"""The published renditions of an AI illustration (sync and CPU-bound: run them in a thread).

An illustration's only master is its WebP in Blob ``media`` (pixels only, quality 90:
``illustrations.steps.reencode_illustration``; the provider's PNG is kept privately as
``Illustration.original`` and never published). The publish job decodes that master once and
encodes every published file from its pixels (:func:`render_illustration`):

- the **master**: full size, the file ``heroImage.url`` and ``htmlContent``'s ``<img src>``
  point at, with the master's ``width`` and ``height``;
- **width variants**: narrower copies at the same aspect ratio, :data:`HERO_WIDTHS` for the
  hero and :data:`INLINE_WIDTHS` for an image in the body (never upscaled; Lanczos), which the
  portfolio offers as ``srcset`` candidates (``assets[].variantOf`` the master);
- for the hero only, **centre crops** to 16:9, 4:3 and 1:1 (:data:`HERO_CROPS`: cut from the
  full image, only ever scaled down), for readers that want those ratios (``assets[].crop``).

Every file is a lossy WebP at quality :data:`WEBP_QUALITY` and method :data:`WEBP_METHOD`
(libwebp's slowest and smallest: a file is encoded once per publish) with one metadata chunk,
the XMP packet :data:`AI_XMP`. It says the image was made by a trained model (IPTC
``DigitalSourceType`` ``trainedAlgorithmicMedia``) and nothing else: no prompt, id, model or
time. Nothing here reads a clock or a random source, so the same master always gives the same
bytes and a publish that runs again finds every file already stored under its content-hashed
name.
"""

from __future__ import annotations

import io
from dataclasses import dataclass, field
from typing import Final, Literal

from PIL import Image, UnidentifiedImageError

from blogwriter.domain.articles import AssetCrop

__all__ = [
    "AI_XMP",
    "DIGITAL_SOURCE_TYPE",
    "HERO_CROPS",
    "HERO_WIDTHS",
    "INLINE_WIDTHS",
    "WEBP_METHOD",
    "WEBP_QUALITY",
    "CropSpec",
    "Rendition",
    "UnusableMaster",
    "render_illustration",
]

WEBP_QUALITY: Final = 78
"""Quality of every published illustration file (the stored master is quality 90)."""
WEBP_METHOD: Final = 6
"""libwebp's effort setting: 6 is the slowest and gives the smallest files."""
HERO_WIDTHS: Final = (640, 960, 1200)
"""Widths of the hero's variants (the master is the full 1536)."""
INLINE_WIDTHS: Final = (480, 768)
"""Widths of a body image's variants (the master is the full 1024)."""
MAX_SIDE: Final = 16_384
"""The contract's largest image dimension."""
DIGITAL_SOURCE_TYPE: Final = (
    "http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"
)
"""IPTC's term for media created by a model trained on sampled content."""
_PACKET_BEGIN: Final = chr(0xFEFF)
"""An XMP packet's ``begin`` mark (U+FEFF, here UTF-8 encoded)."""
AI_XMP: Final = (
    f'<?xpacket begin="{_PACKET_BEGIN}" id="W5M0MpCehiHzreSzNTczkc9d"?>'
    '<x:xmpmeta xmlns:x="adobe:ns:meta/">'
    '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
    '<rdf:Description rdf:about=""'
    ' xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/">'
    f"<Iptc4xmpExt:DigitalSourceType>{DIGITAL_SOURCE_TYPE}</Iptc4xmpExt:DigitalSourceType>"
    "</rdf:Description>"
    "</rdf:RDF>"
    "</x:xmpmeta>"
    '<?xpacket end="r"?>'
).encode()
"""The XMP packet of every published illustration file: the AI disclosure, nothing else (the
packet id is XMP's fixed marker, not an identifier)."""


@dataclass(frozen=True, slots=True)
class CropSpec:
    """A hero crop: its name (``assets[].crop``), its aspect ratio and its largest size."""

    name: AssetCrop
    ratio: tuple[int, int]
    size: tuple[int, int]


HERO_CROPS: Final = (
    CropSpec("16x9", (16, 9), (1536, 864)),
    CropSpec("4x3", (4, 3), (1365, 1024)),
    CropSpec("1x1", (1, 1), (1024, 1024)),
)
"""The hero's centre crops; from a 1536x1024 master each is a plain cut at exactly its size."""


class UnusableMaster(ValueError):
    """The stored master cannot be decoded (``media_type``) or is too large
    (``media_too_large``)."""

    def __init__(self, code: Literal["media_type", "media_too_large"]) -> None:
        super().__init__(code)
        self.code: Literal["media_type", "media_too_large"] = code


@dataclass(frozen=True, slots=True)
class Rendition:
    """One published file of an illustration: its WebP bytes, its size and what it is."""

    data: bytes = field(repr=False)
    width: int
    height: int
    label: str = ""
    """``""`` for the master, ``w<width>`` for a width variant, the crop's name for a crop:
    the suffix of the file name (``hero-<h>-w960.webp``, ``hero-<h>-16x9.webp``)."""
    crop: AssetCrop | None = None


def _rounded(numerator: int, denominator: int) -> int:
    """``numerator / denominator`` rounded half up, at least 1 (integers only)."""
    return max(1, (2 * numerator + denominator) // (2 * denominator))


def _crop_box(width: int, height: int, ratio: tuple[int, int]) -> tuple[int, int, int, int]:
    """The largest centred box of aspect ratio ``ratio`` inside ``width`` x ``height``."""
    ratio_w, ratio_h = ratio
    if width * ratio_h > height * ratio_w:  # wider than the ratio: the full height
        box_w, box_h = max(1, height * ratio_w // ratio_h), height
    else:
        box_w, box_h = width, max(1, width * ratio_h // ratio_w)
    left, top = (width - box_w) // 2, (height - box_h) // 2
    return left, top, left + box_w, top + box_h


def _fit(width: int, height: int, limit: tuple[int, int]) -> tuple[int, int]:
    """``width`` x ``height`` scaled down (never up) to fit inside ``limit``, aspect kept."""
    max_w, max_h = limit
    if width <= max_w and height <= max_h:
        return width, height
    if max_w * height <= max_h * width:  # the width is what limits
        return max_w, min(max_h, _rounded(height * max_w, width))
    return min(max_w, _rounded(width * max_h, height)), max_h


def _scaled(image: Image.Image, size: tuple[int, int]) -> Image.Image:
    """``image`` resampled to ``size`` with Lanczos (Pillow types ``size`` with numpy, which is
    not installed: hence the ignore)."""
    return image.resize(size, Image.Resampling.LANCZOS)  # pyright: ignore[reportUnknownMemberType]


def _encode(image: Image.Image) -> bytes:
    out = io.BytesIO()
    image.save(out, format="WEBP", quality=WEBP_QUALITY, method=WEBP_METHOD, xmp=AI_XMP)
    return out.getvalue()


def _decode(data: bytes) -> Image.Image:
    """The master's pixels as RGB, or RGBA when it has transparency."""
    try:
        with Image.open(io.BytesIO(data), formats=["WEBP", "PNG", "JPEG"]) as image:
            width, height = image.size
            if not (0 < width <= MAX_SIDE and 0 < height <= MAX_SIDE):
                raise UnusableMaster("media_too_large")
            image.load()
            alpha = image.mode in ("RGBA", "LA", "PA", "RGBa", "La") or "transparency" in image.info
            mode = "RGBA" if alpha else "RGB"
            return image.convert(mode) if image.mode != mode else image.copy()
    except UnusableMaster:
        raise
    except (Image.DecompressionBombError, Image.DecompressionBombWarning):
        raise UnusableMaster("media_too_large") from None
    except (UnidentifiedImageError, OSError, ValueError, SyntaxError):
        raise UnusableMaster("media_type") from None


def render_illustration(data: bytes, *, hero: bool) -> tuple[Rendition, ...]:
    """Every published file of the illustration whose stored master is ``data``: the master,
    then its width variants (narrowest first), then, for the ``hero``, its crops in
    :data:`HERO_CROPS` order. Raises :class:`UnusableMaster`."""
    pixels = _decode(data)
    width, height = pixels.size
    renditions = [Rendition(_encode(pixels), width, height)]
    for target in HERO_WIDTHS if hero else INLINE_WIDTHS:
        if target >= width:
            continue  # never upscaled; the full width is the master itself
        size = (target, _rounded(height * target, width))
        renditions.append(Rendition(_encode(_scaled(pixels, size)), *size, label=f"w{target}"))
    if hero:
        for spec in HERO_CROPS:
            cut = pixels.crop(_crop_box(width, height, spec.ratio))
            size = _fit(cut.width, cut.height, spec.size)
            if size != cut.size:
                cut = _scaled(cut, size)
            renditions.append(Rendition(_encode(cut), *size, label=spec.name, crop=spec.name))
    return tuple(renditions)
