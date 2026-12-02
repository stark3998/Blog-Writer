"""Today: the owner's action inbox, computed from documents on every request.

Nothing here is stored: each item is derived from the document that needs the owner (a
proposed plan, a pending interview, an article in review, a post due within two hours, a due
reminder...). Only ``reply``, ``snapshot`` and ``kit_confirm`` come from stored reminders. Item
ids are stable (``<kind>:<document id>``), titles are at most 80 characters, links are
same-origin paths, and items are sorted by priority, then due time.

Each item also says what it is about, so the owner can tell items apart without opening them:
the post (its hook, pillar, format, lane and slot), the article (title, pillar, format, word
count, status and since when, and its gates on the current text), the interview (the piece it
belongs to, its open questions and whether it is still pending or expired) or the plan (its posts
and flagship). A draft post carries its
approval readiness (``post.approval``): the one next step (``ready``, ``needs_confirmation``,
``blocked``, ``slot_passed``, ``checks_stale``, ``needs_render``, ``needs_article``) and, when it
is blocked, what clears that first (``fix``) from :class:`~blogwriter.domain.posts.ReadinessCheck`,
which the posts package implements and the wiring passes in (the planner may not import the posts
package); its link opens the part of the post that step needs (``&focus=``), the article first,
or Settings > Policy when only a setting clears it.

Owner inputs are setup items (low priority, titled as what to do). The two every draft waits on,
the blocklist and the employer AI-use policy, rise to high priority while there are drafts, and
say so.

Reads are summaries over bounded queries; a document that cannot be read is skipped (Today is
informational: the actions it links to re-check everything).
"""

from __future__ import annotations

import asyncio
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from typing import Final

from pydantic import ValidationError

from blogwriter.backups import restore_drill_due
from blogwriter.db import Filter, NotFound, OrderBy, Store
from blogwriter.domain.articles import Article
from blogwriter.domain.backups import BackupStatus
from blogwriter.domain.base import parse_iso, to_iso
from blogwriter.domain.docstore import InvalidStoredDocument, find_docs, read_doc, read_singleton
from blogwriter.domain.golive import GONE_POSTS, slot_post_gone
from blogwriter.domain.planner import Reminder, WeekPlan
from blogwriter.domain.posts import (
    ApprovalFix,
    ApprovalReadiness,
    ApprovalState,
    Post,
    ReadinessCheck,
    Slot,
)
from blogwriter.domain.settings import Blocklist, EmployerPolicy, LinkedInConnection
from blogwriter.domain.slots import weekly_slot
from blogwriter.domain.states import (
    ArticleStatus,
    ConnectionStatus,
    InterviewStatus,
    KitState,
    PlanStatus,
    PostStatus,
    ReminderStatus,
)
from blogwriter.domain.stories import Interview
from blogwriter.domain.weeks import add_days, local_date_time, plan_id, weekday_of
from blogwriter.jobs.models import Job
from blogwriter.jobs.scheduler import ScheduleItem
from blogwriter.kb import owner_inputs
from blogwriter.planner.links import article_href, plan_href, post_href
from blogwriter.planner.missed import missed_offer
from blogwriter.planner.models import (
    MAX_TODAY_HOOK,
    MAX_TODAY_TITLE,
    PRIORITY_RANK,
    Priority,
    Today,
    TodayApproval,
    TodayArticle,
    TodayGates,
    TodayInterview,
    TodayItem,
    TodayKind,
    TodayPlan,
    TodayPost,
    TodayRefs,
    TodaySlot,
    TodayWeek,
)
from blogwriter.planner.plan import PlanRules, clean_title, slot_refs
from blogwriter.planner.proposal import load_rules
from blogwriter.planner.reminders import dismissed_at, snapshot_logged
from blogwriter.planner.scorecard import compute_scorecard
from blogwriter.planner.slots import current_week_start, local_label, week_bounds

__all__ = ["PUBLISH_SOON", "build_today"]

PUBLISH_SOON: Final = timedelta(hours=2)
"""A one-click post whose slot is this close shows "tap to publish"."""
VETO_SOON: Final = timedelta(hours=48)
STUCK_JOBS: Final = timedelta(days=14)
_LIMIT: Final = 50
_LANE_LABELS: Final = {
    "derivative": "derivative",
    "native": "native",
    "quick_take": "quick-take",
    "repurpose": "repurposed",
}
_KIT_HANDLED: Final = frozenset({KitState.NATIVELY_SCHEDULED, KitState.POSTED})
_FOCUS: Final[Mapping[ApprovalState, str]] = {
    "ready": "approval",
    "slot_passed": "approval",
    "needs_confirmation": "claims",
    "blocked": "checks",
    "checks_stale": "checks",
    "needs_render": "slides",
}
"""The part of the post composer each approval step opens (``?focus=``): the sentences to
confirm (``claims``), the checks, the slides or the approval (``blocked`` by what clears it first:
``_BLOCKED_FOCUS``)."""
_BLOCKED_FOCUS: Final[Mapping[ApprovalFix, str]] = {"slot": "approval"}
"""A post blocked only by its slot opens the approval (an edit or a new run: the checks)."""
_POLICY_HREF: Final = "/settings/policy"
"""Settings > Policy: the blocklist and the employer AI-use policy."""
_INPUT_TITLES: Final[Mapping[str, str]] = {
    "linkedin_samples": "Add past LinkedIn posts you wrote by hand",
    "stories_approved": "Approve stories for the writer to draw on",
    "povs_per_pillar": "Approve POVs for each pillar",
    "blocklist": "Save your blocklist of client and internal project names",
    "employer_policy": "Save your employer's social media policy and disclaimer",
    "ai_use_confirmed": "Confirm the employer AI-use policy",
    "brand_kit": "Finish the brand kit for carousels and images",
    "linkedin_connected": "Connect LinkedIn",
    "watchlist": "Add niche voices to your watchlist",
    "eval_labels": "Label the eval topics",
}
"""Owner inputs on Today, as what to do (the checklist in Settings > Policy names them as done
states, ``kb.inputs``); an unknown code keeps its checklist label."""
_MAX_FLAGSHIP: Final = 150
_MONTHS: Final = (
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
)


def _title(prefix: str, name: str | None = None) -> str:
    text = f"{prefix}: {name}" if name else prefix
    return clean_title(text, limit=MAX_TODAY_TITLE) or prefix[:MAX_TODAY_TITLE]


def _item(
    kind: TodayKind,
    doc_id: str,
    title: str,
    href: str,
    *,
    priority: Priority = "normal",
    due_at: str | None = None,
    refs: TodayRefs | None = None,
    post: TodayPost | None = None,
    article: TodayArticle | None = None,
    interview: TodayInterview | None = None,
    plan: TodayPlan | None = None,
) -> TodayItem:
    return TodayItem(
        id=f"{kind}:{doc_id}",
        kind=kind,
        title=_title(title),
        href=href,
        due_at=due_at,
        priority=priority,
        refs=refs or TodayRefs(),
        post=post,
        article=article,
        interview=interview,
        plan=plan,
    )


@dataclass(frozen=True, slots=True)
class _Names:
    """What item contexts read from the settings: the zone of slot labels, pillar and format
    pack names by id."""

    zone: str
    pillars: Mapping[str, str]
    packs: Mapping[str, str]

    @classmethod
    def of(cls, rules: PlanRules) -> _Names:
        return cls(
            zone=rules.cadence.timezone,
            pillars={pillar.id: pillar.name for pillar in rules.pillars.pillars},
            packs={pack.id: pack.name for pack in rules.packs.packs},
        )


def _hook(post: Post) -> str | None:
    """The post's first non-empty line, cut at a word boundary (``None``: no text yet)."""
    line = next((line for line in post.display_text.splitlines() if line.strip()), "")
    return clean_title(line, limit=MAX_TODAY_HOOK) or None


def slot_label(utc: str, zone: str) -> str:
    """``Thu Dec 3 at 10:00``: the local day, date and time of a slot (posts a week apart stay
    apart, unlike the titles' ``Thu 10:00``)."""
    local_day, clock = local_date_time(utc, zone)
    day = date.fromisoformat(local_day)
    return f"{weekday_of(local_day).capitalize()} {_MONTHS[day.month - 1]} {day.day} at {clock}"


def _slot(slot: Slot | None, zone: str) -> TodaySlot | None:
    return TodaySlot(utc=slot.utc, label=slot_label(slot.utc, zone)) if slot is not None else None


def _post_context(
    post: Post, names: _Names, readiness: ApprovalReadiness | None = None
) -> TodayPost:
    approval = (
        TodayApproval(
            state=readiness.state,
            to_confirm=readiness.to_confirm,
            blockers=list(readiness.blockers),
            fix=readiness.fix,
        )
        if readiness is not None
        else None
    )
    return TodayPost(
        hook=_hook(post),
        pillar=post.pillar,
        pillar_name=names.pillars.get(post.pillar),
        format=post.format,
        lane=post.lane,
        slot=_slot(post.slot, names.zone),
        approval=approval,
    )


def _gates(article: Article) -> TodayGates:
    """The gate report on the article's current text (a report for an older text is stale)."""
    report = article.gates
    if report is None:
        return TodayGates(state="not_run")
    if report.content_sha256 != article.compute_sha256():
        return TodayGates(state="stale")
    failing = report.blocking()
    return TodayGates(state="failing", failing=failing) if failing else TodayGates(state="passed")


def _article_context(article: Article, names: _Names) -> TodayArticle:
    meta = article.meta
    return TodayArticle(
        title=meta.title,
        pillar=meta.pillar,
        pillar_name=names.pillars.get(meta.pillar) if meta.pillar is not None else None,
        format=meta.format,
        format_name=names.packs.get(meta.format) if meta.format is not None else None,
        word_count=article.word_count,
        status=article.status,
        since=article.status_changed_at,
        last_error=article.last_error,
        gates=_gates(article),
    )


def _week_label(week_start: str) -> str:
    day = date.fromisoformat(week_start)
    return f"{day:%b} {day.day}"


# --------------------------------------------------------------------------------------------
# Plans and quick takes
# --------------------------------------------------------------------------------------------


async def _plan_items(store: Store, rules: PlanRules, *, now: datetime) -> list[TodayItem]:
    zone = rules.cadence.timezone
    week = current_week_start(now, zone)
    following = add_days(week, 7)
    plans = await find_docs(
        store,
        WeekPlan,
        [Filter("weekStart", ">=", week)],
        order_by=OrderBy("weekStart"),
        limit=8,
    )
    items: list[TodayItem] = []
    approved: list[WeekPlan] = []
    for stored in plans:
        plan = stored.doc
        if plan.status is PlanStatus.APPROVED and plan.week_start in (week, following):
            approved.append(plan)
        if plan.status is not PlanStatus.PROPOSED:
            continue
        if plan.mode == "away" and not plan.slots and plan.flagship is None:
            continue
        if plan.week_start == following:
            title = "Approve next week's plan"
        elif plan.week_start == week:
            title = "Approve this week's plan"
        else:
            title = f"Approve the plan for the week of {_week_label(plan.week_start)}"
        research = weekly_slot(plan.week_start, rules.cadence.research_start, plan.timezone)
        flagship = plan.flagship
        working_title = (
            clean_title(flagship.title, limit=_MAX_FLAGSHIP) if flagship is not None else ""
        )
        items.append(
            _item(
                "approve_plan",
                plan.id,
                title,
                plan_href(plan.week_start),
                priority="high",
                due_at=research.utc,
                refs=TodayRefs(week_start=plan.week_start),
                plan=TodayPlan(
                    week_start=plan.week_start,
                    posts=len(plan.slots),
                    flagship=working_title or None,
                ),
            )
        )
    if approved:
        items.extend(await _take_items(store, approved, rules, now=now))
    return items


async def _take_items(
    store: Store, plans: Sequence[WeekPlan], rules: PlanRules, *, now: datetime
) -> list[TodayItem]:
    """Quick-take slots still waiting for the owner's take ("What's your take?"). A slot whose
    take was archived, expired or deleted waits again (``domain.golive.slot_post_gone``): the
    owner takes it anew without a plan edit."""
    grace = timedelta(minutes=rules.cadence.missed_slot_grace_minutes)
    zone = rules.cadence.timezone
    since = to_iso(now - timedelta(days=21))
    found = await find_docs(
        store,
        Post,
        [Filter("lane", "==", "quick_take"), Filter("createdAt", ">=", since)],
        limit=_LIMIT,
    )
    statuses = {stored.doc.id: stored.doc.status for stored in found}
    takes = [stored.doc for stored in found if stored.doc.status not in GONE_POSTS]
    linked = {(post.week_plan_id, post.plan_slot_id) for post in takes if post.plan_slot_id}
    unlinked_ideas = {post.idea_id for post in takes if post.plan_slot_id is None and post.idea_id}
    items: list[TodayItem] = []
    for plan in plans:
        for slot in plan.slots:
            if slot.lane != "quick_take":
                continue
            if parse_iso(slot.slot.utc) + grace <= now:
                continue
            if slot.post_id is not None and not await _take_gone(store, slot.post_id, statuses):
                continue
            refs = slot_refs(slot)
            # Filled: a take written for this slot (the post names it; a crash between the
            # post and the plan write leaves only that side), or one written from the slot's
            # idea before posts named their slot. Never "a take on the same day".
            if (plan.id, slot.id) in linked or (
                refs.idea_id is not None and refs.idea_id in unlinked_ideas
            ):
                continue
            query = f"take={slot.id}&week={plan.week_start}"
            href = (
                f"/calendar/ideas?idea={refs.idea_id}&{query}"
                if refs.idea_id is not None
                else f"/calendar/ideas?{query}"
            )
            items.append(
                _item(
                    "take_needed",
                    f"{plan.id}:{slot.id}",
                    f"What's your take? Quick-take slot {local_label(slot.slot.utc, zone)}",
                    href,
                    priority="high",
                    due_at=slot.slot.utc,
                    refs=TodayRefs(idea_id=refs.idea_id, week_start=plan.week_start),
                )
            )
    return items


async def _take_gone(store: Store, post_id: str, known: Mapping[str, PostStatus]) -> bool:
    """The post a planned slot names is archived, expired or deleted: the takes query's status
    when it saw the post, else a read. A post that cannot be read keeps its slot."""
    status = known.get(post_id)
    if status is not None:
        return status in GONE_POSTS
    try:
        return await slot_post_gone(store, post_id)
    except InvalidStoredDocument:
        return False


async def _away_kit_items(store: Store, rules: PlanRules, *, now: datetime) -> list[TodayItem]:
    """Away weeks: the kit posts still to schedule in LinkedIn, one item per week.

    Switching a week to ``away`` moves its approved one-click posts to the ready-to-post kit
    (``planner.approval``), so nobody is asked to tap at a slot while away: the owner schedules
    them natively in LinkedIn beforehand. The item names how many are left and opens the first
    one's kit; it leaves Today once every post of the week is scheduled (or posted)."""
    zone = rules.cadence.timezone
    week = current_week_start(now, zone)
    plans = await find_docs(
        store,
        WeekPlan,
        [Filter("weekStart", ">=", week)],
        order_by=OrderBy("weekStart"),
        limit=8,
    )
    items: list[TodayItem] = []
    for stored in plans:
        plan = stored.doc
        if plan.mode != "away" or plan.status is PlanStatus.CLOSED:
            continue
        start, end = week_bounds(plan.week_start, plan.timezone)
        found = await find_docs(
            store,
            Post,
            [
                Filter("status", "==", PostStatus.KIT.value),
                Filter("slot.utc", ">=", max(start, to_iso(now))),
                Filter("slot.utc", "<", end),
            ],
            limit=_LIMIT,
        )
        waiting = sorted(
            (
                post.doc
                for post in found
                if post.doc.slot is not None
                and (post.doc.kit is None or post.doc.kit.state not in _KIT_HANDLED)
            ),
            key=lambda post: (post.slot.utc if post.slot is not None else "", post.id),
        )
        first = waiting[0] if waiting else None
        if first is None or first.slot is None:
            continue
        count = len(waiting)
        noun = "post" if count == 1 else "posts"
        items.append(
            _item(
                "schedule_kit",
                plan.id,
                f"Away week of {_week_label(plan.week_start)}: schedule {count} {noun} in LinkedIn",
                post_href(first),
                priority="high",
                due_at=first.slot.utc,
                refs=TodayRefs(post_id=first.id, week_start=plan.week_start),
            )
        )
    return items


# --------------------------------------------------------------------------------------------
# Interviews and articles
# --------------------------------------------------------------------------------------------


async def _piece_titles(store: Store, interviews: Sequence[Interview]) -> dict[str, str | None]:
    """The title of each interview's piece by id: its article's title, or its post's hook."""
    article_ids = sorted({i.article_id for i in interviews if i.article_id is not None})
    post_ids = sorted(
        {i.post_id for i in interviews if i.article_id is None and i.post_id is not None}
    )
    titles: dict[str, str | None] = {}
    if article_ids:
        found = await find_docs(store, Article, [Filter("id", "in", article_ids)], limit=_LIMIT)
        titles.update((stored.doc.id, stored.doc.meta.title) for stored in found)
    if post_ids:
        posts = await find_docs(store, Post, [Filter("id", "in", post_ids)], limit=_LIMIT)
        titles.update((stored.doc.id, _hook(stored.doc)) for stored in posts)
    return titles


async def _interview_items(store: Store) -> list[TodayItem]:
    found = await find_docs(
        store,
        Interview,
        [Filter("status", "in", [InterviewStatus.PENDING.value, InterviewStatus.EXPIRED.value])],
        limit=_LIMIT,
    )
    interviews = [stored.doc for stored in found]
    titles = await _piece_titles(store, interviews) if interviews else {}
    items: list[TodayItem] = []
    for interview in interviews:
        open_questions = max(1, len(interview.questions) - len(interview.answers))
        noun = "question" if open_questions == 1 else "questions"
        piece = interview.article_id or interview.post_id
        href = f"/studio/{piece}/interview" if piece is not None else "/studio"
        items.append(
            _item(
                "answer_interview",
                interview.id,
                f"Answer {open_questions} quick {noun}",
                href,
                priority="high" if interview.status is InterviewStatus.PENDING else "normal",
                due_at=interview.due_at,
                refs=TodayRefs(
                    interview_id=interview.id,
                    article_id=interview.article_id,
                    post_id=interview.post_id,
                ),
                interview=TodayInterview(
                    title=titles.get(piece) if piece is not None else None,
                    questions=open_questions,
                    status="pending" if interview.status is InterviewStatus.PENDING else "expired",
                ),
            )
        )
    return items


async def _article_items(store: Store, *, now: datetime, names: _Names) -> list[TodayItem]:
    zone = names.zone
    stamp = to_iso(now)
    attention = await find_docs(
        store,
        Article,
        [
            Filter(
                "status",
                "in",
                [ArticleStatus.IN_REVIEW.value, ArticleStatus.NEEDS_ATTENTION.value],
            )
        ],
        limit=_LIMIT,
    )
    pending = await find_docs(
        store,
        Article,
        [
            Filter("status", "==", ArticleStatus.APPROVED.value),
            Filter("publish.auto", "==", True),
            Filter("publish.publishAt", ">", stamp),
        ],
        limit=_LIMIT,
    )
    items: list[TodayItem] = []
    for stored in attention:
        article = stored.doc
        if article.purpose != "flagship":
            continue
        name = article.meta.title or "your article"
        refs = TodayRefs(article_id=article.id)
        context = _article_context(article, names)
        if article.status is ArticleStatus.NEEDS_ATTENTION:
            items.append(
                _item(
                    "needs_attention",
                    article.id,
                    _title("Needs you", name),
                    article_href(article.id),
                    priority="high",
                    refs=refs,
                    article=context,
                )
            )
        elif article.last_error == "publish_late":
            items.append(
                _item(
                    "review_article",
                    article.id,
                    "Publish time passed: approve again",
                    article_href(article.id),
                    priority="high",
                    refs=refs,
                    article=context,
                )
            )
        else:
            items.append(
                _item(
                    "review_article",
                    article.id,
                    _title("Review", name),
                    article_href(article.id),
                    refs=refs,
                    article=context,
                )
            )
    for stored in pending:
        article = stored.doc
        publish_at = article.publish.publish_at
        if publish_at is None or article.purpose != "flagship":
            continue
        soon = parse_iso(publish_at) - now < VETO_SOON
        items.append(
            _item(
                "veto_window",
                article.id,
                f"Auto-publishes {local_label(publish_at, zone)}: review or veto",
                article_href(article.id),
                priority="high" if soon else "normal",
                due_at=publish_at,
                refs=TodayRefs(article_id=article.id),
                article=_article_context(article, names),
            )
        )
    return items


# --------------------------------------------------------------------------------------------
# Posts
# --------------------------------------------------------------------------------------------


class _Approvals:
    """The approval readiness of draft posts (``post.approval``), when the wiring passed a
    :class:`~blogwriter.domain.posts.ReadinessCheck`. It reads what a post does not hold once
    per request: whether the blocklist is saved, whether the employer AI-use policy is confirmed
    and the state of each draft's article."""

    def __init__(
        self,
        check: ReadinessCheck,
        *,
        blocklist: bool,
        ai_use: bool,
        articles: Mapping[str, Article],
    ):
        self._check = check
        self._blocklist = blocklist
        self._ai_use = ai_use
        self._articles = articles

    @classmethod
    async def load(
        cls, store: Store, check: ReadinessCheck | None, drafts: Sequence[Post], *, now: datetime
    ) -> _Approvals | None:
        if check is None or not drafts:
            return None
        stamp = to_iso(now)
        blocklist, _ = await read_singleton(store, Blocklist, now=stamp)
        policy, _ = await read_singleton(store, EmployerPolicy, now=stamp)
        ids = sorted({post.article_id for post in drafts if post.article_id is not None})
        articles: dict[str, Article] = {}
        if ids:
            found = await find_docs(store, Article, [Filter("id", "in", ids)], limit=_LIMIT * 2)
            articles = {stored.doc.id: stored.doc for stored in found}
        return cls(
            check,
            blocklist=blocklist.configured,
            ai_use=policy.ai_use_confirmed,
            articles=articles,
        )

    def of(self, post: Post, *, now: datetime) -> ApprovalReadiness:
        article = self._articles.get(post.article_id) if post.article_id is not None else None
        return self._check(
            post,
            now=now,
            article_status=article.status if article is not None else None,
            blocklist_configured=self._blocklist,
            ai_use_confirmed=self._ai_use,
        )


def _approve_href(post: Post, readiness: ApprovalReadiness | None) -> str:
    """The composer at the part the next step needs, the article a derivative waits for, or
    Settings > Policy when a setting clears the blockers first."""
    href = post_href(post, "posts")
    if readiness is None:
        return href
    if readiness.state == "needs_article" and post.article_id is not None:
        return article_href(post.article_id)
    focus = _FOCUS.get(readiness.state)
    if readiness.state == "blocked" and readiness.fix is not None:
        if readiness.fix == "settings":
            return _POLICY_HREF
        focus = _BLOCKED_FOCUS.get(readiness.fix, focus)
    return f"{href}&focus={focus}" if focus is not None else href


async def _post_items(
    store: Store,
    rules: PlanRules,
    *,
    now: datetime,
    names: _Names,
    readiness: ReadinessCheck | None = None,
) -> list[TodayItem]:
    cadence = rules.cadence
    zone = cadence.timezone
    grace = timedelta(minutes=cadence.missed_slot_grace_minutes)
    found = await find_docs(
        store,
        Post,
        [
            Filter(
                "status",
                "in",
                [
                    PostStatus.DRAFT.value,
                    PostStatus.APPROVED.value,
                    PostStatus.STAGED.value,
                    PostStatus.MISSED.value,
                    PostStatus.NEEDS_ATTENTION.value,
                    PostStatus.KIT.value,
                ],
            )
        ],
        limit=_LIMIT * 2,
    )
    posts = [stored.doc for stored in found]
    drafts = [post for post in posts if post.status is PostStatus.DRAFT]
    approvals = await _Approvals.load(store, readiness, drafts, now=now)
    items: list[TodayItem] = []
    for post in posts:
        lane = _LANE_LABELS.get(post.lane, post.lane)
        refs = TodayRefs(post_id=post.id, article_id=post.article_id)
        slot = post.slot
        when = local_label(slot.utc, zone) if slot is not None else None
        match post.status:
            case PostStatus.DRAFT:
                soon = slot is not None and parse_iso(slot.utc) - now < timedelta(hours=24)
                title = f"Approve the {lane} post" + (f" for {when}" if when else "")
                approval = approvals.of(post, now=now) if approvals is not None else None
                items.append(
                    _item(
                        "approve_post",
                        post.id,
                        title,
                        _approve_href(post, approval),
                        priority="high" if soon else "normal",
                        due_at=slot.utc if slot is not None else None,
                        refs=refs,
                        post=_post_context(post, names, approval),
                    )
                )
            case PostStatus.APPROVED | PostStatus.STAGED | PostStatus.KIT:
                if slot is None:
                    continue
                kit = post.status is PostStatus.KIT
                if kit and post.kit is not None and post.kit.state in _KIT_HANDLED:
                    continue  # scheduled in LinkedIn (LinkedIn posts it) or already posted
                if not kit and post.go_live_mode != "one_click":
                    continue
                moment = parse_iso(slot.utc)
                if not (moment - PUBLISH_SOON <= now < moment + grace):
                    continue
                label = local_label(slot.utc, zone)
                action = "post it from the kit" if kit else "tap to publish"
                title = (
                    f"Post at {label}: {action}"
                    if now < moment
                    else f"Your {label} slot is open: {action}"
                )
                items.append(
                    _item(
                        "publish_post",
                        post.id,
                        title,
                        post_href(post),
                        priority="urgent",
                        due_at=slot.utc,
                        refs=refs,
                        post=_post_context(post, names),
                    )
                )
            case PostStatus.MISSED:
                offer = await missed_offer(store, post, cadence, now=now)
                label = when or "slot"
                if offer is not None:
                    title = f"Missed {label}. Next free slot: {local_label(offer.utc, zone)}"
                elif post.time_sensitive:
                    title = f"Missed {label}. It expires before the next free slot"
                else:
                    title = f"Missed {label}. Pick a new time"
                items.append(
                    _item(
                        "missed_slot",
                        post.id,
                        title,
                        post_href(post),
                        priority="high",
                        due_at=offer.utc if offer is not None else None,
                        refs=refs,
                        post=_post_context(post, names),
                    )
                )
            case PostStatus.NEEDS_ATTENTION:
                attempt = post.intent is not None and post.intent.status == "unknown"
                # Only a publish attempt whose answer never came asks about LinkedIn; anything
                # else (a failed generation) is fixed on the post itself.
                items.append(
                    _item(
                        "needs_attention",
                        post.id,
                        "Check LinkedIn: did your post go out?"
                        if attempt
                        else "Post generation failed: regenerate or archive it",
                        post_href(post) if attempt else post_href(post, "posts"),
                        priority="high",
                        refs=refs,
                        post=_post_context(post, names),
                    )
                )
            case _:
                continue
    return items


# --------------------------------------------------------------------------------------------
# Reminders
# --------------------------------------------------------------------------------------------


async def _reminder_items(store: Store, *, now: datetime, names: _Names) -> list[TodayItem]:
    stamp = to_iso(now)
    found = await find_docs(
        store,
        Reminder,
        [
            Filter("status", "in", [ReminderStatus.PENDING.value, ReminderStatus.SENT.value]),
            Filter("dueAt", "<=", stamp),
            Filter("expiresAt", ">", stamp),
        ],
        limit=_LIMIT,
    )
    reminders = [stored.doc for stored in found if dismissed_at(stored.doc) is None]
    post_ids = sorted({r.target_id for r in reminders if r.target_kind == "post" and r.target_id})
    posts: dict[str, Post] = {}
    if post_ids:
        found_posts = await find_docs(store, Post, [Filter("id", "in", post_ids)])
        posts = {stored.doc.id: stored.doc for stored in found_posts}
    items: list[TodayItem] = []
    for reminder in reminders:
        post = posts.get(reminder.target_id or "")
        if post is None or post.status in (PostStatus.ARCHIVED, PostStatus.DELETED):
            continue
        if reminder.reminder_kind == "snapshot" and snapshot_logged(post, reminder):
            continue
        if reminder.reminder_kind == "kit_confirm" and (
            post.status is not PostStatus.KIT
            or (post.kit is not None and post.kit.state is KitState.POSTED)
        ):
            continue
        priority: Priority = "normal" if reminder.reminder_kind == "snapshot" else "high"
        items.append(
            TodayItem(
                id=f"{reminder.reminder_kind}:{reminder.id}",
                kind=reminder.reminder_kind,
                title=reminder.title,
                href=reminder.url,
                due_at=reminder.due_at,
                priority=priority,
                refs=TodayRefs(reminder_id=reminder.id, post_id=post.id),
                post=_post_context(post, names),
            )
        )
    return items


# --------------------------------------------------------------------------------------------
# System: stuck jobs, schedules waiting, LinkedIn, owner inputs, restore drill
# --------------------------------------------------------------------------------------------


async def _job_items(store: Store, *, now: datetime) -> list[TodayItem]:
    since = to_iso(now - STUCK_JOBS)
    raws = await store.find(
        "jobs",
        [
            Filter("kind", "==", "job"),
            Filter("status", "==", "quarantined"),
            Filter("updatedAt", ">=", since),
        ],
        limit=20,
    )
    items: list[TodayItem] = []
    for raw in raws:
        try:
            job = Job.from_body(raw.body)
        except ValidationError:
            continue
        items.append(
            _item(
                "needs_attention",
                job.id,
                f"A {job.type} job is stuck: retry it",
                f"/settings/system?job={job.id}",
                priority="high",
                refs=TodayRefs(job_id=job.id),
            )
        )
    return items


async def _schedule_items(store: Store) -> list[TodayItem]:
    raws = await store.find(
        "jobs",
        [Filter("kind", "==", "schedule"), Filter("status", "==", "needs_confirmation")],
        limit=20,
    )
    items: list[TodayItem] = []
    for raw in raws:
        try:
            item = ScheduleItem.from_body(raw.body)
        except ValidationError:
            continue
        items.append(
            _item(
                "schedule_confirm",
                item.id,
                _title("Confirm a missed run", item.name),
                f"/settings/slots?schedule={item.id}",
                priority="high",
                due_at=item.pending_run_at,
                refs=TodayRefs(schedule_id=item.id),
            )
        )
    return items


async def _connection_items(store: Store, *, now: datetime) -> list[TodayItem]:
    connection, _ = await read_singleton(store, LinkedInConnection, now=to_iso(now))
    if connection.status is ConnectionStatus.NEEDS_RECONNECT:
        title, priority = "Reconnect LinkedIn: one-click publishing is off", "urgent"
    elif connection.status is ConnectionStatus.CONNECTED and connection.banner_due(now):
        title = f"LinkedIn token day {connection.token_day(now)}: reconnect before day 60"
        priority = "high"
    else:
        return []
    return [
        _item(
            "reconnect_linkedin",
            connection.id,
            title,
            "/settings/integrations",
            priority=priority,
        )
    ]


def _input_title(code: str, label: str, have: int | None, need: int | None) -> str:
    """What to do for an open owner input, with how far along it is where it is counted."""
    title = _INPUT_TITLES.get(code, label)
    return f"{title} ({have} of {need})" if have is not None and need is not None else title


async def _owner_input_items(store: Store, *, now: datetime) -> list[TodayItem]:
    inputs = await owner_inputs(store, now=now)
    return [
        _item(
            "owner_input",
            item.code,
            _input_title(item.code, item.label, item.have, item.need),
            item.href,
            priority="low",
        )
        for item in inputs.items
        if not item.done
    ]


def _waiting_title(code: str, drafts: int) -> str | None:
    """The title of an owner input every draft waits on, while there are ``drafts``."""
    if code == "blocklist":
        noun = "1 draft post waits" if drafts == 1 else f"{drafts} draft posts wait"
        return f"Save your blocklist: {noun} on it"
    if code == "ai_use_confirmed":
        return "Confirm the employer AI-use policy: the claims check waits on it"
    return None


def _raise_settings(items: Sequence[TodayItem]) -> list[TodayItem]:
    """``items`` with the owner inputs every draft waits on raised while there are drafts: no
    draft is approved before the blocklist is saved, and none passes the claims check before
    the employer AI-use policy is confirmed. High priority, saying so."""
    drafts = sum(1 for item in items if item.kind == "approve_post")
    if drafts == 0:
        return list(items)
    raised: list[TodayItem] = []
    for item in items:
        code = item.id.removeprefix("owner_input:") if item.kind == "owner_input" else None
        title = _waiting_title(code, drafts) if code is not None else None
        raised.append(
            item.model_copy(update={"title": _title(title), "priority": "high"})
            if title is not None
            else item
        )
    return raised


async def _restore_items(store: Store, *, now: datetime) -> list[TodayItem]:
    status, _ = await read_singleton(store, BackupStatus, now=to_iso(now))
    if not restore_drill_due(status, now=now):
        return []
    return [
        _item(
            "restore_drill",
            status.id,
            "Run the monthly restore drill",
            "/settings/system?backups=restore-drill",
            priority="low",
        )
    ]


# --------------------------------------------------------------------------------------------
# Today
# --------------------------------------------------------------------------------------------


async def build_today(
    store: Store, *, now: datetime, readiness: ReadinessCheck | None = None
) -> Today:
    """``GET /api/today``: the week (mode, plan status, this week's scorecard so far) and the
    items, most urgent first. ``readiness`` (from the wiring) fills draft posts'
    ``post.approval``; without it they carry none."""
    rules = await load_rules(store, now=now)
    names = _Names.of(rules)
    cadence = rules.cadence
    zone = cadence.timezone
    week = current_week_start(now, zone)
    try:
        plan: WeekPlan | None = (await read_doc(store, WeekPlan, plan_id(week))).doc
    except NotFound:
        plan = None
    groups = await asyncio.gather(
        _plan_items(store, rules, now=now),
        _interview_items(store),
        _article_items(store, now=now, names=names),
        _post_items(store, rules, now=now, names=names, readiness=readiness),
        _away_kit_items(store, rules, now=now),
        _reminder_items(store, now=now, names=names),
        _job_items(store, now=now),
        _schedule_items(store),
        _connection_items(store, now=now),
        _owner_input_items(store, now=now),
        _restore_items(store, now=now),
    )
    items = _raise_settings([item for group in groups for item in group])
    items.sort(key=lambda item: (PRIORITY_RANK[item.priority], item.due_at or "~", item.id))
    scorecard = await compute_scorecard(
        store, week_start=week, zone=zone, pillar_ids=rules.pillar_ids, now=now
    )
    return Today(
        generated_at=to_iso(now),
        week=TodayWeek(
            week_start=week,
            mode=plan.mode if plan is not None else cadence.default_mode,
            plan_status=plan.status if plan is not None else None,
            scorecard=scorecard,
        ),
        items=items,
    )
