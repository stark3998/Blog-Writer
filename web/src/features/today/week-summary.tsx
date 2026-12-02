import { ArrowDownRight, ArrowRight, ArrowUpRight, ChevronDown } from 'lucide-react';
import { useState } from 'react';
import { Link } from 'react-router';

import { Button } from '@/components/ui/button';
import { Collapsible, CollapsibleContent, CollapsibleTrigger } from '@/components/ui/collapsible';
import { Skeleton } from '@/components/ui/skeleton';
import type { components } from '@/lib/api/schema';
import { cn } from '@/lib/cn';

import type { Scorecard, TodayWeek } from './lib/items';
import { shortDate } from './lib/time';

type WeekScorecard = components['schemas']['WeekScorecard'];

const MODE_LABELS: Readonly<Record<TodayWeek['mode'], string>> = {
  normal: 'Normal',
  light: 'Light',
  away: 'Away',
};

const MODE_NOTES: Readonly<Record<TodayWeek['mode'], string>> = {
  normal: 'Three posts and the flagship article.',
  light: 'Two posts; the flagship is optional.',
  away: 'Nothing new is written. Approved posts go out through the kit.',
};

/** The owner time budget from the plan: about 2.5 to 3 hours a week. */
const TIME_BUDGET: readonly { id: string; term: string; meta: string; detail: string }[] = [
  { id: 'sunday', term: 'Sunday', meta: '30 min', detail: 'Approve next week’s plan and answer the micro-interviews.' },
  { id: 'mid-week', term: 'Mid-week', meta: '30 min', detail: 'Review the flagship article and its posts.' },
  { id: 'slots', term: 'Each post slot', meta: 'About 1 min', detail: 'Publish with one tap.' },
  { id: 'daily', term: 'Daily', meta: '15 min', detail: 'Engage on LinkedIn: replies and comments.' },
];

/**
 * Where the owner's time goes, stacked so it reads in a narrow column. It never changes, so it
 * waits behind a disclosure (the heading's button) instead of lengthening the column.
 */
function TimeBudget() {
  const [open, setOpen] = useState(false);
  return (
    <Collapsible open={open} onOpenChange={setOpen}>
      <h3 className="text-base font-semibold text-ink">
        <CollapsibleTrigger asChild>
          <Button variant="ghost" size="sm" className="-ml-2.5 text-base font-semibold">
            <ChevronDown aria-hidden="true" className={cn('transition-transform duration-150', open && 'rotate-180')} />
            Where your time goes
          </Button>
        </CollapsibleTrigger>
      </h3>
      <CollapsibleContent>
        <p className="mt-1 text-sm text-ink-muted">A default week, from the plan.</p>
        <dl className="mt-3 border-t border-line text-sm">
          {TIME_BUDGET.map((row) => (
            <div key={row.id} className="grid gap-0.5 border-b border-line py-2.5">
              <dt className="flex items-baseline justify-between gap-3 font-semibold text-ink">
                {row.term}
                <span className="font-normal tabular-nums text-ink-muted">{row.meta}</span>
              </dt>
              <dd className="text-ink-muted">{row.detail}</dd>
            </div>
          ))}
        </dl>
        <p className="mt-3 text-sm font-semibold text-ink">About 2½ to 3 hours a week in total.</p>
      </CollapsibleContent>
    </Collapsible>
  );
}

function planWords(status: TodayWeek['planStatus']): string {
  switch (status) {
    case 'generating':
      return 'Being drafted';
    case 'proposed':
      return 'Waiting for your approval';
    case 'approved':
      return 'Approved';
    case 'closed':
      return 'Closed';
    case null:
    case undefined:
      return 'No plan yet';
  }
}

const percent = (value: number) => `${String(Math.round(value * 100))}%`;
const points = (value: number) => {
  const rounded = Math.round(value * 100);
  return `${rounded > 0 ? '+' : ''}${String(rounded)} pts`;
};
const signed = new Intl.NumberFormat('en-US', { maximumFractionDigits: 1, signDisplay: 'exceptZero' });
const count = new Intl.NumberFormat('en-US');

/** The change since all of last week, or `undefined` when there is nothing to compare with. */
function change(now: number | null | undefined, before: number | null | undefined): number | undefined {
  if (now === null || now === undefined || before === null || before === undefined) return undefined;
  return now - before;
}

interface ScoreProps {
  label: string;
  /** The number, or `null` when there is none yet. */
  value: number | null;
  format?: (value: number) => string;
  /** The change since all of last week (a rise is good). */
  delta?: number;
  formatDelta?: (value: number) => string;
  caption?: string;
}

/**
 * One scorecard figure on a line of its own: its name, the number and the change since last week
 * (a sign and an arrow as well as colour), so all five fit the narrow column beside the inbox.
 */
function Score({ label, value, format = (n) => count.format(n), delta, formatDelta = (n) => signed.format(n), caption }: ScoreProps) {
  const Arrow = delta === undefined ? undefined : delta > 0 ? ArrowUpRight : delta < 0 ? ArrowDownRight : ArrowRight;
  return (
    <div data-slot="score" className="grid grid-cols-[minmax(0,1fr)_auto] items-baseline gap-x-3 gap-y-0.5 py-2.5">
      <dt className="text-ink">{label}</dt>
      <dd className="flex items-baseline justify-end gap-2">
        {value === null ? (
          <span className="text-lg font-semibold text-ink">
            <span aria-hidden="true">–</span>
            <span className="sr-only">No data yet</span>
          </span>
        ) : (
          <span className="text-lg font-semibold tabular-nums text-ink">{format(value)}</span>
        )}
        {delta !== undefined && value !== null && Arrow ? (
          <span
            className={cn(
              'inline-flex items-center gap-0.5 text-sm font-medium tabular-nums',
              delta === 0 ? 'text-ink-muted' : delta > 0 ? 'text-success' : 'text-danger',
            )}
          >
            <Arrow aria-hidden="true" className="size-4 shrink-0" />
            {formatDelta(delta)}
            <span className="sr-only"> vs all of last week</span>
          </span>
        ) : null}
      </dd>
      {caption ? <dd className="col-span-2 text-xs text-ink-subtle">{caption}</dd> : null}
    </div>
  );
}

interface WeekSummaryProps {
  week: TodayWeek | undefined;
  /** Complete weeks, newest first (`GET /api/plan/scorecard`); the first is last week. */
  history: readonly WeekScorecard[] | undefined;
  /** Today could not be loaded (the inbox shows the error): leave out what depends on it. */
  failed?: boolean;
}

/**
 * This week at a glance, beside the inbox: its mode and plan, the quality scorecard so far (posts
 * with the owner's signal, replies, substantive comments, pillar balance, one line each) compared
 * with all of last week, and where the owner's time goes (behind a disclosure). It replaces daily
 * streaks (plan, "Tracking").
 */
export function WeekSummary({ week, history, failed = false }: WeekSummaryProps) {
  const score: Scorecard | null | undefined = week?.scorecard;
  const last = history?.[0]?.scorecard;

  return (
    <section aria-labelledby="your-week" aria-busy={!week && !failed} className="grid gap-6">
      <div>
        <div className="flex flex-wrap items-baseline justify-between gap-x-6 gap-y-1">
          <h2 id="your-week" className="font-serif text-xl font-medium text-ink">
            Your week
          </h2>
          <Link
            to="/calendar/plan"
            className="inline-flex min-h-11 items-center text-sm text-ink underline decoration-line-strong underline-offset-4 hover:decoration-ink md:min-h-0"
          >
            Open the plan
          </Link>
        </div>

        {week ? (
          <dl className="mt-3 grid grid-cols-[auto_minmax(0,1fr)] gap-x-4 gap-y-1.5 text-sm">
            <dt className="text-ink-subtle">Week of</dt>
            <dd className="font-medium text-ink">{shortDate(week.weekStart)}</dd>
            <dt className="text-ink-subtle">Mode</dt>
            <dd className="font-medium text-ink">
              {MODE_LABELS[week.mode]}
              <span className="block font-normal text-ink-muted">{MODE_NOTES[week.mode]}</span>
            </dd>
            <dt className="text-ink-subtle">Plan</dt>
            <dd className="font-medium text-ink">{planWords(week.planStatus)}</dd>
          </dl>
        ) : null}
      </div>

      {!week && !failed ? (
        <div className="grid gap-2">
          <span className="sr-only">Loading the week</span>
          {[0, 1, 2, 3, 4].map((index) => (
            <Skeleton key={index} className="h-8" />
          ))}
        </div>
      ) : null}

      {week ? (
        <div>
          <h3 className="text-base font-semibold text-ink">The scorecard so far</h3>
          {score ? (
            <>
              <p className="mt-1 text-sm text-ink-muted">
                It counts what carries your own signal, not how often you showed up.
                {last ? ' Changes are against all of last week.' : ''}
              </p>
              <dl className="mt-3 divide-y divide-line border-y border-line text-sm">
                <Score label="Posts published" value={score.postsPublished} delta={change(score.postsPublished, last?.postsPublished)} />
                <Score
                  label="With your signal"
                  value={score.postsWithOwnerSignal}
                  caption={`Of ${String(score.postsPublished)} ${score.postsPublished === 1 ? 'post' : 'posts'}: a story, a position or your take`}
                />
                <Score label="Replies" value={score.replies} delta={change(score.replies, last?.replies)} />
                <Score
                  label="Substantive comments"
                  value={score.substantiveComments}
                  delta={change(score.substantiveComments, last?.substantiveComments)}
                />
                <Score
                  label="On a pillar"
                  value={score.onPillarShare ?? null}
                  format={percent}
                  delta={change(score.onPillarShare, last?.onPillarShare)}
                  formatDelta={points}
                  caption="The plan aims for 80% or more"
                />
              </dl>
            </>
          ) : (
            <p className="mt-1 text-sm text-ink-muted">No scorecard yet. It fills in as posts go out and you reply.</p>
          )}
        </div>
      ) : null}

      <TimeBudget />
    </section>
  );
}
