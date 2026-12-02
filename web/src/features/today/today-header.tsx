import {
  CalendarClock,
  ChartNoAxesColumn,
  FilePen,
  MessageSquareReply,
  Mic,
  Stamp,
  TriangleAlert,
  type LucideIcon,
} from 'lucide-react';

import { documentTitle } from '@/app/nav';

import type { SubjectCount } from './lib/items';
import { TodayStatus } from './today-status';

const SUBJECT_ICONS: Readonly<Record<SubjectCount['subject'], LucideIcon>> = {
  posts: Stamp,
  articles: FilePen,
  interviews: Mic,
  plans: CalendarClock,
  replies: MessageSquareReply,
  numbers: ChartNoAxesColumn,
  other: TriangleAlert,
};

/** "8 posts": the count in ink, the noun quieter. */
function Chip({ count }: { count: SubjectCount }) {
  const Icon = SUBJECT_ICONS[count.subject];
  const [number, ...words] = count.label.split(' ');
  return (
    <span className="inline-flex items-center gap-1.5 rounded-md border border-line px-2.5 py-1 text-sm text-ink-muted">
      <Icon aria-hidden="true" className="size-4 shrink-0 text-ink-subtle" />
      <span>
        <span className="font-semibold tabular-nums text-ink">{number}</span> {words.join(' ')}
      </span>
    </span>
  );
}

/**
 * Today's title, what waits on the owner as one chip per kind ("8 posts", "15 articles", "1
 * interview"), and who is signed in. The h1 takes focus after navigation (screen readers announce
 * the page).
 */
export function TodayHeader({ counts }: { counts: readonly SubjectCount[] | undefined }) {
  return (
    <div className="mb-8 flex flex-wrap items-end justify-between gap-x-10 gap-y-4 md:mb-10">
      <div className="grid gap-3">
        <title>{documentTitle('Today')}</title>
        <h1 tabIndex={-1} className="font-serif text-2xl font-medium text-ink outline-none md:text-3xl">
          Today
        </h1>
        {counts && counts.length > 0 ? (
          <ul aria-label="What needs you" className="flex flex-wrap gap-2">
            {counts.map((count) => (
              <li key={count.subject}>
                <Chip count={count} />
              </li>
            ))}
          </ul>
        ) : null}
      </div>
      <TodayStatus className="mt-0 text-xs sm:text-sm" />
    </div>
  );
}
