// @vitest-environment node
import { describe, expect, it } from 'vitest';

import { approvalItem, inMinutes, todayArticle, todayItem, todayPost } from '../testing/fixtures';
import { APPROVAL_META, approvalState, BLOCKED_META, describeItem, draftSummary, postPhrase, slotFact } from './describe';
import type { ApprovalFix, ApprovalState, GatesState, TodayItem } from './items';

const NOW = Date.now();
/** An ISO time `minutes` from `NOW` exactly (the fixtures' `inMinutes` reads the clock again). */
const iso = (minutes: number) => new Date(NOW + minutes * 60_000).toISOString();
const HOOK = 'So I started at the gateway: every agent call passes through it.';

function view(item: TodayItem) {
  return describeItem(item, NOW);
}

describe('a post to approve', () => {
  it('says what it is: its hook in the reading serif, its kind, pillar and slot', () => {
    const item = approvalItem('post-1', 'ready', { hook: HOOK, slotMinutes: 60 * 48 });
    const described = view(item);
    expect(described).toMatchObject({ title: HOOK, writing: true, pillar: 'agents', action: 'Review and approve' });
    expect(described.facts.map((fact) => fact.text)).toEqual(['Native post', 'AI agents & security', 'Slot Fri Dec 4 at 10:00']);
    expect(described.status).toMatchObject({ tone: 'success', label: 'Ready to approve' });
  });

  it.each<[ApprovalState, { toConfirm?: number; blockers?: string[] }, string, string, string]>([
    // The button opens the post at its approval: it does not approve by itself.
    ['ready', {}, 'success', 'Ready to approve', 'Review and approve'],
    ['needs_confirmation', { toConfirm: 2 }, 'warn', '2 sentences to confirm', 'Confirm sentences'],
    ['needs_confirmation', { toConfirm: 1 }, 'warn', '1 sentence to confirm', 'Confirm sentences'],
    ['blocked', { blockers: ['1 number not in the material'] }, 'danger', 'Needs an edit', 'Edit the post'],
    ['slot_passed', {}, 'danger', 'Slot passed: pick a new time', 'Pick a new time'],
    ['checks_stale', {}, 'warn', 'Checks out of date', 'Run checks'],
    ['needs_render', {}, 'warn', 'Slides not rendered', 'Render the slides'],
    ['needs_article', {}, 'neutral', 'Approve its article first', 'Review the article'],
  ])('%s: a badge in plain words and the button for that step', (state, extra, tone, label, action) => {
    const slotMinutes = state === 'slot_passed' ? -60 : 60 * 48;
    const described = view(approvalItem('post-1', state, { hook: HOOK, slotMinutes, ...extra }));
    expect(described.status).toMatchObject({ tone, label });
    expect(described.action).toBe(action);
    expect(APPROVAL_META[state].action(todayPost())).not.toBe('');
  });

  it.each<[ApprovalFix, string, string, string]>([
    ['settings', 'warn', 'Waiting on a setting', 'Open Blocklist & policy'],
    ['edit', 'danger', 'Needs an edit', 'Edit the post'],
    ['run_checks', 'warn', 'Checks need another run', 'Run checks'],
    ['slot', 'danger', 'Expires before its slot', 'Pick an earlier time'],
  ])('blocked, cleared first by %s: says what it waits on and the button goes there', (fix, tone, label, action) => {
    const described = view(approvalItem('post-1', 'blocked', { hook: HOOK, blockers: ['Something'], fix }));
    expect(described.status).toMatchObject({ tone, label });
    expect(described.action).toBe(action);
    expect(BLOCKED_META[fix].action(todayPost())).toBe(action);
  });

  it('never tells an owner waiting on a setting to edit the post', () => {
    const described = view(
      approvalItem('post-1', 'blocked', { hook: HOOK, blockers: ['Save your blocklist first'], fix: 'settings' }),
    );
    expect(described).toMatchObject({ action: 'Open Blocklist & policy', status: { label: 'Waiting on a setting', detail: 'Save your blocklist first.' } });
    // An older server says nothing about what clears it: an edit, as before.
    const unknown = approvalItem('post-2', 'blocked', { hook: HOOK, blockers: ['Something'] });
    const withoutFix = { ...unknown, post: todayPost({ hook: HOOK, approval: { state: 'blocked', toConfirm: 0, blockers: ['Something'] } }) };
    expect(view(withoutFix)).toMatchObject({ action: 'Edit the post', status: { label: 'Needs an edit' } });
  });

  it('adds the passed slot to any step that does not say so itself', () => {
    const blocked = view(approvalItem('post-1', 'blocked', { hook: HOOK, blockers: ['1 number not in the material'], slotMinutes: -60 }));
    expect(blocked.status?.detail).toBe('1 number not in the material. Then pick a new time: the slot passed.');
    const confirm = view(approvalItem('post-2', 'needs_confirmation', { hook: HOOK, toConfirm: 1, slotMinutes: -60 }));
    expect(confirm.status?.detail).toBe('Then pick a new time: the slot passed.');
    const passed = view(approvalItem('post-3', 'slot_passed', { hook: HOOK, slotMinutes: -60 }));
    expect(passed.status?.detail).toBeUndefined();
  });

  it('reads a step a newer server adds as a plain post to review, without breaking', () => {
    const post = todayPost({ hook: HOOK, approval: { state: 'something_new' as ApprovalState, toConfirm: 0, blockers: [] } });
    const item = todayItem({ kind: 'approve_post', title: 'Approve the native post for Fri 10:00', href: '/x', post });
    expect(view(item)).toMatchObject({ title: HOOK, action: 'Review the post', status: undefined });
  });

  it('sums up where a list of drafts stands, in the order of the steps', () => {
    const items = [
      approvalItem('a', 'blocked', { hook: 'A', fix: 'edit' }),
      approvalItem('b', 'ready', { hook: 'B' }),
      approvalItem('c', 'blocked', { hook: 'C', fix: 'edit' }),
      approvalItem('d', 'blocked', { hook: 'D', fix: 'settings' }),
      approvalItem('e', 'needs_article', { hook: 'E', slotMinutes: null }),
    ];
    expect(draftSummary(items, NOW)).toBe('1 ready to approve, 1 waiting on a setting, 2 need an edit, 1 waiting on its article');
    expect(draftSummary([], NOW)).toBeUndefined();
  });

  it('lists what only an edit clears, as sentences', () => {
    const described = view(
      approvalItem('post-1', 'blocked', { hook: HOOK, blockers: ['1 number not in the material', 'Too close to a recent post'] }),
    );
    expect(described.status?.detail).toBe('1 number not in the material. Too close to a recent post.');
    expect(view(approvalItem('post-2', 'ready', { hook: HOOK })).status?.detail).toBeUndefined();
  });

  it('names the card for an image card waiting for its render', () => {
    const described = view(approvalItem('post-1', 'needs_render', { hook: HOOK, post: { format: 'image_card' } }));
    expect(described.status?.label).toBe('Card not rendered');
    expect(described.action).toBe('Render the card');
    expect(described.facts[0]?.text).toBe('Native post, image card');
  });

  it('asks for a new time when a ready post’s slot passes while the page is open', () => {
    const post = todayPost({ slot: { utc: inMinutes(-5), label: 'Wed Dec 2 at 10:00' }, approval: { state: 'ready', toConfirm: 0, blockers: [] } });
    expect(approvalState(post, NOW)).toBe('slot_passed');
    const item = todayItem({ kind: 'approve_post', title: 'Approve the native post for Wed 10:00', href: '/x', post });
    expect(view(item)).toMatchObject({ action: 'Pick a new time', status: { label: 'Slot passed: pick a new time' } });
    expect(approvalState(todayPost(), NOW)).toBeUndefined();
  });

  it('opens the post when the server says nothing about its approval', () => {
    const item = todayItem({ kind: 'approve_post', title: 'Approve the native post for Fri 10:00', href: '/x', post: todayPost({ hook: HOOK }) });
    expect(view(item)).toMatchObject({ title: HOOK, action: 'Review the post', status: undefined });
    const bare = todayItem({ kind: 'approve_post', title: 'Approve the native post for Fri 10:00', href: '/x' });
    expect(view(bare)).toMatchObject({ title: 'Approve the native post for Fri 10:00', writing: false, action: 'Review the post' });
  });
});

describe('slot and kind words', () => {
  it('say when the slot is, how soon, or how long ago it passed', () => {
    const at = (minutes: number) => todayPost({ slot: { utc: iso(minutes), label: 'Thu Dec 3 at 10:00' } });
    expect(slotFact(at(60 * 48), NOW)).toMatchObject({ text: 'Slot Thu Dec 3 at 10:00', tone: 'later' });
    expect(slotFact(at(60 * 19), NOW)).toMatchObject({ text: 'Slot Thu Dec 3 at 10:00 (in 19 h)', tone: 'soon' });
    expect(slotFact(at(-60 * 5), NOW)).toMatchObject({ text: 'Slot Thu Dec 3 at 10:00 passed 5 h ago', tone: 'overdue' });
    expect(slotFact(todayPost({ slot: null }), NOW)).toMatchObject({ text: 'No slot yet' });
  });

  it('name the lane, and the format unless it is plain text', () => {
    expect(postPhrase(todayPost())).toBe('Native post');
    expect(postPhrase(todayPost({ lane: 'derivative', format: 'carousel' }))).toBe('From an article, carousel');
    expect(postPhrase(todayPost({ lane: 'quick_take', format: 'poll' }))).toBe('Quick take, poll');
  });
});

describe('other post items', () => {
  it('lead with the hook and keep the server’s sentence as the reason', () => {
    const item = todayItem({
      kind: 'publish_post',
      title: 'Post at 10:00 AM: tap to publish',
      href: '/studio/post-1/go-live?post=post-1',
      priority: 'urgent',
      post: todayPost({ hook: HOOK, slot: { utc: inMinutes(25), label: 'Mon Nov 30 at 10:00' } }),
    });
    expect(view(item)).toMatchObject({
      title: HOOK,
      why: 'Post at 10:00 AM: tap to publish',
      action: 'Go live',
      status: { label: 'Urgent', tone: 'danger' },
    });
    const missed = todayItem({ kind: 'missed_slot', title: 'Missed Wed 10:00. Pick a new time', href: '/x', post: todayPost({ hook: HOOK }) });
    expect(view(missed)).toMatchObject({ status: { label: 'Missed' }, why: 'Missed Wed 10:00. Pick a new time', action: 'Pick a new time' });
    // A reminder's post went out already: no slot fact.
    const reply = todayItem({ kind: 'reply', title: 'Live for 15 min: reply', href: '/today?engage=post-9', post: todayPost({ hook: HOOK }) });
    expect(view(reply).facts.map((fact) => fact.key)).toEqual(['kind', 'pillar']);
  });
});

describe('an article', () => {
  function review(overrides: Parameters<typeof todayArticle>[0]) {
    return view(
      todayItem({ kind: 'review_article', title: 'Review: Okta to Entra field notes', href: '/studio/art-1/draft', article: todayArticle(overrides) }),
    );
  }

  it('says what it is: title, format, pillar, words and how long it has waited', () => {
    const described = review({ since: iso(-60 * 24 * 3) });
    expect(described).toMatchObject({ title: 'Okta to Entra field notes', writing: true, pillar: 'identity', action: 'Review' });
    expect(described.facts.map((fact) => fact.text)).toEqual([
      'Deep explainer article',
      'Identity modernization',
      '1,840 words',
      'In review for 3 days',
    ]);
  });

  it('sums up its gates on the current text', () => {
    expect(review({ gates: { state: 'passed', failing: [] } }).status).toMatchObject({ tone: 'success', label: 'Gates passed' });
    expect(review({ gates: { state: 'failing', failing: ['rubric', 'owner_signal'] } }).status).toMatchObject({
      tone: 'danger',
      label: '2 gates failing',
      detail: 'Quality, Your signal',
    });
    expect(review({ gates: { state: 'failing', failing: ['fact_check'] } }).status).toMatchObject({ label: '1 gate failing', detail: 'Facts' });
    expect(review({ gates: { state: 'stale', failing: [] } }).status).toMatchObject({ tone: 'warn', label: 'Gates out of date' });
    expect(review({ gates: { state: 'not_run', failing: [] } }).status).toMatchObject({ tone: 'neutral', label: 'Gates not run yet' });
  });

  it('names a gate or a gate state a newer server adds, without breaking', () => {
    const failing = { state: 'failing' as const, failing: ['fact_check', 'brand_new_gate'] as unknown as ['fact_check'] };
    expect(review({ gates: failing }).status).toMatchObject({ label: '2 gates failing', detail: 'Facts, Brand new gate' });
    expect(review({ gates: { state: 'something_new' as GatesState, failing: [] } }).status).toMatchObject({ tone: 'neutral' });
  });

  it('says when its publish time passed, or why it needs the owner', () => {
    expect(review({ lastError: 'publish_late' }).status).toMatchObject({ tone: 'danger', label: 'Publish time passed' });
    const stuck = view(
      todayItem({
        kind: 'needs_attention',
        title: 'Needs you: Okta to Entra field notes',
        href: '/studio/art-1/draft',
        article: todayArticle({ status: 'needs_attention', lastError: 'refused' }),
      }),
    );
    expect(stuck.status).toMatchObject({ label: 'Needs you', tone: 'danger' });
    expect(stuck.status?.detail).toMatch(/declined/);
    expect(stuck.facts.at(-1)?.text).toMatch(/^Waiting for /);
  });

  it('says when the veto window ends', () => {
    const veto = view(
      todayItem({
        kind: 'veto_window',
        title: 'Auto-publishes Mon 09:00: review or veto',
        href: '/studio/art-1/draft',
        dueAt: inMinutes(60 * 30),
        article: todayArticle({ status: 'approved' }),
      }),
    );
    expect(veto.status?.label).toMatch(/^Publishes on its own /);
    expect(veto.action).toBe('Review or veto');
  });
});

describe('interviews, plans and the rest', () => {
  function interview(dueMinutes: number, status: 'pending' | 'expired' = 'pending') {
    return view(
      todayItem({
        kind: 'answer_interview',
        title: 'Answer 2 quick questions',
        href: '/studio/art-1/interview',
        dueAt: iso(dueMinutes),
        interview: { title: 'Okta to Entra field notes', questions: 2, status },
      }),
    );
  }

  it('names an interview by its piece, with its questions and due time', () => {
    const described = interview(-90);
    expect(described).toMatchObject({ title: 'Okta to Entra field notes', writing: true, action: 'Answer' });
    expect(described.facts.map((fact) => fact.text)).toEqual(['Interview', '2 questions', 'Overdue by 1 h']);
  });

  it('says the draft waits for the answers, pressing within a day, until it expires', () => {
    expect(interview(60 * 5).status).toMatchObject({ tone: 'warn', label: 'The draft waits for your answers' });
    expect(interview(60 * 30).status).toMatchObject({ tone: 'neutral', label: 'The draft waits for your answers' });
    expect(interview(-60 * 24 * 2, 'expired')).toMatchObject({
      status: { tone: 'neutral', label: 'Expired', detail: 'The draft went ahead without your answers.' },
      action: 'Answer',
    });
  });

  it('says what a plan holds', () => {
    const described = view(
      todayItem({
        kind: 'approve_plan',
        title: 'Approve next week’s plan',
        href: '/calendar/plan?week=2026-11-30',
        plan: { weekStart: '2026-11-30', posts: 3, flagship: 'Scope agent tokens per tool call' },
      }),
    );
    expect(described.facts.map((fact) => fact.text)).toEqual(['Week of Nov 30', '3 posts', 'Flagship: Scope agent tokens per tool call']);
    expect(described).toMatchObject({ title: 'Approve next week’s plan', writing: false, action: 'Review the plan' });
  });

  it('keeps the server’s sentence for items without a document of their own', () => {
    const described = view(todayItem({ kind: 'needs_attention', title: 'A signals.crawl job is stuck: retry it', href: '/settings/system' }));
    expect(described).toMatchObject({ title: 'A signals.crawl job is stuck: retry it', status: { label: 'Needs you' }, action: 'Sort it out' });
    expect(view(todayItem({ kind: 'take_needed', title: 'What’s your take?', href: '/calendar/ideas' })).status).toBeUndefined();
  });
});
