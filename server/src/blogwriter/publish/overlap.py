"""Overlap between an article and the live articles, checked before its first publish.

A blog that keeps writing about one field drifts into pieces that answer the same question
twice. Search engines then see two pages competing for one query, and a burst of near-copies
reads as scaled content. So before an article first goes live it is compared with every live
``published-blogs`` document on what readers and search engines see first:

- **title and slug**: the words of the title and of the slug;
- **section headings**: the words of the H2 headings (the body's ``##`` headings; a live
  document's level-2 ``toc`` entries).

Words are lowercased and split at anything that is not a letter or a digit, then lightly stemmed
(plurals and ``-ing``, ``-ed``, ``-ion``, ``-ment``, a final ``e``: "blocking", "blocks" and
"blocked" are one word). English stopwords and formula words are dropped
(:data:`FORMULA_WORDS`: "prove", "test", "before", "after", "how", "what" and the other words of
the house style's recurring titles and sections, such as "Monday checklist" or "Community
perspectives").

Each article is one vector: a title or slug word weighs :data:`TITLE_WEIGHT` times a heading
word, and every word is weighted by its rarity among the compared articles (smoothed inverse
document frequency over the live articles plus this one), so the words the whole blog uses
("agent", "tool", "MCP") count for little and the ones that name the subject ("Defender",
"egress", "cutoff") for a lot. Two articles overlap when the cosine of their vectors is at least
:data:`OVERLAP_THRESHOLD`.

Calibrated on the 22 live articles of 2026-11-30 (``tests/publish/data/overlap-live.json``):
the three overlaps the owner found score 0.30 to 0.45, one more pair about the same product
feature (Entra Global Secure Access) 0.36, and every other pair at most 0.25.

**Live** means ``status: published``, or a legacy v1 document (no ``schemaVersion``: the
portfolio still renders those; they have no ``toc``, so only their title and slug count).
Redirect stubs, tombstones and the article's own slugs are left out.

Where it applies (:func:`first_publish`): gate 4 reports each overlap as a blocking, overridable
``overlap-live-article`` finding (:func:`overlap_findings`, ``ref``: the live slug, or a stand-in
for a legacy id that cannot be a ref: :func:`overlap_ref`), and the publish job checks again
before a first publish, since articles may have gone live after the gates ran, and compares the
other first publishes under way too, through the words their reservations keep
(:mod:`blogwriter.publish.rate`: one serialized step with the rate guard). It holds
(``overlap_live_article``) unless an override of gate 4 covers every overlap
(:func:`acknowledged_overlaps`). Pure and CPU-bound except :func:`read_live_articles`.
"""

from __future__ import annotations

import math
import re
from collections import Counter
from collections.abc import Collection, Iterable, Mapping, Sequence
from dataclasses import dataclass
from typing import Any, Final, cast

from markdown_it.token import Token

from blogwriter.db import Store
from blogwriter.domain.articles import Article, GateName, GateReport
from blogwriter.domain.base import sha256_hex
from blogwriter.domain.common import FINDING_REF_PATTERN, Finding
from blogwriter.publish.parser import dialect_parser
from blogwriter.publish.published import PUBLISHED_CONTAINER

__all__ = [
    "FINDING_CODE",
    "FORMULA_WORDS",
    "MAX_OVERLAPS",
    "OVERLAP_THRESHOLD",
    "STOPWORDS",
    "TITLE_WEIGHT",
    "Compared",
    "LiveArticle",
    "Overlap",
    "Terms",
    "acknowledged_overlaps",
    "article_headings",
    "article_overlaps",
    "article_terms",
    "compare",
    "find_overlaps",
    "first_publish",
    "live_articles",
    "overlap_findings",
    "overlap_ref",
    "own_slugs",
    "read_live_articles",
    "words",
]

OVERLAP_THRESHOLD: Final = 0.27
"""Cosine similarity at or above which two articles overlap."""
TITLE_WEIGHT: Final = 3.0
"""How much more a title or slug word counts than a heading word."""
MAX_OVERLAPS: Final = 10
"""The most overlapping live articles reported (the most similar first)."""
FINDING_CODE: Final = "overlap-live-article"
"""Gate 4's finding for an overlap (blocking, overridable; ``ref``: the live article's slug)."""

_STOPWORD_TEXT: Final = """
    a about above across after again against all also am an and any are as at be because been
    being below between both but by can cannot could did do does doing done down during each
    either even every few for from further get gets got had has have having he her here hers him
    his i if in into is it its itself just less like may me might more most much must my no nor
    not now of off on once one only or other our ours out over own per same she should so some
    still such than that the their theirs them then there these they this those through to too
    two under until up upon us very via was we were when where whether which while who whom
    whose why will with within without would yet you your yours
"""
STOPWORDS: Final = frozenset(_STOPWORD_TEXT.split())
"""English function words."""

FORMULA_WORDS: Final = frozenset(
    {
        # The owner's list.
        "prove",
        "test",
        "before",
        "after",
        "how",
        "what",
        # Recurring sections: "In short", "Community perspectives", "Pitfalls", "References",
        # "Monday checklist", "Threat model", the release status (GA or preview), first steps.
        "short",
        "summary",
        "overview",
        "conclusion",
        "community",
        "perspective",
        "pitfall",
        "reference",
        "monday",
        "checklist",
        "threat",
        "model",
        "release",
        "status",
        "ga",
        "preview",
        "first",
        "next",
        "start",
        "step",
        # Recurring verbs and nouns of the house style's titles and headings.
        "make",
        "set",
        "run",
        "check",
        "use",
        "verify",
        "configure",
        "review",
        "decide",
        "separate",
        "separately",
        "rehearse",
        "drill",
        "pilot",
        "rollout",
        "enforce",
        "gate",
        "gating",
        "production",
        "go",
        "live",
    }
)
"""Words the house style puts in titles and headings whatever the subject (dropped with their
stems)."""

_WORD_RE: Final = re.compile(r"[^\W_]+")
_REF_RE: Final = re.compile(FINDING_REF_PATTERN)
_SUFFIXES: Final = ("ments", "ment", "ings", "ing", "ions", "ion", "ies", "ied", "ed", "es", "s")
_KEEP_FINAL_S: Final = ("ss", "us", "is")


def _stem(word: str) -> str:
    """A light, deterministic stemmer: enough for inflected heading words to meet."""
    if len(word) <= 3:
        return word
    for suffix in _SUFFIXES:
        if not word.endswith(suffix):
            continue
        stem = word[: -len(suffix)]
        if suffix in ("ies", "ied"):
            if len(stem) >= 2:
                word = stem + "y"
                break
            continue
        if suffix == "s":
            if not word.endswith(_KEEP_FINAL_S) and len(stem) >= 3:
                word = stem
            break
        if len(stem) >= 4:
            word = stem
            break
    if len(word) > 4 and word.endswith("e"):
        word = word[:-1]
    return word


_DROPPED: Final = frozenset({*STOPWORDS, *FORMULA_WORDS, *(_stem(word) for word in FORMULA_WORDS)})


def words(text: str) -> list[str]:
    """The compared words of ``text`` (stems; stopwords and formula words dropped), in order."""
    found: list[str] = []
    for raw in _WORD_RE.findall(text.lower()):
        if raw in _DROPPED:
            continue
        stem = _stem(raw)
        if stem not in _DROPPED:
            found.append(stem)
    return found


# --------------------------------------------------------------------------------------------
# The articles
# --------------------------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class Terms:
    """What the comparison reads of an article: the words of its title and slug (each weighs
    :data:`TITLE_WEIGHT`) and the words of its H2 headings (:func:`words`)."""

    title: frozenset[str]
    headings: frozenset[str]

    @classmethod
    def of(cls, title: str | None, slug: str | None, headings: Iterable[str]) -> Terms:
        return cls(
            title=frozenset({*words(title or ""), *words((slug or "").replace("-", " "))}),
            headings=frozenset(word for heading in headings for word in words(heading)),
        )


@dataclass(frozen=True, slots=True)
class Compared:
    """An article compared with: its slug, its title (``""`` when not known: a first publish
    under way is compared through the words its reservation keeps) and its words."""

    slug: str
    title: str
    terms: Terms


@dataclass(frozen=True, slots=True)
class LiveArticle:
    """What the comparison reads of a live document."""

    slug: str
    title: str
    headings: tuple[str, ...] = ()
    """Its H2 headings, in order."""

    def compared(self) -> Compared:
        return Compared(self.slug, self.title, Terms.of(self.title, self.slug, self.headings))


@dataclass(frozen=True, slots=True)
class Overlap:
    """A live article the compared one overlaps."""

    slug: str
    title: str
    similarity: float


def first_publish(article: Article) -> bool:
    """Whether publishing ``article`` would be its first publication (never written to the
    site: republishes, corrections and articles that were unpublished are not)."""
    return article.publish.published_at is None


def own_slugs(article: Article) -> frozenset[str]:
    """The slugs whose documents are (or will be) the article's own."""
    slugs = {*article.publish.previous_slugs}
    for slug in (article.meta.slug, article.publish.slug):
        if slug is not None:
            slugs.add(slug)
    return frozenset(slugs)


def _live(doc: Mapping[str, Any]) -> bool:
    if "schemaVersion" not in doc:
        return True  # a legacy v1 document: the portfolio renders it
    return doc.get("status") == "published"


def _toc_headings(toc: object) -> tuple[str, ...]:
    if not isinstance(toc, list):
        return ()
    headings: list[str] = []
    for entry in cast(list[object], toc):
        if not isinstance(entry, dict):
            continue
        item = cast(dict[str, object], entry)
        text = item.get("text")
        if item.get("level") == 2 and isinstance(text, str):
            headings.append(text)
    return tuple(headings)


def live_articles(
    docs: Iterable[Mapping[str, Any]], *, exclude: Collection[str] = ()
) -> list[LiveArticle]:
    """The live articles among ``published-blogs`` documents (whole or projected to ``slug``,
    ``title``, ``status``, ``schemaVersion`` and ``toc``), minus the slugs in ``exclude``."""
    found: list[LiveArticle] = []
    for doc in docs:
        slug = doc.get("slug", doc.get("id"))
        if not isinstance(slug, str) or slug in exclude or not _live(doc):
            continue
        title = doc.get("title")
        found.append(
            LiveArticle(
                slug=slug,
                title=title if isinstance(title, str) else "",
                headings=_toc_headings(doc.get("toc")),
            )
        )
    return found


async def read_live_articles(store: Store, *, exclude: Collection[str] = ()) -> list[LiveArticle]:
    """The live articles of ``published-blogs`` (only the compared fields are read)."""
    docs = await store.find(
        PUBLISHED_CONTAINER, fields=["slug", "title", "status", "schemaVersion", "toc"]
    )
    return live_articles((doc.body for doc in docs), exclude=exclude)


def _inline_text(children: Sequence[Token] | None) -> str:
    """A heading's text as the renderer writes it into ``toc`` (no link targets, no markup)."""
    parts: list[str] = []
    for child in children or ():
        if child.type in ("text", "code_inline", "text_special"):
            parts.append(child.content)
        elif child.type in ("softbreak", "hardbreak"):
            parts.append(" ")
        elif child.type == "image":
            parts.append(_inline_text(child.children))
    return "".join(parts)


def article_headings(markdown: str) -> list[str]:
    """The H2 headings of an article-dialect body, in order (none from citation definitions)."""
    tokens = dialect_parser().parse(markdown, {})
    headings: list[str] = []
    in_footnotes = False
    for index, token in enumerate(tokens):
        if token.type == "footnote_block_open":
            in_footnotes = True
        elif token.type == "footnote_block_close":
            in_footnotes = False
        elif token.type == "heading_open" and token.tag == "h2" and not in_footnotes:
            inline = tokens[index + 1] if index + 1 < len(tokens) else None
            if inline is not None and inline.type == "inline":
                headings.append(_inline_text(inline.children).strip())
    return headings


# --------------------------------------------------------------------------------------------
# The comparison
# --------------------------------------------------------------------------------------------


def _bag(terms: Terms) -> dict[str, float]:
    bag = dict.fromkeys(terms.title, TITLE_WEIGHT)
    for word in terms.headings:
        bag[word] = bag.get(word, 0.0) + 1.0
    return bag


def _cosine(first: Mapping[str, float], second: Mapping[str, float]) -> float:
    dot = sum(weight * second[word] for word, weight in first.items() if word in second)
    norm = math.sqrt(sum(w * w for w in first.values())) * math.sqrt(
        sum(w * w for w in second.values())
    )
    return dot / norm if norm else 0.0


def compare(
    own: Terms, others: Sequence[Compared], *, threshold: float = OVERLAP_THRESHOLD
) -> list[Overlap]:
    """The articles among ``others`` that an article with the words ``own`` overlaps, the most
    similar first, at most :data:`MAX_OVERLAPS` (a word's rarity is counted over ``own`` and
    ``others``). ``others`` must not hold the article's own documents."""
    mine = _bag(own)
    bags = [_bag(item.terms) for item in others]
    count = len(bags) + 1
    frequency: Counter[str] = Counter(mine.keys())
    for bag in bags:
        frequency.update(bag.keys())
    idf = {word: math.log((count + 1) / (seen + 1)) + 1.0 for word, seen in frequency.items()}

    def weighted(bag: Mapping[str, float]) -> dict[str, float]:
        return {word: weight * idf[word] for word, weight in bag.items()}

    vector = weighted(mine)
    found: list[Overlap] = []
    for item, bag in zip(others, bags, strict=True):
        similarity = _cosine(vector, weighted(bag))
        if similarity >= threshold:
            found.append(Overlap(slug=item.slug, title=item.title, similarity=similarity))
    found.sort(key=lambda overlap: (-overlap.similarity, overlap.slug))
    return found[:MAX_OVERLAPS]


def find_overlaps(
    title: str | None,
    slug: str | None,
    headings: Iterable[str],
    live: Sequence[LiveArticle],
    *,
    threshold: float = OVERLAP_THRESHOLD,
) -> list[Overlap]:
    """The live articles an article (``title``, ``slug``, H2 ``headings``) overlaps, the most
    similar first, at most :data:`MAX_OVERLAPS`. ``live`` must not hold the article's own
    documents."""
    others = [item.compared() for item in live]
    return compare(Terms.of(title, slug, headings), others, threshold=threshold)


def article_terms(article: Article) -> Terms:
    """The words of ``article`` as it is now (CPU-bound: it parses the Markdown)."""
    meta = article.meta
    return Terms.of(meta.title, meta.slug, article_headings(article.markdown))


def article_overlaps(article: Article, live: Sequence[LiveArticle]) -> list[Overlap]:
    """:func:`find_overlaps` for ``article`` as it is now (CPU-bound: call it in a thread)."""
    return compare(article_terms(article), [item.compared() for item in live])


# --------------------------------------------------------------------------------------------
# Gate 4 and the publish check
# --------------------------------------------------------------------------------------------


def overlap_ref(slug: str) -> str:
    """The ``ref`` of an overlap with ``slug``: the slug itself (contract slugs always fit
    :data:`~blogwriter.domain.common.FINDING_REF_PATTERN`), or for a legacy id that cannot be a
    ref (a space, a quote, a non-ASCII letter, over 200 characters) a stable stand-in,
    ``slug-sha256-<32 hex>``, so the owner's override of gate 4 can cover that overlap too (the
    message names the id)."""
    if _REF_RE.fullmatch(slug):
        return slug
    return f"slug-sha256-{sha256_hex(slug)[:32]}"


def _finding(overlap: Overlap) -> Finding:
    title = overlap.title or overlap.slug
    return Finding(
        code=FINDING_CODE,
        severity="block",
        message=(
            f'Overlaps the live article "{title}" (/blog/{overlap.slug}): title, slug and '
            f"headings are {overlap.similarity:.2f} similar (limit {OVERLAP_THRESHOLD:.2f}). "
            "Merge the two, give this one a clearly different angle, or override with a reason."
        )[:500],
        ref=overlap_ref(overlap.slug),
        overridable=True,
    )


def overlap_findings(article: Article, live: Sequence[LiveArticle]) -> list[Finding]:
    """Gate 4's findings: one per live article ``article`` overlaps, before its first publish
    (none for eval articles or articles that were published before). CPU-bound."""
    if article.purpose == "eval" or not first_publish(article):
        return []
    return [_finding(overlap) for overlap in article_overlaps(article, live)]


def acknowledged_overlaps(report: GateReport | None) -> frozenset[str]:
    """The refs (:func:`overlap_ref`) of the overlaps the owner overrode gate 4 for (its
    ``overlap-live-article`` findings, when the gate is overridden): the publish check lets
    those overlaps through."""
    result = report.result(GateName.ORIGINALITY) if report is not None else None
    if result is None or result.override is None:
        return frozenset()
    return frozenset(
        finding.ref
        for finding in result.findings
        if finding.code == FINDING_CODE and finding.ref is not None
    )
