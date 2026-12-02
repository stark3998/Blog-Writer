// @vitest-environment node
import { describe, expect, it } from 'vitest';

import { makePost, SHA256, T0 } from '../testing/fixtures';
import {
  claimBlockers,
  claimItems,
  claimPlace,
  claimsResolved,
  codePointSlice,
  hasNumerals,
  quotesToHash,
  sha256Hex,
  type ClaimItem,
} from './claims';
import type { CheckState, Finding, Post } from './types';

const FIRST = 'So I started with the logs.';
const SECOND = 'Nobody owned the rollback.';
const NUMBERED = 'We moved 2,000 apps in a weekend.';
const TEXT = `A quiet migration.\n\n${FIRST} ${SECOND}\n\n${NUMBERED}`;

function span(text: string, quote: string): { start: number; end: number } {
  const index = text.indexOf(quote);
  const start = Array.from(text.slice(0, index)).length;
  return { start, end: start + Array.from(quote).length };
}

function unsupported(quote: string, extra: Partial<Finding> = {}): Finding {
  return {
    code: 'unsupported-claim',
    severity: 'block',
    message: 'This is not in the story, POV, article or brief the post came from.',
    overridable: !hasNumerals(quote),
    field: 'displayText',
    ...span(TEXT, quote),
    quote,
    ...extra,
  };
}

function claimsCheck(findings: Finding[], extra: Partial<CheckState> = {}): CheckState {
  return { ranAt: T0, contentSha256: SHA256, passed: false, findings, truncated: 0, ...extra };
}

function flagged(findings: Finding[], extra: Partial<Post> = {}): Post {
  return makePost({ lane: 'native', articleId: null, displayText: TEXT, payload: TEXT, derivedClaims: claimsCheck(findings), ...extra });
}

async function digestsOf(post: Post): Promise<Map<string, string>> {
  return new Map(await Promise.all(quotesToHash(post).map(async (quote) => [quote, await sha256Hex(quote)] as const)));
}

const states = (items: readonly ClaimItem[]) => items.map((item) => [item.quote, item.state]);
/** The reasons' words (their controls are checked where they matter). */
const texts = (reasons: readonly { text: string }[]) => reasons.map((reason) => reason.text);

describe('sha256Hex', () => {
  it('hashes UTF-8 as the server does (hashlib.sha256(text.encode()).hexdigest())', async () => {
    expect(await sha256Hex('abc')).toBe('ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad');
    expect(await sha256Hex('é')).toBe(await sha256Hex('é'));
  });
});

describe('text helpers', () => {
  it('finds numerals of every kind, like the server', () => {
    expect(hasNumerals(SECOND)).toBe(false);
    for (const text of ['Version 2 shipped.', 'About ½ of them.', 'Ⅻ teams.', '٣ waves.']) expect(hasNumerals(text)).toBe(true);
  });

  it('slices by code points (the server’s offsets)', () => {
    expect(codePointSlice('😀 We did it.', 2, 4)).toBe('We');
  });
});

describe('claimItems', () => {
  it('says which sentences the owner may confirm and which need an edit', () => {
    const number: Finding = {
      code: 'unsupported-number',
      severity: 'block',
      message: 'This number is not in the material the post came from.',
      overridable: false,
      field: 'displayText',
      ...span(TEXT, '2,000'),
    };
    const unlocated = unsupported('Not in the post at all.', { start: null, end: null, overridable: false });
    const note: Finding = { code: 'attribution-title-missing', severity: 'warn', message: 'Name the title too.', overridable: false };
    const items = claimItems(flagged([note, unsupported(FIRST), unsupported(NUMBERED), number, unlocated]), new Map());
    expect(states(items)).toEqual([
      [FIRST, 'confirmable'],
      [NUMBERED, 'numbered'],
      ['2,000', 'number'],
      ['Not in the post at all.', 'unlocated'],
      [undefined, 'source'],
    ]);
    expect(items.map((item) => item.blocking)).toEqual([true, true, true, true, false]);
    const [firstItem] = items;
    if (!firstItem) throw new Error('no claim items');
    expect(claimPlace(firstItem)).toBe('In the post text');
  });

  it('reads the sentence from the saved text when a stored finding has no quote', () => {
    // Stored before findings carried their quote (and before claims were overridable).
    const legacy: Finding = { ...unsupported(SECOND), overridable: false };
    delete legacy.quote;
    const [item] = claimItems(flagged([legacy]), new Map());
    expect(item?.quote).toBe(SECOND);
    expect(item?.state).toBe('confirmable');
  });

  it('marks a sentence that is no longer where the check found it', () => {
    const edited = TEXT.replace(FIRST, 'So I started with the traces.');
    const items = claimItems(flagged([unsupported(FIRST)], { displayText: edited, payload: edited }), new Map());
    expect(states(items)).toEqual([[FIRST, 'changed']]);
  });

  it('shows a confirmation only for that exact sentence in that field', async () => {
    const post = flagged([unsupported(FIRST), unsupported(SECOND)]);
    const digests = await digestsOf(post);
    const confirmation = { field: 'displayText', quoteSha256: await sha256Hex(FIRST), confirmedAt: T0 };
    expect(states(claimItems({ ...post, claimConfirmations: [confirmation] }, digests))).toEqual([
      [FIRST, 'confirmed'],
      [SECOND, 'confirmable'],
    ]);
    const elsewhere = { ...confirmation, field: 'documentTitle' };
    expect(states(claimItems({ ...post, claimConfirmations: [elsewhere] }, digests))).toEqual([
      [FIRST, 'confirmable'],
      [SECOND, 'confirmable'],
    ]);
  });
});

describe('claimBlockers', () => {
  it('counts the sentences to confirm, and nothing once they are confirmed', async () => {
    const post = flagged([unsupported(FIRST), unsupported(SECOND)]);
    const digests = await digestsOf(post);
    expect(claimBlockers(post, claimItems(post, digests))).toEqual([{ text: '2 sentences need your confirmation.' }]);
    const firstConfirmed = { field: 'displayText', quoteSha256: await sha256Hex(FIRST), confirmedAt: T0 };
    const one = { ...post, claimConfirmations: [firstConfirmed] };
    expect(texts(claimBlockers(one, claimItems(one, digests)))).toEqual(['1 sentence needs your confirmation.']);
    const both = {
      ...post,
      claimConfirmations: [firstConfirmed, { field: 'displayText', quoteSha256: await sha256Hex(SECOND), confirmedAt: T0 }],
    };
    expect(claimsResolved(both, claimItems(both, digests))).toBe(true);
    expect(claimBlockers(both, claimItems(both, digests))).toEqual([]);
  });

  it('names numbers, sources and checks that could not run, a setting first with its link', () => {
    const number: Finding = {
      code: 'unsupported-number',
      severity: 'block',
      message: 'This number is not in the material.',
      overridable: false,
      field: 'displayText',
      ...span(TEXT, '2,000'),
    };
    const source: Finding = { code: 'attribution-not-inline', severity: 'block', message: 'Name the publisher.', overridable: false };
    const closed: Finding = {
      code: 'ai-use-not-confirmed',
      severity: 'block',
      message: 'Confirm the employer AI-use policy in Settings > Policy to check claims.',
      overridable: false,
    };
    const unfinished: Finding = {
      code: 'claims-check-failed',
      severity: 'block',
      message: 'The claim checker did not answer; run the check again.',
      overridable: false,
    };
    const post = flagged([unsupported(FIRST), unsupported(NUMBERED), number, source, closed, unfinished]);
    expect(claimBlockers(post, claimItems(post, new Map()))).toEqual([
      { text: 'Confirm the employer AI-use policy in Settings > Policy to check claims.', actions: ['settings', 'run_checks'] },
      { text: '1 sentence needs your confirmation.' },
      { text: '1 sentence has a number the material doesn’t state: edit the text.' },
      { text: '1 number isn’t in the material the post came from: fix or remove it.' },
      { text: '1 research claim needs its source named in the text.' },
      { text: 'The claim checker did not answer; run the check again.', actions: ['run_checks'] },
    ]);
  });

  it('says a finding about the whole post is about the whole post, not the text', () => {
    const closed: Finding = {
      code: 'blocklist-not-configured',
      severity: 'block',
      message: 'The blocklist is not set up yet. Save it once in Settings > Policy.',
      overridable: false,
    };
    const [item] = claimItems(flagged([closed]), new Map());
    if (!item) throw new Error('no claim item');
    expect(item).toMatchObject({ field: undefined, quote: undefined, state: 'setting' });
    expect(claimPlace(item)).toBe('About the whole post');
  });

  it('asks for a new check when the text moved on or the check never ran', () => {
    const edited = TEXT.replace(FIRST, 'So I started with the traces.');
    const moved = flagged([unsupported(FIRST), unsupported(SECOND)], { displayText: edited, payload: edited });
    expect(claimBlockers(moved, claimItems(moved, new Map()))).toEqual([
      { text: 'The text changed since the claims were checked: run the checks again.', actions: ['run_checks'] },
    ]);
    const never = makePost({ derivedClaims: null });
    expect(claimBlockers(never, claimItems(never, new Map()))).toEqual([
      { text: 'Run the checks: the claims haven’t been checked yet.', actions: ['run_checks'] },
    ]);
    const passed = makePost();
    expect(claimBlockers(passed, claimItems(passed, new Map()))).toEqual([]);
  });

  it('never treats a cut result of blockers only as resolved', async () => {
    const post = flagged([unsupported(FIRST)], {});
    const cut = { ...post, derivedClaims: claimsCheck([unsupported(FIRST)], { truncated: 2 }) };
    const digests = await digestsOf(cut);
    const confirmed = { ...cut, claimConfirmations: [{ field: 'displayText', quoteSha256: await sha256Hex(FIRST), confirmedAt: T0 }] };
    const items = claimItems(confirmed, digests);
    expect(claimsResolved(confirmed, items)).toBe(false);
    expect(texts(claimBlockers(confirmed, items))).toEqual([
      'The claims check found more than it could list: fix these, then run the checks again.',
    ]);
  });
});
