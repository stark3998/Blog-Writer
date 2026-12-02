import { screen, waitFor, within } from '@testing-library/react';
import { toast } from 'sonner';
import { describe, expect, it, vi } from 'vitest';

import { apiUrl, server } from '@/test/msw';
import { http } from 'msw';

import { hasNumerals, sha256Hex } from './model/claims';
import type { Finding, Post } from './model/types';
import { PostsTab } from './posts-tab';
import { HOOKS, makePost, POST_ID, SHA256, T0 } from './testing/fixtures';
import { postsServer, problemWith } from './testing/handlers';
import { renderTab } from './testing/render';

const FIRST = 'So I started with the logs.';
const SECOND = 'Nobody owned the rollback.';
const NUMBERED = 'We moved 2,000 apps in a weekend.';
const TEXT = `${HOOKS[0]?.text ?? ''}\n\n${FIRST} ${SECOND}\n\n${NUMBERED}\n\n#IdentityModernization #Entra`;

function spanOf(quote: string): { start: number; end: number } {
  const index = TEXT.indexOf(quote);
  const start = Array.from(TEXT.slice(0, index)).length;
  return { start, end: start + Array.from(quote).length };
}

function unsupported(quote: string): Finding {
  return {
    code: 'unsupported-claim',
    severity: 'block',
    message: 'This is not in the story, POV, article or brief the post came from.',
    overridable: !hasNumerals(quote),
    field: 'displayText',
    ...spanOf(quote),
    quote,
  };
}

function flaggedPost(findings: Finding[], extra: Partial<Post> = {}): Post {
  return makePost({
    lane: 'native',
    articleId: null,
    displayText: TEXT,
    payload: TEXT,
    derivedClaims: { ranAt: T0, contentSha256: SHA256, passed: false, findings, truncated: 0 },
    ...extra,
  });
}

function openPost(post: Post) {
  const api = postsServer([post]);
  server.use(...api.handlers);
  const view = renderTab(<PostsTab pieceId={post.id} />, `/studio/${post.id}/posts`);
  return { ...view, api };
}

async function claimsPanel() {
  await screen.findByRole('heading', { level: 2, name: 'Hook and text' });
  return screen.findByRole('region', { name: 'What the claims check flagged' });
}

function sentence(panel: HTMLElement, quote: string) {
  return within(panel).getByRole('listitem', { name: `“${quote}”` });
}

/** The buttons name their sentence for screen readers: every item has the same two. */
const confirmName = (quote: string) => `It’s true: I did or saw this: “${quote}”`;
const editName = (quote: string) => `Edit the text: “${quote}”`;

describe('sentences the claims check could not match', () => {
  it('shows each sentence; confirming one sends it with If-Match and it stops blocking approval', async () => {
    vi.spyOn(toast, 'success').mockReturnValue(1);
    const { user, api } = openPost(flaggedPost([unsupported(FIRST), unsupported(SECOND)]));
    const panel = await claimsPanel();
    expect(within(panel).getAllByRole('listitem')).toHaveLength(2);
    const first = sentence(panel, FIRST);
    expect(within(first).getByText(`“${FIRST}”`)).toBeInTheDocument();
    expect(within(first).getByText('In the post text')).toBeInTheDocument();
    expect(within(first).getByRole('button', { name: editName(FIRST) })).toBeInTheDocument();
    const approve = screen.getByRole('button', { name: 'Approve' });
    await waitFor(() => {
      expect(screen.getByRole('list', { name: 'Before you can approve' })).toHaveTextContent('2 sentences need your confirmation.');
    });
    expect(approve).toBeDisabled();
    expect(screen.getByRole('list', { name: 'Before you can approve' })).not.toHaveTextContent('Fix the problems');

    await user.click(within(first).getByRole('button', { name: confirmName(FIRST) }));
    await waitFor(() => {
      expect(api.calls('POST', `/api/posts/${POST_ID}/claims/confirm`)).toEqual([
        expect.objectContaining({ ifMatch: '"1"', body: { field: 'displayText', quote: FIRST } }),
      ]);
    });
    expect(await within(sentence(panel, FIRST)).findByText('You confirmed this')).toBeInTheDocument();
    expect(within(sentence(panel, FIRST)).queryByRole('button', { name: confirmName(FIRST) })).not.toBeInTheDocument();
    // The pressed button is gone: focus moves to the next sentence to confirm.
    await waitFor(() => {
      expect(within(sentence(panel, SECOND)).getByRole('button', { name: confirmName(SECOND) })).toHaveFocus();
    });
    expect(api.post(POST_ID)?.claimConfirmations).toEqual([
      { field: 'displayText', quoteSha256: await sha256Hex(FIRST), confirmedAt: T0 },
    ]);
    await waitFor(() => {
      expect(screen.getByRole('list', { name: 'Before you can approve' })).toHaveTextContent('1 sentence needs your confirmation.');
    });

    // The second confirmation sends the etag the first one returned.
    await user.click(within(sentence(panel, SECOND)).getByRole('button', { name: confirmName(SECOND) }));
    await waitFor(() => {
      expect(api.calls('POST', `/api/posts/${POST_ID}/claims/confirm`).map((call) => call.ifMatch)).toEqual(['"1"', '"2"']);
    });
    await waitFor(() => {
      expect(screen.queryByRole('list', { name: 'Before you can approve' })).not.toBeInTheDocument();
    });
    // No sentence left to confirm: focus stays on the one just confirmed.
    await waitFor(() => {
      expect(sentence(panel, SECOND)).toHaveFocus();
    });
    expect(screen.getByText('Passed with your confirmation')).toBeInTheDocument();
    await waitFor(() => {
      expect(approve).toBeEnabled();
    });
    await user.click(approve);
    expect(await screen.findByText(/^Approved /)).toBeInTheDocument();
    expect(api.calls('POST', `/api/posts/${POST_ID}/approve`)).toEqual([expect.objectContaining({ ifMatch: '"3"' })]);
  });

  it('offers no confirmation for a number and says how to fix it', async () => {
    const number: Finding = {
      code: 'unsupported-number',
      severity: 'block',
      message: 'This number is not in the material the post came from.',
      overridable: false,
      field: 'displayText',
      ...spanOf('2,000'),
    };
    openPost(flaggedPost([unsupported(NUMBERED), number]));
    const panel = await claimsPanel();
    const claim = sentence(panel, NUMBERED);
    expect(within(claim).getByText(/Add this number to the story, or remove it\./)).toBeInTheDocument();
    expect(within(claim).queryByRole('button', { name: confirmName(NUMBERED) })).not.toBeInTheDocument();
    expect(within(sentence(panel, '2,000')).getByText(/Add this number to the story, or remove it\./)).toBeInTheDocument();
    const reasons = await screen.findByRole('list', { name: 'Before you can approve' });
    expect(reasons).toHaveTextContent('1 sentence has a number the material doesn’t state: edit the text.');
    expect(reasons).toHaveTextContent('1 number isn’t in the material the post came from: fix or remove it.');
    expect(screen.getByRole('button', { name: 'Approve' })).toBeDisabled();
  });

  it('“Edit the text” selects the sentence in the editor', async () => {
    const { user } = openPost(flaggedPost([unsupported(SECOND)]));
    const panel = await claimsPanel();
    await user.click(within(sentence(panel, SECOND)).getByRole('button', { name: editName(SECOND) }));
    const text = screen.getByRole<HTMLTextAreaElement>('textbox', { name: 'Post text' });
    expect(text).toHaveFocus();
    expect(text.value.slice(text.selectionStart, text.selectionEnd)).toBe(SECOND);
  });

  it('asks for a new check when the text changed since the claims were checked', async () => {
    const { user, api } = openPost(flaggedPost([unsupported(FIRST)]));
    server.use(http.post(apiUrl('/api/posts/:postId/claims/confirm'), () => problemWith(409, 'claims_check_stale')));
    const panel = await claimsPanel();
    await user.click(within(sentence(panel, FIRST)).getByRole('button', { name: confirmName(FIRST) }));
    const alert = await within(panel).findByRole('alert');
    expect(alert).toHaveTextContent('The text changed since the claims were checked. Run the checks, then confirm the sentences they flag.');
    await user.click(within(alert).getByRole('button', { name: 'Run the checks' }));
    expect(await screen.findByRole('heading', { name: 'Running the checks' })).toBeInTheDocument();
    expect(api.calls('POST', `/api/posts/${POST_ID}/check`)).toHaveLength(1);
  });
});

describe('checks that wait on a setting or did not finish', () => {
  const unsaved: Finding = {
    code: 'blocklist-not-configured',
    severity: 'block',
    message: 'The blocklist is not set up yet. Save it once in Settings > Policy.',
    overridable: false,
  };

  it('link to Settings > Policy and offer a new run instead of an edit', async () => {
    const { user, api } = openPost(flaggedPost([unsaved]));
    const panel = await claimsPanel();
    const item = within(panel).getByRole('listitem', { name: /The blocklist is not set up yet/ });
    expect(within(item).getByText('About the whole post')).toBeInTheDocument();
    expect(within(item).queryByRole('button', { name: /^Edit the text/ })).not.toBeInTheDocument();
    expect(within(item).getByRole('link', { name: 'Open Blocklist & policy' })).toHaveAttribute('href', '/settings/policy');
    expect(within(panel).getByText(/The claims weren’t checked: a setting comes first/)).toBeInTheDocument();
    expect(screen.getByText('Not run: waiting on a setting')).toBeInTheDocument();

    // Approve says why it waits, with the controls that clear it.
    const reasons = screen.getByRole('list', { name: 'Before you can approve' });
    expect(reasons).toHaveTextContent('The blocklist is not set up yet. Save it once in Settings > Policy.');
    expect(within(reasons).getByRole('link', { name: 'Open Blocklist & policy' })).toHaveAttribute('href', '/settings/policy');
    expect(screen.getByRole('button', { name: 'Approve' })).toBeDisabled();
    await user.click(within(reasons).getByRole('button', { name: 'Run the checks' }));
    expect(await screen.findByRole('heading', { name: 'Running the checks' })).toBeInTheDocument();
    expect(api.calls('POST', `/api/posts/${POST_ID}/check`)).toHaveLength(1);
  });

  it('leave a near-duplicate result to the approve route, which checks it again', async () => {
    const near: Finding = {
      code: 'near-duplicate',
      severity: 'block',
      message: '87% the same as a post from the last 90 days.',
      overridable: false,
      ref: 'post-other',
    };
    openPost(
      makePost({
        lane: 'native',
        articleId: null,
        nearDuplicate: { ranAt: T0, contentSha256: SHA256, passed: false, findings: [near], truncated: 0 },
      }),
    );
    await screen.findByRole('heading', { level: 2, name: 'Hook and text' });
    expect(await screen.findByRole('list', { name: 'Worth knowing' })).toHaveTextContent(
      'The last check found it 87% the same as a post from the last 90 days. If it still is, approving is refused: rewrite it.',
    );
    expect(screen.queryByRole('list', { name: 'Before you can approve' })).not.toBeInTheDocument();
    await waitFor(() => {
      expect(screen.getByRole('button', { name: 'Approve' })).toBeEnabled();
    });
  });
});

describe('a slot that has passed', () => {
  it('names a slot after the post expires, with the date and time open', async () => {
    openPost(
      makePost({
        lane: 'native',
        articleId: null,
        timeSensitive: true,
        expiresAt: '2030-12-02T12:00:00.000000Z',
        slot: { localDate: '2030-12-03', localTime: '09:00', timezone: 'America/New_York', utc: '2030-12-03T14:00:00.000000Z', kind: 'primary' },
      }),
    );
    await screen.findByRole('heading', { level: 2, name: 'Hook and text' });
    const reasons = await screen.findByRole('list', { name: 'Before you can approve' });
    expect(reasons).toHaveTextContent('It expires before its slot: pick an earlier time.');
    expect(screen.getByLabelText('Date')).toHaveValue('2030-12-03');
    expect(screen.getByRole('button', { name: 'Approve' })).toBeDisabled();
  });

  it('is named as the reason, and a later time clears it', async () => {
    const { user, api } = openPost(
      makePost({
        lane: 'native',
        articleId: null,
        slot: { localDate: '2026-11-25', localTime: '10:00', timezone: 'America/New_York', utc: '2026-11-25T15:00:00.000000Z', kind: 'primary' },
      }),
    );
    await screen.findByRole('heading', { level: 2, name: 'Hook and text' });
    const reasons = await screen.findByRole('list', { name: 'Before you can approve' });
    expect(reasons).toHaveTextContent('The slot has passed: pick a later time.');
    expect(screen.getByText(/\(passed\)\.$/)).toBeInTheDocument();
    const approve = screen.getByRole('button', { name: 'Approve' });
    expect(approve).toBeDisabled();

    // The date and time are open at once: picking a later one is the next step.
    expect(screen.queryByRole('button', { name: 'Pick a later slot' })).not.toBeInTheDocument();
    const date = screen.getByLabelText('Date');
    await user.clear(date);
    await user.type(date, '2030-12-05');
    await waitFor(() => {
      expect(screen.queryByRole('list', { name: 'Before you can approve' })).not.toBeInTheDocument();
    });
    const later = screen.getByRole('button', { name: 'Approve for this slot' });
    await waitFor(() => {
      expect(later).toBeEnabled();
    });
    await user.click(later);
    await waitFor(() => {
      expect(api.calls('POST', `/api/posts/${POST_ID}/approve`)).toEqual([
        expect.objectContaining({ body: { slot: { localDate: '2030-12-05', localTime: '10:00', kind: 'custom' } } }),
      ]);
    });
  });
});
