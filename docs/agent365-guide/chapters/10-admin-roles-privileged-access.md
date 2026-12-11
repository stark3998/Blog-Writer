---
title: "Admin roles, privileged access and creation controls"
slug: "admin-roles-privileged-access"
part: "Part III. Phase 1: Build the control plane"
chapter: "10"
order: 10
summary: "Least-privilege roles across seven portals, and closing uncontrolled agent creation and consent before the first agent is onboarded."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses:
    - "Microsoft Agent 365 or Microsoft 365 E7"
    - "Microsoft Entra Privileged Identity Management (licenses required; the PIM page links to the Entra ID Governance licensing page without naming a SKU)"
    - "At least one Microsoft E7 license for Agent 365 Frontier"
    - "An Azure subscription for Foundry, API Management and activity sync role assignments"
  roles:
    - "Privileged Role Administrator"
    - "Cloud Application Administrator"
    - "Agent ID Administrator"
    - "Agent ID Developer"
    - "Agent Registry Administrator"
    - "AI Administrator"
    - "AI Reader"
    - "Attribute Definition Administrator"
    - "Attribute Assignment Administrator"
    - "Attribute Log Reader"
    - "Attribute Log Administrator"
    - "Global Administrator"
control_objectives: ["CO2", "CO9"]
features:
  - name: "Agent ID Administrator"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference"
    source_date: 2026-11-03
  - name: "Agent ID Developer"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference"
    source_date: 2026-11-03
  - name: "Agent Registry Administrator"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference"
    source_date: 2026-11-03
  - name: "AI Administrator"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference"
    source_date: 2026-11-03
  - name: "AI Reader"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference"
    source_date: 2026-11-03
  - name: "Application Developer"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference"
    source_date: 2026-11-03
  - name: "Agent management roles and permissions in Microsoft 365 admin center"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms"
    source_date: 2026-05-08
  - name: "Users can create agent blueprints"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/delegate-app-roles"
    source_date: 2026-10-12
  - name: "Agent identity creation channels"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/agent-id-creation-channels"
    source_date: 2026-11-05
  - name: "Admin consent workflow"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-admin-consent-workflow"
    source_date: 2024-12-29
  - name: "User consent settings and the microsoft-user-default-low policy"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent"
    source_date: 2025-06-15
  - name: "Custom security attributes"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/fundamentals/custom-security-attributes-overview"
    source_date: 2024-10-28
  - name: "Custom security attributes as Conditional Access targeting keys for agent identities"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
  - name: "Microsoft Entra Privileged Identity Management"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure"
    source_date: 2026-11-17
  - name: "PIM eligible Azure resource roles for agents and agent identities"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure"
    source_date: 2026-11-17
  - name: "Emergency access accounts"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access"
    source_date: 2026-06-04
  - name: "Microsoft Defender unified RBAC"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/manage-rbac"
    source_date: 2026-11-26
  - name: "Foundry RBAC built-in roles"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry"
    source_date: 2026-12-06
  - name: "Foundry legacy exception for agents created before 2026-10-23 16:00 UTC"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
  - name: "Microsoft Agent 365 Frontier"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
  - name: "Microsoft Graph API for Agent Registry and Agent Details"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
  - name: "Agent activity sync to Azure Monitor"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
  - name: "A365 MCP Gateway Policy Operator"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
  - name: "Agent Registry convergence with Microsoft Agent 365"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence"
    source_date: 2026-04-05
  - name: "Tools gateway connection in the Microsoft 365 admin center"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
  - name: "Copilot Studio manual Entra Agent ID migration"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-migrate-api-entra-agent-identity"
    source_date: 2026-09-24
  - name: "Agent ID Administrator service principal takeover (reported fixed 2026-04-09)"
    status: "No label"
    evidence: "community"
    source: "https://www.silverfort.com/blog/agent-id-administrator-scope-overreach-service-principal-takeover-in-entra-id/"
    source_date: 2026-04-23
sources:
  - key: "a365-roles"
    title: "Agent management roles and permissions in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms"
    source_date: 2026-05-08
    accessed: 2026-12-10
  - key: "a365-registry"
    title: "Manage agent registry in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "a365-activity-sync"
    title: "Agent activity sync to Azure Monitor overview (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "a365-bulk"
    title: "Agent 365 bulk onboarding with PowerShell"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/bulk-agent-365-onboarding"
    source_date: 2026-09-24
    accessed: 2026-12-10
  - key: "a365-cli-onboard"
    title: "Onboard a single agent with the Agent 365 CLI"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-onboarding-cli"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "a365-frontier"
    title: "Preview Microsoft Agent 365 features through the Frontier program"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
    accessed: 2026-12-10
  - key: "a365-tools-gateway"
    title: "Manage Tools Gateway"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "entra-registry-convergence"
    title: "Agent Registry convergence with Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence"
    source_date: 2026-04-05
    accessed: 2026-12-10
  - key: "entra-agentid-faq"
    title: "Frequently asked questions about Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/faq"
    source_date: 2026-11-13
    accessed: 2026-12-10
  - key: "a365-builder-identity"
    title: "Agent identity integration for Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/builder/identity"
    source_date: 2026-05-19
    accessed: 2026-12-10
  - key: "apim-agent365"
    title: "Govern tools with Microsoft Agent 365 and Azure API Management (preview)"
    url: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
    accessed: 2026-12-10
  - key: "defender-rbac"
    title: "Microsoft Defender unified role-based access control (RBAC)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/manage-rbac"
    source_date: 2026-11-26
    accessed: 2026-12-10
  - key: "entra-roles"
    title: "Microsoft Entra built-in roles"
    url: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference"
    source_date: 2026-11-03
    accessed: 2026-12-10
  - key: "a365-creation-channels"
    title: "How are agent identities created?"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-id-creation-channels"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "entra-delegate-app-roles"
    title: "Delegate app registration permissions in Microsoft Entra ID"
    url: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/delegate-app-roles"
    source_date: 2026-10-12
    accessed: 2026-12-10
  - key: "entra-user-consent"
    title: "Configure how users consent to applications"
    url: "https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent"
    source_date: 2025-06-15
    accessed: 2026-12-10
  - key: "entra-grant-admin-consent"
    title: "Grant tenant-wide admin consent to an application"
    url: "https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent"
    source_date: 2025-03-25
    accessed: 2026-12-10
  - key: "entra-admin-consent-workflow"
    title: "Configure the admin consent workflow"
    url: "https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-admin-consent-workflow"
    source_date: 2024-12-29
    accessed: 2026-12-10
  - key: "csa-overview"
    title: "What are custom security attributes in Microsoft Entra ID?"
    url: "https://learn.microsoft.com/en-us/entra/fundamentals/custom-security-attributes-overview"
    source_date: 2024-10-28
    accessed: 2026-12-10
  - key: "entra-csa-add"
    title: "Add or deactivate custom security attribute definitions in Microsoft Entra ID"
    url: "https://learn.microsoft.com/en-us/entra/fundamentals/custom-security-attributes-add"
    source_date: 2025-05-30
    accessed: 2026-12-10
  - key: "entra-ca-agents"
    title: "Conditional Access for agents"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
    accessed: 2026-12-10
  - key: "entra-pim-configure"
    title: "What is Microsoft Entra Privileged Identity Management?"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "entra-emergency-access"
    title: "Manage emergency access accounts in Microsoft Entra ID"
    url: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access"
    source_date: 2026-06-04
    accessed: 2026-12-10
  - key: "entra-migrate-appreg"
    title: "Migrate custom app registrations to Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/migrate-custom-app-registrations-to-agent-id"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-migrate-cs"
    title: "Recreate Copilot Studio agents in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/migrate-copilot-studio-agents-to-agent-id"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "cs-migrate-api"
    title: "Migrate Copilot Studio agents to Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-migrate-api-entra-agent-identity"
    source_date: 2026-09-24
    accessed: 2026-12-10
  - key: "foundry-rbac"
    title: "Role-based access control for Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry"
    source_date: 2026-12-06
    accessed: 2026-12-10
  - key: "foundry-entra-admin"
    title: "Manage Microsoft Foundry agent availability as an administrator"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
    accessed: 2026-12-10
  - key: "foundry-obs-permissions"
    title: "Grant Agent 365 observability permissions"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/grant-agent-365-permissions"
    source_date: 2026-06-23
    accessed: 2026-12-10
  - key: "proofpoint-bluephishing"
    title: "BluePhishing: initial access via third-party agent blueprint consent"
    url: "https://www.proofpoint.com/us/blog/threat-insight/BluePhishing-Initial-Access-via-Third-Party-Agent-Blueprint-Consent"
    source_date: 2026-11-09
    accessed: 2026-12-10
  - key: "pv-audit-activities"
    title: "Audit log activities"
    url: "https://learn.microsoft.com/en-us/purview/audit-log-activities"
    source_date: 2026-11-03
    accessed: 2026-12-10
  - key: "silverfort-agentid"
    title: "Agent ID Administrator scope overreach: service principal takeover in Entra ID"
    url: "https://www.silverfort.com/blog/agent-id-administrator-scope-overreach-service-principal-takeover-in-entra-id/"
    source_date: 2026-04-23
    accessed: 2026-12-10
---

An unchanged tenant hands agent creation to everyone in it: any user can create an agent identity blueprint, create agent identities from it and manage the agents they create, and everyone can consent to apps and agents reaching company data on their behalf.[^entra-delegate-app-roles] Three tenant switches close most of that door, two have documented bypasses, and the roles that operate them span four role models.[^entra-roles][^foundry-rbac][^defender-rbac] This chapter closes those channels and names what the closing misses.

> **Evidence status:** every product statement here is documented by Microsoft on the dated page cited, unless marked [community]. The role design, the order between procedures, the attribute keys and the tests are the author's design. Nothing has been run in the book's lab; every procedure is one to run, and every card carries *Lab status: Not yet run*. Sources were read on 2026-12-10.

## What this chapter builds

- A **role assignment record**: the four privileged agent roles PIM-eligible rather than standing, and each privileged role left standing named with its reason (P10.1).
- **Two or more break-glass accounts**, excluded from blocking policies (P10.1b).
- **Two tenant switches set to No** and one chosen user-consent posture, plus an admin consent workflow with named reviewers (P10.2).
- **An attribute set and its definitions** for [Chapter 21](/guides/agent-365/conditional-access-kill-switches) (P10.3).
- **A legacy-object register** in four classes (P10.4).

## Prerequisites

| Prerequisite | Exact string or condition |
|---|---|
| Earlier chapters | Chapter 9 (planned); [Chapter 11](/guides/agent-365/evidence-logging-audit-retention) started, since P10.4 reads records that age out |
| Workload license | `Microsoft Agent 365` or `Microsoft 365 E7` |
| PIM license | Required; the page names no SKU. It lists agents and agent identities as preview assignees with E7, though not for Entra roles[^entra-pim-configure] |
| Frontier | Agent 365 Frontier (Frontier preview; Learn, 2026-11-30): one Microsoft E7 license, and only a global admin for the tenant can enable it, at **Agents** > **Overview** > **Try now** > **I agree**[^a365-frontier] |
| Roles | `Privileged Role Administrator`; `Cloud Application Administrator`; the attribute roles; `Global Administrator` under PIM |

## Order of operations

Microsoft documents the steps inside each procedure, not the order between them. The order below is this guide's.

**D10.1 Order of operations.**

```mermaid
flowchart TD
  A["P10.1b Break-glass accounts"] --> B["P10.1 Four agent roles to PIM-eligible"]
  B --> Z["Ready to onboard the first agent"]
  C["P10.2 Creation and consent switches"] --> Z
  D["P10.3 Attribute set and definitions"] --> Z
  E["P10.4 Legacy-object register"] --> Z
  D --> F["Chapter 21 Conditional Access policies"]
  Z --> G["Chapter 12 tenant enablement"]
```

- **P10.1b before P10.1**: P10.1 removes standing access, and a failed PIM configuration can lock everyone out.
- **P10.2 before onboarding**: while the defaults stand, any user can add a blueprint the register must explain.
- **P10.3 before Chapter 21**, since a policy targets an attribute only once it exists;[^entra-ca-agents] **P10.4 in parallel**, read-only.

**Reversibility.** The switches revert by setting them back, with one caveat in 10.4, and P10.1 by re-assigning the role as active. P10.3 only partly: a definition deactivates and cannot be deleted, and an attribute set can be neither renamed nor deleted.[^entra-csa-add] P10.1b is permanent.

## 10.1 The role map

Four role models: Entra built-in roles, Azure RBAC, Defender unified RBAC and Purview RBAC behind the Defender portal.[^defender-rbac] Nearly every page below carries no banner, so its roles are No label.

**T10.1a Microsoft 365 admin center capability matrix**, Microsoft's own column headings.[^a365-roles]

| Role | View insights and organization data | View agent registry information | Install, modify, approve, and manage agent configurations |
|---|---|---|---|
| `Global Administrator`, `AI Administrator` | Yes | Yes | Yes |
| `Global Reader`, `AI Reader` | Yes | Yes | No (the page marks these two read only for tools and settings) |
| `Security Administrator`, `Security Reader`, `Reports Reader`, `User Experience Success Manager` | Yes | Yes | No |
| `User Account Administrator` | Yes | No | No |

The page writes `User Experience Success Manager` and `User Account Administrator`, not the shorter names in circulation, and omits `Agent Registry Administrator`.[^a365-roles][^entra-roles] Microsoft documents the Entra admin center as identity-scoped and Agent 365 as the comprehensive inventory, with `AI Reader` the role for seeing all agents in both.[^entra-registry-convergence]

**T10.1b Role by portal by task**, the source for Appendix A (planned). Each footnote names the page.

| Portal | Task | Least role the page states |
|---|---|---|
| M365 | Pin agents for users | `AI Administrator`[^a365-registry] |
| M365 | Registry Graph API (Preview; Learn, 2026-12-10) | page says `AI Admin Role`; print `AI Administrator`[^a365-registry] |
| M365 | Agent activity sync (Preview; Learn, 2026-11-17) | `Global Administrator`[^a365-activity-sync] |
| M365 | Connect the tools gateway | `Global Administrator`; the page states `AI Administrator` cannot[^a365-tools-gateway] |
| M365 | Bulk automation consent; bulk `AgentUser` operations | `Privileged Role Administrator` or higher; `Agent ID Administrator`[^a365-bulk] |
| Entra | Create a blueprint | `Agent ID Developer` or `Agent ID Administrator`[^a365-creation-channels] |
| Entra | Create an agent identity | those two, or `AI Administrator`; as blueprint owner, none, ownership plus the scope[^a365-creation-channels] |
| Entra | Create an agent's user account | `Agent ID Administrator` or `User Administrator`[^a365-creation-channels] |
| Entra | Lifecycle, delete, restore | `Agent ID Administrator`[^entra-roles] |
| Entra | Set the three switches | at least `Cloud Application Administrator`[^entra-delegate-app-roles] |
| Entra | Consent settings | `Privileged Role Administrator`; `Global Administrator` on the portal path[^entra-user-consent] |
| Entra | Consent to any API permission; all but Graph app roles | `Privileged Role Administrator`; `Cloud Application Administrator`, `AI Administrator` or `Application Administrator`[^entra-grant-admin-consent] |
| Entra | Enable the consent workflow; approve a Graph app-role request | `Global Administrator` for both[^entra-admin-consent-workflow] |
| Entra | Define attributes and sets; assign values; read attribute logs; attribute diagnostic settings | `Attribute Definition Administrator`; `Attribute Assignment Administrator`; `Attribute Log Reader`; `Attribute Log Administrator`, all assigned by `Privileged Role Administrator`[^csa-overview] |
| Entra | Migration and Copilot Studio recreation | `Agent ID Developer` or `Agent ID Administrator`; `Privileged Role Administrator` for Graph app permissions[^entra-migrate-appreg][^entra-migrate-cs] |
| Entra | Observability app role assignment | `Application Administrator` or `Global Administrator`[^foundry-obs-permissions] |
| Azure | CLI setup on a subscription | `Contributor`, plus `Agent ID Developer` in Entra[^a365-cli-onboard] |
| Azure | Governance on subscriptions | `A365 MCP Gateway Policy Operator` (Preview; Learn, 2026-09-24), tenant level, one-time consent[^apim-agent365] |
| Azure | Write to a data collection rule; assign that role; dashboards | `Monitoring Metrics Publisher`; `Owner`, `User Access Administrator` or `Role Based Access Control Administrator`; `Monitoring Reader`[^a365-activity-sync] |
| Foundry | Call agent endpoints | `Foundry Agent Consumer` (not renamed)[^foundry-rbac] |
| Foundry | List or get agents and agent versions | custom role with only `agents/read`, project scope[^foundry-rbac] |
| Foundry | Build and test; publish agents | `Foundry User`; `Foundry Project Manager` at resource scope (was `Azure AI User`, `Azure AI Project Manager`)[^foundry-rbac] |
| Foundry | Manage without building; manage and build | `Foundry Account Owner`; `Foundry Owner` (was `Azure AI Account Owner`, `Azure AI Owner`)[^foundry-rbac] |
| Defender | Manage unified RBAC; delegate it | at least `Security Administrator` in Entra; a custom role with `Authorization`[^defender-rbac] |
| Defender, Purview | Registry risk deep link | Defender unified RBAC; for Purview the page defers to the DSPM permissions reference[^a365-registry] |

One trap in the rename: role IDs and core permissions are unchanged, but `Azure AI Developer` is not an alias, belonging instead to Azure Machine Learning workspaces and Foundry hubs.[^foundry-rbac]

## 10.2 Steps that still need Global Administrator

The Agent 365 roles page tells administrators to use the role with the fewest permissions and calls `Global Administrator` a highly privileged role for emergencies.[^a365-roles] **T10.2 is shorter than most deployment plans assume, and the shortness is the finding.**

| Step | Lower role available? |
|---|---|
| Agent activity sync[^a365-activity-sync] | **No** |
| Approve a Graph app-role consent request[^entra-admin-consent-workflow] | **No**, Global Administrators only |
| Enable the consent workflow, pick reviewers[^entra-admin-consent-workflow] | **No**, the page names no alternative |
| Enable Agent 365 Frontier and accept its terms[^a365-frontier] | **No**, a global admin for the tenant only |
| Connect the tools gateway[^a365-tools-gateway] | **No**, the page states `AI Administrator` cannot |
| Consent to Graph application permissions[^entra-grant-admin-consent] | `Privileged Role Administrator` |
| Configure user consent settings[^entra-user-consent] | `Privileged Role Administrator`, Graph path |
| CLI onboarding: OAuth grants, service-to-service grants, a tenant-owned `Agent 365 CLI` application[^a365-cli-onboard] | The CLI prints consent URLs to send onward; `Application Administrator`; the tenant-owned app only if the Microsoft-managed one is unavailable |
| Observability app role assignment;[^foundry-obs-permissions] the bulk automation application[^a365-bulk] | `Application Administrator`; `Privileged Role Administrator` |

Five rows have no documented alternative; the rest are habits. Only user consent costs `Global Administrator` for the portal path alone: Graph application permissions split by permission type, not access path, and take `Privileged Role Administrator` on every route.[^entra-grant-admin-consent] Granting and approving also differ, since approving a Graph app-role *request* is reserved to Global Administrators.[^entra-admin-consent-workflow]

## 10.3 PIM, break-glass and approval records

**`AI Reader` is a privileged role**, marked so in the Entra reference although it only reads, so a permanent grant to the security team is standing privileged access. The marker also sits on `Agent ID Administrator`, `AI Administrator` and `Application Developer`, but not on `Agent ID Developer` or `Agent Registry Administrator`.[^entra-roles] PIM makes those four activate on demand.[^entra-pim-configure]

### P10.1b Break-glass accounts

| Field | Value |
|---|---|
| Owner role (least privilege) | Not stated on the page. **This guide recommends** `Global Administrator` |
| Day label | Day 0, first |
| Prerequisites | A list of policies that block sign-in |
| Status of features used | Emergency access accounts (No label; Learn, 2026-06-04) |
| Steps | 1. Create at least two. 2. Cloud-only on the tenant's default cloud-only domain, not federated or synchronized. 3. Assign `Global Administrator`, permanent active, not eligible. 4. Register phishing-resistant authentication unlike that of normal admin accounts; the page names Passkey (FIDO2) and certificate-based. 5. Exclude them, through a dedicated group, from policies that block sign-in; report-only policies need none. 6. Store credentials in separate, secure, fireproof locations. 7. Send sign-in logs to Azure Monitor and alert on every use. 8. Validate them on a schedule[^entra-emergency-access] |
| Rollback | None; permanent by design |
| Evidence produced | Their sign-in records, in the Entra sign-in logs[^entra-emergency-access] |
| Acceptance test | Sign in with each against the current policy set and confirm the alert fires; drills at least every 90 days[^entra-emergency-access] |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

A break-glass `Global Administrator` cannot repair an attribute mistake: it and the other administrator roles hold no attribute permission by default, and only the four attribute roles do.[^csa-overview]

### P10.1 Assign roles through PIM

| Field | Value |
|---|---|
| Owner role (least privilege) | `Privileged Role Administrator`, which assigns Entra roles including the attribute roles[^csa-overview] |
| Day label | Day 0, after P10.1b |
| Prerequisites | P10.1b complete; PIM licensed |
| Status of features used | PIM (No label; Learn, 2026-11-17); eligible Azure resource roles for agents and agent identities (Preview; Learn, 2026-11-17)[^entra-pim-configure] |
| Steps | *Steps 1 and 2 are the order this guide recommends.* 1. Enumerate every standing assignment of the roles in T10.1b, with holder and reason, and every owner of a blueprint or blueprint principal, since that route needs no Agent ID role. 2. Confirm P10.1b is finished. 3. Assign `Agent ID Administrator`, `AI Administrator`, `AI Reader` and `Application Developer` as eligible, then remove the standing assignments. 4. Require multifactor authentication, a justification or approval by named approvers, and set an activation period.[^entra-pim-configure] Keep one approver active rather than eligible: with every `Global Administrator` and `Privileged Role Administrator` assignment eligible, approval required and no approver active, no activation can be approved.[^entra-emergency-access] 5. Leave `Agent ID Developer` and `Agent Registry Administrator` standing, neither carrying the privileged marker, and record each other privileged role left standing with its reason |
| Rollback | Re-assign the role as active |
| Evidence produced | PIM activation records with approver and justification, in the activation history; retention is unstated on the pages read |
| Acceptance test | AT-10.1 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

**No propagation window is documented** for an Entra role assignment or either creation switch; the CLI page says only to allow time, sign in again and rerun the requirements check,[^a365-cli-onboard] so a test run immediately after a change proves nothing. Other steps do carry windows: the admin consent workflow up to an hour,[^entra-admin-consent-workflow] an app role assignment 2 to 5 minutes,[^foundry-obs-permissions] a Foundry agent's effective state up to 10 minutes.[^foundry-entra-admin]

Step 1 earns its cost: a 2026-04-23 report described `Agent ID Administrator` taking over service principals, fixed 2026-04-09 [community].[^silverfort-agentid] What remains is a review of owner and credential additions from that window, whose records may be gone.

### AT-10.1 Role separation

AT-10.1 [no correlation test] · Day 0 · COs: CO2, CO9 · Lab status: Not yet run · Expected result: Pass, both refusal shapes recorded. `Privileged Role Administrator` makes both test accounts eligible first.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| `AI Administrator` blocks a nonproduction test agent, then unblocks it; the matrix places install, modify, approve and manage with this role.[^a365-roles] A failed baseline makes the run invalid | `AI Reader` alone, no other activated role, attempts the same block; then `AI Administrator` attempts consent to a Graph application permission | Both refused: `AI Reader` is read only for tools and settings,[^a365-roles] and Graph app roles sit outside what `AI Administrator` grants.[^entra-grant-admin-consent] **Refusal shape undocumented — the test records it**: message, whether the control is hidden rather than erroring, correlation ID | Microsoft 365 admin center for the block refusal, Entra admin center for the consent refusal; Purview audit for the baseline, recording which operation appears, since Microsoft maps no registry action to an audit name (CM B32, Q17)[^pv-audit-activities] | Repeat the first refusal after that person activates `AI Administrator` and signs in again; it must now succeed. Have `Privileged Role Administrator` grant the same consent | Unblock, deactivate the assignment, remove the grant, re-run the baseline; retention is [Chapter 11](/guides/agent-365/evidence-logging-audit-retention) |

## 10.4 Creation channels and consent

Microsoft documents six ways a blueprint, a principal or an agent identity enters a tenant; the switches sit in front of some.[^a365-creation-channels]

**T10.3 Creation channels and what the switches reach.** Channels and control points from Microsoft's table, actors summarized; **the last column is this guide's**.

| Channel | Typical actors | Controlled by | Switches reach it? |
|---|---|---|---|
| Entra admin center, Azure portal | Developers | Role assignments | Partly; creation drops to admins and `Agent ID Developer` |
| Microsoft Graph API | Pipelines | Permission grants | No; a granted scope is not a switch |
| CLI, PowerShell, code | DevOps | Role assignments | Partly, same role boundary |
| Microsoft product integrations | Platform users | Each product | No; Copilot Studio app-based agents get Agent IDs automatically and share one tenant-wide blueprint, so blueprint-level action is never targeted[^a365-builder-identity] |
| Entra ID consent experience | Employees | App consent policies | Yes, with the `Application Developer` exception |
| Blueprint principals | Agents added to the tenant | Application permissions | No; the grant is the control |

**D10.2 Where the switches sit, and what goes around them.**

```mermaid
flowchart LR
  C1["Entra admin center or Azure portal"] --> G1{"Switches: register applications and create agent blueprints set to No"}
  C2["Microsoft Graph API"] --> G1
  C3["CLI, PowerShell and infrastructure as code"] --> G1
  C5["Entra consent experience"] --> G2{"Switch: Do not allow user consent"}
  G1 --> T["Blueprints, agent identities and agent users in the tenant"]
  G2 --> T
  C4["Microsoft product integrations"] --> T
  C6["Blueprint principals"] --> T
  B1["Bypass: Application Developer role"] --> T
  B2["Bypass: blueprint or principal owner"] --> T
  B3["Bypass: AgentIdentity.CreateAsManager"] --> T
```

### The three documented bypasses

1. **`Application Developer`** creates application registrations when `Users can register applications` is No, and consents on its own behalf when the user-consent setting is No.[^entra-roles] Enumerate every holder. **Whether it also bypasses `Users can create agent blueprints` is not stated on any page read here**; AT-10.2 settles it.
2. **Blueprint and principal owners** create agent identities through Graph with `AgentIdentity.Create.All`, `AgentIdentity.ReadWrite.All` or `AgentIdentity.ReadWrite.ManagedBy`, no Agent ID role required, and owners added at any time gain it.[^a365-creation-channels] Ownership is the control.
3. **Blueprint principals** granted `AgentIdentity.CreateAsManager` create, update and delete agent identities; `AgentIdUser.ReadWrite.IdentityParentedBy` does the same for agent user accounts. Two pages scope the 250 cap differently: creation channels (2026-11-05) caps a principal at 250 creations,[^a365-creation-channels] while the Agent ID FAQ (2026-11-13) caps non-Microsoft platforms using app-only permissions at 250 per blueprint, exempting delegated calls, Foundry and Copilot Studio.[^entra-agentid-faq] This guide plans to the lower reading.

Consent is also how a multitenant agent arrives: the consent page lets an employee add one, creating a blueprint principal.[^a365-creation-channels] Community research demonstrates a consent-phishing path through a multitenant blueprint, reports the resulting principal carries `AgentIdentity.CreateAsManager`, and states it has not been seen in the wild [community].[^proofpoint-bluephishing]

### P10.2 Blueprint creation and consent settings

| Field | Value |
|---|---|
| Owner role (least privilege) | A and B: at least `Cloud Application Administrator`.[^entra-delegate-app-roles] C: `Global Administrator`, no lower role on that page.[^entra-admin-consent-workflow] D: `Privileged Role Administrator` on the Graph path, `Global Administrator` on the portal path; take the Graph path.[^entra-user-consent] So two operators, or one who can activate `Global Administrator` |
| Day label | Day 0 |
| Prerequisites | Permission classifications, required by `microsoft-user-default-low`[^entra-user-consent] |
| Status of features used | Tenant settings, consent workflow, consent policies (all No label; Learn, 2026-10-12, 2024-12-29, 2025-06-15) |
| Steps | *A, B, C, D is **the order this guide recommends**: Microsoft prints A before B without saying order matters, and closing registration and consent first removes the channels that mint a blueprint principal with no Agent ID role.* **A.** At **Entra ID** > **Users** > **User settings**, set **Users can register applications** to **No**; at **Entra ID** > **Enterprise apps** > **Consent and permissions**, select **Do not allow user consent**. **B.** On **User settings**, set **Users can create agent blueprints** to **No**, restricting creation to admins and `Agent ID Developer`.[^entra-delegate-app-roles] **C.** At **Entra ID** > **Enterprise apps** > **Consent and permissions** > **Admin consent settings**, set reviewers, both notification options and `Consent request expires after (days)`; name a reviewer who can grant each class, since only a Global Administrator approves a Graph app-role request.[^entra-admin-consent-workflow] **D. Pick one user-consent posture**, not a fourth lock: keep **Do not allow user consent** from A, or replace it with `microsoft-user-default-low`. They are alternative values of one setting, so applying the policy after A reopens user consent for verified publishers and low-impact permissions[^entra-user-consent] |
| Rollback | Each switch reverts, but reversing **Do not allow user consent** does **not** revoke grants already made[^entra-user-consent] |
| Evidence produced | Entra audit logs record every creation and the channel used.[^a365-creation-channels] Requests reach reviewers in the **My Pending** tab; naming a reviewer does not elevate privileges[^entra-admin-consent-workflow] |
| Acceptance test | AT-10.2 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

### AT-10.2 Blueprint creation locked

AT-10.2 [no correlation test] · Day 0 · COs: CO2, CO9 · Lab status: Not yet run · Expected result: Pass, with a Gap recorded for each bypass leg that succeeds.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| Run before any P10.2 switch is set: an ordinary test user with no admin role creates a blueprint and an agent identity, both documented defaults; delete them afterward.[^entra-delegate-app-roles] A baseline taken after step A makes the run invalid | A `Cloud Application Administrator` sets **Users can create agent blueprints** to **No** | That user's next attempt is refused. **Refusal shape undocumented — the test records it.** Positive control: an `Agent ID Developer` creates one and becomes its owner[^entra-roles] | Entra audit logs; the recorded channel makes this more than a yes or no[^a365-creation-channels] | One leg per bypass. Assign `Application Developer` and repeat, to settle whether it bypasses this switch.[^entra-roles] Make the user an owner of a test blueprint **and** grant the Graph client `AgentIdentity.Create.All`, `.ReadWrite.All` or `.ReadWrite.ManagedBy` as a delegated permission, then create an identity. Have a `Privileged Role Administrator` grant `AgentIdentity.CreateAsManager` to a test blueprint principal, a Graph app role `Cloud Application Administrator` cannot consent to, and have it create one. Both are documented to succeed.[^a365-creation-channels] Classify every refusal by reason: one for a missing scope is an invalid leg, not a working control | Set the switch back, remove the assignment, ownership and permission, delete every test object, re-run the baseline |

## 10.5 Custom security attributes

Attributes sit here because the keys must exist before a policy can target them. Custom security attributes categorize agent identities with business-specific labels that Conditional Access targets, and such a policy covers every agent identity carrying a matching attribute where that identity is the token subject. The same page states it does not reach the agent's user account, and that a request made for a signed-in user is evaluated against that user;[^entra-ca-agents] [Chapter 21](/guides/agent-365/conditional-access-kill-switches) handles those. The attributes overview names only users and service principals;[^csa-overview] this guide follows the later Conditional Access page.

### P10.3 Define custom security attributes

| Field | Value |
|---|---|
| Owner role (least privilege) | `Attribute Definition Administrator` to define, `Attribute Assignment Administrator` to assign, both at attribute set scope where the page allows it, and `Privileged Role Administrator` to grant them. Global Administrator holds neither[^csa-overview] |
| Day label | Day 0 |
| Prerequisites | The design settled; properties are fixed at creation |
| Status of features used | Custom security attributes (No label; Learn, 2024-10-28); attributes as Conditional Access targeting keys (No label; Learn, 2026-07-31) |
| Steps | 1. Create the attribute set. 2. Create each definition in it; define-then-assign is forced by the role split.[^csa-overview] 3. Assign values to agent identities. **The keys this guide proposes — data class, owning team, environment — are the author's design.** 4. For bulk work, grant the automation application `CustomSecAttributeAssignment.ReadWrite.All` and `CustomSecAttributeDefinition.Read.All`; a gap returns HTTP 403.[^a365-bulk] 5. Read a value back on a test agent identity and record whether assignment is accepted at all: the overview page's role table names only users and service principals, so this step establishes the premise Chapter 21 rests on |
| Rollback | Partial: a definition cannot be deleted, only deactivated, after which it can no longer be applied to objects — and the values already assigned are **not** automatically removed. An attribute set can be neither renamed nor deleted.[^entra-csa-add] **What a Chapter 21 policy filtering on a deactivated attribute does is undocumented** (see the gaps table), so the author's design is to retarget or disable those policies explicitly rather than treat deactivation as a way to drop their targeting |
| Evidence produced | Attribute audit logs, read by `Attribute Log Reader`, which **need their own diagnostic settings** from `Attribute Log Administrator`[^csa-overview] |
| Acceptance test | Step 5's read-back, then Chapter 21's policy tests |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

Decide before creating: "Only allow predefined values to be assigned" changes from Yes to No but not back, a `Boolean` definition takes neither multiple nor predefined values, and the limits are 500 definitions, 500 sets and 50 values per object.[^csa-overview]

## 10.6 The legacy-object register

One date decides whether the kill switch works. For agents created on or after **2026-10-23 at 16:00 UTC**, Foundry applies the Entra admin state: a block or deletion stops the agent even when the developer configuration is enabled. Agents created earlier bypass that enforcement through a legacy exception, which neither reconfiguring nor reconciling Entra state ends. The exception does not override developer-facing disablement, so disabling the agent in Foundry still stops it;[^foundry-entra-admin] what it defeats is the Entra-side switch [Chapter 21](/guides/agent-365/conditional-access-kill-switches) pulls. Containment here is a Foundry action, per agent.

### P10.4 Build the legacy-object register

| Field | Value |
|---|---|
| Owner role (least privilege) | Read-only: `AI Reader` or `Global Reader` for the registry,[^a365-roles] directory read in Entra, read in Power Platform. For Foundry, a custom Azure role holding only `Microsoft.CognitiveServices/accounts/AIServices/agents/read` at project scope, since neither `Reader` nor `Foundry Agent Consumer` can list or get agents.[^foundry-rbac] **No write role in the tenant**, though defining that custom role is an Azure write needing `Owner` or `User Access Administrator`: request it before Day 0 |
| Day label | Day 0, in parallel, before onboarding |
| Prerequisites | Logging on ([Chapter 11](/guides/agent-365/evidence-logging-audit-retention)); creation dates age out |
| Status of features used | Foundry legacy exception, app registration migration, Copilot Studio recreation (all No label; Learn, 2026-10-09, 2026-11-06, 2026-11-05); Copilot Studio manual migration (Preview; Learn, 2026-09-24) |
| Steps | *The order this guide recommends:* list everything, then migrate the Foundry pre-cutoff set first, the one class a later tenant-wide control cannot contain. 1. **App registrations.** The documented path is discover, classify, migrate, and validate and decommission. Capture credentials, OAuth flows, custom attributes, role assignments, redirect URIs and dependencies; decommissioning revokes the old service principal's Azure roles.[^entra-migrate-appreg] 2. **Copilot Studio agents.** Review the platform's own migration path first;[^cs-migrate-api] manual recreation gives a new identity and channel references, with no configuration portability.[^entra-migrate-cs] 3. **Foundry agents.** List by creation date against the cutoff. 4. **Agent Builder agents with no Agent ID.** Reconcile registry rows against Entra identities; no documented query returns this class |
| Rollback | Inventory changes nothing. Keep each legacy Copilot Studio agent until its replacement is validated[^entra-migrate-cs] |
| Evidence produced | The register, cross-checked against the dashboard's ownerless-agent count, which catches agents whose creator has left but does not measure legacy status[^a365-registry] |
| Acceptance test | None. Chapter 21's kill-switch test must exclude this set, or it reports a success the product does not give |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

**A clean result is not proof.** The documented signal is an agent whose state is `enabled` despite a disabled Entra status, and the same page warns it misses agents with an exception.[^foundry-entra-admin] Read that state no sooner than 10 minutes after the status change, pair it with creation date, and record the register as incomplete by Microsoft's own statement.

## Rollback and blast radius

Undo in reverse of the build order: the switches (P10.2), then the role conversions (P10.1) by re-assigning each role as active, then the attributes (P10.3) last, and only once Chapter 21's policies have been retargeted: deactivating a definition does not remove the values already assigned to objects, so deactivation is not a way to retire a policy's targeting.[^entra-csa-add] Break-glass accounts sit outside every rollback.

Four things do not come back: consent grants made while the switch was open, since a settings change only affects future operations;[^entra-user-consent] an attribute definition, which deactivates but cannot be deleted, along with the set holding it, which can be neither renamed nor deleted;[^entra-csa-add] a recreated Copilot Studio agent, which has a new identity;[^entra-migrate-cs] and the Foundry legacy exception.[^foundry-entra-admin]

## What this chapter does not cover

| Left out | Where it lives, or why it is open |
|---|---|
| Conditional Access, token subjects, kill switches; audit export and retention | Chapters [21](/guides/agent-365/conditional-access-kill-switches) and [11](/guides/agent-365/evidence-logging-audit-retention), bar attribute logs |
| Access packages and inherited permissions, which Microsoft documents (CM Q27); blueprint design; gateway policy scope (CM Q16) | Chapters [19](/guides/agent-365/permissions-consent-access-packages), [18](/guides/agent-365/entra-agent-id-design) and [24](/guides/agent-365/tool-gateways) |
| Whether `Application Developer` bypasses `Users can create agent blueprints` | **Unknown**; AT-10.2 establishes it |
| What a Conditional Access policy does once the attribute it targets is deactivated, given that the assignments already on the objects survive deactivation[^entra-csa-add] | **Unknown.** Neither the attributes pages nor the Conditional Access agent pages state it. Retarget before deactivating; do not infer the match behavior in either direction |
| Refusal shapes; PIM activation retention; whether `Agent Registry Administrator` reaches the admin center registry; the Purview role behind a risk deep link; whether agent user accounts carry attributes | Undocumented on the pages read; recorded, not inferred |
| A query returning every Foundry legacy-exception agent, or every Agent Builder agent without an Agent ID | None documented (CM B8, B11) |
| Consent phishing through multitenant blueprints; blueprint credentials reaching child identities | Community only (CM B25, B27) |
| Which 250-creation cap applies: per principal (2026-11-05) or per blueprint for non-Microsoft platforms (2026-11-13) | CM Q30 |

## How this chapter was made

This chapter was researched and drafted with AI assistance from Microsoft pages read on 2026-12-10. Each product statement was checked against its cited page. The author reviews and approves each chapter before release.

## Sources

[^a365-roles]: Microsoft Learn, "Agent management roles and permissions in Microsoft 365 admin center" (last updated 2026-05-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms>
[^a365-registry]: Microsoft Learn, "Manage agent registry in Microsoft 365 admin center" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview>
[^a365-activity-sync]: Microsoft Learn, "Agent activity sync to Azure Monitor overview (preview)" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor>
[^a365-bulk]: Microsoft Learn, "Agent 365 bulk onboarding with PowerShell" (last updated 2026-09-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/bulk-agent-365-onboarding>
[^a365-cli-onboard]: Microsoft Learn, "Onboard a single agent with the Agent 365 CLI" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-onboarding-cli>
[^a365-frontier]: Microsoft Learn, "Preview Microsoft Agent 365 features through the Frontier program" (last updated 2026-11-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/frontier>
[^a365-builder-identity]: Microsoft Learn, "Agent identity integration for Copilot Studio" (last updated 2026-05-19; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/builder/identity>
[^a365-tools-gateway]: Microsoft Learn, "Manage Tools Gateway" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway>
[^entra-registry-convergence]: Microsoft Learn, "Agent Registry convergence with Microsoft Agent 365" (last updated 2026-04-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence>
[^entra-agentid-faq]: Microsoft Learn, "Frequently asked questions about Microsoft Entra Agent ID" (last updated 2026-11-13; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/faq>
[^apim-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and Azure API Management (preview)" (last updated 2026-09-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/agent-365>
[^defender-rbac]: Microsoft Learn, "Microsoft Defender unified role-based access control (RBAC)" (last updated 2026-11-26; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/manage-rbac>
[^entra-roles]: Microsoft Learn, "Microsoft Entra built-in roles" (last updated 2026-11-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference>
[^a365-creation-channels]: Microsoft Learn, "How are agent identities created?" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-id-creation-channels>
[^entra-delegate-app-roles]: Microsoft Learn, "Delegate app registration permissions in Microsoft Entra ID" (last updated 2026-10-12; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/delegate-app-roles>
[^entra-user-consent]: Microsoft Learn, "Configure how users consent to applications" (last updated 2025-06-15; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-user-consent>
[^entra-grant-admin-consent]: Microsoft Learn, "Grant tenant-wide admin consent to an application" (last updated 2025-03-25; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent>
[^entra-admin-consent-workflow]: Microsoft Learn, "Configure the admin consent workflow" (last updated 2024-12-29; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/configure-admin-consent-workflow>
[^csa-overview]: Microsoft Learn, "What are custom security attributes in Microsoft Entra ID?" (last updated 2024-10-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/fundamentals/custom-security-attributes-overview>
[^entra-csa-add]: Microsoft Learn, "Add or deactivate custom security attribute definitions in Microsoft Entra ID" (last updated 2025-05-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/fundamentals/custom-security-attributes-add>
[^entra-ca-agents]: Microsoft Learn, "Conditional Access for agents" (last updated 2026-07-31; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id>
[^entra-pim-configure]: Microsoft Learn, "What is Microsoft Entra Privileged Identity Management?" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-governance/privileged-identity-management/pim-configure>
[^entra-emergency-access]: Microsoft Learn, "Manage emergency access accounts in Microsoft Entra ID" (last updated 2026-06-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/security-emergency-access>
[^entra-migrate-appreg]: Microsoft Learn, "Migrate custom app registrations to Agent ID" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/migrate-custom-app-registrations-to-agent-id>
[^entra-migrate-cs]: Microsoft Learn, "Recreate Copilot Studio agents in Microsoft Entra Agent ID" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/migrate-copilot-studio-agents-to-agent-id>
[^cs-migrate-api]: Microsoft Learn, "Migrate Copilot Studio agents to Microsoft Entra Agent ID" (last updated 2026-09-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-migrate-api-entra-agent-identity>
[^foundry-rbac]: Microsoft Learn, "Role-based access control for Microsoft Foundry" (last updated 2026-12-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry>
[^foundry-entra-admin]: Microsoft Learn, "Manage Microsoft Foundry agent availability as an administrator" (last updated 2026-10-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin>
[^foundry-obs-permissions]: Microsoft Learn, "Grant Agent 365 observability permissions" (last updated 2026-06-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/grant-agent-365-permissions>
[^proofpoint-bluephishing]: Proofpoint, "BluePhishing: initial access via third-party agent blueprint consent" [community] (page dated 2026-11-07, updated 2026-11-09, the date this book follows; accessed 2026-12-10). <https://www.proofpoint.com/us/blog/threat-insight/BluePhishing-Initial-Access-via-Third-Party-Agent-Blueprint-Consent>
[^pv-audit-activities]: Microsoft Learn, "Audit log activities" (last updated 2026-11-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/audit-log-activities>
[^silverfort-agentid]: Silverfort, "Agent ID Administrator scope overreach: service principal takeover in Entra ID" [community] (page dated 2026-04-23; accessed 2026-12-10). <https://www.silverfort.com/blog/agent-id-administrator-scope-overreach-service-principal-takeover-in-entra-id/>
