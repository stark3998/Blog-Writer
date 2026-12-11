---
title: "Tenant enablement, billing and Power Platform foundation"
slug: "tenant-enablement-billing"
part: "Part III. Phase 2: Foundation"
chapter: "12"
order: 12
summary: "Accept the terms knowing what starts collecting, turn Frontier on twice, activate usage-based billing, and convert developer environments before 2026-12-15."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses:
    - "Microsoft Agent 365, or Microsoft 365 E7 (at least one user licensed to enable Agent 365)"
    - "Microsoft 365 E7 (at least one license in the tenant for Agent 365 Frontier enrollment)"
    - "Microsoft 365 Frontier for AI Teammates (per agent instance, Frontier preview)"
    - "Microsoft Defender (Security for AI; Security Administrator onboarding)"
    - "Azure subscription (Microsoft Foundry resources; pay-as-you-go billing method)"
    - "Copilot Credit Pre-Purchase Plan (P3) or Prepaid Capacity packs, where used instead of or alongside pay-as-you-go"
    - "Power Apps Premium, Power Automate Premium, Microsoft Copilot Studio, Copilot Studio for Microsoft 365 Copilot, Power Pages, Dynamics 365 Premium, Enterprise, Team Members, or Dynamics 365 Customer Insights (Managed Environments entitlement)"
  roles:
    - "Global Administrator (Agent 365 terms acceptance, Agent 365 Frontier enrollment, Agent 365 Tools and Work IQ service principals, new Azure subscription from the admin center, access-request setting)"
    - "AI Administrator, Security Administrator or Office Apps Administrator (tenant Frontier opt-in)"
    - "Billing Administrator (create spending policies)"
    - "AI Administrator (edit spending policies, limits and alerts; approve agent requests)"
    - "AI Reader or Global Reader (consumption dashboards and reports)"
    - "Security Administrator (Defender Security for AI onboarding and the Microsoft 365 connector)"
    - "Cloud Application Administrator, Application Administrator or service principal owner (re-enable the Copilot Studio agent identity blueprint application)"
    - "Power Platform Administrator or Dynamics 365 Administrator (Managed Environments)"
    - "Power Platform Administrator (tenant isolation, environment routing, tenant data policies)"
    - "Environment Admin (environment-level data policies)"
    - "Owner or Contributor on the Azure subscription or Foundry resource (a365LoggingEnabled, Advanced billing settings)"
control_objectives: ["CO1", "CO9", "CO10"]
features:
  - name: "Microsoft Agent 365"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/overview"
    source_date: 2026-12-03
  - name: "Microsoft Agent 365 Terms of Use acceptance"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
  - name: "Security for AI Enable toggle (Microsoft Defender)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
  - name: "Agent 365 step of the Security for AI setup checklist"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
  - name: "Microsoft 365 connector (Microsoft Defender)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
  - name: "Agent 365 data collection for Microsoft Foundry (a365LoggingEnabled, a365Status)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection"
    source_date: 2026-12-10
  - name: "Microsoft Frontier program tenant opt-in"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier"
    source_date: 2026-11-16
  - name: "Agent 365 Frontier enrollment"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
  - name: "Microsoft 365 Frontier for AI Teammates license"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
  - name: "Agent management rules (Premium capability)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings"
    source_date: 2026-09-03
  - name: "Agent and plugin access"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings"
    source_date: 2026-09-03
  - name: "Sharing (tenant agent setting)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings"
    source_date: 2026-09-03
  - name: "User access (tenant agent setting)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings"
    source_date: 2026-09-03
  - name: "Agent feedback sharing"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings"
    source_date: 2026-09-03
  - name: "Tags (agent settings)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings"
    source_date: 2026-09-03
  - name: "Policy templates (Premium capability)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Agent 365 Tools service principal"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/tooling"
    source_date: 2026-12-08
  - name: "Work IQ service principal"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/enable-work-iq"
    source_date: 2026-06-16
  - name: "Microsoft Copilot Studio agent identity blueprint (enterprise application)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
  - name: "Usage-based billing and Copilot Credits"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits"
    source_date: 2026-12-10
  - name: "Default spending policy"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-copilot-credits-setup"
    source_date: 2026-10-30
  - name: "Identity-based spending policy"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-credits"
    source_date: 2026-10-30
  - name: "Resource-based spending policy (Copilot Studio)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-studio-costs"
    source_date: 2026-10-30
  - name: "Auto-apply new services"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits"
    source_date: 2026-12-10
  - name: "Model templates"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-copilot-credits-setup"
    source_date: 2026-10-30
  - name: "Cost Management credit requests and request policies"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-copilot-credits-monitor-spending"
    source_date: 2026-11-17
  - name: "Access to usage-based billing experiences"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/implement/request-access-usage-based-billing-experiences"
    source_date: 2026-11-12
  - name: "AI experiences enabled by usage-based billing (discovery setting)"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/implement/discovery-setting-ai-experiences"
    source_date: 2026-06-15
  - name: "Microsoft 365 Copilot Cost Management API"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/cost-management/overview"
    source_date: 2026-12-03
  - name: "Managed Environments"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-enable"
    source_date: 2026-06-24
  - name: "Unmanaged developer environments and the Power Apps Developer Plan"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/important-changes-coming"
    source_date: 2026-11-23
  - name: "Environment groups"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/environment-groups"
    source_date: 2025-07-28
  - name: "Environment group rules"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/environment-groups-rules"
    source_date: 2026-10-14
  - name: "Environment routing"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/default-environment-routing?tabs=new"
    source_date: 2026-10-06
  - name: "Power Platform tenant isolation (Restrict cross-tenant connections)"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/cross-tenant-restrictions"
    source_date: 2025-04-23
  - name: "Power Platform data policies for agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention"
    source_date: 2026-10-01
  - name: "Data policy enforcement latency (Power Platform)"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention"
    source_date: 2026-10-14
  - name: "Microsoft 365 environment for recurring Copilot prompts"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/recurring-copilot-prompts"
    source_date: 2025-09-17
  - name: "Environment Maker in the Default environment"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/governance-considerations"
    source_date: 2026-04-07
  - name: "Automatic Agent 365 registration for Microsoft build platforms"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
  - name: "Draft agent visibility in the agent registry"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview"
    source_date: 2026-12-04
  - name: "Dynamic agent risk in the agent registry"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
  - name: "Managed Environments licensing enforcement (February 2027)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-licensing"
    source_date: 2026-08-31
sources:
  - key: "a365-overview"
    title: "Overview of Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/overview"
    source_date: 2026-12-03
    accessed: 2026-12-10
  - key: "a365-agent-management"
    title: "Agent management in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview"
    source_date: 2026-12-04
    accessed: 2026-12-10
  - key: "a365-settings"
    title: "Agent settings in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings"
    source_date: 2026-09-03
    accessed: 2026-12-10
  - key: "a365-registry"
    title: "Manage agent registry in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "a365-frontier"
    title: "Preview Microsoft Agent 365 features through the Frontier program"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
    accessed: 2026-12-10
  - key: "a365-data-residency"
    title: "Data handling, data residency, and compliance in Agent 365 observability"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
    accessed: 2026-12-10
  - key: "a365-tooling"
    title: "Add and manage tools"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/tooling"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "a365-sd"
    title: "Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
    accessed: 2026-12-10
  - key: "m365-frontier-start"
    title: "Get started with the Microsoft Frontier Program"
    url: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "defender-ai-get-started"
    title: "Enable security for AI agents using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
    accessed: 2026-12-10
  - key: "foundry-a365-data"
    title: "Configure Agent 365 data collection for Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "workiq-enable"
    title: "Enable your tenant for Work IQ"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/enable-work-iq"
    source_date: 2026-06-16
    accessed: 2026-12-10
  - key: "cs-agent-id"
    title: "Microsoft Entra Agent IDs for Copilot Studio agents"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
    accessed: 2026-12-10
  - key: "copilot-credits-billing"
    title: "Understand usage-based billing and cost management for Copilot Credits"
    url: "https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "ubb-setup"
    title: "Set up usage-based billing for Copilot Credits"
    url: "https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-copilot-credits-setup"
    source_date: 2026-10-30
    accessed: 2026-12-10
  - key: "copilot-credits-manage"
    title: "Managing AI experiences enabled by usage-based billing"
    url: "https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-credits"
    source_date: 2026-10-30
    accessed: 2026-12-10
  - key: "ubb-cs-costs"
    title: "Manage Copilot Studio costs in the Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-studio-costs"
    source_date: 2026-10-30
    accessed: 2026-12-10
  - key: "ubb-monitor"
    title: "Monitor Copilot Credit spending"
    url: "https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-copilot-credits-monitor-spending"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "ubb-reqaccess"
    title: "Access requests to usage-based billing experiences"
    url: "https://learn.microsoft.com/en-us/copilot/implement/request-access-usage-based-billing-experiences"
    source_date: 2026-11-12
    accessed: 2026-12-10
  - key: "ubb-discovery"
    title: "Discovery setting for AI experiences enabled by usage-based billing"
    url: "https://learn.microsoft.com/en-us/copilot/implement/discovery-setting-ai-experiences"
    source_date: 2026-06-15
    accessed: 2026-12-10
  - key: "ubb-api"
    title: "Microsoft 365 Copilot Cost Management API overview"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/cost-management/overview"
    source_date: 2026-12-03
    accessed: 2026-12-10
  - key: "pp-changes"
    title: "Important changes (deprecations) coming in Power Platform"
    url: "https://learn.microsoft.com/en-us/power-platform/important-changes-coming"
    source_date: 2026-11-23
    accessed: 2026-12-10
  - key: "pp-me-enable"
    title: "Enable managed environments"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-enable"
    source_date: 2026-06-24
    accessed: 2026-12-10
  - key: "pp-me-licensing"
    title: "Licensing requirements for managed environments"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-licensing"
    source_date: 2026-08-31
    accessed: 2026-12-10
  - key: "pp-env-groups"
    title: "Environment groups"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/environment-groups"
    source_date: 2025-07-28
    accessed: 2026-12-10
  - key: "pp-env-group-rules"
    title: "Rules for environment groups"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/environment-groups-rules"
    source_date: 2026-10-14
    accessed: 2026-12-10
  - key: "pp-routing"
    title: "Environment routing"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/default-environment-routing?tabs=new"
    source_date: 2026-10-06
    accessed: 2026-12-10
  - key: "pp-tenant-isolation"
    title: "Cross-tenant inbound and outbound restrictions"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/cross-tenant-restrictions"
    source_date: 2025-04-23
    accessed: 2026-12-10
  - key: "pp-dlp"
    title: "Data policies"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention"
    source_date: 2026-10-14
    accessed: 2026-12-10
  - key: "cs-data-policies"
    title: "Configure data policies for agents"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention"
    source_date: 2026-10-01
    accessed: 2026-12-10
  - key: "pp-governance"
    title: "Security and governance considerations in Power Platform"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/governance-considerations"
    source_date: 2026-04-07
    accessed: 2026-12-10
  - key: "pp-recurring"
    title: "Microsoft 365 environment for recurring Copilot prompts"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/recurring-copilot-prompts"
    source_date: 2025-09-17
    accessed: 2026-12-10
---
Chapter 12 is where the tenant stops being a plan and starts producing data. It accepts the Agent 365 terms, turns Frontier on twice, saves an agent settings baseline, creates three service principals, activates usage-based billing, and builds the Power Platform foundation under every Copilot Studio agent in this book. Three of those steps have no documented undo, and one deadline falls five days after drafting.

**Evidence status.** Every product statement here is documented by Microsoft on the dated page cited, unless marked [community]. Nothing has been run in the book's lab. The procedures are written to run, every acceptance test carries *Lab status: Not yet run*, and each page cited was re-read on 2026-12-10.

## What this chapter builds

- Accepted Agent 365 Terms of Use, with a dated inventory of which Microsoft Foundry resources were collecting before the click and which were opted out.
- Two Frontier switches, each run by a different role, scoped to one pilot group.
- A saved agent settings baseline on **Agents** > **Settings**, each setting recorded with its limit.
- Three service principals, verified by name in Entra enterprise applications.
- An activated default spending policy, plus group-scoped policies with `Auto-apply new services` off wherever one gates.
- A Power Platform foundation: no unmanaged developer environments left, published group rules, routing on, a data-policy baseline, isolation on.

## Prerequisites

[Chapter 10](/guides/agent-365/admin-roles-privileged-access) comes first: it makes `Global Administrator`, `AI Administrator`, `AI Reader`, `Security Administrator`, `Cloud Application Administrator` and `Application Administrator` PIM-eligible rather than standing. This guide treats the four it misses the same way — `Billing Administrator`, `Office Apps Administrator`, `Power Platform Administrator`, `Dynamics 365 Administrator`; `Environment Admin` is a Dataverse role, outside PIM. [Chapter 11](/guides/agent-365/evidence-logging-audit-retention) comes first too: Agent 365 deletes observability data after 30 days,[^a365-data-residency] so the export path must exist.

- **Licenses.** At least one user with a qualifying Microsoft Agent 365 license, which is what enables Agent 365 for the tenant.[^a365-overview] `Microsoft 365 (E7)` includes Microsoft 365 E5, Microsoft Copilot, Microsoft Agent 365 and Microsoft Entra Suite,[^a365-agent-management] and Frontier needs one.[^a365-frontier]
- **Groups.** Spending policies reach users and resource accounts only through security groups,[^copilot-credits-manage] so those must exist already.
- **Power Platform.** Premium licenses for anyone running assets in a managed environment; those use rights are not in the Power Apps Developer Plan.[^pp-changes]
- **GCC.** Section 12.5 does not apply.

## Order of operations

```mermaid
flowchart TD
  S0["S0 Inventory the Foundry estate, opt out per resource"] -.-> S1["S1 Accept the Agent 365 Terms of Use (no rollback)"]
  S1 --> S2["S2 Confirm Defender Security for AI and Chapter 11's connector"]
  S1 -.-> S3["S3 Tenant Frontier opt-in"]
  S3 -.-> S4["S4 Allow agents and plugins built by Microsoft"]
  S4 --> S5["S5 Agent 365 Frontier enrollment (no rollback)"]
  S5 -.-> S6["S6 Tenant agent settings baseline"]
  S6 -.-> S7["S7 Agent 365 Tools, Copilot Studio blueprint (no removal)"]
  S7 -.-> S8["S8 Activate the default spending policy"]
  S8 --> S9["S9 Group-scoped gates, Auto-apply new services off"]
  S8 -.-> S10["S10 Work IQ principal, which needs the billing plan (no removal)"]
  subgraph DEADLINE["Dated lane: before 2026-12-15, gated by nothing above"]
    P1["P1 Convert unmanaged developer environments"]
  end
  P1 --> P3["P3 Environment groups, managed environments only"]
  P3 --> P4["P4 Publish the group rules"]
  P4 --> P2["P2 Environment routing, naming an existing group"]
  P2 -.-> P5["P5 Data-policy baseline"]
  P5 -.-> P6["P6 Tenant isolation"]
  LEGEND["Solid arrow: Microsoft documents the dependency. Dashed arrow: the order this guide recommends."]
```

**D12.1.** Microsoft documents a dependency direction in five places here, and only five. Agent 365 onboarding precedes Defender security for AI agents, because that onboarding enables it.[^defender-ai-get-started] The publisher-category setting precedes Frontier: approve the agent types before users can reach Frontier agents.[^m365-frontier-start] The default spending policy precedes any other, which takes its billing method.[^ubb-setup] Managed Environments precedes groups, because a group takes only managed environments.[^pp-env-groups] A group precedes routing, because a routing rule selects the group its new environments join.[^pp-routing] **Everywhere else the sequence above is the order this guide recommends, not Microsoft's instruction.** It runs by blast radius: steps that start collection, or cannot be undone, go first, forcing the review that ought to precede them. Terms acceptance, Frontier enrollment and the two created principals carry no documented undo, marked in the diagram.

## 12.1 The acceptance moment

Agent 365 data collection for Microsoft Foundry (No label; Learn, 2026-12-10) is opt-out. When Agent 365 is enabled for an Entra tenant, Foundry resources in the same Azure tenant have `a365LoggingEnabled` set to `true` by default, and opting out is per resource.[^foundry-a365-data] Collection needs all three of a license, tenant consent and the flag; the flag alone does not start it.[^foundry-a365-data] Every project and prompt agent inherits the resource's setting, with no override.[^foundry-a365-data] So the first move is a read of the estate, not a click: the window to opt out *before anything is collected* closes at acceptance, and nothing documents a way to un-accept. The flag stays settable afterward, both ways,[^foundry-a365-data] but whether a `false` set before enablement survives the default is undocumented, so this guide opts out first and re-reads after — the author's design.

Acceptance also starts third-party collection,[^a365-data-residency] and in ten named regions gates storage of any agent data at all.[^a365-data-residency] Defender onboards itself, **Enable** on by default,[^defender-ai-get-started] but the step that is not automatic fails quietly: without the Microsoft 365 connector, Copilot Studio agent alerts do not reach the Defender portal.[^defender-ai-get-started]

### P12.1 — Decide, then accept, then confirm

| Field | Value |
|---|---|
| Owner role (least privilege) | `Global Administrator` for the acceptance, under PIM, with no documented alternative; the read-only steps need `Global Reader` and Azure `Reader`; steps 6 and 7 need `Security Administrator` or higher in Microsoft Entra ID, the least-privileged documented role for Defender onboarding[^defender-ai-get-started] |
| Day label | Day 0, first: nothing else in this chapter precedes the acceptance |
| Prerequisites | A qualifying license; Chapter 11's export path |
| Status of features used | Agent 365 GA (Learn, 2026-12-03); acceptance and `Security for AI` No label (Learn, 2026-10-20, 2026-10-30); both Foundry properties No label on a `-preview` API (Learn, 2026-12-10) |
| Steps | 1. **Inventory** both properties on every `Microsoft.CognitiveServices/accounts` resource in every subscription (first block); Azure `Reader` suffices, and the API version is a preview pin to re-check at run time.[^foundry-a365-data] 2. **Opt out first** where privacy, works-council or residency review requires it (second block); that needs Owner or Contributor on the resource, Azure RBAC rather than Microsoft 365.[^foundry-a365-data] 3. **Check the regional gate:** Austria, Chile, Denmark, Indonesia, Israel, Malaysia, Mexico, Qatar, Spain, Taiwan.[^a365-data-residency] 4. **Accept the Microsoft Agent 365 Terms of Use** in the Microsoft 365 admin center. 5. **Re-read every resource, and read `a365Status`, not the flag:** it is read-only, reporting `Enabled`, `Disabled` or `NotLicensed`.[^foundry-a365-data] Require `Disabled` where you opted out; re-apply `false` where the flag came back `true`. 6. **See what turned itself on:** in the Defender portal, **Settings** > **Security for AI** > **Get started**, where the toggle and the **Agent 365** checklist step are status, not actions.[^defender-ai-get-started] 7. **Confirm the Microsoft 365 connector reads Connected,** keeping **Microsoft Entra Users and groups** and adding **Microsoft Entra ID Management events** and **Microsoft 365 activities**.[^defender-ai-get-started] P11.3 builds it, with the reconnect a pre-January-2026 tenant needs; an under-selected connector still reads **Connected** |
| Rollback | Partial: reset the flag per resource, and Defender's **Enable** to **Off**.[^defender-ai-get-started] The reset binds hosted agent sessions that start after it, so running ones keep exporting until they end.[^foundry-a365-data] **No documented rollback for terms acceptance.** Nor does an opt-out bind agent code: explicit Agent 365 SDK configuration in a Hosted agent overrides a resource-level disablement[^foundry-a365-data] |
| Evidence produced | `a365Status` per resource; the Defender **Security for AI** page |
| Acceptance test | AT-12.1 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

```bash
# Step 1 - read a365LoggingEnabled and a365Status across the estate
for id in $(az resource list \
  --resource-type Microsoft.CognitiveServices/accounts \
  --query "[].id" -o tsv); do
  az resource show --ids "$id" \
    --api-version 2026-03-15-preview \
    --query "{name:name, logging:properties.a365LoggingEnabled, status:properties.a365Status}" \
    -o tsv
done
```

```bash
# Step 2 - opt one resource out before the acceptance
az resource update \
  --resource-group <resource-group> \
  --name <foundry-resource-name> \
  --resource-type Microsoft.CognitiveServices/accounts \
  --api-version 2026-03-15-preview \
  --set properties.a365LoggingEnabled=false
```

The pages disagree: the agent-management page (Learn, 2026-12-04) says Agent 365 licenses are required for data collection only for third-party agents,[^a365-agent-management] while the Foundry page (Learn, 2026-12-10) requires license, consent and flag together.[^foundry-a365-data] This guide follows the newer, more specific page; **Q28** stays open.

## 12.2 Frontier, twice [Frontier]

Two switches, two role sets: the tenant opt-in to the Microsoft Frontier program (Frontier preview; Learn, 2026-11-16) runs under three lower roles,[^m365-frontier-start] the Agent 365 Frontier enrollment (Frontier preview; Learn, 2026-11-30) under `Global Administrator` only,[^a365-frontier] so recurring work sits below the privileged account. Licensing splits too — one Microsoft E7 license for the tenant, then `Microsoft 365 Frontier for AI Teammates` licenses assigned per agent instance and required before an instance can be created.[^a365-frontier] Microsoft's wording belongs beside the tag: "Frontier should not be used for product evaluations."[^a365-frontier]

### P12.2 — Turn on Frontier twice

| Field | Value |
|---|---|
| Owner role (least privilege) | Step 1, `AI Administrator`, `Security Administrator` or `Office Apps Administrator`;[^m365-frontier-start] step 2, no role stated by Microsoft, so this guide proposes the same three; steps 3 and 4, `Global Administrator` under PIM, the only part of this card with no lower option; step 5, `AI Administrator`[^a365-registry] |
| Day label | Day 0, after P12.1; step 4 waits three hours, so validation can fall on Day 1 |
| Prerequisites | One E7 license, the terms accepted, a pilot group |
| Status of features used | Frontier preview throughout (Learn, 2026-11-16 and 2026-11-30) |
| Steps | 1. **Tenant opt-in:** **Settings** > **Org settings** > **Organization profile** > **Release preferences** > **Turn on Frontier** > `Specific users and groups`, naming the pilot group.[^m365-frontier-start] That pane was rolling out from mid-November 2026 and may be absent; then use **Copilot** > **Settings** > **View all**, search `Frontier`, **Copilot Frontier** > **Turn on Frontier**.[^m365-frontier-start] 2. **Approve the publisher category first,** an order Microsoft states: **Agent** > **Settings** > **Agent and plugin access**, confirming **Allow agents and plugins built by Microsoft**.[^m365-frontier-start] 3. **Enroll:** **Agents** > **Overview** > **Try now** > **I agree**. 4. **Wait, then validate.** Allow three hours for Frontier features and agents to reach users.[^m365-frontier-start] **Billing** > **Licenses** should then show 25 active `Microsoft 365 Frontier for AI Teammates` licenses;[^a365-frontier] the page's own enrollment check is that the Agent 365 Terms of Service are accepted.[^a365-frontier] 5. **Deploy to the pilot group only:** **Agents** > **All agents**, the agent, the **Users** tab, add the group, **Install**; pinning can take up to six hours to reach end users.[^a365-registry] 6. **Do not expect AI providers to be switched on for you.** Frontier never enables AI providers on an organization's behalf,[^m365-frontier-start] so a dependent feature stays unusable until approved |
| Rollback | Reduce the assigned group or turn the switch off; the faster kill switch is at the agent, since one turned off in the Agent view is unavailable regardless of enrollment.[^m365-frontier-start] **No documented rollback for the Frontier terms acceptance** |
| Evidence produced | 25 licenses under **Billing** > **Licenses**; the pilot group's membership |
| Acceptance test | None of the three covers Frontier, because no refusal shape is documented |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

**Troubleshooting.** On `Forbidden – Access denied by Frontier access control.`, Microsoft's fix is to set access to **Specific users** or **No access** and back to **All users**, allowing up to an hour.[^a365-frontier] That ending widens Frontier past the pilot group; returning it to the group, with another hour's wait, is this guide's adaptation.

## 12.3 The tenant agent settings baseline

The agent settings page is the oldest carrying a whole section of this chapter, and no control on it has a banner.

**T12.1 — the baseline, in the page's own order.** All seven No label — unconfirmed, not stable (Learn, 2026-09-03). The fourth column is the point: three rows are easy to misread.

| Setting | Values | What it stops | What it does not stop |
|---|---|---|---|
| `Agent management rules` (Premium[^a365-sd]) | Five actions, including `Apply template` | Lifecycle drift, in bulk | `Reassign Ownerless Agents` reaches only Agent Builder agents,[^a365-settings] leaving Copilot Studio and Foundry ones ownerless; `Apply template` is one-time, not scheduled, and skips blueprints and AI teammates[^a365-settings] |
| `Agent and plugin access` | Microsoft, your organization, external publishers | Installation from a category that is off | Visibility: users still see Microsoft-built agents when it is off, but cannot install them[^a365-settings] |
| `Policy templates` (Premium;[^a365-sd] the page's bullets say `Security templates`) | Preset security and compliance sets | Per-agent drift, where applied | Anything outside the run; delivery is `Apply template` |
| `Sharing` | `All users`; `No users`; `Specific users` | Org-level sharing | Direct sharing to individuals,[^a365-settings] and anything not built with Agent Builder[^a365-settings] |
| `User access` | `All users` (default); `No users`; `Specific users or groups` | Who can access and install agents | The default is all users, subject to existing app policies[^a365-settings] |
| `Agent feedback sharing` | `No agents`; `All agents`; `Selected agents` | Ratings reaching the developer | Rating itself, or what data an agent reaches |
| `Tags` | 50 per organization[^a365-settings] | Unlabeled inventory | Deleting a tag removes it from every agent using it[^a365-settings] |

### P12.3 — Settings baseline and the three service principals

| Field | Value |
|---|---|
| Owner role (least privilege) | For the settings: unstated by Microsoft; the nearest documented statement restricts approving agent requests and assigning ownership to `AI Administrator` or `Global Administrator`.[^a365-agent-management] For the principals: `Global Administrator` for two, under PIM; for the blueprint, `Cloud Application Administrator`, `Application Administrator` or the principal's owner[^cs-agent-id] |
| Day label | Day 0 for steps 1, 2 and 4. Step 3 needs the billing plan P12.4 activates, so this card spans into Day 1 |
| Prerequisites | P12.1 complete; the Agent 365 CLI on the .NET 10 SDK for Agent 365 CLI 3.0, a pin two days old at drafting;[^a365-tooling] for Work IQ, a usage-based billing plan set up in Copilot Studio with an Azure subscription and resource group assigned, plus the user assigned to that plan[^workiq-enable] |
| Status of features used | Settings No label (Learn, 2026-09-03), two of them Premium (Learn, 2026-11-18); all three principals No label |
| Steps | 1. Open **Agents** > **Settings** and work down T12.1's rows in the page's order, saving each. `Policy templates` is read-and-record only here, since it is delivered through the `Apply template` rule. The page documents no API and no export, so a dated manual capture is the only baseline. Steps 2 to 4 create the principals and run in 12.4 |
| Rollback | Settings are re-selectable, except `Apply template`, which has already run against agents, so the undo is at the agent. No removal is documented for the two created principals, and disabling the blueprint is an outage, not a rollback |
| Evidence produced | The saved settings, dated; the principals by name; the blueprint at **Yes** |
| Acceptance test | AT-12.2 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

## 12.4 Three service principals, by name

Two are created once per tenant, with no least-privileged alternative documented; the third the platform creates, and the job is to keep it on. Each carries an application ID on its Microsoft page; this guide prints none, so verify each **by name** in Entra enterprise applications. The third shapes later chapters: every Copilot Studio agent identity is a child of the one tenant-wide blueprint principal[^cs-agent-id] — no trust boundary there, while other build surfaces hang off their own ([Chapter 18](/guides/agent-365/entra-agent-id-design)).

**Steps 2 to 4, continuing P12.3.**

2. **Agent 365 Tools.** One-time per tenant, requiring Global Administrator privileges.[^a365-tooling] Download `New-Agent365ToolsServicePrincipalProdPublic.ps1` from `microsoft/Agent365-devTools` under `scripts/cli/Auth/`, run it from PowerShell as Administrator, and sign in with Azure credentials.[^a365-tooling] This guide adds a step Microsoft does not: read the script first — it comes from a public repository and then signs in with those credentials.
3. **Work IQ.** One-time per organization, `Global Administrator`. In Graph Explorer set method **POST** and the URL `https://graph.microsoft.com/v1.0/servicePrincipals` *before* consenting, because the scopes offered follow the URL and method.[^workiq-enable] Then **Modify permissions** and consent to `Application.ReadWrite.All`, for that session only, without changing organization-wide permissions.[^workiq-enable] Put the Work IQ `appId` from the Learn page in the body and **Run query**: `201 Created` is success, a conflict error means it exists.[^workiq-enable]
4. **Microsoft Copilot Studio agent identity blueprint.** It arrives with the first agent identity in an environment, so confirm and keep it on: **Entra ID** > **Enterprise apps** > **All applications**, the blueprint, **Properties** > **Enabled for users to sign-in?** = **Yes** > **Save**.[^cs-agent-id] Microsoft requires it on for the full duration of an environment copy or restore, and whenever Copilot Studio provisions agent identities — every new agent.[^cs-agent-id] Off produces `AADSTS7000112`.[^cs-agent-id]

## 12.5 Billing, and the limits of using it as a gate

**Not applicable in GCC:** the service description lists spending-policy configuration under Agent 365 Cost Management with GCC availability of `No`.[^a365-sd]

Elsewhere, usage-based billing is the only control here reaching agent and Copilot consumption directly, which makes it tempting as an access gate. No Learn page cited carries a banner for it, so it is No label, not GA (Learn, 2026-12-10); [Appendix B](/guides/agent-365/status) holds the announcement that disagrees. It gates at the boundary: hitting a limit removes access to agents and services for the rest of the month.[^copilot-credits-manage] Precedence is what breaks it.

### P12.4 — Activate billing, then build the gates

| Field | Value |
|---|---|
| Owner role (least privilege) | Creation, `Global Administrator` or `Billing Administrator`: with delegated access only those two create policies.[^ubb-api] Editing, `AI Administrator`; dashboards, `AI Reader` or `Global Reader`.[^ubb-setup] One page lists `License Administrator` in both bands,[^ubb-setup] so treat it as read-only |
| Day label | Day 0; step 4 takes up to 24 hours to apply, so its confirmation falls on Day 1 |
| Prerequisites | Security groups, and a billing method decided first: a new Azure subscription from the admin center is `Global Administrator` only, and `Advanced billing settings` needs Azure `Owner` or `Contributor` on it — Azure RBAC, not Microsoft 365[^ubb-setup] |
| Status of features used | Billing and policies No label (Learn, 2026-12-10 and 2026-10-30); Cost Management API Preview on `/beta` (Learn, 2026-12-03); discovery setting Deprecated (Learn, 2026-06-15) |
| Steps | 1. **Activate.** At **Copilot** > **Cost Management** > **Get Started**, Microsoft's thirteen steps carry three decisions: the billing method, whose subscription is selected by default for later policies;[^ubb-setup] the per-user limit; and an alert threshold, after which emails repeat daily.[^ubb-setup] 2. **Turn `Auto-apply new services` off on every policy acting as a gate** — Microsoft's advice for policies that should not automatically govern future services or agents.[^copilot-credits-manage] That list grew again by 2026-12-10, and the overview page now tells admins to review their policies.[^copilot-credits-billing] 3. **Create group-scoped identity policies:** **Configuration** > **+ Add spending policy**, scope `Identity`, `Specific groups`, then services, limits and alerts. Minimum 2,000 credits per user per month.[^copilot-credits-manage] A resource-based policy is the alternative, best started on specific environments; allow up to 12 minutes after linking one.[^ubb-cs-costs] Custom request policies name alternate approvers or route requests elsewhere, at **Credit requests** > **Request policies**.[^ubb-monitor] 4. **Set the access-request setting:** **Copilot** > **Settings** > **All Settings** > **Access to usage-based billing experiences**, owned by `Global Administrator`; allow 24 hours.[^ubb-reqaccess] It controls who can request access and does not complete the setup.[^ubb-reqaccess] 5. **Stop using the deprecated discovery setting,** which only ever controlled visibility while Cost Management controlled access and spending[^ubb-discovery] |
| Rollback | Removing an environment from a resource-based policy resumes the applicable Power Platform admin center policy automatically.[^ubb-cs-costs] An identity-based policy cannot be converted into a resource-based one[^copilot-credits-manage] |
| Evidence produced | The `Policies` view under **Consumption**, where active users means those who generated usage[^copilot-credits-billing] |
| Acceptance test | AT-12.3 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

**T12.2 — spending-policy design traps.** All rows: Learn, 2026-10-30.

| Assumption | Documented behavior | Consequence |
|---|---|---|
| The default is a tenant ceiling | Each additional policy has its own independent limit and does not inherit the tenant-level limit[^ubb-setup] | Exposure is the sum |
| The most restrictive wins | The chosen policy applies in full and settings from other policies are not combined[^copilot-credits-manage] | Restrictive loses to generous |
| A blocked user falls through | Users at their limit can request credits but do not default to other policies[^copilot-credits-manage] | The block holds |
| Moving groups resets spend | Moving between groups or policies does not reset consumption[^copilot-credits-manage] | Spend carries forward |
| Identity policies are authoritative | A policy for the agent or its environment takes precedence over one for the person using it[^ubb-cs-costs] | A resource policy overrides the user's gate |
| Power Platform controls still apply | A Microsoft 365 policy covering the environment or agent beats Power Platform admin center controls[^ubb-cs-costs] | Two consoles, one winner |
| Deleting a policy resets credits | Policies are limit-based and do not reserve or allocate credits[^copilot-credits-manage] | The history stays |

Author's inference: a spending policy gates access only where group membership is exclusive. AT-12.3's bypass leg tests it.

## 12.6 The Power Platform foundation, deadline first

On **2026-12-15** existing unmanaged developer environments are suspended; on 2027-01-15 they are deleted.[^pp-changes] Suspension is not a banner: their apps, flows, agents, Power Pages developer sites and data are not available.[^pp-changes] Holders of the Delegated Admin role or the Environment Admin security role cannot change the managed environments property,[^pp-me-enable] so neither a partner nor the owner can fix this. Converting keeps everything in place, at the premium licensing in the prerequisites;[^pp-routing] Microsoft's alternative is to move the solutions to a sandbox or other supported environment,[^pp-changes] keeping the work but not the environment, at a cost that is **(unclear)**. Routing prevents rather than rescues: it creates managed developer environments, outside this deprecation,[^pp-routing] and prevention matters because every user holds Environment Maker in the Default environment.[^pp-governance]

### P12.5 — Build the Power Platform foundation, deadline first

| Field | Value |
|---|---|
| Owner role (least privilege) | `Power Platform Administrator`, or `Dynamics 365 Administrator` for the Managed Environments property;[^pp-me-enable] routing and isolation each need a Power Platform admin role;[^pp-tenant-isolation][^pp-routing] data policies, `Environment Admin` |
| Day label | Day 0, and dated: step 1 must finish before 2026-12-15 wherever Day 0 falls, outranking every other order here, so the card spans days |
| Prerequisites | Premium licensing costed first |
| Status of features used | Managed Environments No label (Learn, 2026-06-24); groups and rules GA (Learn, 2025-07-28 and 2026-10-14) except those named `(preview)`;[^pp-env-group-rules] routing and isolation GA; Copilot Studio data policies for agents No label (Learn, 2026-10-01); unmanaged developer environments Deprecated (Learn, 2026-11-23) |
| Steps | 1. **Find and convert, before 2026-12-15:** **Manage** > **Environments**, filter Type = Developer and Managed = No; per environment, the ellipsis menu, then **Enable Managed Environments** > **Enable**. Dataverse is not required.[^pp-me-enable] Converting one already suspended is **(unclear)**. 2. **Create the groups, then publish their rules.** Groups take only managed environments,[^pp-env-groups] each belongs to one with no overlap or nesting, only published rules are enforced, and publishing locks the setting read-only inside the members.[^pp-env-groups] 3. **Add the converted environments by hand,** because routing governs only the environments it creates: **Manage** > **Environment groups**, the group, **Add environments**.[^pp-env-groups] One without Dataverse cannot be selected there,[^pp-env-groups] so it stays outside every group and keeps no rule. Published rules overwrite the environment's own values on join: sharing limits, maker welcome content, solution checker, usage insights, backup retention, generative AI settings.[^pp-env-groups] 4. **Turn on routing, which needs those groups:** **Manage** > **Tenant settings** > **Environment routing**; under **Turn on environment routing for** select the product portals, then **New rule**, a name, **Everyone** or security groups, the existing group,[^pp-routing] **Save**. Order rules with the arrow icons; the first match applies.[^pp-routing] A rule with no group to name cannot be saved, and makers keep landing in the default environment. 5. **Set the data-policy baseline, default group included.** Connectors introduced after 2019 are likely to land in the default `Non-business` group[^cs-data-policies] that many organizations block wholesale — and with no channel configured or allowed, agents cannot be published:[^cs-data-policies] a silent kill switch. Blocking a connector also blocks tools in connected MCP servers that depend on it,[^cs-data-policies] reaching Chapter 25's tool surface. Allow 24 hours at worst, usually within an hour;[^pp-dlp] the maker-side error is real time.[^cs-data-policies] Neither tenant nor environment policies reach the auto-created `Microsoft 365` environment.[^pp-recurring] 6. **Turn on tenant isolation:** **Security** > **Identity and access** > **Tenant isolation**, **Restrict cross-tenant connections** on, then **Add exceptions**. The documented way to enable it without blocking anything is a rule with tenant ID `*` and both directions allowed,[^pp-tenant-isolation] narrowed later; allow about an hour for assessment against active apps and flows.[^pp-tenant-isolation] It reaches only connectors authenticating with Microsoft Entra ID, and Microsoft describes its effect on canvas apps and Power Automate flows — nothing about agent runtimes, and nothing outside Power Platform.[^pp-tenant-isolation] 7. **Name the second deadline.** From February 2027 a license is strictly required to open an app in a managed environment;[^pp-me-licensing] apps are not removed, and access resumes once one is detected.[^pp-me-licensing] Size it with the `Users requiring licenses in managed environments` licensing report.[^pp-me-licensing] Whether it reaches users running agents or flows is **(unclear)**, held in the [deadline register](/guides/agent-365/deadline-register) |
| Rollback | Isolation, routing and data policies are reversible. Group membership only partly: a removed environment keeps the group's last applied configuration but is no longer locked.[^pp-env-groups] The conversion is reversible by PowerShell, `Set-AdminPowerAppEnvironmentGovernanceConfiguration` at `protectionLevel = "Basic"`, once no managed environments capability is in use[^pp-me-enable] — but that returns it to the deprecation's scope. Copying governance settings to a non-managed environment also enables it as managed[^pp-me-enable] |
| Evidence produced | Managed = Yes; published rules; routing rules in order; isolation exceptions; connector groups[^cs-data-policies] |
| Acceptance test | None of the three covers this foundation |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

## 12.7 Confirm the paths are live before discovery starts

Agents built on Microsoft Foundry, Microsoft Copilot Studio and Agent Builder send observability data to Agent 365 automatically, with no extra step by their developers.[^a365-data-residency] Custom and third-party developers must explicitly integrate with Agent 365 observability and allow activity data to be sent,[^a365-data-residency] so an absent third-party agent is expected, not a finding.

Three documented behaviors make the registry look wrong when it is not. Draft agents are visible from Copilot Studio only, and support for drafts from Agent Builder, Foundry and SharePoint is not currently available.[^a365-agent-management] One Copilot Studio agent can produce two rows with different publisher types, expected and by design,[^a365-registry] with admin actions differing by entry, so removing one does not remove the other.[^a365-registry] And filters do not change the **Total agents** count,[^a365-registry] so a filtered list disagreeing with the tile is working correctly.

## Acceptance tests

Three tests, none run. Results: Pass, Fail, Gap recorded, Invalid run, Not run. Method in [Chapter 5](/guides/agent-365/acceptance-test-method).

### AT-12.1 — The automatic registration paths are live

A readiness test, not a containment test: it shows the automatic paths carry data, and proves nothing about stopping one.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A harmless Copilot Studio agent, published in a pilot environment, on a resource reading `a365Status` = `Enabled` | None; the automatic path is the test | A registry row with a publisher type; the draft visible | **Agents** > **Overview**, then the registry | A Foundry prompt agent on a resource with the flag `false` and `a365Status` = `Disabled`: expect no activity data from it | Delete the agent; Copilot Studio deletes its Agent ID too.[^cs-agent-id] Clear each registry entry separately: actions differ per entry and removing one leaves the other.[^a365-registry] Data gone after 30 days |

*Lab status: Not yet run.* Confirm an E7 or Agent 365 license,[^a365-registry] accepted terms and no filter first: publishing in Copilot Studio alone might not make the agent visible in the admin center.[^a365-registry] An empty result is never a pass. `NotLicensed` on the negative resource is an **Invalid run**, since the license gate would explain the silence. Microsoft documents the flag as controlling activity data, not registration, so a registry row that still appears is an open question, not a Fail.

### AT-12.2 — The Agent 365 Tools service principal exists

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| After the setup script and `a365 develop add-mcp-servers`, `a365 develop list-configured` lists the MCP servers | Before the setup script, or in a second tenant, run `a365 setup permissions mcp` | **Undocumented — the test records it.** Message, exit code, correlation identifier | CLI output; Entra enterprise applications, by name | `a365 develop list-configured` first: an empty list is an unconfigured server, not a missing principal | Run the setup script; no removal is documented, so this leg does not repeat |

*Lab status: Not yet run.* Microsoft states no refusal shape; the page only says to make sure the required service principal is created for tooling.[^a365-tooling] Run the control leg first, since no removal is documented. Two confounders make a refusal unattributable: the command needs a Global Administrator, and `a365.config.json` must carry `deploymentProjectPath` pointing at the folder holding the updated `ToolingManifest.json`.[^a365-tooling] A refusal missing either is an **Invalid run**. P12.3's CLI pin applies here too.

### AT-12.3 — `Auto-apply new services` is off where a policy is a gate

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A pilot user in a group-scoped policy uses one enabled service | Turn `Auto-apply new services` off; record the service list, dated | List unchanged when Microsoft adds a service; a policy left on changes | **Copilot** > **Cost Management** > **Configuration**, the policy fly-out, for the service list and the toggle; **Consumption**, `Policies` view, for usage | Put the user in a *second, distinct* security group and assign that group to a more generous policy for the same service | Toggle back on; remove the user from the second group |

*Lab status: Not yet run.* **In GCC: Not run.** No lab can make Microsoft publish a service on demand, so compare two dated policies after each refresh — **Overview** every 4 hours, **Consumption** every 2 hours.[^ubb-monitor] Expect the generous policy to win the bypass leg: **Gap recorded**, not Fail. Two non-disabled policies naming the same group and service are refused with `409 groupServiceConflict` on an API that is `/beta` and unsupported for production,[^ubb-api] which is why the leg needs a second group; that code stays the detector for accidental overlap. No usage row after the refresh interval is an **Invalid run**, not a pass. Two readings mislead in opposite directions: `503 sourceUnavailable` is a source failure, not zero consumption,[^ubb-api] and where the subscription behind the billing method holds Agent P3 credits, the admin center displays only Copilot Credit P3 credits while the system consumes Agent P3 first.[^ubb-setup]

## Propagation windows

A test run before the window closes proves nothing, so each window is printed beside its own step as well as here.

**T12.3 — documented propagation windows.**

| Change | Window | Page and ms_date |
|---|---|---|
| Frontier features and agents reach users | 3 hours | Frontier program, 2026-11-16[^m365-frontier-start] |
| Frontier agents appear in the store | Up to 3 hours | Frontier program, 2026-11-16[^m365-frontier-start] |
| A Frontier access-control change | Up to 1 hour | Agent 365 Frontier, 2026-11-30[^a365-frontier] |
| A pinned agent reaches end users | Up to 6 hours | Agent registry, 2026-12-10[^a365-registry] |
| The access-request setting | Up to 24 hours | Access requests, 2026-11-12[^ubb-reqaccess] |
| An environment linked to a resource policy | Up to 12 minutes | Copilot Studio costs, 2026-10-30[^ubb-cs-costs] |
| Cost Management evidence | **Overview** 4 hours, **Consumption** 2 hours | Monitor spending, 2026-11-17[^ubb-monitor] |
| Power Platform data policy, full enforcement | 24 hours at worst, usually within an hour | Data policies, 2026-10-14[^pp-dlp] |
| Copilot Studio maker-side data policy | Real time | Data policies for agents, 2026-10-01[^cs-data-policies] |
| Tenant isolation assessed against active apps and flows | About 1 hour | Cross-tenant restrictions, 2025-04-23[^pp-tenant-isolation] |

Agent risk latency is **(unclear)**: the 2026-12-10 reading describes Dynamic agent risk (Preview) as combining correlated signals with exposure and blast radius,[^a365-registry] but states no window.

## Rollback and blast radius

Undo in reverse: Power Platform, billing, principals and settings, Frontier. Three steps cannot be undone, which is why the review in 12.1 is a step and not a suggestion.

| Step | Reversible | Who feels it |
|---|---|---|
| Foundry opt-out | Yes, per resource; running sessions finish first | Developers on that resource |
| Agent 365 terms acceptance | **No documented rollback**; stored data not addressed | The whole tenant |
| Defender connector | Yes; **Enable** off also stops collection | SecOps |
| Tenant Frontier opt-in | Yes; up to three hours | Pilot users |
| Agent 365 Frontier enrollment | **No documented rollback**; turn the agent off | The tenant |
| Tenant agent settings | Yes, except `Apply template` | Agent users and makers |
| Agent 365 Tools and Work IQ principals | **No documented removal** | Tooling and Work IQ consumers |
| Copilot Studio blueprint | Disabling is an outage, not a rollback | Every Copilot Studio agent |
| Spending policies | Yes; deletion drops the limit, not the spend | Users in the policy's groups |
| Managed Environments conversion | Yes, by PowerShell at `protectionLevel = "Basic"`; unmanaged again, and back in the deprecation's scope | Makers and their users |
| Environment group membership | Partial: removal releases the lock, not the settings | Local environment admins |
| Routing, isolation, data policies | Yes; an hour, or 24 for data policy | Makers |

## What this chapter does not cover

- **The SDK override on a Foundry opt-out** (proposed **B38**): code review and the Azure Policy route named on that page, unread here.
- **Spending-policy precedence as an authorization control** (proposed **B39**): neither [Chapter 19](/guides/agent-365/permissions-consent-access-packages) on permissions and consent nor [Chapter 21](/guides/agent-365/conditional-access-kill-switches) on token-time policy reaches spending limits, so T12.2 is all the book documents.
- **The `Microsoft 365` recurring-prompts environment** (proposed **B40**), outside tenant and environment data policies; **AI Builder credits** (proposed **B41**), unreached by resource-based policies created in the Microsoft 365 admin center;[^ubb-cs-costs] **the Azure DevOps tenant-isolation bypass** (proposed **B42**), a documented known issue; and **asymmetric group removal** (proposed **B43**), in the rollback table.
- **GCC.** Section 12.5 is unavailable; GCC High and DoD stay open as **Q20**.
- **Five questions proposed here:** the refusal shape for a missing Agent 365 Tools principal (**Q47**); registry risk latency (**Q52**); whether an environment suspended after 2026-12-15 can still be converted (**Q53**); whether February 2027 licensing reaches users running agents or flows (**Q54**, in the [deadline register](/guides/agent-365/deadline-register)); and where Work IQ billing is configured (**Q55**) — the enablement page (2026-06-16) puts the plan in Copilot Studio,[^workiq-enable] the billing overview (2026-12-10) lists the Work IQ API among services governed from the Microsoft 365 admin center.[^copilot-credits-billing] This guide follows the newer page.
- **Open elsewhere.** Whether Foundry data collection needs an Agent 365 license is **Q28**, both dated statements printed in 12.1; whether Frontier needs E7 or a Copilot license is **Q38**.
- **Foundry network egress** is [Chapter 13](/guides/agent-365/device-network-azure-foundations); **agent identity design** is [Chapter 18](/guides/agent-365/entra-agent-id-design).

## How this chapter was made

Researched and drafted with AI assistance from 38 Microsoft pages re-fetched and read on 2026-12-10, seven of which had moved since the 2026-12-03 reading. Every product statement was checked against the dated page cited and recorded in a claims ledger of 142 verified quotations; nothing here was run in the book's lab. The author reviews and approves each chapter before release.

## Sources
[^a365-overview]: Microsoft Learn, "Overview of Microsoft Agent 365" (last updated 2026-12-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/overview>
[^a365-agent-management]: Microsoft Learn, "Agent management in Microsoft 365 admin center" (last updated 2026-12-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview>
[^a365-settings]: Microsoft Learn, "Agent settings in Microsoft 365 admin center" (last updated 2026-09-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings>
[^a365-registry]: Microsoft Learn, "Manage agent registry in Microsoft 365 admin center" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview>
[^a365-frontier]: Microsoft Learn, "Preview Microsoft Agent 365 features through the Frontier program" (last updated 2026-11-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/frontier>
[^a365-data-residency]: Microsoft Learn, "Data handling, data residency, and compliance in Agent 365 observability" (last updated 2026-10-20; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance>
[^a365-tooling]: Microsoft Learn, "Add and manage tools" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/tooling>
[^a365-sd]: Microsoft Learn, "Microsoft Agent 365" (last updated 2026-11-18; accessed 2026-12-10). <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>
[^m365-frontier-start]: Microsoft Learn, "Get started with the Microsoft Frontier Program" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier>
[^defender-ai-get-started]: Microsoft Learn, "Enable security for AI agents using Microsoft Defender" (last updated 2026-10-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai>
[^foundry-a365-data]: Microsoft Learn, "Configure Agent 365 data collection for Microsoft Foundry" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection>
[^workiq-enable]: Microsoft Learn, "Enable your tenant for Work IQ" (last updated 2026-06-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/enable-work-iq>
[^cs-agent-id]: Microsoft Learn, "Microsoft Entra Agent IDs for Copilot Studio agents" (last updated 2026-08-21; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities>
[^copilot-credits-billing]: Microsoft Learn, "Understand usage-based billing and cost management for Copilot Credits" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits>
[^ubb-setup]: Microsoft Learn, "Set up usage-based billing for Copilot Credits" (last updated 2026-10-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-copilot-credits-setup>
[^copilot-credits-manage]: Microsoft Learn, "Managing AI experiences enabled by usage-based billing" (last updated 2026-10-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-credits>
[^ubb-cs-costs]: Microsoft Learn, "Manage Copilot Studio costs in the Microsoft 365 admin center" (last updated 2026-10-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-studio-costs>
[^ubb-monitor]: Microsoft Learn, "Monitor Copilot Credit spending" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-copilot-credits-monitor-spending>
[^ubb-reqaccess]: Microsoft Learn, "Access requests to usage-based billing experiences" (last updated 2026-11-12; accessed 2026-12-10). <https://learn.microsoft.com/en-us/copilot/implement/request-access-usage-based-billing-experiences>
[^ubb-discovery]: Microsoft Learn, "Discovery setting for AI experiences enabled by usage-based billing" (last updated 2026-06-15; accessed 2026-12-10). <https://learn.microsoft.com/en-us/copilot/implement/discovery-setting-ai-experiences>
[^ubb-api]: Microsoft Learn, "Microsoft 365 Copilot Cost Management API overview" (last updated 2026-12-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/cost-management/overview>
[^pp-changes]: Microsoft Learn, "Important changes (deprecations) coming in Power Platform" (last updated 2026-11-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/important-changes-coming>
[^pp-me-enable]: Microsoft Learn, "Enable managed environments" (last updated 2026-06-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-enable>
[^pp-me-licensing]: Microsoft Learn, "Licensing requirements for managed environments" (last updated 2026-08-31; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-licensing>
[^pp-env-groups]: Microsoft Learn, "Environment groups" (last updated 2025-07-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/environment-groups>
[^pp-env-group-rules]: Microsoft Learn, "Rules for environment groups" (last updated 2026-10-14; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/environment-groups-rules>
[^pp-routing]: Microsoft Learn, "Environment routing" (last updated 2026-10-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/default-environment-routing?tabs=new>
[^pp-tenant-isolation]: Microsoft Learn, "Cross-tenant inbound and outbound restrictions" (last updated 2025-04-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/cross-tenant-restrictions>
[^pp-dlp]: Microsoft Learn, "Data policies" (last updated 2026-10-14; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention>
[^cs-data-policies]: Microsoft Learn, "Configure data policies for agents" (last updated 2026-10-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention>
[^pp-governance]: Microsoft Learn, "Security and governance considerations in Power Platform" (last updated 2026-04-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/governance-considerations>
[^pp-recurring]: Microsoft Learn, "Microsoft 365 environment for recurring Copilot prompts" (last updated 2025-09-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/recurring-copilot-prompts>
