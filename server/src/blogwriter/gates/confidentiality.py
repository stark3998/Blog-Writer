"""Gate 3, confidentiality, on the exact bytes that ship.

1. **Blocklist** (deterministic, local): ``domain.confidentiality.blocklist_findings`` over
   ``compose_document(meta, body)``, the search metadata, the media alt texts and file names.
   Findings name the term by id (``ref``), never the term. A blocklist the owner never saved is
   the hard ``blocklist-not-configured`` finding. **Any blocklist finding ends the model work of
   the run**: nothing is sent to CRITIQUE, FACT_CHECK, the classifier or the embedder.
2. **Employer forbidden topics** (deterministic): ``forbidden-topic`` (overridable), by topic
   number, never quoting it, over the composed document and the search metadata.
3. **Classifier and mosaic check**: ``services.classifier`` (implemented by stories: industry,
   counts, vendor stack, geography, timeline in combination) over the composed document and the
   search metadata (:func:`classified_text`). Its findings block, overridably, except blocklist
   codes. Could not run (not configured, AI-use not confirmed): ``skipped``.

The search title and description ship as the page's ``seo`` but are not in the composed document
(nor in the content hash: editing them leaves the report valid), so every check reads them
separately, and the approval and the publish check screen them again
(:mod:`blogwriter.publish.screen`).

Only blocklist hits are hard (``overridable: false``); gate 3 is also a hard gate as a whole: a
skipped run can never be overridden (``GateResult.overridable``).
"""

from __future__ import annotations

from collections.abc import Iterable

from blogwriter.ai.ledger import Origin
from blogwriter.domain.articles import Article, GateName
from blogwriter.domain.base import sha256_hex
from blogwriter.domain.common import Finding
from blogwriter.domain.confidentiality import (
    BLOCKLIST_CODE,
    BLOCKLIST_NOT_CONFIGURED_CODE,
    AiUseNotConfirmed,
    blocklist_findings,
)
from blogwriter.domain.confidentiality import (
    forbidden_topic_findings as domain_forbidden_topic_findings,
)
from blogwriter.domain.ports import ConfidentialityClassifier, ServiceUnavailable
from blogwriter.domain.settings import Blocklist, EmployerPolicy
from blogwriter.gates.document import ArticleText
from blogwriter.gates.results import GateDraft

__all__ = [
    "BLOCKLIST_CODES",
    "SEARCH_META_WHERE",
    "blocklist_gate_findings",
    "blocklist_text_findings",
    "classified_text",
    "classifier_draft",
    "forbidden_topic_findings",
    "has_blocklist_finding",
]

BLOCKLIST_CODES = frozenset({BLOCKLIST_CODE, BLOCKLIST_NOT_CONFIGURED_CODE})
SEARCH_META_WHERE = "In the search title or description"
"""Where a finding in the search metadata is (it has no span: the body is what spans index)."""


def has_blocklist_finding(findings: Iterable[Finding]) -> bool:
    return any(finding.code in BLOCKLIST_CODES for finding in findings)


def _relocate(finding: Finding, text: ArticleText, where: str | None = None) -> Finding:
    """A finding on :attr:`ArticleText.checked` with its span moved onto the body (findings in
    the frontmatter, or on media, lose the span and say where they are)."""
    start, end = finding.start, finding.end
    if where is None and text.document is not None and start is not None and end is not None:
        if start >= text.body_start:
            return finding.model_copy(
                update={"start": start - text.body_start, "end": end - text.body_start}
            )
        where = "In the article details (title, excerpt, slug, tags or series)"
    if where is None:
        return finding
    message = f"{where}: {finding.message}"[:500]
    return finding.model_copy(update={"start": None, "end": None, "message": message})


def blocklist_text_findings(text: ArticleText, blocklist: Blocklist) -> list[Finding]:
    """Blocklist findings on the composed document, or on the details and the body when it
    cannot be composed yet (spans index the body), and on the search metadata (it ships as the
    page's ``seo`` but is not in the document)."""
    if not blocklist.configured:
        return blocklist_findings("", blocklist)
    meta = text.meta
    findings: list[Finding] = []
    if text.document is not None:
        findings.extend(_relocate(f, text) for f in blocklist_findings(text.document, blocklist))
    else:
        details = [meta.title, meta.excerpt, meta.slug, " ".join(meta.tags)]
        if meta.series is not None:
            details.extend([meta.series.id, meta.series.title])
        for detail in details:
            if detail:
                findings.extend(
                    _relocate(f, text, "In the article details")
                    for f in blocklist_findings(detail, blocklist)
                )
        findings.extend(blocklist_findings(text.body, blocklist))
    for value in meta.search_meta():
        if value:
            findings.extend(
                _relocate(f, text, SEARCH_META_WHERE) for f in blocklist_findings(value, blocklist)
            )
    return findings


def blocklist_gate_findings(
    text: ArticleText, article: Article, blocklist: Blocklist
) -> list[Finding]:
    """Blocklist findings on the bytes that ship: the document, media alt texts and names."""
    findings = blocklist_text_findings(text, blocklist)
    if not blocklist.configured:
        return findings
    for media in article.media:
        for value in (media.alt_text, media.filename, media.name):
            if value:
                findings.extend(
                    _relocate(f, text, "In a media file's alt text or name")
                    for f in blocklist_findings(value, blocklist)
                )
    return findings


def forbidden_topic_findings(text: ArticleText, policy: EmployerPolicy) -> list[Finding]:
    """Mentions of the employer policy's forbidden topics (by topic number, never the topic):
    ``domain.confidentiality.forbidden_topic_findings`` over the bytes that ship, the search
    title and description included (they ship as the page's ``seo``)."""
    found = domain_forbidden_topic_findings(text.checked, policy)
    if text.document is not None:
        found = [_relocate(finding, text) for finding in found]
    for value in text.meta.search_meta():
        if value:
            found.extend(
                _relocate(finding, text, SEARCH_META_WHERE)
                for finding in domain_forbidden_topic_findings(value, policy)
            )
    return found


def classified_text(text: ArticleText) -> str:
    """What the classifier reads: the bytes that ship in the document (:attr:`ArticleText.checked`),
    then the search title and description, so a combination of details across them is seen
    together. Spans past the document are in the search metadata."""
    search = [value for value in text.meta.search_meta() if value]
    return "\n\n".join([text.checked, *search])


async def classifier_draft(
    text: ArticleText,
    *,
    classifier: ConfidentialityClassifier | None,
    origin: Origin,
    job_id: str | None,
) -> GateDraft:
    """The classifier and mosaic check over :func:`classified_text` (callers wrap it in
    ``defer_on_brake``)."""
    draft = GateDraft.of(GateName.CONFIDENTIALITY)
    if classifier is None:
        return draft.with_unavailable("classifier_unavailable")
    classified = classified_text(text)
    try:
        checks = await classifier.classify([classified], origin=origin, job_id=job_id)
    except AiUseNotConfirmed:
        return draft.with_unavailable("ai_use_not_confirmed")
    except ServiceUnavailable as exc:
        reason = "ai_unavailable" if exc.name == "ai" else "classifier_unavailable"
        return draft.with_unavailable(reason)
    check = checks[0] if checks else None
    if (
        check is None
        or check.passed is None
        or (check.content_sha256 is not None and check.content_sha256 != sha256_hex(classified))
    ):
        return draft.with_unavailable("classifier_unavailable")
    findings = [_classifier_finding(f, text) for f in check.findings]
    if check.passed is False and not any(f.severity == "block" for f in findings):
        findings.append(
            Finding(
                code="classifier-flagged",
                severity="block",
                message=(
                    "The confidentiality classifier flagged this article (a combination of "
                    "details could identify a client). Generalize the details."
                ),
                overridable=True,
            )
        )
    return draft.with_findings(findings)


def _classifier_finding(finding: Finding, text: ArticleText) -> Finding:
    hard = finding.code in BLOCKLIST_CODES
    if finding.end is not None and finding.end > len(text.checked):
        relocated = _relocate(finding, text, SEARCH_META_WHERE)
    elif text.document is not None:
        relocated = _relocate(finding, text)
    else:
        relocated = finding
    return relocated.model_copy(update={"overridable": not hard})
