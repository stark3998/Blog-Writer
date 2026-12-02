import { screen, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { server } from '@/test/msw';

import type { Post } from './model/types';
import { PostsTab } from './posts-tab';
import { makePost, SHA256, T0 } from './testing/fixtures';
import { postsServer } from './testing/handlers';
import { renderTab } from './testing/render';

/**
 * Today's items open the composer at the step a post needs (`?focus=checks|claims|slides|approval`):
 * the section comes into view and its heading takes focus, so a screen reader starts there.
 */

afterEach(() => {
  vi.restoreAllMocks();
});

function open(query: string, overrides: Partial<Post> = {}) {
  const post = makePost({ lane: 'native', articleId: null, ...overrides });
  server.use(...postsServer([post]).handlers);
  return renderTab(<PostsTab pieceId={post.id} />, `/studio/${post.id}/posts?${query}`);
}

const SENTENCE = 'Nobody owned the rollback.';

describe('opening the composer at a step', () => {
  it.each([
    ['checks', 'Checks'],
    ['approval', 'Approval'],
  ])('?focus=%s brings %s into view and focuses its heading', async (part, name) => {
    const scroll = vi.spyOn(Element.prototype, 'scrollIntoView');
    open(`focus=${part}`);
    const heading = await screen.findByRole('heading', { level: 2, name });
    await waitFor(() => {
      expect(heading).toHaveFocus();
    });
    expect(scroll.mock.contexts).toContain(heading);
  });

  it('?focus=claims opens at the sentences to confirm, not the top of the checks', async () => {
    const scroll = vi.spyOn(Element.prototype, 'scrollIntoView');
    const text = `${makePost().displayText}\n\n${SENTENCE}`;
    const start = Array.from(text.slice(0, text.indexOf(SENTENCE))).length;
    open('focus=claims', {
      displayText: text,
      payload: text,
      derivedClaims: {
        ranAt: T0,
        contentSha256: SHA256,
        passed: false,
        truncated: 0,
        findings: [
          {
            code: 'unsupported-claim',
            severity: 'block',
            message: 'This is not in the story, POV, article or brief the post came from.',
            overridable: true,
            field: 'displayText',
            start,
            end: start + Array.from(SENTENCE).length,
            quote: SENTENCE,
          },
        ],
      },
    });
    const heading = await screen.findByRole('heading', { level: 3, name: 'What the claims check flagged' });
    await waitFor(() => {
      expect(heading).toHaveFocus();
    });
    expect(scroll.mock.contexts).toContain(heading);
  });

  it('?focus=claims opens the checks when nothing is left to confirm', async () => {
    open('focus=claims');
    const heading = await screen.findByRole('heading', { level: 2, name: 'Checks' });
    await waitFor(() => {
      expect(heading).toHaveFocus();
    });
  });

  it('stays at the top when the post has no such part (a text post has no slides)', async () => {
    const scroll = vi.spyOn(Element.prototype, 'scrollIntoView');
    open('focus=slides');
    await screen.findByRole('heading', { level: 2, name: 'Checks' });
    expect(screen.queryByRole('heading', { level: 2, name: 'Slides' })).not.toBeInTheDocument();
    expect(scroll).not.toHaveBeenCalled();
    expect(document.activeElement).toBe(document.body);
  });
});
