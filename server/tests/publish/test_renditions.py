"""The published renditions of an AI illustration: a quality 78 / method 6 WebP master at full
size, narrower copies (never upscaled), the hero's centre crops, every file tagged as made by a
trained model (IPTC ``DigitalSourceType`` in XMP) and nothing else, and the same bytes every time
the same master is rendered (a re-render writes nothing new)."""

from __future__ import annotations

import io
import os
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Final

import pytest
from PIL import Image, ImageDraw

from blogwriter.domain.base import sha256_hex
from blogwriter.illustrations.steps import reencode_illustration
from blogwriter.illustrations.testing import METADATA_MARKER, generated_png
from blogwriter.publish.renditions import (
    AI_XMP,
    DIGITAL_SOURCE_TYPE,
    WEBP_METHOD,
    WEBP_QUALITY,
    Rendition,
    UnusableMaster,
    _crop_box,  # pyright: ignore[reportPrivateUsage]
    render_illustration,
)

GREY: Final = (128, 128, 128)
RED: Final = (200, 30, 30)
BLUE: Final = (30, 30, 200)
GREEN: Final = (30, 160, 30)
YELLOW: Final = (220, 200, 30)
IPTC_EXT: Final = "{http://iptc.org/std/Iptc4xmpExt/2008-02-29/}"


def banded_png(width: int, height: int, band: int = 40) -> bytes:
    """A grey PNG with a coloured band on each edge (left red, right blue, top green, bottom
    yellow), so a crop shows which edges it kept."""
    image = Image.new("RGB", (width, height), GREY)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, band - 1, height - 1), fill=RED)
    draw.rectangle((width - band, 0, width - 1, height - 1), fill=BLUE)
    draw.rectangle((0, 0, width - 1, band - 1), fill=GREEN)
    draw.rectangle((0, height - band, width - 1, height - 1), fill=YELLOW)
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def master(width: int, height: int) -> bytes:
    """The stored master of a generated image this size (what Blob ``media`` holds)."""
    data, _, _ = reencode_illustration(banded_png(width, height), max_pixels=12_000_000)
    return data


def chunks(data: bytes) -> list[tuple[bytes, bytes]]:
    """``(id, payload)`` of every chunk of a WebP file (``RIFF`` container)."""
    assert data[:4] == b"RIFF"
    assert data[8:12] == b"WEBP"
    assert int.from_bytes(data[4:8], "little") + 8 == len(data)
    found: list[tuple[bytes, bytes]] = []
    position = 12
    while position + 8 <= len(data):
        kind = data[position : position + 4]
        size = int.from_bytes(data[position + 4 : position + 8], "little")
        found.append((kind, data[position + 8 : position + 8 + size]))
        position += 8 + size + (size % 2)
    assert position == len(data)
    return found


def summary(renditions: tuple[Rendition, ...]) -> list[tuple[str, int, int, str | None]]:
    return [(item.label, item.width, item.height, item.crop) for item in renditions]


def near(pixel: object, color: tuple[int, int, int], tolerance: int = 40) -> bool:
    assert isinstance(pixel, tuple)
    values: tuple[int, ...] = pixel  # pyright: ignore[reportUnknownVariableType]
    return all(abs(a - b) <= tolerance for a, b in zip(values[:3], color, strict=True))


@pytest.fixture(scope="module")
def hero() -> tuple[bytes, tuple[Rendition, ...]]:
    data = master(1536, 1024)
    return data, render_illustration(data, hero=True)


def test_a_hero_has_its_master_three_narrower_copies_and_three_crops(
    hero: tuple[bytes, tuple[Rendition, ...]],
) -> None:
    _, renditions = hero
    assert summary(renditions) == [
        ("", 1536, 1024, None),
        ("w640", 640, 427, None),
        ("w960", 960, 640, None),
        ("w1200", 1200, 800, None),
        ("16x9", 1536, 864, "16x9"),
        ("4x3", 1365, 1024, "4x3"),
        ("1x1", 1024, 1024, "1x1"),
    ]
    for item in renditions:
        with Image.open(io.BytesIO(item.data)) as image:
            assert (image.format, image.mode) == ("WEBP", "RGB")
            assert image.size == (item.width, item.height)


def test_a_body_image_has_its_master_and_two_narrower_copies() -> None:
    renditions = render_illustration(master(1024, 1024), hero=False)
    assert summary(renditions) == [
        ("", 1024, 1024, None),
        ("w480", 480, 480, None),
        ("w768", 768, 768, None),
    ]


def test_nothing_is_upscaled() -> None:
    assert summary(render_illustration(master(1200, 800), hero=True)) == [
        ("", 1200, 800, None),
        ("w640", 640, 427, None),
        ("w960", 960, 640, None),  # 1200 is the master itself
        ("16x9", 1200, 675, "16x9"),
        ("4x3", 1066, 800, "4x3"),
        ("1x1", 800, 800, "1x1"),
    ]
    assert summary(render_illustration(master(96, 64), hero=True)) == [
        ("", 96, 64, None),
        ("16x9", 96, 54, "16x9"),
        ("4x3", 85, 64, "4x3"),
        ("1x1", 64, 64, "1x1"),
    ]
    assert summary(render_illustration(master(64, 64), hero=False)) == [("", 64, 64, None)]
    # A larger master's crops are scaled down to their largest size, the aspect kept.
    big = render_illustration(master(2048, 1366), hero=True)
    assert [(item.width, item.height) for item in big if item.crop] == [
        (1536, 864),
        (1365, 1024),
        (1024, 1024),
    ]


def test_crops_are_centred_and_cut_what_their_ratio_leaves_out(
    hero: tuple[bytes, tuple[Rendition, ...]],
) -> None:
    assert _crop_box(1536, 1024, (16, 9)) == (0, 80, 1536, 944)
    assert _crop_box(1536, 1024, (4, 3)) == (85, 0, 1450, 1024)
    assert _crop_box(1536, 1024, (1, 1)) == (256, 0, 1280, 1024)
    assert _crop_box(1024, 1024, (16, 9)) == (0, 224, 1024, 800)
    _, renditions = hero
    crops = {item.crop: item for item in renditions if item.crop is not None}
    with Image.open(io.BytesIO(crops["16x9"].data)) as wide:  # top and bottom cut away
        assert near(wide.getpixel((20, 432)), RED)
        assert near(wide.getpixel((1515, 432)), BLUE)
        assert near(wide.getpixel((768, 3)), GREY)
        assert near(wide.getpixel((768, 860)), GREY)
    with Image.open(io.BytesIO(crops["4x3"].data)) as classic:  # the sides cut away
        assert near(classic.getpixel((3, 512)), GREY)
        assert near(classic.getpixel((1361, 512)), GREY)
        assert near(classic.getpixel((682, 20)), GREEN)
        assert near(classic.getpixel((682, 1003)), YELLOW)
    with Image.open(io.BytesIO(crops["1x1"].data)) as square:
        assert near(square.getpixel((3, 512)), GREY)
        assert near(square.getpixel((1020, 512)), GREY)
        assert near(square.getpixel((512, 20)), GREEN)
    narrow = next(item for item in renditions if item.label == "w640")
    with Image.open(io.BytesIO(narrow.data)) as small:  # the whole picture, smaller
        assert near(small.getpixel((8, 213)), RED)
        assert near(small.getpixel((631, 213)), BLUE)
        assert near(small.getpixel((320, 8)), GREEN)


def test_every_file_is_a_quality_78_method_6_webp_of_the_master(
    hero: tuple[bytes, tuple[Rendition, ...]],
) -> None:
    data, renditions = hero
    with Image.open(io.BytesIO(data)) as stored:
        expected = io.BytesIO()
        stored.save(expected, format="WEBP", quality=78, method=6, xmp=AI_XMP)
    assert (WEBP_QUALITY, WEBP_METHOD) == (78, 6)
    assert renditions[0].data == expected.getvalue()
    assert renditions[0].data != data  # the stored master is quality 90, without the tag


def test_every_file_says_it_was_made_by_a_trained_model_and_nothing_else(
    hero: tuple[bytes, tuple[Rendition, ...]],
) -> None:
    _, renditions = hero
    for item in renditions:
        found = chunks(item.data)
        assert [kind for kind, _ in found] == [b"VP8X", b"VP8 ", b"XMP "]  # lossy, no alpha
        (xmp,) = [payload for kind, payload in found if kind == b"XMP "]
        assert xmp == AI_XMP
    packet = AI_XMP.decode().split("?>", 1)[1].rsplit("<?xpacket", 1)[0]
    root = ET.fromstring(packet)  # noqa: S314 - our own constant, not untrusted input
    values = [element.text for element in root.iter(f"{IPTC_EXT}DigitalSourceType")]
    assert values == [DIGITAL_SOURCE_TYPE]
    assert DIGITAL_SOURCE_TYPE == (
        "http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"
    )
    texts = [element.text for element in root.iter() if element.text and element.text.strip()]
    assert texts == [DIGITAL_SOURCE_TYPE]  # no prompt, id, model or time


def test_the_masters_own_metadata_never_travels() -> None:
    """Even a master that carried metadata (the stored ones carry none) gives files with only
    the disclosure."""
    with Image.open(io.BytesIO(generated_png(size=(48, 32)))) as provider:
        tagged = io.BytesIO()
        provider.convert("RGB").save(
            tagged, format="WEBP", quality=90, xmp=f"<x>{METADATA_MARKER}</x>".encode()
        )
    for item in render_illustration(tagged.getvalue(), hero=True):
        assert METADATA_MARKER.encode() not in item.data
        assert [payload for kind, payload in chunks(item.data) if kind == b"XMP "] == [AI_XMP]


def test_the_same_master_always_gives_the_same_bytes(
    hero: tuple[bytes, tuple[Rendition, ...]], tmp_path: Path
) -> None:
    data, renditions = hero
    assert render_illustration(data, hero=True) == renditions
    assert render_illustration(bytes(data), hero=True) == renditions
    body = master(1024, 1024)
    assert render_illustration(body, hero=False) == render_illustration(body, hero=False)
    # A fresh process (another hash seed, nothing cached) writes the very same files.
    stored = tmp_path / "master.webp"
    stored.write_bytes(data)
    script = (
        "import hashlib, pathlib, sys\n"
        "from blogwriter.publish.renditions import render_illustration\n"
        "data = pathlib.Path(sys.argv[1]).read_bytes()\n"
        "for item in render_illustration(data, hero=True):\n"
        "    print(item.label or 'master', hashlib.sha256(item.data).hexdigest())\n"
    )
    completed = subprocess.run(  # noqa: S603 - our own interpreter and a fixed script
        [sys.executable, "-c", script, str(stored)],
        capture_output=True,
        text=True,
        timeout=120,
        check=True,
        env={**os.environ, "PYTHONHASHSEED": "4242"},
    )
    expected = [f"{item.label or 'master'} {sha256_hex(item.data)}" for item in renditions]
    assert completed.stdout.strip().splitlines() == expected


def test_transparency_is_kept() -> None:
    image = Image.new("RGBA", (64, 48), (51, 85, 119, 120))
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    data, _, _ = reencode_illustration(buffer.getvalue(), max_pixels=12_000_000)
    for item in render_illustration(data, hero=True):
        with Image.open(io.BytesIO(item.data)) as published:
            assert published.mode == "RGBA"


@pytest.mark.parametrize(
    ("data", "code"),
    [
        (b"not an image", "media_type"),
        (b"RIFF\x10\x00\x00\x00WEBPVP8 \x04\x00\x00\x00junk", "media_type"),
        (b"<svg xmlns='http://www.w3.org/2000/svg'/>", "media_type"),
    ],
)
def test_an_unreadable_master_is_refused(data: bytes, code: str) -> None:
    with pytest.raises(UnusableMaster) as refused:
        render_illustration(data, hero=False)
    assert refused.value.code == code
