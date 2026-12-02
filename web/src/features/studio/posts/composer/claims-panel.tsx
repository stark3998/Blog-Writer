import { CircleCheck, CircleDashed, CircleHelp, CircleX, ListChecks, PencilLine, RefreshCw, Settings2, TriangleAlert, type LucideIcon } from 'lucide-react';
import { useEffect, useId, useRef } from 'react';
import { Link } from 'react-router';

import { Alert, AlertActions, AlertDescription } from '@/components/ui/alert';
import { Button } from '@/components/ui/button';
import { isProblem, problemMessage } from '@/lib/api/problems';
import { cn } from '@/lib/cn';

import { claimAdvice, claimPlace, type ClaimItem, type ClaimState } from '../model/claims';
import { POLICY_FINDINGS, POLICY_PATH } from '../model/reasons';
import { findingSlide } from '../model/types';

export interface ClaimsPanelProps {
  /** The claims check's findings (`model/claims.claimItems`), blockers first. */
  items: readonly ClaimItem[];
  /** The post is read-only here (writing, in the kit, live...): nothing to confirm or edit. */
  readOnly: boolean;
  /** Unsaved edits: a confirmation is for the saved text, so it waits for the save. */
  dirty: boolean;
  /** The sentence being confirmed right now. */
  pending?: string;
  /** The last refused confirmation. */
  error?: unknown;
  onConfirm: (item: ClaimItem) => void;
  /** Takes the owner to the sentence (selects it in the text, or opens its slide). */
  onEdit: (item: ClaimItem) => void;
  onRunChecks?: () => void;
}

const LOOKS: Readonly<Record<ClaimState, { icon: LucideIcon; tone: string }>> = {
  confirmable: { icon: CircleHelp, tone: 'text-warn' },
  confirmed: { icon: CircleCheck, tone: 'text-success' },
  numbered: { icon: CircleX, tone: 'text-danger' },
  number: { icon: CircleX, tone: 'text-danger' },
  unlocated: { icon: CircleX, tone: 'text-danger' },
  source: { icon: CircleX, tone: 'text-danger' },
  changed: { icon: RefreshCw, tone: 'text-warn' },
  setting: { icon: CircleDashed, tone: 'text-warn' },
  unfinished: { icon: CircleDashed, tone: 'text-warn' },
  other: { icon: CircleX, tone: 'text-danger' },
};

/** True when the composer can take the owner to the claim (the post text, or a slide). */
export function editableInComposer(item: ClaimItem): boolean {
  if (findingSlide(item.finding) !== undefined) return true;
  return item.field === 'displayText' && typeof item.finding.start === 'number' && typeof item.finding.end === 'number';
}

/** What the owner can do about the open blockers, only the kinds there are. */
function summary(items: readonly ClaimItem[]): string {
  const open = items.filter((item) => item.blocking && item.state !== 'confirmed');
  const confirmed = items.filter((item) => item.state === 'confirmed').length;
  if (open.length === 0) {
    if (confirmed === 0) return 'Nothing here blocks approval.';
    return confirmed === 1
      ? 'You confirmed the one sentence the material doesn’t back. Nothing here blocks approval.'
      : `You confirmed the ${String(confirmed)} sentences the material doesn’t back. Nothing here blocks approval.`;
  }
  const has = (...states: ClaimState[]) => open.some((item) => states.includes(item.state));
  const lead = `${String(open.length)} ${open.length === 1 ? 'thing blocks' : 'things block'} approval here.`;
  const next: string[] = [];
  if (has('setting')) next.push('The claims weren’t checked: a setting comes first, then run the checks again.');
  if (has('unfinished')) next.push('The check didn’t finish: run it again.');
  if (has('changed')) next.push('The text changed since the check: run it again.');
  const edits = has('numbered', 'number', 'source', 'unlocated');
  if (has('confirmable')) {
    next.push(
      edits
        ? 'Sentences about your own experience can be confirmed by you; numbers and sources are fixed in the text.'
        : 'Sentences about your own experience can be confirmed by you.',
    );
  } else if (edits) {
    next.push('Numbers and sources are fixed in the text.');
  }
  return [lead, ...next].join(' ');
}

function ConfirmError({ error, onRunChecks }: { error: unknown; onRunChecks?: () => void }) {
  const stale = isProblem(error, 'claims_check_stale');
  return (
    <Alert variant="error">
      <AlertDescription>
        <p>
          {stale
            ? 'The text changed since the claims were checked. Run the checks, then confirm the sentences they flag.'
            : isProblem(error, 'etag_mismatch')
              ? 'The post changed since you opened it. It has been reloaded: check the sentence and confirm it again.'
              : problemMessage(error)}
        </p>
      </AlertDescription>
      {stale && onRunChecks ? (
        <AlertActions>
          <Button size="sm" variant="secondary" onClick={onRunChecks}>
            Run the checks
          </Button>
        </AlertActions>
      ) : null}
    </Alert>
  );
}

/** The same sentence after the post reloads: its field and text (its index can move). */
function keyOf(item: ClaimItem): string {
  return `${item.field ?? ''}\u0000${item.quote ?? ''}`;
}

/**
 * What the claims check flagged (plan: "LinkedIn Studio / Checks"), sentence by sentence, with
 * what to do: a sentence about the owner's own experience can be confirmed by them ("It’s true:
 * I did or saw this", bound to that exact text); numbers and sources are fixed in the text; a
 * check that waits on a setting links to Settings > Policy, and one that did not finish offers a
 * new run. A confirmed sentence says so and stops blocking approval; focus then moves to the next
 * sentence to confirm (or stays on the confirmed one). Today's "Confirm sentences" opens the
 * composer here (`?focus=claims`).
 */
export function ClaimsPanel({ items, readOnly, dirty, pending, error, onConfirm, onEdit, onRunChecks }: ClaimsPanelProps) {
  const headingId = useId();
  // The sentence whose confirmation was sent: once it reads as confirmed, its button is gone.
  const pressed = useRef<string | null>(null);
  const listRef = useRef<HTMLUListElement>(null);

  useEffect(() => {
    const key = pressed.current;
    if (key === null) return;
    if (error) {
      // Refused: the button is still there and keeps focus.
      pressed.current = null;
      return;
    }
    const index = items.findIndex((item) => keyOf(item) === key);
    if (index >= 0 && items[index]?.state !== 'confirmed') return;
    pressed.current = null;
    const next = listRef.current?.querySelector<HTMLElement>('button[data-confirm]:not(:disabled)');
    const target = next ?? (index >= 0 ? document.getElementById(`${headingId}-item-${String(index)}`) : null);
    target?.focus();
  });

  if (items.length === 0) return null;
  const canConfirm = items.some((item) => item.state === 'confirmable');

  return (
    <section aria-labelledby={headingId} className="grid scroll-mt-6 gap-3" data-slot="claims-panel" data-part="claims">
      <div className="grid gap-1">
        <h3 id={headingId} tabIndex={-1} className="text-sm font-semibold text-ink outline-none">
          What the claims check flagged
        </h3>
        <p className="text-sm text-ink-muted">{summary(items)}</p>
      </div>
      {error ? <ConfirmError error={error} onRunChecks={onRunChecks} /> : null}
      {canConfirm && dirty && !readOnly ? (
        <p className="text-sm text-ink-muted">Save your changes first: you confirm sentences as they are saved.</p>
      ) : null}
      <ul ref={listRef} className="divide-y divide-line border-y border-line">
        {items.map((item, index) => {
          const { icon: Icon, tone } = item.blocking ? LOOKS[item.state] : { icon: TriangleAlert, tone: 'text-warn' };
          const busy = pending !== undefined && pending === item.quote;
          // Each item is named by its sentence (or, without one, by what to do).
          const quoteId = `${headingId}-quote-${String(index)}`;
          const adviceId = `${headingId}-advice-${String(index)}`;
          // Buttons say which sentence they act on, for screen readers (every item has the same two).
          const which = item.quote ? <span className="sr-only">{`: “${item.quote}”`}</span> : null;
          const edit = !readOnly && editableInComposer(item) && item.state !== 'confirmed';
          const confirm = !readOnly && item.state === 'confirmable';
          const policy = !readOnly && item.blocking && POLICY_FINDINGS.has(item.finding.code);
          const rerun = !readOnly && onRunChecks !== undefined && (item.state === 'setting' || item.state === 'unfinished');
          return (
            <li
              key={`${item.finding.code}-${item.field ?? 'post'}-${String(item.finding.start ?? '')}-${String(index)}`}
              id={`${headingId}-item-${String(index)}`}
              tabIndex={-1}
              data-code={item.finding.code}
              data-state={item.state}
              aria-labelledby={item.quote ? quoteId : adviceId}
              className="flex items-start gap-3 py-3 outline-none"
            >
              <Icon aria-hidden="true" className={cn('mt-1 size-4 shrink-0', tone)} />
              <div className="grid min-w-0 flex-1 gap-1.5">
                {item.quote ? (
                  <blockquote id={quoteId} className="font-serif text-base text-pretty text-ink">{`“${item.quote}”`}</blockquote>
                ) : null}
                <p className="text-xs text-ink-subtle">{claimPlace(item)}</p>
                {item.state === 'confirmed' ? (
                  <p className="flex items-center gap-1.5 text-sm font-medium text-success">
                    <CircleCheck aria-hidden="true" className="size-4" />
                    You confirmed this
                  </p>
                ) : null}
                <p id={adviceId} className="text-sm text-ink-muted">
                  {claimAdvice(item)}
                </p>
                {edit || confirm || policy || rerun ? (
                  <div className="flex flex-wrap items-center gap-2 pt-1">
                    {edit ? (
                      <Button
                        size="sm"
                        variant="secondary"
                        onClick={() => {
                          onEdit(item);
                        }}
                      >
                        <PencilLine aria-hidden="true" />
                        Edit the text
                        {which}
                      </Button>
                    ) : null}
                    {confirm ? (
                      <Button
                        size="sm"
                        variant="secondary"
                        data-confirm=""
                        disabled={dirty || pending !== undefined}
                        onClick={() => {
                          pressed.current = keyOf(item);
                          onConfirm(item);
                        }}
                      >
                        <CircleCheck aria-hidden="true" />
                        {busy ? 'Confirming…' : 'It’s true: I did or saw this'}
                        {which}
                      </Button>
                    ) : null}
                    {policy ? (
                      <Button asChild size="sm" variant="secondary">
                        <Link to={POLICY_PATH}>
                          <Settings2 aria-hidden="true" />
                          Open Blocklist & policy
                        </Link>
                      </Button>
                    ) : null}
                    {rerun ? (
                      <Button size="sm" variant="secondary" onClick={onRunChecks}>
                        <ListChecks aria-hidden="true" />
                        Run the checks
                      </Button>
                    ) : null}
                  </div>
                ) : null}
              </div>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
