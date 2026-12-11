# Research brief: Microsoft Agent 365 end to end

- **Article:** Microsoft Agent 365 end to end: discovering local agents and shadow AI with Defender, enforcing tool-use policies, and managing agent identities across Microsoft services
- **Audience:** security and identity architects who will implement it
- **As of:** 2026-12-02. Microsoft Ignite 2026 ran 17–20 Nov 2026.

## About this brief

**Inputs, and what is missing.** The brief was assembled from the section files in this folder, but only `brief-4-timeline-gaps-sources.md` was on disk. It covers the timeline, gaps, practitioner gotchas and sources, and it is complete: 764 lines ending in its link definitions. `brief-1-summary-status.md`, `brief-2-registry-identity-tools.md` and `brief-3-defender-purview-shadowai.md` were never written because their section writers failed. Section 4's writer was also reported as failed, but its file is intact. **Every fact below comes from section 4.** Sections 1 to 5 of this brief were rebuilt from its timeline, conflict tables, limitations, practitioner notes and source list. Where an implementer needs detail that only the missing files would have supplied, the text says **Gap (no section file)** and doesn't fill it in. 6.5 lists these gaps.

**One correction made during assembly.** Section 4 cites the Microsoft Licensing FAQ as [X21], but its own source list gives the FAQ as [X17] and uses [X21] for Ignite sessions. This brief cites [X17].

**Status words** are Microsoft's: *GA*, *public preview*, *Frontier preview* (an opt-in program; the same Learn pages also call these "public preview"), *private* or *limited preview*, *rolling out* and *announced* (a future date). **Conflicting** means Microsoft sources disagree.

**Source IDs** in square brackets resolve to section 8 and are clickable: `L` Microsoft Learn; `N` Microsoft news, blogs and roadmap; `T` Microsoft Tech Community; `G` Microsoft GitHub; `C` MVP and community (third-party); `V` vendor, partner or consultancy content (third-party with a commercial interest); `X` referenced but not read.

**Flags:** **3P** marks a third-party claim. **single-source** means only one source was found. **unverified** means the claim wasn't confirmed on a Microsoft page during the research. Microsoft items with no flag were confirmed on the cited page. Quotes are at most about 25 words; everything else is paraphrased.

**Seen dates:** Sources marked "re-read" in section 8 were opened on 2026-12-02. "Research" sources come from the earlier research pass and weren't re-opened; that pass's date isn't recorded. "Not read" sources were only located or linked.

---

## 1. Executive summary

1. **What it is, and the price (GA since 2026-05-01).** Agent 365 costs $15 per user per month standalone. Microsoft 365 E7 ($99) bundles Microsoft 365 E5, Microsoft 365 Copilot, Entra Suite and Agent 365 [T7]. Licensing is per user: one qualifying user licence switches Agent 365 on, and Microsoft says it "works best" with E5 [L25]. To view every agent in the registry you need only a role such as AI Reader, not a licence [L23]. Since 11 Nov, Learn has called the product "the observability platform for AI", built on four pillars. Other Learn pages still say "control plane" [L25] [L20] [L22] [L23].
2. **How the pieces fit.** Agent 365 holds the registry, the lifecycle actions and governance (rules, templates and tools management) in the Microsoft 365 admin center [T8]. Since the registry convergence, Entra keeps identity, Conditional Access and governance for agents [L23]. Defender, Entra and Intune feed discovered local agents into the registry [N4], and Defender's `AgentsInfo` table is backed by the registry [L16]. Global Secure Access (GSA) adds network controls and Purview adds data controls [T8]. Sentinel appears only as a planned path for partner risk signals and as an export target (3.9).
3. **Discovery is GA; most enforcement is still preview.** Defender for Endpoint's local-agent discovery has been GA on Windows and macOS since 28 Oct, in the commercial cloud only. The 12–13 Nov support matrix lists 66 Windows and 59 macOS entries [T13] [L1] [L2]. The Shadow AI and Local Agents pages are in Frontier preview. The Shadow AI page can block only OpenClaw. On the Local Agents page (as of 23 Oct), Claude Code, Codex, Cursor, GitHub Copilot CLI and others are detect-only [L5] [L6].
4. **Runtime protection: announced as GA, documented as preview.** At Ignite, Microsoft announced Defender runtime protection for local agents on Windows as GA [N1] [T1] [T4]. On 20 Nov, Learn still labelled it "(Preview)" and listed known issues, including Claude Code continuing after a Block verdict [L3] [L2]. Codex CLI isn't in the runtime tables [L2]. Pilot in Audit mode, and prove that blocking works by testing it.
5. **Tool-use governance is GA per server, not yet per tool.** Tenant-wide allow or block of plugins, skills, connectors and MCP servers is GA [T10] [T1]. Per-tool control is "rolling out to tenants" for only some MCP server types. Plugin blocks and MCP blocks are separate, and a block doesn't disable the underlying API outside the governed path [L7]. Gateways, BYO MCP and the GSA MCP firewall are in preview, and the firewall sees only remote Streamable HTTP and SSE servers [L9] [L10] [L11].
6. **Identity is automatic for Copilot Studio and partial elsewhere.** Every new Copilot Studio agent has received an Entra Agent ID since May 2026, with no opt-out [L21]. Conditional Access for agents is GA for delegated-access agents and in preview for agents that use their own access [T8]. Learn documents gaps where it doesn't apply, such as API-key access and blueprint token requests [L13]. Entra's blog calls automated lifecycle management GA, but Learn labels the default policy preview: notify at 60 days, disable at 90, delete at 455 [T3] [L14]. Agent IDs for discovered local agents and for agents on connected platforms are in preview or still rolling out [N1] [T1].
7. **Data protection.** Purview's DLM, Communication Compliance, eDiscovery, DSPM AI observability, Insider Risk Management and DLP for agents were GA at launch [T8]. Sources disagree on Purview DLP for local agents: in preview now [T1], or public preview in January 2027 [T5] [N5]. Defender's prompt evidence for local agents is sent to the cloud unredacted, and an upcoming platform release turns it on by default [L3]. Agent 365 keeps observability data for 30 days and doesn't support Advanced Data Residency [L26].
8. **Licence floors are uneven.** Neighbouring views of the same detections need MDE Plan 2; E7 or Agent 365 plus MDE Plan 2; Microsoft 365 E5; or Microsoft 365 E3 [L1] [L5] [L6]. Since 1 July, security for Copilot Studio and Foundry agents has needed Agent 365 [L16]. Licensing for Intune software compliance and Purview DLP for local agents is unpublished [T2] [T5]. For agent user accounts it's only partly published: Copilot Studio agent accounts (Frontier) each use a "Microsoft 365 Frontier for AI Teammates" licence. The Licensing FAQ also sets prerequisites for Agent 365 itself: Microsoft 365 E5, or E3 with Defender Suite and Purview Suite [X17] (6.2).
9. **Dates to act on.** On 23 Dec 2026 the legacy Copilot Studio onboarding for Defender real-time protection retires. Recreate its Block rules before then, or those agents fall back to audit mode [L8]. December is also when Microsoft expects the action center (preview or private preview), external catalogs (private preview) and Agent IDs for connected-platform agents [T1] [N1]. January 2027 brings Purview DLP for local agents (preview) and Work IQ granular MCP policies (GA, per the roadmap) [T5] [N5].
10. **Gotchas that change designs.** Blocking one Node.js agent blocks all of them [L6]. Intune software compliance makes the whole device noncompliant [T2]. Connected platforms sync only on demand and may keep agents that were deleted at the source [L19]. The Microsoft 365 roadmap lags behind the blogs, so don't use it for status [N5].
11. **What this brief can't tell you.** Three of the four section files are missing. The runbook therefore lacks portal click-paths for the registry and Purview, blueprint-creation commands, Sentinel setup and most admin role names (6.5).

---

## 2. Status matrix

One row per capability. **Seen:** `3 Dec` means the cited Microsoft pages were fetched again and checked in the adversarial status check (pages fetched 2026-12-03, 01:45 to 02:30 US Pacific); `2 Dec` means re-read on 2026-12-02 only; `R` means research pass only; `NR` means not read. **Tags:** "(verified 2026-12-03, URL)" means the status wording was confirmed on that page; "corrected" marks a fix made in that check, with the old claim in the caveats; "unverified" means no Microsoft page confirmed it. Learn pages carry three dates: the page date, a build date and a visible "Last updated" date. Where the visible date differs from the build date, both are given. Conflict numbers refer to the table in 6.1, which this check didn't edit.

### 2.1 Agent 365 platform, registry and analytics

| # | Capability | Status (Microsoft's words) | Evidence (page date) | Seen | Caveats and conflicts |
|---|---|---|---|---|---|
| S1 | Agent 365 ($15 per user per month standalone) and Microsoft 365 E7 ($99 per user per month; bundles Microsoft 365 E5, Microsoft 365 Copilot, Entra Suite and Agent 365; sold with and without Teams) | GA 2026-05-01 (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295>) | [T7] 1 May; roadmap 558448 "Launched", GA May 2026 (created 24 Mar, modified 28 Aug) [N5]; Security blog GA post of 1 May, "Now generally available for commercial customers" [X18] (read 3 Dec); FAQ list prices $99 and $15 [X17] (undated, read 3 Dec) | 3 Dec | **Corrected** (was "about 9 Mar, inferred from linked URLs"): announced 2026-03-09 on the Official Microsoft Blog, which gave both GA dates as 1 May (verified 2026-12-03, <https://blogs.microsoft.com/blog/2026/03/09/introducing-the-first-frontier-suite-built-on-intelligence-trust/>). That post adds that E7 includes "advanced Defender, Intune and Purview security capabilities". "ME7" is defined in the Licensing FAQ as "Microsoft 365 E7 (ME7)" [X17]; [T11] uses it undefined. Agent 365 isn't included in Microsoft 365 E3 or E5 [X17] |
| S2 | Registry, map and overview; lifecycle actions (install, publish, block, unblock, delete, reassign owner); availability scoping; admin review and publishing; standard management rules; policy templates; registry risk flags | GA (no preview tag at launch; the post calls them "GA capabilities") (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/what%E2%80%99s-new-in-agent-365-may-2026/4516340>) | [T8] 1 May, v4.0 8 Jun | 3 Dec | Licensing differs by item: the registry and admin governance actions are core capabilities, while Agent Map, policy templates and rule-based automation are premium [L20]. The Agent Map page requires an E7 (Agent 365) licence and the Global Administrator or AI Administrator role (15 Oct, updated 31 Oct, <https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map>) |
| S3 | Agent Management Rules (custom rules) and registry "AI mode" | Public preview (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365---september-2026/4560803>); no later status found | [T10] 30 Sep | 3 Dec | The May launch had standard rules only, with no preview tag [T8]. Learn's agent settings page documents custom rules with no preview label [L74] (visible date 23 Oct). Rule-based automation is premium [L20] |
| S4 | Agent Map use-case classification | Preview (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>, <https://news.microsoft.com/events/ignite/2026/book-of-news/>) | [T1] 17 Nov, v7.0 2 Dec; [N1] "The capability is in preview" | 3 Dec | The Agent Map Learn page (15 Oct, updated 31 Oct) predates it and documents only "Single Agent Map (preview)" |
| S5 | Entra Agent Registry converged into the Agent 365 registry | Documented; no status label (verified 2026-12-03, <https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence>) | [L23] 5 Apr, updated 17 Nov | 3 Dec | Entra keeps identity, CA and governance; registration APIs still supported; blueprints created earlier may not appear until registered. Entra's Agent ID what's-new page repeats the convergence [X15] |
| S6 | Connected platforms, formerly registry sync | **Conflicting:** "now generally available", syncing "on a daily or weekly cadence" [T6] vs "(preview)" on [L16] (1 Jul) and [X6] (30 Sep, updated 2 Oct, read 3 Dec); the Connected platforms page itself carries no preview label [L19] (conflict verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365-%E2%80%93-july-2026/4543654>, <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms>) | [T6] 4 Aug, v3.0 6 Aug; [L19] 5 Nov, updated 6 Nov | 3 Dec | Platform lists differ. [T6] (Aug): Amazon Bedrock, Anthropic Claude, Databricks Genie, Google Cloud Gemini Enterprise Agent Platform, Salesforce Agentforce; Snowflake, Oracle OCI and UiPath "to follow soon". [L19] (6 Nov): Amazon Bedrock (Agents Classic and AgentCore), Google Vertex AI, Salesforce Agentforce, Databricks Genie, Anthropic Claude Managed Agents, plus Oracle Generative AI Agents and Snowflake Cortex (sync supported, observability "Coming soon"). A Security blog of 3 Nov (modified 1 Dec) still calls Snowflake "coming soon" <https://www.microsoft.com/en-us/security/blog/2026/11/03/microsoft-named-a-leader-in-the-2026-gartner-magic-quadrant-for-ai-agent-management-platforms/>. Learn: manual sync only, key-based credentials only, deletion reconciliation not guaranteed [L19]; roadmap 559615 still "In development" after its July GA date (re-pulled 3 Dec) [N5]; at launch AWS and Google Cloud came first (preview), with Salesforce Agentforce and Databricks Genie added on 20 May [T8]. Licensing conflict: core capability in the service description [L20], licensed ("Registry sync") in the FAQ [X17] (6.2). 6.1 #5 |
| S7 | Connected-platform observability collection | Frontier ("Third-party agent observability (Frontier)") (verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms>) | [L19] 5 Nov, updated 6 Nov | 3 Dec | Databricks Genie observability only through Frontier; Oracle and Snowflake "Coming soon"; the provider may bill data access or query charges (for example BigQuery or S3) |
| S8 | Guided connection wizard and secretless authentication for connected platforms | "Preview; capabilities vary by platform" (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>) | [T1] 17 Nov, v7.0 2 Dec | 3 Dec | Secretless authentication uses Entra workload identity federation [T1]; Learn still says every platform needs a key-based credential and federation isn't supported (6 Nov) [L19] |
| S9 | Partner risk signals in the registry (Cyera, Darktrace, Zenity) | No status label; opt-in under Agents > Settings (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365-%E2%80%93-july-2026/4543654>); no later status found | [T6] 4 Aug | 3 Dec | Separate from the Ignite plan to feed Check Point, Cyera, Darktrace and Zenity signals through Sentinel into Dynamic Agent Risk (S54) [N1] |
| S10 | Multi-tenant agent management (All tenants > Agents; GDAP or Entra Tenant Governance) | Public preview since August; "(Public Preview)" at Ignite (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>, <https://techcommunity.microsoft.com/blog/microsoft_365blog/multi-tenant-management-tenants-agents-and-ai-spend-in-one-place/4573372>) | [T6] 4 Aug; [T1] 17 Nov; [T9] 17 Nov | 3 Dec | Not in GCC [L20]. Entra's Ignite post lists "Multitenant management for Microsoft Agent 365 and Copilot (preview)" through Entra Tenant Governance [T3] |
| S11 | Multi-tenant desired-state configuration and cross-tenant AI cost management; tenant switching | Public preview; tenant switching GA (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoft_365blog/multi-tenant-management-tenants-agents-and-ai-spend-in-one-place/4573372>) | [T9] 17 Nov, v2.0 same day | 3 Dec | Re-read 3 Dec (was research only). Availability "may vary by eligibility, licensing, administrative roles, geography, and rollout status" [T9] |
| S12 | Agent 365 Dashboard | "Now generally available" (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365-%E2%80%93-july-2026/4543654>) | [T6] 4 Aug | 3 Dec | The Viva roadmap item for what is probably the same dashboard (567667, GA July) still shows "In development" (S14) |
| S13 | Usage and activity insights for Microsoft-built and Microsoft-platform agents without an Agent 365 licence | GA ("This licensing change is now GA") (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>, <https://news.microsoft.com/events/ignite/2026/book-of-news/>) | [N1] [T1] 17 Nov | 3 Dec | Viva Insights keeps its 50 Copilot licence minimum; Defender risk and security insights, the Agent Map in Defender advanced hunting, Purview and full third-party insights still need Agent 365 or E7 [N1]; the service description lists advanced 1P usage insights as core and all 3P usage insights as premium [L20] |
| S14 | Viva roadmap items 567667 (Viva Agent 365 Dashboard in Insights, GA July), 567893 (Viva manager dashboard, GA August), 575292 (Viva Agent 365 reporting for Microsoft-platform agents, GA October), 573169 (Viva expanded agent coverage in Agent Dashboard, preview and GA October) | Still "In development" after their GA months (verified 2026-12-03, <https://www.microsoft.com/en-us/microsoft-365/roadmap?searchterms=agent%20365>) | [N5] public feed pulled 2 Dec, re-pulled 3 Dec | 3 Dec | 573169 added on re-check. Don't use the roadmap as an Agent 365 status source (6.1 #24) |
| S15 | Business Analytics | Frontier preview; "Frontier public preview" in the service description (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/ai-finops-blog/introducing-microsoft-agent-365-business-analytics-turn-ai-investment-into-busin/4574149>, <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>) | [T11] [T1] [N1] 17 Nov; [L20] 18 Nov (visible date 21 Nov, build 25 Nov) | 3 Dec | Roadmap 577548: preview November, GA December 2026, "In development" [N5]; licence threshold differs by source (6.1 #9); not in GCC [L20] |
| S16 | Cost Management: Code and Copilot Managed Runtime; Cowork and Work IQ spend | "included with Microsoft cloud subscriptions"; no status label (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365---september-2026/4560803>) | [T10] 30 Sep; [T6] 4 Aug; [T11] 17 Nov | 3 Dec | Copilot Studio agents planned for October [T10]; cost views for Cowork in November, for agents and budget delegation in December [T11]; roadmap 577834 (Copilot Studio cost controls in the Microsoft 365 admin center, GA October) still "In development" [N5]; 1P cost features core, 3P cost features premium, none in GCC [L20] |
| S17 | Export Agent Activity (Learn name: "Agent activity sync"; continuous sync of OpenTelemetry traces to Azure Monitor Application Insights) | **Corrected:** preview. Learn page "Sync agent activity to Azure Monitor (preview)" says "This is a preview feature" and is marked prerelease documentation (corrected; verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor>). [T1] gives no status; [V3] (**3P**) says GA | [L73] 17 Nov (visible 17 Nov, build 18 Nov); [T1] 17 Nov; [V3] 19 Nov | 3 Dec | Was: "Conflicting, unverified". [T1]'s link still points to a review/PR branch, but the live page exists. Free for first-party agents; third-party agents need Agent 365 or E7; Azure Monitor ingestion and retention are billed to your subscription. Setup needs Global Administrator (Agents > Settings > Agent activity sync); up to 10 syncs |
| S18 | Action center for inactive and ownerless agents | Announced for December: "will be available in preview" [T1] vs "expected to enter private preview" [N1] (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>, <https://news.microsoft.com/events/ignite/2026/book-of-news/>) | [T1] 17 Nov, v7.0 2 Dec; [N1] 17 Nov, modified 19 Nov | 3 Dec | Not shipped by 3 Dec; no Learn page found. A Security blog of 3 Nov (modified 1 Dec) describes "The new Agent 365 Action Center" with no status <https://www.microsoft.com/en-us/security/blog/2026/11/03/microsoft-named-a-leader-in-the-2026-gartner-magic-quadrant-for-ai-agent-management-platforms/>. The service description's Cost Management rows mention a separate spend "action center" [L20]. 6.1 #8 |
| S19 | External catalog connections (GitHub, Unity Catalog, gateways) | Announced: "coming to private preview in December" (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>) | [T1] 17 Nov, v7.0 2 Dec | 3 Dec | **single-source** |
| S20 | Copilot Cowork with the Agent 365 plugin | Preview ("now in preview") (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>) | [T1] 17 Nov | 3 Dec | — |
| S21 | Graph "List packages" and "Get package details" (Package Management API) | v1.0 (moved from beta); read access for Global Reader and AI Reader; app-only access (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365-%E2%80%93-june-2026/4535107>, <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/package/copilotpackages-list>) | [T12] 8 Jul; [L67] 30 Oct (visible 11 Nov); [L66] 13 Nov (visible 18 Nov) | 3 Dec | Learn confirms what the research took from [G4]: "Access to the Package Management API requires a Microsoft Agent 365 license", and the national-cloud table shows the global service only (not US Gov L4, L5 or China). Publishing, approvals and templates are beta only. The registry Graph API isn't in GCC [L20] |
| S22 | Agent 365 SDK | GA (Build) (verified 2026-12-03, <https://www.microsoft.com/en-us/security/blog/2026/06/02/microsoft-build-2026-securing-code-agents-and-models-across-the-development-lifecycle/>) | [N4] 2 Jun (modified 1 Jul); Learn "Microsoft Agent 365 SDK and CLI" 19 Oct (visible 22 Oct) | 3 Dec | The link behind the GA sentence points to the Microsoft 365 Agents SDK overview. Learn's SDK page has no preview label and says the Agent 365 SDK "doesn't replace the Microsoft 365 Agents SDK" but builds on it <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/>. The Agent 365 CLI ships preview builds (1.1.165-preview for BYO MCP [L10]). Not in GCC [L20] |
| S23 | FedRAMP High | All controls reviewed by the independent assessor met; final authorization pending (stated "As of October 1, 2026") (verified 2026-12-03, <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>) | [L20] 18 Nov (visible 21 Nov, build 25 Nov) | 3 Dec | **single-source** |

### 2.2 Discovery and shadow AI

| # | Capability | Status (Microsoft's words) | Evidence (page date) | Seen | Caveats and conflicts |
|---|---|---|---|---|---|
| S24 | Defender for Endpoint discovery of local agents and MCP servers, Windows and macOS | GA 2026-10-28, restated at Ignite (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/now-generally-available-discover-local-ai-agents-with-microsoft-defender/4568216>, <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix>) | [T13] 28 Oct (byline 29 Oct); [T1]; [L1] 2 Nov, updated 3 Nov; [L2] "generally available ... except for the preview scenarios" | 3 Dec | Support matrix (12–13 Nov): 66 Windows entries (28 with MCP discovery) and 59 macOS entries; the 7 macOS VS Code extension rows are preview [L2]; commercial cloud only [L1]; counts differ across sources (6.1 #11); the Shadow AI page still links a "(Preview)" title (6.1 #23) |
| S25 | WSL discovery (Claude Code, Codex CLI, GitHub Copilot CLI) | Preview (heading "Windows Subsystem for Linux (preview)") (verified 2026-12-03, <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix>) | [L2] 12 Nov, updated 13 Nov | 3 Dec | No MCP discovery; doesn't mean native Linux support |
| S26 | Shadow AI page in the Microsoft 365 admin center | Frontier preview banner; the same page says "currently in public preview"; page title "(Preview)" (verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai>) | [L5] 25 Aug, updated 23 Oct | 3 Dec | Needs Frontier opt-in either way (6.1 #16). At launch, "Shadow AI detection and blocking (OpenClaw first)" was preview [T8]; shadow AI discovery in the registry was preview at Ignite [T1] |
| S27 | Local Agents page | Frontier preview, with the same dual wording; page title "(Preview)" (verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local>) | [L6] 4 Sep, updated 23 Oct | 3 Dec | Learn's path is All Agents > Local Agents (Frontier) [L6]. Since Ignite it sits under Agent 365 > All Agents > Registry, according to **3P** screenshots [C5] (unverified); Learn hasn't been updated |
| S28 | Local and shadow agent governance: block unsanctioned agents from the registry through Intune, Defender and GSA; MXC execution limits for approved agents | "now in preview" (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>, <https://news.microsoft.com/events/ignite/2026/book-of-news/>) | [T1] [N1] 17 Nov | 3 Dec | Intune local AI agent governance as a whole: preview [N1]. The Access-tab controls appear only in **3P** screenshots [C5] (unverified) |
| S29 | Defender security for Copilot Studio and Foundry agents (discovery, posture, threat detection, real-time protection, hunting) | Moved to Agent 365 licensing on 2026-07-01 (verified 2026-12-03, <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365>) | [L16] 2 Jun, updated 1 Jul | 3 Dec | At launch, Defender threat detection and blocking, Defender hunting and Defender agent posture management were preview [T8]. Later Learn pages carry no preview label: inventory and posture [L17] (3 Nov), posture risk (26 Oct), enablement [L18] (30 Oct, rebuilt 2 Dec). Real-time protection: GA only for Agent 365 Tooling Servers, preview for Foundry and Copilot Studio [L8] (S50). No explicit GA announcement found (unverified) |
| S30 | Defender posture assessment for Amazon Bedrock, Google Gemini, Google Vertex AI and Anthropic Claude agents, once those platforms are connected | "Now in preview" (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/ignite-2026-whats-new-in-microsoft-defender--sentinel/4569975>, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>) | [T4] [T1] 17 Nov | 3 Dec | Requires connected platforms (S6) |
| S31 | Defender shadow-agent sync | Available in both tiers but "Requires Microsoft 365 E5 or E7" (verified 2026-12-03, <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>) | [L20] 18 Nov (visible 21 Nov, build 25 Nov) | 3 Dec | Not in GCC. The Licensing FAQ lists "Discovery of AI on endpoints" and "Block unsanctioned local endpoint agents" as included with Microsoft cloud subscriptions [X17] |
| S32 | Intune Properties catalog category "Local AI Agent" | Preview: Intune's What's new lists it in service release 2605 (week of 8 Jun 2026) with "This feature is in preview" (corrected source; verified 2026-12-03, <https://learn.microsoft.com/en-us/intune/whats-new/>) | [L80] 30 Nov; [L79] 1 Jul (visible 12 Aug) documents the category with no label; [C1] **3P** saw "Local AI Agent (Preview)" in one tenant on 18 Nov | 3 Dec | Was sourced to [C1] only |

### 2.3 Blocking and containment (Intune, Windows, GSA)

| # | Capability | Status (Microsoft's words) | Evidence (page date) | Seen | Caveats and conflicts |
|---|---|---|---|---|---|
| S33 | Intune "Local AI Agent Baseline - OpenClaw (Preview)" | Preview (introduced May 2026) (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/IntuneCustomerSuccess/a-guide-to-governing-local-ai-agents-with-intune/4573284>) | [T2] 17 Nov; Intune What's new, service release 2605 (week of 8 Jun 2026) | 3 Dec | Adds two firewall rules and configures WSL (5.4) |
| S34 | Blocking from the Shadow AI page ("A365 - Block OpenClaw") | Part of the Frontier preview page (verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai>) | [L5] 25 Aug, updated 23 Oct | 3 Dec | OpenClaw only, on Intune-enrolled managed Windows devices only; OpenClaw Intune blocking "Requires Microsoft 365 E5 or E7" and isn't in GCC [L20] |
| S35 | Blocking from the Local Agents page (Gemini CLI and six VS Code extension agents) | Part of the Frontier preview page (verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local>) | [L6] 4 Sep, updated 23 Oct | 3 Dec | Claude Code shows "Not Available" (23 Oct), but a **3P** screenshot shows "Block agent" [C5] (unverified) (6.1 #17) |
| S36 | Intune software compliance policy for unsanctioned agents | "available in public preview" (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/IntuneCustomerSuccess/a-guide-to-governing-local-ai-agents-with-intune/4573284>, <https://techcommunity.microsoft.com/blog/microsoftintuneblog/what%E2%80%99s-new-in-microsoft-intune-at-microsoft-ignite/4570003>) | [T2] 17 Nov; [T14] 17 Nov, v4.0 18 Nov | 3 Dec | Still no Learn article, and no entry in Intune's What's new (30 Nov); not in one tenant on 18 Nov [C1] (**3P**); licensing unpublished |
| S37 | Agent-aware Intune compliance ("Mark Windows devices noncompliant when prohibited AI agents are discovered") | In development (verified 2026-12-03, <https://learn.microsoft.com/en-us/intune/whats-new/in-development>) | [L27] 30 Nov, updated 1 Dec | 3 Dec | OpenClaw is the example |
| S38 | Intune agent containment for MXC agents | **Conflicting:** "Private Preview" heading [N3]; "rolling out" with no tier [T14]; no label, though its checklist says "Preview the agent containment policy" [T2]; preview [N1] [T1] (conflict verified 2026-12-03, <https://blogs.windows.com/windowsdeveloper/2026/11/17/enterprise-deployment-of-governed-agents-on-windows/>, <https://techcommunity.microsoft.com/blog/microsoftintuneblog/what%E2%80%99s-new-in-microsoft-intune-at-microsoft-ignite/4570003>) | 17 Nov | 3 Dec | Initial coverage: process containers and MXC-enabled agents that Defender identifies, starting with GitHub Copilot CLI and OpenAI Codex CLI; Endpoint security > Agent containment [T2]. No entry in Intune's What's new (30 Nov). Absent from one tenant on 18 Nov [C1] (**3P**). 6.1 #4 |
| S39 | Microsoft Execution Containers (MXC); Windows 365 support for MXC | GA 2026-10-07 (verified 2026-12-03, <https://blogs.windows.com/windowsdeveloper/2026/10/07/microsoft-execution-containers-policy-driven-containment-for-ai-agents/>) | [N2] 7 Oct | 3 Dec | MicroVM backend experimental; only Windows process containers produce activity reports. Earlier, MXC for local agents was public preview [T12] (8 Jul), and Build's "now in early preview" line probably covers the MXC SDK [N4] |
| S40 | MXC Learning and Permissive modes | **Conflicting:** "now generally available" and "all in preview" in the same Book of News section (conflict verified 2026-12-03, <https://news.microsoft.com/events/ignite/2026/book-of-news/>) | [N1] 17 Nov, modified 19 Nov; [N2] 7 Oct | 3 Dec | The Book of News section speaks of "process container controls" and doesn't name MXC. The MXC GA post of 7 Oct already lists Enforcement, Learning and Permissive modes [N2]. Limited to process-contained workloads that use the MXC SDK [N3]. 6.1 #20 |
| S41 | macOS allowed and denied binaries | No status recorded (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/IntuneCustomerSuccess/a-guide-to-governing-local-ai-agents-with-intune/4573284>) | [T2] 17 Nov | 3 Dec | Supervised Macs running macOS 27 or later only |
| S42 | Windows Server 2028 with Execution Containers and Agent 365 governance | Early access program for a limited number of customers (the hybrid intelligence features); Windows Server 2028 itself "is now in preview" through the Windows Server Insider Program (verified 2026-12-03, <https://news.microsoft.com/events/ignite/2026/book-of-news/>) | [N1] 17 Nov | 3 Dec | Hardware requirements apply |
| S43 | Windows 365 for Agents | **Conflicting (Build):** "now generally available" and "now in early preview" in the same subsection (conflict verified 2026-12-03, <https://www.microsoft.com/en-us/security/blog/2026/06/02/microsoft-build-2026-securing-code-agents-and-models-across-the-development-lifecycle/>) | [N4] 2 Jun; [X18] 1 May; [N1] 17 Nov; Copilot Studio What's new | 3 Dec | On 1 May it was "now available in public preview (in the United States only)" [X18]. Copilot Studio's What's new lists the Windows 365 for Agents MCP server as "(General availability)" in June 2026 <https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new>. From the Book of News (re-read; these were research-only and misattributed to [N4]): computer-use tool in the Copilot Studio Standard harness, preview in the Microsoft Copilot harness in December; MCP for Foundry "In preview early next year"; on-premises app access with agent identities (preview); persistent Cloud PCs in Frontier (preview); eligible for Copilot Credits [N1]. Not included in Agent 365; $0.40 per VM per hour [X17]. Auto-enrolment not in GCC [L20] |
| S44 | SASE for agents (Copilot Studio agents and local endpoint agents running the GSA client) | GA (no preview tag at launch) (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/what%E2%80%99s-new-in-agent-365-may-2026/4516340>); no later status found | [T8] 1 May, v4.0 8 Jun | 3 Dec | Premium; not in GCC [L20] |
| S45 | Agent type-aware network controls for local agents; GSA "Local agents" and "Unsanctioned agents"; adaptive access | Preview (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456>, <https://news.microsoft.com/events/ignite/2026/book-of-news/>) | [T3] 17 Nov, v6.0 23 Nov; [N1] | 3 Dec | — |
| S46 | Agentic traffic acquisition (GSA "Agentic Acquire") | **Conflicting:** GA [N1] vs preview [T3]; Learn page unlabelled [L12] (conflict verified 2026-12-03, <https://news.microsoft.com/events/ignite/2026/book-of-news/>, <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456>) | 17 Nov; [T3] v6.0 23 Nov; [L12] 27 Oct | 3 Dec | 6.1 #6 |

### 2.4 Runtime protection and security operations (Defender)

| # | Capability | Status (Microsoft's words) | Evidence (page date) | Seen | Caveats and conflicts |
|---|---|---|---|---|---|
| S47 | Defender runtime protection for local agents on Windows. Agent-native: Claude Code, GitHub Copilot CLI, GitHub Copilot app, Claude Desktop (Code), and the VS Code GitHub Copilot and Claude Code extensions. Network-based: OpenClaw, Ollama Desktop, ChatGPT Classic and ChatGPT Desktop (Chat) | **Conflicting:** announced GA [N1] [T1] [T4] ("generally available*" with no footnote anywhere on the page [T4]) vs a Learn title "(Preview)" with "Known issues (Preview)" [L3] and the matrix heading "Windows (preview)" [L2] (conflict verified 2026-12-03, <https://news.microsoft.com/events/ignite/2026/book-of-news/>, <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-runtime-protection-overview>) | 17 Nov; [L3] 20 Nov; [L2] 12–13 Nov | 3 Dec | Public preview since June for Claude Code, GitHub Copilot CLI, the GitHub Copilot app, Codex CLI, OpenClaw and similar Node-based claws [T12]; still preview on 28 Oct [T13]; the Book of News licence line is in the future tense for MDE P2 [N1]; Codex CLI is missing from the runtime tables [L2]. Intune's What's new (release 2611, week of 16 Nov) adds macOS settings-catalog entries "AI Agent Network Inspection" and "AI Agent Protection" under Microsoft Defender, while the matrix lists runtime protection for Windows only [L80]. 6.1 #1 and #2 |
| S48 | Intune-based deployment of runtime protection | **Corrected to conflicting:** Intune's What's new (release 2610, week of 26 Oct) says the endpoint security template for MDE agent runtime protection settings "is now generally available", aligned with the MDE GA release, and adds an "AI agent runtime inspection" setting (corrected; verified 2026-12-03, <https://learn.microsoft.com/en-us/intune/whats-new/>); vs "Intune-based deployment available in preview" [T13] (28 Oct) and the setup page still titled "(Preview)" [L4] (20 Nov) | [L80] 30 Nov (build 1 Dec); [T13] 28 Oct; [L4] 20 Nov (re-read) | 3 Dec | Was: "Preview (28 Oct)". [L4] deploys through an Intune endpoint security Antivirus policy or the Defender portal template; the runtime-protection antivirus profile was present in one tenant on 18 Nov [C1] (**3P**) |
| S49 | Prompt evidence collection for local agents | Available; an upcoming Defender Antivirus platform release turns it on by default (verified 2026-12-03, <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-runtime-protection-overview>) | [L3] 20 Nov; [L4] 20 Nov (re-read) | 3 Dec | Sent without redaction; explicitly configured settings win; needs the October 2026 platform (4.18.26100.x) and engine (1.1.26100.x) [L4] |
| S50 | Defender real-time protection for cloud agents | Agent 365 Tooling Servers GA; Foundry and Copilot Studio preview (verified 2026-12-03, <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection>) | [L8] 1 Jul, updated 25 Nov (visible date 23 Nov) | 3 Dec | Copilot Studio: tool invocations only, standard-harness agents only |
| S51 | Automatic tenant-level onboarding of Copilot Studio agents into Defender real-time protection | Public preview, rolling out from 2026-11-22 (verified 2026-12-03, <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection>) | [L8] | 3 Dec | Legacy onboarding retires 2026-12-23 |
| S52 | Defender detections for identity attacks on agents (device-code phishing of a GitHub account to misuse GitHub Copilot CLI; automatic account disable and session revocation) | No label: "New Microsoft Defender detections" (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/ignite-2026-whats-new-in-microsoft-defender--sentinel/4569975>) | [T4] 17 Nov, v2.0 18 Nov | 3 Dec | Microsoft lists no prerequisites; [C17] lists some (**3P, unverified**) |
| S53 | Microsoft Perception (formerly Project Perception) | GA (verified 2026-12-03, <https://www.microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception/>, <https://news.microsoft.com/events/ignite/2026/book-of-news/>) | [N6] 17 Nov (modified 20 Nov); [N1] | 3 Dec | Secure AI agents and playbooks: private preview [N1]; Risk Reduction Agent public preview; Posture Prioritization Agent and Recon Agent GA; Web App Pen Test Agent preview [N6]; AI Readiness Initiatives preview January 2027 [N6] [N1] |
| S54 | Dynamic Agent Risk (called "Unified Agent Risk score" by Purview) | "now in preview, and in expanded limited preview within Microsoft Perception" [T1]; "Available in preview" [N6]; Purview signals feeding the score: public preview [T5] (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>, <https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-the-data-that-fuels-ai-with-microsoft-purview/4573266>) | 17 Nov | 3 Dec | Surfaces: admin center, Defender, Entra and Purview [T1], plus Intune [N1]; partner signals via Sentinel (Check Point, Cyera, Darktrace, Zenity) are "the planned flow" [N1]. Introduced on 19 Oct with no status [N7] (read 3 Dec). 6.1 #12 |

### 2.5 Tools and MCP governance

| # | Capability | Status (Microsoft's words) | Evidence (page date) | Seen | Caveats and conflicts |
|---|---|---|---|---|---|
| S55 | Tools management: tenant-wide allow or block of plugins, skills, connectors and MCP servers | GA (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365---september-2026/4560803>, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>) | [T8] (no preview tag, May); "Now generally available" [T10] 30 Sep; "generally available today" [T1] [N1] 17 Nov | 3 Dec | Per-tool control is "rolling out to tenants" for specific MCP server types only [L7] (24–25 Nov); tenant-wide tool control is a core capability, but the Tools Registry isn't in GCC [L20]. 6.1 #14 |
| S56 | Power Platform connectors governance | "in progress" [T10]; Learn's Tools page shows a Power Platform connector usage view "(preview)" that "provides visibility only"; blocking is done in Power Platform (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365---september-2026/4560803>, <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-tools-overview>) | [T10] 30 Sep; Learn Tools overview 6 Nov, build 16 Nov | 3 Dec | — |
| S57 | Tools Gateway (Azure AI Gateway, LiteLLM) | Preview (verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway>) | [L9] 5 Nov, updated 16 Nov (visible date 6 Nov); [T1] | 3 Dec | LiteLLM is third-party and not supported by Microsoft |
| S58 | Azure API Management integration | Rolling out from 2026-09-30; Learn page titled "(preview)" (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365---september-2026/4560803>, <https://learn.microsoft.com/en-us/azure/api-management/agent-365>) | [T10]; [L76] (was X14) 24 Sep (visible 6 Oct) | 3 Dec | Learn recommends the AI Gateway tier (preview) for the deepest integration [L76] |
| S59 | Bring-your-own (BYO) MCP server registration | Public preview since September; Learn: "This feature is in preview" (verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server>) | [T10]; [L10] 5 Nov, updated 16 Nov | 3 Dec | Per-tool blocking is "planned for a future release" |
| S60 | GSA MCP firewall | Preview (verified 2026-12-03, <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall>) | [L11] 6 Aug; [N1] [T3] | 3 Dec | Remote Streamable HTTP and SSE servers only |
| S61 | Microsoft MCP Server for IT Admins (renamed from MCP Server for Enterprise) | GA (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456>) | [T3] 17 Nov, v6.0 23 Nov | 3 Dec | The README has no status words; `/enterprise` is deprecated with "a few months" to migrate; CIMD for third-party clients is "coming shortly"; sovereign clouds are planned; no separate licence [G1]; the Book of News and the GitHub registry page title use the old name [N1] [G1] |
| S62 | Work IQ MCP in place of the per-app Microsoft 365 MCP servers, which are now legacy | Documented (verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview>) | [L24] 18 Nov, updated 19 Nov | 3 Dec | The legacy per-app servers (Copilot, Calendar, Mail, SharePoint, OneDrive, Teams, User, Word) are each labelled preview [L24]. Defender docs still say "Agent 365 Tooling Servers (WorkIQ and Custom MCP)" [L8] |
| S63 | Work IQ governance controls; granular MCP policies (roadmap 570671) | "In preview" [N1]; roadmap: preview November 2026, GA January 2027, "In development" (verified 2026-12-03, <https://news.microsoft.com/events/ignite/2026/book-of-news/>, <https://www.microsoft.com/en-us/microsoft-365/roadmap?searchterms=agent%20365>) | 17 Nov; roadmap re-pulled 3 Dec | 3 Dec | A third-party recap says GA [X4] (**3P, unverified**, NR). 6.1 #18 |

### 2.6 Identity (Entra Agent ID)

| # | Capability | Status (Microsoft's words) | Evidence (page date) | Seen | Caveats and conflicts |
|---|---|---|---|---|---|
| S64 | Entra Agent ID platform | **Corrected:** GA since April 2026. Entra's release notes list "General Availability - Microsoft Entra Agent ID platform" under April 2026 (corrected; verified 2026-12-03, <https://learn.microsoft.com/en-us/entra/fundamentals/whats-new>). The Agent ID what's-new page [X15] says "Microsoft Entra Agent ID is now generally available" but gives no date <https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id> | Entra release notes (page 26 Jun, build 8 Oct; covers January to June 2026); [X15] page date 23 Oct, visible 17 Nov (read 3 Dec) | 3 Dec | Was: "GA, per the Entra what's-new page dated 2026-10-23 (NR)". 23 Oct is that page's date, not the GA date. The same page lists newer items in preview: local agent authentication, blueprint instance modes and CIMD support |
| S65 | Entra Agent ID for every new Copilot Studio agent; environment-level opt-out removed | **Conflicting:** "Starting May 2026" [L21] vs "Starting in July 2026" in Copilot Studio's What's new (July 2026 entry) (conflict verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities>, <https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new>) | [L21] 21 Aug, updated 17 Nov; Copilot Studio What's new 4 Nov, build 12 Nov ([X5], read 3 Dec) | 3 Dec | Was: May 2026, with [X5] unverified. Both are Microsoft Learn pages. 6.1 #15 |
| S66 | Entra Conditional Access and ID Protection for agents | GA for delegated-access agents; public preview for agents using their own access (May) (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/what%E2%80%99s-new-in-agent-365-may-2026/4516340>); no later Microsoft status found, so the current own-access status is unverified | [T8] 1 May, v4.0 8 Jun; [L13] 31 Jul, updated 7 Oct (visible 30 Sep) | 3 Dec | Learn (30 Sep) still labels parts preview: "Agent user targeting is in Preview" and "Agent risk is in Preview" <https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-agent-user>. Entra's release notes (June 2026) list extended CA protections for agents' user accounts as public preview <https://learn.microsoft.com/en-us/entra/fundamentals/whats-new> |
| S67 | Conditional Access for assistive agents, including the "actions and destinations" option | Preview (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456>) | [T3] 17 Nov, v6.0 23 Nov | 3 Dec | Not on the Learn CA page [L13] |
| S68 | "Agent execution environments (Preview)" CA condition | Preview (verified 2026-12-03, <https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id>) | [L13] [C2] | 3 Dec | Also on the agent-user policy page (30 Sep) <https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-agent-user> |
| S69 | Conditional Access for Windows 365 for Agents | GA (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456>) | [T3] | 3 Dec | The "Agent execution environments (Preview)" condition is still preview on Learn (S68) |
| S70 | Dynamic permissions for permission remediation; Conditional Access dynamic controls (earlier called "Dynamic Conditional Access") | Preview [T3]; "These capabilities remain in limited preview." [N6]; no label for CA dynamic controls [T1]; Learn "What is Dynamic permissions? (Preview)" (verified 2026-12-03, <https://learn.microsoft.com/en-us/entra/id-governance/dynamic-permissions-overview>, <https://www.microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception/>) | 17 Nov; [L77] (was X19) 19 Nov | 3 Dec | Introduced on 19 Oct as "Dynamic Permissions" and "Dynamic Conditional Access", with no status [N7] (read 3 Dec). Learn: the preview covers agent identities in Snowflake only; licensing is "not yet announced", and during preview it needs Microsoft 365 E7 [L77]. 6.1 #13 |
| S71 | Automated lifecycle management of agent identities | **Conflicting:** GA [T3] vs Learn's default-policy page, titled "(preview)" and saying "Agent ID lifecycle policies are in preview" [L14]; the custom-policy page has no preview label [L15] (conflict verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456>, <https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy>) | [T3] 17 Nov; [L14] 13 Oct, updated 30 Oct (visible 28 Oct); [L15] 6 Oct, build 2 Dec (visible "Last updated" 9 Oct) | 3 Dec | [L14]'s preview statement covers lifecycle policies in general, not only the default policy. [L15]'s 2 Dec date is a rebuild; its content was last updated 9 Oct. 6.1 #7 |
| S72 | Entra ID Governance access packages and sponsors for agents | GA (no preview tag at launch) (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/what%E2%80%99s-new-in-agent-365-may-2026/4516340>) | [T8]; Entra release notes May 2026 | 3 Dec | Entra's release notes list "General Availability - Manage Agent ID sponsorship lifecycle with Lifecycle Workflows" (May 2026) <https://learn.microsoft.com/en-us/entra/fundamentals/whats-new>; access packages and sponsor workflows for agents are premium [L20] |
| S73 | Agent ID and access packages for "digital teammates" ("AI teammates" on Learn) | Preview [T3]; on Learn, Frontier preview: each agent instance in the Frontier program needs a "Microsoft 365 Frontier for AI Teammates" licence [L75], and Copilot Studio agent accounts are labelled "(Frontier)" (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456>, <https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account>) | [T3] 17 Nov; [L75] 30 Nov, build 1 Dec; Copilot Studio "Give your agent an account (Microsoft Copilot) (Frontier)" 15 Oct, build 26 Nov | 3 Dec | Was: Frontier preview only according to [C2] (**3P**). Licences are assigned per agent instance; the Copilot Studio maker needs Microsoft 365 E5 with Agent 365, or E7. Blueprint experiences that reach public preview use "Microsoft 365 resources for agents" instead [L75] (6.2) |
| S74 | Entra Agent ID for discovered local agents | Preview, "starting with GitHub Copilot CLI and Claude Code" (verified 2026-12-03, <https://news.microsoft.com/events/ignite/2026/book-of-news/>, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>) | [N1] [T1] | 3 Dec | [T3] says 60 local agent types, including OpenAI Codex. 6.1 #10. Separately, Entra's Agent ID what's-new lists "Local agent authentication (preview)" for public-client sign-in by local agents [X15] |
| S75 | Entra Agent ID for Microsoft Autopilot agents | Preview (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>, <https://news.microsoft.com/events/ignite/2026/book-of-news/>) | [T1] [N1] | 3 Dec | — |
| S76 | Entra Agent ID for agents on connected platforms | Preview ("Preview; capabilities vary by platform"), rolling out across 11 platforms and completing in December (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>) | [T1] 17 Nov, v7.0 2 Dec | 3 Dec | The 11: Salesforce Agentforce, Amazon AgentCore, Google Vertex AI, Databricks, Snowflake, Anthropic Claude Managed Agents, OpenAI, Oracle, SAP, ServiceNow and UiPath [T1] |
| S77 | Dataverse agent users with Entra agent identity (roadmap 576843) | "Launched" (preview June, GA August 2026) (verified 2026-12-03, <https://www.microsoft.com/en-us/microsoft-365/roadmap?searchterms=agent%20365>) | [N5] re-pulled 3 Dec | 3 Dec | — |
| S78 | Agent sign-in and audit logs in Microsoft Graph | Beta only (verified 2026-12-03, <https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents>) | [L59] 6 Nov (visible 17 Nov), the Learn version of [G5]; [V3] (**3P**) | 3 Dec | Needs the `Prefer: include-unknown-enum-members` header to receive the `agentIdentityBlueprintPrincipal` and `agentIDuser` values |
| S79 | ID-JAG subject swap to an agent user | Demonstrated in session BRK344 only; no release status (unverified: no Microsoft page found on 3 Dec) | [C2] (**3P**) | 2 Dec | — |

### 2.7 Data protection (Purview)

| # | Capability | Status (Microsoft's words) | Evidence (page date) | Seen | Caveats and conflicts |
|---|---|---|---|---|---|
| S80 | Purview Data Lifecycle Management, Communication Compliance, eDiscovery, DSPM AI observability, Insider Risk Management and DLP for agents | GA (no preview tag at launch) (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/what%E2%80%99s-new-in-agent-365-may-2026/4516340>) | [T8] | 3 Dec | Purview audit and eDiscovery for agents, DLM, DSPM, Insider Risk Management and DLP aren't in GCC [L20]. The service description lists audit and eDiscovery as core (no Agent 365 licence) and the rest as premium [L20] (6.2) |
| S81 | Purview runtime DLP for agent prompts in Foundry | Preview (with Agent 365) (verified 2026-12-03, <https://www.microsoft.com/en-us/security/blog/2026/06/02/microsoft-build-2026-securing-code-agents-and-models-across-the-development-lifecycle/>); no later status found | [N4] 2 Jun | 3 Dec | — |
| S82 | Purview data risk signals in the Foundry Control Plane (now called Microsoft Foundry governance) | GA (verified 2026-12-03, <https://www.microsoft.com/en-us/security/blog/2026/06/02/microsoft-build-2026-securing-code-agents-and-models-across-the-development-lifecycle/>) | [N4] | 3 Dec | Rename verified on Learn: "Microsoft Foundry governance, previously known as Foundry Control Plane" (page 10 Nov, visible 17 Nov) <https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview> |
| S83 | Purview DLP for local agents | **Conflicting:** "now in preview in the Microsoft Purview portal" [T1] vs "public preview January 2027" [T5] and "entering preview in January" [N6]; roadmap 577862: preview January 2027, GA March 2027 [N5] (conflict verified 2026-12-03, <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>, <https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-the-data-that-fuels-ai-with-microsoft-purview/4573266>) | [T1] 17 Nov, rev. 2 Dec; [T5] 17 Nov; [N6]; roadmap re-pulled 3 Dec | 3 Dec | The Book of News says Purview "is previewing" extended security for endpoint agents on Windows, with no date [N1]. Licensing unpublished; [T5] says "GitHub CLI" rather than GitHub Copilot CLI. 6.1 #3 |
| S84 | Network DLP (Purview plus GSA) for human and on-behalf-of agent traffic | GA (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456>) | [T3] | 3 Dec | **single-source** |
| S85 | Copilot DLP for unlabelled grounding content | Announced: public preview January 2027 (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-the-data-that-fuels-ai-with-microsoft-purview/4573266>) | [T5] [N6] | 3 Dec | [N6] says "entering preview in January" |

---

## 3. Architecture

Sections 3 to 5 were fact-checked against Microsoft Learn on 2026-12-03. Paths, roles, commands and limits confirmed there now cite Learn, including sources L50 to L91, which were added to 8.1 that day. Claims that still rest only on third-party or blog sources keep their flags.

### 3.1 Control plane and signal flows

```mermaid
flowchart TD
    ADM["Admins<br/>Microsoft 365 admin center and the Defender, Entra, Intune and Purview portals"]
    subgraph CP [Agent 365 control plane]
        GOV["Lifecycle and governance<br/>publish, block, delete, owners, rules, templates"]
        REG["Registry and Agent Map<br/>Microsoft, connected, local and shadow agents"]
        TLS["Tools management<br/>plugins, skills, connectors, MCP servers"]
        OBS["Observability and risk<br/>30-day activity data, Dynamic Agent Risk"]
    end
    subgraph SVC [Identity, security and compliance services]
        ENT["Entra Agent ID<br/>blueprints, identities, CA, lifecycle"]
        DEF["Defender<br/>discovery, posture, protection, hunting"]
        INT["Intune and Windows<br/>baseline, compliance, MXC"]
        GSA["Global Secure Access<br/>SASE for agents, MCP firewall"]
        PUR["Purview<br/>DLP, DSPM, IRM, audit, eDiscovery"]
    end
    subgraph EST [Agent estate]
        LOC["Local agents and shadow AI<br/>Windows and macOS"]
        CSF["Copilot Studio and Foundry agents"]
        CON["Connected platforms<br/>Bedrock, Vertex AI, Agentforce, Genie, Claude, Oracle, Snowflake"]
        MCP["MCP servers and gateways<br/>Work IQ, BYO MCP, AI Gateway"]
    end
    SIEM["Sentinel, Log Analytics, Azure Monitor"]
    ADM --> GOV
    GOV --> REG
    REG ---|registry convergence| ENT
    DEF -.->|local agents, shadow-agent sync| REG
    INT -.->|unmanaged local agents| REG
    CON -.->|manual sync| REG
    CSF -.->|inventory and activity data| OBS
    PUR -.->|risk signals, preview| OBS
    GOV -->|block unsanctioned agents, preview| INT
    GOV -->|restrict network traffic, preview| GSA
    TLS -->|allow or block| MCP
    ENT -->|Agent ID for Copilot Studio agents| CSF
    ENT -->|Agent ID, preview| LOC
    ENT -->|Agent ID, rolling out| CON
    DEF -->|runtime protection, Windows| LOC
    DEF -->|real-time protection, preview| CSF
    DEF -->|posture, preview| CON
    INT -->|baseline, compliance, MXC| LOC
    GSA -->|SASE for agents| LOC
    GSA -->|MCP firewall, remote servers only| MCP
    PUR -->|DLP, DSPM, IRM, eDiscovery| CSF
    OBS -.->|agent activity sync, preview| SIEM
    GSA -.->|GenAI and MCP insights export, MCP logging preview| SIEM
    SIEM -.->|partner risk signals, planned| OBS
```

**How to read it.** Solid arrows are control: identity issuance, policy and enforcement. Dotted arrows are signals: inventory, activity and risk. Edge labels give the status wherever it isn't GA. The diagram shows only connections stated in the sources. Of the links into and out of the SIEM node, agent activity sync to Azure Monitor is preview on Learn [L73], the GSA insights export is documented on Learn [L83], and partner risk signals via Sentinel are only planned (3.9).

### 3.2 Agent 365: registry, lifecycle and governance

- **Where it lives.** Agent 365 is managed in the Microsoft 365 admin center. Its pages there, with the paths Learn gives:
  - the registry, Agents > All agents > Registry [L70]. Learn puts Local Agents beside it, at All Agents > Local Agents (Frontier) [L6]; post-Ignite **3P** screenshots show it under the registry [C5];
  - the Shadow AI page, Agents > Shadow AI [L5];
  - tools, Agents > Tools, with Registry, Plugins and Requests tabs [L7]; approved BYO MCP servers appear there too [L10];
  - gateways, Agents > Settings > Gateways [L9]; Connected platforms, Agents > All Agents > Connected platforms web part > Manage [L19];
  - settings, Agents > Settings: Agent and plugin access, policy templates, agent management rules [L74] and Agent activity sync [L73];
  - for multi-tenant management, All tenants > Agents (public preview) [L72].
- **Registry.** It is one inventory for Microsoft-built and Microsoft-platform agents, agents on connected platforms (S6) and local agents. The registry surfaces unmanaged local agents that Defender, Entra and Intune find [N4], and Defender's `AgentsInfo` table is backed by it [L16] [L1]. The Entra Agent Registry has converged into it. Entra keeps identity, Conditional Access and governance, and the registration APIs are still supported [L23].
- **Lifecycle and governance.** At GA these included install, publish, block, unblock, delete and reassign owner; availability scoping; admin review and publishing; standard management rules; policy templates; Entra ID Governance access packages and sponsors; and registry risk flags [T8]. Agent Management Rules and registry "AI mode" are in public preview [T10].
- **Tools.** Tools management allows or blocks plugins, skills and MCP servers tenant-wide [L7]. The service description also lists connectors under this tenant-wide control [L20], but L7 gives no connector procedure, and Copilot Studio and Power Platform keep their own connection controls [L7]. Around it sit gateways [L9], BYO MCP servers routed through the Agent 365 Tooling Gateway [L10], and Work IQ MCP for Microsoft 365 data [L24].
- **Observability and value.** Activity data is kept for 30 days [L26]. The Agent 365 Dashboard is GA [T6]. Business Analytics and Cost Management sit alongside it (S15, S16).
- **Positioning.** Learn now calls Agent 365 "the observability platform for AI", with four pillars: management, governance, security and business value [L25]. The Foundry page lists five pillars instead: registry, access control, visualization, interoperability and security [L22]. Older "control plane" wording persists on other pages (7.12).

### 3.3 Entra Agent ID: the identity plane

- **Objects.** An agent identity blueprint, the agent identities created from it, and a linked agent user for agents that behave like users. Learn and Agent 365 call these "AI teammates"; the Entra blog calls them "digital teammates" [T3] [C2].
- **Which agents get an Agent ID:**
  - every new Copilot Studio agent, since May 2026 [L21];
  - discovered local agents, starting with GitHub Copilot CLI and Claude Code (preview) [N1] [T1];
  - agents on connected platforms (rolling out, completing in December) [T1];
  - Microsoft Autopilot agents (preview) [T1] [N1];
  - Dataverse agent users (roadmap 576843, launched) [N5].
- **Controls.** Conditional Access for agents [L13], ID Protection for agents [T8], lifecycle policies [L14] [L15], access packages and sponsors [T8], and dynamic permissions (limited preview) [N6].
- **Where other services depend on identity.** Rule exclusions in Defender real-time protection list only agents that have an Entra agent ID [L8]. Intune software compliance enforces through a Conditional Access policy that requires compliant devices [T2].

### 3.4 Defender: discovery, posture and protection

- **Local agents.** Defender for Endpoint and Defender Antivirus discover local agents and MCP servers on Windows and macOS (GA) and record them in `AgentsInfo`. The admin center's Shadow AI and Local Agents pages show the same detections [L1] [L5] [L6]. Syncing these shadow agents from Defender into Agent 365 requires Microsoft 365 E5 or E7 [L20]. On Windows, runtime protection watches agents either through agent-native event interfaces or through network inspection [L3] [L2].
- **Cloud agents.** A single "Security for AI Agents" toggle covers discovery, posture, threat detection, real-time protection and hunting for Copilot Studio and Foundry agents. Since 1 July these have been licensed through Agent 365 [L16].
  - Real-time protection checks tool invocations for Copilot Studio agents (preview); user requests, responses and tool calls for Foundry agents (preview); and tool calls through the Agent 365 Tooling Servers (GA) [L8].
  - Posture assessment for agents on connected platforms is in preview [T4].
  - Defender CSPM still finds Foundry accounts and projects, and the Defender for AI Services plan covers Foundry Models such as Azure OpenAI [L16].
- **Identity threats and risk.** New detections cover identity attacks on agents, with automatic account disable and session revocation [T4]. Dynamic Agent Risk surfaces in Defender [T1], and Microsoft Perception adds security agents and playbooks [N6] [N1].
- **Gateway traffic.** For Defender and Purview to protect gateway traffic, you need the AI Gateway tier of API Management and a delegated user token [L9].

### 3.5 Purview: data protection

- At GA: Data Lifecycle Management (DLM), Communication Compliance, eDiscovery, DSPM AI observability, Insider Risk Management and DLP for agents [T8].
- Foundry: runtime DLP for agent prompts is in preview; Purview data risk signals in the Foundry Control Plane are GA [N4].
- Network: network DLP with GSA covers human and on-behalf-of agent traffic. It is GA, but only one source says so (**single-source**) [T3].
- Local agents: DLP for local agents. The working position is public preview in January 2027 (6.1 #3) [T5].
- Risk: Purview signals feed the Unified Agent Risk score, which Agent 365 calls Dynamic Agent Risk (public preview) [T5] [T1].
- GCC: Purview audit and eDiscovery for agents, DLM, DSPM, Insider Risk Management and DLP aren't available there [L20].

### 3.6 Intune and Windows: endpoint enforcement and containment

- **Block.** Two paths apply through Intune: the Intune "Local AI Agent Baseline - OpenClaw (Preview)" and the admin center's block actions. Blocking from the Shadow AI page works only on Intune-enrolled managed Windows devices [T2] [L5] [L6].
- **Gate.** The software compliance policy marks devices that have restricted agent apps as noncompliant. Conditional Access then does the blocking [T2] [T14].
- **Inventory.** The Intune properties catalog has a "Local AI Agent" category (Agent Name, Install Location and Install Scope; Microsoft also recommends Host process), read through Device Inventory and Device Query [L79]. [C1] (**3P**) calls it "Local AI Agent (Preview)".
- **Contain.** MXC, GA on Windows since 7 Oct, limits what approved agents can do. Intune management of MXC is in preview or private preview, depending on the source (6.1 #4) [N2] [N3] [T14]. Learn's MXC overview (2 Dec) says Intune configuration of MXC policies is in private preview [L88].
- **macOS.** Allowed and denied binaries, on supervised Macs running macOS 27 or later [T2].
- **Next.** Agent-aware compliance driven by Defender discovery is in development [L27].
- **Cloud PCs and servers.** Windows 365 for Agents (Conditional Access for it is GA [T3]) and Windows Server 2028 with Execution Containers (early access) [N1].

### 3.7 Global Secure Access: network enforcement

- **SASE for agents** covers Copilot Studio agents and local endpoint agents that run the GSA client. It was GA at launch, is a premium feature, and isn't in GCC [T8] [L20].
- **MCP firewall** (preview) inspects traffic to remote MCP servers [L11]. **Agentic Acquire** forwards agent traffic to GSA but doesn't itself allow or block anything [L12].
- **Agent type-aware network controls**, "Local agents" and "Unsanctioned agents" are in preview [T3] [N1]. Per **3P** screenshots, the registry's "Restrict network traffic (Preview)" action uses GSA [C5].
- **Usage data.** GSA fills the usage fields on the Shadow AI and Local Agents pages; without it they stay empty [L5] [L6].
- **Data protection.** Network DLP with Purview [T3] (**single-source**).

### 3.8 Copilot Studio, Foundry and the tools layer

- **Copilot Studio:**
  - Agent IDs are created automatically (S65), and the Copilot Studio agent identity blueprint must stay enabled [L21].
  - Defender real-time protection (preview) checks tool invocations for standard-harness agents. Automatic onboarding is rolling out, and the legacy onboarding retires on 23 Dec [L8].
  - Approved MCP servers can take up to 30 minutes to reach every environment [L7].
  - MCP tools are also subject to Power Platform data policies, which can block a whole server but not individual tools [V4] (**3P**).
  - There is one registry entry per environment, and renames don't flow to Entra [C18] (**3P**).
- **Foundry:**
  - Activity data reaches Agent 365 only once the tenant has an Agent 365 licence and an admin has accepted the terms. Residency then moves to the tenant's geography, and each resource can opt out with `agent365Config`. Hosted agents need the Agent 365 SDK [L22].
  - Defender real-time protection for Foundry agents is in preview [L8], and so is Purview runtime DLP for prompts [N4].
  - BYO MCP doesn't support "Azure AI Foundry" as a client [L10].
  - Windows 365 for Agents MCP for Foundry is due in preview in early 2027 [N1].
- **Tools layer:**
  - Work IQ MCP replaces the per-app Microsoft 365 MCP servers [L24].
  - BYO MCP servers are registered with the Agent 365 CLI [L10].
  - Azure AI Gateway, LiteLLM and Azure API Management route tool traffic [L9] [T10].
  - The Microsoft MCP Server for IT Admins lets admins' MCP clients reach Entra and Intune; [T3] adds Purview, which the README doesn't mention (6.1 #19) [G1].

### 3.9 Sentinel and log export

- **Partner risk signals.** Signals from Check Point, Cyera, Darktrace and Zenity reach Dynamic Agent Risk via Sentinel; Microsoft describes this as "the planned flow" [N1].
- **GSA insights.** Entra diagnostic settings (Entra ID > Monitoring & health > Diagnostic settings) have a `NetworkAccessGenerativeAIInsights` category. It streams generative AI and MCP activity to a Log Analytics workspace that Sentinel can use, and a Global Secure Access content hub package adds workbooks, including an MCP Servers Dashboard [L83]. [C9] (**3P**) recommends the export for longer retention.
- **Agent activity.** Learn calls this "Agent activity sync" and labels it preview (17 Nov). It continuously sends OpenTelemetry traces to an Application Insights resource you own, with up to 10 syncs per tenant [L73]. [T1] gave no status and [V3] said GA (S17).
- **Gap:** Sentinel connectors and analytics rules for Agent 365 registry data, the Defender agent tables and Entra agent logs still aren't covered.

---

## 4. Implementation runbook

The phases run roughly in order, though phases 3 to 5 overlap in practice. Each step keeps its sources and flags. **Gap (no section file)** marks detail the missing section files would have supplied.

### Phase 1: Prerequisites and licences

#### Step 1.1 Confirm that your cloud and tenant are supported

- Local-agent discovery runs in the commercial cloud only. Sovereign and national clouds aren't supported [L1].
- These capabilities aren't available in GCC [L20]:
  - the SDK, Tools Registry, multi-tenant management and the registry Graph API;
  - Purview audit and eDiscovery for agents, DLM, Communication Compliance, DSPM, Insider Risk Management, sensitivity labels for agents and DLP;
  - SASE for agents and Windows 365 for Agents auto-enrolment;
  - OpenClaw blocking, Defender shadow-agent sync, Defender posture, and Defender threat detection, alerts and tool-invocation blocking;
  - Cost Management and Business Analytics.
- Defender's own GCC table keeps agent discovery and inventory but drops risk assessment, recommendations and the attack surface graph [L17].
- The MCP Server for IT Admins runs in the public cloud only; sovereign clouds are planned [G1]. The Package Management API is a global service only, not US Government L4 or L5 or 21Vianet [L67].
- FedRAMP High: as of 1 Oct 2026, Agent 365 meets all the FedRAMP High controls the independent assessor reviewed, but final authorization is pending [L20] (**single-source**).

#### Step 1.2 Choose the licence model

- Agent 365 costs $15 per user per month. E7 costs $99 per user per month and bundles Microsoft 365 E5, Microsoft 365 Copilot, Entra Suite and Agent 365 [T7]. The Licensing FAQ gives the same list prices and says Agent 365 isn't included in Microsoft 365 E3 or E5 [X17] (verified 2026-12-03).
- Licensing is per user. At least one user needs a qualifying licence to switch Agent 365 on, and Microsoft says it "works best" with E5 [L25] (verified 2026-12-03). The FAQ is firmer: E5 is "becoming a licensing prerequisite", and only users who meet the prerequisites can be licensed: E5, or E3 with Defender Suite and Purview Suite (6.2) [X17].
- Viewing every agent in the registry needs no licence, only a role such as AI Reader [L23] (verified 2026-12-03).
- Admin-led trials: 25 seats for 30 days [L16] (verified 2026-12-03).
- Agent 365 licences are for people, not agents: the Licensing FAQ says agents don't need their own licences and each licence follows the user, owner, sponsor or manager [X17] (verified 2026-12-03), as [V8] (**3P**) reported. Learn's Frontier FAQ (1 Dec) agrees: agents managed or owned by a licensed user are covered, and agents don't need their own Agent 365 or E7 licence [L75]. **Corrected** (was "never for agents"): in the Frontier program, each agent blueprint instance needs a "Microsoft 365 Frontier for AI Teammates" licence (Frontier tenants see 25), and Copilot Studio agent accounts each use one [L75] (6.2). The FAQ's two passages on who must be licensed do differ (checked on the FAQ on 2026-12-03), so get a written answer before buying. Conflicts and unpublished items are listed in 6.2.

#### Step 1.3 Map licence floors to the features you'll use

| Capability | Licence floor | Sources |
|---|---|---|
| Defender discovery, inventory and `AgentsInfo` hunting | MDE Plan 2 | [L1] |
| Risk level, risk indicators and recommendations for local agents | Microsoft 365 E7, or Agent 365 plus MDE Plan 2 (the inventory section of the same page omits MDE Plan 2; 6.2) | [L1] |
| Viewing the Shadow AI page | Microsoft 365 E5 (the first version of a third-party guide said E3 [C3], **3P**) | [L5] |
| Viewing the Local Agents page | Microsoft 365 E3 | [L6] |
| OpenClaw Intune blocking; Defender shadow-agent sync | Available in both tiers, but "Requires Microsoft 365 E5 or E7"; not in GCC | [L20] |
| GSA usage fields on the Shadow AI and Local Agents pages | Entra Internet Access, Entra Suite or E7 | [L6] |
| Defender security for Copilot Studio and Foundry agents (since 2026-07-01) | An Agent 365-eligible licence; Defender for Cloud Apps and Defender for Cloud licences no longer cover them | [L16] |
| Foundry accounts and projects; Foundry Models such as Azure OpenAI | Defender CSPM still finds the accounts and projects; the Defender for AI Services plan still covers the models | [L16] |
| Conditional Access for agents; custom lifecycle policies | E7, or Agent 365 plus Entra P1 or Microsoft 365 E3. Agent-risk conditions also need Entra ID P2 or Microsoft 365 E5 | [L13] [L15]; <https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents> |
| Default inactivity policy | No licence | [L14] |
| Agent activity sync to Azure Monitor (preview) | None for first-party agents; Agent 365 or E7 for third-party agents | [L73] |
| Registry risk signals | E7 or Agent 365 in the tenant | [L70] |
| Multi-tenant agent management (preview) | None to view and manage; risk and activity need an Agent 365 licence assigned to the end user | [L72] |
| Dynamic permissions (preview) | Microsoft 365 E7 during the preview; licensing not yet announced | [L77] |
| Runtime protection for local agents | MDE Plan 2, Microsoft 365 E5, Agent 365 or E7 (the Book of News [N1] and the 28 Oct GA post [T13] use the future tense for MDE P2) | [L4] [T2] |
| MCP firewall; Agentic Acquire | Entra Internet Access (L12 links to GSA licensing without naming a SKU) | [L11] [L12] |
| SASE for agents | Premium; not in GCC | [L20] |
| Business Analytics | Copilot licences for analytics on Microsoft services; Agent 365 and/or E7 for third-party services | [T11] (6.1 #9) |
| Usage insights for Microsoft agents | No Agent 365 licence since Ignite; Viva Insights keeps its 50 Copilot licence minimum | [N1] |
| Package Management API | Agent 365 licence | [L66] [L67] |
| Intune software compliance; Purview DLP for local agents | Unpublished on 2026-12-03 (6.2) | [T2] [T14] [C1] [T5] [V5] |
| Agent instances and Copilot Studio agent accounts in Frontier (AI teammates) | **Corrected** (was "unpublished" for agent users): one "Microsoft 365 Frontier for AI Teammates" licence per agent instance, assigned from the pool Frontier provisions; the Copilot Studio maker needs Microsoft 365 E5 with Agent 365, or E7. Licensing for other agent users is unpublished (6.2) | [L75] <https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account> [L13] |
| Agent 365 itself (added 2026-12-03) | Only users who meet the prerequisites: Microsoft 365 E5, or Microsoft 365 E3 (or Office 365 E3 + EMS E3) with Defender Suite and Purview Suite; frontline, SMB and education variants in 6.2. E7 includes all of it | [X17] |
| Agent Map (added 2026-12-03) | E7 (Agent 365) licence and the Global Administrator or AI Administrator role; premium in the service description | <https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map> [L20] |
| Microsoft MCP Server for IT Admins (added 2026-12-03) | No separate licence; you still need licences for the data you query (for example Entra ID Governance or Entra ID P2 for PIM data) | [G1] |
| Windows 365 for Agents (added 2026-12-03) | Not included in Agent 365; pay-as-you-go at $0.40 per VM per hour | [X17] |

#### Step 1.4 Accept the terms and settle residency before data flows

- **Foundry:** no activity data flows until the tenant has at least one Agent 365 licence and a Global Administrator has enabled Agent 365 in the admin center, chosen the users or groups and accepted the terms. That holds even when the Foundry resource's ARM properties say enabled. Residency then moves from the Azure region to the Entra tenant's geography. Each Foundry resource can opt out through `agent365Config` [L22].
- **Terms gate:** for third-party agents in every region, collection starts only after a trial or purchase plus acceptance of the Agent 365 Terms of Use. In Austria, Chile, Denmark, Indonesia, Israel, Malaysia, Mexico, Qatar, Spain and Taiwan, the same gate applies to all observability data [L26].
- **Provider charges:** collecting observability data from connected platforms may incur charges from the provider [L19].
- For retention and residency of observability data, see step 6.4.

#### Step 1.5 Opt in to Frontier for the preview surfaces you need

- The Shadow AI and Local Agents pages need Frontier opt-in. Learn labels them Frontier preview and also says "currently in public preview" [L5] [L6] (6.1 #16).
- **How to enrol (Learn, 1 Dec)** [L75]: Agent 365 Frontier needs at least one Microsoft E7 licence in the tenant, and only a Global Administrator can turn it on. Go to Agents > Overview, select Try now in the banner and accept the Terms of Service, then check Billing > Licenses for 25 Microsoft 365 Frontier for AI Teammates licences. The same page's FAQ says Frontier features in general are open to tenants with a Copilot or E7 licence, so confirm which gate applies to the page you need.
- Frontier also gates observability collection from connected platforms (Databricks Genie observability is available only through Frontier) [L19] and Business Analytics [T11]. According to [C2] (**3P**), "digital teammates" are a Frontier preview too.

#### Step 1.6 Prepare endpoints

- Onboard devices to MDE, and run Defender Antivirus in active mode with real-time protection. VS Code extension inventory is the one exception, but MCP configuration discovery still needs active mode [L1] [L2].
- Minimum versions:
  - Defender Antivirus platform 4.18.26090.9 (2609) for discovery on Windows; MDE for Mac 101.26072.0017 [L1];
  - for prompt evidence collection, the October 2026 AV platform 4.18.26100.x and engine 1.1.26100.x; check with `Get-MpComputerStatus | Select-Object AMProductVersion, AMEngineVersion` [L4];
  - for runtime protection, security intelligence 1.451.224.0 or later; check with `Get-MpComputerStatus | Select-Object AntivirusSignatureVersion` [L4]. The June walkthrough [C6] (**3P**) gave the same floor.
- **Update channels.** The Beta-channel and Intune-script steps in that June walkthrough are outdated; Learn now offers a native Intune and Defender profile [L4]. A third-party guide says a July MDE release note dropped the Beta-channel requirement, while setup pages still required it on 2026-10-05 [C7] (**3P**; the release note [X16] wasn't read).
- **Intune.** Blocking from the Shadow AI page works only on Intune-enrolled, managed Windows devices [L5]. The most common failure is a device that is enrolled in Intune but not onboarded to MDE [C3] (**3P**).
- **GSA client.** The MCP firewall needs TLS inspection and the GSA client on Entra-joined or hybrid-joined devices [L11]. Agentic Acquire needs client version 2.31.125 or later on Windows and 1.1.26030604 or later on Mac [L12].
- **macOS.** Allowed and denied binaries work only on supervised Macs running macOS 27 or later [T2].

#### Step 1.7 Prepare developer and integration prerequisites

- **BYO MCP:** you need Agent 365 CLI 1.1.165-preview or later, the Agent 365 service principal (app ID `ea9ffc3e-8a23-4a7d-836d-234d7c7565c1`) provisioned in the tenant, a publicly reachable endpoint and one of the four supported auth types (step 5.4) [L10].
- **Foundry hosted agents** need the Agent 365 SDK for activity data, plus explicit telemetry configuration and Entra permissions for the Agent 365 observability service [L22]. Build called the Agent 365 SDK GA, but linked to the Microsoft 365 Agents SDK overview [N4]. Learn's blueprint guide now calls the Microsoft 365 Agents SDK GA and the recommended way to provision and register agents [L50]. The SDK isn't available in GCC [L20].
- **Gateways:** for Defender and Purview to protect gateway traffic, plan for API Management on the AI Gateway tier (step 5.5) [L9].

### Phase 2: Roles and permissions

#### Step 2.1 Give inventory readers AI Reader or Global Reader

- AI Reader can view every agent in the registry without a licence [L23]. Learn's role table gives Global Reader and AI Reader read access to insights and the registry, read-only on tools and settings. Security Administrator, Security Reader, Reports Reader and User Experience Success Manager can also view the registry. Only AI Administrator and Global Administrator can install, approve or change agents tenant-wide; product admins such as Power Platform Administrator govern only within their own products [L71]. Changing agent identities needs Agent ID Administrator [L23].
- **Graph inventory export.** Learn documents `GET https://graph.microsoft.com/v1.0/copilot/admin/catalog/packages` (also on beta) with least-privileged permission `CopilotPackages.Read.All`, delegated or application. It returns agents by default; filter on `elementTypes` to add plugins, MCP servers and skills. It never returns Power Platform connectors [L67]. That confirms section 4's correction of [C10]'s `/beta/copilot/admin/agents` with `Agent.Read.All` (**3P**).
- Roles for that API conflict: [T12] says Global Reader and AI Reader can read it, but Learn's registry Graph page (updated 4 Aug) says the APIs "require the AI admin or Global admin role" [L68].
- The Package Management API requires an Agent 365 licence and runs in the global service only [L66] [L67].

#### Step 2.2 Assign approvers for MCP requests

- Approving MCP requests needs the AI Administrator or Global Administrator role. They are the only two roles that both reach the Tools page and can grant tenant-wide consent, and consent is a separate step after approval. Requests are under Agents > Tools > Requests (preview) [L7].

#### Step 2.3 Leave gateway connection to a Global Administrator

- Only a Global Administrator can connect a gateway, whether Azure AI Gateway or LiteLLM; an AI Administrator can't connect Azure AI Gateway. There is one consent per tenant, and it covers every MCP server in the connected gateway [L9]. For API Management, that consent gives Agent 365 the "A365 MCP Gateway Policy Operator" Azure role at tenant level [L76].

#### Step 2.4 Set up cross-tenant access for multi-tenant management

- All tenants > Agents works through GDAP (set up in Partner Center) or Microsoft Entra Tenant Governance, which isn't the same as Multitenant Collaboration (MTO) [T6] [L72]. In each governed tenant, AI Administrator or Global Administrator can view and act, and Global Reader can only view [L72].

#### Step 2.5 Register each client of the MCP Server for IT Admins

- The server doesn't support Dynamic Client Registration, so each client needs its own app registration [G1].
- Restrict who can use the `/admin` endpoint, and audit its use in the Graph activity logs [V5] (**3P**). The README's way to restrict it: in Enterprise applications, set Assignment required? to Yes and assign users or groups. The server uses delegated permissions only, so the signed-in user's own roles still apply [G1].
- CIMD identifies a client but grants it nothing [C2] (**3P**). Learn's CIMD page (public preview) agrees: Entra represents the client as an agent identity, and its permissions still need consent [L90].

#### Step 2.6 Assign owners and sponsors to agent identities

- Owners and admins can re-enable or restore an identity; sponsors can't [L14] [L55].
- A sponsor is required when you create an agent identity or blueprint; owners are optional. Owners can be users (including guests) or service principals, never groups. Sponsors can be users (including guests), dynamic-membership groups (security or Microsoft 365) or assigned-membership Microsoft 365 groups. Role-assignable groups and assigned-membership security groups aren't allowed, and the limit is 100 sponsors, no more than 5 of them groups [L55]. The blueprint how-to's shorter wording, that security groups aren't supported, is ambiguous for dynamic security groups [L50]. [C12] (**3P**) overstated both points.
- Identities whose sponsor or owner is disabled, rather than deleted, don't show up as unmanaged [V7] (**3P**).

#### Step 2.7 Grant agent-user permissions to the app that creates them

- Creating agent users needs the `AgentIdUser.ReadWrite.IdentityParentedBy` application permission on the blueprint's app registration, with admin consent. In February 2026 it couldn't be granted in the UI [C13] (**3P**). Learn now documents the UI path: Entra ID > App registrations > the blueprint > API permissions > Add a permission > Microsoft Graph > Application permissions, then Grant admin consent. The blueprint then calls `POST https://graph.microsoft.com/v1.0/users/microsoft.graph.agentUser` with `identityParentId` set to the agent identity's object ID [L53].
- **Roles found on Learn** (this fills the earlier gap):
  - Defender Security for AI settings: Security Administrator or higher [L18]. Runtime-protection policies: an Intune role such as Policy and Profile Manager, or rights to manage endpoint security policies in the Defender portal [L4]. Local-agent inventory under Defender unified RBAC: Security data basics (Read), with Security for AI as the data source [L1].
  - Shadow AI and Local Agents pages: Security Administrator, AI Administrator, Global Reader, Security Reader, Security Operator, Reports Reader, User Experience Success Manager or Intune Administrator [L5] [L6].
  - Connected platforms: the AI Administrator creates the connection, and the source platform's admin creates the credentials [L19]. Agent activity sync: Global Administrator, plus Azure roles on the Application Insights resource and its data collection rule [L73].
  - GSA MCP firewall and Agentic Acquire: Global Secure Access Administrator; the linked Conditional Access policy needs Conditional Access Administrator [L11] [L12].
  - Lifecycle policies: Lifecycle Workflows Administrator or AI Administrator; the default inactivity policy also accepts Agent ID Administrator [L14] [L15].
  - Blueprints: Agent ID Developer or Agent ID Administrator, unless the tenant lets all users create them. Adding a secret or certificate needs Agent ID Administrator, and granting Graph application permissions needs Privileged Role Administrator [L50].
  - Purview for Agent 365: Entra Compliance Administrator, or the Purview Compliance Administrator role group [L87].
  - Streaming GSA logs to Sentinel through diagnostic settings: Entra Security Administrator [L83].

### Phase 3: Inventory and discovery, including local agents and shadow AI

#### Step 3.1 Confirm Security for AI Agents is on in Defender, and connect Microsoft 365

- All Security for AI capabilities sit under one "Security for AI Agents" toggle. The AI Agents sub-tab under Cloud Assets was removed [L16].
- **Steps (Learn, updated 2 Dec)** [L18]:
  1. Onboard to Agent 365, and sign in as Security Administrator or higher.
  2. In the Defender portal, go to Settings > Security for AI > Get started. Onboarding to Agent 365 turns security for AI agents on automatically, and the Enable toggle is on by default.
  3. In the Microsoft 365 connector step, select at least Microsoft Entra ID Management events and Microsoft 365 activities (Microsoft Entra Users and groups is preselected), then select Connect Microsoft 365 and wait for Connected. Without the connector, Copilot Studio alerts and incidents don't appear.
- Local agents onboard separately through MDE (step 1.6), and discovery doesn't need runtime protection [L18].
- Since 2026-07-01, discovery, posture, threat detection, real-time protection and hunting for Copilot Studio and Foundry agents need an Agent 365-eligible licence [L16].

#### Step 3.2 Bring Microsoft-platform agents into the inventory

- **Copilot Studio:**
  - There is one registry entry per environment [C18] (**3P**).
  - A Metadata GUID appears even when an agent doesn't use an Agent ID, so check Entra's "Uses agent identity" column [C18] (**3P**, March). Learn's check is the GUID under Entra Agent ID in the agent's Settings > Advanced > Metadata [L21].
  - Publishing an agent in Copilot Studio may not, on its own, make it appear in the admin center [V9] (**3P**).
- **Foundry:** see step 1.4 for the terms gate and residency [L22].
- **Entra:** blueprints created earlier may not appear in the Agent 365 registry until they are registered; the registration APIs are still supported [L23]. Register them with the Microsoft 365 Agents SDK, with `a365 setup all --agent-registration-only`, or with the Agent Registration API (preview, Graph beta `POST /copilot/agentRegistrations`), which has a batch endpoint for bulk work [L50] [L69].
- Export the inventory with the Graph packages API (step 2.1) [T12] [L67], or select Export on the registry page for a CSV [L70].

#### Step 3.3 Connect third-party cloud platforms (Connected platforms, formerly registry sync)

- **Platforms:** in July, [T6] called Amazon Bedrock, Anthropic Claude, Databricks Genie, Google Cloud Gemini Enterprise Agent Platform and Salesforce Agentforce GA, with Snowflake, Oracle OCI and UiPath "to follow soon". On 6 Nov, Learn listed seven: Amazon Bedrock (Agents Classic and AgentCore), Google Vertex AI, Salesforce Agentforce, Databricks Genie, Anthropic Claude Managed Agents, Oracle Generative AI Agents and Snowflake Cortex. All seven sync agents, Oracle and Snowflake observability is "Coming soon", and UiPath isn't listed [L19]. Third-party cloud agents are no longer discovered through Defender for Cloud connectors [L16].
- **Behaviour documented on Learn** [L19]:
  - sync is manual, with no schedule;
  - credentials are key-based only (as of 6 Nov);
  - agents deleted at the source aren't guaranteed to be removed;
  - observability collection is in Frontier preview and may incur provider charges; Oracle and Snowflake observability is "Coming soon";
  - when the source platform blocks Agent 365's outbound IP addresses, the connection fails with a misleading authentication error.
- **How to connect (Learn)** [L19]: as AI Administrator, go to Agents > All Agents > Connected platforms web part > Manage > + Connect a platform. Enter a name and description, pick the platform, enter the provider values from its guide, validate the credentials and save. Then select Sync agents; nothing syncs until you do. Collect agent observability data is on by default for new connections. If the source restricts network access, allow Agent 365's five outbound IP addresses (part of the `AzureCloud` service tag) first.
- Status conflict: [T6] says GA with a "daily or weekly cadence" (6.1 #5). Secretless authentication and a guided wizard are preview according to [T1] and aren't on Learn yet.
- **Practitioner notes** (**3P**): re-run Sync agents before any review, which Learn now advises too [L19]. The Bedrock guide doesn't cover agents on Lambda, containers or VMs [V9].
- **After connecting:** Defender posture assessment for Bedrock, Gemini, Vertex AI and Anthropic Claude agents is in preview [T4] [T1]. Entra Agent IDs for these agents are rolling out (step 4.4).

#### Step 3.4 Confirm what local-agent discovery covers

- Check the prerequisites in step 1.6 first.
- **Coverage per the support matrix (12–13 Nov)** [L2]:
  - 66 Windows entries, 28 of them with MCP discovery;
  - 59 macOS entries, of which the 7 VS Code extension rows are preview;
  - WSL support is in preview for Claude Code, Codex CLI and GitHub Copilot CLI, with no MCP discovery, and doesn't mean native Linux support.
- Sources give different counts over time: 20, then 35, 50 and 60, plus a third-party "40" whose table has 23 rows. Cite the matrix and its date (6.1 #11).
- **What an inventory entry means** [L1] [L2]:
  - discovery isn't usage: a running process can be enough for an entry, and installing an agent doesn't guarantee one;
  - there is one entry per agent, per device, per account.
- Macs get discovery only [C17] (**3P**), which fits runtime protection being Windows-only [L2].

#### Step 3.5 Hunt with `AgentsInfo`

- `AIAgentsInfo` became `AgentsInfo` on 2026-07-01: the old table stayed accessible only until that date [L84], and Learn now says `AgentsInfo` replaces it [L17]. `AgentsInfo` is backed by the Agent 365 registry [L16] [L1]. Inventory guidance: [L17] (re-read 2026-12-03).
- **Filter to local agents.** `AgentsInfo` holds agents from every platform, so add `where Platform == "LocalAgents"` [L1].
- **Deduplicate.** `AgentsInfo` writes a row on every profile update, and a reinstall can issue a new `AgentId`. Use `summarize arg_max(Timestamp, *) by AgentId`, then `where LifecycleStatus !in~ ("Deleted", "Uninstalled")` [L1] [L17].
- **Compare strings, not booleans.** `autoApprove` and `trustedProcess` (under `RawAgentInfo.localAgentMetadata`) hold the strings "true" and "false", so `tobool()` comparisons silently fail. Compare with `=~ "true"` [V3] (**3P**; Learn agrees [L1]).
- **Survive schema renames.** The `AgentsInfo` reference (updated 13 Oct) lists `AgentName` and a string `AgentId`, while the discovery how-to (3 Nov) queries `Name` and calls `AgentId` a `guid` [L84] [L1]. Read the name with `coalesce(column_ifexists("Name", ""), column_ifexists("AgentName", ""))`. `column_ifexists()` requires a default value as its second argument [L86], so the one-argument form in [C7] (**3P**) won't run. Wrap `AgentId` in `tostring()` before joining it to the exposure graph [L1].
- **Exposure graph.** `ExposureGraphEdges` has no local-agent property, so resolve local agents from `ExposureGraphNodes` first (`NodeLabel == "ai-agent"`, with `LocalAgents` in `NodeProperties.rawData.aiAgentMetadata.platform`), then join on `NodeId` [L1].
- **Tested queries.** Learn now publishes complete queries for the inventory, MCP servers and tools, risky configurations, risky agents on critical devices, and users whose agents reach sensitive assets [L1]. Prebuilt queries are under Investigation & response > Hunting > Advanced hunting > Queries > AI Agents [L17].

#### Step 3.6 Review the Shadow AI and Local Agents pages

- Both pages are Frontier preview. Viewing the Shadow AI page needs Microsoft 365 E5; viewing Local Agents needs E3 [L5] [L6].
- Learn's paths are Agents > Shadow AI [L5] and All Agents > Local Agents (Frontier) [L6]. Select an agent, then Details or Detected devices; blocking is under Security policies (5.4). After Ignite, Local Agents sits under Agent 365 > All Agents > Registry, according to **3P** screenshots [C5]; Learn hasn't been updated since 23 Oct [L6].
- The usage fields stay empty without GSA [L5] [L6], which needs Entra Internet Access, Entra Suite or E7 [L6].
- Risk level, indicators and recommendations for local agents need E7, or Agent 365 plus MDE Plan 2 [L1].
- The registry surfaces unmanaged local agents that Defender, Entra and Intune find [N4]. Agent Map use-case classification is in preview [T1] [N1].
- Open the "Agents without owners" card first [V5] (**3P**). Learn documents the card on the registry page: it filters to shared agents whose creator was deleted, so you can block or delete them [L70].

#### Step 3.7 Add Intune and network inventory

- **Intune:** start inventory now with a properties catalog profile: Devices > Windows > Manage devices > Configuration > Create > New Policy, platform Windows 10 and later, profile type Properties catalog. Add the "Local AI Agent" category and Host process. The first collection can take up to 24 hours; read results in the device's Device Inventory or with Device Query [L79]. [C1] (**3P**) also collects "Platform-specific app ID", which Learn's category table doesn't list.
- **GSA:** in Global Secure Access > Monitor > Generative AI Insights (Security Reader or higher), filter Activity to MCP. Learn calls the Destination URL the unique identifier for an MCP server, because client and server names can change [L82]. MCP logging is preview and needs the GSA client with Internet Access forwarding and TLS inspection, or the GSA integration for Copilot Studio agents [L82]. Stream the `NetworkAccessGenerativeAIInsights` diagnostic category to Log Analytics or Sentinel for longer retention [L83] [C9] (**3P**).
- **GSA prompt logging** covers 11 apps and needs TLS inspection [V1] (**3P**).

#### Step 3.8 Opt in to partner risk signals

- Cyera, Darktrace and Zenity signals appear in the registry once you opt in under Agents > Settings. Microsoft gives no status label [T6]. (unverified: Learn's Agent settings page, updated 23 Oct, has no partner-signal setting [L74].)

#### Step 3.9 Record your blind spots

- Discovery misses devices not onboarded to Defender or Intune, agents not on the support list, server-side scripts that call AI APIs, and personal accounts on unmanaged devices [V1] (**3P**). The same vendor maps four admin surfaces and their blind spots [V1].
- Local MCP servers are invisible to GSA [L11].
- Discovery covers more agent types than automatic Agent ID assignment does [C2] (**3P**).

#### Step 3.10 Hand shadow AI findings to the workflow in section 5

- Section 5 covers triage, blocking, compliance gating, verification and the path to sanctioning an agent.

### Phase 4: Identity (Entra Agent ID)

#### Step 4.1 Inventory the agent identities Microsoft creates for you

- Since May 2026, Copilot Studio has created an Entra Agent ID for every new agent, and the environment-level opt-out is gone [L21]. Copilot Studio's What's new dates this to July [X5] (**unverified**). The PPAC toggle described in [C18] is obsolete [L21].
- Keep the "Microsoft Copilot Studio agent identity blueprint" (`25664c89-cea5-4ab6-b924-a54fd8a19ae0`) enterprise application enabled. If it's disabled, provisioning and environment copy or restore fail with AADSTS7000112. To fix it, a Cloud Application Administrator, Application Administrator or the app's owner opens Entra ID > Enterprise apps > All applications > the blueprint > Properties, sets Enabled for users to sign-in? to Yes, saves and retries [L21]. The Entra page on this blueprint [X12] wasn't read.
- Agents created before May 2026 keep their app registrations until they're migrated. Learn's Copilot Studio page (17 Nov) says Microsoft will migrate them "in a future update" [L21], while the migration how-to (17 Oct) says they're being migrated automatically [L64].
- **Migrate early (preview)** [L64]: a Power Platform Administrator, Dynamics 365 Administrator or Global Administrator, with Power Platform inventory turned on, opens the Power Platform admin center > Actions > Recommendations > Active > "Migrate Copilot Studio agents to Microsoft Entra Agent ID for enhanced agent governance". Migrate a pilot, then small batches. Migration converts the identity in place, keeps the client ID and can be reverted. The API equivalent is `POST https://api.powerplatform.com/copilotstudio/environments/{EnvironmentId}/bots/{BotId}/api/agentidentitymigration/migrate?api-version=2024-10-01`. An agent can pass tests yet fail to answer in Teams if Conditional Access blocks the Teams authentication, so check sign-in logs after each batch.
- Entra's "Recreate Copilot Studio agents" page (5 Nov) is a separate, manual recreate-and-retire path. It finds legacy service principals by the `AgentCreatedBy:CopilotStudio` tag and needs Agent ID Developer or Agent ID Administrator [L63].
- Connector scopes are honored only by the Power Platform connector runtime [L21].
- Renames don't flow to Entra [C18] (**3P**).
- Dataverse agent users with Entra agent identity: roadmap 576843, "Launched" [N5].

#### Step 4.2 Understand the identity objects before you build

- A blueprint produces agent identities. An agent identity can have a linked agent user ("AI teammates" on Learn and in Agent 365, "digital teammates" in the Entra blog) [T3] [C2].
- **Blueprint types and limits:**
  - Endpoint public-client agents must use single-instance blueprints. The mode is fixed at creation, and a single-instance blueprint has no blueprint principal, so no inheritable permissions. Instance modes are in preview [L51]. [C2] (**3P**) said the same.
  - Single-instance identities need tenant enablement, which you confirm with your Microsoft representative; provisioning and authentication are enabled separately [L56]. [V3] (**3P**) said the same.
  - The cap of 250 agent identities per blueprint applies only to non-Microsoft management platforms using app-only permissions; delegated calls and Microsoft platforms (Foundry, Copilot Studio) are exempt. Non-admin users also hit Entra's 250-owned-objects limit, and by default blueprints can use at most 80% of the tenant's resource quota [L54]. [C12] (**3P**) overstated the cap.
- **Agent identities and agent users:**
  - an agent identity's objectId equals its appId, and client secrets can't be added to it [C13] (**3P**). Learn keeps credentials on the blueprint, not the agent identity [L51];
  - there is one agent user per agent identity, and the link can't be changed [L52] [C13].
- Creating an agent user through Graph alone doesn't provision Microsoft 365 capabilities such as a mailbox or Teams presence; Learn says to create the agent through Teams with the Agent 365 SDK [L52] [L53]. [C2] (**3P**) said the same. Learn says agent users "can be assigned licenses", which is often needed for Microsoft 365 resources [L52], but whether the licence terms require one is unpublished (6.2).
- Agent identities can't hold highly privileged directory roles such as Global Administrator, Privileged Role Administrator and User Administrator. They can't join role-assignable groups or administrative units, and some high-risk Graph permissions are blocked for them [L54].
- **Blast radius:** a blueprint credential can mint tokens for every identity built from that blueprint, in every tenant [V7] (**3P**). Disabling a blueprint stops all its identities from authenticating, which makes it a kill switch, and a multi-tenant blueprint can be disabled in all tenants [L51] [L61]. [C12] (**3P**) said the same.

#### Step 4.3 Create blueprints and identities for custom agents

- **Learn's procedure (17 Nov)** [L50]:
  - **Admin center:** Entra ID > Agents > Agent blueprints > New agent blueprint (Preview). Name it on Basics, set owners and sponsors, then Create. The wizard also creates the blueprint principal. Add credentials, identifier URIs and scopes afterwards.
  - **Graph or PowerShell 7:** use a separate public management app, not the agent's runtime client ID, with the delegated permissions `AgentIdentityBlueprint.Create`, `AgentIdentityBlueprint.AddRemoveCreds.All`, `AgentIdentityBlueprint.UpdateAuthProperties.All` and `AgentIdentityBlueprintPrincipal.Create`.
  - **Create:** `POST https://graph.microsoft.com/v1.0/applications/` with `"@odata.type": "Microsoft.Graph.AgentIdentityBlueprint"`, the `OData-Version: 4.0` header and a sponsor. Record both `id` and `appId`.
  - **Credential:** prefer a managed identity as a federated identity credential (`POST /applications/{id}/federatedIdentityCredentials`, audience `api://AzureADTokenExchange`). Secrets and certificates are for testing.
  - **Scope:** if users call the agent, expose `api://{appId}` and a delegated scope.
  - **Principal (multi-instance only):** `POST https://graph.microsoft.com/v1.0/serviceprincipals/microsoft.graph.agentIdentityBlueprintPrincipal` with the `appId`.
  - **Register** the blueprint in the Agent 365 registry (step 3.2).
- **Hands-on findings (3P):**
  - Blueprint creation failed with delegated permissions and worked as an app [C13] (February). Learn's procedure now uses delegated permissions throughout. Its FAQ says create-then-use failures (`400 ... not found`) are more common with app-only permissions, and advises delegated permissions where possible plus retries with backoff [L50] [L54].
  - In the autonomous flow, which uses `fmi_path`, the first-step token can't be reused for another agent identity [C14].
  - A secretless runtime works with `SignedAssertionFromManagedIdentity` [C15]. An Azure-Samples link found in search returned 404 on 2026-12-02.
  - Further walkthroughs: a Graph practice checkpoint [X1] (not read) and the GitHub Copilot for Azure `entra-agent-id` skill [G2] (not read).
- **Inheritable permissions.** The Learn how-to (17 Nov) documents delegated scopes only: `allAllowedScopes`, `enumeratedScopes` or `noScopes` on Graph beta `.../microsoft.graph.agentIdentityBlueprint/inheritablePermissions`. It warns that the public Graph reference defines no application-role payload [L57]. The Learn concept page says both delegated scopes and application roles can be inherited [L58]. [V6] (**3P**) shows an undocumented `appRoleIds` payload for inheritable app-only permissions.
- **Agent 365 CLI (`a365`) practice (3P):**
  - In the Frontier-era CLI, each `a365 setup all` run created a new blueprint, so failed runs left duplicates [C19]. The current CLI reference (15 Oct) says `setup all` "creates or reuses" the blueprint, and `a365 setup all --agent-registration-only` reruns only the registration step [L65] [L50].
  - Re-run `a365 setup permissions mcp` after every `a365 develop add-mcp-servers` [C20]. Learn confirms that order, and says the command needs a Global Administrator and the updated `ToolingManifest.json` [L65].
  - Don't create anonymous dev tunnels [C20] [C19].
  - For local debugging, switch AuthType to ClientSecret and keep only the `AgenticUserAuthorization` handler [C20].
  - To change the messaging endpoint, the current CLI uses `a365 setup blueprint --update-endpoint <url>`; `--endpoint-only` with `--messaging-endpoint <url>` registers a deferred endpoint on an existing blueprint [L65]. [C20] (**3P**) gave `--endpoint-only` and said the limitation was fixed when issue #129 closed on 2026-01-28 [G3].

#### Step 4.4 Extend Agent IDs to local and connected-platform agents

- **Discovered local agents:** preview, starting with GitHub Copilot CLI and Claude Code [N1] [T1]. [T3] says 60 local agent types, naming OpenAI Codex, and [N6] says discovered agents get an Agent ID. Scope your claims to GitHub Copilot CLI and Claude Code (6.1 #10).
- **Connected-platform agents:** rolling out across 11 platforms and completing in December. The guided wizard and secretless authentication are tagged "Preview; capabilities vary by platform" [T1].
- **Microsoft Autopilot agents:** preview [T1] [N1].
- An ID-JAG subject swap to an agent user was shown only as a demo in session BRK344 [C2] (**3P**).

#### Step 4.5 Apply Conditional Access and ID Protection to agents

- **Licence:** E7, or Agent 365 plus Entra P1 or Microsoft 365 E3 [L13].
- **Status:** Conditional Access and ID Protection for agents are GA for delegated-access agents and public preview for agents using their own access (May) [T8].
- **Where Conditional Access doesn't apply** [L13]:
  - when a blueprint gets a Graph token to create agent identities or agent users;
  - to intermediate exchanges at the AAD Token Exchange Endpoint (`fb60f99c-7a34-4190-8149-302f77469936`);
  - when security defaults are on;
  - to API-key access.
- **Where to build it** [L62] [L13]: Entra ID > Conditional Access > Policies > New policy > Assignments > Users, agents or workload identities > What does this policy apply to? > Agents. Include all agent identities, pick individual ones, or select them by custom security attribute. To cover agent user accounts, target agent users there, not Users. Start in report-only mode.
- **Targeting rules** [L13]:
  - "Users" assignments never apply to agent user accounts, and agent users can't be scoped by group membership;
  - policies that target an agent identity or blueprint don't cover the agent's user account;
  - selecting an agent identity doesn't cover on-behalf-of requests.
- An attribute-filtered CA block applies when the agent identity requests its resource token, not at the exchange step [C11] (**3P**; consistent with [L13]).
- Requiring a compliant device for the agent's calls doesn't fit app-only flows; section 4 raises this point against [C10]. Learn documents device-compliance and compliant-network controls only for agent user accounts on managed endpoints such as Windows 365 for Agents, scoped with the Agent execution environments (Preview) condition [L13].
- **Not yet on Learn** (the CA page was last updated on 7 Oct): Conditional Access for assistive agents with the "actions and destinations" option (preview) [T3].
- The "All agent resources" target is on Learn, though not on the CA page: the Disable agent identities page uses it to block users from signing in to agents (Target resources > Resources > Include > All agent resources) [L61] [V5] (**3P**).
- The "Agent execution environments (Preview)" condition is on Learn [L13] [C2], and Conditional Access for Windows 365 for Agents is GA [T3].
- Conditional Access dynamic controls (introduced as "Dynamic Conditional Access" on 19 Oct [N7], not read) and dynamic permissions are in limited preview [N6].

#### Step 4.6 Turn on lifecycle policies

- **Default inactivity policy** [L14]: sign in as Lifecycle Workflows Administrator, AI Administrator or Agent ID Administrator. Go to ID Governance > Lifecycle Workflows > Lifecycle Policies > Agent ID (Preview) > Default Agent Identity Inactivity Lifecycle Policy > Policy Configuration, turn on Enable policy and save. Add fallback notification recipients for identities that have no sponsor or owner. The policy:
  - off until you enable it, and needs no licence;
  - notifies at 60 days, disables at 90 and deletes at 455, and these timings are fixed;
  - sponsors can't re-enable or restore an identity;
  - excluded identities can stay inactive indefinitely;
  - the default policy is always applied last.
- The "60 days" in Microsoft's announcement [T3] is the notification point, not when the identity is disabled [C2] (**3P**). [T3] calls automated lifecycle management GA, [L14] carries a preview banner, and [V5] (**3P**) calls lifecycle policies GA (6.1 #7).
- **Custom lifecycle policies** [L15] carry no preview label (updated 2 Dec). They need E7, or Agent 365 plus Entra P1 or Microsoft 365 E3, and the Lifecycle Workflows Administrator or AI Administrator role [L15].
  - Path: ID Governance > Lifecycle Workflows > Lifecycle Policies > Agent ID > New policy.
  - Rules: periodic reconfirmation (every 30 to 730 days), a minimum number of sponsors, and inactivity monitoring.
  - Actions: disable, soft delete, or disable and then delete after a grace period.
  - The highest-priority matching policy wins, and the default policy always applies last [L15] [L14]. Test with Specific agents in scope first.
- An action center for inactive and ownerless agents is due in December, in preview or private preview [T1] [N1].

#### Step 4.7 Govern access with access packages, sponsors and dynamic permissions

- Entra ID Governance access packages and sponsors for agents were GA at launch [T8].
- Agent ID and access packages for "digital teammates" are in preview [T3], or Frontier preview according to [C2] (**3P**).
- An access package granting `Group.Create` failed with Request_BadRequest [C14] [V6] (**3P**). Learn's FAQ (13 Nov) says a set of high-risk Graph permissions is blocked for agents, "including" `Application.ReadWrite.All`, `RoleManagement.ReadWrite.All`, `User.ReadWrite.All` and `Directory.AccessAsUser.All`, but still gives no complete list. The admin consent workflow also doesn't work for agent permission requests [L54].
- Dynamic permissions for permission remediation: preview [T3], or limited preview [N6]. Learn's overview (19 Nov) says preview, with Microsoft 365 E7 required during the preview. The detection preview covers agent identities in Snowflake only, and task-scoped assignment needs a sign-up [L77].

#### Step 4.8 Collect agent sign-in and audit logs

- **Admin center:** sign in as at least Reports Reader, go to Entra ID > Monitoring & health > Sign-in logs, and filter on Agent type (Agent ID user, Agent Identity, Agent Identity Blueprint, Not Agentic) and Is Agent [L59].
- **Graph** access is beta only. Send the `Prefer: include-unknown-enum-members` header to receive the `agentIdentityBlueprintPrincipal` and `agentIDuser` values [L59] [L60] [V3] (**3P**).
- **Audit logs:** blueprint changes log as application events, agent identity changes as service principal events, and agent user changes as user events. Check `agentType` on `initiatedBy`, `performedBy` and `targetResources`; any value other than `notAgentic` means an agent was involved [L59].
- **Conflicting filter value.** [V3] (**3P**) and Learn's logs page both filter sign-ins with `agent/agentType eq 'AgentIdentity'` [L59]. The Graph beta reference for `agentSignIn` lists only `notAgentic`, `agenticApp`, `agenticAppInstance`, `agentIdentityBlueprintPrincipal` and `agentIDuser` [L60]. Test the filter in Graph Explorer before relying on it (unverified).

### Phase 5: Tool-use and MCP policies

#### Step 5.1 Set the tenant-wide tool policy in Agent 365

- On "Manage plugins, skills, and MCP servers" you allow or block plugins, skills and MCP servers tenant-wide [L7]. The service description adds connectors to this control [L20], but L7 gives no connector procedure. This is GA (S55).
- **Where** [L7]:
  - plugin publisher categories (Microsoft, your organization, certified external publishers): Agents > Settings > Agent and plugin access;
  - who can use one plugin, and Block: Agents > Tools > Plugins;
  - access requests: Agents > Tools > Requests;
  - MCP servers: Agents > Tools > Registry tab > the server > Block or Unblock;
  - single tools, where supported: the server's Tools tab > Enabled or Disabled toggles > Save.
- **What a block does and doesn't do** [L7]:
  - Plugin governance and MCP governance are separate: blocking a plugin doesn't block its MCP servers.
  - Blocking an MCP server can break every plugin that depends on it, and those plugins stay unusable until the server is unblocked.
  - Blocking doesn't disable the underlying API or endpoint outside the governed path.
- **Per-tool control** is "rolling out to tenants" for specific MCP server types only. Servers without tool discovery can only be blocked whole [L7].
- Approving an MCP request needs AI Administrator or Global Administrator. Approve under Agents > Tools > Requests (preview), then grant the Entra consent the server needs; agent builders see it only after consent. Approved servers can take up to 30 minutes to appear in every Copilot Studio environment [L7].
- One plugin approval applies across Copilot Chat, Cowork, Code and Autopilot, so scope plugins to groups [V5] (**3P**).
- Power Platform connectors governance is "in progress" [T10]. The Tools Registry isn't in GCC [L20]. A vendor analysis titled "Microsoft puts tool-level governance on MCP servers" (2026-11-18) [X2] wasn't read.

#### Step 5.2 Standardize on Work IQ MCP and the MCP Server for IT Admins

- The per-app Microsoft 365 MCP servers (Copilot, Calendar, Mail, SharePoint, OneDrive, Teams, User and Word) are legacy, kept for testing and backward compatibility. Use Work IQ MCP, a single endpoint with 10 generic tools [L24]. That they were "formerly called Agent 365 tooling servers" comes from a third-party post [X3] (unverified); L24 doesn't say so, and the old name survives only in its URL. Defender docs still say "Agent 365 Tooling Servers (WorkIQ and Custom MCP)" [L8].
- Work IQ governance controls are "In preview" [N1]. Granular MCP policies are on roadmap 570671 for preview in November 2026 and GA in January 2027 [N5]; a third-party recap says GA [X4] (**3P, unverified**).
- **MCP Server for IT Admins** [G1] [T3]:
  - Move clients from `https://mcp.svc.cloud.microsoft/enterprise` to `https://mcp.svc.cloud.microsoft/admin`. The old endpoint is deprecated, with "a few months" to migrate.
  - Scope per the README is to read and manage Entra and read Intune, with no mention of Purview. [T3] says Entra, Purview and Intune (6.1 #19).
  - Limits: 100 requests per minute per user; public cloud only; no Dynamic Client Registration (step 2.5).
  - CIMD support for third-party clients is "coming shortly".
- Restrict who can use the `/admin` endpoint with Assignment required? in Enterprise applications [G1], and audit it in the Graph activity logs [V5] (**3P**). Clients still using the old `api://e8c77dc2-69b3-43f4-bc51-3213c9d915b4/.default` or `MCP.*` scopes must be removed and re-added with the `/admin` URL [G1].

#### Step 5.3 Govern Copilot Studio MCP tools with Power Platform data policies

- Copilot Studio MCP tools fall under Power Platform data policies, which can block a whole server but not individual tools. An agent's Data & tools tab is read-only and isn't filled in for every agent [V4] (**3P**).

#### Step 5.4 Register your own MCP servers (BYO MCP, public preview)

- Check the prerequisites in step 1.7.
- Four auth types are listed: NoAuth, APIKey (in a header or the query string), ExternalOAuth and EntraOAuth [L10]. This resolves an earlier note that only three were listed (6.1 #25).
- **Order** [L10] [L7]:
  1. The developer registers the server with `a365 develop-mcp register-external-mcp-server`, passing `--server-name`, `--server-url`, `--publisher`, `--description`, `--auth-type` and `--tools`, or a JSON file with `-f <file.json>`.
  2. Optionally, `a365 develop-mcp evaluate --server-url <url>` scores the tool schemas locally. It needs no admin role and sends nothing to Microsoft.
  3. An AI Administrator or Global Administrator approves it under Agents > Tools > Requests (preview), then grants the Entra consent.
  4. Builders add it in a supported client; Copilot Studio may ask for a one-time connection.
  5. Monitor gateway calls with `CloudAppEvents | where ActionType == "ExecuteToolByGateway"`.
  6. To retire it, delete it under Agents > Tools > Registry. Deleting doesn't shut down the remote service or revoke its credentials.
- **Supported clients:** Copilot Studio, VS Code, Claude Code and GitHub Copilot CLI. "Azure AI Foundry" and Microsoft 365 declarative agents aren't supported [L10].
- **Preview limits** [L10]:
  - server versions can't be republished during the preview;
  - per-tool blocking is planned;
  - gateway blocking applies only to calls routed through the Agent 365 Tooling Gateway.

#### Step 5.5 Route tool traffic through a gateway (preview)

- **Tools Gateway** [L9]: connect Azure AI Gateway or LiteLLM.
  - Only a Global Administrator can connect a gateway; an AI Administrator can't connect Azure AI Gateway.
  - There is one consent per tenant.
  - Defender and Purview protection needs the AI Gateway tier of API Management and a delegated user token; app-only calls aren't supported.
  - LiteLLM is third-party and not supported by Microsoft. Connect it under Agents > Settings > Gateways > LiteLLM Gateway > Connect gateway, with a name, URL and API key. Defender protection for its tool calls also needs an Entra app registration [L9].
  - After you connect a gateway, its servers appear under Agents > Tools within a few minutes; filter by source [L9].
- **Azure API Management integration** began rolling out on 30 Sep [T10]. Learn's page (preview, updated 28 Oct) adds the following [L76]:
  - Consent: Agents > Settings > Gateways > enable Azure API Management service and AI Gateway. This gives Agent 365's app-only identity the "A365 MCP Gateway Policy Operator" Azure role at tenant level.
  - Tiers: v1 tiers aren't supported. v2 tiers give inventory and server block or unblock. Only the AI Gateway tier adds tool-level blocking, tool activity observability and tool threat protection, and only for servers with a static allowed-tools list.
  - Enforcement: a blocked server returns HTTP 403 `AccessBlockedByGateway` through a managed `return-response` policy. A blocked tool returns HTTP 200 with a JSON-RPC error that tells the agent not to retry.
  - Agent 365 doesn't route agents through the gateway. Developers must point agents at the gateway endpoint, and you must block direct access to the server yourself.

#### Step 5.6 Enforce MCP at the network with Global Secure Access

- **MCP firewall** (preview; needs Entra Internet Access) [L11]:
  - It covers Streamable HTTP and SSE only: no stdio, remote servers only.
  - JSON-RPC batches aren't inspected.
  - Configured primitives aren't shown again in the UI; verify them through Graph.
  - It needs TLS inspection and the GSA client on Entra-joined or hybrid-joined devices.
  - After you enable the Internet Access profile, its forwarding rules can take up to 15 minutes to reach clients. Check them in the client's Advanced Diagnostics > Forwarding Profile tab.
- **Configuration order** [L11]:
  1. Enable the Internet Access traffic forwarding profile and assign users.
  2. Configure TLS inspection.
  3. Install the GSA client and confirm traffic is forwarded.
  4. As Global Secure Access Administrator, go to Global Secure Access > Secure > MCP policies (Preview) > Create policy. Set a default action, then add rules for servers, tools or other primitives, protocol versions and methods.
  5. Link the policy to a security profile: Global Secure Access > Secure > Security profiles > Link policies > Link a policy > Existing MCP policy.
  6. As Conditional Access Administrator, create a Conditional Access policy that targets All internet resources with Global Secure Access, with Session > Use Global Secure Access Security Profile.
  7. Test from a managed device, then confirm in Global Secure Access > Monitor > Traffic logs and Generative AI Insights.
- **Field notes** (**3P**) [C8]:
  - A rule that mixes primitive types raises "This rule contains multiple primitive types, which cannot match the same MCP request" and never matches. Give each primitive type its own rule.
  - A Block default hides broken Block rules. Check that the rule name appears in the logs, or briefly flip the default to Allow. A blank "Policy rule name" in the logs means the fallback action decided.
  - URL matching is exact: a rule for `api.individual.githubcopilot.com/mcp/readonly` missed VS Code's call to `api.githubcopilot.com/mcp/`.
  - If the TLS inspection default is Bypass, MCP rules silently never fire.
  - An auto-created bypass rule at priority 65000 exempts the Education, Finance, Government and Health & Medicine categories.
  - Where security profiles overlap, the lower priority number wins.
  - Learn mentions neither the mixed-primitive error nor the category bypass [L11].
- **Agentic Acquire** forwarding policy [L12]:
  - It works on Windows and Mac only, with minimum client versions in step 1.6.
  - To turn it on, a Global Secure Access Administrator goes to Global Secure Access > Connect > Traffic forwarding > Internet Access policies > View, selects Create Agentic Acquire (or its toggle), then turns off the Custom Acquire and Default Acquire policies.
  - Acquiring traffic doesn't allow or block it; pair it with a cloud firewall or other policies.
  - Rule changes take 10–20 minutes to reach clients.
  - DNS isn't acquired, and end-to-end QUIC forwarding isn't supported in the wildcard preview.
  - Its status is disputed: GA or preview (6.1 #6).
- **Other network controls:** agent type-aware network controls for local agents, GSA "Local agents" and "Unsanctioned agents", and adaptive access are all in preview [T3] [N1].
- Local stdio MCP servers are invisible to the MCP firewall [C17] (**3P**) [L11].

#### Step 5.7 Turn on Defender real-time protection for cloud agents, and migrate Copilot Studio before 23 Dec

- **Prerequisite:** security for AI agents with the Microsoft 365 app connector (step 3.1) [L8].
- **Where to configure it:** in the Defender portal, Settings > Security for AI > Policies & rules > Real-time protection. A built-in Default rule audits all agents, and blocking needs a custom rule. Select Create rule and set its status, name and description. Then set the scope (all or specific agents) and any exclusions, pick the detection types, and select Create [L8]. Block rules from before 1 July stopped blocking unless they were redefined there [L16].
- **Coverage** [L8]:
  - Foundry agents (preview) and Copilot Studio agents (preview: tool invocations only, standard-harness agents only).
  - Agent 365 Tooling Servers (GA).
  - "Unsafe email domain" is checked only at the tool-request point.
  - Rule exclusions list only agents that have an Entra agent ID.
- **Copilot Studio migration** [L8]:
  - Automatic tenant-level onboarding began rolling out in public preview on 22 Nov.
  - The legacy onboarding retires on 23 Dec 2026, and its blocking settings don't migrate. Before that date, disable it under Settings > Security for AI > Get started > Copilot Studio and recreate your Block rules.
  - After 23 Dec, agents without an enabled blocking rule run in audit mode.
- **Alerts:** rule alerts (audit and block) were replaced by behaviors in `BehaviorInfo`; near-real-time detection alerts are unchanged [L16] [L8].
- **Prompt evidence:** for cloud agents, alert snippets are on by default and redact sensitive data and secrets. Turn them on or off under Settings > Security for AI > Prompt evidence collection [L8].

#### Step 5.8 Pilot Defender runtime protection for local agents on Windows

- **Working position:** announced as GA, documented as preview (6.1 #1); the MDE pages still said Preview on 20 Nov [L3] [L4]. Intune's What's new (service release 2610, week of 26 Oct) calls the Intune endpoint-security template for these settings GA and adds an "AI agent runtime inspection" setting [L80]. Pilot in Audit, and prove blocking with tests, not alert titles.
- **Coverage:**
  - Agent-native: Claude Code, GitHub Copilot CLI, the GitHub Copilot app, Claude Desktop (Code), and the VS Code GitHub Copilot and Claude Code extensions [N1].
  - Network-based: OpenClaw, Ollama Desktop, ChatGPT Classic and ChatGPT Desktop (Chat) [N1].
  - The Learn matrix lists 6 agent-native and 4 network-inspection agents under "Windows (preview)" [L2].
  - Codex CLI isn't in the runtime tables, so don't promise runtime blocking for it (6.1 #2).
- **Limits:** Windows only [L2]. Intune's settings catalog added macOS "AI Agent Network Inspection" and "AI Agent Protection" settings in the week of 16 Nov [L80], but the support matrix (13 Nov) lists no macOS runtime support, so macOS runtime protection is unverified. Network inspection doesn't cover agents that use certificate pinning or HTTP/3 [L3] [L2].
- **Known issues** [L3]:
  - Audit-mode alerts may be titled "blocked".
  - "Claude Code might continue processing a tool response even when AI agent runtime protection is configured in Block mode".
  - Inspecting a tool's response can't undo an action the tool has already completed.
- **Deployment** [L4]:
  - Microsoft's order: audit on a few devices where agents run, review alerts for one to two weeks, roll audit out widely, then switch chosen device groups to Block.
  - One device: in elevated PowerShell, run `Set-MpPreference -AiAgentProtection Audit` (agent-native inspection) and `Set-MpPreference -AiAgentNetworkInspection Audit` (network inspection); use `Block` or `Disabled` as needed. Check with `Get-MpPreference | Select-Object AiAgentProtection, AiAgentNetworkInspection, PromptEvidenceCollection`, where 0 is Disabled, 1 is Block and 2 is Audit. Close and reopen terminals before you start the agent.
  - Intune: Endpoint security > Antivirus > Create policy > Windows > profile "Microsoft Defender AI agent runtime protection". Both inspection settings default to disabled.
  - Defender portal: Endpoint security policies > Windows policies > Create new policy > Windows > template "Microsoft Defender AI agent runtime protection". For devices under MDE security settings management that aren't enrolled in Intune, assign Entra device groups; user targeting isn't supported.
  - Validate with Microsoft's AI agent runtime protection demonstration on a test device [L4] [L3].
  - Intune-based deployment was in preview on 28 Oct [T13]; see the What's new note above.
  - The Defender portal policy wizard doesn't support Intune scope tags or assignment filters, and MDE security-settings-managed devices must be targeted as device objects [C7] (**3P**).
  - The network-inspection setting shows a misleading "AI Agent protection is enabled in audit mode" label [C1] (**3P**).
- **Proof gates** [C7] (**3P**): the guide sets out four. The first two are policy assignment and check-in, then the effective setting on the device (in the Defender portal under Configuration management > Effective settings, or with `Get-MpPreference` locally). The other two are in the article; the research text was truncated. Learn's own check is the same: the device page > Configuration management > Effective settings, confirming each value and its configuration source [L4].
- For prompt evidence, see step 6.3.

#### Step 5.9 Contain approved local agents with MXC

- MXC has been GA since 2026-10-07, and Windows 365 support for MXC is GA. The MicroVM backend is experimental, and only Windows process containers produce activity reports [N2]. Learn's MXC pages agree that Windows Sandbox, MicroVM and Hyperlight are experimental, and list the v1.0 Windows backends as ProcessContainer, IsolationSession and WSLc [L89].
- **Which agents:** MXC applies only to agents that adopt it, starting with GitHub Copilot CLI and Codex CLI [T2]. Claude Code, Box and Perplexity "will be releasing support for MXC" [N2].
- **Modes:** Learning and Permissive modes have a disputed status (6.1 #20) and are limited to process-contained workloads that use the MXC SDK [N3]. Learn documents Learning Mode for Windows ProcessContainer workloads [L88].
- **Intune management:**
  - It's headed "Configure MXC with Intune (Private Preview)" [N3], and Learn's MXC overview (2 Dec) also says Intune configuration of MXC policies is in private preview, with support varying by agent [L88]. Check that the native policy is available in your production management tenant [N3].
  - On 7 Oct, the Intune policy for MXC process containers "will soon be available" [N2] (6.1 #4).
- On 7 Oct, Entra's ability to tell agent activity from user activity was "coming soon" [N2].
- A process sandbox is weaker than a VM [V2] (**3P**). Windows Server 2028 with Execution Containers is in an early access program [N1].

### Phase 6: Data protection

#### Step 6.1 Apply Purview to agent interactions

- GA at launch: Purview DLM, Communication Compliance, eDiscovery, DSPM AI observability, Insider Risk Management and DLP for agents [T8]. Purview audit and eDiscovery for agents, DLM, Communication Compliance, DSPM, Insider Risk Management, sensitivity labels for agents and DLP aren't in GCC [L20].
- Licensing is ambiguous: "Audit logs and eDiscovery for agent activity" appears in both the free and the licensed lists [V8] (**3P** reading of [X17]). The service description (25 Nov) lists audit and eDiscovery as a core capability, not a premium one, and not in GCC [L20].
- **Configuration (Learn, updated 25 Jun)** [L87]:
  - Sign in as Entra Compliance Administrator, or as a member of the Purview Compliance Administrator role group. Start at DSPM > AI observability; DSPM (classic) doesn't support Agent 365.
  - Every new agent instance is covered automatically by audit, data classification and the Compliance Manager AI assessments.
  - For DLP, Insider Risk Management, Communication Compliance, eDiscovery and retention, add the agent instance to policies as you would a user. DLP also accepts a security group that contains agent instances.
  - DLP can block or audit agent-to-human and human-to-agent interactions in Teams, OneDrive, SharePoint and email. The agent doesn't know it was blocked, so its owner has to watch the policy.
  - In Insider Risk Management, use the Risky AI usage template. In eDiscovery, search the agent's mailbox with Type > Contains any of > Copilot activity.
  - Content that Agent 365 creates doesn't inherit sensitivity labels. A label that encrypts must grant the agent instance VIEW and EXTRACT; granting all users in the organization isn't enough.

#### Step 6.2 Extend DLP to Foundry prompts, network traffic and, later, local agents

- Purview runtime DLP for agent prompts in Foundry is in preview, and Purview data risk signals in the Foundry Control Plane are GA [N4].
- Network DLP (Purview plus GSA) for human and on-behalf-of agent traffic is GA [T3] (**single-source**).
- On the gateway path, Defender and Purview protection needs the AI Gateway tier and a delegated user token (step 5.5) [L9].
- Copilot DLP for unlabelled grounding content is due in public preview in January 2027 [T5] [N6].
- Purview DLP for local agents: sources conflict, so plan for public preview in January 2027 (6.1 #3). Its licensing is unpublished [T5] [V5].

#### Step 6.3 Decide on prompt evidence before the default flips

- **Local agents** [L3]:
  - Prompt evidence collection sends prompts and tool-call arguments to the cloud: "This content is sent in its original form, without redaction."
  - Evidence can appear in alerts and is kept under Defender XDR retention.
  - An upcoming platform release turns collection on by default, but settings you configure explicitly win.
  - Collection needs the October 2026 AV platform and engine [L4].
  - Set it with `Set-MpPreference -PromptEvidenceCollection $true` (or `$false`), or with the Prompt Evidence Collection setting in the Intune or Defender portal template. A managed policy beats a local preference, and `Remove-MpPreference -PromptEvidenceCollection` clears only the local one [L4].
- Get privacy sign-off before you enable prompt evidence [V2] (**3P**).
- **Cloud agents:** alert snippets redact sensitive data and secrets [L8].

#### Step 6.4 Plan for observability retention and residency

- **Agent 365 observability data** [L26]:
  - It is kept for 30 days, then deleted.
  - Agent 365 isn't yet a Core Online Service, and Microsoft is "actively working" on that classification.
  - Advanced Data Residency isn't supported.
  - EU Data Boundary commitments are honored, but some service-generated data may be stored in the EU or the US.
- Foundry residency and the countries with a terms gate are covered in step 1.4 [L22] [L26].
- To keep data beyond 30 days, see step 7.6.

### Phase 7: Monitoring and response

#### Step 7.1 Hunt and alert in Defender XDR

- **Tables:** `AgentsInfo` for inventory (step 3.5); `BehaviorInfo` and `BehaviorEntities` for real-time protection audit and block events; `CloudAppEvents` for Agent 365 observability data such as tool invocations; `AlertInfo` and `AlertEvidence` for alerts; and `ExposureGraphNodes` and `ExposureGraphEdges` for reach [L85] [L16] [L1]. For Foundry, threat detection covers published agents only [L85].
- **Reading alerts** [L3] [L4]:
  - Runtime protection raises "Suspicious AI prompt injection" alerts: Informational in Audit mode, and Critical, High, Medium or Low in Block mode.
  - Read Audit-mode alerts carefully; their titles may say "blocked".
  - Don't promise that a Block stops Claude Code mid-flow.
  - Inspecting a tool's response can't undo an action that has already completed.
- **Gap:** no custom detection rules. Learn's sample hunting queries are listed in step 3.5.

#### Step 7.2 Track risk: registry risk flags, partner signals, Dynamic Agent Risk and Perception

- Registry risk flags are GA [T8]. Partner risk signals from Cyera, Darktrace and Zenity are opt-in [T6].
- **Dynamic Agent Risk** is in preview, and in expanded limited preview within Microsoft Perception [T1]; [N6] says "Available in preview".
  - It surfaces in the admin center, Defender, Entra and Purview [T1], plus Intune [N1].
  - Purview signals feed it, under the name Unified Agent Risk score (public preview) [T5].
  - Partner signals via Sentinel (Check Point, Cyera, Darktrace, Zenity) are "the planned flow" [N1].
- **Microsoft Perception** is GA [N6] [N1].
  - Secure AI agents and playbooks are in private preview [N1]. The Risk Reduction Agent is in public preview and the Web App Pen Test Agent in preview [N6].
  - Perception AI Readiness Initiatives, including agent discovery and governance, enter preview in January 2027 [N6] [N1].
  - The Book of News says GA includes "the agents and playbooks announced in July" [N1]; the July announcement wasn't read.

#### Step 7.3 Respond to identity attacks on agents

- New Defender detections catch device-code phishing of a GitHub account to misuse GitHub Copilot CLI, with automatic account disable and session revocation. Microsoft gives them no label and lists no prerequisites [T4].
- A third-party post lists these prerequisites: Microsoft 365 E5, Defender for Office 365 Safe Links click tracking, the Defender for Cloud Apps GitHub connector and GitHub Enterprise Managed Users [C17] (**3P, unverified**).

#### Step 7.4 Use the registry's and Entra's response actions

- Registry lifecycle actions (block, unblock, delete, reassign owner) are GA [T8].
- Post-Ignite **3P** screenshots show an Access tab for local agents with Block agent (Intune), Change device status (Preview), Restrict network traffic (Preview, GSA) and Isolate agent (MXC) [C5]. The Learn pages are unchanged since 23 Oct [L5] [L6].
- Disabling a blueprint stops every identity built from it from authenticating [L51] [C12].
- **Entra actions (Learn)** [L61]: Entra ID > Agents > Agent identities > Disable, or Agent blueprints > Disable, or Disable in all tenants for a multi-tenant blueprint. The same page gives Conditional Access policies that block all agent identities, all agent users, or users signing in to agents. Deleting and restoring agent identity objects works only through Graph or Entra PowerShell, not the admin center, and soft-deleted objects can be restored for 30 days [L54].
- A blueprint credential can mint tokens for every identity built from that blueprint, in every tenant [V7] (**3P**).

#### Step 7.5 Monitor MCP and network enforcement

- **MCP firewall logs** [C8] (**3P**): check that the rule name appears in the logs. A blank "Policy rule name" means the fallback action decided. Learn's places to look are Global Secure Access > Monitor > Traffic logs (Reports Reader or higher) and Generative AI Insights filtered to MCP (Security Reader or higher) [L11].
- Use Generative AI Insights and the `NetworkAccessGenerativeAIInsights` export [L82] [L83] [C9] (**3P**).
- For BYO MCP servers behind the Agent 365 Tooling Gateway, hunt `CloudAppEvents` for `ActionType == "ExecuteToolByGateway"` [L10].
- Audit use of the MCP Server for IT Admins in the Graph activity logs [V5] (**3P**).

#### Step 7.6 Keep agent activity longer than 30 days

- Agent 365 keeps observability data for 30 days [L26].
- **Agent activity sync** (Learn's name for continuous export of traces to Application Insights) is in preview, per Learn on 17 Nov [L73]. [T1] gave no status and its Learn link pointed to a review branch; [V3] (**3P**) said GA and advised treating export as mandatory because of the 30-day retention.
  - Licensing: free for first-party agents; third-party agents need Agent 365 or E7.
  - Roles: Global Administrator in the admin center; Contributor or Owner on the Azure scope; Owner, User Access Administrator or Role Based Access Control Administrator on the data collection rule.
  - Steps: create Application Insights with Enable OTLP support, and copy its traces endpoint (it ends in `/streams/Microsoft-OTLP-Traces/otlp/v1/traces`). Give the `Agent365Observability` service principal (sometimes shown as `maven-prod`) the Monitoring Metrics Publisher role on the data collection rule. Then go to Agents > Settings > Agent activity sync > Set up storage, paste the endpoint, run Test connection and save.
  - Query `OTelSpans` in Logs. You can have up to 10 syncs, and Azure Monitor charges apply [L73].
- Agent sign-in and audit logs are in Graph beta (step 4.8). Prompt evidence follows Defender XDR retention [L3].

#### Step 7.7 Bring the signals into Sentinel

- Partner risk signals via Sentinel are planned [N1].
- **GSA to Sentinel (Learn)** [L83]: as Entra Security Administrator, go to Entra ID > Monitoring & health > Diagnostic settings > Add diagnostic setting. Send `NetworkAccessGenerativeAIInsights`, and `NetworkAccessTrafficLogs` if you want the traffic workbooks, to the Sentinel workspace. Then install the Global Secure Access content hub solution; its MCP Servers Dashboard and Network Traffic Insights workbooks use those tables. [C9] (**3P**) recommends the same export.
- **Gap:** Sentinel connectors and analytics rules for Agent 365 registry data, the Defender agent tables and Entra agent logs aren't covered.

#### Step 7.8 Track adoption, value and cost

- The Agent 365 Dashboard is GA [T6]. Usage and activity insights for Microsoft agents need no Agent 365 licence, though Viva Insights keeps its 50 Copilot licence minimum [N1] [T1]. Viva roadmap items are lagging (S14) [N5].
- **Business Analytics** is a Frontier preview. It opens to tenants with one or more Copilot licences by mid-December, down from 50 at launch [T11]. The roadmap says GA in December [N5] (6.1 #9).
- **Cost Management** covers Code and Copilot Managed Runtime, and Cowork and Work IQ spend [T10] [T6]. Cost views for Cowork arrive in November, and cost views for agents and budget delegation in December [T11]. Roadmap 577834 still shows "In development" [N5]. Cost Management isn't in GCC [L20].

### Phase 8: Operating model

#### Step 8.1 Write the policy before the templates

- Write a BYOAI policy, then build two templates: "Recommended" and "Enhanced" [C10] (**3P**; that guide's menu paths are out of date).
- Learn's model differs (updated 23 Oct): Microsoft supplies a locked default template, and you add custom templates of Entra policies under Agents > Settings > Templates > Add a New Template. The default covers Purview audit, DSPM, the Compliance Manager assessment, ID Protection, network visibility, lifecycle management, SharePoint controls, and Defender real-time protection and hunting. Custom security attribute policies need the Attribute Assignment Administrator role, applying custom Entra policies needs an Agent 365 licence, and template edits apply only to new activations [L91].

#### Step 8.2 Pilot for 30 days on developer workstations

- Run discovery first, then containment and compliance, then Defender in Audit, then controlled enforcement [V2] (**3P**; statuses as of 21 Nov).

#### Step 8.3 Gate every enforcement change on proof, not portal labels

- Use the working positions in 6.1, the proof gates in step 5.8 [C7] (**3P**), and the test procedure and timings in 5.6.

#### Step 8.4 Keep humans in the loop from hunt to enforcement

- Defender's local-agent state isn't a dynamic-group attribute, so a device group built from hunt results goes stale. Re-run the hunt and review the group's membership. Don't fully automate the chain from hunt to group to enforcement [C7] (**3P**).

#### Step 8.5 Set a review cadence

- **Before any review:** re-run Sync agents [V9] (**3P**). Learn confirms that sync is manual and that deletions aren't reliably reconciled, and now advises re-running Sync agents before reviews that depend on current registry data [L19].
- **Ownerless and inactive agents:** start with the "Agents without owners" card on the registry [L70] [V5], apply lifecycle policies (step 4.6), and use the action center once it ships [T1] [N1].
- **Monthly:** review the MSI product codes in software compliance lists. The author expects the codes to change with upgrades [C1] (**3P**).

#### Step 8.6 Run multi-tenant operations from All tenants > Agents

- Multi-tenant agent management is in public preview and works through GDAP or Entra Tenant Governance [T6] [L72]. Sign in to the governing tenant and select All tenants > Agents. From there you can install an agent in all or selected governed tenants, block it across them, or act on one tenant from the details pane. Status is per tenant, so check which tenant is selected before you act [L72]. Desired-state configuration and cross-tenant AI cost management are in public preview, and tenant switching is GA [T9] (research).

#### Step 8.7 Watch statuses and deadlines

- Don't use the Microsoft 365 roadmap as a status source for Agent 365 (6.1 #24) [N5]. Re-check the open questions in 6.6 against Learn.
- **Deadlines:**
  - 23 Dec 2026: Copilot Studio legacy onboarding retires (step 5.7) [L8].
  - "A few months" from 17 Nov: migrate MCP clients from `/enterprise` to `/admin` (step 5.2) [G1].
  - An upcoming AV platform release will turn prompt evidence on by default (step 6.3) [L3].
  - Other dated and undated commitments are in 7.11.

---

## 5. Shadow AI workflow

Here, "shadow AI" means unsanctioned local agents and AI apps on endpoints. Discovery is GA (S24). The admin-center pages are Frontier preview (S26, S27), and the blocking options are narrow and mostly preview. Steps refer to the runbook in section 4.

### 5.1 Workflow at a glance

```mermaid
flowchart TD
    D["1 Detect<br/>MDE discovery, AgentsInfo, Shadow AI and Local Agents pages"]
    T["2 Triage<br/>risk level and indicators, GSA usage, blockable or not"]
    Q{"3 Sanctioned?"}
    S["4a Sanction<br/>Agent ID preview, MXC, runtime protection in Audit"]
    B["4b Block or gate<br/>Intune block, software compliance plus CA, GSA controls"]
    V["5 Verify<br/>real policy names, effective settings, timed tests"]
    M["6 Monitor<br/>re-run hunts, review device groups and app lists"]
    D --> T --> Q
    Q -->|yes| S
    Q -->|no| B
    S --> V
    B --> V
    V --> M
    M -.->|repeat| D
```

### 5.2 Detect and triage

1. **Detect.** Onboard endpoints (step 1.6), confirm coverage (step 3.4), hunt `AgentsInfo` (step 3.5) and review the Shadow AI and Local Agents pages (step 3.6). Add Intune and GSA inventory (step 3.7), and record your blind spots (step 3.9).
2. **Triage.** Risk level, indicators and recommendations for local agents need E7, or Agent 365 plus MDE Plan 2 [L1]. Usage fields appear only with GSA [L5] [L6]. Dynamic Agent Risk is in preview (S54). Before promising enforcement, check whether the agent can actually be blocked from the console (5.4).

### 5.3 Decide

- Decide against a written BYOAI policy (step 8.1).
- **Sanctioned agents** take the 5.5 path: an Agent ID (preview), MXC containment, runtime protection and tool policies.
- **Unsanctioned agents** take the 5.4 options.

### 5.4 Block or gate: options and limits

| Option | What it does | Status | Limits | Sources |
|---|---|---|---|---|
| Block from the Shadow AI page ("A365 - Block OpenClaw") | Agents > Shadow AI > the agent > Security policies > Block > Apply Policies creates an Intune policy that blocks common ways of running OpenClaw [L5] | Frontier preview page | OpenClaw only, on Intune-enrolled managed Windows devices only; needs Microsoft 365 E5 or E7; not in GCC. [V1] (**3P**) says "only OpenClaw is blockable", which matches [L5] but not [L6] | [L5] [L20] [V1] |
| Intune "Local AI Agent Baseline - OpenClaw (Preview)" | Adds two firewall rules that block outbound TCP from Node.js executables, and sets two WSL settings | Preview | The rules cover `%ProgramFiles%\nodejs\node.exe` and `%LOCALAPPDATA%\Programs\node\node.exe` [L78]; [C4] (**3P**) gave the second path as `%LOCALAPPDATA%\nodejs\node.exe`. They can break other Node.js tooling on developer machines: Learn warns that the baseline may block processes other than OpenClaw and may not block every way of running it [L78] [L6]. Learn lists "Allow WSL1" and "Allow the Windows Subsystem For Linux" with a baseline default of "Enabled", yet says the baseline restricts WSL, and [C4] contradicts itself on WSL too, so pilot first | [L78] [T2] [C4] |
| Block from the Local Agents page | All Agents > Local Agents (Frontier) > the agent > Security policies > Block agent > Apply Policies. Blocks Gemini CLI and six VS Code extension agents; the extensions are blocked through a VS Code extension policy (the allowed-extensions list) [L6] | Frontier preview page | Claude Code, Codex CLI and Desktop, Cursor, GitHub Copilot App and CLI, Windsurf, Warp and others are detect-only. "Node.js–based agents share a single run type, so blocking one blocks them all": this covers OpenClaw, QClaw, Claw/Nanobot and Gemini CLI, and unblocking one unblocks all [L6] | [L6] |
| Registry Access tab (after Ignite) | Block agent (Intune), Change device status (Preview), Restrict network traffic (Preview, GSA), Isolate agent (MXC) | Seen only in **3P** screenshots; not on Learn on 2026-12-03 (unverified) | Claude Code blocking is unconfirmed (6.1 #17). [C5]'s headline says 40 agents but its table lists 23; its own table says Claude Code blocking is "Not Available", contradicting its screenshot; the tenant type isn't stated | [C5] |
| Intune software compliance policy for unsanctioned agents | Makes a device with restricted apps noncompliant; a CA policy requiring compliant devices does the blocking | Public preview | Matches app identifiers (MSI product code, Store package full name), not agent identities. Editor extensions, npm packages and standalone executables can't be selected during the preview. The whole device becomes noncompliant even when the agent isn't running, and one agent may need several restricted entries [T2] [T14]. No report-only mode [C1] (**3P**). Licensing unpublished; no Learn article on 18 Nov [C1] (**3P**), and no entry in Intune's What's new on 1 Dec [L80] | [T2] [T14] [C1] |
| Agent-aware compliance ("Mark Windows devices noncompliant when prohibited AI agents are discovered") | Compliance driven by discovery; OpenClaw is the example | In development | [V2]'s "in development" claim (**3P**) is confirmed on [L27] | [L27] [V2] |
| GSA controls for local and unsanctioned agents | Agent type-aware network controls | Preview | Local MCP servers are invisible to GSA [L11] | [T3] [N1] |
| Defender runtime protection | Inspects and can block agent tool use at runtime | Announced GA, documented preview | Windows only; see step 5.8 | [N1] [L3] |
| MXC containment and isolation | Execution limits for approved agents | MXC GA; Intune containment conflicting | Only for agents that adopt MXC; see step 5.9 | [N2] [T2] [N3] |
| macOS controls | Allowed and denied binaries | No status recorded | Supervised Macs on macOS 27 or later only. Macs get discovery only [C17] (**3P**) | [T2] |
| Purview DLP for local agents | DLP for local agents | Conflicting; plan for January 2027 | See step 6.2 | [T1] [T5] |

### 5.5 Sanction an approved agent

- Give it an identity: Entra Agent ID for discovered local agents is in preview for GitHub Copilot CLI and Claude Code first (step 4.4) [N1] [T1].
- Contain it with MXC if it supports MXC (step 5.9).
- Run Defender runtime protection in Audit, and move to Block only after proof (step 5.8).
- Govern its tools: tenant tool policy (step 5.1), and the MCP firewall for remote servers (step 5.6). Local stdio servers stay invisible to the firewall [C17] (**3P**).

### 5.6 Verify

- Policy application takes 15 minutes to 8 hours [L5] [L6]. The Local Agents page tells admins to look up the policy name "A365 - Block OpenClaw" even for other agents, which looks like reused text. Check the real policy names in Intune [L6].
- The most common failure is a device enrolled in Intune but not onboarded to MDE [C3] (**3P**).
- **Test procedure** [C16] (**3P**): leave the restricted app installed but closed and confirm that access is blocked. Then remove it, and time how long access takes to return.
- **Warning phase** [C1] (**3P**): compliance policies have no report-only mode, so use noncompliance actions as the warning. For example, send an email on day 0 and a reminder on day 3, and mark the device noncompliant on day 7. Learn confirms the template path, Endpoint security > Device compliance > Notifications > Create notification [L81]; the author confirmed the actions only in the older Windows compliance policy.
- If a CA policy that requires compliant devices is already enforced, report-only CA protects nothing [C1] (**3P**).
- **Impact:** "One unapproved tool on a developer's laptop can cut them off from Outlook and Teams." [V2] (**3P**)
- For runtime protection, use the proof gates in step 5.8 [C7] (**3P**).

### 5.7 Monitor and iterate

- Device groups built from hunts go stale. Re-run the hunt, review the membership, and don't fully automate enforcement (step 8.4) [C7] (**3P**).
- Review MSI code lists monthly (step 8.5) [C1] (**3P**).
- Watch for agent-aware compliance [L27] and the December action center [T1] [N1].

---

## 6. Gaps, limitations and conflicts

### 6.1 Status conflicts between Microsoft sources

This table is copied unchanged from section 4. The status matrix in section 2 refers to these numbers.

| # | Topic | One source says (date) | Another says (date) | Working position for the article |
|---|---|---|---|---|
| 1 | Defender runtime protection for local agents | GA on Windows: Book of News, Agent 365 and Defender Ignite blogs (17 Nov) [N1] [T1] [T4] | Learn title "(Preview)" with "Known issues (Preview)" (20 Nov) [L3]; matrix heading "Windows (preview)" (12–13 Nov) [L2]; still preview on 28 Oct [T13] | Call it "announced GA, documented as preview"; pilot in Audit; prove blocking with tests, not alert titles |
| 2 | Codex CLI runtime coverage | In the June public-preview list [T12]; named as exposing agent-native event interfaces [L3] [T2] | Missing from the matrix runtime tables [L2] and the Book of News GA list [N1] | Don't promise Codex CLI runtime blocking |
| 3 | Purview DLP for local agents | "now in preview in the Microsoft Purview portal" (17 Nov, rev. 2 Dec) [T1] | "public preview January 2027" [T5] [N6]; roadmap 577862 preview Jan 2027, GA Mar 2027 [N5]; the Book of News only describes plans [N1] | Treat as January 2027 public preview; [T5] also says "GitHub CLI" rather than GitHub Copilot CLI |
| 4 | Intune agent containment for MXC | "Private Preview" heading (17 Nov) [N3] | "rolling out", no tier [T14]; unlabelled [T2]; preview [N1] [T1]; absent from one tenant on 18 Nov [C1] (**3P**) | Pilot only; [N3] says to check that the native policy is available in the production management tenant |
| 5 | Registry sync / Connected platforms | GA, "daily or weekly cadence" (4 Aug) [T6] | Learn: manual sync only, key-based credentials only, no guaranteed removal of deleted agents (5–6 Nov) [L19]; "(preview)" on [L16] (1 Jul) and [X6] (30 Sep); secretless auth in preview (17 Nov) [T1]; roadmap 559615 "In development", GA July [N5] | Document Learn's manual, key-based behaviour; treat secretless auth as preview |
| 6 | Agentic traffic acquisition (GSA) | GA (17 Nov) [N1] | Preview (17 Nov, rev. 23 Nov) [T3]; Learn page unlabelled (27 Oct) [L12] | State both; check the tenant |
| 7 | Agent ID lifecycle policies | "Automated lifecycle management of agent identities (generally available)"; default policy "disables agent identities that have been inactive for 60 days" [T3] | Default-policy page: preview banner, path "Agent ID (Preview)", notify at 60 days, disable at 90, delete at 455, off until enabled [L14]; custom-policy page has no preview label (updated 2 Dec) [L15] | Use Learn's 60/90/455 timings; treat the default policy as preview |
| 8 | Action center | Preview in December [T1] | Private preview in December [N1] | Expect limited access |
| 9 | Business Analytics licence threshold | At least one Copilot licence [T1] [N1] | 50 at launch, one or more by mid-December [T11] | Both true at different dates |
| 10 | Entra Agent ID for local agents | 60 local agent types, including OpenAI Codex [T3]; discovery covers 60 kinds of local agents and discovered agents get an Agent ID [N6] | "starting with GitHub Copilot CLI and Claude Code" [N1] [T1]; discovery covers more types than automatic assignment [C2] (**3P**) | Scope claims to GitHub Copilot CLI and Claude Code |
| 11 | Number of discoverable local agents | "more than 20 types" (2 Jun) [N4]; "more than 35" (8 Jul) [T12]; "more than 50" agents plus MCP servers (28 Oct) [T13] | more than 60 [T1]; 60 [T3] [N6]; matrix rows 66 Windows / 59 macOS [L2]; third-party headline 40 with 23 rows [C5] | Cite the matrix and its date; rows include VS Code extensions |
| 12 | Dynamic Agent Risk surfaces | Admin center, Defender, Entra, Purview [T1] | Adds Intune [N1] | Minor |
| 13 | Dynamic permissions and CA dynamic controls | "remain in limited preview" [N6] | Dynamic permissions for remediation "(preview)" [T3]; no label for CA dynamic controls [T1] | Treat as limited preview |
| 14 | Tools management GA date | "Now generally available" (30 Sep) [T10] | "generally available today" (17 Nov) [T1] | GA either way; per-tool control still rolling out [L7] |
| 15 | Copilot Studio automatic Agent ID | May 2026, no opt-out [L21] | July 2026 in Copilot Studio What's new [X5] (**unverified**) | Use [L21] |
| 16 | Shadow AI and Local Agents status | Frontier preview banner [L5] [L6] | "currently in public preview" on the same pages [L5] [L6]; registry shadow AI discovery preview [T1] | Requires Frontier opt-in either way |
| 17 | Claude Code blocking from Local Agents | "Not Available" (23 Oct) [L6] | Post-Ignite third-party screenshots show "Block agent" on Claude Code's Access tab [C5] (**3P**); "only OpenClaw" is blockable [V1] (**3P**) | Treat Claude Code blocking as unconfirmed |
| 18 | Work IQ granular MCP policies | GA, per a third-party recap of 18 Nov [X4] (**3P, unverified**) | Preview [N1]; roadmap preview Nov 2026, GA Jan 2027 [N5] | Preview |
| 19 | MCP Server for IT Admins scope | Connects to Entra, Purview and Intune [T3] | Read and manage Entra, read Intune; Purview not mentioned [G1] | Use the README scope |
| 20 | MXC mode status | Learning and Permissive "now generally available" [N1] | Same Book of News section: "all in preview" [N1]; modes limited to process-contained workloads using the MXC SDK [N3] | MXC GA (7 Oct) [N2]; Intune management preview |
| 21 | Build-era Defender status | "Preview of these capabilities coming soon" [N4] | "These capabilities are now in preview" in the same post [N4] | Public preview by 8 July [T12] |
| 22 | Product positioning | "the observability platform for AI", four pillars [L25] | "centralized control plane for AI agents" [L20]; "enterprise control plane", five pillars [L22] | Naming only |
| 23 | Defender discovery label | GA [L1] [T13] | The Shadow AI page links to "Local AI agent discovery with Microsoft Defender for Endpoint (Preview)" (updated 23 Oct, before GA) [L5] | Stale label |
| 24 | Microsoft 365 roadmap | Only 558448 and 559615 are tagged Agent 365 [N5] | Several items are still "In development" after their GA month: 559615 (Jul), 567667 (Jul), 567893 (Aug), 575292 (Oct), 577834 (Oct) [N5] | Don't use the roadmap as a status source for Agent 365 |
| 25 | BYO MCP auth types | Research noted three listed types while examples used APIKey | Re-read on 2 Dec: four listed, NoAuth, APIKey (header or query), ExternalOAuth, EntraOAuth [L10] | Resolved; use four |

### 6.2 Licensing conflicts, ambiguities and unpublished items

Licence floors are in step 1.3. This subsection lists only what is in conflict or still unknown. Re-checked on 2026-12-03 against the Licensing FAQ [X17] (read directly; the page is undated), the service description [L20] and the pages cited.

- **Business Analytics threshold:** at least one Copilot licence [T1] [N1], versus 50 at launch and one or more by mid-December [T11] (6.1 #9) (verified 2026-12-03, <https://techcommunity.microsoft.com/blog/ai-finops-blog/introducing-microsoft-agent-365-business-analytics-turn-ai-investment-into-busin/4574149>).
- **Runtime protection:** Learn and the Intune guide list MDE Plan 2, Microsoft 365 E5, Agent 365 or E7 [L4] [T2]. The Book of News says it "will be available to Defender for Endpoint P2 customers", in the future tense [N1], and the 28 Oct GA post says discovery and runtime protection "will be available for Microsoft Defender for Endpoint P2 and higher customers" [T13]. The FAQ adds that without Microsoft 365 E5, Defender doesn't provide local-agent detection, posture or runtime protection for Agent 365 [X17] (verified 2026-12-03, <https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection>).
- **Shadow AI page:** Learn says E5 [L5]; the first version of a third-party guide said E3 [C3] (**3P**).
- **Connected platforms (registry sync):** the service description lists it as a core capability included with Microsoft cloud subscriptions [L20]; the FAQ lists "Registry sync" among the capabilities that need an Agent 365 licence [X17]. Added 2026-12-03.
- **Audit and eDiscovery for agents:** the FAQ lists "Audit logs and eDiscovery for agent activity" in both its free and its licensed lists; the service description marks it core only [L20]. Added 2026-12-03.
- **Local-agent risk features:** [L1]'s licensing table says "Microsoft 365 E7, or Microsoft Agent 365 together with Microsoft Defender for Endpoint Plan 2"; its inventory section says E7 or Agent 365 alone. Plan for MDE Plan 2 as well. Added 2026-12-03.
- **Licences for agents:** the FAQ says "Agents do not require their own licenses" for Agent 365 [X17], and the Frontier page says the same for GA [L75]. But in the Frontier program each agent blueprint instance needs a "Microsoft 365 Frontier for AI Teammates" licence, assigned per instance from the pool Frontier provisions (the page tells admins to check for 25) [L75]. Copilot Studio agent accounts use one each, publishing fails when none is free, and the maker needs Microsoft 365 E5 with Agent 365, or E7 (verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-agent-365/frontier>, <https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account>). Added 2026-12-03.
- **Agent 365 prerequisites:** the FAQ says enterprise users need Microsoft 365 E5, or Microsoft 365 E3 (or Office 365 E3 + EMS E3) plus both Defender Suite and Purview Suite. Frontline users need F1/F3 plus Defender and Purview Suite FLW. SMB needs Business Premium, with Defender Suite and Purview Suite for SMB to unlock functionality ("not formal prerequisites"). Education needs A5 or A3 plus the Edu suites. Its mixed-tenant answer is stricter: information workers "must have Microsoft 365 E5 (ME5)", and "ME3 + Copilot users are not eligible". Signed contracts aren't affected until renewal [X17]. Not checked against the Product Terms. Added 2026-12-03.
- **Unpublished (re-checked 2026-12-03):**
  - Intune software compliance policy licensing [T2] [T14] [C1]. Intune's What's new (30 Nov) has no entry for the policy.
  - Purview DLP for local agents licensing [T5] [N6] [V5]. Roadmap 577862 gives none.
  - Microsoft 365 licences for agent users outside the Frontier case. The FAQ covers only Agent 365 licensing; Learn says licences can be assigned to agent users for a mailbox and calendar [L13]. **Corrected** (was "the FAQ is silent, according to [V8]"): the FAQ is silent on Microsoft 365 licences, but the Frontier case is published (above).
  - Dynamic permissions: licensing "not yet announced"; during preview it needs Microsoft 365 E7 [L77].
- **Licensing FAQ ambiguities** (checked on the FAQ itself on 2026-12-03; [V8] (**3P**) reported them first):
  - Two passages scope who needs a licence differently. One says users who delegate access to agents, and the owner, sponsor or manager of own-access agents, "will need to be licensed". Another says a licence "is required only for users who interact with, manage, or sponsor agents that use Agent 365 premium capabilities".
  - "Audit logs and eDiscovery for agent activity" appears in both the free and the licensed lists.
  - Multiplexing isn't permitted.
  - Activity tied to an unlicensed user isn't entitled to Agent 365 protections.
  - Mixed tenants: the FAQ itself, not only the partner, says ME3 + Copilot users aren't eligible, but its prerequisites answer also accepts E3 with Defender Suite and Purview Suite (see Agent 365 prerequisites above).
- **Package Management API:** requires an Agent 365 licence and is available in the global service only, not US Gov L4, L5 or China [L66] [L67] (verified 2026-12-03, <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/package/copilotpackages-list>). This was a research-only finding from [G4].

### 6.3 Hard limits by control layer (index)

Each limit is listed once, with its detail in the step shown.

| Layer | Limit | Detail |
|---|---|---|
| Cloud | Discovery in the commercial cloud only; long list of capabilities missing from GCC; MCP Server for IT Admins in the public cloud only | Step 1.1 |
| Discovery | Needs MDE onboarding and Defender Antivirus in active mode with real-time protection | Step 1.6 |
| Discovery | Discovery isn't usage; one entry per agent, device and account; a reinstall can mint a new `AgentId` | Steps 3.4, 3.5 |
| Discovery | WSL is preview with no MCP discovery and no native Linux support | Step 3.4 |
| Discovery | Blind spots: unmanaged devices, unsupported agents, server-side scripts, personal accounts (**3P**); local MCP servers invisible to GSA; usage fields empty without GSA | Steps 3.6, 3.9 |
| Blocking | Shadow AI page blocks OpenClaw only; Local Agents page blocks Gemini CLI and six VS Code agents; Node.js agents share one run type | 5.4 |
| Blocking | 15 minutes to 8 hours to apply; reused policy names on Learn | 5.6 |
| Blocking | Software compliance matches app identifiers, not agents; whole-device noncompliance; no report-only mode (**3P**) | 5.4, 5.6 |
| Containment | MXC only for agents that adopt it; activity reports only from process containers; process sandbox weaker than a VM (**3P**) | Step 5.9 |
| Runtime | Windows only; no certificate pinning or HTTP/3 for network inspection; Claude Code may continue after Block; actions already completed can't be undone | Step 5.8 |
| Runtime | Prompt evidence sent unredacted; default will flip to on | Step 6.3 |
| Tools | Plugin and MCP blocks are separate; per-tool control is partial; a block doesn't disable the API outside the governed path | Step 5.1 |
| Tools | BYO MCP: no republishing in preview, blocking only on the gateway path, some clients unsupported | Step 5.4 |
| Tools | Gateway: Global Administrator only; AI Gateway tier and delegated token required; LiteLLM unsupported | Step 5.5 |
| Network | MCP firewall: remote HTTP and SSE only, no batch inspection, TLS inspection needed, up to 15 minutes | Step 5.6 |
| Network | Agentic Acquire doesn't allow or block; no DNS; no end-to-end QUIC in the wildcard preview; 10–20 minutes | Step 5.6 |
| Cloud agents | Copilot Studio: tool invocations only; exclusions need an Entra agent ID; 23 Dec cutover | Step 5.7 |
| Identity | CA doesn't cover blueprint Graph tokens, token exchange, security defaults or API keys; "Users" assignments don't reach agent users | Step 4.5 |
| Identity | Default inactivity timings are fixed; sponsors can't restore; exclusions can stay inactive indefinitely | Step 4.6 |
| Identity | Copilot Studio blueprint must stay enabled; agents from before May keep app registrations | Step 4.1 |
| Identity | No published list of blocked application permissions (**3P**) | Step 4.7 |
| MCP Server for IT Admins | 100 requests per minute per user; no Dynamic Client Registration | Steps 2.5, 5.2 |
| Data | Observability data kept 30 days; no Advanced Data Residency; not a Core Online Service | Step 6.4 |
| Registry | Connected platforms: manual sync, key-based credentials, deletions not reconciled, misleading auth error when IPs are blocked | Step 3.3 |

### 6.4 Documentation gaps on 2026-12-02

These items are copied unchanged from section 4.

- Intune software compliance had no Learn article on 18 Nov [C1] (**3P**); the Intune Tech Community guide is the main reference [T2].
- Export Agent Activity: the Ignite blog's Learn link pointed to a review/PR branch, not a live page [T1]. The data-handling page (21 Oct) doesn't mention export [L26].
- CA for assistive agents, "actions and destinations" and the "All agent resources" target ([V5], **3P**) are not on [L13].
- Runtime protection is still documented as preview [L3] [L4].
- The Shadow AI and Local Agents pages haven't changed since 23 Oct [L5] [L6]. The post-Ignite Access tab (Block agent, Change device status (Preview), Restrict network traffic (Preview), Isolate agent) appears only in third-party screenshots [C5].
- Agent sign-in and audit logs: Graph access is beta only. The `Prefer: include-unknown-enum-members` header is needed to receive the `agentIdentityBlueprintPrincipal` and `agentIDuser` values [V3] (**3P**; research says it matched the MicrosoftDocs source [G5]).

### 6.5 Gaps and inconsistencies in this brief

- **Missing section files.** `brief-1-summary-status.md`, `brief-2-registry-identity-tools.md` and `brief-3-defender-purview-shadowai.md` don't exist. Re-run those sections before drafting if the article needs:
  - portal click-paths for the registry, Agent Management Rules, policy templates and availability scoping (the only menu paths here are the ones section 4 quotes);
  - step-by-step creation of agent identity blueprints, agent identities and agent users with Graph, PowerShell or the admin-center wizard (only third-party fragments and unread Learn pages [X7] [X8] [X9] are cited);
  - Conditional Access and lifecycle policy configuration commands;
  - Purview configuration for agents: DLP policy locations, DSPM for AI, Insider Risk, Communication Compliance and eDiscovery;
  - Sentinel connectors, tables and analytics rules;
  - admin role names for the Defender, Intune, Conditional Access, lifecycle and Purview tasks;
  - tested KQL queries (only query rules are given);
  - the Graph endpoints for verifying MCP firewall primitives (section 4 says to use Graph but gives no endpoint).
- **Inconsistencies inside section 4:**
  1. The licensing FAQ was cited as [X21]; this brief corrects it to [X17].
  2. [V9] is dated 2026-11-10 but is cited for a "late November" message-center post, MC1484008 [X20]. Re-check the date of the post or of the message.
  3. [C7]'s four proof gates were captured only in part; the research text was truncated.
  4. The `/copilot/admin/catalog/packages` correction to [C10] has no Microsoft source cited.
  5. Statuses taken from "research" sources ([L4], [L17], [L18], [T9], [G4], [G5] and the C and V sources marked research) weren't re-read on 2026-12-02.

### 6.6 Open questions to re-check before publishing

Questions 1 to 8 are from section 4. Questions 9 to 16 were added during assembly from conflicts and gaps recorded in section 4.

1. Runtime protection: has Learn dropped "(Preview)", and are the Claude Code post-tool-response blocking issue and Codex CLI coverage resolved? [L3] [L2] [N1]
2. What can actually be blocked from the registry for Claude Code, Codex CLI and GitHub Copilot CLI, and under which licence? [L6] [C5] [L20]
3. Purview DLP for local agents: preview now, or January 2027? Which licence? [T1] [T5] [N5]
4. Intune containment: private or public preview, and is it live in production tenants? Software compliance licensing? [N3] [T14] [C1]
5. Agent ID lifecycle: GA or preview, and do the 60/90/455-day timings hold? [T3] [L14] [L15]
6. Connected platforms: has scheduled sync or secretless authentication reached Learn? [L19] [T1]
7. Did the December items (action center, external catalogs, connected-agent Agent ID) ship, and at which tier? [T1] [N1]
8. Agentic traffic acquisition: GA or preview? [N1] [T3]
9. Export Agent Activity: has it shipped, and at which tier? Is there a live Learn page? [T1] [V3] [L26]
10. Codex CLI: will it get runtime protection, given that it was in the June preview list but is missing from the matrix and the Book of News GA list? [T12] [L2] [N1]
11. Which SDK did Build call GA: the Agent 365 SDK or the Microsoft 365 Agents SDK? [N4]
12. When did the Entra Agent ID platform reach GA? The 23 Oct what's-new page wasn't re-read [X15]. And did automatic Agent IDs in Copilot Studio start in May or in July? [L21] [X5]
13. What is the Business Analytics licence threshold after mid-December? Is roadmap 577548 (GA December) right? [T11] [T1] [N5]
14. Does the MCP Server for IT Admins reach Purview? [T3] [G1]
15. Are Work IQ granular MCP policies preview or GA? [N1] [N5] [X4]
16. Has licensing been published for Intune software compliance, Purview DLP for local agents and agent user accounts? [T2] [T5] [L13] [V8]

---

## 7. Timeline (mid-2026 to 2026-12-02)

Copied from section 4 with the headings renumbered. The Ignite subsection (7.9) is condensed into pointers to the status matrix, which carries every Ignite caveat.

### 7.1 Before May 2026 (orientation only)

- 2025-12-26 and 2026-01-05: hands-on posts build Agent 365 agents with the prerelease `a365` CLI during the Frontier preview [C20] [C19]. **3P**
- 2026-02-02 and 2026-02-04: deep dives into Entra agent identities on Graph beta [C13] [C14]. **3P**
- About 2026-03-09: Microsoft 365 E7 and Agent 365 announced. The 1 May GA post links two posts with 9 March 2026 URLs but does not state an announcement date [T7]. Date inferred from those URLs.
- 2026-03-24: roadmap item 558448 "Microsoft Agent 365: the control plane for agents" created [N5].
- 2026-04-05: Learn page on Entra Agent Registry convergence into Agent 365 first published (updated 2026-11-17) [L23].
- 2026-04-23: roadmap item 559615 "Registry sync" created (preview May 2026, GA July 2026) and not edited since [N5].
- Early 2026: the per-app "Agent 365 tooling servers" were rebranded under Work IQ MCP; a third-party post dated 2026-04-06 documented it [X3]. **3P, unverified** (URL not captured). Learn now calls the per-app servers legacy [L24].

### 7.2 May 2026: GA baseline

- **2026-05-01: Agent 365 and Microsoft 365 E7 GA.** Agent 365 costs $15 per user per month standalone. E7 ("the Frontier Suite") costs $99 per user per month, bundles Microsoft 365 E5, Microsoft 365 Copilot, Entra Suite and Agent 365, and is sold with and without Teams [T7]. Roadmap 558448 shows "Launched", GA May 2026 [N5].
- 2026-05-01: launch scope per "What's new in Agent 365 May 2026" (v4.0, updated 2026-06-08) [T8]:
  - No preview tag (treated as GA): registry, map and overview; lifecycle actions (install, publish, block, unblock, delete, reassign owner); availability scoping; admin review and publishing; standard management rules; policy templates; tools management (tenant-wide allow or block, for example Microsoft MCP servers); Entra ID Governance access packages and sponsors; registry risk flags; SASE for agents (Copilot Studio agents and local endpoint agents running the GSA client); Purview DLM, Communication Compliance, eDiscovery, DSPM AI observability, Insider Risk Management and DLP.
  - Preview: registry sync (AWS and Google Cloud first), Shadow AI detection and blocking (OpenClaw first), Defender threat detection and blocking, Defender hunting, Defender agent posture management.
  - Split status: Entra Conditional Access and ID Protection for agents were GA for delegated-access agents and public preview for agents using their own access.
  - GitHub Copilot CLI and Claude Code were named only as future targets beyond OpenClaw.
- May 2026: Intune "Local AI Agent Baseline - OpenClaw (Preview)" introduced [T2].
- May 2026: Copilot Studio began creating an Entra Agent ID for every new agent and removed the environment-level opt-out [L21]. **Conflicting:** Copilot Studio "What's new" dates this to July 2026 [X5] (**unverified**, not read).
- 2026-05-09: first third-party practical guide to the Shadow AI page (rewritten 2026-10-19) [C3]. **3P**
- 2026-05-20: registry sync added Salesforce Agentforce and Databricks Genie [T8].

### 7.3 June 2026: Build

- **2026-06-02: Build** [N4]:
  - Agent 365 SDK GA, though the link behind that sentence points to the Microsoft 365 Agents SDK overview; check which SDK is meant. Windows 365 for Agents "now generally available", although the same subsection closes with "now in early preview".
  - The registry surfaces unmanaged local agents found by Defender, Entra and Intune, "more than 20 types". Intune policies can block common OpenClaw execution methods.
  - Defender, Entra and Intune runtime protections: one paragraph says "Preview of these capabilities coming soon", while the section's closing link says they are now in preview. The page contradicts itself.
  - Purview runtime DLP for agent prompts in Foundry was in preview with Agent 365. Purview data risk signals in the Foundry Control Plane were GA.
  - MXC SDK: no status by name. The subsection's closing "now in early preview" line links to a Windows developer blog and probably covers it.
- 2026-06-02: Learn published the notice of the 1 July licensing transition [L16].
- **June 2026 roundup, published 2026-07-08** [T12]:
  - Local agents in the Agent 365 registry: public preview. Defender discovery: "more than 35 known agent types in preview" on Windows and Mac.
  - Defender runtime protection "now available in public preview" for Claude Code, GitHub Copilot CLI, the GitHub Copilot app, **Codex CLI**, OpenClaw and similar Node-based claws.
  - MXC for local agents: public preview.
  - Graph "List packages" and "Get package details" moved from beta to v1.0, with read access for Global Reader and AI Reader and app-only access.
- 2026-06-26: a third-party runtime-protection walkthrough used the Beta platform and engine update channels and an Intune script, because no native profile existed yet [C6]. **3P**, now superseded (see runbook steps 1.6 and 5.8).
- Roadmap 576843 (Dataverse agent users with Entra agent identity): preview June, GA August 2026, "Launched" [N5].

### 7.4 July 2026: licensing cutover

- **2026-07-01: Defender agent security moved to Agent 365 licensing** [L16]:
  - Discovery, posture, threat detection, real-time protection and hunting for Copilot Studio and Foundry agents now need an Agent 365-eligible licence. Defender for Cloud Apps and Defender for Cloud licences no longer cover them. Defender CSPM still finds Foundry accounts and projects, and the Defender for AI Services plan still covers Foundry Models such as Azure OpenAI.
  - Rename: `AIAgentsInfo` → `AgentsInfo` (`AIAgentsInfo` deprecated).
  - Real-time protection rule alerts (audit and block) were replaced by behaviors in `BehaviorInfo`.
  - Existing Agent 365 real-time protection Block rules stopped blocking unless redefined under Settings > Security for AI > Policies & rules > Real-time protection.
  - All Security for AI capabilities moved under one "Security for AI Agents" toggle. Admin-led trials: 25 seats for 30 days. The AI Agents sub-tab under Cloud Assets was removed. Third-party cloud agents are no longer discovered through Defender for Cloud connectors; the page points to registry sync, then labelled preview.
- 2026-07-01: Learn real-time protection page first published (updated 2026-11-25) [L8].
- July 2026: an MDE release note said the Beta channel was no longer needed for runtime protection, while setup pages still required it on 2026-10-05 [C7]. **3P**; release note not read [X16].
- 2026-07-31: Learn "Conditional Access for agents" published (updated 2026-10-07) [L13].
- July 2026: Microsoft Perception agents and playbooks announced. The Book of News later says GA includes "the agents and playbooks announced in July" [N1]; the July announcement itself was not read.
- Missed roadmap dates: 559615 Registry sync (GA July) and 567667 Viva Agent 365 Dashboard in Insights (GA July) still show "In development" on 2026-12-02 [N5].

### 7.5 August 2026

- **2026-08-04: "What's new in Agent 365 – July 2026"** (updated 2026-08-06) [T6]:
  - Registry sync "now generally available", syncing "on a daily or weekly cadence". GA platforms: Amazon Bedrock, Anthropic Claude, Databricks Genie, Google Cloud Gemini Enterprise Agent Platform and Salesforce Agentforce. Snowflake, Oracle OCI and UiPath "to follow soon".
  - Partner risk signals (Cyera, Darktrace, Zenity) in the registry; opt-in under Agents > Settings; no status label.
  - Multi-tenant agent management "now in public preview" (All tenants > Agents; GDAP or Entra Tenant Governance).
  - Agent 365 Dashboard "Now generally available". Cost Management for Cowork and Work IQ spend, no label.
- 2026-08-03: third-party lab of the OpenClaw block policy [C4]. **3P**
- 2026-08-06: Learn GSA MCP firewall how-to, labelled preview [L11].
- 2026-08-21: Learn "Manage Entra Agent IDs" for Copilot Studio [L21].
- 2026-08-25: Learn Shadow AI page (Frontier) [L5].
- 2026-08-26: Learn Foundry and Agent 365 integration page [L22].
- Roadmap 567893 (Viva manager dashboard, GA August 2026) still "In development" [N5].

### 7.6 September 2026

- 2026-09-04: Learn Local Agents (Frontier) page [L6].
- September 2026: bring-your-own (BYO) MCP server registration entered public preview [T10] [L10].
- **2026-09-30: "What's new in Agent 365 – September 2026"** [T10]:
  - Agent Management Rules and registry "AI mode": public preview.
  - Tools management (plugins, skills, connectors, MCP servers): "Now generally available". Power Platform connectors governance "in progress".
  - Azure API Management integration began rolling out from 30 September.
  - Cost Management is "included with Microsoft cloud subscriptions" and now covers Code and Copilot Managed Runtime; Copilot Studio agents planned for October.
- 2026-09-30: Learn "Choose an Agent 365 integration option" still said "Registry sync (preview)" [X6]. Per research finding; not re-read.

### 7.7 October 2026

- 2026-10-01: the service description says Agent 365 meets all FedRAMP High controls reviewed by the independent assessor; final authorization is pending [L20]. **single-source**
- 2026-10-05: third-party end-to-end guide to Defender discovery and runtime protection [C7]. **3P**
- 2026-10-06: Learn custom Agent ID lifecycle policies (updated 2026-12-02) [L15].
- **2026-10-07: MXC "now generally available"; Windows 365 support for MXC GA** [N2]. MicroVM backend experimental. Only Windows process containers produce activity reports. The Intune policy for MXC process containers "will soon be available". Entra distinguishing agent activity from user activity was "coming soon". Claude Code, Box and Perplexity "will be releasing support for MXC".
- 2026-10-13: Learn default Agent ID inactivity policy, with a preview banner (updated 2026-10-30) [L14].
- 2026-10-19: Microsoft Security blog introduced Dynamic Agent Risk and Dynamic Conditional Access for agents [N7] (located by search, not read). The 17 Nov Security blog says its items build on this October announcement [N6].
- 2026-10-20: Learn page on Agent 365 observability data handling: 30-day retention, no Advanced Data Residency, not yet a Core Online Service [L26].
- 2026-10-23: Entra Agent ID platform GA per the Entra what's-new page dated 23 October [X15]. Per research finding; not re-read. The same day saw the last update to the Shadow AI and Local Agents Learn pages [L5] [L6].
- 2026-10-27: Learn documents the GSA "Agentic Acquire" forwarding policy; the page carries no preview label [L12].
- **2026-10-28: Defender local-agent discovery GA on Windows and macOS** ("more than 50" agents and MCP servers). Runtime protection "continues to be available in preview" on Windows, and Intune-based deployment was in preview [T13] (footer date 28 Oct; byline 29 Oct).
- 2026-10-30: Learn "Enable security for AI agents" (updated 2026-12-02) [L18].
- Version floors: Defender Antivirus platform 4.18.26090.9 (2609) for discovery on Windows; MDE for Mac 101.26072.0017 [L1]. Prompt evidence collection needs the October 2026 AV platform 4.18.26100.x and engine 1.1.26100.x [L4] (not re-read).
- Missed roadmap dates: 575292 (Viva Agent 365 reporting for Microsoft-platform agents, GA October) and 577834 (Copilot Studio cost controls in the Microsoft 365 admin center, GA October) still "In development" [N5].

### 7.8 1–16 November 2026

- 2026-11-02: Learn "Discover local AI agents with Microsoft Defender for Endpoint" (updated 2026-11-03) [L1].
- 2026-11-03: Learn AI agent inventory and `AgentsInfo` guidance (updated 2026-11-04) [L17].
- 2026-11-05: Learn Connected platforms page: manual synchronization only, key-based credentials only, deletion reconciliation not guaranteed, observability collection in Frontier preview (updated 2026-11-06) [L19].
- 2026-11-05: Learn Tools Gateway (Azure AI Gateway, LiteLLM) and BYO MCP pages, both preview (updated 2026-11-16) [L9] [L10].
- 2026-11-11: Learn overview repositions Agent 365 as "the observability platform for AI" with four pillars (updated 2026-11-26) [L25].
- 2026-11-12: Learn support matrix (updated 2026-11-13) [L2]:
  - Discovery: 66 Windows entries (28 with MCP discovery), 59 macOS entries (the 7 VS Code extension rows on macOS are preview), WSL preview for 3 agents with no MCP discovery.
  - Runtime protection, under the heading "Windows (preview)": 6 agent-native agents and 4 network-inspection agents. Codex CLI is not in the runtime tables.

### 7.9 Ignite 17–20 Nov 2026

- **Announced as GA** (caveats in section 2):
  - Defender local-agent discovery on Windows and macOS (S24; GA since 28 Oct)
  - Defender runtime protection for local agents on Windows (S47)
  - plugin and skill governance and the tools registry (S55)
  - usage and activity insights for Microsoft agents without an Agent 365 licence (S13)
  - Microsoft MCP Server for IT Admins (S61)
  - Microsoft Perception (S53)
  - Conditional Access for Windows 365 for Agents (S69)
  - automated lifecycle management of agent identities (S71)
  - network DLP with Purview and GSA (S84)
  - agentic traffic acquisition (S46)
  - MXC Learning and Permissive modes (S40)
  - tenant switching (S11)
- **Unlabelled:** new Defender detections for identity attacks on agents (S52).
- **Announced as preview: Agent 365 and the registry**
  - shadow AI discovery in the registry (S26)
  - local and shadow agent governance (S28)
  - Dynamic Agent Risk (S54)
  - Agent Map use-case classification (S4)
  - Copilot Cowork with the Agent 365 plugin (S20)
  - multi-tenant management, desired-state configuration and cross-tenant AI cost management (S10, S11)
  - gateway support for MCP governance (S57)
  - Agent IDs for connected-platform agents, with the connection wizard and secretless authentication (S76, S8)
  - Defender posture assessment for Bedrock, Gemini, Vertex AI and Anthropic Claude agents (S30)
  - Business Analytics (S15)
  - Export Agent Activity, with no status given (S17)
- **Announced as preview: Entra and Global Secure Access**
  - Agent IDs for discovered local agents (S74) and for Microsoft Autopilot agents (S75)
  - digital teammates (S73)
  - Conditional Access for assistive agents (S67)
  - dynamic permissions and CA dynamic controls (S70)
  - the MCP firewall (S60)
  - agent type-aware network controls, "Local agents", "Unsanctioned agents" and adaptive access (S45)
- **Announced as preview: Intune and Windows**
  - the software compliance policy for unsanctioned agents (S36)
  - Intune agent containment for MXC (S38)
  - Intune local AI agent governance as a whole (S28)
  - Windows Server 2028 with Execution Containers, in early access (S42)
  - Windows 365 for Agents items (S43)
- **Announced as preview: Purview and Work IQ**
  - DLP for local agents (S83)
  - Purview signals feeding the agent risk score (S54)
  - Work IQ governance controls and granular MCP policies (S63)

### 7.10 After Ignite (18 Nov – 2 Dec 2026)

- 2026-11-18: Defender Ignite blog revised to v2.0 [T4]; Intune Ignite blog revised to v4.0 [T14]; service description published [L20]. A third-party author found that neither the software compliance policy type nor the Agent containment node had reached their tenant, though the "Local AI Agent (Preview)" properties-catalog category and the runtime-protection antivirus profile were there [C1]. **3P**
- 2026-11-19: Learn MCP server options page now calls the per-app Microsoft 365 MCP servers legacy and says to use Work IQ MCP [L24]. Book of News page modified (per research) [N1].
- 2026-11-20: Learn runtime protection overview and setup pages still titled "(Preview)", with known issues [L3] [L4].
- 2026-11-22: automatic tenant-level onboarding of Copilot Studio agents into Defender real-time protection began rolling out in public preview [L8].
- 2026-11-23: Entra Ignite blog revised to v6.0 [T3].
- 2026-11-24 and 25: Tools page says tool-level granular control is "rolling out to tenants" for specific MCP server types only [L7]; real-time protection page carries the 23 Dec deadline [L8]; service description updated [L20].
- 2026-11-26: Learn overview updated [L25].
- 2026-11-30: Intune "In development" lists "Mark Windows devices noncompliant when prohibited AI agents are discovered", with OpenClaw as the example [L27]. Foundry integration page updated [L22].
- 2026-12-02: Agent 365 Ignite blog revised to v7.0, with its three December items still worded as future plans [T1]. Custom lifecycle policies page updated without a preview label [L15]. Defender get-started page updated [L18].
- Late November 2026: Message center MC1484008 says Copilot users pick "Plugins" instead of "Agents" [V9]. **3P, single-source, unverified** (message not read).

### 7.11 Dated commitments not yet delivered (as of 2026-12-02)

- **December 2026:** action center for inactive and ownerless agents: "will be available in preview in December" [T1] versus "expected to enter private preview in December" [N1].
- **December 2026:** external catalog connections (GitHub, Unity Catalog, gateways) "coming to private preview" [T1]. **single-source**
- **December 2026:** Entra Agent ID rollout for connected-platform agents completes [T1].
- **By mid-December 2026:** Business Analytics opens to tenants with one or more Copilot licences (50 at launch) [T11]. Cost views for agents and budget delegation in December; cost views for Cowork in November [T11]. Roadmap 577548 shows GA December 2026 [N5], while the blogs call it a Frontier preview.
- **December 2026:** Copilot harness preview of the Windows 365 for Agents computer-use tool. Per research finding; not re-read.
- **23 December 2026:** the legacy Copilot Studio onboarding for Defender real-time protection retires. Its blocking settings don't migrate: disable it under Settings > Security for AI > Get started > Copilot Studio and recreate Block rules before that date. Afterwards, agents without an enabled blocking rule run in audit mode [L8].
- **January 2027:** Purview DLP for local agents and Copilot DLP for unlabelled grounding content enter public preview [T5] [N6]. Roadmap 577862 shows GA in March 2027 [N5].
- **January 2027:** Work IQ granular MCP policies GA (roadmap 570671) [N5].
- **January 2027:** Perception AI Readiness Initiatives, including agent discovery and governance, enter preview [N6] [N1].
- **Early 2027 ("early next year"):** Windows 365 for Agents MCP for Foundry preview [N1].
- **Undated:**
  - An upcoming Defender Antivirus platform release turns prompt evidence collection on by default; settings configured explicitly win [L3].
  - Agent-aware Intune compliance [L27].
  - Intune policy for MXC process containers "soon" (said 7 Oct) [N2].
  - CIMD support for third-party clients of the MCP Server for IT Admins is "coming shortly"; sovereign clouds are planned [G1].
  - Agent 365 Core Online Service classification: Microsoft is "actively working" on it [L26].
  - FedRAMP High final authorization pending [L20].
  - Oracle and Snowflake observability "Coming soon" [L19].
  - Tool-level blocking for BYO MCP servers "planned for a future release" [L10].
  - ID-JAG subject swap to an agent user: demonstrated in session BRK344 only, no release status [C2]. **3P**

### 7.12 Renames and naming drift

| Old | New | When | Sources | Notes |
|---|---|---|---|---|
| `AIAgentsInfo` | `AgentsInfo` | 2026-07-01 | [L16] [L1] [L17] | `AIAgentsInfo` deprecated; `AgentsInfo` is backed by the Agent 365 registry (verified 2026-12-03) |
| Real-time protection rule alerts | Behaviors in `BehaviorInfo` | 2026-07-01 | [L16] [L8] | Near-real-time detection alerts unchanged |
| Microsoft MCP Server for Enterprise (`https://mcp.svc.cloud.microsoft/enterprise`) | Microsoft MCP Server for IT Admins (`https://mcp.svc.cloud.microsoft/admin`) | GA 2026-11-17 | [G1] [T3] | The Book of News and the registry page title still use the old name [N1] [G1] (verified 2026-12-03) |
| Project Perception | Microsoft Perception | 2026-11-17 | [N1] [N6] | Verified 2026-12-03: the Book of News says "Microsoft Perception, previously known as Project Perception, is now generally available" <https://news.microsoft.com/events/ignite/2026/book-of-news/>; the 19 Oct Security blog still says Project Perception [N7] |
| Foundry Control Plane | Microsoft Foundry governance | Learn page dated 2026-11-10 (visible "Last updated" 17 Nov) | [X13] | Verified 2026-12-03: "Microsoft Foundry governance, previously known as Foundry Control Plane" <https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview>. The URL path still says `control-plane`; the Build blog (June) still says Foundry Control Plane [N4] |
| Registry sync | Connected platforms | Learn 2026-11-05 | [L19] | The same page still says "Registry sync (the connected platforms feature)"; the roadmap keeps "Registry sync" [N5]; the service description says "(Connected Platforms)" [L20] and the Licensing FAQ "Registry sync" [X17] (verified 2026-12-03) |
| Agent 365 tooling servers | Work IQ MCP | Early 2026 (**unverified**: only [X3], **3P**, URL not captured) | [L24] [X3] | [L24] calls the per-app servers legacy but doesn't use the old name; Defender docs still say "Agent 365 Tooling Servers (WorkIQ and Custom MCP)" [L8] (both re-read 2026-12-03) |
| Entra Agent Registry | Agent 365 registry (convergence) | 2026-04-05, updated 2026-11-17 | [L23] | Entra keeps identity, CA and governance; registration APIs still supported (verified 2026-12-03) |
| Azure AI Foundry | Microsoft Foundry | — | [L10] | The BYO MCP page still says "Azure AI Foundry", and so does Learn's Agent 365 SDK and CLI page (22 Oct) <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/> (verified 2026-12-03) |
| Google Vertex AI (Vertex AI Platform) | Gemini Enterprise Agent Platform | Google renamed it on 2026-04-22; first Microsoft use in [T6], 4 Aug 2026 | Google Cloud blog <https://cloud.google.com/blog/products/ai-machine-learning/introducing-gemini-enterprise-agent-platform>; Google name-change page (updated 2026-12-01) <https://docs.cloud.google.com/gemini-enterprise-agent-platform/vertex-ai-name-changes>; [T6] | **Corrected** (was "August 2026", implied a Microsoft rename): the rename is Google's. Microsoft pages still say Google Vertex AI: [L19] (6 Nov), [T1] and [T4] (17 Nov) |
| "The control plane for agents" | "The observability platform for AI" | 2026-11-11 | [T7] [N5] [L25] | Service description still says "centralized control plane for AI agents" [L20]; Foundry page "enterprise control plane" [L22]; Entra page "control plane" [L23]; [T1] and [N1] use the new wording on 17 Nov (verified 2026-12-03) |
| Govern, observe and secure (May) | Management, governance, security and business value (four pillars) | 2026-11-11 | [T7] [L25] | [T8] calls them "three core value pillars: observe, govern, and secure". The Foundry page lists five pillars: registry, access control, visualization, interoperability, security [L22] (verified 2026-12-03) |
| "Digital teammates" (Entra blog) | "AI teammates" (Learn and Agent 365) | Not a rename: both names are in use. Learn said "AI teammate" by 30 Sep 2026; the Entra blog said "digital teammates" on 17 Nov | [T3]; Agent 365 blueprint setup page (30 Sep) <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/registration>; Copilot Studio agent account page (15 Oct) <https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account> | **Corrected** (was "November 2026"). Same construct: blueprint, agent identity and linked agent user. The licence is named "Microsoft 365 Frontier for AI Teammates" |
| Purview "Unified Agent Risk score" | Agent 365 "Dynamic Agent Risk" | November 2026 | [T5] [T1] | Same capability, two names; "Dynamic Agent Risk" dates from 19 Oct [N7] (verified 2026-12-03) |
| "Dynamic Conditional Access" (October) | "Conditional Access dynamic controls" (November) | Nov 2026 | [N7] [N6] [T1] | Verified 2026-12-03: [N7] (19 Oct, read) introduces "Dynamic Agent Risk and Dynamic Conditional Access for agents"; [N6] and [T1] (17 Nov) say "Conditional Access dynamic controls" |
| GitHub Advanced Security | GitHub Secret Protection and GitHub Code Security (two products) | GitHub split it on 2025-04-01 (announced 2025-03-04); [N4] uses the new name on 2026-06-02 | [N4]; GitHub changelog <https://github.blog/changelog/2025-03-04-introducing-github-secret-protection-and-github-code-security/> | **Corrected** (was dated 2026-06-02): the rename is GitHub's, from April 2025 |
| Local Agents (Frontier) page under All Agents | Local Agents under Agent 365 > All Agents > Registry | After Ignite | [L6] [C5] | **3P** screenshots only (unverified); Learn still says All Agents > Local Agents (Frontier) (re-read 2026-12-03) |
| Copilot "Agents", "Agents & Skills" and "Customize" buttons | "Plugins" button (Microsoft plugin registry) | MC1484008 published 2026-09-30; UI rollout late October to late November 2026 | [V9]; message text via a third-party Message center archive <https://mc.merill.net/message/MC1484008> | **Corrected** (was "Late Nov 2026, unverified"): read on 2026-12-03 in that mirror (**3P mirror** of a Microsoft message; Message center itself needs sign-in). Admins manage plugins under Tools in the Microsoft 365 admin center |
| Microsoft 365 E7 | "ME7" shorthand | November 2026 | [T1] [T11] [N1] [X17] | The Licensing FAQ defines it as "Microsoft 365 E7 (ME7)" [X17]; [T11] never defines it (verified 2026-12-03) |
| Export Agent Activity (Agent 365 Ignite blog) | Agent activity sync; "Sync agent activity to Azure Monitor (preview)" (Learn) | 2026-11-17 | [T1]; <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor> | Added 2026-12-03: same feature, two names (S17) |

---

## 8. Sources

Copied unchanged from section 4, with only the headings renumbered. For the one citation fix, see About this brief: the Licensing FAQ is [X17].

Dates are page dates, then last-updated dates where shown. "Re-read" means opened again on 2026-12-02. "Research" means taken from the earlier research pass and not re-opened.

### 8.1 Microsoft Learn

- **L1** Discover local AI agents with Microsoft Defender for Endpoint — <https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents> — 2026-11-02, updated 2026-11-03 — re-read
- **L2** Microsoft Defender for Endpoint AI agent support matrix — <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix> — 2026-11-12, updated 2026-11-13 — re-read
- **L3** AI Agent Runtime Protection with Microsoft Defender for Endpoint (Preview) — <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-runtime-protection-overview> — 2026-11-20 — re-read
- **L4** Set up AI agent runtime protection with Microsoft Defender for Endpoint — <https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection> — 2026-11-20 — research
- **L5** Understand Shadow AI in Microsoft 365 admin center — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai> — 2026-08-25, updated 2026-10-23 — re-read
- **L6** Understand Local Agents in Microsoft 365 admin center — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local> — 2026-09-04, updated 2026-10-23 — re-read
- **L7** Manage plugins, skills, and MCP servers in Microsoft 365 admin center — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers> — 2026-11-24, updated 2026-11-25 — re-read
- **L8** Protect AI agents in real time using Microsoft Defender — <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection> — 2026-07-01, updated 2026-11-25 — re-read
- **L9** Manage Tools Gateway in Microsoft 365 admin center — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway> — 2026-11-05, updated 2026-11-16 — re-read
- **L10** Bring your own (BYO) MCP server in Microsoft 365 admin center — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server> — 2026-11-05, updated 2026-11-16 — re-read
- **L11** Configure Global Secure Access MCP firewall — <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall> — 2026-08-06 — re-read
- **L12** How to manage the Internet Access profile (Agentic Acquire) — <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-manage-internet-access-profile> — 2026-10-27 — re-read
- **L13** Conditional Access for Agents in Microsoft Entra — <https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id> — 2026-07-31, updated 2026-10-07 — re-read
- **L14** Microsoft Entra Agent ID default inactivity policy — <https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy> — 2026-10-13, updated 2026-10-30 — re-read
- **L15** Entra Agent ID lifecycle policies — <https://learn.microsoft.com/en-us/entra/id-governance/agent-lifecycle-policies> — 2026-10-06, updated 2026-12-02 — re-read
- **L16** Transition Copilot Studio and Foundry agent security capabilities to Microsoft Agent 365 — <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365> — 2026-06-02, updated 2026-07-01 — re-read
- **L17** Discover AI agents and assess security posture using Microsoft Defender — <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory> — 2026-11-03, updated 2026-11-04 — research
- **L18** Enable security for AI agents using Microsoft Defender — <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai> — 2026-10-30, updated 2026-12-02 — research
- **L19** Connected platforms in Microsoft Agent 365 — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms> — 2026-11-05, updated 2026-11-06 — re-read
- **L20** Microsoft Agent 365 service description — <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365> — 2026-11-18, updated 2026-11-25 — re-read
- **L21** Manage Entra Agent IDs (Copilot Studio) — <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities> — 2026-08-21, updated 2026-11-17 — re-read
- **L22** Microsoft Agent 365 integration with Foundry — <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration> — 2026-08-26, updated 2026-11-30 — re-read
- **L23** Agent Registry convergence with Microsoft Agent 365 — <https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence> — 2026-04-05, updated 2026-11-17 — re-read
- **L24** Understand MCP server options in Agent 365 — <https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview> — 2026-11-18, updated 2026-11-19 — re-read
- **L25** Microsoft Agent 365 overview — <https://learn.microsoft.com/en-us/microsoft-agent-365/overview> — 2026-11-11, updated 2026-11-26 — re-read
- **L26** Data handling, data residency, and compliance in Agent 365 observability — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance> — 2026-10-20, updated 2026-10-21 — re-read (linked from L19 and V3)
- **L27** In development – Microsoft Intune — <https://learn.microsoft.com/en-us/intune/whats-new/in-development> — 2026-11-30, updated 2026-12-01 — re-read (linked from V2)
- **L50** Create an agent identity blueprint (Entra Agent ID; was X9) — <https://learn.microsoft.com/en-us/entra/agent-id/create-blueprint> — 2026-11-06, updated 2026-11-17 — read 2026-12-03 (runbook fact-check; same for L51 to L91)
- **L51** Agent identity blueprints in Microsoft Entra Agent ID — <https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint> — 2026-11-06, updated 2026-11-17
- **L52** The agent's user account in Microsoft Entra Agent ID — <https://learn.microsoft.com/en-us/entra/agent-id/agent-users> — 2026-11-06, updated 2026-11-17
- **L53** Create and delete an agent's user account — <https://learn.microsoft.com/en-us/entra/agent-id/create-delete-agent-user-account> — 2026-10-29, updated 2026-11-17
- **L54** Frequently asked questions about Microsoft Entra Agent ID (includes the blueprint limits once cited as X10) — <https://learn.microsoft.com/en-us/entra/agent-id/faq> — 2026-11-13, updated 2026-11-17
- **L55** Administrative relationships in Microsoft Entra Agent ID (owners, sponsors and managers) — <https://learn.microsoft.com/en-us/entra/agent-id/agent-owners-sponsors-managers> — 2026-04-16, updated 2026-09-03
- **L56** Create an identity for your agent with Microsoft Graph (preview) — <https://learn.microsoft.com/en-us/entra/agent-id/create-single-instance-agent> — 2026-11-06, updated 2026-11-17
- **L57** Configure inheritable permissions for agent identity blueprints (was X7) — <https://learn.microsoft.com/en-us/entra/agent-id/configure-inheritable-permissions-blueprints> — 2026-11-06, updated 2026-11-17
- **L58** Inheritable permissions and required resource access (was X8) — <https://learn.microsoft.com/en-us/entra/agent-id/concept-inheritable-permissions> — 2026-04-30, updated 2026-11-17
- **L59** Microsoft Entra Agent ID logs (Learn version of G5) — <https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents> — 2026-11-06, updated 2026-11-17
- **L60** agentSignIn resource type, microsoft.graph.agentic (Graph beta reference) — <https://learn.microsoft.com/en-us/graph/api/resources/agentic-agentsignin?view=graph-rest-beta> — 2025-05-01, updated 2026-07-04
- **L61** Disable agent identities in your tenant — <https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities> — 2026-11-05, updated 2026-11-17
- **L62** Secure autonomous agents with Conditional Access — <https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents> — 2026-07-31, updated 2026-10-07
- **L63** Recreate Copilot Studio agents in Microsoft Entra Agent ID (was X11) — <https://learn.microsoft.com/en-us/entra/agent-id/migrate-copilot-studio-agents-to-agent-id> — 2026-11-05, updated 2026-11-17
- **L64** Migrate Copilot Studio agents to Microsoft Entra Agent ID (preview) — <https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-migrate-api-entra-agent-identity> — 2026-09-24, updated 2026-10-17
- **L65** Agent 365 CLI `setup` command reference — <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/setup> — 2026-10-01, updated 2026-10-15
- **L66** Agent 365 Package Management API overview (Learn version of G4) — <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/package/overview> — 2026-11-13, updated 2026-11-18
- **L67** List packages (Package Management API) — <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/package/copilotpackages-list> — 2026-10-30, updated 2026-11-11
- **L68** Graph API for agent registry and agent details — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/graph-api> — 2026-02-24, updated 2026-08-04
- **L69** Agent Registration API overview (preview) — <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/agent-registration/overview> — 2026-04-30
- **L70** Manage agent registry in Microsoft 365 admin center — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview> — 2026-11-06, updated 2026-11-16
- **L71** Agent management roles and permissions in Microsoft 365 admin center — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms> — 2026-05-08, updated 2026-10-23
- **L72** Manage agents across multiple tenants in the Microsoft 365 admin center (preview) — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-multi-tenant> — 2026-11-09
- **L73** Agent activity sync to Azure Monitor overview (preview) — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor> — 2026-11-17, updated 2026-11-18
- **L74** Agent settings in Microsoft 365 admin center — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings> — 2026-09-03, updated 2026-10-23
- **L75** Preview Microsoft Agent 365 features through the Frontier program — <https://learn.microsoft.com/en-us/microsoft-agent-365/frontier> — 2026-11-30, updated 2026-12-01
- **L76** Govern tools with Microsoft Agent 365 and Azure API Management (preview) (was X14) — <https://learn.microsoft.com/en-us/azure/api-management/agent-365> — 2026-09-24, updated 2026-10-28
- **L77** What is Dynamic permissions? (Preview) (was X19) — <https://learn.microsoft.com/en-us/entra/id-governance/dynamic-permissions-overview> — 2026-11-19
- **L78** Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune — <https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings> — 2026-05-29, updated 2026-07-01
- **L79** Use Intune properties catalog to collect device properties from Windows devices — <https://learn.microsoft.com/en-us/intune/device-configuration/collect-device-properties> — 2026-07-01, updated 2026-09-28
- **L80** What's new in Microsoft Intune — <https://learn.microsoft.com/en-us/intune/whats-new/> — 2026-11-30, updated 2026-12-01
- **L81** Configure actions for noncompliant devices in Intune — <https://learn.microsoft.com/en-us/intune/device-security/compliance/configure-noncompliance-actions> — 2026-11-11, updated 2026-11-20
- **L82** How to view MCP traffic logs in Global Secure Access (preview) — <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-view-model-context-protocol-logging> — 2026-03-31, updated 2026-06-26
- **L83** Global Secure Access integration with Microsoft Sentinel — <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-sentinel-integration> — 2026-06-04, updated 2026-06-15
- **L84** AgentsInfo (advanced hunting schema reference) — <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table> — 2026-06-03, updated 2026-10-13
- **L85** Detect and investigate threats to AI agents using Microsoft Defender (preview) — <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection> — 2026-08-07, updated 2026-11-17
- **L86** column_ifexists() (KQL reference) — <https://learn.microsoft.com/en-us/kusto/query/column-ifexists-function> — 2025-01-09, updated 2025-05-25
- **L87** Use Microsoft Purview to manage data security and compliance for Microsoft Agent 365 — <https://learn.microsoft.com/en-us/purview/ai-agent-365> — 2026-05-01, updated 2026-06-25
- **L88** Microsoft Execution Containers overview — <https://learn.microsoft.com/en-us/windows/apps/develop/mxc/> — 2026-12-02, updated 2026-12-03
- **L89** MXC containment options and platform support — <https://learn.microsoft.com/en-us/windows/apps/develop/mxc/platform-support> — 2026-10-15, updated 2026-10-27
- **L90** Client ID Metadata Documents in Microsoft Entra ID (preview) — <https://learn.microsoft.com/en-us/entra/agent-id/client-id-metadata-documents> — 2026-10-30, updated 2026-11-19
- **L91** Policy templates (Agent 365) — <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template> — 2026-07-08, updated 2026-10-23

### 8.2 Microsoft news, blogs and roadmap

- **N1** Microsoft Ignite 2026 Book of News — <https://news.microsoft.com/events/ignite/2026/book-of-news/> — 2026-11-17 (modified 2026-11-19 per research) — re-read
- **N2** Microsoft Execution Containers: policy-driven containment for AI agents (Windows Developer Blog) — <https://blogs.windows.com/windowsdeveloper/2026/10/07/microsoft-execution-containers-policy-driven-containment-for-ai-agents/> — 2026-10-07 — re-read
- **N3** Enterprise Deployment of Governed Agents on Windows (Windows Developer Blog) — <https://blogs.windows.com/windowsdeveloper/2026/11/17/enterprise-deployment-of-governed-agents-on-windows/> — 2026-11-17 — re-read (URL found by search on 2026-12-02)
- **N4** Microsoft Build 2026: securing code, agents and models across the development lifecycle (Microsoft Security blog) — <https://www.microsoft.com/en-us/security/blog/2026/06/02/microsoft-build-2026-securing-code-agents-and-models-across-the-development-lifecycle/> — 2026-06-02 (no modified date on re-read; research noted 2026-07-01) — re-read
- **N5** Microsoft 365 roadmap, items tagged or related to Agent 365 — <https://www.microsoft.com/en-us/microsoft-365/roadmap?searchterms=agent%20365> — public feed pulled 2026-12-02 (items 558448, 559615, 577862, 570671, 577548, 575292, 576843, 577834, 567667, 567893, 573169)
- **N6** Security for the agentic era, powered by Microsoft Perception (Microsoft Security blog) — <https://www.microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception/> — 2026-11-17 — re-read (URL found by search)
- **N7** Agents are your newest insiders. Security must move at their speed. (Microsoft Security blog) — <https://www.microsoft.com/en-us/security/blog/2026/10/19/agents-are-your-newest-insiders-security-must-move-at-their-speed/> — 2026-10-19 — located by search, not read

### 8.3 Microsoft Tech Community

- **T1** What's new in Microsoft Agent 365: Ignite 2026 — <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753> — 2026-11-17, updated 2026-12-02 (v7.0) — re-read
- **T2** A guide to governing local AI agents with Intune — <https://techcommunity.microsoft.com/blog/IntuneCustomerSuccess/a-guide-to-governing-local-ai-agents-with-intune/4573284> — 2026-11-17 — re-read
- **T3** Microsoft Entra Ignite 2026 announcements ("AI is changing access…") — <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456> — 2026-11-17, updated 2026-11-23 (v6.0) — re-read
- **T4** Ignite 2026: What's new in Microsoft Defender & Sentinel — <https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/ignite-2026-whats-new-in-microsoft-defender--sentinel/4569975> — 2026-11-17, updated 2026-11-18 (v2.0) — re-read
- **T5** Secure the data that fuels AI with Microsoft Purview — <https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-the-data-that-fuels-ai-with-microsoft-purview/4573266> — 2026-11-17 — re-read
- **T6** What's new in Agent 365 – July 2026 — <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365-%E2%80%93-july-2026/4543654> — 2026-08-04, updated 2026-08-06 — re-read
- **T7** Microsoft 365 E7 and Agent 365 are now generally available — <https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295> — 2026-05-01 — re-read
- **T8** What's new in Agent 365: May 2026 — <https://techcommunity.microsoft.com/blog/agent-365-blog/what%E2%80%99s-new-in-agent-365-may-2026/4516340> — 2026-05-01, updated 2026-06-08 (v4.0) — re-read
- **T9** Multi-tenant management: tenants, agents and AI spend in one place — <https://techcommunity.microsoft.com/blog/microsoft_365blog/multi-tenant-management-tenants-agents-and-ai-spend-in-one-place/4573372> — 2026-11-17 — research
- **T10** What's new in Agent 365 – September 2026 — <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365---september-2026/4560803> — 2026-09-30 — re-read
- **T11** Introducing Microsoft Agent 365 Business Analytics — <https://techcommunity.microsoft.com/blog/ai-finops-blog/introducing-microsoft-agent-365-business-analytics-turn-ai-investment-into-busin/4574149> — 2026-11-17 (v3.0 same day) — re-read
- **T12** What's new in Agent 365 – June 2026 — <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365-%E2%80%93-june-2026/4535107> — published 2026-07-08 — re-read (URL found by search; the research cited "the June 2026 Agent 365 update")
- **T13** Now generally available: Discover local AI agents with Microsoft Defender — <https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/now-generally-available-discover-local-ai-agents-with-microsoft-defender/4568216> — 2026-10-28 (byline 2026-10-29) — re-read (the research's "GA blog 2026-10-28")
- **T14** What's New in Microsoft Intune at Microsoft Ignite — <https://techcommunity.microsoft.com/blog/microsoftintuneblog/what%E2%80%99s-new-in-microsoft-intune-at-microsoft-ignite/4570003> — 2026-11-17, updated 2026-11-18 (v4.0) — re-read (the research's "Intune Ignite blog")

### 8.4 Microsoft GitHub

- **G1** GitHub MCP Registry: Microsoft MCP Server for Enterprise / IT Admins — <https://github.com/mcp/microsoft/EnterpriseMCP> — undated README; GA announced 2026-11-17 — re-read
- **G2** GitHub Copilot for Azure, `entra-agent-id` SKILL.md — <https://github.com/microsoft/GitHub-Copilot-for-Azure/blob/main/plugin/skills/entra-agent-id/SKILL.md> — cited by C12; not read
- **G3** microsoft/Agent365-devTools issue #129 (closed 2026-01-28 per C20) — <https://github.com/microsoft/Agent365-devTools/issues/129> — URL built from the repository and issue number given in the research; not opened
- **G4** MicrosoftDocs m365copilot-docs: Agent 365 Package Management API (overview 2026-11-13, list 2026-10-30) — research; URL not captured
- **G5** MicrosoftDocs entra-docs: `sign-in-audit-logs-agents.md` (2026-11-06) — research; URL not captured

### 8.5 MVP and community (third-party)

- **C1** Intune AI Agent Compliance: Gating Shadow AI on Windows After Ignite 2026 — <https://blog.thomasmarcussen.com/intune-ai-agent-compliance-ignite-2026/> — 2026-11-18 — re-read
- **C2** Microsoft Ignite 2026: Identity Recap — <https://www.cloud-architekt.net/microsoft-ignite-2026-identity-recap/> — 2026-11-22 — re-read
- **C3** Blocking Shadow AI on Windows Endpoints: A Practical Guide to the Agent 365 Shadow AI Page — <https://www.zakitpro.com/security/shadow-ai-detection-blocking-intune-agent-365/> — 2026-05-09, updated 2026-10-19 — research
- **C4** Intune and AI - Shadow AI detection / prevention — <https://wolkenman.wordpress.com/2026/08/03/intune-and-ai-shadow-ai-detection/> — 2026-08-03, modified 2026-08-07 — research
- **C5** Manage and Monitor 40 Local AI Agents in Microsoft 365 Admin Centre — <https://www.anoopcnair.com/40-local-ai-agents-in-microsoft-365-admin/> — 2026-11-24 — re-read
- **C6** Protect AI Agents with Microsoft Defender for Endpoint — <https://jannikreinhard.com/defender-ai-agent-runtime-protection/> — 2026-06-26, modified 2026-07-28 — research
- **C7** From Shadow AI to Runtime Protection: Governing Claude Code and Codex with Microsoft Defender — <https://blog.eriteach.com/en/posts/defender-local-ai-agent-discovery-runtime-protection/> — 2026-10-05 — research
- **C8** Securing MCP Traffic with Entra GSA – Part II — <https://cybergeeks.cloud/2026/11/entra-internet-access-mcp-firewall/> — 2026-11-20 — re-read
- **C9** Securing MCP Traffic with Entra GSA – Part I — <https://cybergeeks.cloud/2026/11/entra-gsa-mcp-protection/> — 2026-11-20 — research
- **C10** Microsoft Agent 365 Admin Field Guide 2026 — <https://www.tiagoscarvalho.com/microsoft-365-copilot/agent-365-admin-field-guide> — 2026-05-28, updated 2026-06-17 — research
- **C11** Step-by-Step guide to Microsoft Entra Agent ID – Part 03: Attribute-Driven Conditional Access Policy for Agent Identities — <https://www.rebeladmin.com/agent-identities-ca01/> — 2026-06-03 — research
- **C12** Step-by-Step guide to Microsoft Entra Agent ID – Part 02: Agent identity blueprints and Agent Identities — <https://www.rebeladmin.com/microsoft-entra-agent-identity-part2/> — 2026-05-18 — research
- **C13** Digging deep into Entra agent identities – #1 — <https://goodworkaround.com/2026/02/02/digging-deep-into-entra-agent-identities/> — 2026-02-02 — research
- **C14** Digging deep into Entra agent identities – #2 — <https://goodworkaround.com/2026/02/04/digging-deep-into-entra-agent-identities-2/> — 2026-02-04 — research
- **C15** Creating Entra Agent ID Blueprints and Identities with PowerShell and .NET — <https://www.willvelida.com/posts/entra-agent-id-create-agent-blueprints-and-identities/> — 2026-02-28 — research
- **C16** Microsoft Ignite 2026: Intune, Copilot and Agent Governance — <https://jannikreinhard.com/microsoft-ignite-2026-ai-intune-agent-governance/> — 2026-11-18 — research
- **C17** Securing Local AI Agents After Ignite 2026: Claude Code, Copilot CLI and the MCP Firewall — <https://cloudsecurityinsider.com/blog/securing-local-ai-agents-ignite-2026/> — 2026-11-19 — research
- **C18** Managing Entra Agent Identities for Copilot Studio — <https://platformsofpower.net/managing-entra-agent-identities-for-copilot-studio/> — 2026-03-01, modified 2026-03-03 — research
- **C19** Delving into Agent 365 – Configuring and Building My First Agent — <https://simondoy.com/2026/01/05/delving-into-configuring-and-building-my-first-microsoft-agent-365-agent/> — 2026-01-05, updated 2026-04-26 — research
- **C20** Exploring the Agent 365 CLI — <https://nullpointer.se/exploring-agent-365-cli.html> — 2025-12-26 — research

### 8.6 Vendor, partner and consultancy content (third-party, commercial interest)

- **V1** Shadow AI in Microsoft 365: four layers and a blind spot (Syskit, sells a governance product) — <https://www.syskit.com/blog/shadow-ai-microsoft> — 2026-11-23 — research
- **V2** Govern Local AI Agents: Intune, Defender, MXC After Ignite (Big Hat Group, consultancy; statuses as of 21 Nov) — <https://www.bighatgroup.com/blog/govern-local-ai-agents-intune-defender-mxc-ignite-2026/> — 2026-11-25 — re-read
- **V3** Entra Agent ID gives Claude Code its own audit trail (Technspire, consultancy) — <https://technspire.com/en/blog/entra-agent-id-gives-claude-code-its-own-audit-trail> — 2026-11-19 — re-read
- **V4** AI connectors and MCP servers: how to control which assistants reach your business apps, and where Microsoft's tools stop (o365hq, partner) — <https://o365hq.com/blog/ai-connectors-and-mcp-servers-how-to-control-which-assistants-reach-your-business-apps> — 2026-11-11 — research
- **V5** Microsoft Ignite 2026 Recap for Microsoft 365 Admins (cloudcapsule) — <https://www.cloudcapsule.io/blog/ignite-2026-admin-checklist-agents-copilot/> — 2026-11-20 — research
- **V6** Practice Checkpoint 2: Setting Agent Identity Permissions (Semperis) — <https://www.semperis.com/blog/setting-agent-identity-permissions> — 2026-07-10 — research
- **V7** Where Things Might Go Wrong with Agent Identities in Entra ID – and How to Prevent Disaster (Semperis) — <https://www.semperis.com/blog/prevent-entra-agent-identity-disaster> — 2026-07-13 — research
- **V8** Microsoft Agent 365: what it does, how it is licensed and who needs a license (o365hq, self-described Microsoft partner) — <https://o365hq.com/blog/microsoft-agent-365-what-it-does-licensing-and-who-needs-a-license> — 2026-11-11 — re-read
- **V9** Agent Registries: No Cloud Sees All Your AI Agents (QueryNow) — <https://www.querynow.com/blog/microsoft-aws-google-agent-registry-none-sees-all-your-agents-275604> — 2026-11-10 — research

### 8.7 Referenced in the research or linked from read pages, but not read here

- **X1** Practice Checkpoint 1: Building Agent ID with MS Graph (2026-06-30) — URL not captured
- **X2** "Microsoft puts tool-level governance on MCP servers" (vendor analysis, 2026-11-18) — URL not captured
- **X3** Third-party post documenting the Agent 365 tooling servers to Work IQ MCP rebrand (2026-04-06) — URL not captured
- **X4** Third-party Ignite recap saying granular MCP policies are GA (2026-11-18) — URL not captured
- **X5** Copilot Studio "What's new" (July 2026 entry on automatic Agent IDs) — URL not captured
- **X6** Choose an Agent 365 integration option (Learn, 2026-09-30) — <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/choose-integration-option> (resolved from L19's relative link; not read)
- **X7** Configure inheritable permissions for agent identity blueprints (Learn, 2026-11-06) — URL not captured
- **X8** Inheritable permissions concept page (Learn, 2026-04-30) — URL not captured
- **X9** Create an agent identity blueprint (Learn, 2026-11-06) — URL not captured
- **X10** Agent ID service limits (Learn, 2026-11-13) and Agent ID FAQ — URL not captured
- **X11** Recreate Copilot Studio agents with Entra Agent ID (Learn, 2026-11-05) — URL not captured
- **X12** Entra page on the Copilot Studio blueprint (Learn, 2026-10-28) — URL not captured
- **X13** Microsoft Foundry governance, formerly Foundry Control Plane (Learn, 2026-11-10) — URL not captured
- **X14** Govern tools with Microsoft Agent 365 and Azure API Management (preview) — <https://learn.microsoft.com/en-us/azure/api-management/agent-365> (linked from L9; not read)
- **X15** Entra Agent ID what's new (dated 2026-10-23) — URL not captured
- **X16** MDE July 2026 release note on the Beta channel — URL not captured
- **X17** Microsoft Licensing FAQ for Agent 365 — <https://www.microsoft.com/licensing/faqs/122> (linked from L25; not read; summarized by V8)
- **X18** Microsoft Security blog, 2026-05-01: Microsoft Agent 365, now generally available, expands capabilities and integrations — <https://www.microsoft.com/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/> (linked from L25; not read)
- **X19** What is Dynamic permissions? (Preview) — <https://learn.microsoft.com/en-us/entra/id-governance/dynamic-permissions-overview> (located by search; not read)
- **X20** Message center MC1484008 — via V9; not read
- **X21** Ignite sessions BRK339, BRK340, BRK343, BRK344, BRK391, LTG1237, LTG1238 — named in sources; not watched

[L1]: https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents
[L2]: https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix
[L3]: https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-runtime-protection-overview
[L4]: https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection
[L5]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai
[L6]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local
[L7]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers
[L8]: https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection
[L9]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway
[L10]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server
[L11]: https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall
[L12]: https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-manage-internet-access-profile
[L13]: https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id
[L14]: https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy
[L15]: https://learn.microsoft.com/en-us/entra/id-governance/agent-lifecycle-policies
[L16]: https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365
[L17]: https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory
[L18]: https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai
[L19]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms
[L20]: https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365
[L21]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities
[L22]: https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration
[L23]: https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence
[L24]: https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview
[L25]: https://learn.microsoft.com/en-us/microsoft-agent-365/overview
[L26]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance
[L27]: https://learn.microsoft.com/en-us/intune/whats-new/in-development
[L50]: https://learn.microsoft.com/en-us/entra/agent-id/create-blueprint
[L51]: https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint
[L52]: https://learn.microsoft.com/en-us/entra/agent-id/agent-users
[L53]: https://learn.microsoft.com/en-us/entra/agent-id/create-delete-agent-user-account
[L54]: https://learn.microsoft.com/en-us/entra/agent-id/faq
[L55]: https://learn.microsoft.com/en-us/entra/agent-id/agent-owners-sponsors-managers
[L56]: https://learn.microsoft.com/en-us/entra/agent-id/create-single-instance-agent
[L57]: https://learn.microsoft.com/en-us/entra/agent-id/configure-inheritable-permissions-blueprints
[L58]: https://learn.microsoft.com/en-us/entra/agent-id/concept-inheritable-permissions
[L59]: https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents
[L60]: https://learn.microsoft.com/en-us/graph/api/resources/agentic-agentsignin?view=graph-rest-beta
[L61]: https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities
[L62]: https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents
[L63]: https://learn.microsoft.com/en-us/entra/agent-id/migrate-copilot-studio-agents-to-agent-id
[L64]: https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-migrate-api-entra-agent-identity
[L65]: https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/setup
[L66]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/package/overview
[L67]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/package/copilotpackages-list
[L68]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/graph-api
[L69]: https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/agent-registration/overview
[L70]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview
[L71]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms
[L72]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-multi-tenant
[L73]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor
[L74]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings
[L75]: https://learn.microsoft.com/en-us/microsoft-agent-365/frontier
[L76]: https://learn.microsoft.com/en-us/azure/api-management/agent-365
[L77]: https://learn.microsoft.com/en-us/entra/id-governance/dynamic-permissions-overview
[L78]: https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings
[L79]: https://learn.microsoft.com/en-us/intune/device-configuration/collect-device-properties
[L80]: https://learn.microsoft.com/en-us/intune/whats-new/
[L81]: https://learn.microsoft.com/en-us/intune/device-security/compliance/configure-noncompliance-actions
[L82]: https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-view-model-context-protocol-logging
[L83]: https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-sentinel-integration
[L84]: https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table
[L85]: https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection
[L86]: https://learn.microsoft.com/en-us/kusto/query/column-ifexists-function
[L87]: https://learn.microsoft.com/en-us/purview/ai-agent-365
[L88]: https://learn.microsoft.com/en-us/windows/apps/develop/mxc/
[L89]: https://learn.microsoft.com/en-us/windows/apps/develop/mxc/platform-support
[L90]: https://learn.microsoft.com/en-us/entra/agent-id/client-id-metadata-documents
[L91]: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template
[N1]: https://news.microsoft.com/events/ignite/2026/book-of-news/
[N2]: https://blogs.windows.com/windowsdeveloper/2026/10/07/microsoft-execution-containers-policy-driven-containment-for-ai-agents/
[N3]: https://blogs.windows.com/windowsdeveloper/2026/11/17/enterprise-deployment-of-governed-agents-on-windows/
[N4]: https://www.microsoft.com/en-us/security/blog/2026/06/02/microsoft-build-2026-securing-code-agents-and-models-across-the-development-lifecycle/
[N5]: https://www.microsoft.com/en-us/microsoft-365/roadmap?searchterms=agent%20365
[N6]: https://www.microsoft.com/en-us/security/blog/2026/11/17/security-for-the-agentic-era-powered-by-microsoft-perception/
[N7]: https://www.microsoft.com/en-us/security/blog/2026/10/19/agents-are-your-newest-insiders-security-must-move-at-their-speed/
[T1]: https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753
[T2]: https://techcommunity.microsoft.com/blog/IntuneCustomerSuccess/a-guide-to-governing-local-ai-agents-with-intune/4573284
[T3]: https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456
[T4]: https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/ignite-2026-whats-new-in-microsoft-defender--sentinel/4569975
[T5]: https://techcommunity.microsoft.com/blog/microsoft-security-blog/secure-the-data-that-fuels-ai-with-microsoft-purview/4573266
[T6]: https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365-%E2%80%93-july-2026/4543654
[T7]: https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295
[T8]: https://techcommunity.microsoft.com/blog/agent-365-blog/what%E2%80%99s-new-in-agent-365-may-2026/4516340
[T9]: https://techcommunity.microsoft.com/blog/microsoft_365blog/multi-tenant-management-tenants-agents-and-ai-spend-in-one-place/4573372
[T10]: https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365---september-2026/4560803
[T11]: https://techcommunity.microsoft.com/blog/ai-finops-blog/introducing-microsoft-agent-365-business-analytics-turn-ai-investment-into-busin/4574149
[T12]: https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-agent-365-%E2%80%93-june-2026/4535107
[T13]: https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/now-generally-available-discover-local-ai-agents-with-microsoft-defender/4568216
[T14]: https://techcommunity.microsoft.com/blog/microsoftintuneblog/what%E2%80%99s-new-in-microsoft-intune-at-microsoft-ignite/4570003
[G1]: https://github.com/mcp/microsoft/EnterpriseMCP
[G2]: https://github.com/microsoft/GitHub-Copilot-for-Azure/blob/main/plugin/skills/entra-agent-id/SKILL.md
[G3]: https://github.com/microsoft/Agent365-devTools/issues/129
[C1]: https://blog.thomasmarcussen.com/intune-ai-agent-compliance-ignite-2026/
[C2]: https://www.cloud-architekt.net/microsoft-ignite-2026-identity-recap/
[C3]: https://www.zakitpro.com/security/shadow-ai-detection-blocking-intune-agent-365/
[C4]: https://wolkenman.wordpress.com/2026/08/03/intune-and-ai-shadow-ai-detection/
[C5]: https://www.anoopcnair.com/40-local-ai-agents-in-microsoft-365-admin/
[C6]: https://jannikreinhard.com/defender-ai-agent-runtime-protection/
[C7]: https://blog.eriteach.com/en/posts/defender-local-ai-agent-discovery-runtime-protection/
[C8]: https://cybergeeks.cloud/2026/11/entra-internet-access-mcp-firewall/
[C9]: https://cybergeeks.cloud/2026/11/entra-gsa-mcp-protection/
[C10]: https://www.tiagoscarvalho.com/microsoft-365-copilot/agent-365-admin-field-guide
[C11]: https://www.rebeladmin.com/agent-identities-ca01/
[C12]: https://www.rebeladmin.com/microsoft-entra-agent-identity-part2/
[C13]: https://goodworkaround.com/2026/02/02/digging-deep-into-entra-agent-identities/
[C14]: https://goodworkaround.com/2026/02/04/digging-deep-into-entra-agent-identities-2/
[C15]: https://www.willvelida.com/posts/entra-agent-id-create-agent-blueprints-and-identities/
[C16]: https://jannikreinhard.com/microsoft-ignite-2026-ai-intune-agent-governance/
[C17]: https://cloudsecurityinsider.com/blog/securing-local-ai-agents-ignite-2026/
[C18]: https://platformsofpower.net/managing-entra-agent-identities-for-copilot-studio/
[C19]: https://simondoy.com/2026/01/05/delving-into-configuring-and-building-my-first-microsoft-agent-365-agent/
[C20]: https://nullpointer.se/exploring-agent-365-cli.html
[V1]: https://www.syskit.com/blog/shadow-ai-microsoft
[V2]: https://www.bighatgroup.com/blog/govern-local-ai-agents-intune-defender-mxc-ignite-2026/
[V3]: https://technspire.com/en/blog/entra-agent-id-gives-claude-code-its-own-audit-trail
[V4]: https://o365hq.com/blog/ai-connectors-and-mcp-servers-how-to-control-which-assistants-reach-your-business-apps
[V5]: https://www.cloudcapsule.io/blog/ignite-2026-admin-checklist-agents-copilot/
[V6]: https://www.semperis.com/blog/setting-agent-identity-permissions
[V7]: https://www.semperis.com/blog/prevent-entra-agent-identity-disaster
[V8]: https://o365hq.com/blog/microsoft-agent-365-what-it-does-licensing-and-who-needs-a-license
[V9]: https://www.querynow.com/blog/microsoft-aws-google-agent-registry-none-sees-all-your-agents-275604
[X6]: https://learn.microsoft.com/en-us/microsoft-agent-365/developer/choose-integration-option
[X14]: https://learn.microsoft.com/en-us/azure/api-management/agent-365
[X17]: https://www.microsoft.com/licensing/faqs/122
[X18]: https://www.microsoft.com/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/
[X19]: https://learn.microsoft.com/en-us/entra/id-governance/dynamic-permissions-overview
