import { Page } from '@/components/shell/page';
import { EngagementPanel } from '@/features/engagement/engagement-panel';
import { cn } from '@/lib/cn';

import { IdeaCapture } from './idea-capture';
import { splitInbox, subjectCounts } from './lib/items';
import { useAutonomy, useScorecards, useSystemStatus, useTodayInbox } from './lib/queries';
import { useTodaySheets } from './lib/use-today-sheets';
import { SetupList } from './setup-list';
import { SnapshotSheet } from './snapshot-sheet';
import { TodayHeader } from './today-header';
import { TodayInbox } from './today-inbox';
import { TodayNotices } from './today-notices';
import { WeekSummary } from './week-summary';

/**
 * Today (`/today`): everything that waits on the owner, each item saying what it is, why it needs
 * them and the one thing to do (approve the week's plan, answer interviews, review articles and
 * posts, go live at a slot, reply, log numbers), grouped by urgency; beside it on wide screens
 * (one column on phones), notices that change how the engine behaves (safe mode, the spending
 * brake, the pause switch, LinkedIn and portfolio tokens), quick capture, the Engage panel, the
 * week and its scorecard, and setup items. Reminders and the share target open the Engage panel
 * or the snapshot form in place (`?engage=`, `?snapshot=`, `?share=`). Calls `GET /api/today`,
 * `/api/system/status`, `/api/kb/autonomy`, `/api/plan/scorecard`, `/api/me`, `/api/health`,
 * `POST /api/reminders/{id}/dismiss`, `POST /api/posts/{id}/snapshots` and `POST /api/ideas` (quick
 * capture) (contract section 10). Today's queries refetch when the owner comes back to the app.
 */
export function TodayPage() {
  const inbox = useTodayInbox();
  const status = useSystemStatus();
  const autonomy = useAutonomy();
  const scorecards = useScorecards();
  const sheets = useTodaySheets();

  const parts = inbox.data ? splitInbox(inbox.data.items) : undefined;

  return (
    // Wider than other pages: the inbox and the week side by side, and on a very wide screen a
    // column of its own for each item's state (`InboxItem`).
    <Page className="max-w-[120rem]">
      <TodayHeader counts={parts ? subjectCounts(parts.cards) : undefined} />

      {/* Two columns once the page itself is wide enough (a container query: the sidebar takes
          part of the window): the inbox, and beside it the notices, quick capture, the reply
          helper, the week and setup. One column below that: the notices first, then the inbox. */}
      <div className="@container">
        <div
          className={cn(
            'grid',
            '@4xl:grid-cols-[minmax(0,1fr)_minmax(0,20rem)] @4xl:grid-rows-[auto_1fr] @4xl:gap-x-12',
            '@6xl:grid-cols-[minmax(0,1fr)_minmax(0,22rem)] @6xl:gap-x-16',
          )}
        >
          <TodayNotices
            status={status.data}
            statusFailed={status.isError}
            onRetryStatus={() => void status.refetch()}
            autonomy={autonomy.data}
            items={parts?.notices ?? []}
            className="mb-8 @4xl:col-start-2 @4xl:row-start-1 @4xl:mb-12"
          />

          <div className="@container min-w-0 @4xl:col-start-1 @4xl:row-span-2 @4xl:row-start-1">
            <TodayInbox
              today={inbox.data}
              isPending={inbox.isPending}
              error={inbox.error}
              onRetry={() => void inbox.refetch()}
              onReply={sheets.openReply}
              onSnapshot={sheets.openSnapshot}
            />
          </div>

          <div className="@container mt-14 grid min-w-0 content-start gap-12 @4xl:col-start-2 @4xl:row-start-2 @4xl:mt-0">
            <IdeaCapture />
            <EngagementPanel
              open={sheets.engageOpen}
              onOpenChange={sheets.setEngageOpen}
              request={sheets.engageRequest}
              className="mt-0 md:mt-0"
            />
            <WeekSummary week={inbox.data?.week} history={scorecards.data} failed={inbox.isError && !inbox.data} />
            <SetupList items={parts?.setup ?? []} />
          </div>
        </div>
      </div>

      <SnapshotSheet postId={sheets.snapshotPostId} onClose={sheets.closeSnapshot} />
    </Page>
  );
}
