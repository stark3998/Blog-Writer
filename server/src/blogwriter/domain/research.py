"""Research runs, briefs and quick searches (container ``research``). Owner: research.

**No passages are ever stored** (Web IQ terms; plan: "Research engine"). A document here holds
claims (model-written summaries), quotes and technical facts (a short identifier and a
paraphrased purpose; quotes and identifiers together at most 200 verbatim characters per
source), and the source URL, title, publisher and date. Fetched pages live in memory only,
inside one atomic fetch-and-extract step. An invariant test checks that nothing passage-sized
reaches these documents, job events or logs.

A model can still copy a passage into a "claim". The extract step therefore runs
:func:`strip_verbatim` on every claim against the in-memory passage before anything is
checkpointed: any run of :data:`VERBATIM_RUN_CHARS` or more characters shared with the passage
is cut (a quote the step chose to keep goes through the 200-character budget instead).

**Technical facts** (:class:`BriefTechnicalFact`) are short, paraphrased facts about what to
type or click: a kind, the identifier exactly as the product spells it (a command, flag, cmdlet,
Graph path, KQL table or ActionType, setting, portal path, role or file name: a name, never a
passage or a sentence, at most :data:`MAX_IDENTIFIER_CHARS` characters, :func:`reads_as_prose`)
and a one-line purpose in the model's own words. Identifiers are verbatim, so they share the
source's 200-character budget with its quotes (:func:`check_verbatim_budget`); purposes are
paraphrases like claims. Where verbatim runs are compared (gate 4's budget, the fact check's
re-fetched page), an identifier counts as one character (:class:`NameMask`): code that uses a
source's names is not copied text, and a copied sentence is still one run across them.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from typing import Annotated, ClassVar, Final, Literal, Self

from pydantic import Field, field_validator, model_validator

from blogwriter.domain.base import (
    Code,
    DocId,
    Document,
    DomainModel,
    HostName,
    HttpsUrl,
    Slug,
    Timestamp,
    derived_id,
)
from blogwriter.domain.common import MAX_QUOTE_CHARS, Citation, Quote, ServedByRecord
from blogwriter.domain.states import ResearchStatus

__all__ = [
    "MAX_CLAIM_CHARS",
    "MAX_IDENTIFIER_CHARS",
    "MAX_IDENTIFIER_WORDS",
    "MAX_PURPOSE_CHARS",
    "MAX_TECHNICAL_FACTS",
    "TECHNICAL_FACT_KINDS",
    "VERBATIM_RUN_CHARS",
    "Brief",
    "BriefClaim",
    "BriefFinding",
    "BriefStat",
    "BriefTechnicalFact",
    "NameMask",
    "QuickSearch",
    "ResearchRun",
    "SearchQuery",
    "SourceRef",
    "TechnicalFactKind",
    "check_verbatim_budget",
    "reads_as_prose",
    "strip_verbatim",
    "verbatim_chars",
    "verbatim_spans",
]

MAX_CLAIM_CHARS: Final = 600
"""A claim is a short summary sentence, never a passage."""
MAX_IDENTIFIER_CHARS: Final = 100
"""A technical fact's identifier is a name (a command, flag, path...), never a passage."""
MAX_PURPOSE_CHARS: Final = 200
"""A technical fact's purpose is one paraphrased line."""
MAX_TECHNICAL_FACTS: Final = 100
"""Technical facts kept per brief."""

type TechnicalFactKind = Literal[
    "command",
    "flag",
    "setting",
    "portal-path",
    "query",
    "table",
    "api",
    "permission",
    "file",
    "value",
]
"""``command``: a CLI command or subcommand, or a cmdlet; ``flag``: a CLI flag or cmdlet
parameter; ``setting``: a configuration setting, policy setting or config key; ``portal-path``:
where a setting lives in an admin center; ``query``: a KQL column, operator or function;
``table``: a KQL or advanced hunting table; ``api``: a REST or Graph endpoint, an SDK function,
class or hook; ``permission``: a permission, scope or role; ``file``: a file or path name;
``value``: a literal value (an ActionType, an enum value, a default, a limit)."""

TECHNICAL_FACT_KINDS: Final[tuple[TechnicalFactKind, ...]] = (
    "command",
    "flag",
    "setting",
    "portal-path",
    "query",
    "table",
    "api",
    "permission",
    "file",
    "value",
)
MAX_IDENTIFIER_WORDS: Final = 6
"""Words in the identifier of a code name (a command, flag, table, endpoint...); a setting's or
an admin center path's identifier is a UI label and may run longer (within the characters)."""
_LABEL_KINDS: Final[frozenset[TechnicalFactKind]] = frozenset({"setting", "portal-path"})


def _word_set(text: str) -> frozenset[str]:
    return frozenset(text.split())


_PROSE_WORDS: Final = _word_set(
    "a an the to of and or you your we our it its is are be before after with for from when "
    "then than this that these those will can should must not"
)
"""Function words: a name holds at most one ("Require multifactor authentication for admins"),
a sentence holds several."""
_SENTENCE_BREAK_RE: Final = re.compile(r"[.!?]\s+\S")


def reads_as_prose(identifier: str, kind: TechnicalFactKind | None = None) -> bool:
    """Whether ``identifier`` reads as a sentence, not a name: two or more function words ("the",
    "you", "before"...); three or more words that end like a sentence or break into one; or,
    for a code name (any ``kind`` but ``setting`` and ``portal-path``), more than
    :data:`MAX_IDENTIFIER_WORDS` words. Verbatim prose is a quote, with the quotes' budget and
    accounting, never an identifier: an identifier counts as one character where verbatim runs
    are compared (:class:`NameMask`)."""
    words = identifier.split()
    function_words = sum(word.casefold().strip(",;:()") in _PROSE_WORDS for word in words)
    if function_words >= 2:
        return True
    if len(words) >= 3 and (
        identifier.endswith((".", "!", "?")) or _SENTENCE_BREAK_RE.search(identifier) is not None
    ):
        return True
    return kind is not None and kind not in _LABEL_KINDS and len(words) > MAX_IDENTIFIER_WORDS


type CitationId = Annotated[Slug, Field(max_length=64)]


class SearchQuery(DomainModel):
    """A ``web_search`` query the run issued (audited against the blocklist)."""

    text: str = Field(min_length=1, max_length=300)
    phase: Literal["allowlist", "open", "quick", "scout"]
    """``allowlist``: ``allowed_domains`` = the pillar allowlist; ``open``: the open-web pass;
    ``quick``: a quick search; ``scout``: weekly scouting."""


class SourceRef(DomainModel):
    """A URL a search returned. Only these (or owner-typed URLs) may be fetched."""

    url: HttpsUrl
    title: str | None = Field(default=None, max_length=500)
    domain: HostName
    phase: Literal["allowlist", "open", "owner"]
    allowlisted: bool = False
    fetched: bool = False
    via: Literal["webiq", "egress"] | None = None
    citation_id: CitationId | None = None
    """Set when the source made it into the brief."""


class ResearchRun(Document):
    """One standard research run (deep mode is deferred)."""

    CONTAINER: ClassVar[str] = "research"
    KIND: ClassVar[str] = "research_run"
    ID_PREFIX: ClassVar[str] = "run"
    OWNER: ClassVar[str] = "research"

    status: ResearchStatus = ResearchStatus.QUEUED
    status_changed_at: Timestamp
    topic: str = Field(min_length=3, max_length=300)
    pillar: Annotated[Slug, Field(max_length=40)]
    audience: str | None = Field(default=None, max_length=300)
    recency_days: int = Field(default=365, ge=1, le=3650)
    article_id: DocId | None = None
    idea_id: DocId | None = None
    owner_urls: list[HttpsUrl] = Field(default_factory=list[str], max_length=10)
    """URLs the owner typed; they may be fetched like search sources."""
    sub_questions: list[Annotated[str, Field(min_length=1, max_length=300)]] = Field(
        default_factory=list[str], max_length=12
    )
    queries: list[SearchQuery] = Field(default_factory=list[SearchQuery], max_length=60)
    sources: list[SourceRef] = Field(default_factory=list[SourceRef], max_length=80)
    brief_id: DocId | None = None
    job_id: DocId | None = None
    webiq_fallback: bool = False
    """Web IQ Browse failed and the run fell back to ``web_search`` (or the egress fetcher)."""
    blocklist_configured: bool = False
    quarantine_reason: Code | None = None
    error_code: Code | None = None
    cost_usd: float = Field(default=0, ge=0)
    served_by: list[ServedByRecord] = Field(default_factory=list[ServedByRecord], max_length=50)
    started_at: Timestamp | None = None
    finished_at: Timestamp | None = None

    @staticmethod
    def id_for_pipeline(article_id: str, pipeline_run: int) -> str:
        """The research run of one pipeline run (``pipeline.article`` step ``research``): a
        resumed step finds the run it created instead of starting a second one."""
        return derived_id("run", "pipeline", article_id, pipeline_run)

    @staticmethod
    def id_for_eval(topic_id: str, eval_job_id: str) -> str:
        """The research run that makes an eval topic's brief (``analytics.eval``)."""
        return derived_id("run", "eval", topic_id, eval_job_id)


class BriefFinding(DomainModel):
    id: str = Field(min_length=1, max_length=40, pattern=r"^[a-z0-9-]+$")
    text: str = Field(min_length=1, max_length=MAX_CLAIM_CHARS)
    citation_ids: list[CitationId] = Field(default_factory=list[str], max_length=10)


class BriefStat(DomainModel):
    id: str = Field(min_length=1, max_length=40, pattern=r"^[a-z0-9-]+$")
    value: str = Field(min_length=1, max_length=40)
    label: str = Field(min_length=1, max_length=300)
    key: bool = False
    """A key statistic needs two independent sources."""
    citation_ids: list[CitationId] = Field(default_factory=list[str], max_length=10)
    as_of: str | None = Field(default=None, max_length=10)

    @model_validator(mode="after")
    def _key_stats_need_two_sources(self) -> Self:
        if self.key and len(set(self.citation_ids)) < 2:
            raise ValueError("a key statistic needs at least two sources")
        return self


class BriefClaim(DomainModel):
    """A checkable claim with its citation (used by the drafter, gate 2 and derived-claim
    checks)."""

    id: str = Field(min_length=1, max_length=40, pattern=r"^[a-z0-9-]+$")
    text: str = Field(min_length=1, max_length=MAX_CLAIM_CHARS)
    citation_id: CitationId
    quote_ids: list[str] = Field(default_factory=list[str], max_length=5)
    status: Literal["verified", "unverified", "conflict"] = "unverified"
    conflict_note: str | None = Field(default=None, max_length=500)


class BriefTechnicalFact(DomainModel):
    """One technical fact from one source: what to type, query, call or click, never page text.

    ``identifier`` is verbatim (the name exactly as the product spells it, never a sentence:
    :func:`reads_as_prose`) and counts against the source's 200-character budget with its
    quotes; ``purpose`` is one paraphrased line. The drafter composes code snippets from these
    facts, and gate 2 flags a snippet identifier that no fact's identifier, source text or
    owner material supports (``unsupported-snippet-token``; a purpose supports nothing).
    """

    id: str = Field(min_length=1, max_length=40, pattern=r"^[a-z0-9-]+$")
    kind: TechnicalFactKind
    identifier: str = Field(min_length=1, max_length=MAX_IDENTIFIER_CHARS)
    purpose: str = Field(min_length=1, max_length=MAX_PURPOSE_CHARS)
    citation_id: CitationId

    @field_validator("identifier")
    @classmethod
    def _a_name(cls, value: str) -> str:
        if value != value.strip() or "\n" in value or "\r" in value:
            raise ValueError("an identifier is one trimmed line")
        if "://" in value:
            raise ValueError("an identifier is a name or a path, never a URL")
        return value

    @model_validator(mode="after")
    def _not_a_sentence(self) -> Self:
        if reads_as_prose(self.identifier, self.kind):
            raise ValueError("an identifier is a name, never a sentence")
        return self


class Brief(Document):
    """The research brief. The drafter only ever receives the brief (structural guarantee)."""

    CONTAINER: ClassVar[str] = "research"
    KIND: ClassVar[str] = "brief"
    ID_PREFIX: ClassVar[str] = "brief"
    OWNER: ClassVar[str] = "research"

    run_id: DocId | None = None
    article_id: DocId | None = None
    topic: str = Field(min_length=3, max_length=300)
    pillar: Annotated[Slug, Field(max_length=40)]
    audience: str | None = Field(default=None, max_length=300)
    executive_summary: str = Field(min_length=1, max_length=4000)
    findings: list[BriefFinding] = Field(default_factory=list[BriefFinding], max_length=40)
    stats: list[BriefStat] = Field(default_factory=list[BriefStat], max_length=30)
    counterpoints: list[Annotated[str, Field(min_length=1, max_length=600)]] = Field(
        default_factory=list[str], max_length=20
    )
    open_questions: list[Annotated[str, Field(min_length=1, max_length=300)]] = Field(
        default_factory=list[str], max_length=20
    )
    angles: list[Annotated[str, Field(min_length=1, max_length=300)]] = Field(
        default_factory=list[str], max_length=20
    )
    hook_seeds: list[Annotated[str, Field(min_length=1, max_length=300)]] = Field(
        default_factory=list[str], max_length=20
    )
    claims: list[BriefClaim] = Field(default_factory=list[BriefClaim], max_length=100)
    quotes: list[Quote] = Field(default_factory=list[Quote], max_length=100)
    technical_facts: list[BriefTechnicalFact] = Field(
        default_factory=list[BriefTechnicalFact], max_length=MAX_TECHNICAL_FACTS
    )
    """Commands, flags, settings, queries and names the drafter may use in code snippets
    (each from one source; older briefs have none)."""
    citations: list[Citation] = Field(default_factory=list[Citation], max_length=60)
    webiq_fallback: bool = False
    served_by: list[ServedByRecord] = Field(default_factory=list[ServedByRecord], max_length=50)
    edited_by_owner: bool = False

    @model_validator(mode="after")
    def _check_references(self) -> Self:
        citation_ids = {citation.id for citation in self.citations}
        if len(citation_ids) != len(self.citations):
            raise ValueError("citation ids must be unique")
        quote_ids = {quote.id for quote in self.quotes}
        referenced = {quote.citation_id for quote in self.quotes}
        referenced |= {claim.citation_id for claim in self.claims}
        referenced |= {fact.citation_id for fact in self.technical_facts}
        for item in (*self.findings, *self.stats):
            referenced |= set(item.citation_ids)
        if not referenced <= citation_ids:
            raise ValueError(
                "a claim, finding, stat, quote or technical fact cites an unknown citation"
            )
        if any(not set(claim.quote_ids) <= quote_ids for claim in self.claims):
            raise ValueError("a claim names an unknown quote")
        check_verbatim_budget(self.quotes, self.technical_facts)
        return self

    def citation(self, citation_id: str) -> Citation | None:
        return next((c for c in self.citations if c.id == citation_id), None)

    def name_mask(self) -> NameMask:
        """The technical facts' identifiers as :class:`NameMask` (each counts as one character
        where verbatim runs are compared)."""
        return NameMask.of(fact.identifier for fact in self.technical_facts)

    @staticmethod
    def id_for(run_id: str) -> str:
        """``brief-<runId>``: one brief per run (``Conflict`` = already written)."""
        return f"brief-{run_id}"


class QuickSearch(Document):
    """A quick search from the Studio sidebar (persisted so quick takes can cite it)."""

    CONTAINER: ClassVar[str] = "research"
    KIND: ClassVar[str] = "quick_search"
    ID_PREFIX: ClassVar[str] = "qs"
    OWNER: ClassVar[str] = "research"

    query: str = Field(min_length=3, max_length=300)
    pillar: Annotated[Slug, Field(max_length=40)] | None = None
    answer: str = Field(default="", max_length=2000)
    """A short model-written summary with inline ``[^src-id]`` markers; never a passage."""
    claims: list[BriefClaim] = Field(default_factory=list[BriefClaim], max_length=30)
    citations: list[Citation] = Field(default_factory=list[Citation], max_length=20)
    queries: list[SearchQuery] = Field(default_factory=list[SearchQuery], max_length=10)
    article_id: DocId | None = None
    post_id: DocId | None = None
    idea_id: DocId | None = None
    served_by: list[ServedByRecord] = Field(default_factory=list[ServedByRecord], max_length=5)

    @model_validator(mode="after")
    def _claims_cite_known_sources(self) -> Self:
        known = {citation.id for citation in self.citations}
        if any(claim.citation_id not in known for claim in self.claims):
            raise ValueError("a claim cites an unknown citation")
        return self


def verbatim_chars(
    quotes: Sequence[Quote], facts: Sequence[BriefTechnicalFact] = ()
) -> dict[str, int]:
    """Verbatim characters stored per citation: its quotes plus its facts' identifiers."""
    totals: dict[str, int] = {}
    for quote in quotes:
        totals[quote.citation_id] = totals.get(quote.citation_id, 0) + len(quote.text)
    for fact in facts:
        totals[fact.citation_id] = totals.get(fact.citation_id, 0) + len(fact.identifier)
    return totals


def check_verbatim_budget(
    quotes: Sequence[Quote],
    facts: Sequence[BriefTechnicalFact] = (),
    *,
    limit: int = MAX_QUOTE_CHARS,
) -> None:
    """Raise ``ValueError`` when one citation's quotes and technical-fact identifiers together
    hold more than ``limit`` verbatim characters (Web IQ terms: 200 per source)."""
    over = sorted(
        citation for citation, total in verbatim_chars(quotes, facts).items() if total > limit
    )
    if over:
        raise ValueError(
            f"verbatim quotes exceed {limit} characters for citation(s): {', '.join(over)}"
        )


VERBATIM_RUN_CHARS: Final = 40
"""A claim may share no run this long with the passage it summarizes (case and whitespace
insensitive); longer shared runs are passages, not claims."""


def _folded(text: str) -> tuple[str, list[int]]:
    """``text`` lowercased with whitespace runs collapsed, and the source offset of each char."""
    out: list[str] = []
    offsets: list[int] = []
    in_space = False
    for index, char in enumerate(text):
        if char.isspace():
            if in_space:
                continue
            out.append(" ")
            in_space = True
        else:
            lowered = char.lower()
            out.append(lowered if len(lowered) == 1 else char)
            in_space = False
        offsets.append(index)
    return "".join(out), offsets


_MARK_BASE: Final = 0xE000
"""Names fold to private-use characters (U+E000 on) while runs are compared; with names to fold,
a private-use character already in the text folds to U+FFFD, so it never reads as a name."""
_MAX_MARKS: Final = 0x1900
_PRIVATE_USE_RE: Final = re.compile("[\ue000-\uf8ff]")


def _whole_name(name: str) -> str:
    """A pattern for ``name`` as a whole name: not part of a longer word, flag or cmdlet."""
    before = r"(?<![\w-])" if name[0].isalnum() or name[0] in "-_" else ""
    after = r"(?![\w-])" if name[-1].isalnum() or name[-1] == "_" else ""
    return before + re.escape(name) + after


@dataclass(frozen=True, slots=True)
class NameMask:
    """Names (a brief's technical-fact identifiers) that count as one character where verbatim
    runs are compared: each whole-name occurrence (any case, any whitespace between the words of
    a command) folds to a private-use character of its own. Code that uses a source's names is
    not copied text however often it names them, and a sentence copied around a name is still
    one run across it (a run is measured in folded characters, its span in the original text
    covers the name)."""

    pattern: re.Pattern[str] | None = None
    marks: Mapping[str, str] = field(default_factory=dict[str, str])

    @classmethod
    def of(cls, names: Iterable[str]) -> NameMask:
        folded = {_folded(name)[0].strip() for name in names}
        ordered = sorted((name for name in folded if name), key=lambda n: (-len(n), n))
        ordered = ordered[:_MAX_MARKS]
        if not ordered:
            return cls()
        marks = {name: chr(_MARK_BASE + index) for index, name in enumerate(ordered)}
        return cls(re.compile("|".join(_whole_name(name) for name in ordered)), marks)

    def fold(self, text: str) -> tuple[str, list[int], list[int]]:
        """``text`` folded as :func:`verbatim_spans` compares it (lowercase, whitespace runs
        collapsed), each name folded to its mark, and the start and end offset in ``text`` of
        every folded character."""
        folded, offsets = _folded(text)
        ends = [offset + 1 for offset in offsets]
        if self.pattern is None:
            return folded, offsets, ends
        folded = _PRIVATE_USE_RE.sub("\ufffd", folded)
        parts: list[str] = []
        starts: list[int] = []
        stops: list[int] = []
        cursor = 0
        for match in self.pattern.finditer(folded):
            parts.append(folded[cursor : match.start()])
            starts.extend(offsets[cursor : match.start()])
            stops.extend(ends[cursor : match.start()])
            parts.append(self.marks[match.group(0)])
            starts.append(offsets[match.start()])
            stops.append(ends[match.end() - 1])
            cursor = match.end()
        parts.append(folded[cursor:])
        starts.extend(offsets[cursor:])
        stops.extend(ends[cursor:])
        return "".join(parts), starts, stops


def verbatim_spans(
    text: str,
    passage: str,
    *,
    min_chars: int = VERBATIM_RUN_CHARS,
    names: NameMask | None = None,
) -> list[tuple[int, int]]:
    """Spans of ``text`` (code-point offsets, merged, in order) that repeat a run of at least
    ``min_chars`` characters of ``passage``, ignoring case and whitespace differences; with
    ``names``, each of its names counts as one character of a run.

    In-memory only: pass the fetched passage, never store it. O(len(text) + len(passage)).
    """
    if min_chars < 1:
        raise ValueError("min_chars must be at least 1")
    mask = names if names is not None else NameMask()
    folded_text, starts, ends = mask.fold(text)
    folded_passage = mask.fold(passage)[0]
    if len(folded_text) < min_chars or len(folded_passage) < min_chars:
        return []
    grams = {
        folded_passage[index : index + min_chars]
        for index in range(len(folded_passage) - min_chars + 1)
    }
    spans: list[tuple[int, int]] = []
    for index in range(len(folded_text) - min_chars + 1):
        if folded_text[index : index + min_chars] not in grams:
            continue
        start, end = starts[index], ends[index + min_chars - 1]
        if spans and start <= spans[-1][1]:
            spans[-1] = (spans[-1][0], max(spans[-1][1], end))
        else:
            spans.append((start, end))
    return spans


def strip_verbatim(
    text: str, passage: str, *, min_chars: int = VERBATIM_RUN_CHARS, marker: str = " [...] "
) -> str:
    """``text`` with every :func:`verbatim_spans` run replaced by ``marker`` (and trimmed).

    The extract step stores the result as the claim; an empty result drops the claim.
    """
    spans = verbatim_spans(text, passage, min_chars=min_chars)
    if not spans:
        return text
    parts: list[str] = []
    cursor = 0
    for start, end in spans:
        parts.append(text[cursor:start])
        parts.append(marker)
        cursor = end
    parts.append(text[cursor:])
    stripped = " ".join("".join(parts).split())
    return "" if stripped.replace("[...]", "").strip() == "" else stripped
