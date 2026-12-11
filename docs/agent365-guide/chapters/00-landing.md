---
title: "Deploying and Governing Enterprise AI Agents with Microsoft Agent 365"
subtitle: "A practitioner's implementation guide across Entra, Defender, Purview, Intune, Sentinel, Foundry and Copilot Studio"
slug: "agent-365"
part: "Front matter"
chapter: "landing"
order: 0
summary: "Draft v0.9 of a practitioner's guide to deploying and governing AI agents with Microsoft Agent 365: findings, reading paths and contents."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses: ["Microsoft Agent 365 or Microsoft 365 E7", "Microsoft Entra ID P1 or P2", "Azure subscription (billed separately)"]
  roles: ["AI Administrator", "Security Administrator", "Global Administrator (only where Microsoft requires it)"]
control_objectives: ["CO1", "CO2", "CO3", "CO4", "CO5", "CO6", "CO7", "CO8", "CO9", "CO10"]
release_blockers:
  - "D1: cover title and subtitle decided and checked against Microsoft's publication guidelines"
  - "D2: license decided for text (proposed CC BY-NC-ND 4.0) and code (proposed MIT)"
  - "D3: Zenodo DOI reserved and added to How to cite"
  - "D6: written employer approval for the guide"
  - "Errata route chosen and added to Report an error"
  - "Wave 0 gate for the 2026-12-23 runbook (Section 26.2) passed on the publishing day, or a dated notice published instead"
  - "Trademark notice: other Microsoft marks confirmed and listed alphabetically"
  - "Independence disclaimer displayed prominently, as Microsoft's publication guidelines require (for example under the title in the site template, or in the lead), not only near the end of this page"
  - "Author's name shown more prominently than any Microsoft mark on the landing page, PDF cover and title page, as Microsoft's publication guidelines require"
  - "Word target for this page decided (spec 1,400 versus checker 1,600 body words), then the round 4 findings deferred for length (A5, B5, B6) applied or closed"
features:
  - name: "Microsoft Agent 365"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/overview"
    source_date: 2026-12-03
  - name: "Govern tools with Microsoft Agent 365 and Azure API Management"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
  - name: "Microsoft Entra Agent ID"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
  - name: "Agent identity blueprint instance modes (single-instance and multi-instance)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint"
    source_date: 2026-11-06
  - name: "AgentsInfo table in Defender advanced hunting"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
  - name: "Agent 365 observability attributes (gen_ai.agent.id)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-attribute-reference"
    source_date: 2026-11-10
  - name: "Total agent count in Microsoft Agent 365 (Agent Builder and SharePoint agents counted without an Agent ID)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count"
    source_date: 2026-11-18
  - name: "Bring your own (BYO) MCP server through the Agent 365 Tooling Gateway"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
  - name: "ISOC in Microsoft Defender"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
  - name: "ISOC 90-day included retention"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention"
    source_date: 2026-11-24
  - name: "Microsoft Entra audit and sign-in log retention"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention"
    source_date: 2026-01-06
  - name: "Agent 365 activities in the Microsoft Purview audit log (AIInvokeAgent, AIExecuteTool)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/audit-log-activities"
    source_date: 2026-11-03
  - name: "Agent activity sync to Azure Monitor"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
  - name: "Security for AI agents in Microsoft Defender"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
  - name: "Threat detection for Microsoft Agent 365 agents in Microsoft Defender"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
  - name: "Dynamic agent risk"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment"
    source_date: 2026-12-10
  - name: "Agent 365 data collection for Microsoft Foundry"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection"
    source_date: 2026-12-10
  - name: "Defender real-time protection for Agent 365 Tooling Servers"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Defender real-time protection for Foundry and Copilot Studio agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Legacy Copilot Studio onboarding for Defender real-time protection (retires 2026-12-23)"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "AI Gateway tier (AIGateway SKU) in Azure API Management"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
  - name: "Govern tools with Microsoft Agent 365 and AI Gateway (Microsoft.ApiManagement/aigateways)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365"
    source_date: 2026-09-24
  - name: "Agent 365 Frontier program"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
sources:
  - key: "a365-overview"
    title: "Overview of Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/overview"
    source_date: 2026-12-03
    accessed: 2026-12-10
  - key: "apim-agent365"
    title: "Govern tools with Microsoft Agent 365 and Azure API Management (preview)"
    url: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
    accessed: 2026-12-03
  - key: "entra-agentid-whats-new"
    title: "What's new in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
    accessed: 2026-12-10
  - key: "entra-agent-blueprint"
    title: "Agent identity blueprints in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "entra-sidecar-fleet"
    title: "Provision agent identities for a fleet with the Auth SDK sidecar"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-provision-agent-identities"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "defender-whats-new"
    title: "What's new in Microsoft Defender XDR"
    url: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "defender-agentsinfo"
    title: "AgentsInfo"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table"
    source_date: 2026-06-03
    accessed: 2026-12-03
  - key: "a365-otel-attributes"
    title: "Agent 365 observability attribute reference"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-attribute-reference"
    source_date: 2026-11-10
    accessed: 2026-12-03
  - key: "a365-total-agents"
    title: "Understand the total agent count in Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "a365-byo-mcp"
    title: "Bring your own (BYO) MCP server"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "a365-data-residency"
    title: "Data handling, data residency, and compliance in Agent 365 observability"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
    accessed: 2026-12-03
  - key: "xdr-isoc-retention"
    title: "Data ingestion, retention, and billing for ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention"
    source_date: 2026-11-24
    accessed: 2026-12-03
  - key: "entra-log-retention"
    title: "Microsoft Entra data retention"
    url: "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention"
    source_date: 2026-01-06
    accessed: 2026-12-03
  - key: "a365-activity-sync"
    title: "Agent activity sync to Azure Monitor overview (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
    accessed: 2026-12-03
  - key: "pv-audit-activities"
    title: "Audit log activities"
    url: "https://learn.microsoft.com/en-us/purview/audit-log-activities"
    source_date: 2026-11-03
    accessed: 2026-12-03
  - key: "defender-ai-get-started"
    title: "Enable security for AI agents using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
    accessed: 2026-12-03
  - key: "xdr-agent-detect"
    title: "Detect and investigate threats to AI agents using Microsoft Defender (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
    accessed: 2026-12-03
  - key: "def-posture"
    title: "Understand AI agent risk in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "foundry-a365-data"
    title: "Configure Agent 365 data collection for Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "defender-rtp"
    title: "Protect AI agents in real time using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
    accessed: 2026-12-03
  - key: "a365-sd"
    title: "Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "defender-transition"
    title: "Transition Microsoft Copilot Studio and Microsoft Foundry agent security capabilities to Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365"
    source_date: 2026-06-02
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
  - key: "a365-frontier"
    title: "Preview Microsoft Agent 365 features through the Frontier program"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
    accessed: 2026-12-03
  - key: "cc-by-nc-nd-deed"
    title: "Attribution-NonCommercial-NoDerivatives 4.0 International (deed)"
    url: "https://creativecommons.org/licenses/by-nc-nd/4.0/"
    source_date: null
    accessed: 2026-12-03
  - key: "ms-trademark-publications"
    title: "Publications, seminars, and conferences guidelines"
    url: "https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/publications.aspx"
    source_date: null
    accessed: 2026-12-03
  - key: "ms-trademark-guidelines"
    title: "Microsoft Trademark and Brand Guidelines"
    url: "https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks"
    source_date: null
    accessed: 2026-12-03
---

This guide shows architects and engineers how to deploy Microsoft Agent 365 (GA for the Commercial segment; Learn, 2026-12-03) in ten phases and prove their agent controls hold.[^a365-overview]

**Evidence status.** Microsoft documents every product statement on the dated page cited, unless marked [community] or *Author's inference*. The method, procedures and tests are the author's proposals, none yet run in the book's lab.

## In short

- **No single enforcement point.** Entra controls agent access, Purview guards data and Defender blocks unsafe activity;[^a365-overview] API Management, through its Agent 365 integration (Preview; Learn, 2026-09-24), enforces Agent 365's access decisions on Model Context Protocol (MCP) traffic routed through it.[^apim-agent365]
- **One ID may join the stores.** In Microsoft Entra Agent ID (GA; Learn, 2026-12-06), fleet identities from multi-instance blueprints (Preview; Learn, 2026-11-06) each use one value as object ID and `appId`.[^entra-agentid-whats-new][^entra-agent-blueprint][^entra-sidecar-fleet] Defender's `AgentsInfo` (Preview; Learn, 2026-11-16) holds the object ID (`EntraAgentId`);[^defender-whats-new][^defender-agentsinfo] Agent 365 telemetry (No label; Learn, 2026-11-10) puts the `appId` in `CloudAppEvents` as `RawEventData.TargetAgentId` on `invoke_agent` records (`AgentId` is the caller).[^a365-otel-attributes] Author's inference: `EntraAgentId` and `TargetAgentId` match for fleet identities; test one agent per build surface, ignoring case. Single-instance agents share their blueprint's `appId`;[^entra-agent-blueprint] Agent Builder and SharePoint agents (No label; Learn, 2026-11-18) have no Agent ID.[^a365-total-agents] Microsoft links `AgentsInfo` to Agent 365 activity through `ObservabilityId`.[^defender-agentsinfo]
- **A gateway block covers only routed calls.** Agent 365 does not route agents to API Management automatically; Microsoft advises making the gateway the MCP server's only permitted caller or using network controls.[^apim-agent365] Blocking a bring-your-own MCP server (Preview; Learn, 2026-11-05) at the Agent 365 Tooling Gateway stops only calls that supported clients route there; such servers need a public endpoint.[^a365-byo-mcp]
- **Several agent evidence stores keep 30 days.** Agent 365 deletes observability data after 30 days;[^a365-data-residency] Defender's `AgentsInfo`[^xdr-isoc-retention] and Entra ID P1 or P2 audit and sign-in logs (No label; Learn, 2026-01-06) keep 30 days unless extended or exported in advance.[^entra-log-retention] Agent activity sync to Azure Monitor (Preview; Learn, 2026-11-17) follows your Log Analytics retention.[^a365-activity-sync] From 2026-11-15, Defender Suite, Microsoft 365 E5 or E7 tenants keep `CloudAppEvents` up to 90 days (No label; Learn, 2026-11-24) with Defender's Integrated Security Operations Center (Preview; Learn, 2026-11-16).[^xdr-isoc-retention][^defender-whats-new] How long Purview audit (No label; Learn, 2026-11-03) keeps agent operations such as `AIInvokeAgent` is (unclear).[^pv-audit-activities]
- **Decide, collect, then block (the book's order).** Onboarding to Agent 365 turns on Defender's security for AI agents (No label; Learn, 2026-10-30), with threat detection (Preview; Learn, 2026-08-07) and Dynamic agent risk (Preview; Learn, 2026-12-10).[^defender-ai-get-started][^xdr-agent-detect][^def-posture] After licensing and tenant consent, each Foundry resource sends Agent 365 data until opted out; hosted agents with their own Agent 365 SDK setup keep sending (No label; Learn, 2026-12-10).[^foundry-a365-data] Defender real-time protection rules (GA for Agent 365 Tooling Servers, Preview for Foundry and Copilot Studio agents; Learn, 2026-07-01): only an enabled custom rule blocks; the **Default** rule audits.[^defender-rtp]

## Who this guide is for

Primary readers: security, identity and platform architects. Secondary: SOC, compliance, endpoint, FinOps and audit teams.

| Reader | Reading path |
|---|---|
| Decision maker | Chapters 1, 2, 4, 7, 9 and 48 |
| Architect | Part I, each part's exit check, your area's chapters |
| Deployer by phase (default) | Parts II-XI in order |
| Deployer by agent type | Your agent type's Part XII chapter |
| Deployer by role | Entra and network: Chapters 10, 18-21, 29, 43; SOC: 11, 36-41; compliance: 8, 32-35; endpoint: 13, 16, 30-31; platform: 15, 20, 23-28, 36; AI center of excellence: 9, 14, 22, 42, 44, 47 |
| Auditor or researcher | Chapters 2-6 and 48; Appendices E, G, H and J |
| Core path (no Frontier) | All but Chapter 22 and sections tagged [Frontier] |

## This edition and what comes next

Version 0.9 holds seven draft pages (this one and six linked in Contents), last verified 2026-12-03 or 2026-12-04. Monthly waves to v1.0 (March 2027) are planned, not promised.

[Section 26.2](/guides/agent-365/copilot-studio-protection-retirement) is urgent: legacy Copilot Studio onboarding for Defender real-time protection (Deprecated; Learn, 2026-07-01) retires 2026-12-23 without migrating its blocking settings, so, outside the Government Community Cloud, disable it, then re-create and enable blocking rules before then.[^defender-rtp][^a365-sd] An older page (2026-06-02) says Copilot Studio real-time protection through Defender for Cloud Apps needs no action.[^defender-transition] Author's inference: that is the retiring onboarding, so the book follows the later page (test in Section 26.2).

API Management's AI Gateway tier (Deprecated; Learn, 2026-10-06), its only tier that blocks single tools, works until 2027-01-15 ([Section 46.2](/guides/agent-365/deadline-register)).[^apim-agent365][^aigw-migrate] Its `Microsoft.ApiManagement/aigateways` successor also blocks single tools (Preview; Learn, 2026-09-24).[^aigw-migrate][^aigw-agent365]

## Status and evidence labels

Features carry their status and source page's last-updated date at first mention.

| Label | Meaning |
|---|---|
| GA | Generally available |
| Preview | Public preview; private where stated |
| Frontier preview | Microsoft's early-access program: no specific SLA, not for product evaluations; support can end anytime[^a365-frontier] |
| Deprecated | Microsoft deprecated it or announced an end; dates where given |
| Retired | Removed |
| Unclear | Sources disagree or say nothing |
| No label | Cited page has no status banner; unconfirmed |
| Announced | Not on Learn by the date given |

Headings on preview features carry [Preview] or [Frontier]. Evidence badges read *Documented by Microsoft*, *Community-reported* or *Not lab-testable here*. Lab-result badges await the planned lab program's dated records.

## Contents

| No. | Title |
|---|---|
| | **Part I. Foundations: architecture, threats and method** |
| 1 | [What Agent 365 is in December 2026](/guides/agent-365/what-agent-365-is) |
| 2 | The correlation model: planes, layers and enforcement points (planned) |
| 3 | The join spine: following one agent across every store (planned) |
| 4 | Agent threat model and gap register (planned) |
| 5 | [Control objectives and the acceptance-test method](/guides/agent-365/acceptance-test-method) |
| 6 | Building the lab (planned) |
| | **Part II. Phase 1: Assess and plan** (planned) |
| 7 | Licensing and entitlement design |
| 8 | Decisions before anyone accepts the terms |
| 9 | Operating model: roles, RACI, cadence and rollout rings |
| | **Part III. Phase 2: Foundation** (planned) |
| 10 | Admin roles, privileged access and creation controls |
| 11 | Evidence before change: logging, audit and retention |
| 12 | Tenant enablement, billing and Power Platform foundation |
| 13 | Device, network and Azure foundations |
| | **Part IV. Phase 3: Discover** (planned) |
| 14 | The registry, Overview and Agent Map |
| 15 | Registration paths: built-in, pro-code and connected platforms |
| 16 | Local agents, shadow AI and MCP discovery |
| 17 | Reconciling inventories and posture views |
| | **Part V. Phase 4: Identify and authorize** (planned) |
| 18 | Entra Agent ID design by build surface |
| 19 | Permissions, consent and access packages |
| 20 | Pro-code agents with the Agent 365 CLI and SDK |
| 21 | Conditional Access, ID Protection and kill switches |
| 22 | Agent users, AI teammates and Microsoft's agentic experiences |
| | **Part VI. Phase 5: Constrain tools and the agent runtime** |
| 23 | Tool inventory and approval at design time (planned) |
| 24 | Tool gateways: Agent 365 Tooling Gateway, API Management and Azure AI Gateway (planned) |
| 25 | [Bypass-resistant MCP servers and the two-door acceptance test](/guides/agent-365/two-door-mcp-test) |
| 26 | Runtime protection inside the agent harness (planned), except [Section 26.2. Deadline runbook](/guides/agent-365/copilot-studio-protection-retirement) |
| 27 | Copilot Studio and Power Platform guardrails (planned) |
| 28 | Foundry platform guardrails (planned) |
| | **Part VII. Phase 6: Contain execution: network, endpoints and Cloud PCs** (planned) |
| 29 | Global Secure Access for agents and MCP traffic |
| 30 | Local agents on managed devices: Intune and Defender for Endpoint |
| 31 | Windows 365 for Agents and computer use |
| | **Part VIII. Phase 7: Protect data and keep records** (planned) |
| 32 | Oversharing and access readiness |
| 33 | Purview for agents: DSPM for AI, DLP, labels and Insider Risk |
| 34 | Audit, retention and eDiscovery for agent activity |
| 35 | Data residency, sovereignty, privacy and subject rights |
| | **Part IX. Phase 8: Detect and respond** (planned) |
| 36 | Agent telemetry: OpenTelemetry, `AgentsInfo` and the cross-store join |
| 37 | Defender for agents: alerts, posture and attack paths |
| 38 | Microsoft Sentinel for agents: data, analytics and hunts |
| 39 | Security Copilot and SOC agents |
| 40 | Incident response playbooks for agents |
| 41 | Containment drills and game days |
| | **Part X. Phase 9: Operate** |
| 42 | Agent lifecycle: request, approve, publish, update, retire (planned) |
| 43 | Access reviews and recertification (planned) |
| 44 | Cost, billing and capacity (planned) |
| 45 | Multi-tenant, sovereign and government clouds (planned) |
| 46 | Change management, deadlines and the regression suite (planned), except [Section 46.2. Deadline register](/guides/agent-365/deadline-register) |
| 46A | Resilience, recovery and decommissioning (planned) |
| | **Part XI. Phase 10: Measure value and assure** (planned) |
| 47 | Measuring value and adoption |
| 48 | Assurance, frameworks and red teaming |
| | **Part XII. Reference deployments** (planned) |
| 49 | Microsoft 365 Copilot and Agent Builder agents |
| 50 | Copilot Studio agents |
| 51 | Foundry agents |
| 52 | SDK agents and AI teammates |
| 53 | Connected third-party platforms |
| 54 | Local agents and shadow AI |
| | **Appendices** (planned, except B) |
| A | Roles, permissions and consent reference |
| B | [License and status matrix](/guides/agent-365/status) (first cut) |
| C | Query and hunting library |
| D | CLI, PowerShell and API reference |
| E | Framework crosswalk and assurance pack |
| F | Glossary and identifier map |
| G | Status, date and verification register |
| H | Acceptance test catalog |
| I | Lab build sheet |
| J | Gap register |
| K | Open questions |
| L | Change log and errata |

## How to cite

Until a Zenodo DOI is assigned, cite the author, guide and page titles, version 0.9 (2026), URL (`https://jatinmadan.com/guides/agent-365/<page-slug>`) and access date.

## License

Proposed (decision pending): CC BY-NC-ND 4.0 for text and figures,[^cc-by-nc-nd-deed] MIT for code; neither covers Microsoft text, screenshots, icons, logos or trademarks.

## Independence and trademarks

*Deploying and Governing Enterprise AI Agents with Microsoft Agent 365* is an independent publication and is neither affiliated with, nor authorized, sponsored, or approved by, Microsoft Corporation.[^ms-trademark-publications]

Microsoft, [marks to confirm] are trademarks of the Microsoft group of companies. All other trademarks are the property of their respective owners.[^ms-trademark-guidelines][^ms-trademark-publications]

## Report an error

The author will set the error-report route before release.

## How this guide was made

Researched and drafted with AI assistance from the cited pages, read on 2026-12-03. Each product statement was checked against its cited page. The author reviews and approves every page before release.

## Sources

[^a365-overview]: Microsoft Learn, "Overview of Microsoft Agent 365" (last updated 2026-12-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/overview>

[^apim-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and Azure API Management (preview)" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/agent-365>

[^entra-agentid-whats-new]: Microsoft Learn, "What's new in Microsoft Entra Agent ID" (last updated 2026-12-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id>

[^entra-agent-blueprint]: Microsoft Learn, "Agent identity blueprints in Microsoft Entra Agent ID" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint>

[^entra-sidecar-fleet]: Microsoft Learn, "Provision agent identities for a fleet with the Auth SDK sidecar" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-provision-agent-identities>

[^defender-whats-new]: Microsoft Learn, "What's new in Microsoft Defender XDR" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/whats-new>

[^defender-agentsinfo]: Microsoft Learn, "AgentsInfo" (last updated 2026-06-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table>

[^a365-otel-attributes]: Microsoft Learn, "Agent 365 observability attribute reference" (last updated 2026-11-10; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-attribute-reference>

[^a365-total-agents]: Microsoft Learn, "Understand the total agent count in Microsoft Agent 365" (last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count>

[^a365-byo-mcp]: Microsoft Learn, "Bring your own (BYO) MCP server" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server>

[^a365-data-residency]: Microsoft Learn, "Data handling, data residency, and compliance in Agent 365 observability" (last updated 2026-10-20; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance>

[^xdr-isoc-retention]: Microsoft Learn, "Data ingestion, retention, and billing for ISOC in Microsoft Defender" (last updated 2026-11-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention>

[^entra-log-retention]: Microsoft Learn, "Microsoft Entra data retention" (last updated 2026-01-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention>

[^a365-activity-sync]: Microsoft Learn, "Agent activity sync to Azure Monitor overview (preview)" (last updated 2026-11-17; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor>

[^pv-audit-activities]: Microsoft Learn, "Audit log activities" (last updated 2026-11-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/audit-log-activities>

[^defender-ai-get-started]: Microsoft Learn, "Enable security for AI agents using Microsoft Defender" (last updated 2026-10-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai>

[^xdr-agent-detect]: Microsoft Learn, "Detect and investigate threats to AI agents using Microsoft Defender (Preview)" (last updated 2026-08-07; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection>

[^def-posture]: Microsoft Learn, "Understand AI agent risk in Microsoft Defender" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment>

[^foundry-a365-data]: Microsoft Learn, "Configure Agent 365 data collection for Microsoft Foundry" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection>

[^defender-rtp]: Microsoft Learn, "Protect AI agents in real time using Microsoft Defender" (last updated 2026-07-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection>

[^a365-sd]: Microsoft Learn, "Microsoft Agent 365" (service description; last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>

[^defender-transition]: Microsoft Learn, "Transition Microsoft Copilot Studio and Microsoft Foundry agent security capabilities to Microsoft Agent 365" (last updated 2026-06-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365>

[^aigw-migrate]: Microsoft Learn, "Migrate from the AI Gateway tier in API Management" (last updated 2026-10-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource>

[^aigw-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and AI Gateway" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365>

[^a365-frontier]: Microsoft Learn, "Preview Microsoft Agent 365 features through the Frontier program" (last updated 2026-11-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/frontier>

[^cc-by-nc-nd-deed]: Creative Commons, "Attribution-NonCommercial-NoDerivatives 4.0 International" deed (no last-updated date; accessed 2026-12-03). <https://creativecommons.org/licenses/by-nc-nd/4.0/>

[^ms-trademark-publications]: Microsoft, "Publications, seminars, and conferences guidelines" (no last-updated date; accessed 2026-12-03). <https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/publications.aspx>

[^ms-trademark-guidelines]: Microsoft, "Microsoft Trademark and Brand Guidelines" (no last-updated date; accessed 2026-12-03). <https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks>
