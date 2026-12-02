import type { components } from '@/lib/api/schema';

/**
 * Today's test documents, shaped like the server's (`components['schemas']`). Times are relative
 * to the moment a builder runs, so "due in 25 minutes" stays true whatever the clock says.
 */

type Schemas = components['schemas'];
export type Today = Schemas['Today'];
export type TodayItem = Schemas['TodayItem'];
export type TodayWeek = Schemas['TodayWeek'];
export type TodayPost = Schemas['TodayPost'];
export type TodayArticle = Schemas['TodayArticle'];
export type TodayApproval = Schemas['TodayApproval'];
export type ApprovalState = Schemas['ApprovalState'];
export type ApprovalFix = Schemas['ApprovalFix'];
export type Scorecard = Schemas['Scorecard'];
export type SystemStatus = Schemas['SystemStatus'];
export type AutonomyView = Schemas['AutonomyView'];
export type WeekScorecard = Schemas['WeekScorecard'];
export type Post = Schemas['Post'];
export type PostEntry = Schemas['Versioned_Post_'];

const MINUTE = 60_000;

/** An ISO timestamp `minutes` from now (negative: in the past). */
export function inMinutes(minutes: number): string {
  return new Date(Date.now() + minutes * MINUTE).toISOString();
}

export function scorecard(overrides: Partial<Scorecard> = {}): Scorecard {
  return {
    postsPublished: 2,
    postsWithOwnerSignal: 1,
    replies: 4,
    substantiveComments: 3,
    onPillarShare: 1,
    computedAt: inMinutes(-5),
    ...overrides,
  };
}

export function todayWeek(overrides: Partial<TodayWeek> = {}): TodayWeek {
  return { weekStart: '2026-11-23', mode: 'normal', planStatus: 'approved', scorecard: scorecard(), ...overrides };
}

export function todayItem(overrides: Partial<TodayItem> & Pick<TodayItem, 'kind' | 'title' | 'href'>): TodayItem {
  return { id: `${overrides.kind}:${overrides.title.length.toString(16)}`, priority: 'normal', refs: {}, ...overrides };
}

/** A slot `minutes` from now, labelled as the server labels it (the planner's zone). */
export function todaySlot(minutes: number, label = 'Mon Nov 30 at 10:00'): NonNullable<TodayPost['slot']> {
  return { utc: inMinutes(minutes), label };
}

/** What a Today item says about its post (`TodayItem.post`). */
export function todayPost(overrides: Partial<TodayPost> = {}): TodayPost {
  return {
    hook: 'We gave every agent its own identity in a week.',
    pillar: 'agents',
    pillarName: 'AI agents & security',
    format: 'text',
    lane: 'native',
    slot: null,
    ...overrides,
  };
}

/** What a Today item says about its article (`TodayItem.article`). */
export function todayArticle(overrides: Partial<TodayArticle> = {}): TodayArticle {
  return {
    title: 'Okta to Entra field notes',
    pillar: 'identity',
    pillarName: 'Identity modernization',
    format: 'deep-explainer',
    formatName: 'Deep explainer',
    wordCount: 1840,
    status: 'in_review',
    since: inMinutes(-60 * 24 * 3),
    lastError: null,
    gates: { state: 'not_run', failing: [] },
    ...overrides,
  };
}

/** The part of the composer each step opens, as the server links it (`planner.today`). */
const STATE_HREF: Readonly<Record<ApprovalState, string>> = {
  ready: 'approval',
  slot_passed: 'approval',
  needs_confirmation: 'claims',
  blocked: 'checks',
  checks_stale: 'checks',
  needs_render: 'slides',
  needs_article: '',
};

function approvalHref(postId: string, state: ApprovalState, fix: ApprovalFix | undefined): string {
  if (state === 'needs_article') return '/studio/art-9/draft';
  if (state === 'blocked' && fix === 'settings') return '/settings/policy';
  const focus = state === 'blocked' && fix === 'slot' ? 'approval' : STATE_HREF[state];
  return `/studio/${postId}/posts?post=${postId}&focus=${focus}`;
}

/**
 * A draft post on Today in one approval state, its slot `slotMinutes` from now (2 days by
 * default). A blocked one says what clears it first (`fix`, an edit by default), as the server does.
 */
export function approvalItem(
  postId: string,
  state: ApprovalState,
  {
    hook,
    toConfirm = 0,
    blockers = [],
    fix = state === 'blocked' ? 'edit' : undefined,
    slotMinutes = 60 * 48,
    post = {},
  }: {
    hook: string;
    toConfirm?: number;
    blockers?: string[];
    fix?: ApprovalFix;
    slotMinutes?: number | null;
    post?: Partial<TodayPost>;
  },
): TodayItem {
  const slot = slotMinutes === null ? null : todaySlot(slotMinutes, 'Fri Dec 4 at 10:00');
  return todayItem({
    id: `approve_post:${postId}`,
    kind: 'approve_post',
    title: 'Approve the native post for Fri 10:00',
    href: approvalHref(postId, state, fix),
    priority: slotMinutes !== null && slotMinutes < 60 * 24 ? 'high' : 'normal',
    dueAt: slot?.utc ?? null,
    refs: { postId },
    post: todayPost({ hook, slot, approval: { state, toConfirm, blockers, ...(fix ? { fix } : {}) }, ...post }),
  });
}

/** An owner input as the server sends it: a quiet setup item, or raised while drafts wait on it. */
export function ownerInput(code: string, title: string, priority: TodayItem['priority'] = 'low'): TodayItem {
  return todayItem({ id: `owner_input:${code}`, kind: 'owner_input', title, href: '/settings/policy', priority });
}

/** A busy Monday: a post to publish, a plan to approve, an interview, a reply and a snapshot reminder. */
export function busyItems(): TodayItem[] {
  return [
    todayItem({
      id: 'publish_post:post-1',
      kind: 'publish_post',
      title: 'Post at 10:00 AM: tap to publish',
      href: '/studio/post-1/go-live?post=post-1',
      priority: 'urgent',
      dueAt: inMinutes(25),
      refs: { postId: 'post-1' },
      post: todayPost({ slot: todaySlot(25) }),
    }),
    todayItem({
      id: 'approve_plan:plan-2026-11-30',
      kind: 'approve_plan',
      title: 'Approve next week’s plan',
      href: '/calendar/plan?week=2026-11-30',
      priority: 'high',
      dueAt: inMinutes(60 * 30),
      refs: { weekStart: '2026-11-30' },
      plan: { weekStart: '2026-11-30', posts: 3, flagship: 'Scope agent tokens per tool call' },
    }),
    todayItem({
      id: 'answer_interview:intv-1',
      kind: 'answer_interview',
      title: 'Answer 2 quick questions',
      href: '/studio/art-1/interview',
      priority: 'high',
      dueAt: inMinutes(-90),
      refs: { interviewId: 'intv-1', articleId: 'art-1' },
      interview: { title: 'Okta to Entra field notes', questions: 2, status: 'pending' },
    }),
    todayItem({
      id: 'reply:rem-reply-1',
      kind: 'reply',
      title: 'Live for 15 min: reply to comments on your post',
      href: '/today?engage=post-9',
      priority: 'high',
      dueAt: inMinutes(-2),
      refs: { reminderId: 'rem-reply-1', postId: 'post-9' },
      post: todayPost({ hook: 'Shared keys made every agent look like the same person.', pillar: 'identity', pillarName: 'Identity modernization' }),
    }),
    todayItem({
      id: 'snapshot:rem-snap-1',
      kind: 'snapshot',
      title: 'Log the 48-hour numbers for your post',
      href: '/today?snapshot=post-8',
      priority: 'normal',
      dueAt: inMinutes(-30),
      refs: { reminderId: 'rem-snap-1', postId: 'post-8' },
      post: todayPost({ hook: 'Agents need identities, not shared keys.', pillar: 'governance', pillarName: 'AI governance' }),
    }),
    // Nothing waits on it here (no drafts): a quiet setup item, titled as the server titles it.
    ownerInput('blocklist', 'Save your blocklist of client and internal project names'),
  ];
}

export function todayResponse({ items = busyItems(), week = todayWeek() }: { items?: TodayItem[]; week?: TodayWeek } = {}): Today {
  return { generatedAt: inMinutes(0), week, items };
}

export function systemStatus(overrides: Partial<SystemStatus> = {}): SystemStatus {
  const on = { state: 'on' as const };
  return {
    safeMode: false,
    boot: null,
    runner: { running: true, claimed: 0, schedulerRunning: true },
    schedules: { state: 'current', reason: null, seededAt: inMinutes(-60), retrying: false },
    brake: { spendTodayUsd: 1.2, thresholdUsd: 5, engaged: false },
    services: {
      ai: on,
      storage: on,
      render: on,
      fetcher: on,
      webiq: on,
      vault: on,
      push: on,
      portfolio: on,
      embeddings: on,
      linkedin: on,
    },
    expiry: { linkedinTokenDay: 12, patExpiresAt: null },
    buildSha: 'abc1234',
    ...overrides,
  };
}

export function autonomyView({ paused = false }: { paused?: boolean } = {}): AutonomyView {
  return {
    settings: {
      item: {
        id: 'autonomy',
        schemaVersion: 1,
        createdAt: inMinutes(-60 * 24 * 30),
        updatedAt: inMinutes(-60),
        autoPublishEnabled: false,
        paused,
        pausedAt: paused ? inMinutes(-60) : null,
      },
      etag: '"autonomy-1"',
    },
    decision: { allowed: false, reasons: ['auto_publish_off'] },
  };
}

export function scorecardHistory(): WeekScorecard[] {
  return [
    {
      weekStart: '2026-11-16',
      scorecard: scorecard({ postsPublished: 3, replies: 2, substantiveComments: 3, onPillarShare: 0.67 }),
    },
  ];
}

export function post(overrides: Partial<Post> = {}): Post {
  return {
    id: 'post-8',
    schemaVersion: 1,
    createdAt: inMinutes(-60 * 24 * 4),
    updatedAt: inMinutes(-60 * 47),
    status: 'posted',
    statusChangedAt: inMinutes(-60 * 47),
    lane: 'native',
    pillar: 'agents',
    format: 'text',
    displayText: 'Agents need identities, not shared keys.\n\nHere is what we changed.',
    payload: '',
    approvalCurrent: false,
    goLiveMode: 'one_click',
    timeSensitive: false,
    reviewOnly: false,
    postedAt: inMinutes(-60 * 47),
    snapshots: [],
    ...overrides,
  };
}

export function postEntry(overrides: Partial<Post> = {}, etag = '"post-8-v1"'): PostEntry {
  return { item: post(overrides), etag };
}
