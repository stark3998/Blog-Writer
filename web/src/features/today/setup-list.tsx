import { ChevronRight } from 'lucide-react';
import { Link } from 'react-router';

import { itemTarget, kindMeta, type TodayItem } from './lib/items';

/**
 * Owner inputs and the restore drill that nothing waits on yet, as what to do; each unlocks part
 * of the engine. Those that work waits on are notices above (`isNotice`).
 */
export function SetupList({ items }: { items: readonly TodayItem[] }) {
  if (items.length === 0) return null;
  return (
    <section aria-labelledby="today-setup">
      <h2 id="today-setup" className="font-serif text-xl font-medium text-ink">
        Finish setting up
      </h2>
      <p className="mt-1 text-sm text-ink-muted">Each one unlocks part of the engine.</p>
      <ul className="mt-3 border-t border-line">
        {items.map((item) => {
          const meta = kindMeta(item.kind);
          const Icon = meta.icon;
          const target = itemTarget(item);
          return (
            <li key={item.id} className="border-b border-line">
              <Link
                to={target.kind === 'page' ? target.href : '/today'}
                className="flex min-h-11 items-center gap-3 py-3 text-sm text-ink transition-colors duration-150 hover:bg-wash"
              >
                <Icon aria-hidden="true" className="size-4 shrink-0 text-ink-subtle" />
                <span className="min-w-0 flex-1">{item.title}</span>
                <ChevronRight aria-hidden="true" className="size-4 shrink-0 text-ink-subtle" />
              </Link>
            </li>
          );
        })}
      </ul>
    </section>
  );
}
