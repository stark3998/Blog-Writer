import { MessageSquareReply, Mic, Send, Stamp } from 'lucide-react';
import { useEffect, useRef } from 'react';

import { DetailList, type DetailItem } from '@/components/shell/detail-list';
import { EmptyState } from '@/components/shell/empty-state';
import { focusPageHeading } from '@/components/shell/focus';
import { Skeleton } from '@/components/ui/skeleton';
import { ProblemAlert } from '@/features/data/problem-alert';
import { useNow } from '@/lib/use-now';

import { InboxItem, UpNext, type InboxActions } from './inbox-item';
import { draftSummary } from './lib/describe';
import { arrangeInbox, splitInbox, type InboxSection, type Today } from './lib/items';

/** The four kinds of item, for the empty inbox. */
const KINDS: readonly DetailItem[] = [
  {
    id: 'approve',
    term: 'Approve',
    icon: Stamp,
    detail: 'Next week’s plan on Sunday evening, and each draft and post when it is ready for review.',
  },
  {
    id: 'answer',
    term: 'Answer',
    icon: Mic,
    detail: 'Micro-interviews: two short questions per piece, under three minutes. Dictation works.',
  },
  { id: 'publish', term: 'Publish', icon: Send, detail: 'One tap at each post slot. Nothing reaches LinkedIn until you tap.' },
  {
    id: 'reply',
    term: 'Reply',
    icon: MessageSquareReply,
    detail: 'Reminders 15 minutes, 1 hour and 3 hours after a post goes live.',
  },
];

function sectionHeadingId(section: InboxSection['id']): string {
  return `today-section-${section}`;
}

function Section({
  section,
  now,
  actions,
  onDismissed,
}: {
  section: InboxSection;
  now: number;
  actions: InboxActions;
  onDismissed: () => void;
}) {
  const headingId = sectionHeadingId(section.id);
  const count = section.items.length;
  // Draft posts say where they stand ("2 ready to approve, 3 need an edit").
  const summary = section.id === 'posts' ? draftSummary(section.items, now) : undefined;
  return (
    <section aria-labelledby={headingId} data-today-section={section.id}>
      <div className="border-b border-line-strong pb-2">
        <div className="flex items-baseline gap-2.5">
          <h2 id={headingId} tabIndex={-1} className="font-serif text-xl font-medium text-ink outline-none">
            {section.title}
          </h2>
          {/* "Up next" came from here: the count is of the rest. */}
          <span aria-hidden="true" data-slot="section-count" className="text-sm tabular-nums text-ink-muted">
            {section.afterUpNext ? `${String(count)} more` : count}
          </span>
        </div>
        {summary ? <p className="mt-0.5 text-sm text-ink-muted">{summary}</p> : null}
      </div>
      <ol aria-labelledby={headingId}>
        {section.items.map((item) => (
          <InboxItem key={item.id} item={item} now={now} actions={actions} onDismissed={onDismissed} />
        ))}
      </ol>
    </section>
  );
}

function InboxSkeleton() {
  return (
    <section aria-busy="true" aria-labelledby="today-inbox-loading" className="grid gap-6">
      <h2 id="today-inbox-loading" className="sr-only">
        Loading what needs you
      </h2>
      <Skeleton className="h-36 rounded-xl" />
      <div className="grid gap-3">
        <Skeleton className="h-6 w-48" />
        <Skeleton className="h-20" />
        <Skeleton className="h-20" />
        <Skeleton className="h-20" />
      </div>
    </section>
  );
}

interface TodayInboxProps extends InboxActions {
  today: Today | undefined;
  isPending: boolean;
  error: unknown;
  onRetry: () => void;
}

/**
 * Everything that waits on the owner, each item saying what it is, why it needs them and the one
 * thing to do: the most urgent first on its own ("Up next"), then sections in priority order
 * (needs you now, draft posts by slot, articles to review, everything else).
 */
export function TodayInbox({ today, isPending, error, onRetry, onReply, onSnapshot }: TodayInboxProps) {
  const now = useNow();
  const containerRef = useRef<HTMLDivElement>(null);
  // After a dismissal, focus goes to the first section heading that still exists.
  const refocus = useRef(false);
  const actions: InboxActions = { onReply, onSnapshot };

  useEffect(() => {
    if (!refocus.current) return;
    refocus.current = false;
    const heading = containerRef.current?.querySelector<HTMLElement>('#today-up-next, [data-today-section] h2');
    if (heading) heading.focus();
    else focusPageHeading();
  });

  if (isPending && !today) return <InboxSkeleton />;
  if (!today) {
    return (
      <ProblemAlert
        error={error}
        title="Couldn’t load what needs you."
        onRetry={onRetry}
        retryLabel="Try loading Today again"
      />
    );
  }

  const { cards } = splitInbox(today.items);
  const onDismissed = () => {
    refocus.current = true;
  };

  if (cards.length === 0) {
    return (
      <EmptyState
        size="lg"
        title="Nothing needs you right now."
        yourPart="Clear this list when it fills up. Most items take a minute or two, and they work one-handed on your phone."
        className="lg:grid-cols-1"
      >
        <p>When the engine needs a decision from you, it appears here with one clear action. There are four kinds:</p>
        <DetailList items={KINDS} className="mt-6" />
      </EmptyState>
    );
  }

  const { upNext, sections } = arrangeInbox(cards, now);
  return (
    <div ref={containerRef} className="grid gap-10">
      {upNext ? <UpNext item={upNext} now={now} actions={actions} onDismissed={onDismissed} /> : null}
      {sections.map((section) => (
        <Section key={section.id} section={section} now={now} actions={actions} onDismissed={onDismissed} />
      ))}
    </div>
  );
}
