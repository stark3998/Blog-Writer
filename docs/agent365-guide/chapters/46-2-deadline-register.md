---
title: "Deadline register"
slug: "deadline-register"
part: "Part X. Phase 9: Operate"
chapter: "46.2"
order: 46.2
summary: "Dated Microsoft changes that teams running Agent 365 must act on before mid-2027, each with its action, source status and re-check date."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses: ["Microsoft Agent 365 or Microsoft 365 E7", "Standalone Power Apps, Power Automate, Copilot Studio or other licenses that include Managed Environments", "Microsoft 365 E5, Microsoft 365 E5 Compliance or Microsoft Purview DLP (file-policy migration)", "Microsoft Defender Suite, Microsoft 365 E5 or E7 (ISOC retention)", "Azure subscription (Azure AI Gateway, Microsoft Foundry)"]
  roles: ["Power Platform Administrator or Dynamics 365 Administrator", "Security Administrator", "Compliance Administrator", "Cloud App Security Administrator", "Foundry User on the Foundry project (external agent registration)", "Azure role that can create resources, role assignments and network configuration (AI Gateway migration; Microsoft names none)"]
control_objectives: ["CO9"]
features:
  - name: "Unmanaged developer environments (Power Platform)"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/important-changes-coming"
    source_date: 2026-11-23
  - name: "Managed Environments"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-enable"
    source_date: 2026-06-24
  - name: "Users requiring licenses in Managed Environments report (View license consumption for Power Apps)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/view-license-consumption-issues"
    source_date: 2026-04-01
  - name: "Dataverse for Teams environments"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/important-changes-coming"
    source_date: 2026-11-23
  - name: "Legacy Copilot Studio onboarding for Defender real-time protection"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Defender real-time protection for Copilot Studio and Foundry agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Automatic tenant-level onboarding of Copilot Studio agents to real-time protection"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Security for AI agents in Microsoft Defender"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
  - name: "Copilot Studio standard harness"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview"
    source_date: 2026-11-13
  - name: "Microsoft Copilot harness (Copilot Studio)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new"
    source_date: 2026-11-04
  - name: "BehaviorInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table"
    source_date: 2026-01-12
  - name: "Azure AI Gateway"
    status: "GA"
    evidence: "documented"
    source: "https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-ai-gateway-is-now-generally-available-ship-faster-stay-in-control/4572644"
    source_date: 2026-12-04
  - name: "AI Gateway tier (AIGateway SKU) in Azure API Management"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
  - name: "Microsoft Agent 365 integration with AI Gateway"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365"
    source_date: 2026-09-24
  - name: "Agent 365 Tools Gateway (Azure AI Gateway connection and tool threat protection)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
  - name: "Defender for Cloud Apps file policies"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview"
    source_date: 2026-08-28
  - name: "Microsoft Purview DLP and auto-labeling policies (file-policy replacement)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview"
    source_date: 2026-08-28
  - name: "DLP to Purview migration tool"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview"
    source_date: 2026-08-28
  - name: "Targeted release for Microsoft 365 services"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/targeted-release-retirement"
    source_date: 2026-10-07
  - name: "Standard release and Deferred release preferences (Microsoft 365)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/targeted-release-retirement"
    source_date: 2026-10-07
  - name: "Microsoft Sentinel in the Azure portal"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
  - name: "Microsoft Sentinel in the Defender portal"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
  - name: "Groundedness detection"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview"
    source_date: 2026-11-02
  - name: "Foundry agent guardrails"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview"
    source_date: 2026-11-02
  - name: "Foundry evaluation tooling (cloud evaluation)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation"
    source_date: 2026-10-30
  - name: "Foundry continuous evaluation"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/continuous-scheduled-evaluation"
    source_date: 2026-11-11
  - name: "Microsoft Foundry governance (formerly Foundry Control Plane)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview"
    source_date: 2026-11-10
  - name: "Foundry governance (formerly Control Plane) custom agents"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/register-custom-agent"
    source_date: 2026-10-28
  - name: "Foundry external agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/register-external-agent"
    source_date: 2026-11-11
  - name: "Dedicated AppGenAIContent table for sensitive Foundry trace content"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/traces-sensitive-content"
    source_date: 2026-07-21
  - name: "AIAgentsInfo advanced hunting table"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365"
    source_date: 2026-06-02
  - name: "AgentsInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
  - name: "Microsoft Entra Agent ID for Copilot Studio agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
  - name: "Microsoft Agent 365 purchase in GCC"
    status: "Announced"
    evidence: "documented"
    source: "https://www.microsoft.com/en-us/microsoft-cloud/blog/us-government/2026/09/15/introducing-microsoft-365-g7-intelligence-trust-for-the-mission-ahead/"
    source_date: 2026-10-01
  - name: "Foundry enforcement of Microsoft Entra admin state for agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
  - name: "ISOC in Microsoft Defender"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/isoc-overview"
    source_date: 2026-10-22
  - name: "ISOC 90-day included retention"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention"
    source_date: 2026-11-24
sources:
  - key: "pp-changes"
    title: "Important changes (deprecations) coming in Power Platform"
    url: "https://learn.microsoft.com/en-us/power-platform/important-changes-coming"
    source_date: 2026-11-23
    accessed: 2026-12-03
  - key: "pp-me-enable"
    title: "Enable managed environments"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-enable"
    source_date: 2026-06-24
    accessed: 2026-12-03
  - key: "pp-me-licensing"
    title: "Licensing requirements for managed environments"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-licensing"
    source_date: 2026-08-31
    accessed: 2026-12-03
  - key: "pp-license-consumption"
    title: "View license consumption for Power Apps (preview)"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/view-license-consumption-issues"
    source_date: 2026-04-01
    accessed: 2026-12-04
  - key: "pp-export"
    title: "Export solutions"
    url: "https://learn.microsoft.com/en-us/power-apps/maker/data-platform/export-solutions"
    source_date: 2026-11-02
    accessed: 2026-12-04
  - key: "defender-rtp"
    title: "Protect AI agents in real time using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
    accessed: 2026-12-03
  - key: "defender-transition"
    title: "Transition Microsoft Copilot Studio and Microsoft Foundry agent security capabilities to Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365"
    source_date: 2026-06-02
    accessed: 2026-12-03
  - key: "defender-ai-get-started"
    title: "Enable security for AI agents using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
    accessed: 2026-12-03
  - key: "defender-agentsinfo"
    title: "AgentsInfo"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table"
    source_date: 2026-06-03
    accessed: 2026-12-03
  - key: "defender-whats-new"
    title: "What's new in Microsoft Defender XDR"
    url: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "defender-behaviorinfo"
    title: "BehaviorInfo (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table"
    source_date: 2026-01-12
    accessed: 2026-12-03
  - key: "xdr-isoc-retention"
    title: "Data ingestion, retention, and billing for ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention"
    source_date: 2026-11-24
    accessed: 2026-12-03
  - key: "xdr-isoc-overview"
    title: "ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/isoc-overview"
    source_date: 2026-10-22
    accessed: 2026-12-03
  - key: "aigw-ga-blog"
    title: "Azure AI Gateway is now generally available: Ship faster, stay in control"
    url: "https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-ai-gateway-is-now-generally-available-ship-faster-stay-in-control/4572644"
    source_date: 2026-12-04
    accessed: 2026-12-04
  - key: "apim-ignite-blog"
    title: "What's new in Azure API Management at Microsoft Ignite 2026"
    url: "https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194"
    source_date: 2026-11-17
    accessed: 2026-12-03
  - key: "apim-agent365"
    title: "Govern tools with Microsoft Agent 365 and Azure API Management (preview)"
    url: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
    accessed: 2026-12-03
  - key: "aigw-migrate"
    title: "Migrate from the AI Gateway tier in API Management"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
    accessed: 2026-12-03
  - key: "aigw-agent365"
    title: "Govern tools with Microsoft Agent 365 and AI Gateway"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365"
    source_date: 2026-09-24
    accessed: 2026-12-03
  - key: "a365-tools-gateway"
    title: "Manage Tools Gateway"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "mda-migrate"
    title: "Migrate file policies to Microsoft Purview"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview"
    source_date: 2026-08-28
    accessed: 2026-12-10
  - key: "mda-whats-new"
    title: "What's new in Microsoft Defender for Cloud Apps"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/release-notes"
    source_date: 2026-12-07
    accessed: 2026-12-10
  - key: "targeted-release"
    title: "Plan for the retirement of Targeted release in Microsoft 365"
    url: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/targeted-release-retirement"
    source_date: 2026-10-07
    accessed: 2026-12-03
  - key: "sentinel-whats-new"
    title: "What's new in Microsoft Sentinel"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "foundry-guardrails"
    title: "Guardrails and controls overview in Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview"
    source_date: 2026-11-02
    accessed: 2026-12-03
  - key: "foundry-groundedness"
    title: "Groundedness detection filter"
    url: "https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-groundedness"
    source_date: 2026-09-08
    accessed: 2026-12-03
  - key: "foundry-cloud-eval"
    title: "Introduction to cloud evaluation with Microsoft Foundry SDK"
    url: "https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation"
    source_date: 2026-10-30
    accessed: 2026-12-04
  - key: "foundry-continuous-eval"
    title: "Set up continuous and scheduled evaluation"
    url: "https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/continuous-scheduled-evaluation"
    source_date: 2026-11-11
    accessed: 2026-12-03
  - key: "foundry-governance"
    title: "Foundry governance"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview"
    source_date: 2026-11-10
    accessed: 2026-12-03
  - key: "foundry-custom"
    title: "Register and manage custom agents"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/register-custom-agent"
    source_date: 2026-10-28
    accessed: 2026-12-03
  - key: "foundry-migrate-custom"
    title: "Migrate custom agents to external agents"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/migrate-custom-to-external-agent"
    source_date: 2026-10-27
    accessed: 2026-12-03
  - key: "foundry-external"
    title: "Register external agents for observability and evaluation"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/register-external-agent"
    source_date: 2026-11-11
    accessed: 2026-12-03
  - key: "foundry-trace-content"
    title: "Restrict access to sensitive content in Microsoft Foundry traces (preview)"
    url: "https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/traces-sensitive-content"
    source_date: 2026-07-21
    accessed: 2026-12-03
  - key: "foundry-entra-admin"
    title: "Manage Microsoft Foundry agent availability as an administrator"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
    accessed: 2026-12-03
  - key: "cs-agent-id"
    title: "Microsoft Entra Agent IDs for Copilot Studio agents"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
    accessed: 2026-12-03
  - key: "cs-identities"
    title: "Agent identities and authentication for Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview"
    source_date: 2026-08-21
    accessed: 2026-12-03
  - key: "cs-harnesses"
    title: "Harnesses in Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview"
    source_date: 2026-11-13
    accessed: 2026-12-03
  - key: "cs-whats-new"
    title: "What's new in Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new"
    source_date: 2026-11-04
    accessed: 2026-12-03
  - key: "blog-g7"
    title: "Introducing Microsoft 365 G7: Intelligence + Trust for the mission ahead"
    url: "https://www.microsoft.com/en-us/microsoft-cloud/blog/us-government/2026/09/15/introducing-microsoft-365-g7-intelligence-trust-for-the-mission-ahead/"
    source_date: 2026-10-01
    accessed: 2026-12-03
  - key: "a365-sd"
    title: "Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
    accessed: 2026-12-03
---

This register lists dated Microsoft changes Agent 365 teams must act on by 2027-06-30, and recent ones whose effects remain. This guide checked each date on 2026-12-03 or 2026-12-04. The [status matrix](/guides/agent-365/status) covers status and licensing.

**Evidence status:** each product statement is documented on the dated Microsoft page cited, unless marked as the author's inference or design. Nothing here has been run in the book's lab.

## Reading the register

| Term | Meaning |
|---|---|
| (Status; Learn, date) | A feature's status and its page's last-updated date. |
| **Verified on Learn** | A dated Learn page states the date. |
| **Microsoft announcement** | Only a dated Microsoft blog post states it. |
| **Conflict** | Microsoft sources disagree; the book gives both and its choice. |
| **Re-check** | Seven days before the date (or month). It only confirms the date: act now. Passed rows have one only while Conflict or (unclear) items remain. |

**Upkeep (author's procedure):** on each re-check date, re-read the cited page, compare its last-updated date with the footnote and update the row and changelog. Sections 46.1 and 46.3 (planned) hold P46.1, P46.2 and AT-46.1.

## Deadlines from 2026-12-03 to 2027-06-30

| Date | What changes | Who is affected | Action before the date | Source status | Source |
|---|---|---|---|---|---|
| 2026-12-15 | Unmanaged Power Platform developer environments (Deprecated; Learn, 2026-11-23), whose creation ended 2026-11-15, are suspended; their apps, flows, agents and data become unavailable. | Admins, makers and Power Apps Developer Plan users | Find them in the Power Platform admin center (**Manage** > **Environments**, Type Developer, Managed No). To keep one, have a Power Platform or Dynamics 365 Administrator enable Managed Environments (No label; Learn, 2026-06-24); its users need premium licenses. Otherwise, move its solutions to a sandbox. Makers export work as an unmanaged solution, not the Default Solution. [Chapter 12](/guides/agent-365/tenant-enablement-billing). | Verified on Learn. **Re-check:** 2026-12-08. | [^pp-changes] [^pp-me-enable] [^pp-export] |
| 2026-12-23 | Defender's legacy onboarding (Deprecated; Learn, 2026-07-01) for Copilot Studio real-time protection (Preview; Learn, 2026-07-01) retires without migrating its blocking settings; agents without an enabled blocking rule then only audit. | Tenants using it | Prerequisites: an Agent 365 license and onboarding, Security Administrator, and security for AI agents (No label; Learn, 2026-10-30) with its Microsoft 365 app connector; if any is missing, or in GCC (no tool-invocation blocking), follow the runbook instead. For Copilot Studio, rules cover only standard-harness agents (No label; Learn, 2026-11-13). In one change window (author's design), disable the legacy onboarding (**Settings** > **Security for AI** > **Get started** > **Copilot Studio**), keeping the **Get started** page's **Enable** toggle on (off stops data collection). Then re-create and enable blocking rules under **Settings** > **Security for AI** > **Policies & rules** > **Real-time protection**. Runbook: [Section 26.2](/guides/agent-365/copilot-studio-protection-retirement). | Verified on Learn; possible conflict (note A). **Re-check:** 2026-12-16. | [^defender-rtp] [^defender-transition] [^defender-ai-get-started] [^cs-harnesses] [^a365-sd] |
| 2027-01-01 | Azure AI Gateway (GA; Microsoft blog, 2026-12-04) starts paid billing beyond 10,000 free monthly requests, per gateway or per subscription (note B). | Azure AI Gateway owners | Track monthly requests per gateway and subscription; neither post defines a billable request (unclear); check the first invoice. Prices (US dollars; may vary by region): above 10,000 requests, $500 per gateway a month, billed hourly, covers up to 10 million; each further million adds $20, billed per 10,000. Check your agreement. [Chapter 24](/guides/agent-365/tool-gateways). | Microsoft announcement; free tier: Conflict. **Re-check:** 2026-12-25. | [^aigw-ga-blog] [^apim-ignite-blog] |
| January 2027 | Targeted release for Microsoft 365 services (Deprecated; Learn, 2026-10-07) retires; its users fall back to the tenant's Standard or Deferred release preference (No label; Learn, 2026-10-07). | Targeted release users and pilot rings | Set the preference in the Microsoft 365 admin center. For a select-users pilot, Microsoft suggests Deferred release with the pilot group on Standard; GCC, GCC High and DoD support only Standard release. Chapter 9 (planned). | Verified on Learn. **Re-check:** 2026-12-25. | [^targeted-release] |
| 2027-01-06 | Defender for Cloud Apps file policies (Deprecated; Learn, 2026-08-28) retire for SharePoint and OneDrive. | SharePoint and OneDrive file policy users | Recreate them as Purview DLP or auto-labeling policies (No label; Learn, 2026-08-28; Microsoft 365 E5, E5 Compliance or Purview DLP license; Security, Compliance and Cloud App Security Administrator roles). In the commercial cloud, **Migrate** on the **All policies** tab's banner (**Cloud apps** > **Policies** > **Policy management**) opens a migration tool (No label; Learn, 2026-08-28) covering these two workloads only. Its policies start in test mode: validate and enforce each before disabling the file policy, as running both conflicts. Recreate by hand **Cannot migrate** policies and policies in other clouds. Chapter 33 (planned). | Verified on Learn; announced in the June 2026 release notes (2026-12-07). **Re-check:** 2026-12-30. | [^mda-migrate] [^mda-whats-new] |
| 2027-01-15 | API Management resources with the `AIGateway` SKU (Deprecated; Learn, 2026-10-06) stop working; Microsoft then removes them permanently. | AI Gateway tier owners and callers (Agent 365's recommended tier) | Move to a `Microsoft.ApiManagement/aigateways` resource and cut every client over (note C). Chapters 13 and 24 (planned). | Verified on Learn. **Re-check:** 2027-01-08. | [^aigw-migrate] [^apim-agent365] [^aigw-agent365] |
| 2027-01-15 | Power Platform starts deleting suspended unmanaged developer environments. | Same as 2026-12-15 | Act before 2026-12-15; whether suspended environments can be converted is (unclear). [Chapter 12](/guides/agent-365/tenant-enablement-billing). | Verified on Learn. **Re-check:** 2027-01-08. | [^pp-changes] |
| February 2027 | Users without a qualifying license can no longer open apps in managed environments. | App users in managed environments, including converted developer ones | Assign licenses. The **Users requiring licenses in Managed Environments** report (Preview; Learn, 2026-04-01; Power Platform admin center, **Licensing** > **Power Apps** > **Summary** > **Download report**) lists only users who opened an app unlicensed that month; also check converted environments' users. Whether the block covers agent or flow users is (unclear). [Chapter 12](/guides/agent-365/tenant-enablement-billing). | Verified on Learn. **Re-check:** 2027-01-25. | [^pp-me-licensing] [^pp-changes] [^pp-license-consumption] |
| 2027-03-31 | Microsoft Sentinel in the Azure portal (Deprecated; Learn, 2026-11-16) loses support; it stays in the Defender portal (GA; Learn, 2026-11-16). | Azure portal Sentinel users | Finish the move to the Defender portal. [Chapter 11](/guides/agent-365/evidence-logging-audit-retention). | Verified on Learn. **Re-check:** 2027-03-24. | [^sentinel-whats-new] |
| 2027-04-30 | Groundedness detection (Preview; Learn, 2026-11-02) in Azure OpenAI and Azure AI Content Safety retires. | Workloads and content filters using it; not yet in Foundry agent guardrails (Preview; Learn, 2026-11-02) | Review affected filters and workloads. Microsoft suggests evaluating Foundry evaluation tooling (No label; Learn, 2026-10-30) or building a grounding check (LLM or system prompt). Continuous evaluation (No label; Learn, 2026-11-11) scores responses as they complete, so a run-time filter needs an inline replacement (author's inference; test whether evaluation rules can block responses). Chapter 28 (planned). | Verified on Learn. **Re-check:** 2027-04-23. | [^foundry-guardrails] [^foundry-groundedness] [^foundry-cloud-eval] [^foundry-continuous-eval] |
| 2027-04-30 | The same file policies retire for non-Microsoft workloads. | Same as 2027-01-06, on non-Microsoft connected apps | The migration tool does not cover them; recreate these policies in Purview by hand. The page gives no status for Purview coverage of these apps (unclear). Chapter 33 (planned). | Verified on Learn. **Re-check:** 2027-04-23. | [^mda-migrate] |
| 2027-05-07 | Microsoft Foundry governance (No label; Learn, 2026-11-10), formerly Foundry Control Plane, deprecates custom agents (Deprecated; Learn, 2026-10-28); adding new ones is already blocked. Their replacement, external agents (No label; Learn, 2026-11-11), links only telemetry, without gateway-based blocking. | Custom agent owners | Register each as an external agent with the same OpenTelemetry agent ID (Foundry User role on the project); keep the original registration and API Management gateway, which still handles calls. Custom agents' status after the date is (unclear). Sections 15.7 and 46.5 (planned). | Verified on Learn. **Re-check:** 2027-04-30. | [^foundry-governance] [^foundry-custom] [^foundry-external] [^foundry-migrate-custom] |

**Note A (2026-12-23).** The real-time protection page (2026-07-01) sets the retirement.[^defender-rtp] The transition page (2026-06-02) says Copilot Studio real-time protection through Defender for Cloud Apps continues unchanged for tenants still using it and needs no action.[^defender-transition] Author's inference, testable per Section 26.2: the retiring onboarding is that path (unconfirmed by Microsoft). If so, they conflict; the book follows the later one. Neither disputes the date.

**Note B (2027-01-01).** The Azure AI Gateway announcement (2026-12-04) gives 10,000 free requests per gateway in its opening but per subscription in its pricing section;[^aigw-ga-blog] the API Management Ignite post (2026-11-17), per subscription.[^apim-ignite-blog] The book plans for the stricter per-subscription allowance.

**Note C (2027-01-15).** Microsoft's migration steps:[^aigw-migrate]

1. Choose the final virtual network and subnet (fixed at creation); private endpoints are Preview and need approval.
2. Create the `aigateways` resource, re-create resource-scoped role assignments, attach user-assigned identities and grant any new system-assigned identity (new principal ID) access to model providers, secrets, telemetry, networks and MCP back ends.
3. Migrate models, aliases and MCP servers, reapply policies (content safety is unsupported), re-create monitoring, update ARM templates (API version `2026-11-01`, new resource ID and child-resource paths) and create runtime keys.
4. Verify, then give clients the new runtime URL (from `properties.frontend.defaultHostname`), a new key (`Authorization: Bearer <key>`, not `api-key`) or Entra identity, changed aliases and MCP endpoints.
5. Keep the old resource for rollback. Once it has no traffic or key use and the new gateway is complete and stable, revoke its keys, remove stale role assignments and DNS records, and delete it.

Agent 365 discovers `aigateways` resources (Preview; Learn, 2026-09-24).[^aigw-agent365] Whether server and tool blocks carry over is (unclear): check them after cutover under **Agents** > **Tools** (Microsoft 365 admin center); tool blocks need static tool lists.[^aigw-agent365] The Tools Gateway page (Preview; Learn, 2026-11-05) ties tool threat protection to the AI Gateway tier; test it on the new type first.[^a365-tools-gateway] The Ignite post (2026-11-17) calls the Agent 365 integration GA;[^apim-ignite-blog] the later-updated AI Gateway announcement does not, tagging only the integration's threat protection preview,[^aigw-ga-blog] so the book keeps Learn's Preview.[^aigw-agent365][^a365-tools-gateway]

## Recently passed: 2026-06-01 to 2026-12-02

| Date | What changed | Effects now | Handled in | Source status | Source |
|---|---|---|---|---|---|
| 2026-07-01 | The transition page (2026-06-02) set this date for Defender's Copilot Studio and Foundry agent security to need an Agent 365 license, not Defender for Cloud Apps or Defender for Cloud licenses, and for Agent 365 **Block** rules to stop enforcing. Copilot Studio real-time protection through Defender for Cloud Apps was to stay unchanged for tenants still using it (note A). | No later page confirms the Block change (unclear): Defender's What's new (2026-11-16) is silent. Redefining rules restores blocking. Rule alerts move to `BehaviorInfo` behaviors (Preview; Learn, 2026-01-12); build custom detections on them. `AIAgentsInfo` (Deprecated; Learn, 2026-06-02) was to end on this date per the AgentsInfo page (2026-06-03), which the book follows; the transition page keeps it for licensed tenants until they migrate. Use `AgentsInfo` (Preview; Learn, 2026-11-16). | Chapters 7 and 37 (planned) | Verified on Learn; `AIAgentsInfo` end date in Conflict. **Re-check:** 2026-12-24. | [^defender-transition] [^defender-behaviorinfo] [^defender-agentsinfo] [^defender-whats-new] |
| July 2026, or May 2026 | Copilot Studio's Microsoft Entra Agent ID integration (No label; Learn, 2026-08-21) gives every new agent an Agent ID. The Agent ID page says May 2026; Copilot Studio What's new, July 2026. | Older agents keep app registrations until Microsoft (in a future update) or admins migrate them (Power Platform admin center, PowerShell, APIs). Standard-harness agents get one when created; Microsoft Copilot harness agents (Preview; Learn, 2026-11-04), at first publish, so their drafts have none. The book plans for May to July 2026. | Sections 15.2 and 15.3 (planned) | Conflict. **Re-check:** 2027-01-04. | [^cs-agent-id] [^cs-whats-new] [^cs-identities] [^cs-harnesses] |
| 2026-09-30 | For new data, Application Insights stopped writing seven `gen_ai` trace attribute values, such as prompts, responses and tool arguments, to `AppDependencies`, `AppTraces` and `AppEvents`; only `AppGenAIContent` (Preview; Learn, 2026-07-21) gets them. | Custom queries, alerts and workbooks over Foundry traces read a pointer instead, unless the temporary `optOutProtectGenAISensitiveData` flag (ending 2027-09-30) is registered. | Chapter 36 (planned) | Verified on Learn | [^foundry-trace-content] |
| 2026-10-01 | A 2026-09-15 Microsoft post said GCC customers could buy Agent 365 and Microsoft 365 G7 from this date; its 2026-10-01 update confirms only G7, for eligible customers, with more purchasing options from 2026-11-01 (Announced, not on Learn as of 2026-12-03). Whether Agent 365 can be bought alone in GCC is (unclear). | The service description marks the Tools Registry, tool-invocation blocking, data loss prevention and agent audit logs unavailable in GCC. Agent 365 met all FedRAMP High controls reviewed as of 2026-10-01; final authorization is pending. Confirm purchase timing with your account team or partner. | Chapter 45 (planned) | Microsoft announcement; GCC capabilities Verified on Learn. **Re-check:** 2027-01-04. | [^blog-g7] [^a365-sd] |
| 2026-10-23 16:00 UTC | Foundry began enforcing Microsoft Entra admin state (No label; Learn, 2026-10-09) for agents created since: an Entra block or deletion stops them. | Older agents have a legacy exception: Entra blocks and deletions don't stop them; disabling in Foundry does. A `state` of `enabled` with a disabled Entra status reveals one. Microsoft advises reviewing them with workload owners, intervening on infrastructure when urgent. | Chapters 18, 28 and 40 (planned) | Verified on Learn | [^foundry-entra-admin] |
| 2026-11-15 | Eligible Microsoft Defender Suite, Microsoft 365 E5 and E7 customers keep supported Defender data up to 90 days at no extra retention charge (No label; Learn, 2026-11-24), part of ISOC (Integrated Security Operations Center; Preview; Learn, 2026-10-22). | Defender XDR keeps `AgentsInfo` for 30 days only; behaviors get 90 days only from supported, enabled sources. | [Chapter 11](/guides/agent-365/evidence-logging-audit-retention) | Conflict (note D). **Re-check:** 2027-01-04. | [^xdr-isoc-retention] [^xdr-isoc-overview] |
| 2026-11-15 | Teams stopped creating Dataverse for Teams environments (Deprecated; Learn, 2026-11-23), even for a maker's first app or agent in a team. | Build new agents in a Dataverse environment and add them to Teams. Power Platform suspends unupgraded ones on 2027-09-15 and decommissions them on 2027-10-30. | [Chapter 12](/guides/agent-365/tenant-enablement-billing) | Verified on Learn | [^pp-changes] |
| 2026-11-22 | Microsoft set this date for automatic tenant-level onboarding (Preview; Learn, 2026-07-01) of supported Copilot Studio agents to real-time protection to start rolling out where Security for AI agents is enabled. | No end date or per-tenant status (unclear). Author's inference (Section 26.2): it adds auditing, not blocking (check the rules list for additions), so the 2026-12-23 action stands. | [Section 26.2](/guides/agent-365/copilot-studio-protection-retirement) | Verified on Learn. **Re-check:** 2026-12-24. | [^defender-rtp] |

**Note D (2026-11-15).** The ISOC overview (2026-10-22) says 30 days during the preview;[^xdr-isoc-overview] the retention page (2026-11-24), up to 90 days from 2026-11-15.[^xdr-isoc-retention] The book follows the later page but exports evidence within 30 days until they agree (author's design).

## How this chapter was made

This section was researched and drafted with AI assistance from Microsoft pages read on 2026-12-03 and 2026-12-04. Each product statement was checked against its cited page. The author reviews and approves each chapter before release.

## Sources

[^pp-changes]: Microsoft Learn, "Important changes (deprecations) coming in Power Platform" (last updated 2026-11-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/power-platform/important-changes-coming>

[^pp-me-enable]: Microsoft Learn, "Enable managed environments" (last updated 2026-06-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-enable>

[^pp-me-licensing]: Microsoft Learn, "Licensing requirements for managed environments" (last updated 2026-08-31; accessed 2026-12-03). <https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-licensing>

[^pp-license-consumption]: Microsoft Learn, "View license consumption for Power Apps (preview)" (last updated 2026-04-01; accessed 2026-12-04). <https://learn.microsoft.com/en-us/power-platform/admin/view-license-consumption-issues>

[^pp-export]: Microsoft Learn, "Export solutions" (last updated 2026-11-02; accessed 2026-12-04). <https://learn.microsoft.com/en-us/power-apps/maker/data-platform/export-solutions>

[^defender-rtp]: Microsoft Learn, "Protect AI agents in real time using Microsoft Defender" (last updated 2026-07-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection>

[^defender-transition]: Microsoft Learn, "Transition Microsoft Copilot Studio and Microsoft Foundry agent security capabilities to Microsoft Agent 365" (last updated 2026-06-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365>

[^defender-ai-get-started]: Microsoft Learn, "Enable security for AI agents using Microsoft Defender" (last updated 2026-10-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai>

[^defender-agentsinfo]: Microsoft Learn, "AgentsInfo" (last updated 2026-06-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table>

[^defender-whats-new]: Microsoft Learn, "What's new in Microsoft Defender XDR" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/whats-new>

[^defender-behaviorinfo]: Microsoft Learn, "BehaviorInfo (Preview)" (last updated 2026-01-12; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table>

[^xdr-isoc-retention]: Microsoft Learn, "Data ingestion, retention, and billing for ISOC in Microsoft Defender" (last updated 2026-11-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention>

[^xdr-isoc-overview]: Microsoft Learn, "ISOC in Microsoft Defender" (last updated 2026-10-22; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/isoc-overview>

[^aigw-ga-blog]: Microsoft Tech Community, Integrations on Azure Blog, "Azure AI Gateway is now generally available: Ship faster, stay in control" (published 2026-11-17; updated 2026-12-04; accessed 2026-12-04). <https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-ai-gateway-is-now-generally-available-ship-faster-stay-in-control/4572644>

[^apim-ignite-blog]: Microsoft Tech Community, Integrations on Azure Blog, "What's new in Azure API Management at Microsoft Ignite 2026" (published 2026-11-17; last updated 2026-11-17; accessed 2026-12-03). <https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194>

[^apim-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and Azure API Management (preview)" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/agent-365>

[^aigw-migrate]: Microsoft Learn, "Migrate from the AI Gateway tier in API Management" (last updated 2026-10-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource>

[^aigw-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and AI Gateway" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365>

[^a365-tools-gateway]: Microsoft Learn, "Manage Tools Gateway" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway>

[^mda-migrate]: Microsoft Learn, "Migrate file policies to Microsoft Purview" (last updated 2026-08-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-file-policies-to-purview>

[^mda-whats-new]: Microsoft Learn, "What's new in Microsoft Defender for Cloud Apps" (last updated 2026-12-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-cloud-apps/release-notes>

[^targeted-release]: Microsoft Learn, "Plan for the retirement of Targeted release in Microsoft 365" (last updated 2026-10-07; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/admin/manage/targeted-release-retirement>

[^sentinel-whats-new]: Microsoft Learn, "What's new in Microsoft Sentinel" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/sentinel/whats-new>

[^foundry-guardrails]: Microsoft Learn, "Guardrails and controls overview in Microsoft Foundry" (last updated 2026-11-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview>

[^foundry-groundedness]: Microsoft Learn, "Groundedness detection filter" (last updated 2026-09-08; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-groundedness>

[^foundry-cloud-eval]: Microsoft Learn, "Introduction to cloud evaluation with Microsoft Foundry SDK" (last updated 2026-10-30; accessed 2026-12-04). <https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/cloud-evaluation>

[^foundry-continuous-eval]: Microsoft Learn, "Set up continuous and scheduled evaluation" (last updated 2026-11-11; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/continuous-scheduled-evaluation>

[^foundry-governance]: Microsoft Learn, "Foundry governance" (last updated 2026-11-10; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview>

[^foundry-custom]: Microsoft Learn, "Register and manage custom agents" (last updated 2026-10-28; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/register-custom-agent>

[^foundry-migrate-custom]: Microsoft Learn, "Migrate custom agents to external agents" (last updated 2026-10-27; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/migrate-custom-to-external-agent>

[^foundry-external]: Microsoft Learn, "Register external agents for observability and evaluation" (last updated 2026-11-11; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/register-external-agent>

[^foundry-trace-content]: Microsoft Learn, "Restrict access to sensitive content in Microsoft Foundry traces (preview)" (last updated 2026-07-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/traces-sensitive-content>

[^foundry-entra-admin]: Microsoft Learn, "Manage Microsoft Foundry agent availability as an administrator" (last updated 2026-10-09; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin>

[^cs-agent-id]: Microsoft Learn, "Microsoft Entra Agent IDs for Copilot Studio agents" (last updated 2026-08-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities>

[^cs-identities]: Microsoft Learn, "Agent identities and authentication for Copilot Studio" (last updated 2026-08-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview>

[^cs-harnesses]: Microsoft Learn, "Harnesses in Copilot Studio" (last updated 2026-11-13; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview>

[^cs-whats-new]: Microsoft Learn, "What's new in Copilot Studio" (last updated 2026-11-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new>

[^blog-g7]: Microsoft Cloud Blog (US Government), "Introducing Microsoft 365 G7: Intelligence + Trust for the mission ahead" (published 2026-09-15; last updated 2026-10-01; accessed 2026-12-03). <https://www.microsoft.com/en-us/microsoft-cloud/blog/us-government/2026/09/15/introducing-microsoft-365-g7-intelligence-trust-for-the-mission-ahead/>

[^a365-sd]: Microsoft Learn, "Microsoft Agent 365" service description (last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>
