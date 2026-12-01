"""The blocklist again, at the moment an article leaves the app (security rule 1.9.5).

Gate 3 checked the article against the blocklist **as it was when the gates ran**; the owner may
add a term later. A gate report is keyed on the content only, so approving, publishing and
previewing re-check the current blocklist on what actually ships. It is deterministic and local
(``domain.confidentiality``): the terms never leave the process, findings name them by id.

- :func:`article_texts`: what an article sends out, by field: the composed document
  (``compose_document``: title, excerpt, slug, tags, series and the body), the search metadata
  (``seo``: not in the document, nor in what gate 3 read), the media alt texts and names, the
  correction notes and the footer disclaimer. The approve route and the ``check``
  step of ``publish.article`` screen it (``check_texts``: ``BlocklistNotConfigured`` when the
  owner never saved the list, ``ConfidentialText`` on a hit).
- :func:`document_texts`: every text value of a built published-blogs document (the HTML as
  text, plus the ``alt`` and ``title`` attribute texts it carries, such as a diagram's alt text
  and caption, which are derived at render time), screened right before the ``upsert`` writes
  it (the brief's citation titles and publishers ship there too).
- :func:`cleared_title`: an article title for a push notice only when the current blocklist
  clears it (else the notice names no title).
- :func:`search_topic_findings`: the employer policy's forbidden topics in the search title and
  description, which are not content (an edit after the gates ran leaves the report valid):
  approving and the in-place refresh of a live article's search metadata (or hero alt text)
  refuse them (422 ``forbidden_topic``) and the ``check`` step holds (``forbidden_topic``),
  unless the owner's override of gate 3 acknowledged that topic (:func:`acknowledged_topics`).
"""

from __future__ import annotations

import html
import re
from collections.abc import Collection, Mapping, Sequence
from typing import Final, cast

from blogwriter.core.errors import JsonValue, ProblemError
from blogwriter.domain.articles import Article, Correction, GateName, GateReport
from blogwriter.domain.common import Finding
from blogwriter.domain.compose import FrontmatterError, MetaIncomplete, compose_document
from blogwriter.domain.confidentiality import (
    FORBIDDEN_TOPIC_CODE,
    blocklist_hit,
    forbidden_topic_findings,
)
from blogwriter.domain.settings import Blocklist, EmployerPolicy

__all__ = [
    "FORBIDDEN_TOPIC_PROBLEM",
    "acknowledged_topics",
    "article_texts",
    "cleared_title",
    "document_texts",
    "forbidden_topic_problem",
    "search_texts",
    "search_topic_findings",
]

FORBIDDEN_TOPIC_PROBLEM: Final = "forbidden_topic"
"""The problem code (422) and the publish job's hold code for a forbidden topic in the search
metadata (:func:`search_topic_findings`)."""

_TAG_RE: Final = re.compile(r"<[^>]*>")
#: ``alt="..."`` / ``title="..."`` in sanitized HTML (nh3 double-quotes every attribute value
#: and escapes the quotes in it).
_TEXT_ATTRIBUTE_RE: Final = re.compile(r'\s(alt|title)="([^"]*)"')
_SKIPPED_KEYS: Final = frozenset({"htmlContent"})


def _details(article: Article) -> dict[str, str]:
    meta = article.meta
    details: dict[str, str] = {}
    for name, value in (
        ("meta.title", meta.title),
        ("meta.excerpt", meta.excerpt),
        ("meta.slug", meta.slug),
        ("meta.tags", " ".join(meta.tags)),
    ):
        if value:
            details[name] = value
    if meta.series is not None:
        details["meta.series"] = f"{meta.series.id} {meta.series.title}"
    return details


def article_texts(
    article: Article,
    *,
    corrections: Sequence[Correction] | None = None,
    disclaimer: str | None = None,
    extra: Mapping[str, str | None] | None = None,
) -> dict[str, str]:
    """Every text ``article`` publishes, by field (CPU-bound on long bodies: use a thread).

    ``corrections`` defaults to the article's notes; ``extra`` adds texts about to be stored
    with it (a new correction note)."""
    texts: dict[str, str] = {}
    try:
        texts["document"] = compose_document(article.meta, article.markdown)
    except (MetaIncomplete, FrontmatterError):
        texts.update(_details(article))
        texts["markdown"] = article.markdown
    texts.update(search_texts(article.meta.seo_title, article.meta.seo_description))
    for index, media in enumerate(article.media):
        for name, value in (
            ("altText", media.alt_text),
            ("filename", media.filename),
            ("name", media.name),
        ):
            if value:
                texts[f"media[{index}].{name}"] = value
    notes = article.corrections if corrections is None else corrections
    for index, correction in enumerate(notes):
        texts[f"corrections[{index}]"] = correction.note
    if disclaimer:
        texts["disclaimer"] = disclaimer
    for name, value in (extra or {}).items():
        if value:
            texts[name] = value
    return texts


def search_texts(seo_title: str | None, seo_description: str | None) -> dict[str, str]:
    """The search metadata by field (``meta.seoTitle``, ``meta.seoDescription``), the set
    ones only."""
    texts: dict[str, str] = {}
    for name, value in (("meta.seoTitle", seo_title), ("meta.seoDescription", seo_description)):
        if value:
            texts[name] = value
    return texts


def acknowledged_topics(report: GateReport | None) -> frozenset[str]:
    """The forbidden topics (``topic-<n>``) the owner overrode gate 3 for: its
    ``forbidden-topic`` findings, when the gate is overridden."""
    result = report.result(GateName.CONFIDENTIALITY) if report is not None else None
    if result is None or result.override is None:
        return frozenset()
    return frozenset(
        finding.ref
        for finding in result.findings
        if finding.code == FORBIDDEN_TOPIC_CODE and finding.ref is not None
    )


def search_topic_findings(
    texts: Mapping[str, str], policy: EmployerPolicy, *, acknowledged: Collection[str] = ()
) -> dict[str, list[Finding]]:
    """The employer policy's forbidden topics in the search metadata (``texts``:
    :func:`search_texts`), by field, minus the ``acknowledged`` ones (:func:`acknowledged_topics`).

    Gate 3 reads the search title and description too, but they are not content: an edit after
    the gates ran leaves the report valid. So approving, the publish check and the in-place
    refresh of a live article's search metadata read them again (findings name the topic by
    number, never quote it)."""
    found: dict[str, list[Finding]] = {}
    for name, value in texts.items():
        hits = [
            finding
            for finding in forbidden_topic_findings(value, policy)
            if finding.ref not in acknowledged
        ]
        if hits:
            found[name] = hits
    return found


def forbidden_topic_problem(
    findings: Mapping[str, Sequence[Finding]],
    *,
    what: str = "The search title or description",
    plural: bool = False,
) -> ProblemError:
    """422 ``forbidden_topic``: the findings by field (``meta.seoTitle``,
    ``meta.seoDescription``, ``heroAlt``), topic numbers only, as ``confidential_text`` reports
    them. ``what`` names the text in the detail (``plural`` when it names more than one)."""
    items: list[JsonValue] = [
        {"field": name, **finding.model_dump(mode="json", exclude_none=True)}
        for name, found in findings.items()
        for finding in found
    ]
    touches, them = ("touch", "them") if plural else ("touches", "it")
    return ProblemError(
        422,
        code=FORBIDDEN_TOPIC_PROBLEM,
        detail=(
            f"{what} {touches} a topic your employer policy forbids. "
            f"Change {them}, or run the gates and override Confidentiality with a reason."
        ),
        extensions={"findings": items},
    )


def _html_text(fragment: str) -> str:
    return html.unescape(_TAG_RE.sub(" ", fragment))


def _collect(value: object, path: str, out: dict[str, str]) -> None:
    if isinstance(value, str):
        if value:
            out[path] = value
    elif isinstance(value, dict):
        for key, item in cast(dict[object, object], value).items():
            _collect(item, f"{path}.{key}", out)
    elif isinstance(value, list):
        for index, item in enumerate(cast(list[object], value)):
            _collect(item, f"{path}[{index}]", out)


def _attribute_texts(fragment: str) -> dict[str, str]:
    """The ``alt`` and ``title`` texts in ``fragment`` (``htmlContent.alt[0]``...), entities
    decoded: dropping the tags drops them, yet they ship and readers hear or see them (image alt
    text, a diagram's caption). Matched anywhere, so text that merely looks like an attribute is
    screened too (it ships as well)."""
    out: dict[str, str] = {}
    counts = {"alt": 0, "title": 0}
    for match in _TEXT_ATTRIBUTE_RE.finditer(fragment):
        name = match.group(1)
        value = html.unescape(match.group(2))
        if value:
            out[f"htmlContent.{name}[{counts[name]}]"] = value
            counts[name] += 1
    return out


def document_texts(doc: Mapping[str, object]) -> dict[str, str]:
    """Every text value of a published-blogs document by JSON path, ``htmlContent`` as plain
    text (tags dropped, entities decoded), so markup never reads as a term, and the ``alt``
    and ``title`` attribute texts of its tags (``htmlContent.alt[n]``, ``htmlContent.title[n]``).
    """
    out: dict[str, str] = {}
    for key, value in doc.items():
        if key in _SKIPPED_KEYS:
            continue
        _collect(value, key, out)
    content = doc.get("htmlContent")
    if isinstance(content, str) and content:
        out["htmlContent"] = _html_text(content)
        out.update(_attribute_texts(content))
    return out


def cleared_title(title: str | None, blocklist: Blocklist) -> str | None:
    """``title`` when the current blocklist clears it, else ``None`` (an unconfigured list
    clears nothing)."""
    if not title or blocklist_hit([title], blocklist):
        return None
    return title
