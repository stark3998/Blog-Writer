"""Approval readiness: what stands between a draft post and its approval, for Today.

:func:`approval_readiness` reads only the post and the facts the caller passes (the state of a
derivative's article, whether the blocklist is saved and the employer AI-use policy confirmed),
so the planner's Today can call it for every draft without I/O (it receives it from the wiring,
:mod:`blogwriter.main`; the planner may not import this package). It follows the approve route
(:mod:`.routes`) rule for rule:

- a derivative is approved only after its article (``needs_article``; a missing article blocks);
- the blocklist must be saved, the payload must match the text, a time-sensitive post must not
  expire before its slot, and findings only an edit, a setting or a new run of the checks clears
  block (``blocked``, with short ``blockers`` and the ``fix`` that clears them first);
- the derived-claims check must have read the current text (``checks_stale``) and passed, or
  failed only on sentences the owner confirmed (:func:`~.checks.claims_resolved`); confirmable
  sentences not yet confirmed are ``needs_confirmation`` (``to_confirm`` counts them);
- the slides or the card must be rendered (``needs_render``) and the slot still ahead
  (``slot_passed``).

Each blocker says what clears it (``ApprovalFix``). A check that failed closed on a setting asks
for that setting while it is missing (``settings``: "Save your blocklist first", never "Matches
the blocklist"), and for a new run once it is saved (``run_checks``). Lint and near-duplicates
run again when the owner approves, so their stored results count only while they are about the
current content (a stale one blocks nothing here), and the lint's own note that the blocklist is
not saved never does (the blocklist is a blocker of its own, and the lint at approval reads the
saved one). Slot conflicts with other posts are left to the approve route. Blockers are
owner-facing phrases without content.
"""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from datetime import datetime
from typing import Final

from blogwriter.domain.base import parse_iso
from blogwriter.domain.common import Finding, blocking
from blogwriter.domain.confidentiality import BLOCKLIST_CODE, BLOCKLIST_NOT_CONFIGURED_CODE
from blogwriter.domain.posts import (
    ApprovalFix,
    ApprovalReadiness,
    ApprovalState,
    CheckState,
    Post,
)
from blogwriter.domain.states import ArticleStatus
from blogwriter.linkedin.posts.carousel import media_missing
from blogwriter.linkedin.posts.checks import (
    UNSUPPORTED_CLAIM,
    claim_confirmable,
    claim_confirmed,
    claims_content_sha256,
    claims_resolved,
    lint_content_sha256,
    near_duplicate_content_sha256,
    numerals,
    published_texts,
)
from blogwriter.linkedin.posts.derive import APPROVED_ARTICLE_STATUSES
from blogwriter.linkedin.posts.serialize import payload_matches

__all__ = ["MAX_BLOCKERS", "approval_readiness"]

MAX_BLOCKERS: Final = 6
"""Blockers listed per post (the composer lists every finding)."""

_FIX_ORDER: Final[Mapping[ApprovalFix, int]] = {
    "settings": 0,
    "edit": 1,
    "run_checks": 2,
    "slot": 3,
}
"""What clears blockers first: a missing setting stops every draft and leaves the checks it
stopped incomplete; an edit means the checks run again anyway; a slot is picked when approving."""


@dataclass(frozen=True, slots=True)
class _Blocker:
    text: str
    fix: ApprovalFix


@dataclass(frozen=True, slots=True)
class _Settings:
    """The settings a check can fail closed on, as they are now."""

    blocklist: bool
    ai_use: bool


_SAVE_BLOCKLIST: Final = _Blocker("Save your blocklist first", "settings")
_CONFIRM_AI_USE: Final = _Blocker("Confirm the AI-use policy", "settings")

_SOURCE_CODES: Final = frozenset(
    {
        "attribution-missing",
        "attribution-not-inline",
        "attribution-title-missing",
        "attribution-url",
        "sources-slide-missing",
    }
)
_BLOCKLIST_HIT_CODES: Final = frozenset({BLOCKLIST_CODE, "claims-blocklist-hit"})
_UNFINISHED_CODES: Final = frozenset({"claims-unavailable", "claims-check-failed"})
_LINT_UNFINISHED: Final = frozenset({"slop-unavailable"})
_LINT_SKIPPED: Final = frozenset({BLOCKLIST_NOT_CONFIGURED_CODE})
"""The lint's note that the blocklist is not saved: the blocklist blocks on its own while it is
not, and the lint at approval reads it once it is."""


def _count(n: int, one: str, many: str) -> str:
    return f"{n} {one if n == 1 else many}"


_CLAIM_PHRASES: Final[Mapping[str, tuple[str, str]]] = {
    "numbered": (
        "sentence with a number not in the material",
        "sentences with numbers not in the material",
    ),
    "number": ("number not in the material", "numbers not in the material"),
    "unlocated": ("claim not in the material", "claims not in the material"),
    "source": ("source to name", "sources to name"),
    "other": ("other claims problem", "other claims problems"),
}
_CLAIM_ONCE: Final[Mapping[str, _Blocker]] = {
    "source-missing": _Blocker("A source no longer exists", "edit"),
    "blocklist-hit": _Blocker("Matches the blocklist", "edit"),
    "unfinished": _Blocker("The claims check did not finish", "run_checks"),
    "empty-text": _Blocker("The post has no text", "edit"),
}


def _span(texts: Mapping[str, str], finding: Finding) -> str | None:
    field, start, end = finding.field, finding.start, finding.end
    if field is None or start is None or end is None:
        return None
    text = texts.get(field)
    if text is None or start >= end or end > len(text):
        return None
    return text[start:end]


def _category(finding: Finding, texts: Mapping[str, str]) -> str:
    """What a blocking claims finding the owner cannot confirm is about."""
    code = finding.code
    if code == UNSUPPORTED_CLAIM:
        quote = finding.quote if finding.quote is not None else _span(texts, finding)
        return "numbered" if quote is not None and numerals(quote) else "unlocated"
    if code == "unsupported-number":
        return "number"
    if code in _SOURCE_CODES:
        return "source"
    if code in _BLOCKLIST_HIT_CODES:
        return "blocklist-hit"
    if code == BLOCKLIST_NOT_CONFIGURED_CODE:
        return "blocklist-unsaved"
    if code == "ai-use-not-confirmed":
        return "ai-use"
    if code in _UNFINISHED_CODES:
        return "unfinished"
    if code in ("source-missing", "empty-text"):
        return code
    return "other"


def _claim_blocker(category: str, count: int, settings: _Settings) -> _Blocker:
    """The blocker for ``count`` claims findings of ``category``. A check that failed closed on
    a setting asks for the setting while it is missing, and for a new run once it is saved."""
    if category == "blocklist-unsaved":
        if not settings.blocklist:
            return _SAVE_BLOCKLIST
        return _Blocker("Claims checked before the blocklist was saved", "run_checks")
    if category == "ai-use":
        if not settings.ai_use:
            return _CONFIRM_AI_USE
        return _Blocker("Claims checked before AI use was confirmed", "run_checks")
    once = _CLAIM_ONCE.get(category)
    if once is not None:
        return once
    one, many = _CLAIM_PHRASES[category]
    return _Blocker(_count(count, one, many), "edit")


def _current(state: CheckState | None, sha: str) -> CheckState | None:
    return state if state is not None and state.content_sha256 == sha else None


def _claims(post: Post, settings: _Settings) -> tuple[bool, int, list[_Blocker]]:
    """``(current, to_confirm, blockers)`` of the derived-claims check."""
    state = _current(post.derived_claims, claims_content_sha256(post))
    if state is None:
        return False, 0, []
    if state.passed or claims_resolved(post, state):
        return True, 0, []
    texts = dict(published_texts(post))
    pending: set[tuple[str, str]] = set()
    counts: Counter[str] = Counter()
    found = blocking(state.findings)
    for finding in found:
        quote = claim_confirmable(finding, texts)
        if quote is not None and finding.field is not None:
            if not claim_confirmed(post, finding.field, quote):
                pending.add((finding.field, quote))
            continue
        counts[_category(finding, texts)] += 1
    blockers = [_claim_blocker(category, count, settings) for category, count in counts.items()]
    if state.truncated and len(found) == len(state.findings):
        # A cut result whose findings are all blockers may hide one (``claims_resolved``).
        blockers.append(_Blocker("More claims than the check could list", "edit"))
    if not pending and not blockers:
        blockers.append(_Blocker("The claims check failed", "run_checks"))
    return True, len(pending), blockers


def _lint(post: Post) -> list[_Blocker]:
    state = _current(post.lint, lint_content_sha256(post))
    if state is None or state.passed:
        return []
    # Blockers are never the findings a cut leaves out (``cap_findings``).
    found = blocking(state.findings)
    edits = [f for f in found if f.code not in _LINT_SKIPPED and f.code not in _LINT_UNFINISHED]
    blockers: list[_Blocker] = []
    if edits or not found:
        problems = _count(max(len(edits), 1), "problem in the text", "problems in the text")
        blockers.append(_Blocker(problems, "edit"))
    if any(f.code in _LINT_UNFINISHED for f in found):
        blockers.append(_Blocker("The lint did not finish", "run_checks"))
    return blockers


def _near_duplicate(post: Post) -> list[_Blocker]:
    state = _current(post.near_duplicate, near_duplicate_content_sha256(post))
    if state is None or state.passed:
        return []
    codes = {finding.code for finding in blocking(state.findings)}
    if "near-duplicate" in codes:
        return [_Blocker("Too close to a recent post", "edit")]
    return [_Blocker("The duplicate check did not run", "run_checks")]


def _ordered(blockers: Iterable[_Blocker]) -> list[_Blocker]:
    """Each phrase once, what clears it first leading (a stable sort: the order found within)."""
    unique: dict[str, _Blocker] = {}
    for blocker in blockers:
        unique.setdefault(blocker.text, blocker)
    return sorted(unique.values(), key=lambda blocker: _FIX_ORDER[blocker.fix])


def approval_readiness(
    post: Post,
    *,
    now: datetime,
    article_status: ArticleStatus | None,
    blocklist_configured: bool,
    ai_use_confirmed: bool,
) -> ApprovalReadiness:
    """How close the draft ``post`` is to approval at ``now`` (see the module docs).

    ``article_status`` is the state of the post's article (``post.article_id``), ``None`` when
    it was not found; it is ignored for a post without an article. ``blocklist_configured`` and
    ``ai_use_confirmed`` are the settings as they are now.
    """
    settings = _Settings(blocklist=blocklist_configured, ai_use=ai_use_confirmed)
    claims_current, to_confirm, claim_blockers = _claims(post, settings)
    blockers: list[_Blocker] = []
    if post.article_id is not None and article_status is None:
        blockers.append(_Blocker("Its article no longer exists", "edit"))
    if not blocklist_configured:
        blockers.append(_SAVE_BLOCKLIST)
    blockers.extend(claim_blockers)
    blockers.extend(_lint(post))
    blockers.extend(_near_duplicate(post))
    if not payload_matches(post):
        blockers.append(_Blocker("Save the text again", "edit"))
    slot = post.slot
    if (
        slot is not None
        and post.time_sensitive
        and post.expires_at is not None
        and slot.utc > post.expires_at
    ):
        blockers.append(_Blocker("It expires before its slot", "slot"))
    state: ApprovalState
    if (
        post.article_id is not None
        and article_status is not None
        and article_status not in APPROVED_ARTICLE_STATUSES
    ):
        state = "needs_article"
    elif blockers:
        state = "blocked"
    elif not claims_current:
        state = "checks_stale"
    elif media_missing(post):
        state = "needs_render"
    elif to_confirm:
        state = "needs_confirmation"
    elif slot is not None and parse_iso(slot.utc) <= now:
        state = "slot_passed"
    else:
        state = "ready"
    ordered = _ordered(blockers)
    return ApprovalReadiness(
        state=state,
        to_confirm=to_confirm,
        blockers=tuple(blocker.text for blocker in ordered[:MAX_BLOCKERS]),
        fix=ordered[0].fix if ordered else None,
    )
