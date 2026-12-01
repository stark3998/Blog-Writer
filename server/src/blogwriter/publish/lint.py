"""Dialect conformance linter: the "dialect conformance" part of gate 5
(``docs/v2/article-dialect.md`` section 4).

Reads the Markdown the way the renderer does (markdown-it-py tokens from :mod:`.parser`) and
reports what the dialect does not allow. Every finding carries a stable ``code``, a severity
(``error`` blocks publishing, ``warning`` does not) and a 1-based line number (``None`` for
document-level findings).

A raw ``[^label]`` without a definition is always the error ``citation-undefined``. The canonical
normalizer writes such a label as escaped text (``\\[^label\\]``, as the editor does), which this
linter can no longer tell from deliberate prose, so
:func:`blogwriter.publish.normalize.normalize_markdown` reports it in ``NormalizeResult.errors``.
Gate 5 must use both: the normalizer's errors for the draft it normalized, and
:func:`lint_article` on the text it stores.

Given the site's live articles (``site_links``, :class:`blogwriter.publish.links.SiteLinks`), a
link to one of the site's articles (``/blog/<slug>``, site-relative or on the site's host) whose
article is not live is the error ``link-not-live``: it would 404 once published.

Linting is CPU-bound: call :func:`lint_article` through ``asyncio.to_thread`` from async code.

:func:`lint_search_meta` checks the search metadata, which lives next to the Markdown rather
than in it (``ArticleMeta.seo_title``, ``seo_description``): warnings only, because readers fall
back to the title and the excerpt.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Collection, Sequence
from dataclasses import dataclass
from functools import cache
from typing import TYPE_CHECKING, Final, Literal

from markdown_it import MarkdownIt
from markdown_it.token import Token

from .dialect import (
    BODY_HEADING_LEVELS,
    CITATION_ID_MAX_LENGTH,
    CITATION_ID_RE,
    LANGUAGE_RE,
    MAX_SOURCE_BYTES,
    MERMAID_LANGUAGE,
    info_language,
    normalize_source,
)
from .frontmatter import FrontmatterError, parse_frontmatter, split_frontmatter
from .parser import dialect_parser
from .profile import default_profile_rules

if TYPE_CHECKING:
    from .links import SiteLinks

__all__ = [
    "LITERAL_CITATION_RE",
    "SEO_DESCRIPTION_RANGE",
    "SEO_TITLE_TARGET",
    "Finding",
    "Severity",
    "lint_article",
    "lint_search_meta",
    "nesting_too_deep",
]

type Severity = Literal["error", "warning"]


@dataclass(frozen=True, slots=True)
class Finding:
    """One lint result. ``code`` and ``line`` are safe to log; ``message`` may quote the text."""

    code: str
    severity: Severity
    line: int | None
    message: str


LITERAL_CITATION_RE: Final = re.compile(r"\[\^[^\] \n]+\]")
"""``[^label]`` as markdown-it-py's footnote rule reads a reference label."""
SEO_TITLE_TARGET: Final = 60
"""Search results show a title of about this many characters in full."""
SEO_DESCRIPTION_RANGE: Final = (120, 160)
"""A search snippet this long is neither cut nor padded from the page."""
_CALLOUT_LOOKALIKE_RE: Final = re.compile(r"^:{3,}")
_FORBIDDEN_CHARS_RE: Final = re.compile(r"[\u2028\u2029\ue010-\ue03f]")
_CONTROL_RE: Final = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]")


@cache
def _html_probe() -> MarkdownIt:
    """Same block structure, but with HTML recognition on, to find raw HTML."""
    return MarkdownIt("commonmark", {"html": True}).enable("table")


def nesting_too_deep(tokens: Sequence[Token], md: MarkdownIt) -> bool:
    """Whether markdown-it hit its nesting limit (it silently skips the rest of the block then)."""
    limit = int(md.options.maxNesting)
    return any(token.nesting == 1 and token.level >= limit - 1 for token in tokens)


def lint_article(
    source: str,
    *,
    require_frontmatter: bool = True,
    source_ids: Collection[str] | None = None,
    site_links: SiteLinks | None = None,
) -> list[Finding]:
    """Lint an article. ``source_ids``: the brief's source ids that citations must bind to.
    ``site_links``: the site's live articles that links to the site's articles must name
    (``None``: such links are not judged).

    Findings are sorted by line, then code.
    """
    if len(source.encode("utf-8", errors="surrogatepass")) > MAX_SOURCE_BYTES:
        # The renderer refuses these too; parsing them several times here would only burn
        # seconds of CPU on every save (Phase 0 measurement: up to ~19 s at the cap).
        return [
            Finding(
                "source-too-large",
                "error",
                None,
                f"the article is larger than {MAX_SOURCE_BYTES} bytes",
            )
        ]

    findings: list[Finding] = []
    text = normalize_source(source)

    try:
        frontmatter_text, body = split_frontmatter(text)
        if frontmatter_text is None:
            if require_frontmatter:
                findings.append(
                    Finding("frontmatter-missing", "error", 1, "the article has no frontmatter")
                )
        else:
            parse_frontmatter(frontmatter_text)
    except FrontmatterError as error:
        findings.extend(
            Finding("frontmatter-invalid", "error", 1, f"{issue.path}: {issue.message}")
            for issue in error.issues
        )
        return findings

    offset = text.count("\n", 0, len(text) - len(body))
    parser = dialect_parser(join_text=False)
    tokens = parser.parse(body, {})

    if nesting_too_deep(tokens, parser):
        findings.append(
            Finding(
                "nesting-too-deep",
                "error",
                None,
                "blocks are nested too deeply; the rest of the article would not render",
            )
        )
    _check_characters(body, offset, findings)
    _check_raw_html(body, offset, findings)
    _check_blocks(tokens, offset, findings)
    _check_inline(tokens, offset, findings, site_links)
    _check_refused_links(body, offset, findings)
    _check_citations(body, tokens, offset, source_ids, findings)
    return sorted(findings, key=lambda f: (f.line or 0, f.code))


def lint_search_meta(seo_title: str | None, seo_description: str | None) -> list[Finding]:
    """Warnings about an article's search metadata (document-level: no line): no SEO title or
    one over :data:`SEO_TITLE_TARGET` characters, no SEO description or one outside
    :data:`SEO_DESCRIPTION_RANGE`."""
    findings: list[Finding] = []
    if not seo_title:
        findings.append(
            Finding(
                "seo-title-missing",
                "warning",
                None,
                "no SEO title: search results show the article title instead",
            )
        )
    elif len(seo_title) > SEO_TITLE_TARGET:
        findings.append(
            Finding(
                "seo-title-long",
                "warning",
                None,
                f"the SEO title has {len(seo_title)} characters; search results show about "
                f"{SEO_TITLE_TARGET}",
            )
        )
    low, high = SEO_DESCRIPTION_RANGE
    if not seo_description:
        findings.append(
            Finding(
                "seo-description-missing",
                "warning",
                None,
                "no SEO description: search results show the excerpt instead",
            )
        )
    elif not low <= len(seo_description) <= high:
        findings.append(
            Finding(
                "seo-description-length",
                "warning",
                None,
                f"the SEO description has {len(seo_description)} characters; aim for {low}-{high}",
            )
        )
    return findings


def _line(token: Token, offset: int) -> int | None:
    return token.map[0] + 1 + offset if token.map else None


def _check_characters(body: str, offset: int, findings: list[Finding]) -> None:
    if body.lstrip("\n").startswith("---"):
        findings.append(
            Finding("thematic-break-first", "error", offset + 1, "the body must not start with ---")
        )
    for number, line in enumerate(body.split("\n"), start=offset + 1):
        if _FORBIDDEN_CHARS_RE.search(line):
            findings.append(
                Finding(
                    "forbidden-character",
                    "error",
                    number,
                    "U+2028/U+2029 or a private-use placeholder",
                )
            )
        if _CONTROL_RE.search(line):
            findings.append(Finding("control-character", "error", number, "control character"))


def _check_raw_html(body: str, offset: int, findings: list[Finding]) -> None:
    for token in _html_probe().parse(body):
        if token.type == "html_block":
            findings.append(Finding("raw-html", "error", _line(token, offset), "raw HTML block"))
        elif token.type == "inline" and any(
            child.type == "html_inline" for child in token.children or ()
        ):
            findings.append(Finding("raw-html", "error", _line(token, offset), "inline HTML"))


def _check_blocks(tokens: Sequence[Token], offset: int, findings: list[Finding]) -> None:
    container_depth = 0
    list_depth = 0
    quote_depth = 0
    for index, token in enumerate(tokens):
        line = _line(token, offset)
        if token.type.startswith("container_") and token.type.endswith("_open"):
            if container_depth or list_depth or quote_depth:
                findings.append(
                    Finding("callout-nested", "error", line, "callouts are top-level blocks only")
                )
            container_depth += 1
        elif token.type.startswith("container_") and token.type.endswith("_close"):
            container_depth -= 1
        elif token.type in ("bullet_list_open", "ordered_list_open"):
            list_depth += 1
            _check_list(tokens, index, offset, findings)
        elif token.type in ("bullet_list_close", "ordered_list_close"):
            list_depth -= 1
        elif token.type == "blockquote_open":
            quote_depth += 1
        elif token.type == "blockquote_close":
            quote_depth -= 1
        elif token.type == "heading_open":
            _check_heading(
                tokens,
                index,
                line,
                nested=bool(container_depth or list_depth or quote_depth),
                findings=findings,
            )
        elif token.type == "fence":
            _check_fence(token, line, findings)
        elif token.type == "code_block":
            findings.append(Finding("indented-code", "warning", line, "use a fenced code block"))
        elif token.type == "paragraph_open":
            inline = tokens[index + 1]
            if _CALLOUT_LOOKALIKE_RE.match(inline.content):
                findings.append(
                    Finding(
                        "callout-invalid",
                        "error",
                        line,
                        "':::' line that is not a valid callout (note|tip|warning, no title)",
                    )
                )


def _check_heading(
    tokens: Sequence[Token], index: int, line: int | None, *, nested: bool, findings: list[Finding]
) -> None:
    token = tokens[index]
    level = int(token.tag[1])
    if level not in BODY_HEADING_LEVELS:
        findings.append(
            Finding(
                "heading-level", "error", line, f"h{level} is not allowed in the body (use h2-h4)"
            )
        )
    if nested:
        findings.append(Finding("heading-nested", "error", line, "headings must be top-level"))
    if token.markup in ("=", "-"):
        findings.append(Finding("setext-heading", "warning", line, "use ATX (##) headings"))
    if not (tokens[index + 1].children or []):
        findings.append(Finding("heading-empty", "error", line, "empty heading"))


def _check_fence(token: Token, line: int | None, findings: list[Finding]) -> None:
    language = info_language(token.info)
    if token.info.strip() and (
        token.info.strip() != language or not LANGUAGE_RE.fullmatch(language)
    ):
        findings.append(
            Finding(
                "code-info",
                "warning",
                line,
                "the info string must be one lowercase language name",
            )
        )
    if language == MERMAID_LANGUAGE and not token.content.strip():
        findings.append(Finding("mermaid-empty", "error", line, "empty mermaid diagram"))


def _check_list(tokens: Sequence[Token], index: int, offset: int, findings: list[Finding]) -> None:
    """Direct items of the list at ``index``: all tasks or none."""
    level = tokens[index].level
    kinds: set[bool] = set()
    for token in tokens[index + 1 :]:
        if token.level == level and token.type in ("bullet_list_close", "ordered_list_close"):
            break
        if token.type == "list_item_open" and token.level == level + 1:
            kinds.add("task-list-item" in str(token.attrGet("class") or ""))
    if len(kinds) > 1:
        findings.append(
            Finding(
                "mixed-task-list",
                "error",
                _line(tokens[index], offset),
                "a list must be all tasks or no tasks",
            )
        )


def _meaningful(children: Sequence[Token]) -> list[Token]:
    """Inline children that are content: not whitespace-only text, not the link around an image."""
    return [
        child
        for child in children
        if not (child.type == "text" and not child.content.strip())
        and child.type not in ("link_open", "link_close")
    ]


def _check_inline(
    tokens: Sequence[Token], offset: int, findings: list[Finding], site_links: SiteLinks | None
) -> None:
    rules = default_profile_rules()
    in_footnotes = False
    for token in tokens:
        if token.type == "footnote_block_open":
            in_footnotes = True
        elif token.type == "footnote_block_close":
            in_footnotes = False
        if token.type != "inline":
            continue
        line = _line(token, offset)
        children = token.children or []
        meaningful = _meaningful(children)
        link_depth = 0
        for position, child in enumerate(children):
            following = children[position + 1] if position + 1 < len(children) else None
            if (
                child.type == "footnote_ref"
                and following is not None
                and following.type == "text"
                and following.content.startswith("](")
            ):
                # "[text [^ref]](url)": markdown-it drops the link, the editor keeps it.
                findings.append(
                    Finding("citation-in-link", "error", line, "citation inside link text")
                )
            elif child.type == "link_open":
                link_depth += 1
                href = str(child.attrGet("href") or "")
                if not rules.allowed_href(href):
                    findings.append(
                        Finding(
                            "link-target",
                            "error",
                            line,
                            f"link target not allowed: {href!r} (https, mailto, #, /)",
                        )
                    )
                elif site_links is not None and site_links.not_live(href) is not None:
                    findings.append(
                        Finding(
                            "link-not-live",
                            "error",
                            line,
                            f"link to an article that is not live on the site: {href!r}",
                        )
                    )
            elif child.type == "link_close":
                link_depth -= 1
            elif child.type == "footnote_ref" and link_depth:
                findings.append(
                    Finding("citation-in-link", "error", line, "citation inside link text")
                )
            elif child.type == "image":
                _check_image(
                    child,
                    line,
                    linked=bool(link_depth),
                    alone=len(meaningful) <= 1 or in_footnotes,
                    findings=findings,
                )
            elif child.type == "text" and (literal := LITERAL_CITATION_RE.search(child.content)):
                findings.append(
                    Finding(
                        "citation-undefined", "error", line, f"no definition for {literal.group(0)}"
                    )
                )


def _check_image(
    image: Token, line: int | None, *, linked: bool, alone: bool, findings: list[Finding]
) -> None:
    src = str(image.attrGet("src") or "")
    if not default_profile_rules().allowed_src(src):
        findings.append(
            Finding("image-src", "error", line, f"image source not allowed: {src!r} (https or /)")
        )
    if not "".join(child.content for child in image.children or ()).strip():
        findings.append(Finding("image-alt", "error", line, "image without alt text"))
    if linked:
        findings.append(
            Finding("linked-image", "error", line, "an image must not be inside a link")
        )
    if not alone:
        findings.append(
            Finding("inline-image", "error", line, "an image must be alone in its paragraph")
        )


def _check_refused_links(body: str, offset: int, findings: list[Finding]) -> None:
    """Links and images whose target markdown-it refuses (they render as literal text)."""
    renderer = dialect_parser()
    for token in dialect_parser(permissive_links=True).parse(body, {}):
        if token.type != "inline":
            continue
        for child in token.children or ():
            if child.type == "link_open":
                href = str(child.attrGet("href") or "")
                if not renderer.validateLink(href):
                    findings.append(
                        Finding(
                            "link-target",
                            "error",
                            _line(token, offset),
                            f"link target not allowed: {href!r} (renders as literal text)",
                        )
                    )
            elif child.type == "image":
                src = str(child.attrGet("src") or "")
                if not renderer.validateLink(src):
                    findings.append(
                        Finding(
                            "image-src",
                            "error",
                            _line(token, offset),
                            f"image source not allowed: {src!r} (renders as literal text)",
                        )
                    )


def _check_citations(
    body: str,
    tokens: Sequence[Token],
    offset: int,
    source_ids: Collection[str] | None,
    findings: list[Finding],
) -> None:
    referenced = {
        str(child.meta.get("label"))
        for token in tokens
        if token.type == "inline"
        for child in token.children or ()
        if child.type == "footnote_ref"
    }

    definition_tokens = dialect_parser(footnotes_to_end=False).parse(body, {})
    definitions = [t for t in definition_tokens if t.type == "footnote_reference_open"]
    counts = Counter(str(t.meta["label"]) for t in definitions)
    last_block_line = max(
        (t.map[1] for t in tokens if t.map and t.level == 0 and not t.type.startswith("footnote")),
        default=0,
    )

    for token in definitions:
        label = str(token.meta["label"])
        line = _line(token, offset)
        if counts[label] > 1:
            findings.append(
                Finding(
                    "citation-duplicate", "error", line, f"[^{label}] is defined more than once"
                )
            )
        if label not in referenced:
            findings.append(
                Finding("citation-unused", "warning", line, f"[^{label}] is never cited")
            )
        if not CITATION_ID_RE.fullmatch(label) or len(label) > CITATION_ID_MAX_LENGTH:
            findings.append(
                Finding("citation-id", "error", line, f"[^{label}] is not a source id ([a-z0-9-])")
            )
        elif source_ids is not None and label not in source_ids:
            findings.append(
                Finding(
                    "citation-unknown-source",
                    "error",
                    line,
                    f"[^{label}] is not a source in the brief",
                )
            )
        if token.map and token.map[0] < last_block_line:
            findings.append(
                Finding("citation-placement", "warning", line, "definitions belong at the end")
            )

    current: list[Token] | None = None
    for token in definition_tokens:
        if token.type == "footnote_reference_open":
            current = []
        elif token.type == "footnote_reference_close" and current is not None:
            blocks = [t for t in current if t.nesting == 1 and t.level == token.level + 1]
            if len(blocks) > 1 or any(t.type != "paragraph_open" for t in blocks):
                findings.append(
                    Finding(
                        "citation-definition-blocks",
                        "error",
                        None,
                        "a definition is one paragraph of text",
                    )
                )
            current = None
        elif current is not None:
            current.append(token)
