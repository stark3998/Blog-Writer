import { SETTING_FINDINGS, UNFINISHED_FINDINGS, type ApprovalReason } from './reasons';
import { findingSlide, type Finding, type Post } from './types';

/**
 * The derived-claims check's findings as the owner resolves them (`linkedin.posts.checks`).
 *
 * A sentence the checker could not map to the material (`unsupported-claim`) with no digits is
 * the owner's to confirm: only they know whether they did or saw it. The confirmation
 * (`POST /api/posts/{id}/claims/confirm`) is bound to the SHA-256 of exactly that text in its
 * field (`post.claimConfirmations`), so it holds while the sentence stays as it is. Numbers and
 * sources are fixed in the text; a check that could not run waits on a setting or a new run.
 */

/** The one claims finding the owner may confirm (`checks.UNSUPPORTED_CLAIM`). */
export const UNSUPPORTED_CLAIM = 'unsupported-claim';

const NUMERAL = /\p{N}/u;

/** A digit or another numeral (`checks.numerals`): a sentence with one is never confirmable. */
export function hasNumerals(text: string): boolean {
  return NUMERAL.test(text);
}

/** SHA-256 of `text` as UTF-8, in lowercase hex: how the server binds a claim confirmation. */
export async function sha256Hex(text: string): Promise<string> {
  const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return Array.from(new Uint8Array(digest), (byte) => byte.toString(16).padStart(2, '0')).join('');
}

/** `text` from code point `start` to `end` (the server's offsets count code points). */
export function codePointSlice(text: string, start: number, end: number): string {
  return Array.from(text).slice(start, end).join('');
}

/**
 * How one finding of the claims check stands:
 * - `confirmable`: an unsupported sentence without numbers; the owner confirms it or edits it;
 * - `confirmed`: the owner confirmed that sentence; it no longer blocks;
 * - `numbered`: an unsupported sentence with a number; edit it (or add the number to the story);
 * - `number`: a number the material does not state;
 * - `unlocated`: the checker's quote is not in the post exactly;
 * - `source`: a research claim whose source is not named;
 * - `changed`: the text changed since the check ran; run the checks again;
 * - `setting`: the check could not run until a setting is saved (the blocklist, the AI-use policy);
 * - `unfinished`: the check did not finish (the checker was down or did not answer); run it again;
 * - `other`: something else (its message says what to do).
 */
export type ClaimState =
  | 'confirmable'
  | 'confirmed'
  | 'numbered'
  | 'number'
  | 'unlocated'
  | 'source'
  | 'changed'
  | 'setting'
  | 'unfinished'
  | 'other';

export interface ClaimItem {
  readonly finding: Finding;
  /**
   * The published field it is in (`displayText`, `slides[2]`, `documentTitle`...); `undefined`
   * for a finding about the whole post (a setting, a check that did not finish, a lost source).
   */
  readonly field: string | undefined;
  /** The text the check flagged: the finding's quote, else its span of the saved text. */
  readonly quote: string | undefined;
  readonly state: ClaimState;
  readonly blocking: boolean;
}

const SOURCE_CODES = new Set(['attribution-missing', 'attribution-not-inline', 'attribution-title-missing', 'sources-slide-missing']);

/** The saved text of a field, where the web reads it as the server does (not the slides). */
function savedText(post: Post, field: string | undefined): string | undefined {
  if (field === 'displayText') return post.displayText;
  if (field === 'documentTitle') return post.documentTitle ?? undefined;
  return undefined;
}

function located(finding: Finding): finding is Finding & { start: number; end: number } {
  return typeof finding.start === 'number' && typeof finding.end === 'number' && finding.end > finding.start;
}

/** The text a finding is about, and whether the saved text still holds it at its span. */
function quoteOf(post: Post, finding: Finding, field: string | undefined): { quote: string | undefined; current: boolean } {
  const saved = savedText(post, field);
  const span = saved !== undefined && located(finding) ? codePointSlice(saved, finding.start, finding.end) : undefined;
  const quote = finding.quote ?? span;
  if (quote === undefined || span === undefined) return { quote, current: true };
  return { quote, current: span === quote };
}

/** True when the owner confirmed exactly `quote` in `field` (`digests`: text -> SHA-256 hex). */
export function isConfirmed(
  post: Pick<Post, 'claimConfirmations'>,
  field: string,
  quote: string,
  digests: ReadonlyMap<string, string>,
): boolean {
  const digest = digests.get(quote);
  if (digest === undefined) return false;
  return (post.claimConfirmations ?? []).some((confirmation) => confirmation.field === field && confirmation.quoteSha256 === digest);
}

function stateOf(finding: Finding, quote: string | undefined, current: boolean, confirmed: boolean): ClaimState {
  if (finding.code === UNSUPPORTED_CLAIM) {
    if (!current) return 'changed';
    if (!located(finding) || quote === undefined || quote.trim() === '') return 'unlocated';
    if (hasNumerals(quote)) return 'numbered';
    return confirmed ? 'confirmed' : 'confirmable';
  }
  if (finding.code === 'unsupported-number') return current ? 'number' : 'changed';
  if (SOURCE_CODES.has(finding.code)) return current ? 'source' : 'changed';
  if (SETTING_FINDINGS.has(finding.code)) return 'setting';
  if (UNFINISHED_FINDINGS.has(finding.code)) return 'unfinished';
  return 'other';
}

/** The claims check's findings on `post`, blockers first, each with how it stands. */
export function claimItems(post: Post, digests: ReadonlyMap<string, string>): ClaimItem[] {
  const findings = post.derivedClaims?.findings ?? [];
  const items = findings.map((finding): ClaimItem => {
    const field = finding.field ?? undefined;
    const { quote, current } = quoteOf(post, finding, field);
    const confirmed = quote !== undefined && field !== undefined && isConfirmed(post, field, quote, digests);
    return {
      finding,
      field,
      quote,
      state: stateOf(finding, quote, current, confirmed),
      blocking: finding.severity === 'block',
    };
  });
  return [...items.filter((item) => item.blocking), ...items.filter((item) => !item.blocking)];
}

/** The texts whose SHA-256 the confirmations are compared with (the confirmable quotes). */
export function quotesToHash(post: Post): string[] {
  const quotes = claimItems(post, new Map())
    .filter((item) => item.state === 'confirmable')
    .map((item) => item.quote)
    .filter((quote): quote is string => quote !== undefined);
  return [...new Set(quotes)].sort();
}

/** True when the claims check failed only on sentences the owner confirmed (`checks.claims_resolved`). */
export function claimsResolved(post: Post, items: readonly ClaimItem[]): boolean {
  const state = post.derivedClaims;
  if (!state || state.passed) return false;
  const blockers = items.filter((item) => item.blocking);
  if (blockers.length === 0) return false;
  if (state.truncated > 0 && blockers.length === items.length) return false;
  return blockers.every((item) => item.state === 'confirmed');
}

function count(n: number, one: string, many: string): string {
  return `${String(n)} ${n === 1 ? one : many}`;
}

/**
 * Why the claims check stops approval, one concrete sentence per reason ("2 sentences need
 * your confirmation."), with the control that clears it where one does (Settings > Policy for a
 * setting, "Run the checks" for a check that did not finish or ran on older text). Empty when it
 * passed or only confirmed sentences are left.
 */
export function claimBlockers(post: Post, items: readonly ClaimItem[]): ApprovalReason[] {
  const state = post.derivedClaims;
  if (!state) return [{ text: 'Run the checks: the claims haven’t been checked yet.', actions: ['run_checks'] }];
  if (state.passed || claimsResolved(post, items)) return [];
  const blockers = items.filter((item) => item.blocking);
  const of = (wanted: ClaimState) => blockers.filter((item) => item.state === wanted).length;
  if (of('changed') > 0) {
    return [{ text: 'The text changed since the claims were checked: run the checks again.', actions: ['run_checks'] }];
  }
  const reasons: ApprovalReason[] = [];
  // A setting first: until it is saved the claims are not checked at all.
  for (const item of blockers) {
    if (item.state === 'setting') reasons.push({ text: item.finding.message, actions: ['settings', 'run_checks'] });
  }
  const confirmable = of('confirmable');
  if (confirmable > 0) reasons.push({ text: `${count(confirmable, 'sentence needs', 'sentences need')} your confirmation.` });
  const numbered = of('numbered');
  if (numbered > 0) {
    reasons.push({ text: `${count(numbered, 'sentence has a number', 'sentences have numbers')} the material doesn’t state: edit the text.` });
  }
  const numbers = of('number');
  if (numbers > 0) {
    reasons.push({
      text: `${count(numbers, 'number isn’t', 'numbers aren’t')} in the material the post came from: fix or remove ${numbers === 1 ? 'it' : 'them'}.`,
    });
  }
  const unlocated = of('unlocated');
  if (unlocated > 0) {
    reasons.push({
      text: `${count(unlocated, 'claim doesn’t', 'claims don’t')} match the material: edit the text or run the checks again.`,
      actions: ['run_checks'],
    });
  }
  const sources = of('source');
  if (sources > 0) {
    reasons.push({ text: `${count(sources, 'research claim needs its', 'research claims need their')} source named in the text.` });
  }
  for (const item of blockers) {
    if (item.state === 'unfinished') reasons.push({ text: item.finding.message, actions: ['run_checks'] });
    if (item.state === 'other') {
      reasons.push(item.finding.code === 'claims-blocklist-hit' ? { text: item.finding.message, actions: ['settings'] } : { text: item.finding.message });
    }
  }
  if (state.truncated > 0 && blockers.length === items.length) {
    reasons.push({ text: 'The claims check found more than it could list: fix these, then run the checks again.', actions: ['run_checks'] });
  }
  return reasons.length > 0 ? reasons : [{ text: 'The claims check failed: run the checks again.', actions: ['run_checks'] }];
}

/** Where a claim is, in words. */
export function claimPlace(item: ClaimItem): string {
  const slide = findingSlide(item.finding);
  if (slide !== undefined) return `On slide ${String(slide + 1)}`;
  if (item.field === undefined) return 'About the whole post';
  switch (item.field) {
    case 'displayText':
      return 'In the post text';
    case 'documentTitle':
      return 'In the document title';
    case 'carouselSpec':
      return 'In the slides';
    default:
      return item.field.startsWith('poll') ? 'In the poll' : item.field.startsWith('attributions') ? 'In the sources' : 'In the post';
  }
}

/** What to do about a claim, in one or two plain sentences. */
export function claimAdvice(item: ClaimItem): string {
  switch (item.state) {
    case 'confirmable':
      return 'This isn’t in the story, POV, article or brief the post came from. If you did or saw it yourself, confirm it; if not, edit or remove it.';
    case 'confirmed':
      return 'It no longer blocks approval, and stays confirmed while the sentence stays exactly as it is.';
    case 'numbered':
      return 'It has a number the material doesn’t state, so only an edit can clear it. Add this number to the story, or remove it.';
    case 'number':
      return 'This number isn’t in the material the post came from. Add this number to the story, or remove it.';
    case 'unlocated':
      return 'The checker couldn’t find this exact sentence in the post. Edit the text, or run the checks again.';
    case 'changed':
      return 'The text changed since the claims were checked. Run the checks again.';
    case 'setting':
      return `${item.finding.message} The claims weren’t checked: once it is done, run the checks again.`;
    case 'unfinished':
      return `${item.finding.message} No edit is needed for this.`;
    case 'source':
    case 'other':
      return item.finding.message;
  }
}
