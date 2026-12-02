import { act, screen, waitFor, within } from '@testing-library/react';
import { http, HttpResponse } from 'msw';
import { toast } from 'sonner';
import { afterEach, describe, expect, it } from 'vitest';

import { createEngagementBackend } from '@/features/engagement/testing/handlers';
import { apiUrl, problem, server } from '@/test/msw';
import { findPageHeading, renderApp } from '@/test/render-app';

import {
  approvalItem,
  autonomyView,
  busyItems,
  inMinutes,
  ownerInput,
  systemStatus,
  todayArticle,
  todayItem,
  todayResponse,
  todayWeek,
} from './testing/fixtures';
import { todayHandlers, type TodayServerOptions } from './testing/handlers';

// Toasts live in a module-level store that replays them to the next test's toaster.
afterEach(() => {
  act(() => {
    toast.dismiss();
  });
});

function setup(options: TodayServerOptions = {}) {
  const backend = createEngagementBackend();
  server.use(...backend.handlers, ...todayHandlers(options));
  return backend;
}

/** The region a row or the "Up next" card makes for the item titled `title`. */
async function itemOf(title: string) {
  const heading = await screen.findByRole('heading', { level: 3, name: title });
  const item = heading.closest<HTMLElement>('li, section');
  if (!item) throw new Error(`no item for ${title}`);
  return item;
}

function sectionNamed(name: string) {
  return screen.getByRole('region', { name });
}

describe('Today: the inbox', () => {
  it('counts what needs the owner by kind and shows the most urgent item first, with what it is', async () => {
    setup();
    renderApp('/today');
    await findPageHeading('Today');

    const chips = await screen.findByRole('list', { name: 'What needs you' });
    expect(within(chips).getAllByRole('listitem').map((chip) => chip.textContent)).toEqual([
      '1 post',
      '1 interview',
      '1 plan',
      '1 reply',
      '1 to log',
    ]);
    expect(screen.queryByText(/things need you/)).not.toBeInTheDocument();

    const upNext = await screen.findByRole('region', { name: 'Up next' });
    const card = within(upNext);
    // What it is (the post's hook), why it needs the owner, and the one thing to do.
    expect(card.getByRole('heading', { level: 3, name: 'We gave every agent its own identity in a week.' })).toBeInTheDocument();
    expect(card.getByText('Native post')).toBeInTheDocument();
    expect(card.getByText('AI agents & security')).toBeInTheDocument();
    // The handler builds its times per request, a moment after the page read the clock.
    expect(card.getByText(/^Slot Mon Nov 30 at 10:00 \(in 2[456] min\)$/)).toBeInTheDocument();
    expect(card.getByText('Urgent')).toBeInTheDocument();
    expect(card.getByText('Post at 10:00 AM: tap to publish')).toBeInTheDocument();
    // One action, named with the item, that opens the go-live page (publishing needs a fresh tap there).
    expect(card.getByRole('link', { name: 'Go live: We gave every agent its own identity in a week.' })).toHaveAttribute(
      'href',
      '/studio/post-1/go-live?post=post-1',
    );
  });

  it('groups the rest into sections, most pressing first', async () => {
    setup();
    renderApp('/today');
    await screen.findByRole('region', { name: 'Up next' });
    const nowSection = sectionNamed('Needs you now');
    const now = within(nowSection);
    // The week's plan waits for approval: the week's work waits on it, whenever it is due.
    expect(now.getAllByRole('heading', { level: 3 }).map((heading) => heading.textContent)).toEqual([
      'Approve next week’s plan',
      'Okta to Entra field notes',
      'Shared keys made every agent look like the same person.',
    ]);
    expect(now.getByText('Week of Nov 30')).toBeInTheDocument();
    expect(now.getByText('Flagship: Scope agent tokens per tool call')).toBeInTheDocument();
    // "Up next" came from this section: the count is of the rest.
    expect(nowSection.querySelector('[data-slot="section-count"]')).toHaveTextContent('3 more');
    // The numbers to log wait under "Everything else".
    const restSection = sectionNamed('Everything else');
    expect(within(restSection).getAllByRole('heading', { level: 3 }).map((heading) => heading.textContent)).toEqual([
      'Agents need identities, not shared keys.',
    ]);
    expect(restSection.querySelector('[data-slot="section-count"]')).toHaveTextContent(/^1$/);
    expect(screen.queryByRole('region', { name: 'Draft posts' })).not.toBeInTheDocument();
  });

  it('says when an item is overdue, in words as well as colour', async () => {
    setup();
    renderApp('/today');
    const row = within(await itemOf('Okta to Entra field notes'));
    expect(row.getByText('Interview')).toBeInTheDocument();
    expect(row.getByText('2 questions')).toBeInTheDocument();
    expect(row.getByText('Overdue by 1 h').closest('span')).toHaveClass('text-danger');
    // Why it needs the owner, in words.
    expect(row.getByText('The draft waits for your answers')).toBeInTheDocument();
    expect(row.getByRole('link', { name: 'Answer: Okta to Entra field notes' })).toHaveAttribute('href', '/studio/art-1/interview');
  });

  it('asks once to schedule an away week’s kit posts in LinkedIn, opening the first kit', async () => {
    setup({
      today: todayResponse({
        items: [
          todayItem({
            id: 'schedule_kit:plan-2026-11-30',
            kind: 'schedule_kit',
            title: 'Away week of Nov 30: schedule 2 posts in LinkedIn',
            href: '/studio/post-7/go-live?post=post-7',
            priority: 'high',
            dueAt: inMinutes(60 * 24),
            refs: { postId: 'post-7', weekStart: '2026-11-30' },
          }),
        ],
      }),
    });
    renderApp('/today');
    const item = within(await itemOf('Away week of Nov 30: schedule 2 posts in LinkedIn'));
    expect(item.getByText('Away week')).toBeInTheDocument();
    expect(
      item.getByRole('link', { name: 'Schedule them in LinkedIn: Away week of Nov 30: schedule 2 posts in LinkedIn' }),
    ).toHaveAttribute('href', '/studio/post-7/go-live?post=post-7');
    expect(within(screen.getByRole('list', { name: 'What needs you' })).getByRole('listitem')).toHaveTextContent('1 post');
  });

  it('lists setup items nothing waits on beside the inbox, as what to do', async () => {
    setup();
    renderApp('/today');
    const setupHeading = await screen.findByRole('heading', { level: 2, name: 'Finish setting up' });
    const section = setupHeading.closest('section');
    if (!section) throw new Error('no setup section');
    expect(within(section).getByRole('link', { name: 'Save your blocklist of client and internal project names' })).toHaveAttribute(
      'href',
      '/settings/policy',
    );
    expect(within(section).queryByText(/urgent/)).not.toBeInTheDocument();
  });

  it('dismisses a reminder in place and keeps focus on the inbox', async () => {
    const backend = setup();
    let dismissed = false;
    server.use(
      http.post(apiUrl('/api/reminders/:id/dismiss'), ({ params }) => {
        dismissed = params.id === 'rem-snap-1';
        return HttpResponse.json({ item: { id: params.id }, etag: '"r2"' });
      }),
      http.get(apiUrl('/api/today'), () =>
        HttpResponse.json(todayResponse({ items: dismissed ? busyItems().filter((item) => item.kind !== 'snapshot') : busyItems() })),
      ),
    );
    const { user } = renderApp('/today');
    await user.click(await screen.findByRole('button', { name: 'Dismiss: Agents need identities, not shared keys.' }));

    expect(await screen.findByText('Reminder dismissed.')).toBeInTheDocument();
    await waitFor(() => {
      expect(screen.queryByRole('heading', { name: 'Agents need identities, not shared keys.' })).not.toBeInTheDocument();
    });
    expect(dismissed).toBe(true);
    expect(screen.getByRole('heading', { level: 2, name: 'Up next' })).toHaveFocus();
    expect(backend.calls).toEqual(expect.any(Array));
  });

  it('opens the Engage panel in place for a reply reminder, replying on that post', async () => {
    setup();
    const { user, router } = renderApp('/today', { viewport: 'mobile' });
    await user.click(await screen.findByRole('button', { name: 'Reply: Shared keys made every agent look like the same person.' }));

    const sheet = await screen.findByRole('dialog', { name: 'Reply helper' });
    expect(sheet).toHaveClass('bottom-0');
    expect(within(sheet).getByRole('radio', { name: 'Reply to a comment' })).toBeChecked();
    expect(await within(sheet).findByText(/Agents need identities, not shared keys\./)).toBeInTheDocument();
    expect(router.state.location.pathname).toBe('/today');
  });

  it('shows the empty state with the four kinds when nothing waits', async () => {
    setup({ today: todayResponse({ items: [] }) });
    renderApp('/today');
    const empty = await screen.findByRole('heading', { level: 2, name: 'Nothing needs you right now.' });
    const section = empty.closest('section');
    if (!section) throw new Error('no section');
    expect(within(section).getByText('Your part')).toBeInTheDocument();
    expect(within(section).getByText('Approve')).toBeInTheDocument();
    expect(screen.queryByRole('list', { name: 'What needs you' })).not.toBeInTheDocument();
  });

  it('shows the error with a request id and recovers on Try again', async () => {
    let healthy = false;
    setup({ today: () => (healthy ? todayResponse() : problem(500, 'internal_error', 'req-today-9')) });
    const { user } = renderApp('/today');
    const alert = await screen.findByRole('alert');
    expect(within(alert).getByText('Couldn’t load what needs you.')).toBeInTheDocument();
    expect(within(alert).getByText('req-today-9')).toBeInTheDocument();

    healthy = true;
    await user.click(within(alert).getByRole('button', { name: 'Try loading Today again' }));
    expect(await screen.findByRole('region', { name: 'Up next' })).toBeInTheDocument();
  });
});

describe('Today: what each post and article needs', () => {
  const HOOKS = {
    ready: 'Seven hundred agents, one gateway, two and a half days of logs.',
    confirm: 'No one was named to stop an agent, so we named one owner per team.',
    blocked: 'The rehearsal will show whether the split holds.',
    passed: 'So I started at the gateway: every agent call passes through it.',
    stale: 'Five questions to ask before an agent gets a token.',
    render: 'The audit trail is the product.',
    article: 'Scoping a token to one tool call is cheaper than it sounds.',
  } as const;

  function drafts() {
    return [
      approvalItem('post-passed', 'slot_passed', { hook: HOOKS.passed, slotMinutes: -60 * 3 }),
      approvalItem('post-confirm', 'needs_confirmation', { hook: HOOKS.confirm, toConfirm: 2, slotMinutes: 60 * 20 }),
      approvalItem('post-ready', 'ready', { hook: HOOKS.ready, slotMinutes: 60 * 48 }),
      approvalItem('post-blocked', 'blocked', { hook: HOOKS.blocked, blockers: ['1 number not in the material'], slotMinutes: 60 * 96 }),
      approvalItem('post-stale', 'checks_stale', { hook: HOOKS.stale, slotMinutes: 60 * 72, post: { format: 'carousel' } }),
      approvalItem('post-render', 'needs_render', { hook: HOOKS.render, slotMinutes: 60 * 120, post: { format: 'carousel' } }),
      approvalItem('post-derived', 'needs_article', {
        hook: HOOKS.article,
        slotMinutes: null,
        post: { lane: 'derivative', pillar: 'identity', pillarName: 'Identity modernization' },
      }),
    ];
  }

  function articles() {
    return [
      todayItem({
        id: 'review_article:art-2',
        kind: 'review_article',
        title: 'Review: Risk tiers for internal agents',
        href: '/studio/art-2/draft',
        refs: { articleId: 'art-2' },
        article: todayArticle({
          title: 'Risk tiers for internal agents',
          pillar: 'governance',
          pillarName: 'AI governance',
          gates: { state: 'failing', failing: ['rubric', 'owner_signal'] },
        }),
      }),
      todayItem({
        id: 'review_article:art-3',
        kind: 'review_article',
        title: 'Review: Okta to Entra field notes',
        href: '/studio/art-3/draft',
        refs: { articleId: 'art-3' },
        article: todayArticle({ gates: { state: 'passed', failing: [] }, since: inMinutes(-60 * 24 * 5) }),
      }),
    ];
  }

  it('gives every post its state in plain words and the button for that step', async () => {
    setup({ today: todayResponse({ items: [...drafts(), ...articles()] }) });
    renderApp('/today');
    const expectations: [string, string, string, string][] = [
      [HOOKS.passed, 'Slot passed: pick a new time', 'Pick a new time', '/studio/post-passed/posts?post=post-passed&focus=approval'],
      [HOOKS.confirm, '2 sentences to confirm', 'Confirm sentences', '/studio/post-confirm/posts?post=post-confirm&focus=claims'],
      // The button opens the post at its approval: it does not approve by itself.
      [HOOKS.ready, 'Ready to approve', 'Review and approve', '/studio/post-ready/posts?post=post-ready&focus=approval'],
      [HOOKS.blocked, 'Needs an edit', 'Edit the post', '/studio/post-blocked/posts?post=post-blocked&focus=checks'],
      [HOOKS.stale, 'Checks out of date', 'Run checks', '/studio/post-stale/posts?post=post-stale&focus=checks'],
      [HOOKS.render, 'Slides not rendered', 'Render the slides', '/studio/post-render/posts?post=post-render&focus=slides'],
      [HOOKS.article, 'Approve its article first', 'Review the article', '/studio/art-9/draft'],
    ];
    for (const [hook, state, action, href] of expectations) {
      const item = within(await itemOf(hook));
      expect(item.getByText(state), hook).toBeInTheDocument();
      // The button's name says what it does and to which item.
      expect(item.getByRole('link', { name: `${action}: ${hook}` })).toHaveAttribute('href', href);
    }
    expect(within(await itemOf(HOOKS.blocked)).getByText('1 number not in the material.')).toBeInTheDocument();
    expect(within(await itemOf(HOOKS.passed)).getByText(/^Slot Fri Dec 4 at 10:00 passed 3 h ago$/)).toBeInTheDocument();
    expect(within(await itemOf(HOOKS.article)).getByText('From an article')).toBeInTheDocument();
    expect(within(await itemOf(HOOKS.stale)).getByText('Native post, carousel')).toBeInTheDocument();
  });

  it('puts the passed slot up next, posts due within a day under "Needs you now" and the rest by slot', async () => {
    setup({ today: todayResponse({ items: [...drafts(), ...articles()] }) });
    renderApp('/today');
    const upNext = within(await screen.findByRole('region', { name: 'Up next' }));
    expect(upNext.getByRole('heading', { level: 3 })).toHaveTextContent(HOOKS.passed);
    expect(within(sectionNamed('Needs you now')).getByRole('heading', { level: 3 })).toHaveTextContent(HOOKS.confirm);
    const postsSection = sectionNamed('Draft posts');
    const posts = within(postsSection);
    expect(posts.getAllByRole('heading', { level: 3 }).map((heading) => heading.textContent)).toEqual([
      HOOKS.ready,
      HOOKS.stale,
      HOOKS.blocked,
      HOOKS.render,
      HOOKS.article,
    ]);
    // Not "to approve": where the drafts stand, in a few words.
    expect(posts.getByText('1 ready to approve, 1 needs an edit, 1 with checks out of date, 1 to render, 1 waiting on its article')).toBeInTheDocument();
    expect(postsSection.querySelector('[data-slot="section-count"]')).toHaveTextContent(/^5$/);
    const articleTitles = within(sectionNamed('Articles to review'))
      .getAllByRole('heading', { level: 3 })
      .map((heading) => heading.textContent);
    // The article waiting longest comes first.
    expect(articleTitles).toEqual(['Okta to Entra field notes', 'Risk tiers for internal agents']);
    const chips = within(screen.getByRole('list', { name: 'What needs you' }));
    expect(chips.getAllByRole('listitem').map((chip) => chip.textContent)).toEqual(['7 posts', '2 articles']);
  });

  it('sends a post that waits on a setting to the setting, and shows the setting once, as a notice', async () => {
    setup({
      today: todayResponse({
        items: [
          approvalItem('post-setting', 'blocked', { hook: HOOKS.blocked, blockers: ['Save your blocklist first'], fix: 'settings' }),
          approvalItem('post-rerun', 'blocked', {
            hook: HOOKS.stale,
            blockers: ['The claims check did not finish'],
            fix: 'run_checks',
            slotMinutes: 60 * 72,
          }),
          ownerInput('blocklist', 'Save your blocklist: 2 draft posts wait on it', 'high'),
          ownerInput('linkedin_connected', 'Connect LinkedIn'),
        ],
      }),
    });
    renderApp('/today');
    const setting = within(await itemOf(HOOKS.blocked));
    expect(setting.getByText('Waiting on a setting')).toBeInTheDocument();
    expect(setting.getByText('Save your blocklist first.')).toBeInTheDocument();
    expect(setting.getByRole('link', { name: `Open Blocklist & policy: ${HOOKS.blocked}` })).toHaveAttribute('href', '/settings/policy');
    expect(setting.queryByText('Needs an edit')).not.toBeInTheDocument();
    const rerun = within(await itemOf(HOOKS.stale));
    expect(rerun.getByText('Checks need another run')).toBeInTheDocument();
    expect(rerun.getByRole('link', { name: `Run checks: ${HOOKS.stale}` })).toHaveAttribute(
      'href',
      '/studio/post-rerun/posts?post=post-rerun&focus=checks',
    );

    // The setting every draft waits on leads the notices, with its link; setup keeps the rest.
    const notices = (await screen.findByRole('heading', { level: 2, name: 'Notices' })).closest('section');
    if (!notices) throw new Error('no notices');
    const box = within(notices);
    expect(box.getByText('Save your blocklist: 2 draft posts wait on it')).toBeInTheDocument();
    expect(box.getByText(/no draft can be approved until it is saved/)).toBeInTheDocument();
    expect(box.getByRole('link', { name: 'Open Blocklist & policy' })).toHaveAttribute('href', '/settings/policy');
    const setupSection = screen.getByRole('heading', { level: 2, name: 'Finish setting up' }).closest('section');
    if (!setupSection) throw new Error('no setup section');
    expect(within(setupSection).queryByText(/Save your blocklist/)).not.toBeInTheDocument();
    expect(within(setupSection).getByRole('link', { name: 'Connect LinkedIn' })).toBeInTheDocument();
  });

  it('shows each article’s format, pillar, words, wait and gates', async () => {
    setup({ today: todayResponse({ items: articles() }) });
    renderApp('/today');
    const failing = within(await itemOf('Risk tiers for internal agents'));
    expect(failing.getByText('Deep explainer article')).toBeInTheDocument();
    expect(failing.getByText('AI governance')).toBeInTheDocument();
    expect(failing.getByText('1,840 words')).toBeInTheDocument();
    expect(failing.getByText('In review for 3 days')).toBeInTheDocument();
    expect(failing.getByText('2 gates failing')).toBeInTheDocument();
    expect(failing.getByText('Quality, Your signal')).toBeInTheDocument();
    expect(failing.getByRole('link', { name: 'Review: Risk tiers for internal agents' })).toHaveAttribute('href', '/studio/art-2/draft');
    expect(within(await itemOf('Okta to Entra field notes')).getByText('Gates passed')).toBeInTheDocument();
  });
});

describe('Today: notices', () => {
  it('shows safe mode, the brake, the pause switch and a LinkedIn reconnect, each with one action', async () => {
    setup({
      status: systemStatus({
        safeMode: true,
        brake: { spendTodayUsd: 7.5, thresholdUsd: 5, engaged: true },
        expiry: { linkedinTokenDay: 52, patExpiresAt: inMinutes(60 * 24 * 5) },
      }),
      autonomy: autonomyView({ paused: true }),
      today: todayResponse({
        items: [
          todayItem({
            id: 'reconnect_linkedin:linkedin-connection',
            kind: 'reconnect_linkedin',
            title: 'LinkedIn token day 52: reconnect before day 60',
            href: '/settings/integrations',
            priority: 'high',
          }),
        ],
      }),
    });
    renderApp('/today');
    const notices = (await screen.findByRole('heading', { level: 2, name: 'Notices' })).closest('section');
    if (!notices) throw new Error('no notices');
    const box = within(notices);
    expect(await box.findByText('Safe mode is on')).toBeInTheDocument();
    expect(box.getByRole('link', { name: 'Check the jobs' })).toHaveAttribute('href', '/settings/system');
    expect(box.getByText('LinkedIn token day 52: reconnect before day 60')).toBeInTheDocument();
    expect(box.getByText(/this connection is on day 52/)).toBeInTheDocument();
    expect(box.getByRole('link', { name: 'Reconnect LinkedIn' })).toHaveAttribute('href', '/settings/integrations');
    expect(box.getByText('The spending brake is on')).toBeInTheDocument();
    expect(box.getByText(/\$7\.50.*\$5\.00/)).toBeInTheDocument();
    expect(await box.findByText('Scheduled work is paused')).toBeInTheDocument();
    expect(box.getByText('The portfolio token expires in 5 days')).toBeInTheDocument();
    // Standing notices are not read out as alerts when the page opens.
    expect(within(notices).queryByRole('alert')).not.toBeInTheDocument();
    // The reconnect item is a notice, not a card.
    expect(screen.queryByRole('region', { name: 'Up next' })).not.toBeInTheDocument();
    expect(screen.queryByRole('list', { name: 'What needs you' })).not.toBeInTheDocument();
  });

  it('reads notices first, then the inbox, then the column beside it', async () => {
    setup({ autonomy: autonomyView({ paused: true }) });
    renderApp('/today');
    const notice = await screen.findByText('Scheduled work is paused');
    const upNext = await screen.findByRole('region', { name: 'Up next' });
    const week = screen.getByRole('heading', { level: 2, name: 'Your week' });
    // Wide screens show the notices atop the column beside the inbox; phones and screen readers
    // meet them first.
    expect(notice.compareDocumentPosition(upNext) & Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy();
    expect(upNext.compareDocumentPosition(week) & Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy();
  });

  it('offers a retry when the status cannot be read', async () => {
    setup({ status: () => problem(503, 'store_unavailable') });
    renderApp('/today');
    expect(await screen.findByText('Couldn’t check safe mode and the spending brake.', {}, { timeout: 4000 })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Check again' })).toBeInTheDocument();
  });
});

describe('Today: the week', () => {
  it('shows the mode, the plan, the scorecard against last week and the time budget', async () => {
    setup({ today: todayResponse({ week: todayWeek({ mode: 'light', planStatus: 'proposed' }) }) });
    const { user } = renderApp('/today');
    // The heading shows while the week loads; wait for the week itself.
    const week = (await screen.findByText('Waiting for your approval')).closest('section');
    if (!week) throw new Error('no week section');
    const box = within(week);
    expect(box.getByText('Light')).toBeInTheDocument();
    expect(box.getByRole('link', { name: 'Open the plan' })).toHaveAttribute('href', '/calendar/plan');

    // One line per figure, so the five fit the column beside the inbox.
    const replies = box.getByText('Replies').closest<HTMLElement>('[data-slot="score"]');
    if (!replies) throw new Error('no replies line');
    expect(within(replies).getByText('4')).toBeInTheDocument();
    expect(await within(replies).findByText('+2')).toBeInTheDocument();
    expect(within(replies).getByText('vs all of last week')).toBeInTheDocument();
    const pillar = box.getByText('On a pillar').closest<HTMLElement>('[data-slot="score"]');
    if (!pillar) throw new Error('no pillar line');
    expect(within(pillar).getByText('100%')).toBeInTheDocument();
    expect(within(pillar).getByText('+33 pts')).toBeInTheDocument();
    expect(within(pillar).getByText('The plan aims for 80% or more')).toBeInTheDocument();
    expect(box.getByRole('heading', { level: 2, name: 'Your week' })).toBeInTheDocument();
    // The time budget never changes: it waits behind its heading's button.
    expect(box.queryByText('About 2½ to 3 hours a week in total.')).not.toBeInTheDocument();
    const budget = box.getByRole('button', { name: 'Where your time goes' });
    expect(budget).toHaveAttribute('aria-expanded', 'false');
    await user.click(budget);
    expect(budget).toHaveAttribute('aria-expanded', 'true');
    expect(box.getByText('About 2½ to 3 hours a week in total.')).toBeInTheDocument();
  });

  it('keeps the time budget when Today cannot load', async () => {
    setup({ today: () => problem(500, 'internal_error') });
    const { user } = renderApp('/today');
    expect(await screen.findByText('Couldn’t load what needs you.', {}, { timeout: 4000 })).toBeInTheDocument();
    const week = screen.getByRole('heading', { level: 2, name: 'Your week' }).closest('section');
    if (!week) throw new Error('no week section');
    await user.click(within(week).getByRole('button', { name: 'Where your time goes' }));
    expect(within(week).getByText('Each post slot')).toBeInTheDocument();
    expect(within(week).queryByText('The scorecard so far')).not.toBeInTheDocument();
  });
});

describe('Today: quick capture', () => {
  it('saves an idea for the planner without leaving Today', async () => {
    setup();
    const sent: unknown[] = [];
    server.use(
      http.post(apiUrl('/api/ideas'), async ({ request }) => {
        sent.push(await request.json());
        return HttpResponse.json({ item: { id: 'idea-1' }, etag: '"i1"' }, { status: 201 });
      }),
    );
    const { user } = renderApp('/today');
    await user.click(await screen.findByRole('button', { name: 'Capture an idea' }));
    const idea = await screen.findByRole('textbox', { name: 'The idea' });
    await user.type(idea, 'Agent identities expire with the task');
    await user.click(screen.getByRole('checkbox', { name: 'It’s news' }));
    await user.click(screen.getByRole('button', { name: 'Save the idea' }));

    expect(await screen.findByText('Idea saved to Calendar > Ideas.')).toBeInTheDocument();
    expect(sent).toEqual([
      { title: 'Agent identities expire with the task', note: null, url: null, pillar: null, timeSensitive: true },
    ]);
    await waitFor(() => {
      expect(screen.getByRole('textbox', { name: 'The idea' })).toHaveValue('');
    });
  });

  it('points at the blocklist when it was never saved, and marks a blocklisted title', async () => {
    setup();
    let attempt = 0;
    server.use(
      http.post(apiUrl('/api/ideas'), () => {
        attempt += 1;
        return attempt === 1
          ? problem(409, 'blocklist_not_configured')
          : HttpResponse.json(
              {
                type: 'about:blank',
                title: 'Error',
                status: 422,
                code: 'confidential_text',
                request_id: 'req-idea-2',
                findings: [
                  { field: 'title', code: 'blocklisted-term', severity: 'block', message: 'Matches a blocklisted name.', start: 0, end: 5, ref: 'term-1' },
                ],
              },
              { status: 422, headers: { 'Content-Type': 'application/problem+json' } },
            );
      }),
    );
    const { user } = renderApp('/today');
    await user.click(await screen.findByRole('button', { name: 'Capture an idea' }));
    await user.type(await screen.findByRole('textbox', { name: 'The idea' }), 'Contoso migration lessons');
    await user.click(screen.getByRole('button', { name: 'Save the idea' }));
    expect(await screen.findByText('Save your blocklist first')).toBeInTheDocument();
    expect(screen.getByRole('link', { name: 'Open Blocklist & policy' })).toHaveAttribute('href', '/settings/policy');

    await user.click(screen.getByRole('button', { name: 'Save the idea' }));
    expect(await screen.findByText('Matches a blocklisted name.')).toBeInTheDocument();
    expect(screen.getByRole('textbox', { name: 'The idea' })).toHaveAttribute('aria-invalid', 'true');
  });
});
