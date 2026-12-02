import {
  CalendarClock,
  CalendarX2,
  ChartNoAxesColumn,
  ClipboardCheck,
  DatabaseBackup,
  FilePen,
  Hourglass,
  Lightbulb,
  ListChecks,
  MessageSquareReply,
  Mic,
  Send,
  Stamp,
  TriangleAlert,
  Unplug,
  type LucideIcon,
} from 'lucide-react';
import { parsePath } from 'react-router';

import type { components } from '@/lib/api/schema';

import { timeOf } from './time';

/**
 * What each kind of Today item means to the owner (contract W-B4, `TodayItem.kind`): the word
 * that names it, the one action its button takes, its icon and what it counts as in the header's
 * chips. Titles, links, the context of each item (`post`, `article`, `interview`, `plan`) and the
 * order come from the server (`GET /api/today`, sorted by priority, then due time); the page groups
 * the items into sections (`arrangeInbox`).
 */

export type Today = components['schemas']['Today'];
export type TodayItem = components['schemas']['TodayItem'];
export type TodayKind = components['schemas']['TodayKind'];
export type TodayWeek = components['schemas']['TodayWeek'];
export type TodayPost = components['schemas']['TodayPost'];
export type TodayArticle = components['schemas']['TodayArticle'];
export type TodayInterview = components['schemas']['TodayInterview'];
export type TodayApproval = components['schemas']['TodayApproval'];
export type ApprovalState = components['schemas']['ApprovalState'];
export type ApprovalFix = components['schemas']['ApprovalFix'];
export type GatesState = components['schemas']['GatesState'];
export type Priority = components['schemas']['Priority'];
export type Scorecard = components['schemas']['Scorecard'];

/** What an item counts as in the header's chips ("8 posts", "15 articles", "1 interview"). */
export type Subject = 'posts' | 'articles' | 'interviews' | 'plans' | 'replies' | 'numbers' | 'other' | 'setup';

export interface KindMeta {
  /** The word for the kind: "Publish", "Interview", "Needs you". */
  readonly label: string;
  /** The item's one action, as its button says it (post approvals and reviews say more: `describeItem`). */
  readonly action: string;
  readonly icon: LucideIcon;
  readonly subject: Subject;
}

export const KIND_META: Readonly<Record<TodayKind, KindMeta>> = {
  publish_post: { label: 'Publish', action: 'Go live', icon: Send, subject: 'posts' },
  approve_plan: { label: 'Week plan', action: 'Review the plan', icon: CalendarClock, subject: 'plans' },
  approve_post: { label: 'Post to approve', action: 'Review the post', icon: Stamp, subject: 'posts' },
  review_article: { label: 'Article to review', action: 'Review', icon: FilePen, subject: 'articles' },
  veto_window: { label: 'Auto-publish', action: 'Review or veto', icon: Hourglass, subject: 'articles' },
  answer_interview: { label: 'Interview', action: 'Answer', icon: Mic, subject: 'interviews' },
  take_needed: { label: 'Your take', action: 'Add your take', icon: Lightbulb, subject: 'posts' },
  reply: { label: 'Reply', action: 'Reply', icon: MessageSquareReply, subject: 'replies' },
  snapshot: { label: 'Numbers', action: 'Log the numbers', icon: ChartNoAxesColumn, subject: 'numbers' },
  kit_confirm: { label: 'Did it go out?', action: 'Confirm it went out', icon: ClipboardCheck, subject: 'posts' },
  schedule_kit: { label: 'Away week', action: 'Schedule them in LinkedIn', icon: CalendarClock, subject: 'posts' },
  missed_slot: { label: 'Missed slot', action: 'Pick a new time', icon: CalendarX2, subject: 'posts' },
  needs_attention: { label: 'Needs you', action: 'Sort it out', icon: TriangleAlert, subject: 'other' },
  schedule_confirm: { label: 'Missed run', action: 'Confirm the run', icon: CalendarClock, subject: 'other' },
  reconnect_linkedin: { label: 'LinkedIn', action: 'Reconnect LinkedIn', icon: Unplug, subject: 'setup' },
  owner_input: { label: 'Set up', action: 'Set it up', icon: ListChecks, subject: 'setup' },
  restore_drill: { label: 'Upkeep', action: 'Run the drill', icon: DatabaseBackup, subject: 'setup' },
};

/** Meta for a kind, with a safe default for one a newer server adds. */
export function kindMeta(kind: string): KindMeta {
  return (KIND_META as Readonly<Record<string, KindMeta | undefined>>)[kind] ?? {
    label: 'To do',
    action: 'Open',
    icon: ListChecks,
    subject: 'other',
  };
}

/** Low-effort setup and upkeep items: a quiet list beside the inbox. */
export function isSetupKind(kind: string): boolean {
  return kind === 'owner_input' || kind === 'restore_drill';
}

/**
 * Items shown as notices above the inbox rather than as cards: LinkedIn reconnects, and setup
 * items the server raised because work waits on them (no draft can be approved before the
 * blocklist is saved, and none passes the claims check before the AI-use policy is confirmed).
 */
export function isNotice(item: Pick<TodayItem, 'kind' | 'priority'>): boolean {
  if (item.kind === 'reconnect_linkedin') return true;
  return isSetupKind(item.kind) && (item.priority === 'urgent' || item.priority === 'high');
}

export interface InboxParts {
  /** The cards, in the server's order (priority, then due time). */
  readonly cards: readonly TodayItem[];
  /** Owner inputs and the restore drill that nothing waits on. */
  readonly setup: readonly TodayItem[];
  /** LinkedIn reconnect banners, and setup items that work waits on. */
  readonly notices: readonly TodayItem[];
}

/** Splits the server's list into cards, setup items and notices, keeping its order. */
export function splitInbox(items: readonly TodayItem[]): InboxParts {
  const cards: TodayItem[] = [];
  const setup: TodayItem[] = [];
  const notices: TodayItem[] = [];
  for (const item of items) {
    if (isNotice(item)) notices.push(item);
    else if (isSetupKind(item.kind)) setup.push(item);
    else cards.push(item);
  }
  return { cards, setup, notices };
}

// ---- the header's chips ----------------------------------------------------------------------

/** What an item is about, for the chips: a failure counts with its post or article. */
export function subjectOf(item: TodayItem): Subject {
  if (item.kind === 'needs_attention') {
    if (item.article) return 'articles';
    if (item.post) return 'posts';
  }
  return kindMeta(item.kind).subject;
}

const SUBJECT_ORDER: readonly Exclude<Subject, 'setup'>[] = ['posts', 'articles', 'interviews', 'plans', 'replies', 'numbers', 'other'];

const SUBJECT_WORDS: Readonly<Record<Exclude<Subject, 'setup'>, (count: number) => string>> = {
  posts: (n) => (n === 1 ? '1 post' : `${String(n)} posts`),
  articles: (n) => (n === 1 ? '1 article' : `${String(n)} articles`),
  interviews: (n) => (n === 1 ? '1 interview' : `${String(n)} interviews`),
  plans: (n) => (n === 1 ? '1 plan' : `${String(n)} plans`),
  replies: (n) => (n === 1 ? '1 reply' : `${String(n)} replies`),
  numbers: (n) => `${String(n)} to log`,
  other: (n) => `${String(n)} to sort out`,
};

export interface SubjectCount {
  readonly subject: Exclude<Subject, 'setup'>;
  readonly count: number;
  /** "8 posts", "1 interview", "2 to sort out". */
  readonly label: string;
}

/** How many cards are about each subject, in a fixed order, leaving out the empty ones. */
export function subjectCounts(cards: readonly TodayItem[]): SubjectCount[] {
  const counts = new Map<Subject, number>();
  for (const item of cards) {
    const subject = subjectOf(item);
    counts.set(subject, (counts.get(subject) ?? 0) + 1);
  }
  return SUBJECT_ORDER.flatMap((subject) => {
    const count = counts.get(subject) ?? 0;
    return count > 0 ? [{ subject, count, label: SUBJECT_WORDS[subject](count) }] : [];
  });
}

// ---- sections ----------------------------------------------------------------------------------

/** The inbox's sections, in the order they are shown. */
export type SectionId = 'now' | 'posts' | 'articles' | 'other';

export const SECTION_TITLES: Readonly<Record<SectionId, string>> = {
  now: 'Needs you now',
  // Not "to approve": most drafts need a step first (each says which).
  posts: 'Draft posts',
  articles: 'Articles to review',
  other: 'Everything else',
};

const SECTION_ORDER: readonly SectionId[] = ['now', 'posts', 'articles', 'other'];

/** Due within this (or overdue), an item needs the owner now. */
export const NOW_WINDOW = 24 * 60 * 60 * 1000;

/** Failures and missed slots need the owner now whatever their due time. */
const ALWAYS_NOW: ReadonlySet<string> = new Set<TodayKind>(['needs_attention', 'missed_slot']);
/** Snapshot reminders are due once they show; logging the numbers is never urgent. */
const NEVER_NOW: ReadonlySet<string> = new Set<TodayKind>(['snapshot']);

/**
 * The section an item belongs to: "Needs you now" for the urgent, the overdue, what is due within
 * a day (an interview due today among them), failures, missed slots and the week's plan waiting
 * for approval (the week's work waits on it); then draft posts, articles to review (and the veto
 * window), and everything else.
 */
export function sectionOf(item: TodayItem, now: number): SectionId {
  if (item.priority === 'urgent' || ALWAYS_NOW.has(item.kind)) return 'now';
  if (item.kind === 'approve_plan' && item.priority === 'high') return 'now';
  const due = timeOf(item.dueAt);
  if (due !== undefined && due - now < NOW_WINDOW && !NEVER_NOW.has(item.kind)) return 'now';
  if (item.kind === 'approve_post') return 'posts';
  if (item.kind === 'review_article' || item.kind === 'veto_window') return 'articles';
  return 'other';
}

export interface InboxSection {
  readonly id: SectionId;
  readonly title: string;
  readonly items: readonly TodayItem[];
  /** "Up next" came from this section: its count is of the items after it ("3 more"). */
  readonly afterUpNext: boolean;
}

export interface ArrangedInbox {
  /** The most urgent item, shown first on its own ("Up next"); not repeated in its section. */
  readonly upNext: TodayItem | undefined;
  /** The other items by section, empty sections left out. */
  readonly sections: readonly InboxSection[];
}

const PRIORITY_RANK: Readonly<Record<Priority, number>> = { urgent: 0, high: 1, normal: 2, low: 3 };

function rank(item: TodayItem): number {
  return PRIORITY_RANK[item.priority];
}

/** Earliest first; items without a time last (stable otherwise). */
function byTime(time: (item: TodayItem) => number | undefined) {
  return (a: TodayItem, b: TodayItem) => (time(a) ?? Number.POSITIVE_INFINITY) - (time(b) ?? Number.POSITIVE_INFINITY);
}

const SORTS: Readonly<Record<SectionId, ((a: TodayItem, b: TodayItem) => number) | undefined>> = {
  // The server's order: priority, then due time.
  now: undefined,
  // By slot.
  posts: byTime((item) => timeOf(item.post?.slot?.utc ?? item.dueAt)),
  // Priority first (a publish time that passed), then the longest waiting.
  articles: (a, b) => rank(a) - rank(b) || byTime((item) => timeOf(item.article?.since))(a, b),
  other: undefined,
};

/** The cards in sections (see `sectionOf`), the most urgent one taken out as "Up next". */
export function arrangeInbox(cards: readonly TodayItem[], now: number): ArrangedInbox {
  const grouped = new Map<SectionId, TodayItem[]>();
  for (const item of cards) {
    const id = sectionOf(item, now);
    grouped.set(id, [...(grouped.get(id) ?? []), item]);
  }
  const sections: InboxSection[] = [];
  let upNext: TodayItem | undefined;
  for (const id of SECTION_ORDER) {
    const sort = SORTS[id];
    const items = sort ? [...(grouped.get(id) ?? [])].sort(sort) : (grouped.get(id) ?? []);
    const afterUpNext = upNext === undefined && items.length > 0;
    if (afterUpNext) upNext = items[0];
    const rest = afterUpNext ? items.slice(1) : items;
    if (rest.length > 0) sections.push({ id, title: SECTION_TITLES[id], items: rest, afterUpNext });
  }
  return { upNext, sections };
}

// ---- links -------------------------------------------------------------------------------------

/** Where an item opens: Today itself (a sheet on this page) or another page. */
export type ItemTarget =
  | { readonly kind: 'engage'; readonly postId: string | null }
  | { readonly kind: 'snapshot'; readonly postId: string }
  | { readonly kind: 'page'; readonly href: string };

/** Same-origin paths only: anything else (a full URL, `//host`, `javascript:`) opens Today. */
export function safeHref(href: string): string {
  return href.startsWith('/') && !href.startsWith('//') && !href.includes('\\') ? href : '/today';
}

/**
 * Reminders link back into Today (`/today?engage=<postId>`, `/today?snapshot=<postId>`): those open
 * the Engage panel or the snapshot form in place; every other link opens its page.
 */
export function itemTarget(item: Pick<TodayItem, 'href'>): ItemTarget {
  const href = safeHref(item.href);
  const { pathname, search } = parsePath(href);
  if (pathname !== '/today') return { kind: 'page', href };
  const params = new URLSearchParams(search);
  const snapshot = params.get('snapshot');
  if (snapshot) return { kind: 'snapshot', postId: snapshot };
  const engage = params.get('engage');
  if (engage !== null) return { kind: 'engage', postId: engage === '' ? null : engage };
  return { kind: 'page', href };
}
