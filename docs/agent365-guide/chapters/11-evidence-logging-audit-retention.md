---
title: "Evidence before change: logging, audit and retention"
slug: "evidence-logging-audit-retention"
part: "Part III. Phase 2: Foundation"
chapter: "11"
order: 11
summary: "Turn on every evidence source before the first control, so that every later test can be proven and nothing expires unseen."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses:
    - "Microsoft Agent 365 or Microsoft 365 E7"
    - "Microsoft Purview Audit (Standard); Audit (Premium) for retention policies beyond 180 days"
    - "Microsoft Entra ID P1 or P2 (30-day log retention; Microsoft Graph activity logs)"
    - "Microsoft Defender Suite, Microsoft 365 E5 or Microsoft 365 E7 (ISOC 90-day included retention)"
    - "Microsoft Defender for Cloud Apps (Microsoft 365 app connector, CloudAppEvents)"
    - "Azure subscription (Log Analytics, Application Insights, Microsoft Sentinel data lake; ingestion and retention are billed to the customer)"
    - "10-Year Audit Log Retention add-on (per user, only for 10-year audit retention)"
  roles:
    - "Audit Logs (Exchange Online)"
    - "View-Only Audit Logs (Exchange Online)"
    - "Security Administrator"
    - "Reports Reader"
    - "Global Administrator"
    - "Application Administrator or Cloud Application Administrator"
    - "Contributor or Owner (Azure subscription or resource group)"
    - "Owner, User Access Administrator or Role Based Access Control Administrator (data collection rule)"
    - "Log Analytics Contributor"
    - "Monitoring Metrics Publisher (Azure role assigned to a service principal, not to an administrator)"
control_objectives: ["CO6", "CO8"]
features:
  - name: "Microsoft Purview Audit (Standard)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/audit-solutions-overview"
    source_date: 2026-05-18
  - name: "Unified audit log ingestion (UnifiedAuditLogIngestionEnabled)"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/audit-log-enable-disable"
    source_date: 2026-06-19
  - name: "Agent 365 audit activities (AIInvokeAgent, AIExecuteTool, AIInferenceCall, AIGuardrail)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/audit-log-activities"
    source_date: 2026-11-03
  - name: "Microsoft 365 Admin Center Agent Management audit activities"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/audit-log-activities"
    source_date: 2026-11-03
  - name: "Microsoft Entra Agent ID logs (audit and sign-in)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents"
    source_date: 2026-11-06
  - name: "Microsoft Entra diagnostic settings"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-configure-diagnostic-settings"
    source_date: 2025-06-16
  - name: "Security for AI in Microsoft Defender"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
  - name: "Microsoft 365 app connector (Microsoft Defender for Cloud Apps)"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-cloud-apps/protect-office-365"
    source_date: 2026-07-03
  - name: "AgentsInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
  - name: "CloudAppEvents advanced hunting table"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table"
    source_date: 2025-05-15
  - name: "EntraIdSpnSignInEvents advanced hunting table"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-entraidspnsigninevents-table"
    source_date: 2026-07-27
  - name: "Microsoft Defender unified role-based access control (URBAC)"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/activate-defender-rbac"
    source_date: 2026-07-10
  - name: "Integrated Security Operations Center (ISOC)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/isoc-overview"
    source_date: 2026-10-22
  - name: "ISOC 90-day included retention"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention"
    source_date: 2026-11-24
  - name: "Microsoft Sentinel in the Microsoft Defender portal"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
  - name: "Microsoft Sentinel in the Azure portal"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
  - name: "Microsoft Sentinel data lake"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
  - name: "Auditing of Microsoft Sentinel data lake and graph activities"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/datalake/auditing-lake-activities"
    source_date: 2026-07-01
  - name: "Agent activity sync to Azure Monitor"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
  - name: "Agent365.Observability.OtelWrite Entra app role"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/grant-agent-365-permissions"
    source_date: 2026-06-23
  - name: "Agent 365 observability data store (30-day retention)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
  - name: "Log Analytics workspace data retention"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/azure-monitor/logs/data-retention-configure"
    source_date: 2026-09-02
  - name: "Administrator choice of which prompts and responses are synced"
    status: "Announced"
    evidence: "community"
    source: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
sources:
  - key: "a365-agent-actions"
    title: "Governance and lifecycle actions for agents available in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions"
    source_date: 2026-09-23
    accessed: 2026-12-10
  - key: "a365-otel-concepts"
    title: "Agent 365 observability concepts"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts"
    source_date: 2026-10-01
    accessed: 2026-12-10
  - key: "a365-observe"
    title: "Observe agents in Microsoft 365 Copilot"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/observe-agents-microsoft-365-copilot"
    source_date: 2026-10-01
    accessed: 2026-12-10
  - key: "a365-otel-distro"
    title: "Microsoft OpenTelemetry Distro"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/microsoft-opentelemetry"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "a365-data-residency"
    title: "Data handling, data residency, and compliance in Agent 365 observability"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
    accessed: 2026-12-10
  - key: "a365-activity-sync"
    title: "Agent activity sync to Azure Monitor overview (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "azmon-otelspans"
    title: "OTelSpans"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/otelspans"
    source_date: 2026-07-27
    accessed: 2026-12-10
  - key: "az-monitor-retention"
    title: "Manage data retention in a Log Analytics workspace"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/logs/data-retention-configure"
    source_date: 2026-09-02
    accessed: 2026-12-10
  - key: "xdr-agent-detect"
    title: "Detect and investigate threats to AI agents using Microsoft Defender (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
    accessed: 2026-12-10
  - key: "defender-ai-get-started"
    title: "Enable security for AI agents using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
    accessed: 2026-12-10
  - key: "entra-agent-logs"
    title: "Microsoft Entra Agent ID logs"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-diag-settings"
    title: "Configure Microsoft Entra diagnostic settings for activity logs"
    url: "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-configure-diagnostic-settings"
    source_date: 2025-06-16
    accessed: 2026-12-10
  - key: "entra-la-integrate"
    title: "Integrate Microsoft Entra logs with Azure Monitor logs"
    url: "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs"
    source_date: 2026-01-06
    accessed: 2026-12-10
  - key: "entra-log-options"
    title: "Log options for streaming to endpoints"
    url: "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-diagnostic-settings-logs-options"
    source_date: 2025-04-16
    accessed: 2026-12-10
  - key: "entra-log-retention"
    title: "Microsoft Entra data retention"
    url: "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention"
    source_date: 2026-01-06
    accessed: 2026-12-10
  - key: "foundry-obs-permissions"
    title: "Grant Agent 365 observability permissions"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/grant-agent-365-permissions"
    source_date: 2026-06-23
    accessed: 2026-12-10
  - key: "mda-o365"
    title: "How Defender for Cloud Apps helps protect your Microsoft 365 environment"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/protect-office-365"
    source_date: 2026-07-03
    accessed: 2026-12-10
  - key: "pv-audit-activities"
    title: "Audit log activities"
    url: "https://learn.microsoft.com/en-us/purview/audit-log-activities"
    source_date: 2026-11-03
    accessed: 2026-12-10
  - key: "pv-audit-copilot"
    title: "Audit logs for Copilot and AI applications"
    url: "https://learn.microsoft.com/en-us/purview/audit-copilot"
    source_date: 2026-08-26
    accessed: 2026-12-10
  - key: "pv-audit-enable"
    title: "Turn auditing on or off"
    url: "https://learn.microsoft.com/en-us/purview/audit-log-enable-disable"
    source_date: 2026-06-19
    accessed: 2026-12-10
  - key: "pv-audit-overview"
    title: "Learn about auditing solutions in Microsoft Purview"
    url: "https://learn.microsoft.com/en-us/purview/audit-solutions-overview"
    source_date: 2026-05-18
    accessed: 2026-12-10
  - key: "pv-audit-search"
    title: "Search the audit log"
    url: "https://learn.microsoft.com/en-us/purview/audit-search"
    source_date: 2026-06-19
    accessed: 2026-12-10
  - key: "sentinel-connect-xdr"
    title: "Stream data from Microsoft Defender XDR to Microsoft Sentinel in the Azure portal"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/connect-microsoft-365-defender"
    source_date: 2026-07-02
    accessed: 2026-12-10
  - key: "sentinel-lake-audit"
    title: "Audit log for Microsoft Sentinel data lake and graph in Microsoft Purview portal"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/datalake/auditing-lake-activities"
    source_date: 2026-07-01
    accessed: 2026-12-10
  - key: "sentinel-lake-onboarding"
    title: "Onboard to Microsoft Sentinel data lake and Microsoft Sentinel graph"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-onboarding"
    source_date: 2026-07-01
    accessed: 2026-12-10
  - key: "sentinel-lake-overview"
    title: "What is Microsoft Sentinel data lake?"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-overview"
    source_date: 2025-08-11
    accessed: 2026-12-10
  - key: "sentinel-tiers"
    title: "Manage tables, tiers, and retention in Sentinel"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention"
    source_date: 2026-07-02
    accessed: 2026-12-10
  - key: "sentinel-whats-new"
    title: "What's new in Microsoft Sentinel"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "defender-agentsinfo"
    title: "AgentsInfo"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table"
    source_date: 2026-06-03
    accessed: 2026-12-10
  - key: "xdr-cloudappevents"
    title: "CloudAppEvents"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table"
    source_date: 2025-05-15
    accessed: 2026-12-10
  - key: "xdr-dataprivacy"
    title: "Data security and retention in Microsoft Defender XDR"
    url: "https://learn.microsoft.com/en-us/defender-xdr/data-privacy"
    source_date: 2026-10-15
    accessed: 2026-12-10
  - key: "xdr-ah-overview"
    title: "Proactively hunt for threats with advanced hunting in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview"
    source_date: 2026-11-09
    accessed: 2026-12-10
  - key: "xdr-isoc-overview"
    title: "ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/isoc-overview"
    source_date: 2026-10-22
    accessed: 2026-12-10
  - key: "xdr-isoc-retention"
    title: "Data ingestion, retention, and billing for ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention"
    source_date: 2026-11-24
    accessed: 2026-12-10
  - key: "xdr-spnsignin"
    title: "EntraIdSpnSignInEvents"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-entraidspnsigninevents-table"
    source_date: 2026-07-27
    accessed: 2026-12-10
  - key: "xdr-urbac-activate"
    title: "Activate Microsoft Defender unified role-based access control (URBAC)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/activate-defender-rbac"
    source_date: 2026-07-10
    accessed: 2026-12-10
  - key: "xdr-urbac-create"
    title: "Create custom roles with Microsoft Defender unified RBAC"
    url: "https://learn.microsoft.com/en-us/defender-xdr/create-custom-rbac-roles"
    source_date: 2026-11-26
    accessed: 2026-12-10
  - key: "xdr-urbac-perms"
    title: "Microsoft Defender unified RBAC permissions details"
    url: "https://learn.microsoft.com/en-us/defender-xdr/custom-permissions-details"
    source_date: 2026-11-01
    accessed: 2026-12-10
  - key: "defender-whats-new"
    title: "What's new in Microsoft Defender XDR"
    url: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "tc-a365-ignite-2026"
    title: "What's new in Microsoft Agent 365: Ignite 2026"
    url: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
    accessed: 2026-12-10
---

Observability data in Agent 365 lives 30 days and is then deleted.[^a365-data-residency] A tenant that turns on nothing here has that window, plus whatever Audit (Standard) captured by default. Everything else is a copy taken before the window closes: Purview audit, Log Analytics, Sentinel, Application Insights. This chapter comes first because a control you cannot prove is a control you cannot defend.

**Evidence status:** every product statement here is documented by Microsoft on the dated page cited, unless marked `[community]`; sources read 2026-12-10. Nothing has been run in the book's lab, so every test card carries *Lab status: Not yet run*. Where Microsoft documents steps but not their order, the order is this guide's and says so.

## What this chapter builds

- A recorded `UnifiedAuditLogIngestionEnabled` value, with the audit record of the change.
- One Microsoft Entra diagnostic setting writing six log categories to a Log Analytics workspace.
- A Microsoft 365 app connector reading **Connected**, with the January 2026 reselection done.
- A written retention decision per store: period, retroactivity, who is billed.
- An agent activity sync (Preview) copying traces into a resource whose retention outlives 30 days.

## Prerequisites

[Chapter 10](/guides/agent-365/admin-roles-privileged-access) comes first: two procedures need a role that only runs safely under PIM. Test method: [Chapter 5](/guides/agent-365/acceptance-test-method). [Chapter 12](/guides/agent-365/tenant-enablement-billing) assigns the license and [Chapter 13](/guides/agent-365/device-network-azure-foundations) builds the Azure destinations; only P11.5's retention decision precedes them.

| | |
|---|---|
| Licenses | Microsoft Agent 365 or Microsoft 365 E7; Purview Audit (Standard), Premium past 180 days; Microsoft Entra ID P1 or P2 for 30-day retention and `MicrosoftGraphActivityLogs`;[^entra-log-retention] an Azure subscription, whose ingestion you pay for |
| Roles | `Audit Logs` (Exchange Online);[^pv-audit-enable] `Security Administrator`; `Reports Reader` for agent sign-ins;[^entra-agent-logs] `Application Administrator` to enable Microsoft 365 file monitoring, the connect action itself having no documented role;[^mda-o365] `Log Analytics Contributor`; direct Azure `Subscription Owner` for lake billing;[^sentinel-lake-onboarding] `Global Administrator` under PIM for activity sync |
| Already true | Agent 365 onboarded, one Microsoft 365 license assigned: Microsoft's precondition for the connector[^mda-o365] |

## Order of operations

```mermaid
flowchart TD
  P1["P11.1 Purview unified audit on and verified"]
  P2["P11.2 Entra diagnostic export to Log Analytics"]
  P3["P11.3 Security for AI, Microsoft 365 connector, URBAC"]
  P4["P11.4 Sentinel in the Defender portal and the lake tier"]
  P5["P11.5 Retention decision per store"]
  P6["P11.6 Agent activity sync, Preview"]
  P1 ==> P3
  P3 ==> P4
  P2 -.-> P3
  P4 -.-> P5
  P5 -.-> P6
  LEG1["Thick arrow: a dependency Microsoft documents"]
  LEG2["Dashed arrow: the order this guide recommends"]
```

Two arrows are documentation. Purview auditing must precede monitoring of Microsoft 365 activities in Defender for Cloud Apps.[^mda-o365] Once unified role-based access control (GA; Learn, 2026-07-10) is activated for a Sentinel workspace in P11.3 step 6, changing permissions in the Azure portal can cause sync errors, so URBAC is settled first.[^xdr-urbac-activate] The rest is this guide's order: each store's clock starts when you turn it on.

| # | Procedure | Reversible |
|---|---|---|
| 1 | P11.1 Purview audit | Yes, by PowerShell only |
| 2 | P11.2 Entra export | Yes, delete the setting[^entra-log-retention] |
| 3 | P11.3 Connector, URBAC | Yes; deactivate the workloads[^xdr-urbac-activate] |
| 4 | P11.4 Sentinel, lake | Barely: support request only[^sentinel-lake-onboarding] |
| 5 | P11.5 Retention | Partly; a 30-day grace |
| 6 | P11.6 Activity sync | Yes, but synced data stays[^a365-activity-sync] |

Wrong order breaks three ways: a connector connected before auditing carries nothing; a sync built before retention is set expires with its store; streaming enabled after an incident backfills nothing.[^xdr-isoc-retention]

## 11.1 Purview unified audit, on and verified

Microsoft Purview Audit (Standard) (No label; Learn, 2026-05-18) is on by default with a qualifying subscription and keeps records 180 days,[^pv-audit-overview] Small and Medium Business licenses and unmanaged trials excepted. Verify in **Exchange Online PowerShell**: in Security & Compliance PowerShell the same cmdlet reports `UnifiedAuditLogIngestionEnabled` as `False` even when auditing is on.[^pv-audit-enable]

Agent runtime activity writes `AIInvokeAgent`, `AIExecuteTool`, `AIInferenceCall` and `AIGuardrail`; seven admin operations — `BlockedAgent`, `UnblockedAgent`, `DeployedAgent`, `RemovedAgent`, `DeletedAgent`, `UpdatedAgent`, `UpdatedTenantSettings` — sit under **Microsoft 365 Admin Center Agent Management activities**.[^pv-audit-activities] Microsoft maps no registry action to those names, so do not write that a registry Block produces a `BlockedAgent` record (CM B32, Q17). The `CopilotInteraction` record carries `AgentId` and `AgentName` as properties of its own; `JailbreakDetected` sits inside `Messages` and `XPIADetected` inside `AccessedResources`, so neither filters at the top level.[^pv-audit-copilot]

None of the eleven names above contains a period, but some operation names in Microsoft's activity tables do, and the period belongs to the name. Keep it whenever an operation is named in a PowerShell command that searches the audit log or that creates an audit retention policy, an alert policy or an activity alert, and enclose the name in double quotation marks.[^pv-audit-activities]

## 11.2 Microsoft Entra sign-in and audit export

Entra keeps audit and sign-in logs seven days on Free and 30 days on P1 or P2, and "Log retention changes aren't retroactive",[^entra-log-retention] so a sign-in that ages out before export is gone.

No agent-specific category exists. Because agents sign in with user-delegated or app-only permissions, Microsoft states their "sign-ins might appear across each of the four sign-in log types".[^entra-agent-logs] **Selecting all four is this guide's design, not Microsoft's**, and with `AuditLogs` and `MicrosoftGraphActivityLogs` the setting carries six: `AuditLogs`, `SignInLogs`, `NonInteractiveUserSIgnInLogs`, `ServicePrincipalSignInLogs`, `ManagedIdentitySignInLogs` and `MicrosoftGraphActivityLogs`, which Microsoft does recommend pairing with `SignInLogs`.[^entra-log-options] Graph collection starts only when that category is enabled, so the gap before it stays empty.[^entra-log-retention] The capital "I" in `NonInteractiveUserSIgnInLogs` is Microsoft's spelling. A selected category may still show nothing: preview categories can stay empty until GA.[^entra-diag-settings]

`EntraIdSpnSignInEvents` (GA; Learn, 2026-07-27) has no agent column; its only column containing "agent" is `UserAgent`.[^xdr-spnsignin] The documented-parts-only route, this guide's design, joins a watchlist of `AgentsInfo` (Preview; Learn, 2026-11-16)[^defender-whats-new] `EntraAgentId` values, the agent's enterprise application object ID,[^defender-agentsinfo] to service-principal sign-ins. CM B31.

## 11.3 Defender XDR, Security for AI and the Microsoft 365 connector

Security for AI in Microsoft Defender carries no status banner: No label (Learn, 2026-10-30). Onboarding to Agent 365 enables it automatically, and **Enable** set to **Off** stops that collection.[^defender-ai-get-started] It is the chapter's master switch; Copilot Studio real-time protection onboards separately ([Section 26.2](/guides/agent-365/copilot-studio-protection-retirement)).

Three components decide whether agent activity reaches Defender. **Microsoft Entra Users and groups** is on by default and a prerequisite for all monitoring; **Microsoft Entra ID Management events** and **Microsoft 365 activities** are Microsoft's two for AI agent monitoring.[^defender-ai-get-started] The older page (2026-07-03) instead recommends selecting all, warning that some threat detection and response functions fail unless all required components are selected; both are printed here. Sign-in coverage is narrower than it looks: only interactive and legacy-protocol Microsoft Entra sign-ins are surfaced, so an agent's app-only, service-principal and managed-identity sign-ins come from P11.2's export, and a Defender query for them returns no rows and no error.[^mda-o365]

> **A connector configured before January 2026 needs reselecting.** Microsoft added the default component values in January 2026, so a tenant configured earlier has to re-pick every default component and select **Connect** again before its configuration matches.[^mda-o365] A connector still reading **Connected** proves nothing, and Microsoft says neither what is missing nor how to tell.

Reading the evidence needs less: `Security operations > Security data > Security data basics (read)` is the least-privileged hunting permission,[^xdr-ah-overview][^xdr-urbac-perms] granted through a custom role.[^xdr-urbac-create] Without the connector, alerts and incidents for Copilot Studio agent actions do not reach Defender.[^defender-ai-get-started]

## 11.4 Microsoft Sentinel in the Defender portal, and the data lake

Microsoft Sentinel in the Defender portal is GA (Learn, 2026-11-16); after 2027-03-31 it is unsupported in the Azure portal, a date that has moved once, so [Section 46.2](/guides/agent-365/deadline-register) re-checks it.[^sentinel-whats-new]

The Microsoft Sentinel data lake (GA; Learn, 2026-11-16)[^sentinel-whats-new] is the least reversible step here, and two pages disagree on how it is reached: the separate lake onboarding of 2026-07-01 covers tenants onboarded before 2026-09-23;[^sentinel-lake-onboarding] after that date the 2026-11-16 page folds the lake into Sentinel onboarding, with the lake tier enabled from **Microsoft Sentinel** > **Configuration** > **Tables**.[^sentinel-whats-new] **The book follows the later page.** Under both, every Defender-connected workspace in the region joins, you cannot choose which, and offboarding one needs a Microsoft Defender support request; where your Microsoft 365 data is not already in that region, onboarding consents to ingesting it there. Billing setup needs the direct subscription owner, which Microsoft states a management-group-level owner is not. Onboarding creates a managed identity prefixed `msg-resources-` holding **Azure Reader**, which must not be deleted, and Azure Policy can block it with `DL103`, cleared by exempting `Microsoft.SentinelPlatformServices/sentinelplatformservices`.[^sentinel-lake-onboarding] Reading the lake's audit records needs `View-Only Audit Logs` or `Audit Logs` in Exchange Online.[^sentinel-lake-audit]

## 11.5 A retention plan per store

Three retention rules apply, and blurring them is how evidence disappears. Azure Monitor and Sentinel apply an increase to data already ingested, a decrease only after a 30-day wait.[^az-monitor-retention][^sentinel-tiers] Defender's extended retention and streaming cover new data only: "Data that was collected before you enabled extended retention isn't backfilled".[^xdr-isoc-retention] A Purview 10-year policy is not retroactive and cannot cover records written before it existed.[^pv-audit-overview]

Three pages disagree on the Defender hunting lookback: 90 days for Microsoft 365 E5, no date or ISOC condition (2026-10-15);[^xdr-dataprivacy] 30 days during this phase of the preview (2026-10-22);[^xdr-isoc-overview] up to 90 days for eligible customers from 2026-11-15 (2026-11-24).[^xdr-isoc-retention] **This book follows the newest.** Whether the benefit is automatic or tenant-enabled is unknown. In an ISOC tenant the ranges below do not establish what a given ISOC XDR table supports, so read the per-table options in the portal.[^sentinel-tiers]

**T11.1 Retention by store.**

| Store | Default | Extendable to | Retroactive? Grace? | Who pays | Page (ms_date) |
|---|---|---|---|---|---|
| Agent 365 observability store | 30 days, then deleted | — | n/a | Microsoft | `a365-residency` (2026-10-20) |
| Agent activity history | 30 days | — | n/a | Microsoft | `a365-observe` (2026-10-01)[^a365-observe] |
| Purview Audit (Standard) | 180 days | Premium: 1 year for Entra ID, Exchange, OneDrive and SharePoint only; all others, Agent 365 operations included, stay 180 days unless a policy extends them; 10 years with the add-on | No; none | License | `pv-audit-overview` (2026-05-18) |
| Entra portal logs | 7 days Free; 30 days P1/P2 | Export only | No; none | License | `entra-retention` (2026-01-06) |
| Defender hunting | 30 days | 90 with eligible ISOC; 180 streamed | New data only | Customer | `xdr-hunting` (2026-11-09); `xdr-isoc-retention` (2026-11-24) |
| `AgentsInfo` | 30 days, excluded from the 90-day benefit | 180 streamed | New data only | Customer | `xdr-isoc-retention` (2026-11-24) |
| Log Analytics workspace | 30 days; 90 for the Application Insights tables Microsoft lists | 2 years analytics; 12 years total | Retroactive; 30 days | Customer | `azmon-retention` (2026-09-02) |
| Sentinel tiers | 30 or 90: the page gives both, so record it | As the workspace | As the workspace | Customer | `sentinel-tiers` (2026-07-02); `sentinel-lake-overview` (2025-08-11)[^sentinel-lake-overview] |
| Synced traces | Per table (unclear) | As the workspace | As the workspace | Customer | `a365-sync` (2026-11-17) |

A workspace retains Analytics tables 30 days by default, except log tables Microsoft lists with a 90-day default; that list names the Application Insights `App*` tables and not `OTelSpans`, `OTelEvents` or `OTelResources`, so their default is (unclear).[^az-monitor-retention] **Record each synced table's retention and raise it to the period the evidence must survive** (the author's design; P11.6 step 2).

## 11.6 The evidence matrix

```mermaid
flowchart LR
  RUN["Agent run"]
  A365["Agent 365 observability store: 30 days then deleted"]
  PV["Purview audit: 180 days; agent operations unclear"]
  DEF["Defender CloudAppEvents and AgentsInfo: 30 days, 90 with ISOC, AgentsInfo excluded"]
  SEN["Sentinel analytics and lake tiers: up to 12 years"]
  AI["Customer Application Insights: workspace retention, customer billed"]
  ENT["Entra sign-in and audit logs: 7 or 30 days"]
  LA["Log Analytics workspace"]
  RUN --> A365
  RUN --> ENT
  A365 --> PV
  A365 --> DEF
  A365 --> AI
  DEF --> SEN
  ENT --> LA
  LA --> SEN
```

Arrival windows are mostly undocumented. Microsoft publishes 60 to 90 minutes for Purview availability in core services and no figure for others, which may include this chapter's agent operations;[^pv-audit-search] a few minutes for synced activity;[^a365-activity-sync] up to three days for a diagnostic setting;[^entra-diag-settings] and nothing for `CloudAppEvents` by the connector path. AT-11.1 and AT-11.2 record the rest.

**T11.2 Which store proves which control.**

| Control | Store | Table or operation | Retention | Page (ms_date) |
|---|---|---|---|---|
| An agent ran, called a model, used a tool, hit a guardrail | Purview audit | `AIInvokeAgent`, `AIInferenceCall`, `AIExecuteTool`, `AIGuardrail` | (unclear): Standard keeps 180 days, unstated for agent operations (Q39) | `pv-audit-activities` (2026-11-03) |
| Agent inventory and lifecycle state | Defender hunting | `AgentsInfo`: `LifecycleStatus`, `EntraAgentId`, `ObservabilityId`, `LastUpdatedDateTime` | 30 days | `xdr-agentsinfo` (2026-06-03); `xdr-isoc-retention` (2026-11-24) |
| Agent actions reached Defender | Defender hunting | `CloudAppEvents` (No label; Learn, 2025-05-15); `ActionType` values `InvokeAgent`, `InferenceCall`, `ExecuteToolBySDK`, `ExecuteToolByGateway`, `ExecuteToolByMCPServer` | 30 days, 90 with ISOC | `a365-obs-concepts` (2026-10-01); `xdr-cloudappevents` (2025-05-15)[^xdr-cloudappevents] |
| Alerts and incidents | Defender hunting | `AlertInfo`, `AlertEvidence`, `BehaviorInfo`, `BehaviorEntities` | 30 days | `def-detection` (2026-08-07)[^xdr-agent-detect] |
| A run with no root `invoke_agent` span | Advanced hunting only | `CloudAppEvents` | 30 days | `a365-obs-concepts` (2026-10-01) |
| Who read the evidence | Purview audit | `KQLQueryCompleted`, `TableRead` | 180 days | `pv-audit-activities` (2026-11-03) |
| An agent was deleted or restored | Purview audit | Lifecycle events with the initiating system | 180 days | `a365-actions` (2026-09-23)[^a365-agent-actions] |
| The full trace of one run | Application Insights | `OTelSpans`, `OTelEvents`, `OTelResources`; one run is one `TraceId` | The workspace | `a365-sync` (2026-11-17); `azmon-otelspans` (2026-07-27)[^azmon-otelspans] |

The `invoke_agent` row matters: the Defender agent-activity views, the admin center inventory and Purview all depend on a root `invoke_agent` span, and only advanced hunting accepts a run without one.[^a365-otel-concepts] A partially instrumented run is queryable in `CloudAppEvents` and invisible everywhere else, the long-horizon Purview copy included. CM B34.

## 11.7 [Preview] Agent activity sync to Azure Monitor

Agent activity sync (Preview; Learn, 2026-11-17) sends agent activity continuously in OpenTelemetry format to a traces endpoint you provide, up to 10 syncs per tenant.[^a365-activity-sync] It is the only documented way to keep traces past 30 days.

> **Two grants, routinely conflated.** P11.6 step 4 assigns the **Azure RBAC** role `Monitoring Metrics Publisher` to the first-party service principal `Agent365Observability` on the data collection rule, so Agent 365 can write into your Azure Monitor resource.[^a365-activity-sync] The Microsoft Entra **app role** `Agent365.Observability.OtelWrite` is a different object, assigned to an agent's own Entra Agent Identity so the agent can export telemetry to Agent 365.[^foundry-obs-permissions] One lets Agent 365 write out, the other lets an agent write in. [Chapter 10](/guides/agent-365/admin-roles-privileged-access) covers both.

Microsoft marks that assignment as one not to skip: OTLP ingestion needs Microsoft Entra authentication, and without the role no activity arrives. Search for `Agent365Observability`, which Microsoft notes still appears as `maven-prod` in some tenants. Four details decide the rest: **Enable OTLP support** is chosen at resource creation and cannot be added later; the traces endpoint ends in `/streams/Microsoft-OTLP-Traces/otlp/v1/traces`, with the `dcr-` prefixed rule ID inside it; its region is where synced activity is stored, so that is the residency decision; **Conditions**, over `Agent name` and `Platform`, must all be met. Third-party agents need an Agent 365 or Microsoft 365 E7 license.[^a365-activity-sync]

Two gaps. The only **Status** value the page names is `Success`, given as an example, with a dash for nothing synced yet; no failure value is documented, so an alert watches **Most recent activity** instead. And no documented control over content: the Agent 365 Ignite 2026 post has administrators choosing which prompts and responses are included `[community]`,[^tc-a365-ignite-2026] while Learn documents none — announced, not on Learn as of 2026-12-10 (**Q48**, proposed). Synced activity also carries user IDs and email addresses when an agent reports user identity; Chapter 35.6 (planned) covers it.

The same page names `Global Administrator` as the prerequisite for managing syncs and then calls it a role to limit to emergencies.[^a365-activity-sync] No lesser role is documented; this guide invents none: run the step under PIM.

## Procedure cards

Steps have not been run. Where an order is this guide's, the step says so.

### P11.1 Enable and verify Purview unified audit

| | |
|---|---|
| Owner role (least privilege) | `Audit Logs` (Exchange Online); `View-Only Audit Logs` to read |
| Day label | Day 0 |
| Prerequisites | A subscription supporting unified audit logging |
| Status of features used | Audit (Standard) No label 2026-05-18 · agent activities No label 2026-11-03 |
| Steps | 1. In **Exchange Online PowerShell**, read the flag (first command below). 2. If `False`, select **Start recording user and admin activity** on the Purview **Audit** card, or run the second. 3. *(this guide's addition)* After a benign run, search for the four agent operations |
| Propagation | Up to 60 minutes to take effect, several hours before events are searchable, then 60 to 90 minutes in core services.[^pv-audit-enable][^pv-audit-search] A check inside any window proves nothing |
| Rollback | Set the same flag to `$false`, lab tenants only |
| Evidence produced | The change is itself audited; the fourth command finds it |
| Acceptance test | AT-11.1 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

```powershell
Get-AdminAuditLogConfig | Format-List UnifiedAuditLogIngestionEnabled
Set-AdminAuditLogConfig -UnifiedAuditLogIngestionEnabled $true
Set-AdminAuditLogConfig -UnifiedAuditLogIngestionEnabled $false
Search-UnifiedAuditLog -Operations Set-AdminAuditLogConfig
```

### P11.2 Microsoft Entra diagnostic export

| | |
|---|---|
| Owner role (least privilege) | `Security Administrator` **plus an Azure RBAC role over the destination workspace** (`Log Analytics Reader` to select it, `Log Analytics Contributor` to also set retention); `Reports Reader` for agent sign-ins[^entra-la-integrate] |
| Day label | Day 0 |
| Prerequisites | A Log Analytics workspace **and permission to access its data**: the Entra role alone does not expose it under **Destination Details**[^entra-la-integrate] |
| Status of features used | diagnostic settings GA 2025-06-16 · agent logs No label 2026-11-06 |
| Steps | 1. Sign in as at least `Security Administrator`. 2. **Entra ID** > **Monitoring & health** > **Diagnostic settings** > **Add diagnostic setting**. 3. Select the four sign-in types, `AuditLogs` and `MicrosoftGraphActivityLogs` — six in all; *the set is this guide's*, and Graph collection starts here (P1 or P2 only). 4. Under **Destination Details** select **Send to Log Analytics workspace**, then the subscription and workspace. 5. **Save** |
| Propagation | Up to three days before logs appear in the destination;[^entra-diag-settings] a check before that proves nothing. The integration page defers to it[^entra-la-integrate] |
| Rollback | Delete the setting; exported rows stay |
| Evidence produced | Rows in the selected tables, on workspace retention, not Entra's |
| Acceptance test | AT-11.2 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

### P11.3 Security for AI, the Microsoft 365 connector and URBAC

| | |
|---|---|
| Owner role (least privilege) | `Security Administrator` for Security for AI and URBAC activation;[^xdr-urbac-activate] `Application Administrator` or `Cloud Application Administrator` to enable Microsoft 365 file monitoring, the connect action itself having no documented role (unclear); the reviewer only `Security data basics (read)` |
| Day label | Day 0 |
| Prerequisites | P11.1 complete, which Microsoft requires; one assigned Microsoft 365 license[^mda-o365] |
| Status of features used | connector GA 2026-07-03 · Security for AI No label 2026-10-30 · URBAC GA 2026-07-10 |
| Steps | *Steps 1 to 3 follow Microsoft's order; steps 4 to 6 are this guide's additions from two other pages.* 1. **Settings** > **Security for AI** > **Get started**; confirm **Enable** is **On**. 2. On **Select Microsoft 365 components**, keep **Microsoft Entra Users and groups** and add **Microsoft Entra ID Management events** and **Microsoft 365 activities**. 3. **Connect Microsoft 365**; confirm **Connected**. 4. In a tenant configured before January 2026: **Settings** > **Cloud Apps** > **Connected apps** > **App Connectors** > **+Connect an app** > **Microsoft 365**, reselect all defaults, reconnect, confirm **Connected**. 5. **System** > **Permissions** > **Microsoft Defender XDR** > **Roles** > **Create custom role**. 6. There, **Workload settings**: toggle each workload on, for Microsoft Sentinel select **View Workspaces** and pick them, then **Activate**. Until this the role is not enforced[^xdr-urbac-activate] |
| Propagation | Power BI, Dynamics 365 and service-principal API logs arrive with a 24-to-72-hour delay; none is published for Microsoft 365 activities.[^mda-o365] A check inside either window proves nothing |
| Rollback | Disconnect the connector and set **Enable** to **Off**. For URBAC, turn each workload toggle off and select **Activate**: the roles stop taking effect, the previous model resumes and the workload reads **Not Active**[^xdr-urbac-activate] |
| Evidence produced | Rows in `CloudAppEvents` and `AgentsInfo`; connector status |
| Acceptance test | AT-11.1 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

### P11.4 Connect Sentinel and enable the lake tier

| | |
|---|---|
| Owner role (least privilege) | Azure **Subscription Owner** or **Subscription Contributor** for billing — a management-group-level owner is not sufficient; Entra `Global Administrator` **or** `Security Administrator` to authorize ingestion, under PIM; read access to every attached workspace and `Contributor` on the primary one; `Log Analytics Contributor` for the `msg-resources-` identity;[^sentinel-lake-onboarding] `View-Only Audit Logs` to read the records below[^sentinel-lake-audit] |
| Day label | Day 0 |
| Prerequisites | A Microsoft Sentinel workspace in the intended region; P11.3's URBAC activation settled[^xdr-urbac-activate] |
| Status of features used | Sentinel in the Defender portal GA 2026-11-16 · lake GA 2026-11-16 |
| Steps | *The 2026-11-16 flow, for tenants onboarding after 2026-09-23; step 0 is this guide's placement of a documented precondition.* 0. Confirm lake and graph availability in that region and exempt the target resource group from Azure Policy for `Microsoft.SentinelPlatformServices/sentinelplatformservices`; without it onboarding fails with `DL103`. 1. Complete Sentinel onboarding; confirm the workspace is connected to the Defender portal. 2. Enable the lake tier per table: **Microsoft Sentinel** > **Configuration** > **Tables** > the table > **Manage table** > **Retention**[^sentinel-whats-new] |
| Propagation | First ingestion, and any tier switch, takes 90 to 120 minutes;[^sentinel-lake-onboarding] a query before that window closes proves nothing |
| Rollback | Not self-service: offboarding needs a Microsoft Defender support request |
| Evidence produced | `SentinelLakeSetup` and `SentinelLakeDefaultDataOnboarded` in Purview audit, then `KQLQueryCompleted` and `TableRead`;[^pv-audit-activities] lake auditing is on automatically[^sentinel-lake-audit] |
| Acceptance test | AT-11.3 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

### P11.5 Set retention per store

| | |
|---|---|
| Owner role (least privilege) | Steps 1 to 2, `Log Analytics Contributor`, carrying `Microsoft.OperationalInsights/workspaces/write` **and** `microsoft.operationalinsights/workspaces/tables/write`;[^az-monitor-retention] step 3, `Data (manage)` under `Data operations` in Defender unified RBAC, or workspace write;[^sentinel-tiers] step 4 (unclear), no page here names it; step 5, Purview permissions, outside this chapter's sources |
| Day label | Day 0 |
| Prerequisites | P11.2 and P11.4 have created the destinations |
| Status of features used | Log Analytics retention GA 2026-09-02 · ISOC retention No label 2026-11-24 |
| Steps | *The sequence is this guide's; Microsoft documents each setting separately.* 1. Decide the period the evidence must survive. 2. Raise workspace analytics retention above 30 days, or set it per table. 3. Set analytics and lake retention per table: **Microsoft Sentinel** > **Configuration** > **Tables** > the table > **Manage table**; an XDR-default-tier table can be viewed here but not managed.[^sentinel-tiers] 4. For Defender data past the included window, enable streaming: 180 days, new data only, and a charge. Enabling it for `AgentsInfo` retires AT-11.3. 5. Confirm the Purview Audit tier |
| Propagation | Shortening starts a 30-day wait before deletion;[^az-monitor-retention] a check before it ends proves nothing |
| Rollback | Revertible inside that grace; streaming charges are not |
| Evidence produced | The retention settings and the lake onboarding records |
| Acceptance test | AT-11.3, AT-11.4 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

### P11.6 [Preview] Agent activity sync to the evidence workspace

| | |
|---|---|
| Owner role (least privilege) | `Global Administrator` in the admin center — no lesser role is documented, so run it under PIM; `Contributor` or `Owner` on the resource group; `Owner`, `User Access Administrator` or `Role Based Access Control Administrator` on the rule |
| Day label | Day 0 |
| Prerequisites | An Azure subscription and P11.5's retention decision. The workspace is created in step 1, its retention set in step 2 |
| Status of features used | sync Preview, prerelease documentation 2026-11-17 |
| Steps | 1. Create an Application Insights resource with **Enable OTLP support**, then **Review + create** > **Create**; confirm **OTLP connection info** on **Overview**. That option creates the Log Analytics workspace, the Azure Monitor workspace and the data collection rule. 2. *(this guide's addition)* On that new workspace, record and where needed raise the retention of the tables the sync writes; a sync saved first expires with the store it should outlive. 3. **Overview** > **OTLP connection info** > **Click to view** > **Copy to clipboard** beside **Traces Endpoint**. 4. On the rule: **Access control (IAM)** > **Add role assignment** > **Monitoring Metrics Publisher** > **Next** > **User, group, or service principal** > **Select members** > `Agent365Observability` > **Review + assign**. Then wait about 10 minutes: one **Test connection** failure covers both a wrong endpoint and a missing permission, so an early test proves nothing. 5. **Agents** > **Settings** > **Agent activity sync** > **Set up storage**; enter **Name**, paste the **Traces endpoint**, **Test connection**, add **Conditions** if needed, **Save**. 6. Query the traces in **Logs** |
| Propagation | The role assignment takes about 10 minutes; synced activity then arrives within a few minutes.[^a365-activity-sync] A check before both windows close proves nothing |
| Rollback | Select the sync, then **Delete**; already-synced activity stays |
| Evidence produced | Traces in your own resource; **Status** and **Most recent activity** are the health signal |
| Acceptance test | AT-11.4 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

```kql
// P11.6 step 6. The book's query; table and columns from the agent activity sync page (2026-11-17)
// and the Log Analytics schema. Replace the placeholder with the TraceId recorded in AT-11.4.
OTelSpans
| where TraceId == "<correlation-id>"
| project TimeGenerated, TraceId
| order by TimeGenerated asc
```

## Acceptance tests

These are observation tests: a pipeline records or it does not. The control step is the pipeline on; the bypass leg is it deliberately broken in a lab copy. An empty result fits both, so every leg carries a positive control, and an empty result without one is **Not run**, never a Pass. The cards extend [Chapter 5](/guides/agent-365/acceptance-test-method) §5.3: `Gap recorded` here means the record exists but neither its shape nor its arrival window is documented, and AT-11.3 adds **Not run (route undocumented)**, Chapter 5's `Not run` covering a missing license only.

AT-11.1 and AT-11.4 travel the Agent 365 observability path, so first confirm one user has an Agent 365 or Microsoft 365 E7 license **assigned**, not merely present as a SKU: without one the Agent 365 OpenTelemetry ingestion endpoint — not P11.6's Azure Monitor endpoint — returns `200 OK` with every span `rejected` for `tenant_not_licensed`, and "A `200 OK` isn't proof of ingestion". A third-party integration can preflight the tenant eligibility endpoint, whose bodyless `503` means undetermined: retry per `Retry-After` and record nothing.[^a365-otel-concepts] A failed check is an **Invalid run**, never a Fail; AT-11.2 does not depend on it.

### AT-11.1 The connector feeds Defender

AT-11.1 [C-SEC V3] · Day 0 · COs: CO6, CO8 · Lab status: Not yet run · Expected: Pass, with a Gap recorded for arrival latency. Tests P11.1 and P11.3 together.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| One benign conversation with a marked test agent emitting a root `invoke_agent` span, after the license check; record the platform | P11.1 and P11.3 complete: auditing on, **Enable** on, connector **Connected** with the three components | `CloudAppEvents` rows for the test agent, per-span fields in `RawEventData`, `ActionType` one of the five agent values;[^a365-otel-concepts] then, after the Purview window, the four `AI*` operations and the `Set-AdminAuditLogConfig` record. No figure is published for Microsoft 365 activities, so fix the retry limit before the run per [Chapter 5](/guides/agent-365/acceptance-test-method) T5.3 and record Fail only after it | Advanced hunting; Purview **Audit** > **Search**; **App Connectors** | In a lab copy clear **Microsoft 365 activities**, reconnect, repeat for at least the delay the baseline measured; expect no agent rows **while** a benign non-agent Microsoft 365 activity still reaches `CloudAppEvents`. Without that control, **Not run** | Reselect all defaults, **Connect** again, re-run. `CloudAppEvents` keeps 30 days; export first |

### AT-11.2 Agent sign-ins reach the workspace

AT-11.2 [C-SEC V19] · Day 0 · COs: CO6, CO8 · Lab status: Not yet run · Expected: Gap recorded — the exported row shape is undocumented (B31).

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A benign run causing one agent sign-in, confirmed at **Sign-in logs** with `Is Agent` set to `Yes` | P11.2 complete: a diagnostic setting sending the six categories to the workspace | The same sign-in in whichever workspace table took it, inside the three-day window. **Which column carries `agentType` is undocumented**: record the columns and the measured delay. (`EntraIdSpnSignInEvents` has no agent column, CM B31; the watchlist join is the fallback) | The workspace, against the Entra admin center | In a lab copy clear `ServicePrincipalSignInLogs` and repeat the identical run: it must **not** reach the workspace while the admin center still shows it under `Is Agent` = `Yes`, that portal row being the control that the run happened | Reselect the category, re-run. The portal keeps 7 or 30 days; the workspace copy follows P11.5 |

### AT-11.3 Retention guard

AT-11.3 [C-DISC V15] · Day 0, read on day 32 or later · COs: CO8 · Lab status: Not yet run · Expected: Pass, or **Not run (route undocumented)** if leg zero fails.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| **Leg zero:** at **Microsoft Sentinel** > **Configuration** > **Tables**, find `AgentsInfo` and record whether **Manage table** is offered and with which tiers and values; if not, record **Not run (route undocumented)**. Then record a test agent's `Active` status, `LastUpdatedDateTime` and the date | P11.4 and P11.5 complete, **with streaming and extended retention off for `AgentsInfo`** — record that on day 0 — then delete that agent in the admin center | After day 31 the `AgentsInfo` history is gone from advanced hunting, that table being held 30 days and excluded from the 90-day benefit. Lifecycle events stay in Purview audit | Advanced hunting; the Sentinel analytics or lake tier; Purview audit search | The query must return empty **and** a control must answer in the same session: a second test agent made inside the window and still live must show an `AgentsInfo` row. If it does not, **Invalid run**. If streaming was on for `AgentsInfo`, **Not run (extended retention on)**. Record any shortening: the 30-day grace can fake a pass, and a 30-day workspace may keep data for 31, so read on day 32 or later[^az-monitor-retention] | Nothing to restore. Archive both result sets outside the tenant first |

### AT-11.4 [Preview] Traces outlive the 30-day store

AT-11.4 · Day 0, read on day 32 or later · COs: CO8 · Lab status: Not yet run · Expected: Pass only if the recorded retention covered the whole period.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| **Record the retention of `OTelSpans`, `OTelEvents` and `OTelResources` first** — Microsoft's 90-day list does not name them, so the default is (unclear). Then, with P11.6 complete and **Test connection** passing, one benign run from an agent emitting a root `invoke_agent` span produces a trace; record its `TraceId` | None: the condition under test is that P11.6 step 2 raised those tables **before** the baseline run | After day 31 the run is still queryable by `TraceId`, while Agent 365's own store deleted its copy at 30 days. Read on day 32 or later: a 30-day workspace may keep data for 31[^az-monitor-retention] | Application Insights **Search**, **End-to-end transaction details** and **Logs** | In a lab copy remove the `Monitoring Metrics Publisher` assignment, repeat, and wait at least the delay the baseline measured; expect nothing **while** the admin center activity view still shows the run. Without that control, **Not run**. Record what `Status` shows, its failure value being unpublished, and the conditions: a non-matching one looks like a missing role | Re-assign the role, wait about 10 minutes, re-run. Retention follows the workspace; ingestion is billed to you |

## Rollback and blast radius

Undo in reverse order. Delete the sync first: Agent 365 stops sending, already-synced activity stays, so no data goes. Shorten retention next, inside the 30-day grace; streaming charges are not reversible. The data lake is not self-service: offboarding one workspace needs a Microsoft Defender support request. URBAC does reverse: turn each workload toggle off and the previous permission model resumes.[^xdr-urbac-activate] Then disconnect the connector and set **Enable** to **Off**, which for Copilot Studio agents also stops alerts and incidents in Defender.[^defender-ai-get-started] Delete the diagnostic setting last; exported rows stay either way.

What the undo leaves: the `msg-resources-` managed identity and its **Azure Reader** role over every onboarded subscription, which must not be deleted;[^sentinel-lake-onboarding] the policy exemption; the `Monitoring Metrics Publisher` assignment; and the Application Insights resource and its workspace, still billing.

Turning Purview auditing off is the wide one: audit search, `Search-UnifiedAuditLog`, the Office 365 Management Activity API and Microsoft Sentinel lose auditing data at once,[^pv-audit-enable] and the connector loses its source. Lab tenants only. After any undo, evidence already collected keeps costing and evidence already expired does not return.

## What this chapter does not cover

| Open question | What Microsoft does not say | ID |
|---|---|---|
| Whether a registry action writes any of the seven admin operation names | No page maps the two | B32, Q17 |
| Which exported Log Analytics column carries `agentType` | The property and portal filters are documented; the exported row is not | B31 |
| Whether `AgentsInfo` is a supported XDR table for tier-based ingestion into Sentinel | The route exists for supported tables; no page names `AgentsInfo`, and XDR-default-tier tables can be viewed but not managed[^sentinel-tiers][^sentinel-connect-xdr] | **Q49** (proposed) |
| How often `AgentsInfo` snapshots refresh | No cadence[^defender-agentsinfo] | **Q50** (proposed) |
| Whether any surface but advanced hunting sees a partially instrumented run | A limit, no workaround | B34 |
| Which response a missing license gives on direct OpenTelemetry ingestion | `200 OK` with `tenant_not_licensed` on one page; HTTP 403 for missing tenant licensing on another[^a365-otel-distro] | Q37, B35 |
| Whether agent audit records are non-user-entity records kept one year | The rule exists; its application is unstated[^pv-audit-overview] | Q39 |
| The `Status` failure value for a stalled sync, and any prompts-and-responses control | Neither is documented | **Q48** (proposed) |
| ISOC per-table retention ranges | Routed to a page outside this chapter's sources[^sentinel-tiers] | **Q51** (proposed) |

Two more go to Appendix K (planned): connector arrival latency; and whether `AIAgentsInfo` answers past its retirement date.[^defender-agentsinfo]

[Chapter 13](/guides/agent-365/device-network-azure-foundations) takes the endpoint floor that makes local agents visible, Chapter 30 (planned) the rest of the endpoint signal, Chapter 35.6 (planned) synced identity fields, Chapter 36 (planned) real-time protection rules and Chapters 32 to 35 (planned) Purview DLP, labels and insider risk. For government clouds, [Appendix B](/guides/agent-365/status) records that Defender keeps logs and hunting in GCC while detection and blocking are absent; no page read here covers Purview audit, Sentinel or the sync in any government cloud (CM B30, Q20). Tool-gateway records are in [Chapter 24](/guides/agent-365/tool-gateways).

### Coverage by agent type

These sources describe stores, not agent types; `?` means they say nothing. [Chapter 1](/guides/agent-365/what-agent-365-is) §1.3 defines the seven.

| Agent type | Purview audit | Defender tables | Activity sync |
|---|---|---|---|
| Microsoft 365 Copilot agents | ? | ? | ? |
| Copilot Studio agents | ? | Needs the connector[^defender-ai-get-started] | ? |
| Foundry agents | ? | ? | ? |
| Custom agents | ? | ? | ? |
| Connected-platform agents | ? | ? | Needs Agent 365 or E7[^a365-activity-sync] |
| Local agents [Frontier] | ? | `AgentsInfo`, by `Platform`, with Defender for Endpoint Plan 2 ([Chapter 13](/guides/agent-365/device-network-azure-foundations))[^defender-agentsinfo] | ? |
| Shadow AI [Frontier] | ? | ? | ? |

## How this chapter was made

Researched and drafted with AI assistance from Microsoft pages read on 2026-12-10, none changed since the previous reading. Every product statement was checked against its cited page and recorded in a claims ledger with a verbatim quote. The author reviews it before release.

## Sources

[^a365-agent-actions]: Microsoft Learn, "Governance and lifecycle actions for agents available in Microsoft 365 admin center" (last updated 2026-09-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions>
[^a365-otel-concepts]: Microsoft Learn, "Agent 365 observability concepts" (last updated 2026-10-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts>
[^a365-observe]: Microsoft Learn, "Observe agents in Microsoft 365 Copilot" (last updated 2026-10-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/observe-agents-microsoft-365-copilot>
[^a365-otel-distro]: Microsoft Learn, "Microsoft OpenTelemetry Distro" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/microsoft-opentelemetry>
[^a365-data-residency]: Microsoft Learn, "Data handling, data residency, and compliance in Agent 365 observability" (last updated 2026-10-20; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance>
[^a365-activity-sync]: Microsoft Learn, "Agent activity sync to Azure Monitor overview (preview)" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor>
[^azmon-otelspans]: Microsoft Learn, "OTelSpans" (last updated 2026-07-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/otelspans>
[^az-monitor-retention]: Microsoft Learn, "Manage data retention in a Log Analytics workspace" (last updated 2026-09-02; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/logs/data-retention-configure>
[^xdr-agent-detect]: Microsoft Learn, "Detect and investigate threats to AI agents using Microsoft Defender (Preview)" (last updated 2026-08-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection>
[^defender-ai-get-started]: Microsoft Learn, "Enable security for AI agents using Microsoft Defender" (last updated 2026-10-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai>
[^entra-agent-logs]: Microsoft Learn, "Microsoft Entra Agent ID logs" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents>
[^entra-diag-settings]: Microsoft Learn, "Configure Microsoft Entra diagnostic settings for activity logs" (last updated 2025-06-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-configure-diagnostic-settings>
[^entra-la-integrate]: Microsoft Learn, "Integrate Microsoft Entra logs with Azure Monitor logs" (last updated 2026-01-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-integrate-activity-logs-with-azure-monitor-logs>
[^entra-log-options]: Microsoft Learn, "Log options for streaming to endpoints" (last updated 2025-04-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-diagnostic-settings-logs-options>
[^entra-log-retention]: Microsoft Learn, "Microsoft Entra data retention" (last updated 2026-01-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention>
[^foundry-obs-permissions]: Microsoft Learn, "Grant Agent 365 observability permissions" (last updated 2026-06-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/grant-agent-365-permissions>
[^mda-o365]: Microsoft Learn, "How Defender for Cloud Apps helps protect your Microsoft 365 environment" (last updated 2026-07-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-cloud-apps/protect-office-365>
[^pv-audit-activities]: Microsoft Learn, "Audit log activities" (last updated 2026-11-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/audit-log-activities>
[^pv-audit-copilot]: Microsoft Learn, "Audit logs for Copilot and AI applications" (last updated 2026-08-26; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/audit-copilot>
[^pv-audit-enable]: Microsoft Learn, "Turn auditing on or off" (last updated 2026-06-19; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/audit-log-enable-disable>
[^pv-audit-overview]: Microsoft Learn, "Learn about auditing solutions in Microsoft Purview" (last updated 2026-05-18; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/audit-solutions-overview>
[^pv-audit-search]: Microsoft Learn, "Search the audit log" (last updated 2026-06-19; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/audit-search>
[^sentinel-connect-xdr]: Microsoft Learn, "Stream data from Microsoft Defender XDR to Microsoft Sentinel in the Azure portal" (last updated 2026-07-02; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/connect-microsoft-365-defender>
[^sentinel-lake-audit]: Microsoft Learn, "Audit log for Microsoft Sentinel data lake and graph in Microsoft Purview portal" (last updated 2026-07-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/datalake/auditing-lake-activities>
[^sentinel-lake-onboarding]: Microsoft Learn, "Onboard to Microsoft Sentinel data lake and Microsoft Sentinel graph" (last updated 2026-07-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-onboarding>
[^sentinel-lake-overview]: Microsoft Learn, "What is Microsoft Sentinel data lake?" (last updated 2025-08-11; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-overview>
[^sentinel-tiers]: Microsoft Learn, "Manage tables, tiers, and retention in Sentinel" (last updated 2026-07-02; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention>
[^sentinel-whats-new]: Microsoft Learn, "What's new in Microsoft Sentinel" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/whats-new>
[^defender-agentsinfo]: Microsoft Learn, "AgentsInfo" (last updated 2026-06-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table>
[^xdr-cloudappevents]: Microsoft Learn, "CloudAppEvents" (last updated 2025-05-15; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table>
[^xdr-dataprivacy]: Microsoft Learn, "Data security and retention in Microsoft Defender XDR" (last updated 2026-10-15; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/data-privacy>
[^xdr-ah-overview]: Microsoft Learn, "Proactively hunt for threats with advanced hunting in Microsoft Defender" (last updated 2026-11-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview>
[^xdr-isoc-overview]: Microsoft Learn, "ISOC in Microsoft Defender" (last updated 2026-10-22; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/isoc-overview>
[^xdr-isoc-retention]: Microsoft Learn, "Data ingestion, retention, and billing for ISOC in Microsoft Defender" (last updated 2026-11-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention>
[^xdr-spnsignin]: Microsoft Learn, "EntraIdSpnSignInEvents" (last updated 2026-07-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-entraidspnsigninevents-table>
[^xdr-urbac-activate]: Microsoft Learn, "Activate Microsoft Defender unified role-based access control (URBAC)" (last updated 2026-07-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/activate-defender-rbac>
[^xdr-urbac-create]: Microsoft Learn, "Create custom roles with Microsoft Defender unified RBAC" (last updated 2026-11-26; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/create-custom-rbac-roles>
[^xdr-urbac-perms]: Microsoft Learn, "Microsoft Defender unified RBAC permissions details" (last updated 2026-11-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/custom-permissions-details>
[^defender-whats-new]: Microsoft Learn, "What's new in Microsoft Defender XDR" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/whats-new>
[^tc-a365-ignite-2026]: Microsoft Tech Community, "What's new in Microsoft Agent 365: Ignite 2026" (last updated 2026-12-02; accessed 2026-12-10). <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>
