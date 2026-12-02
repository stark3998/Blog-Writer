import {
  AlarmClock,
  CalendarX2,
  CircleAlert,
  CircleCheck,
  CircleDashed,
  CircleX,
  Clock,
  FileClock,
  FilePen,
  Hourglass,
  Images,
  MessageSquareQuote,
  RefreshCw,
  Settings2,
  TimerOff,
  type LucideIcon,
} from 'lucide-react';

import { GATES } from '@/features/studio/draft/model/gates';
import { lastErrorMessage } from '@/features/studio/draft/model/status';
import { humanize, LANE_LABEL, POST_FORMAT_LABEL } from '@/features/studio/piece/piece-status';

import {
  kindMeta,
  NOW_WINDOW,
  type ApprovalFix,
  type ApprovalState,
  type TodayApproval,
  type TodayArticle,
  type TodayInterview,
  type TodayItem,
  type TodayPost,
} from './items';
import { agoWords, dueLabel, momentWords, shortDate, spanWords, timeOf, type DueTone } from './time';

/**
 * Each Today item as the owner reads it: WHAT it is (the post's hook, the article's title), its
 * facts (kind, pillar, format, when), WHY it needs the owner (a state in plain words, never colour
 * alone) and WHAT to do (the one button, named for that state). Pure: the components pass `now`.
 */

export type StatusTone = 'success' | 'warn' | 'danger' | 'neutral';

export interface ItemStatus {
  readonly tone: StatusTone;
  readonly icon: LucideIcon;
  /** Plain words: "Ready to approve", "2 sentences to confirm", "Slot passed: pick a new time". */
  readonly label: string;
  /** What exactly: what blocks it, the failing gates, why an article stopped. */
  readonly detail?: string;
}

export interface ItemFact {
  readonly key: string;
  readonly text: string;
  readonly icon?: LucideIcon;
  /** For a time: overdue, soon or later (the words say it too). */
  readonly tone?: DueTone;
  /** The instant a time fact is about (`<time dateTime>`). */
  readonly dateTime?: string;
}

export interface ItemView {
  /** What it is: the post's hook, the article's title, the interview's piece, else the server's sentence. */
  readonly title: string;
  /** The title is the owner's writing (a hook or an article title), set in the reading serif. */
  readonly writing: boolean;
  /** The pillar whose thread runs down the row (posts and articles). */
  readonly pillar?: string;
  readonly facts: readonly ItemFact[];
  readonly status?: ItemStatus;
  /** Why it needs the owner, in the server's words, when the title is the content. */
  readonly why?: string;
  /** The button's words, named for the state ("Review and approve", "Confirm sentences", "Answer"). */
  readonly action: string;
}

// ---- posts -------------------------------------------------------------------------------------

interface ApprovalMeta {
  readonly tone: StatusTone;
  readonly icon: LucideIcon;
  readonly label: (approval: TodayApproval, post: TodayPost) => string;
  readonly action: (post: TodayPost) => string;
}

function sentences(count: number): string {
  if (count <= 0) return 'Sentences to confirm';
  return count === 1 ? '1 sentence to confirm' : `${String(count)} sentences to confirm`;
}

const card = (post: TodayPost) => post.format === 'image_card';

/**
 * A blocked post by what clears its blockers first (`approval.fix`): the button goes there (the
 * server's link agrees: Settings > Policy, the checks, or the approval for another slot).
 */
export const BLOCKED_META: Readonly<Record<ApprovalFix, ApprovalMeta>> = {
  settings: { tone: 'warn', icon: Settings2, label: () => 'Waiting on a setting', action: () => 'Open Blocklist & policy' },
  edit: { tone: 'danger', icon: CircleX, label: () => 'Needs an edit', action: () => 'Edit the post' },
  run_checks: { tone: 'warn', icon: RefreshCw, label: () => 'Checks need another run', action: () => 'Run checks' },
  slot: { tone: 'danger', icon: CalendarX2, label: () => 'Expires before its slot', action: () => 'Pick an earlier time' },
};

/** Each approval step: its badge and the button that does it (a blocked one: `BLOCKED_META`). */
export const APPROVAL_META: Readonly<Record<ApprovalState, ApprovalMeta>> = {
  // The button opens the post at its approval: the owner reads it there, then approves.
  ready: { tone: 'success', icon: CircleCheck, label: () => 'Ready to approve', action: () => 'Review and approve' },
  needs_confirmation: {
    tone: 'warn',
    icon: MessageSquareQuote,
    label: (approval) => sentences(approval.toConfirm),
    action: () => 'Confirm sentences',
  },
  blocked: BLOCKED_META.edit,
  slot_passed: {
    tone: 'danger',
    icon: CalendarX2,
    label: () => 'Slot passed: pick a new time',
    action: () => 'Pick a new time',
  },
  checks_stale: { tone: 'warn', icon: RefreshCw, label: () => 'Checks out of date', action: () => 'Run checks' },
  needs_render: {
    tone: 'warn',
    icon: Images,
    label: (_, post) => (card(post) ? 'Card not rendered' : 'Slides not rendered'),
    action: (post) => (card(post) ? 'Render the card' : 'Render the slides'),
  },
  needs_article: {
    tone: 'neutral',
    icon: FileClock,
    label: () => 'Approve its article first',
    action: () => 'Review the article',
  },
};

/** The approval step, or `undefined` (no readiness from the server). A slot that passed while
 * the page was open turns "ready" into "pick a new time". */
export function approvalState(post: TodayPost | null | undefined, now: number): ApprovalState | undefined {
  const state = post?.approval?.state;
  const slot = timeOf(post?.slot?.utc);
  if (state === 'ready' && slot !== undefined && slot <= now) return 'slot_passed';
  return state;
}

function lookup<T>(table: Readonly<Record<string, T>>, key: string): T | undefined {
  return Object.hasOwn(table, key) ? table[key] : undefined;
}

/**
 * The badge and button for a draft's step: a blocked one by what clears it first, the rest by
 * their step. `undefined` for a step this page does not know (a newer server): the item then
 * reads as a plain post to review rather than breaking the page.
 */
export function approvalMeta(post: TodayPost, state: ApprovalState): ApprovalMeta | undefined {
  if (state === 'blocked') {
    const fix = post.approval?.fix;
    return (fix ? lookup(BLOCKED_META, fix) : undefined) ?? BLOCKED_META.edit;
  }
  return lookup(APPROVAL_META, state);
}

/** A slot that passed, for a step that does not say so itself. */
const SLOT_PASSED_NOTE = 'Then pick a new time: the slot passed.';

/** "Native post", "From an article, carousel", "Quick take, poll". */
export function postPhrase(post: TodayPost): string {
  const lane = (LANE_LABEL as Readonly<Record<string, string | undefined>>)[post.lane] ?? humanize(post.lane);
  if (post.format === 'text') return lane;
  const format = (POST_FORMAT_LABEL as Readonly<Record<string, string | undefined>>)[post.format] ?? humanize(post.format);
  return `${lane}, ${format.toLowerCase()}`;
}

/** "Slot Fri Dec 4 at 10:00", "Slot Thu Dec 3 at 10:00 (in 3 h)", "Slot Wed Dec 2 at 10:00 passed 3 h ago". */
export function slotFact(post: TodayPost, now: number): ItemFact {
  const slot = post.slot;
  if (!slot) return { key: 'slot', text: 'No slot yet' };
  const at = timeOf(slot.utc);
  if (at === undefined) return { key: 'slot', text: `Slot ${slot.label}` };
  const left = at - now;
  if (left <= 0) {
    return { key: 'slot', text: `Slot ${slot.label} passed ${agoWords(-left)} ago`, tone: 'overdue', icon: AlarmClock, dateTime: slot.utc };
  }
  if (left < NOW_WINDOW) {
    return { key: 'slot', text: `Slot ${slot.label} (in ${spanWords(left)})`, tone: 'soon', icon: AlarmClock, dateTime: slot.utc };
  }
  return { key: 'slot', text: `Slot ${slot.label}`, tone: 'later', icon: Clock, dateTime: slot.utc };
}

function pillarFact(name: string | null | undefined, id: string | null | undefined): ItemFact[] {
  const text = name ?? (id ? humanize(id) : undefined);
  return text ? [{ key: 'pillar', text }] : [];
}

function approvalStatus(post: TodayPost, now: number): ItemStatus | undefined {
  const approval = post.approval;
  const state = approvalState(post, now);
  if (!approval || !state) return undefined;
  const meta = approvalMeta(post, state);
  if (!meta) return undefined;
  const sentences = (approval.blockers ?? []).map((blocker) => `${blocker}.`);
  const slot = timeOf(post.slot?.utc);
  if (state !== 'slot_passed' && slot !== undefined && slot <= now) sentences.push(SLOT_PASSED_NOTE);
  return {
    tone: meta.tone,
    icon: meta.icon,
    label: meta.label(approval, post),
    detail: sentences.length > 0 ? sentences.join(' ') : undefined,
  };
}

const DRAFT_WORDS: readonly (readonly [string, (count: number) => string])[] = [
  ['ready', (n) => `${String(n)} ready to approve`],
  ['needs_confirmation', (n) => `${String(n)} with sentences to confirm`],
  ['blocked:settings', (n) => `${String(n)} waiting on a setting`],
  ['blocked:edit', (n) => `${String(n)} ${n === 1 ? 'needs' : 'need'} an edit`],
  ['blocked:run_checks', (n) => `${String(n)} ${n === 1 ? 'needs' : 'need'} the checks run again`],
  ['blocked:slot', (n) => `${String(n)} ${n === 1 ? 'expires before its' : 'expire before their'} slot`],
  ['checks_stale', (n) => `${String(n)} with checks out of date`],
  ['needs_render', (n) => `${String(n)} to render`],
  ['slot_passed', (n) => `${String(n)} past ${n === 1 ? 'its' : 'their'} slot`],
  ['needs_article', (n) => `${String(n)} waiting on ${n === 1 ? 'its' : 'their'} article`],
];

/**
 * Where a list of draft posts stands, in a few words ("2 ready to approve, 3 need an edit"),
 * in the order of the steps; `undefined` when none says.
 */
export function draftSummary(items: readonly TodayItem[], now: number): string | undefined {
  const counts = new Map<string, number>();
  for (const item of items) {
    const post = item.post;
    const state = item.kind === 'approve_post' && post ? approvalState(post, now) : undefined;
    if (!post || !state) continue;
    const key = state === 'blocked' ? `blocked:${post.approval?.fix ?? 'edit'}` : state;
    counts.set(key, (counts.get(key) ?? 0) + 1);
  }
  const words = DRAFT_WORDS.flatMap(([key, say]) => {
    const count = counts.get(key);
    return count ? [say(count)] : [];
  });
  return words.length > 0 ? words.join(', ') : undefined;
}

// ---- articles ----------------------------------------------------------------------------------

function gatesStatus(article: TodayArticle): ItemStatus {
  const gates = article.gates;
  switch (gates.state) {
    case 'passed':
      return { tone: 'success', icon: CircleCheck, label: 'Gates passed' };
    case 'failing': {
      // A gate this page does not know yet (a newer server) is named from its code.
      const names = (gates.failing ?? []).map((gate) => lookup(GATES, gate)?.name ?? humanize(gate));
      return {
        tone: 'danger',
        icon: CircleX,
        label: names.length === 1 ? '1 gate failing' : `${String(names.length)} gates failing`,
        detail: names.join(', '),
      };
    }
    case 'stale':
      return { tone: 'warn', icon: RefreshCw, label: 'Gates out of date', detail: 'The text changed since they ran' };
    case 'not_run':
      return { tone: 'neutral', icon: CircleDashed, label: 'Gates not run yet' };
    default:
      return { tone: 'neutral', icon: CircleDashed, label: 'Gates' };
  }
}

/** "In review for 3 days", "Waiting for 2 h", "Approved 1 day ago". */
function sinceFact(article: TodayArticle, now: number): ItemFact[] {
  const since = timeOf(article.since);
  if (since === undefined) return [];
  const ago = agoWords(now - since);
  const text =
    article.status === 'in_review'
      ? `In review for ${ago}`
      : article.status === 'needs_attention'
        ? `Waiting for ${ago}`
        : `${humanize(article.status)} ${ago} ago`;
  return [{ key: 'since', text, dateTime: article.since }];
}

function articleFacts(article: TodayArticle, now: number): ItemFact[] {
  const format = article.formatName ?? (article.format ? humanize(article.format) : undefined);
  const words = article.wordCount > 0 ? [{ key: 'words', text: `${article.wordCount.toLocaleString('en-US')} words` }] : [];
  return [
    { key: 'kind', text: format ? `${format} article` : 'Article', icon: FilePen },
    ...pillarFact(article.pillarName, article.pillar),
    ...words,
    ...sinceFact(article, now),
  ];
}

function articleStatus(item: TodayItem, article: TodayArticle, now: number): ItemStatus | undefined {
  if (item.kind === 'needs_attention') {
    return { tone: 'danger', icon: CircleAlert, label: 'Needs you', detail: lastErrorMessage(article.lastError) };
  }
  if (item.kind === 'veto_window') {
    const at = timeOf(item.dueAt);
    return {
      tone: 'warn',
      icon: Hourglass,
      label: at === undefined ? 'Publishes on its own' : `Publishes on its own ${momentWords(at, now)}`,
    };
  }
  if (article.lastError === 'publish_late') {
    return { tone: 'danger', icon: CalendarX2, label: 'Publish time passed', detail: 'Approve it again to publish it' };
  }
  return gatesStatus(article);
}

// ---- interviews --------------------------------------------------------------------------------

/**
 * A pending interview holds its draft until the due time (pressing within a day); an expired one
 * let the draft go ahead without the answers (answering still adds them to the voice samples).
 */
function interviewStatus(item: TodayItem, interview: TodayInterview, now: number): ItemStatus {
  if (interview.status === 'expired') {
    return { tone: 'neutral', icon: TimerOff, label: 'Expired', detail: 'The draft went ahead without your answers.' };
  }
  const due = timeOf(item.dueAt);
  return {
    tone: due !== undefined && due - now < NOW_WINDOW ? 'warn' : 'neutral',
    icon: Hourglass,
    label: 'The draft waits for your answers',
  };
}

// ---- everything ----------------------------------------------------------------------------------

function dueFact(item: TodayItem, now: number): ItemFact[] {
  const due = dueLabel(item.dueAt, now);
  if (!due || !item.dueAt) return [];
  return [{ key: 'due', text: due.text, tone: due.tone, icon: due.tone === 'later' ? Clock : AlarmClock, dateTime: item.dueAt }];
}

const URGENT: ItemStatus = { tone: 'danger', icon: AlarmClock, label: 'Urgent' };

/** The slot matters for what has not gone out yet; a reminder's post went out already. */
const SLOT_KINDS: ReadonlySet<string> = new Set(['approve_post', 'publish_post']);

function describePost(item: TodayItem, post: TodayPost, now: number): ItemView {
  const meta = kindMeta(item.kind);
  const hook = post.hook ?? undefined;
  const facts: ItemFact[] = [
    { key: 'kind', text: postPhrase(post), icon: meta.icon },
    ...pillarFact(post.pillarName, post.pillar),
    ...(SLOT_KINDS.has(item.kind) ? [slotFact(post, now)] : []),
  ];
  const base = { title: hook ?? item.title, writing: hook !== undefined, pillar: post.pillar, facts };
  if (item.kind === 'approve_post') {
    const state = approvalState(post, now);
    const step = state ? approvalMeta(post, state) : undefined;
    return {
      ...base,
      status: approvalStatus(post, now),
      action: step ? step.action(post) : meta.action,
    };
  }
  let status: ItemStatus | undefined;
  if (item.kind === 'missed_slot') status = { tone: 'danger', icon: CalendarX2, label: 'Missed' };
  else if (item.kind === 'needs_attention') status = { tone: 'danger', icon: CircleAlert, label: 'Needs you' };
  else if (item.priority === 'urgent') status = URGENT;
  return { ...base, status, why: hook !== undefined ? item.title : undefined, action: meta.action };
}

/** The item as the owner reads it (see the module docs). */
export function describeItem(item: TodayItem, now: number): ItemView {
  const meta = kindMeta(item.kind);
  if (item.post) return describePost(item, item.post, now);
  if (item.article) {
    const article = item.article;
    const title = article.title ?? undefined;
    return {
      title: title ?? item.title,
      writing: title !== undefined,
      pillar: article.pillar ?? undefined,
      facts: articleFacts(article, now),
      status: articleStatus(item, article, now),
      action: meta.action,
    };
  }
  if (item.interview) {
    const { questions } = item.interview;
    const piece = item.interview.title ?? undefined;
    return {
      title: piece ?? item.title,
      writing: piece !== undefined,
      facts: [
        { key: 'kind', text: meta.label, icon: meta.icon },
        { key: 'questions', text: questions === 1 ? '1 question' : `${String(questions)} questions` },
        ...dueFact(item, now),
      ],
      status: interviewStatus(item, item.interview, now),
      action: meta.action,
    };
  }
  if (item.plan) {
    const { plan } = item;
    const flagship = plan.flagship ? [{ key: 'flagship', text: `Flagship: ${plan.flagship}` }] : [];
    return {
      title: item.title,
      writing: false,
      facts: [
        { key: 'kind', text: `Week of ${shortDate(plan.weekStart)}`, icon: meta.icon },
        { key: 'posts', text: plan.posts === 1 ? '1 post' : `${String(plan.posts)} posts` },
        ...flagship,
        ...dueFact(item, now),
      ],
      action: meta.action,
    };
  }
  let status: ItemStatus | undefined;
  if (item.kind === 'needs_attention') status = { tone: 'danger', icon: CircleAlert, label: 'Needs you' };
  else if (item.priority === 'urgent') status = URGENT;
  return {
    title: item.title,
    writing: false,
    facts: [{ key: 'kind', text: meta.label, icon: meta.icon }, ...dueFact(item, now)],
    status,
    action: meta.action,
  };
}
