"""Illustrations travel to the portfolio as renditions of their stored master: the chosen hero
becomes ``heroImage`` (its quality 78 master) instead of the typographic card, with narrower
copies and 16:9, 4:3 and 1:1 crops; an inserted image's master replaces its
``/api/media/...`` source (the master's size on the ``<img>``, its caption as the title) and its
narrower copies are listed too; every file is in ``assets`` with its size and what it is a
rendition of, and ``og:image`` stays the 1200x630 card. A second publish of the same article
writes nothing new. Approval covers both: the insert changes the content hash the gates and the
approval use, and the hero choice changes the etag the approve route takes."""

from __future__ import annotations

import io
import re
from datetime import UTC, datetime
from typing import Any, Final

import pytest
from PIL import Image

from blogwriter.articles import (
    StaleArticle,
    attach_illustrations,
    choose_hero,
    insert_illustration,
)
from blogwriter.core.errors import ProblemError
from blogwriter.domain.articles import Article, Illustration
from blogwriter.domain.base import sha256_hex, to_iso
from blogwriter.domain.compose import compose_document
from blogwriter.domain.docstore import read_doc, update_doc
from blogwriter.domain.settings import BrandKit, PillarSettings
from blogwriter.domain.states import ArticleStatus, WriterConflict
from blogwriter.domain.testing import FakeServices, make_services
from blogwriter.illustrations.steps import reencode_illustration
from blogwriter.illustrations.testing import METADATA_MARKER, generated_png
from blogwriter.publish import assets as assets_module
from blogwriter.publish.approval import approve
from blogwriter.publish.assets import (
    AssetError,
    PreparedAssets,
    hero_alt,
    prepare_assets,
    render_published,
)
from blogwriter.publish.contract import validate_published_doc
from blogwriter.publish.document import PublishedImage, build_published_document
from blogwriter.publish.models import ApproveIn
from blogwriter.publish.renderer import render_article
from blogwriter.publish.renditions import AI_XMP, Rendition, UnusableMaster, render_illustration
from blogwriter.publish.testing import IMAGE_SRC, SITE, seed_article
from blogwriter.storage import store_media

T0 = datetime(2026, 11, 26, 12, 0, tzinfo=UTC)
SLUG = "scope-every-tool-call"
MEDIA: Final = f"/blog-media/{SLUG}"
INLINE_CAPTION: Final = 'One step at a time: the "scope" of a single call.'
RENDITION_FILE: Final = re.compile(
    r"(hero|img)-[0-9a-f]{16}(?:-(?:w640|w960|w1200|w480|w768|16x9|4x3|1x1))?\.webp"
)


@pytest.fixture
def services() -> FakeServices:
    return make_services()


async def candidate(
    services: FakeServices,
    article: Article,
    color: str,
    size: tuple[int, int],
    alt: str,
    caption: str | None = None,
) -> Illustration:
    assert services.blobs is not None
    data, width, height = reencode_illustration(generated_png(color, size), max_pixels=12_000_000)
    ref = await store_media(
        services.blobs,
        data,
        role="image",
        area="articles",
        owner_id=article.id,
        content_type="image/webp",
        now=services.clock.now(),
        width=width,
        height=height,
        alt_text=alt,
    )
    return Illustration(
        id=Illustration.id_for(ref.sha256),
        role="hero" if size[0] > size[1] else "inline",
        media=ref,
        alt_text=alt,
        caption=caption,
        prompt_summary="Each tool call gets its own small key",
        job_id="illustrations-test-1",
        created_at=to_iso(T0),
    )


async def illustrated(services: FakeServices) -> tuple[Article, Illustration, Illustration]:
    """A publishable article whose hero and one inline image are illustrations at the sizes
    ``gpt-image-2`` makes them (1536x1024 and 1024x1024), both with a caption."""
    seeded = await seed_article(services)
    hero = await candidate(
        services,
        seeded,
        "#335577",
        (1536, 1024),
        "Small glass keys in a row",
        "Each tool call gets a key that opens one door.",
    )
    inline = await candidate(
        services, seeded, "#446688", (1024, 1024), "One lit step in the dark", INLINE_CAPTION
    )
    attached = await attach_illustrations(
        services.store, seeded.id, [hero, inline], now=services.clock.now()
    )
    chosen = await choose_hero(
        services.store, seeded.id, hero.id, if_match=attached.etag, now=services.clock.now()
    )
    saved = await insert_illustration(
        services.store,
        seeded.id,
        inline.id,
        heading="What to do next",
        if_match=chosen.etag,
        now=services.clock.now(),
    )
    return saved.stored.doc, hero, inline


async def prepared_for(services: FakeServices, article: Article) -> PreparedAssets:
    assert services.blobs is not None
    assert services.render is not None
    document = compose_document(article.meta, article.markdown)
    return await prepare_assets(
        article,
        first_pass=render_article(document),
        blobs=services.blobs,
        render=services.render,
        brand=BrandKit.default(to_iso(T0)).model_copy(update={"author_name": "Test Author"}),
        pillars=PillarSettings.default(to_iso(T0)),
    )


async def published(services: FakeServices, article: Article) -> dict[str, Any]:
    prepared = await prepared_for(services, article)
    document = compose_document(article.meta, article.markdown)
    rendered = render_published(document, prepared)
    hero = prepared.hero
    doc = build_published_document(
        article,
        rendered,
        prepared.assets,
        now=T0,
        site_origin=SITE,
        hero=PublishedImage(hero.url, hero.width, hero.height, hero_alt(article, prepared)),
        markdown=document,
    )
    assert validate_published_doc(doc, now=T0) == []
    return doc


def listed(prefix: str, renditions: tuple[Rendition, ...]) -> list[dict[str, Any]]:
    """The ``assets`` entries of an illustration's renditions: each file named by the hash of
    its own bytes, the master first, every other one naming it in ``variantOf``."""
    entries: list[dict[str, Any]] = []
    for item in renditions:
        digest = sha256_hex(item.data)
        file = f"{prefix}-{digest[:16]}{f'-{item.label}' if item.label else ''}.webp"
        entry: dict[str, Any] = {
            "path": f"{MEDIA}/{file}",
            "blob": f"{SLUG}/{file}",
            "sha256": digest,
            "width": item.width,
            "height": item.height,
        }
        if item.label:
            entry["variantOf"] = entries[0]["path"]
        if item.crop is not None:
            entry["crop"] = item.crop
        entries.append(entry)
    return entries


async def test_the_hero_and_an_inserted_image_are_published_as_renditions(
    services: FakeServices,
) -> None:
    article, hero, inline = await illustrated(services)
    doc = await published(services, article)
    assert services.blobs is not None
    hero_master, _ = services.blobs.blobs[("media", hero.media.name)]
    inline_master, _ = services.blobs.blobs[("media", inline.media.name)]
    hero_files = render_illustration(hero_master, hero=True)
    inline_files = render_illustration(inline_master, hero=False)
    hero_assets, inline_assets = listed("hero", hero_files), listed("img", inline_files)

    assets: list[dict[str, Any]] = doc["assets"]
    kinds = [asset["path"].rsplit("/", 1)[1].split("-")[0] for asset in assets]
    assert kinds == ["diagram", "og", *["hero"] * 7, "img", *["img"] * 3]
    assert assets[2:9] == hero_assets
    assert assets[10:] == inline_assets
    assert [(a["width"], a["height"], a.get("crop")) for a in hero_assets] == [
        (1536, 1024, None),
        (640, 427, None),
        (960, 640, None),
        (1200, 800, None),
        (1536, 864, "16x9"),
        (1365, 1024, "4x3"),
        (1024, 1024, "1x1"),
    ]
    sizes = [(entry["width"], entry["height"]) for entry in inline_assets]
    assert sizes == [(1024, 1024), (480, 480), (768, 768)]
    for entry in hero_assets + inline_assets:
        assert RENDITION_FILE.fullmatch(entry["path"].rsplit("/", 1)[1])
    for entry, item in zip(hero_assets + inline_assets, hero_files + inline_files, strict=True):
        stored, content_type = services.blobs.blobs[("published", entry["blob"])]
        assert (stored, content_type) == (item.data, "image/webp")
        assert AI_XMP in stored
    # The other files are copied as they were: no tag, no size, no rendition.
    upload = assets[9]
    assert set(upload) == {"path", "blob", "sha256"}
    upload_bytes, _ = services.blobs.blobs[("published", upload["blob"])]
    assert AI_XMP not in upload_bytes

    assert doc["heroImage"] == {
        "url": hero_assets[0]["path"],
        "alt": "Small glass keys in a row",
        "width": 1536,
        "height": 1024,
    }
    assert all(entry["variantOf"] == doc["heroImage"]["url"] for entry in hero_assets[1:])
    og = doc["ogImage"]
    assert og["url"].startswith(f"{MEDIA}/og-")
    assert (og["width"], og["height"]) == (1200, 630)
    html = doc["htmlContent"]
    assert (
        f'<img src="{inline_assets[0]["path"]}" alt="One lit step in the dark" '
        'title="One step at a time: the &quot;scope&quot; of a single call." '
        'width="1024" height="1024">' in html
    )
    assert "/api/media/" not in html
    assert IMAGE_SRC not in html


async def test_a_second_publish_writes_nothing_new(services: FakeServices) -> None:
    article, _, _ = await illustrated(services)
    assert services.blobs is not None
    first = await prepared_for(services, article)
    written = dict(services.blobs.blobs)
    again = await prepared_for(services, article)
    assert again == first
    assert services.blobs.blobs == written  # the same names hold the same bytes
    assert PreparedAssets.from_json(first.to_json()) == first  # the upsert step reads it back
    dumped = [asset.model_dump(mode="json") for asset in first.assets]
    assert set(dumped[0]) == {"path", "blob", "sha256"}  # the diagram: unset fields left out
    assert {key for entry in dumped for key in entry} == {
        "path",
        "blob",
        "sha256",
        "width",
        "height",
        "variantOf",
        "crop",
    }


async def test_an_original_is_never_published(services: FakeServices) -> None:
    """The provider's PNG (metadata included) stays private: a body image that names it is
    published as its illustration's renditions, from the stored master."""
    article, _, inline = await illustrated(services)
    assert services.blobs is not None
    provider_png = generated_png("#446688", (1024, 1024))
    original = await store_media(
        services.blobs,
        provider_png,
        role="image",
        area="articles",
        owner_id=article.id,
        content_type="image/png",
        now=services.clock.now(),
        width=1024,
        height=1024,
    )

    def name_the_original(doc: Article) -> Article:
        illustrations = [
            item.model_copy(update={"original": original}) if item.id == inline.id else item
            for item in doc.illustrations
        ]
        body = doc.markdown.replace(inline.media.url, original.url)
        return doc.model_copy(update={"illustrations": illustrations, "markdown": body})

    await update_doc(services.store, Article, article.id, name_the_original)
    changed = (await read_doc(services.store, Article, article.id)).doc
    assert original.url in changed.markdown
    doc = await published(services, changed)
    inline_master, _ = services.blobs.blobs[("media", inline.media.name)]
    master = listed("img", render_illustration(inline_master, hero=False))[0]
    assert f'<img src="{master["path"]}" alt="One lit step in the dark"' in doc["htmlContent"]
    for (container, _), (data, _) in services.blobs.blobs.items():
        if container == "published":
            assert METADATA_MARKER.encode() not in data
            assert data != provider_png


async def test_a_hero_that_names_the_original_is_published_from_the_master(
    services: FakeServices,
) -> None:
    """A hero media naming the provider's PNG (never published) gets the same renditions as
    one naming the stored master."""
    article, hero, _ = await illustrated(services)
    assert services.blobs is not None
    provider_png = generated_png("#335577", (1536, 1024))
    original = await store_media(
        services.blobs,
        provider_png,
        role="image",
        area="articles",
        owner_id=article.id,
        content_type="image/png",
        now=services.clock.now(),
        width=1536,
        height=1024,
    )

    def hero_names_the_original(doc: Article) -> Article:
        illustrations = [
            item.model_copy(update={"original": original}) if item.id == hero.id else item
            for item in doc.illustrations
        ]
        named = original.model_copy(update={"role": "hero_image", "alt_text": hero.alt_text})
        media = [named if item.role == "hero_image" else item for item in doc.media]
        return doc.model_copy(update={"illustrations": illustrations, "media": media})

    await update_doc(services.store, Article, article.id, hero_names_the_original)
    changed = (await read_doc(services.store, Article, article.id)).doc
    hero_media = changed.hero_media()
    assert hero_media is not None
    assert hero_media.name == original.name
    doc = await published(services, changed)
    hero_master, _ = services.blobs.blobs[("media", hero.media.name)]
    renditions = listed("hero", render_illustration(hero_master, hero=True))
    assert doc["heroImage"]["url"] == renditions[0]["path"]
    assert doc["heroImage"]["alt"] == "Small glass keys in a row"
    assert [asset for asset in doc["assets"] if "/hero-" in asset["path"]] == renditions
    for (container, _), (data, _) in services.blobs.blobs.items():
        if container == "published":
            assert data != provider_png


@pytest.mark.parametrize("role", ["hero", "inline"])
async def test_an_illustration_whose_bytes_changed_is_refused(
    services: FakeServices, role: str
) -> None:
    article, hero, inline = await illustrated(services)
    assert services.blobs is not None
    master = hero if role == "hero" else inline
    data, content_type = services.blobs.blobs[("media", master.media.name)]
    with Image.open(io.BytesIO(data)) as image:
        size = image.size
    tampered = generated_png("#000000", size)
    services.blobs.blobs[("media", master.media.name)] = (tampered, content_type)
    with pytest.raises(AssetError) as caught:
        await prepared_for(services, article)
    assert caught.value.code == "media_integrity"


async def test_a_master_that_cannot_be_used_is_refused_with_its_code(
    services: FakeServices, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A master that matches its hash but cannot be decoded (or is too large) is an
    :class:`AssetError` with the master's code, never an unexpected error."""
    article, _, inline = await illustrated(services)
    assert services.blobs is not None
    garbage = b"RIFF\x10\x00\x00\x00WEBPVP8 \x04\x00\x00\x00junk"
    services.blobs.blobs[("media", inline.media.name)] = (garbage, "image/webp")

    def recorded_as_garbage(doc: Article) -> Article:
        media = inline.media.model_copy(update={"sha256": sha256_hex(garbage)})
        illustrations = [
            item.model_copy(update={"media": media}) if item.id == inline.id else item
            for item in doc.illustrations
        ]
        return doc.model_copy(update={"illustrations": illustrations})

    await update_doc(services.store, Article, article.id, recorded_as_garbage)
    unreadable = (await read_doc(services.store, Article, article.id)).doc
    with pytest.raises(AssetError) as caught:
        await prepared_for(services, unreadable)
    assert caught.value.code == "media_type"

    def too_large(data: bytes, *, hero: bool) -> tuple[Rendition, ...]:
        raise UnusableMaster("media_too_large")

    monkeypatch.setattr(assets_module, "render_illustration", too_large)
    with pytest.raises(AssetError) as caught:
        await prepared_for(services, article)
    assert caught.value.code == "media_too_large"


async def test_approval_covers_the_inserted_image_and_the_hero(services: FakeServices) -> None:
    seeded = await seed_article(services)
    hero = await candidate(services, seeded, "#335577", (96, 64), "Small glass keys in a row")
    inline = await candidate(services, seeded, "#446688", (64, 64), "One lit step in the dark")
    attached = await attach_illustrations(
        services.store, seeded.id, [hero, inline], now=services.clock.now()
    )
    chosen = await choose_hero(
        services.store, seeded.id, hero.id, if_match=attached.etag, now=services.clock.now()
    )
    with pytest.raises(StaleArticle):  # an approval of the page before the hero choice
        await approve(
            services, seeded.id, if_match=attached.etag, request=ApproveIn(), mode="approve"
        )
    saved = await insert_illustration(
        services.store,
        seeded.id,
        inline.id,
        heading="What to do next",
        if_match=chosen.etag,
        now=services.clock.now(),
    )
    article = saved.stored.doc
    assert article.version == seeded.version + 1
    assert article.compute_sha256() != seeded.compute_sha256()  # the image is content
    with pytest.raises(ProblemError) as stale:  # the gates ran on the body without it
        await approve(
            services, seeded.id, if_match=saved.stored.etag, request=ApproveIn(), mode="approve"
        )
    assert stale.value.code == "report_stale"


async def test_a_hero_choice_is_refused_once_the_article_is_approved(
    services: FakeServices,
) -> None:
    seeded = await seed_article(services, status=ArticleStatus.APPROVED)
    hero = await candidate(services, seeded, "#335577", (96, 64), "Small glass keys in a row")
    attached = await attach_illustrations(
        services.store, seeded.id, [hero], now=services.clock.now()
    )
    with pytest.raises(WriterConflict):
        await choose_hero(
            services.store, seeded.id, hero.id, if_match=attached.etag, now=services.clock.now()
        )
    doc = (await read_doc(services.store, Article, seeded.id)).doc
    assert doc.hero_media() is None
