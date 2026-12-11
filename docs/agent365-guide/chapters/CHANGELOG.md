# Chapter changelog

Post-draft corrections to the chapters of the Microsoft Agent 365 Deployment Guide held in this
folder. Each entry records a correction pass against a chapter after it was drafted and reviewed:
what Microsoft changed on a cited page, and what the book did about it.

Entries are appended in date order, oldest first, one heading per chapter per pass.

Project convention: `dateModified` moves only when a chapter's text changes. A pass that corrects
only source dates, footnote dates and ledger quotes leaves `dateModified` where it is, and says so.

## 2026-12-10 — Wave 0 re-verification

The seven Wave 0 pages were drafted and reviewed on 2026-12-03 and 2026-12-04, and passed both
checkers clean. Re-fetching their sources on 2026-12-10 showed that Microsoft had changed 18 cited
pages in the week since, producing 68 chapter-checker errors and 43 ledger quotes that no longer
appeared in the cached page bodies. Three further pages changed **without moving their last-updated
date** — `migrate-file-policies-to-purview`, `protect-office-365` and
`data-security-posture-management-learn-about` — so no front-matter date flagged them and only the
claims ledger detected the change. That is why every missing quote was treated as a possible
change of fact and the page re-read, rather than as a date to correct.

**Changed substantively** (prose now tells the reader something different, so `dateModified` moves):
the landing page, Chapter 1, Chapter 5, Section 46.2 and Appendix B. **Changed in dates and quotes
only** (no sentence changed meaning, `dateModified` stays): Chapter 25 and Section 26.2.

The single most consequential correction is in Section 46.2: a retirement date the deadline register
printed was wrong, and nothing but the ledger could have caught it.

### Landing page (`00-landing.md`) — substantive

Four of this page's 28 cited pages changed. Three moved dates only; `def-posture` was retitled,
renamed its feature and now declares itself preview, reversing a status this page printed.

- `def-posture` — Microsoft retitled the page "AI agent posture risk in Microsoft Defender" ->
  "Understand AI agent risk in Microsoft Defender" and republished it (2026-10-26 -> 2026-12-10).
  Source title and footnote definition both retitled. The chapter checker does not compare titles,
  so this was invisible to it.
- `def-posture` — status reversal, the one claim on this page whose meaning changed. The page now
  states the feature is in preview, so the front-matter feature "AI agent posture risk in Microsoft
  Defender" / "No label" became "Dynamic agent risk" / "Preview" (2026-12-10), and the "In short"
  bullet now reads "Dynamic agent risk (Preview; Learn, 2026-12-10)". The old text printed "No
  label" and told the reader the book followed that page over Defender's What's new. The two sources
  now agree, so the hedge "which the book follows; What's new: Preview, July 2026" was deleted, and
  with it the `[^defender-whats-new]` citation on that sentence.
- `def-posture` — ledger L180, the only NOT_FOUND row: its quote was the page's former heading and
  lead sentence, both gone. Claim restated to the preview status, quote replaced from the current
  body.
- `defender-whats-new` — ledger L172 removed. It existed only to record the "What's new: Preview,
  July 2026" half of the deleted hedge; with that claim gone from the prose the row has nothing to
  verify. The page itself did not change and is still cited twice elsewhere.
- `a365-overview` (2026-11-11 -> 2026-12-03) — Microsoft rewrote the two opening sentences only.
  Both claims this page carries, general availability for the Commercial segment per user and the
  Entra / Purview / Defender split, are unchanged and their quotes still match.
- `entra-agentid-whats-new` (2026-10-23 -> 2026-12-06) — the page only grew; both quotes still
  match.
- `foundry-a365-data` (2026-09-29 -> 2026-12-10) — Microsoft rewrote the page's network guidance,
  but this page states none of it; all three claims it draws are unchanged. The retired firewall
  advice was deliberately not carried anywhere.
- `accessed` moved to 2026-12-10 on the four re-read sources only. `last_verified` 2026-12-03 ->
  2026-12-10.

After the pass: 0 errors, 0 warnings, 1591 words (1600 before; the deleted hedge accounts for the
difference); ledger 86 rows, not_found=0.

### Chapter 1 (`01-what-agent-365-is.md`) — substantive

Eleven of this chapter's 72 cited pages moved, and five changed what the chapter tells a reader.

- `a365-registry` (2026-11-06 -> 2026-12-10) — Microsoft replaced the page's entire risk model, and
  five statements the chapter made are no longer on it, each grep-verified to zero hits: the
  **Agents at risk** card listing the three agents with the highest aggregated risk counts; the
  **Risk details** pane grouped into expandable severity sections; the same pane grouped by agent
  instance; deep links from each platform name to its portal; the Purview requirement for IRM
  Analyst or IRM Investigator; and the "up to an hour behind the security portals" window. The 1.1
  Security row now states what the page says today: an **Agents At risk** count of agents at any
  risk level, Dynamic agent risk (Preview) combining those signals with exposure and blast radius
  into one overall level of low, medium or high, investigation continuing in the source portal under
  its own permissions, and the page naming no role for risk access. Ledger: L477 requoted and
  reworded to the new counting basis; L478 deleted with its claim; L312, L497 and L498 rewritten;
  L499 and L500 requoted to the source-portal statements; L64 reworded from "risk signals" to "agent
  risk"; L302 requoted. The IRM roles were deliberately not carried anywhere else.
- `foundry-a365-integration` (2026-08-26 -> 2026-12-10) — the date move alone falsified an argument
  in section 1.1: the chapter justified following the overview's four pillars over an "older"
  Foundry page listing five, but that page is now seven days newer than the overview (2026-12-03).
  The sentence was rewritten without the age argument and rests instead on the Foundry page's own
  pointer to the overview. Ledger L296 reworded, new row L610. The ledger could not have caught
  this: the quote still matched.
- `entra-idp-agents` (2026-06-17 -> 2026-12-09) — republished and retitled "ID Protection for
  agents" -> "Risky agents (preview)". The licensing requirement has landed: the "starting soon"
  sentence is gone and the page states the requirement in force, as two options. The 1.1 Security
  row now needs Microsoft 365 E7, or an Agent 365 license paired with at least Entra ID P2 or
  Microsoft 365 E5; its status cell records that the 2026-12-09 page supersedes the earlier "Entra
  ID P2 during preview" on `entra-manage-agents` (2026-11-06), with both dates given. Ledger L361
  rewritten and requoted; source title corrected.
- `a365-otel-distro` (2026-11-10 -> 2026-12-08) — the migration note hardened from advice into an
  instruction plus a new fact: Agent 365 SDK 3.0 no longer publishes the Observability SDK packages,
  so an existing integration breaks on upgrade rather than merely being discouraged. The T1.4 action
  changed from "Use the Distro for new work" to migrating existing integrations as well. Ledger L602
  rewritten, new row L609. Status stays "No label".
- `m365-res-agents` (2026-11-25 -> 2026-12-04) — one table row moved: Public Preview availability
  for Sales Development Agent, Service Agent and Copilot Studio is now 2026-12-07, and 2026-12-03 no
  longer appears on the page. Corrected in the Frontier section and the T1.4 Microsoft Perception
  row; ledger L481 requoted. Autopilot stays 2026-11-30.
- Date-only, every claim re-verified: `a365-overview` (-> 2026-12-03; "the observability platform
  for AI" is still verbatim, so the chapter's short quotation stands, L1 requoted);
  `a365-agent-management` (-> 2026-12-04, two verb-form copy edits only, L70 and L141 requoted);
  `entra-agentid-whats-new` (-> 2026-12-06); `defender-ai-inventory` (-> 2026-12-01, "No label"
  kept, as the page carries no preview wording and `def-posture`'s new Preview label belongs to a
  different feature); `copilot-credits-billing` (-> 2026-12-10); `fdy-autopilot` (-> 2026-12-07).
- Front-matter feature renamed to match the page: "Agent registry (risk signals, Agents at risk tile
  and card, …)" -> "Agent registry (dynamic agent risk, Agents At risk count, …)".
- `accessed` moved to 2026-12-10 on the eleven re-read sources only. `last_verified` 2026-12-04 ->
  2026-12-10.

After the pass: 0 errors, 1 warning (word count, below); ledger 542 rows, not_found=0, webfetch 19
unchanged.

### Chapter 5 (`05-acceptance-test-method.md`) — substantive

Two of 58 cited sources changed. `pv-dlp-copilot` moved its date only; `a365-registry` replaced its
risk model and withdrew the source for a propagation window the chapter printed as a test parameter.

- `a365-registry` (2026-11-06 -> 2026-12-10) — **the substantive correction.** The T5.3
  propagation-window row told readers that registry risk counts run up to an hour behind the
  security portals. That window is no longer on the page; a grep over the refreshed body returns
  zero hits. The row now reads "Registry agent risk catching up with the security portals |
  (unclear): no window documented" and its status cell moves from "No label" to "Dynamic agent risk
  Preview". The row was kept rather than deleted so that a reader working from the earlier draft is
  told the window is unknown rather than quietly losing a test parameter. No figure was inferred to
  replace the hour.
- `a365-registry` — the P5.3 prerequisite read "E7 or Agent 365 in the tenant for risk signals" and
  now reads "for agent risk", matching the page's renamed prerequisite section. The license
  requirement itself is unchanged. The registry keeps its "No label" status: the preview label the
  page added belongs to Dynamic agent risk, not to the inventory or its CSV export.
- `pv-dlp-copilot` (2026-11-09 -> 2026-12-09) — every claim survived re-reading, including the
  four-hour DLP propagation window, the Custom-template-only constraint and the external-email
  block.
- Ledger `ch05.json` — L2 and L111 were the two NOT_FOUND rows. L2's quote was replaced and its
  claim reworded from "risk signals" to "agent risk"; L111's claim was rewritten from the withdrawn
  one-hour lag to what the page now supports, with a replacement quote. L379 added for the new
  status cell. No row removed; all seven `verified_by: webfetch` rows untouched.
- `accessed` moved to 2026-12-10 on both re-read sources. `last_verified` 2026-12-03 -> 2026-12-10.

After the pass: 0 errors, 0 warnings, 4599 words (4597 before); ledger 362 rows, not_found=0.

### Chapter 25 (`25-two-door-mcp-test.md`) — dates and quotes only

Of this chapter's 66 cited sources only `a365-cli-setup` changed (2026-10-01 -> 2026-12-08), and
every claim drawn from it survived re-reading, so no sentence changed meaning and `dateModified`
does not move.

- `a365-cli-setup` — front-matter `source_date` corrected on the source entry and on the feature
  *Agent 365 CLI per-server MCP permissions (one app ID per server)*; footnote updated; `accessed`
  2026-12-03 -> 2026-12-10. The 25.3 Scopes status tag now reads "(No label; Learn, 2026-12-08)";
  the No-label status was re-verified against the refreshed body, which still carries no preview or
  GA banner, so only the date moved.
- Ledger `ch25.json` — L92's claim text carried the old status date, now 2026-12-08. Both quotes
  (L92, L260) still appear character for character, so no quote was replaced and no row removed.
- Deliberately not added: the page's new `--remove-legacy-scopes` option and its hazard that agents
  still on the V1 SDK lose tool access if legacy scopes are removed early. The ruling makes this
  conditional on the chapter discussing migration of an existing blueprint to per-server scopes,
  which 25.3 does not. Recorded for the author to decide.
- `last_verified` 2026-12-04 -> 2026-12-10.

After the pass: 0 errors, 0 warnings, 5199 words (unchanged); ledger 283 rows, not_found=0.

### Section 26.2 (`26-2-copilot-studio-protection-retirement.md`) — dates and quotes only

Two of this chapter's 21 cited pages changed; neither change touches a claim the chapter makes.

- `defender-ai-inventory` (2026-11-03 -> 2026-12-01) — page title unchanged, so the footnote text
  stands; the feature keeps "No label", which the page still carries no preview wording against. The
  only claim the chapter cites it for, the advanced hunting path **Investigation & response** >
  **Hunting** > **Advanced hunting**, is unchanged.
- `defender-ai-inventory` — ledger row L72 (ledger only): the inventory filter list was rewritten.
  **Publish status** is now **Status**, **Risk level** is now **Dynamic agent risk**, **Risk
  indicators** is no longer a filter, and **Runtime level**, **Exposure level** and **Blast radius
  level** were added. The row was restated and requoted. No chapter sentence named the old filters.
- `entra-agentid-whats-new` (2026-10-23 -> 2026-12-06) — front-matter `source_date`, the feature
  `source_date`, the footnote date and the printed date in the P26.4 status row all corrected. The
  page only grew; the general availability statement is unchanged and its quote still matches.
  Ledger L189's claim text cites the page's last-updated date, so that date was corrected.
- `accessed` on both re-read sources moved 2026-12-03 -> 2026-12-10 in the cross-page gate below.
- `last_verified` 2026-12-03 -> 2026-12-10.

After the pass: 0 errors, 0 warnings, 2398 words (unchanged); ledger 220 rows, not_found=0.

### Section 46.2 (`46-2-deadline-register.md`) — substantive

Only two of this chapter's 39 cited sources changed, and between them they produced the one
correction this re-verification was designed to catch. The chapter checker reported a single error,
against `mda-whats-new`, and that error was the least important thing wrong with the page.

- `mda-migrate` — **the retirement date the register printed was wrong.** The page now retires DLP
  file policies on two dates, not one: SharePoint and OneDrive on 2027-01-06, non-Microsoft
  workloads on 2027-04-30. Its `ms_date` is still 2026-08-28, so nothing in the front matter needed
  correcting and nothing flagged it; the four failed ledger quotes were the only signal. The single
  register row was split in two: the 2027-01-06 row is now scoped to SharePoint and OneDrive, and a
  new 2027-04-30 row covers non-Microsoft workloads, with re-check 2027-04-23. Both cite
  `mda-migrate`. The corroborating page `protect-office-365` carries the same two-date box, also
  without moving its date, which is what makes the split Microsoft's position rather than a slip.
- `mda-migrate` — the register claimed the migration tool might skip "Box, Dropbox, Google Workspace
  and Salesforce" policies and tagged Purview's support for them "Preview". Every part of that is
  gone from the page; "Salesforce" no longer appears at all. The tool's documented scope is now
  Microsoft workloads only, DLP file policy and auto-labeling migration for SharePoint and OneDrive,
  and the row says so plainly.
- `mda-migrate` — the hedge "if the tool skips them (the page conflicts)" recorded a self-
  contradiction the page no longer has, so it was removed rather than re-dated. The "Preview" status
  was **not** carried forward: the page now gives no status for Purview coverage of non-Microsoft
  connected apps, so the new row records that as "(unclear)" and says what is unknown.
- `mda-whats-new` (2026-12-03 -> 2026-12-07) — the sentence the chapter cites is unchanged and its
  quote still matches, but it sits in a **June 2026** entry; the page moved only because December
  2026 entries were added above it. It is a historical announcement and does not mention the
  non-Microsoft date, so it is no longer cited as support for the deadline itself. The row's source
  status now reads "Verified on Learn; announced in the June 2026 release notes (2026-12-07)", with
  the schedule resting on `mda-migrate`. No "sources disagree" note was opened: an announcement and a
  current schedule are not in conflict.
- Ledger `ch46-2.json` — 237 rows to 238. L30's single-date claim and quote were replaced by the
  two-date statement, with L246 and L247 added to carry the two dates separately. L178 was rewritten
  to the tool's current scope and L248 added for the auto-labeling arm. L179 and L180 were removed
  with the claims they backed; both sentences are gone from the page and no replacement quote
  exists. L32 was re-scoped to the June 2026 entry. L238 kept its quote, which still matches, but
  lost the comparison clause "unlike the non-Microsoft app support, tagged '(preview)'", which had
  quietly become false — the checker could never have caught that one.
- `accessed` moved to 2026-12-10 on the two re-read sources. `last_verified` 2026-12-04 ->
  2026-12-10.

After the pass: 0 errors, 1 warning (word count, below); ledger 238 rows, not_found=0.

### Appendix B (`appendix-b-status.md`) — substantive

Fifteen of this appendix's cited pages moved their last-updated date and three more changed without
moving it. Two statuses flip, four claims are rewritten, one claim is deleted outright, three source
titles change and two new source conflicts are recorded.

- `def-posture` (2026-10-26 -> 2026-12-10) — retitled, feature renamed, now declares itself preview.
  Source title and footnote retitled. The B.3 row "Defender agent posture … No label (2026-10-26)"
  becomes "Dynamic agent risk in Defender: exposure, blast radius and runtime risk in one level |
  Preview (2026-12-10)". Ledger LB-190 carried the old likelihood-of-compromise and potential-impact
  model; that framing is gone, so the claim was rewritten to the three-dimension model and requoted.
- `def-posture` — conflict C16 is resolved, not deleted: the XDR What's new entry and the renamed
  risk page now both say Preview, so the row records the agreement and the date it was reached.
- `def-posture` — the appendix double-counted this one feature: a "Defender agent posture" entry on
  the Learn page and a second "Dynamic agent risk" entry sourced to the Ignite Tech Community blog
  (2026-12-02). Merged into one entry, "Dynamic agent risk in Microsoft Defender", status Preview,
  cited to Learn at 2026-12-10. Citing Learn rather than an announcement blog is an evidence
  upgrade; the feature count falls from 108 to 107.
- `a365-registry` (2026-11-06 -> 2026-12-10) — Microsoft replaced the whole risk model. The B.3 row
  becomes "Agent risk in the registry: Dynamic agent risk, an assessment rather than a count of
  signals | Preview (2026-12-10)". The Book of News and blog hedge is dropped: the Learn page now
  carries the preview label itself. Front-matter feature "Registry risk signals" renamed "Dynamic
  agent risk in the agent registry" and flipped to Preview. Ledger LA-120 requoted.
- `entra-idp-agents` (2026-06-17 -> 2026-12-09) — rewritten end to end and retitled "Risky agents
  (preview)". The licensing requirement has landed, so "Entra ID P2 during preview, Agent 365 soon"
  becomes "E7, or Agent 365 with at least Entra ID P2 or Microsoft 365 E5" in the B.3 Identity
  anchor row and in conflict C9 (ledger LA-179). The flat role triple was wrong in both directions:
  viewing the Risky agents report is open to eight roles, while confirming compromise, confirming
  safe and dismissing risk now need Security Administrator alone — the role cell is split into
  viewing and acting, with LA-187 carrying the viewing half and new row LA-341 the acting half.
- `entra-idp-agents` — the claim that all risk detections are offline is no longer true as written.
  LA-185 rewritten: ID Protection's own detections are calculated offline and apply to autonomous
  agent activity, while the overall level is assessed continuously.
- `entra-idp-agents` — **a claim was deleted, not corrected.** The page no longer states any
  retention period for agent risk detections; retention, retain and 90 days do not appear on it.
  LA-186 ("retained for up to 90 days") is removed from `appb.json` and `appb-a.json` with no
  replacement, because none exists. No appendix cell printed the figure.
- `a365-3p-observability` (2026-09-28 -> 2026-12-07) — **not listed in the pass brief and not ruled
  on by any delta file; found from the chapter checker and the ledger.** Retitled, and the word
  Frontier no longer appears on it. The B.3 row moves from "Frontier preview (2026-09-28;
  2026-11-05)" to "Preview (2026-12-07)", and LA-240 is requoted. New conflict **C35** records that
  the connected platforms page (2026-11-05) still calls the feature Frontier; the book follows the
  later page.
- `m365-res-agents` (2026-11-25 -> 2026-12-04) — public preview availability for Sales Development
  Agent, Service Agent and Copilot Studio is now **2026-12-07**, and 2026-12-03 no longer appears on
  the page. Corrected in the B.4 Frontier row, the Copilot Studio agent accounts row and conflict
  C25, with LA-290 and LB-252 requoted. Autopilot's 2026-11-30 is unchanged.
- `foundry-a365-data` (2026-09-29 -> 2026-12-10) — the network guidance reversed. LB-221 said hosted
  agents behind a firewall must allow `agent365.svc.cloud.microsoft` on TCP 443 or turn logging off;
  both halves are wrong now. New sessions use Microsoft-managed egress and need no exception, and
  the logging flag is explicitly not a network route control. Restated to the surviving case and
  requoted. No appendix sentence carried the old advice.
- `mda-o365` (protect-office-365, 2026-07-03) — **a silent edit: the page changed without moving its
  last-updated date, so neither checker flagged it.** The single blanket retirement of file policies
  is now two dates, 2027-01-06 and 2027-04-30. LB-240 re-scoped to the first and new row LB-276
  added for the second, both quoted from this page's own cache.
- `pv-dspm` (2026-05-01) — **a second silent edit, and one no delta file covers.** The DSPM
  inventory claim in LB-167 merged two surfaces the page now separates: AI observability inventories
  AI agents with activity in the last 30 days, while the Apps and agents dashboard explicitly
  excludes Agent 365. Claim restated and requoted. Ledger only.
- New conflict **C36**: two Learn pages of the same date, 2026-12-10, name the Foundry logging
  control differently — `agent365Config` on the integration page against `a365LoggingEnabled` and
  `a365Status` on the data collection page. Recorded as (unclear) rather than picking one. This
  added `foundry-a365-integration` as the appendix's 132nd cited source.
- Date-only, every claim re-verified: `a365-overview` (-> 2026-12-03); `a365-agent-management`
  (-> 2026-12-04); `defender-ai-inventory` (-> 2026-12-01, "No label" deliberately kept);
  `entra-agentid-whats-new` (-> 2026-12-06); `copilot-credits-billing` (-> 2026-12-10);
  `fdy-autopilot` (-> 2026-12-07); `fdy-mcp-auth` (-> 2026-12-05, all ten Agent 365 MCP server
  scopes still labeled Frontier); `mde-whatsnew` (-> 2026-12-04, the new entries touch no agent
  capability); `a365-otel-distro` (-> 2026-12-08, conflict C15 keeps its resolution).
- Five printed dates inside body cells were corrected with the pages they cite: the B.1 lead, the
  B.2 data collection and Foundry rows, and conflicts C22 and C30.
- `Compliance Administrator` added to the front-matter roles list, which the corrected Risky agents
  viewing roles introduced.
- `accessed` moved to 2026-12-10 on the sixteen sources re-read in this pass. `last_verified`
  2026-12-03 -> 2026-12-10.

After the pass: 0 errors (from 26), 1 warning (word count, below); ledgers `appb.json` 671 rows,
`appb-a.json` 340 rows and `appb-b.json` 276 rows, all not_found=0, with webfetch counts 29, 21 and
0 unchanged.

### Cross-page consistency gate

The seven chapters were corrected in parallel, one agent each, so a final pass re-established the
invariant set on 2026-12-04: every cited URL carries one source key and one date across all pages,
and every feature carries one status across all pages. Front matter was extracted and compared
mechanically rather than read by eye. Across the seven pages, 237 distinct cited URLs map to 237
distinct source keys, one to one, with no URL carrying two dates; 278 distinct feature names carry
343 feature rows, with no feature name carrying two statuses. Six residual inconsistencies were
found and five corrected here.

- **26.2 claimed an impossible access date.** `entra-agentid-whats-new` was recorded as last updated
  2026-12-06 but accessed 2026-12-03 — a date the chapter could not have learned by reading the page
  when it says it did. `accessed` corrected to 2026-12-10 on that source and on
  `defender-ai-inventory`, in front matter and in both footnote definitions, matching the other six
  chapters, which all moved `accessed` for re-read pages.
- **Appendix B printed two dates in one status tag.** The B.2 data collection cell read
  "(No label; Learn, 2026-12-04; 2026-10-20)". The cell cites two pages that happened to share
  2026-10-20 before this pass, and only one moved. The compact form carries one date for one
  feature, so the tag now reads "(No label; Learn, 2026-12-04)"; the residency page remains cited in
  the row's footnotes for the claim it supports.
- **One source key printed two different footnote forms.** `apim-ignite-blog` was written "no
  last-updated date" in Appendix B but "last updated 2026-11-17" in Chapter 25 and Section 46.2,
  although all three carry `source_date: 2026-11-17` in front matter and Appendix B's own conflict
  C28 prints 2026-11-17. Appendix B's footnote corrected to match. The checker cannot see this: it
  only compares a printed date it can find against front matter.
- **A second key printed a date the checker could not read.** `blog-g7` used the form "updated
  2026-10-01" in Section 46.2 and Appendix B rather than the house "last updated 2026-10-01" used in
  Chapter 1. Both corrected, which also restores the checker's ability to validate those two dates.
- **One feature cited a page that does not document its status.** "AIAgentsInfo advanced hunting
  table" is Deprecated in both chapters that carry it, but Chapter 1 sourced that status to the
  AgentsInfo schema page (2026-06-03), where the word "deprecated" does not appear, while Section
  46.2 sourced it to the transition page (2026-06-02), which states the deprecation outright.
  Chapter 1's feature entry now points at the transition page, which it already cites in prose. Both
  chapters tell the reader the same thing either way: the end date comes from the AgentsInfo page,
  which the book follows, and the transition page keeps the table for licensed tenants until they
  migrate.
- **Left standing, with reasons.** "ISOC in Microsoft Defender" is Preview everywhere, but the
  landing page sources that label to Defender's What's new (2026-11-16) while Section 46.2 and
  Appendix B source it to the ISOC overview page (2026-10-22), so the printed date differs between
  pages. Each chapter cites a page it genuinely footnotes and both pages support Preview, and the
  compact form is defined as a feature's status and *its page's* last-updated date. Rewriting the
  attribution to satisfy a uniformity check would weaken a citation rather than correct a fact, so
  this was left for the author.

Word-count warnings were left standing on three chapters: Chapter 1 at 4674 words against a
2800-4600 target, Section 46.2 at 2252 against 600-2200, and Appendix B at 5287 against 1800-5200.
All three sat within a few words of their ceiling before this pass, and the overruns are the
corrections themselves — a new deadline row that a deadline register cannot drop, a two-option
license, a split role model and two new conflict rows. Each was tightened as far as it could go
without dropping a corrected fact; cutting further would mean rewriting prose these passes do not
own, so the editorial decision is left to the author.

Both checkers finish clean over all seven chapters and all nine ledgers: 0 errors, and not_found=0
on 3,018 ledger rows.

Left for the author across the pass: the landing page's "This edition and what comes next" sentence
and Section 46.2's lead still read "last verified 2026-12-03 or 2026-12-04"; each describes pages no
single chapter owns, and `last_verified` carries the 2026-12-10 re-check. The "How this chapter was
made" sections and Evidence status notes were not touched, as instructed, and remain true of how the
chapters were made. Section 46.2 also does not yet name Compliance Data Administrator, the second
Purview role the migration page now accepts, because the register names the roles the migration tool
itself requires. Appendix B's conflict C35 rests on a connected platforms page last fetched
2026-12-03, whose date has not moved.

## 2026-12-10 — Wave 1 drafting and cross-page review

Nine implementation and integration pages were drafted against sources read on 2026-12-10, one
agent per page, working in parallel. The guide now holds sixteen pages. Nothing here has been run
in a lab: every procedure is written to run, and every acceptance-test card carries *Lab status:
Not yet run*.

Pages added: Chapter 10 (`10-admin-roles-privileged-access.md`), Chapter 11
(`11-evidence-logging-audit-retention.md`), Chapter 12 (`12-tenant-enablement-billing.md`),
Chapter 13 (`13-device-network-azure-foundations.md`), Chapter 18 (`18-entra-agent-id-design.md`),
Chapter 19 (`19-permissions-consent-access-packages.md`), Chapter 21
(`21-conditional-access-kill-switches.md`), Chapter 24 (`24-tool-gateways.md`) and Appendix M
(`appendix-m-integration.md`).

### Lenses run over all sixteen pages

Both checkers, then four cross-page lenses applied mechanically rather than by eye: the source
apparatus (URL to key to date, and feature name to status to date), the six cross-chapter
constraints in Wave 1 `common.md` sections 2 and 4, the dates printed in body prose, and procedure
ownership.

| Measure | Count |
|---|---|
| Pages checked | 16 |
| Chapter-checker errors | 0 |
| Chapter-checker warnings | 9, all word count |
| Body words | 77,786 (51,766 in Wave 1) |
| Footnote citations | 821 (405 in Wave 1) |
| Distinct cited URLs | 434 |
| Distinct source keys | 434, one per URL |
| URLs carrying two dates | 0 |
| Source keys carrying two titles | 0 |
| Distinct feature names | 459, across 561 feature rows |
| Feature names carrying two statuses | 0 |
| Ledgers | 18, holding 4,349 rows, `not_found=0` |

For comparison, the 2026-12-04 gate over Wave 0 alone recorded 237 URLs against 237 keys and 278
feature names. Wave 0 alone still measures 237 against 237 after this pass: its source apparatus
was not touched.

### The invariant broke where parallel drafting always breaks it

Nine agents keyed the same Microsoft pages independently, so the sixteen pages together carried
541 source keys for 434 URLs. Chapter 12 keyed the Agent 365 overview `A365-OVERVIEW`, Appendix M
keyed it `a365-admin-overview`, and Chapter 1 had keyed it `a365-agent-management` a week earlier.
Eighty-five URLs carried two or three keys, and thirty-seven keys printed more than one title for
the same page, so a reader comparing two chapters' Sources lists would read two names for one
Microsoft page.

- **107 duplicate source keys retired.** Where a Wave 0 page already keyed a URL, the Wave 1 pages
  adopted that key, because Wave 0 is fixed. Where only Wave 1 pages were involved, the key used by
  more pages won. Each rename moved the front-matter `key`, every footnote marker in the body, the
  footnote definition and the matching rows in the page's claims ledger. No Wave 0 key changed.
- **Every repeated title resolved to one.** Where a Wave 0 page carried the key, its title stood;
  otherwise the cached page's own title was used. Appendix M had abbreviated most of its source
  titles ("Agent registry overview" for "Manage agent registry in Microsoft 365 admin center"), and
  carried the great majority of the corrections.
- **Chapter 12's twelve uppercase keys** (`UBB-SETUP`, `PP-ROUTING` and the rest) were lowercased to
  match the other fifteen pages.

### Dated facts

Every date printed in body prose was checked against the page cited on the same sentence: 248
inline "Learn, <date>" status stamps, every one matching a source the page carries at that exact
last-updated date. The 2026-12-15 Power Platform deadline, five days out, is printed by Chapter 12,
Section 46.2 and Appendix M, and all three agree, as do the 2027-01-15 deletion date and the
separate 2027-01-15 `AIGateway` SKU removal. The 2026-12-23, 2027-01-01 and 2027-03-31 deadlines
also agree wherever more than one page prints them.

### Chapters that now exist were still described as planned

Section 46.2 and Chapter 25 named Chapters 11, 12 and 24 as "(planned)" in ten places. Those were
true when Wave 0 was re-verified earlier the same day and false by the end of it. All ten now link
to the drafted page in the book's usual form. This is the only change made to a Wave 0 page in this
pass, and it changed no product statement.

### Procedure ownership

No page repeats a procedure another page owns: across the sixteen pages, 39 procedure cards and
every acceptance-test card are defined once. Appendix M defines no procedure card at all and points
to the chapter that holds each one, as its spec requires. Its own AT-M tests cover the connections
no chapter tests. The field label on Chapter 12's and Chapter 21's twelve procedure cards was
changed from "Owner:" to "Owner role (least privilege)", the name the other fourteen pages and the
Wave 1 rules use.

### Left for the author

- **Three features carry one status but two source dates**, because two Microsoft pages document
  each one and different chapters lean on different pages. "Dynamic agent risk" is Preview on both
  the Entra ID Protection concept page (2026-12-09), which Chapter 21 cites, and the Defender risk
  page (2026-12-10), which the landing page cites. "Agent identity blueprint instance modes" is
  Preview on the blueprint page (2026-11-06), which Chapter 18 cites, and on Agent ID's What's new
  (2026-12-06), which Appendix M cites. "ISOC in Microsoft Defender" was already recorded this way
  in the Wave 0 pass above. Each citation is correct for the page it sits on, so none was rewritten.
- **Chapter 12's procedure cards carry no Day label and no "Verified on" line**, both required by
  the Wave 1 rules. Chapter 12 and Chapter 21 also write their cards as prose rather than the table
  the other seven use. Supplying a Day label means deciding which deployment day each procedure
  belongs to, which is the author's call, so nothing was invented.
- **Nine word-count warnings stand.** Chapter 25 is the one page this pass pushed over its ceiling,
  from 5,199 words to 5,205 against a 5,200 limit. Its prose did not grow: the counter reads a URL
  path as words, and the three links that replaced "(planned)" added six. The other eight overruns
  predate this pass.
- **Twenty-three cited sources are not in the cache** (the MCP specification, two RFCs, the author's
  own article, and Tech Community and blog posts that render client-side), so no script can compare
  their dates. Their ledger rows are marked `verified_by: webfetch`.
- Wave 1 `common.md` section 1 points readers at `~/.bw-tools/agent365/guide/wave0/common.md`. That
  file is at `wave0/specs/common.md`. The rules file is not part of the book, so it was left alone.

## 2026-12-10 — Adjudication pass: two sourcing errors, and a word-count rule that was wrong

Five pages were still warning on word count after the Wave 1 review, and two chapters contradicted
each other on matters of fact. Rather than settle either by preference, seven read-only agents were
sent to judge the length question against each chapter's own spec and the two contradictions
against the cached Microsoft pages. Both contradictions turned out to be sourcing errors; the
length question turned out to be a defect in the checker, not in the chapters.

All sixteen pages now report **0 errors**. Ledger rows across the eighteen claims ledgers total
4,358 with `not_found=0`. The source-key map holds at **435 URLs to 435 keys, one to one**, with no
key carrying two titles.

### `BlockedAgent` is not evidence of a registry block (Chapter 5, corrected)

Chapter 5's table T5.1 named the Purview audit operation `BlockedAgent` as the evidence store for a
registry agent block, in the CO7 *Respond* row. Chapters 10 and 11 said the opposite. Chapter 5 was
wrong, and one cached page (`ms_date` 2026-11-03) settles it three ways: the heading above the table
carrying that operation reads **Microsoft 365 Admin Center Agent Management activities**; the
scoping sentence beneath it refers the reader to *Manage Microsoft 365 Copilot agents in the
Microsoft 365 admin center*; and the same page carries a separate, earlier table of Agent 365
activities holding only `AIInvokeAgent`, `AIExecuteTool`, `AIInferenceCall` and `AIGuardrail`.
Microsoft draws the distinction itself. No cached page — including Agent 365's own block page and
the dedicated Purview page for Agent 365 — maps a registry Block to an audit operation name.

The error appeared **twice** in Chapter 5: in T5.1 and again in the evidence-record section, where
it sat beside a correct reference to `AIExecuteTool`. Both are fixed, and the upstream source in the
research corpus (`correlation-map.md`, the Agent 365 registry row) is corrected so it cannot
propagate into a later chapter.

**What this costs CO7, stated plainly.** Removing the operation leaves `AgentsInfo`
`LifecycleStatus` as the only named evidence. That column is real and documented — the schema page
(2026-06-03) gives its values as `Active`, `Blocked`, `Uninstalled`, `Deleted` — but **no page states
that the admin-center Block action sets it**, and the Defender local-agent page gives the same
column a different meaning. So CO7 retains one candidate column whose trigger is undocumented, which
is not the same as evidence. The cell now says so. AT-10.1 is what would establish it.

### The custom security attribute citation pointed at the wrong page (Chapters 10 and 21)

Both chapters attributed "a definition can be deactivated, and no deletion is documented" to the
custom security attributes *overview* page (2024-10-28). That page does not say it; its only mention
of deactivation is a schema row. The page that states it is the *add* page (2025-05-30), which says
it twice and also settles attribute sets: they cannot be renamed or deleted. Both chapters now cite
the page that carries the claim, under one shared key.

**A claim that may have been backwards has been removed.** Chapter 10 had acquired the sentence
"Retarget Chapter 21 policies first, since one pointing at a deactivated attribute matches nothing
and reports no error." Nothing documents that; the Conditional Access targeting page (2026-07-31) is
silent on it. The *add* page cuts the other way — "Custom security attribute assignments for the
deactivated custom security attribute definition are not automatically removed" — so values survive
deactivation and a policy filtering on them is not obviously left matching nothing. The documented
fact is now stated and cited; the behavioural claim is gone.

An earlier report held that Chapter 21 stated a rollback as "remove values, then definitions, then
the set". **It does not, and never did** — that string is nowhere in the guide. Chapter 21 needed no
correction of substance.

### The word-count bands were wrong, and the error was structural

Four reviewers reached the same diagnosis independently, so it was measured rather than argued.
**Across 30 compliant procedure cards on six pages, a card costs a mean of 302 words** (range
247–457). The chapter specs budget between **57 words** per card (Chapter 21: 400 words for seven
cards) and **194** (Chapter 12). The specs and `common.md` were written against one another and never
reconciled: `common.md` section 6 mandates nine fields per card, and no spec's section table priced
them.

Any band derived from a spec's section sum is therefore short by about
`(302 − spec_words_per_card) × number_of_cards` — 1,300 words on Chapter 12 and 1,560 on Chapter 21,
which is the whole of each overrun in both cases. On both pages the reviser stopped short of the
band rather than delete a procedure step, a test leg or a mandated field. That was the correct call,
and it is why the band moved instead.

Bands corrected, with the reasoning recorded in `check_chapter.py`: `admin-roles-privileged-access`
3,600–5,500; `evidence-logging-audit-retention` 4,800–8,500; `tenant-enablement-billing` 2,800–5,500;
`conditional-access-kill-switches` 4,600–5,900; `tool-gateways` 4,400–5,900;
`acceptance-test-method` ceiling 4,800; `two-door-mcp-test` ceiling 5,400.

Two of those deserve naming. `tool-gateways` had a ceiling of 4,700 that was **exactly** the sum of
its spec's eleven body sections — a budget allocating nothing at all for six procedure cards and five
test cards that `common.md` separately requires. And `two-door-mcp-test` went over by six words when
three `(planned)` references became links, because the counter treats URL path segments as words.

The rule now written into the checker: **a band marks a page worth a human's attention, so a band
every compliant page trips is noise, and noise is how a real overrun gets waved through.** Derive a
band from the spec's prose sections plus 302 words per mandated card — never from what a page
currently weighs, which would make the band unfalsifiable.

### Content restored that the drafts had lost

- **Chapter 12** gained table T12.3, propagation windows, which the spec mandates as nine rows with
  `change | window | page and ms_date` and the draft had rendered as a prose paragraph carrying
  about five of the nine. Also restored: the AT-12.1 line stating it is a readiness test and not a
  containment test; the paired half of the Agent P3 credit claim, which had only its `503
  sourceUnavailable` side; and the real ledger figure in *How this chapter was made*.
- **Chapter 12** also gained the **Day label** and **Verified on** fields, which it alone among the
  Wave 1 pages carried on none of its five procedure cards, and its cards were converted from prose
  paragraphs to the table form the other fifteen pages use.
- **Chapter 11** gained the period-in-operation-name rule its spec requires, and its six procedure
  cards were relabelled to the nine mandated field names — a cross-page gate had normalised Chapters
  12 and 21 but missed this page's shorter variants, including a `Day, status` cell collapsing two
  separate required fields.
- **Chapter 21** now names `Attribute Definition Administrator` in the body. It had appeared only in
  the front-matter role list, although the spec requires section 21.3 to name both attribute roles.

### Three word-count warnings are left standing, deliberately

`what-agent-365-is` (4,674 against 4,600), `deadline-register` (2,266 against 2,200) and
`status` (5,287 against 5,200). These are 1.6 to 3.0 percent over, they predate this work, and their
reasons are in the Wave 0 section above. They are marginal editorial calls rather than an accounting
error, so they stay visible rather than being absorbed into a wider band.

### Open for the author

- **Chapter 5's CO7 row has no documented evidence path.** Either accept that it cannot be signed off
  on documented evidence and let AT-10.1 establish what a Block actually writes, or mark CO7's
  evidence `(unclear)` outright. The cell currently names `LifecycleStatus` with the caveat that no
  page documents a registry block setting it.
- **Gap B32 and question Q17 do not quite cover this case.** Chapters 5, 10, 11 and 24 all point a
  reader at `B32, Q17` for the missing audit mapping, but B32 enumerates *tools* approve and block —
  a different control, CO4 — and neither names the agent registry Block. Adding it to both would
  close the pointer.
- **`correlation-map.md` section 3.8** still lists the four runtime operations and the seven admin
  operations in one cell with no admin-center scoping note. The row is accurate, since the page does
  carry both tables, but it is the last place a reader could re-make the conflation this pass exists
  to prevent.
- **Chapter 12's P12.3** was renumbered from the spec's 1–6 / 7–9 split to 1 / 2–4, keeping one card
  ID and saying "continuing P12.3" in 12.4. Revert or endorse.
- **None of this is in version control.** `docs/agent365-guide/` is untracked. A snapshot of the
  post-review state is at `~/.bw-tools/agent365/guide/snapshots/post-review-2026-12-10`, but a
  snapshot is not history, and two pre-pass backups were already lost when a revision overwrote them.
