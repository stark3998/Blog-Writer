import { useQueryClient } from '@tanstack/react-query';
import { Fragment } from 'react';
import { Link } from 'react-router';

import { Badge } from '@/components/ui/badge';
import { Button } from '@/components/ui/button';
import { useApiMutation } from '@/lib/query/api-query';
import { queryKeys } from '@/lib/query/keys';
import { cn } from '@/lib/cn';
import { pillarThreadClass } from '@/lib/pillars';

import { describeItem, type ItemFact, type ItemView } from './lib/describe';
import { itemTarget, type Today, type TodayItem } from './lib/items';
import type { DueTone } from './lib/time';

export interface InboxActions {
  /** Opens the Engage panel replying on a post (reply reminders). */
  readonly onReply: (postId: string | null) => void;
  /** Opens the snapshot form for a post. */
  readonly onSnapshot: (postId: string) => void;
}

const DUE_TONE: Readonly<Record<DueTone, string>> = {
  overdue: 'font-medium text-danger',
  soon: 'font-medium text-warn',
  later: '',
};

/** The item's facts on one line: kind, pillar, format, when. Separated for screen readers too. */
function Facts({ facts }: { facts: readonly ItemFact[] }) {
  if (facts.length === 0) return null;
  return (
    <p className="flex flex-wrap items-center gap-x-3 gap-y-1 text-sm text-ink-muted">
      {facts.map((fact, index) => {
        const Icon = fact.icon;
        return (
          <Fragment key={fact.key}>
            {index > 0 ? <span className="sr-only">, </span> : null}
            <span className={cn('inline-flex items-center gap-1.5', fact.tone ? DUE_TONE[fact.tone] : undefined)}>
              {Icon ? <Icon aria-hidden="true" className="size-4 shrink-0" /> : null}
              {fact.dateTime ? <time dateTime={fact.dateTime}>{fact.text}</time> : fact.text}
            </span>
          </Fragment>
        );
      })}
    </p>
  );
}

/**
 * Why the item needs the owner: the state in plain words (an icon and words, never colour alone),
 * what exactly (what only an edit clears, the failing gates) and the server's sentence when the title
 * is the content ("Post at 10:00 AM: tap to publish"). Nothing to say: nothing rendered.
 */
function ItemState({ view, className }: { view: ItemView; className?: string }) {
  const { status, why } = view;
  if (!status && !why) return null;
  const Icon = status?.icon;
  // Read as sentences: "Needs an edit. 1 number not in the material."
  const pause = <span className="sr-only">. </span>;
  return (
    <p className={cn('flex min-w-0 flex-wrap items-center gap-x-2 gap-y-1 text-sm', className)}>
      {status && Icon ? (
        <Badge variant={status.tone} data-tone={status.tone} className="shrink whitespace-normal">
          <Icon aria-hidden="true" />
          {status.label}
        </Badge>
      ) : null}
      {status?.detail ? (
        <>
          {pause}
          <span className="text-ink-muted">{status.detail}</span>
        </>
      ) : null}
      {why ? (
        <>
          {status ? pause : null}
          <span className="text-ink">{why}</span>
        </>
      ) : null}
    </p>
  );
}

/**
 * The item's one action. It covers the whole row (a stretched target), so a row is one tap target;
 * its name repeats what the item is for screen readers ("Approve: So I started at the gateway").
 */
function PrimaryAction({
  item,
  view,
  actions,
  featured,
}: {
  item: TodayItem;
  view: ItemView;
  actions: InboxActions;
  featured: boolean;
}) {
  const target = itemTarget(item);
  const label = (
    <>
      {view.action}
      <span className="sr-only">: {view.title}</span>
    </>
  );
  // Up next's button spans a phone's width (the page's one primary action); a row's sits beside
  // its state.
  const className = cn('after:absolute after:inset-0 after:rounded-[inherit]', featured && 'w-full @lg:w-auto');
  const variant = featured ? 'primary' : 'secondary';
  switch (target.kind) {
    case 'engage':
      return (
        <Button
          variant={variant}
          className={className}
          onClick={() => {
            actions.onReply(target.postId);
          }}
        >
          {label}
        </Button>
      );
    case 'snapshot':
      return (
        <Button
          variant={variant}
          className={className}
          onClick={() => {
            actions.onSnapshot(target.postId);
          }}
        >
          {label}
        </Button>
      );
    case 'page':
      return (
        <Button asChild variant={variant} className={className}>
          <Link to={target.href}>{label}</Link>
        </Button>
      );
  }
}

function DismissReminder({ item, title, onDismissed }: { item: TodayItem; title: string; onDismissed: () => void }) {
  const client = useQueryClient();
  const reminderId = item.refs?.reminderId;
  const dismiss = useApiMutation('post', '/api/reminders/{reminder_id}/dismiss', {
    successToast: 'Reminder dismissed.',
    errorToast: 'Couldn’t dismiss the reminder.',
    invalidates: [queryKeys.today],
    onSuccess: () => {
      // Take the item away at once; the refetch confirms it.
      client.setQueryData<Today>(queryKeys.today, (today) =>
        today ? { ...today, items: today.items.filter((current) => current.id !== item.id) } : today,
      );
      onDismissed();
    },
  });
  if (!reminderId) return null;
  return (
    <Button
      variant="ghost"
      className="relative z-10 shrink-0"
      disabled={dismiss.isPending}
      onClick={() => {
        dismiss.mutate({ params: { path: { reminder_id: reminderId } } });
      }}
    >
      Dismiss
      <span className="sr-only">: {title}</span>
    </Button>
  );
}

/** The pillar's thread down the item's edge (decorative: the pillar's name is in the facts). */
function Thread({ pillar }: { pillar: string | undefined }) {
  return (
    <span
      aria-hidden="true"
      data-slot="pillar-thread"
      className={cn('w-1 shrink-0 self-stretch rounded-full', pillar ? pillarThreadClass(pillar) : 'bg-line')}
    />
  );
}

interface ItemProps {
  item: TodayItem;
  now: number;
  actions: InboxActions;
  /** A reminder was dismissed: the list moves focus somewhere that still exists. */
  onDismissed: () => void;
}

/** What the item is: its title (the owner's writing in the reading serif) and its facts. */
function ItemHead({ view, featured, className }: { view: ItemView; featured: boolean; className?: string }) {
  return (
    <div className={cn('grid min-w-0 content-start gap-1.5', className)}>
      <h3
        className={cn(
          'text-pretty text-ink',
          view.writing
            ? cn('font-serif font-medium', featured ? 'text-xl' : 'text-lg leading-snug')
            : cn('font-semibold', featured ? 'text-lg' : 'text-base'),
        )}
      >
        {view.title}
      </h3>
      <Facts facts={view.facts} />
    </div>
  );
}

/**
 * The item's body, laid out by the width of the inbox (a container query), not the window: beside
 * the week on a wide screen it is narrower than the window suggests.
 *
 * - Narrow (a phone): what it is, then why beside the button (they wrap apart when both are long).
 * - From 32rem: the button on the right, centred on what it is and why.
 * - From 64rem (a very wide screen): why gets a column of its own between them, the same width on
 *   every row, so the states line up and read down the page.
 */
const BODY = cn(
  'grid min-w-0 flex-1',
  '@lg:grid-cols-[minmax(0,1fr)_auto] @lg:gap-x-6 @lg:gap-y-2',
  '@5xl:grid-cols-[minmax(0,1fr)_minmax(15rem,0.4fr)_auto] @5xl:gap-y-0',
);
const HEAD = '@lg:col-start-1 @lg:row-start-1';
const STATE = '@lg:col-start-1 @lg:row-start-2 @5xl:col-start-2 @5xl:row-start-1 @5xl:self-center';

/** Where the buttons go: beside why on a phone, then a column of their own. */
function actionsPlace(hasState: boolean): string {
  return cn(
    '@lg:col-start-2 @lg:self-center',
    // Centred on what it is and why; without a state, one grid row (no empty row below).
    hasState ? '@lg:row-[1/span_2]' : '@lg:row-1',
    // The same width on every row, so the state column lines up across rows.
    '@5xl:col-start-3 @5xl:row-1 @5xl:min-w-48 @5xl:justify-end',
  );
}

function hasState(view: ItemView): boolean {
  return view.status !== undefined || view.why !== undefined;
}

/** One item in a section: a row on a hairline whose whole area opens it. */
export function InboxItem({ item, now, actions, onDismissed }: ItemProps) {
  const view = describeItem(item, now);
  return (
    <li
      data-kind={item.kind}
      className={cn(
        'relative flex gap-4 py-4 transition-colors duration-150 hover:bg-wash',
        'before:absolute before:inset-x-0 before:bottom-0 before:h-px before:bg-line',
        '@lg:-mx-3 @lg:gap-5 @lg:rounded-md @lg:px-3 @lg:before:inset-x-3',
      )}
    >
      <Thread pillar={view.pillar} />
      <div className={cn(BODY, 'gap-y-3')}>
        <ItemHead view={view} featured={false} className={HEAD} />
        <div className="flex flex-wrap items-center gap-x-4 gap-y-3 @lg:contents">
          <ItemState view={view} className={STATE} />
          <div className={cn('ml-auto flex items-center gap-2 @lg:ml-0', actionsPlace(hasState(view)))}>
            <PrimaryAction item={item} view={view} actions={actions} featured={false} />
            <DismissReminder item={item} title={view.title} onDismissed={onDismissed} />
          </div>
        </div>
      </div>
    </li>
  );
}

/** The most urgent item on its own, with the page's one primary button. */
export function UpNext({ item, now, actions, onDismissed }: ItemProps) {
  const view = describeItem(item, now);
  return (
    <section
      aria-labelledby="today-up-next"
      data-kind={item.kind}
      className="relative grid gap-3 rounded-xl border border-line-strong bg-sheet p-4 transition-colors duration-150 hover:bg-wash sm:p-5"
    >
      <h2 id="today-up-next" tabIndex={-1} className="text-sm font-semibold text-ink-muted outline-none">
        Up next
      </h2>
      <div className="flex gap-4 @lg:gap-5">
        <Thread pillar={view.pillar} />
        <div className={cn(BODY, 'gap-y-4')}>
          <ItemHead view={view} featured className={HEAD} />
          <div className="grid gap-3 @lg:contents">
            <ItemState view={view} className={STATE} />
            <div className={cn('flex flex-col gap-2 @lg:flex-row @lg:items-center', actionsPlace(hasState(view)))}>
              <PrimaryAction item={item} view={view} actions={actions} featured />
              <DismissReminder item={item} title={view.title} onDismissed={onDismissed} />
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
