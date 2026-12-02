// @vitest-environment node
import { describe, expect, expectTypeOf, it } from 'vitest';

import type { components } from '@/lib/api/schema';

import { approvalItem, busyItems, inMinutes, ownerInput, todayArticle, todayItem, todayPost } from '../testing/fixtures';
import {
  arrangeInbox,
  itemTarget,
  KIND_META,
  kindMeta,
  NOW_WINDOW,
  safeHref,
  sectionOf,
  splitInbox,
  subjectCounts,
  type TodayItem,
  type TodayKind,
} from './items';

const EVERY_KIND: readonly TodayKind[] = [
  'approve_plan',
  'answer_interview',
  'review_article',
  'veto_window',
  'approve_post',
  'take_needed',
  'publish_post',
  'kit_confirm',
  'schedule_kit',
  'missed_slot',
  'reply',
  'snapshot',
  'needs_attention',
  'schedule_confirm',
  'reconnect_linkedin',
  'owner_input',
  'restore_drill',
];

const NOW = Date.now();

function article(id: string, overrides: Partial<TodayItem> = {}, since = -60 * 24): TodayItem {
  return todayItem({
    id: `review_article:${id}`,
    kind: 'review_article',
    title: `Review: ${id}`,
    href: `/studio/${id}/draft`,
    refs: { articleId: id },
    article: todayArticle({ title: id, since: inMinutes(since) }),
    ...overrides,
  });
}

describe('kind metadata', () => {
  it('names every kind the server sends, with one action each', () => {
    expectTypeOf<keyof typeof KIND_META>().toEqualTypeOf<components['schemas']['TodayKind']>();
    for (const kind of EVERY_KIND) {
      expect(KIND_META[kind].label, kind).not.toBe('');
      expect(KIND_META[kind].action, kind).not.toBe('');
    }
    expect(Object.keys(KIND_META).sort()).toEqual([...EVERY_KIND].sort());
  });

  it('has a safe default for a kind a newer server adds', () => {
    expect(kindMeta('something_new')).toMatchObject({ label: 'To do', action: 'Open', subject: 'other' });
  });

  it('never says publish for a button that only opens the go-live page', () => {
    expect(KIND_META.publish_post.action).toBe('Go live');
  });
});

describe('the header’s chips', () => {
  it('count the cards by what they are about, in a fixed order, setup left out', () => {
    const { cards } = splitInbox(busyItems());
    expect(subjectCounts(cards).map((count) => count.label)).toEqual(['1 post', '1 interview', '1 plan', '1 reply', '1 to log']);
  });

  it('count posts and articles across kinds, and a failure with what failed', () => {
    const cards = [
      approvalItem('post-a', 'ready', { hook: 'A' }),
      approvalItem('post-b', 'blocked', { hook: 'B' }),
      article('art-1'),
      article('art-2'),
      todayItem({ kind: 'needs_attention', title: 'Needs you: art-3', href: '/studio/art-3/draft', article: todayArticle() }),
      todayItem({ kind: 'needs_attention', title: 'A signals.crawl job is stuck: retry it', href: '/settings/system' }),
      todayItem({ kind: 'schedule_confirm', title: 'Confirm a missed run', href: '/settings/slots' }),
    ];
    expect(subjectCounts(cards)).toEqual([
      { subject: 'posts', count: 2, label: '2 posts' },
      { subject: 'articles', count: 3, label: '3 articles' },
      { subject: 'other', count: 2, label: '2 to sort out' },
    ]);
    expect(subjectCounts([])).toEqual([]);
  });
});

describe('sections', () => {
  it('puts what is urgent, overdue or due within a day under "Needs you now"', () => {
    expect(sectionOf(approvalItem('p', 'ready', { hook: 'h', slotMinutes: 60 * 23 }), NOW)).toBe('now');
    expect(sectionOf(approvalItem('p', 'slot_passed', { hook: 'h', slotMinutes: -60 }), NOW)).toBe('now');
    expect(sectionOf(approvalItem('p', 'ready', { hook: 'h', slotMinutes: 60 * 25 }), NOW)).toBe('posts');
    expect(sectionOf(approvalItem('p', 'ready', { hook: 'h', slotMinutes: null }), NOW)).toBe('posts');
    const interview = (minutes: number) =>
      todayItem({ kind: 'answer_interview', title: 'Answer', href: '/x', dueAt: inMinutes(minutes), priority: 'high' });
    expect(sectionOf(interview(60 * 6), NOW)).toBe('now');
    expect(sectionOf(interview(60 * 30), NOW)).toBe('other');
    expect(sectionOf(todayItem({ kind: 'publish_post', title: 'P', href: '/x', priority: 'urgent' }), NOW)).toBe('now');
    expect(NOW_WINDOW).toBe(24 * 60 * 60 * 1000);
  });

  it('keeps failures and missed slots there whatever their time, and never the numbers to log', () => {
    expect(sectionOf(todayItem({ kind: 'needs_attention', title: 'N', href: '/x' }), NOW)).toBe('now');
    expect(sectionOf(todayItem({ kind: 'missed_slot', title: 'M', href: '/x' }), NOW)).toBe('now');
    expect(sectionOf(todayItem({ kind: 'snapshot', title: 'S', href: '/x', dueAt: inMinutes(-30) }), NOW)).toBe('other');
  });

  it('puts the week’s plan waiting for approval there: the week’s work waits on it', () => {
    const plan = todayItem({ kind: 'approve_plan', title: 'Approve next week’s plan', href: '/calendar/plan', priority: 'high', dueAt: inMinutes(60 * 72) });
    expect(sectionOf(plan, NOW)).toBe('now');
    expect(sectionOf({ ...plan, priority: 'normal' }, NOW)).toBe('other');
  });

  it('puts articles in review and the veto window under articles', () => {
    expect(sectionOf(article('art-1'), NOW)).toBe('articles');
    const veto = todayItem({ kind: 'veto_window', title: 'V', href: '/x', dueAt: inMinutes(60 * 72) });
    expect(sectionOf(veto, NOW)).toBe('articles');
    expect(sectionOf({ ...veto, dueAt: inMinutes(60 * 3) }, NOW)).toBe('now');
  });

  it('takes the most urgent item out as "Up next" and orders each section', () => {
    const later = approvalItem('post-later', 'ready', { hook: 'Later', slotMinutes: 60 * 96 });
    const sooner = approvalItem('post-sooner', 'ready', { hook: 'Sooner', slotMinutes: 60 * 48 });
    const unslotted = approvalItem('post-none', 'needs_article', { hook: 'None', slotMinutes: null });
    const overdue = approvalItem('post-late', 'slot_passed', { hook: 'Late', slotMinutes: -60 });
    const old = article('art-old', {}, -60 * 24 * 8);
    const fresh = article('art-fresh', {}, -60);
    const held = article('art-held', { priority: 'high' }, -30);
    const plan = todayItem({ kind: 'approve_plan', title: 'Approve next week’s plan', href: '/calendar/plan', dueAt: inMinutes(60 * 72) });
    const { upNext, sections } = arrangeInbox([overdue, held, unslotted, later, plan, fresh, sooner, old], NOW);
    expect(upNext?.id).toBe(overdue.id);
    expect(sections.map((section) => [section.title, section.items.map((item) => item.id), section.afterUpNext])).toEqual([
      ['Draft posts', [sooner.id, later.id, unslotted.id], false],
      ['Articles to review', [held.id, old.id, fresh.id], false],
      ['Everything else', [plan.id], false],
    ]);
  });

  it('keeps the server’s order under "Needs you now", without empty sections', () => {
    const urgent = todayItem({ kind: 'publish_post', title: 'P', href: '/x', priority: 'urgent', dueAt: inMinutes(20) });
    const failed = todayItem({ kind: 'needs_attention', title: 'N', href: '/x', priority: 'high' });
    const due = approvalItem('post-due', 'ready', { hook: 'Due', slotMinutes: 60 * 5 });
    const { upNext, sections } = arrangeInbox([urgent, failed, due], NOW);
    expect(upNext).toBe(urgent);
    // "Up next" came from this section: it counts the rest ("2 more").
    expect(sections).toEqual([{ id: 'now', title: 'Needs you now', items: [failed, due], afterUpNext: true }]);
    expect(arrangeInbox([], NOW)).toEqual({ upNext: undefined, sections: [] });
  });

  it('fills "Up next" from the first section that has items', () => {
    const only = article('art-1');
    expect(arrangeInbox([only], NOW)).toEqual({ upNext: only, sections: [] });
    const post = approvalItem('post-1', 'ready', { hook: 'One', post: todayPost() });
    expect(arrangeInbox([only, post], NOW).upNext).toBe(post);
  });
});

describe('splitInbox', () => {
  it('keeps the server’s order and moves setup items and reconnect banners out of the cards', () => {
    const reconnect = todayItem({ kind: 'reconnect_linkedin', title: 'Reconnect LinkedIn', href: '/settings/integrations' });
    const { cards, setup, notices } = splitInbox([reconnect, ...busyItems()]);
    expect(cards.map((item) => item.kind)).toEqual(['publish_post', 'approve_plan', 'answer_interview', 'reply', 'snapshot']);
    expect(setup.map((item) => item.kind)).toEqual(['owner_input']);
    expect(notices).toEqual([reconnect]);
  });

  it('makes a setup item that drafts wait on a notice, and keeps the rest quiet', () => {
    const raised = ownerInput('blocklist', 'Save your blocklist: 2 draft posts wait on it', 'high');
    const quiet = ownerInput('linkedin_connected', 'Connect LinkedIn');
    const { setup, notices } = splitInbox([raised, quiet]);
    expect(notices).toEqual([raised]);
    expect(setup).toEqual([quiet]);
  });
});

describe('itemTarget', () => {
  it('opens reminders that link back to Today in place', () => {
    expect(itemTarget({ href: '/today?engage=post-9' })).toEqual({ kind: 'engage', postId: 'post-9' });
    expect(itemTarget({ href: '/today?engage=' })).toEqual({ kind: 'engage', postId: null });
    expect(itemTarget({ href: '/today?snapshot=post-8' })).toEqual({ kind: 'snapshot', postId: 'post-8' });
  });

  it('opens every other link as a page, same origin only', () => {
    expect(itemTarget({ href: '/studio/post-1/go-live?post=post-1' })).toEqual({
      kind: 'page',
      href: '/studio/post-1/go-live?post=post-1',
    });
    expect(safeHref('https://evil.example/x')).toBe('/today');
    expect(safeHref('//evil.example/x')).toBe('/today');
    expect(safeHref('javascript:alert(1)')).toBe('/today');
    expect(itemTarget({ href: 'https://evil.example/today?engage=x' })).toEqual({ kind: 'page', href: '/today' });
  });
});
