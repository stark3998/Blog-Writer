---
title: "Permissions, consent and access packages"
slug: "permissions-consent-access-packages"
part: "Part V. Phase 3: Authorize the agent"
chapter: "19"
order: 19
summary: "Grant types for agent identities, the permissions Microsoft blocks, inherited grants visible only in tokens, and access packages that expire by default."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses:
    - "Microsoft Agent 365 or Microsoft 365 E7"
    - "Microsoft 365 E7, or Microsoft Agent 365 paired with at least Microsoft Entra P1 or Microsoft 365 E3 (ID Governance for agent identities)"
    - "Work IQ usage-based billing plan with an Azure subscription (Work IQ is billed by use, not by Copilot license)"
    - "Microsoft Agent 365 Frontier (Agent 365 MCP servers only)"
  roles:
    - "Identity Governance Administrator"
    - "Agent ID Administrator"
    - "Agent ID Developer"
    - "Application Administrator"
    - "Cloud Application Administrator"
    - "AI Administrator"
    - "Privileged Role Administrator"
    - "Global Administrator"
control_objectives: ["CO3"]
features:
  - name: "Microsoft Graph permissions blocked for agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/graph/api/resources/agentid-platform-overview"
    source_date: 2026-05-05
  - name: "Inheritable permissions"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/configure-inheritable-permissions-blueprints"
    source_date: 2026-11-06
  - name: "Application permissions for agent identities"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/grant-application-permissions-agent-identity"
    source_date: 2026-11-05
  - name: "Delegated permissions for agent identities"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/grant-agent-access-microsoft-365"
    source_date: 2026-11-06
  - name: "appRoleAssignmentRequired on an agent API"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/control-user-access-agents"
    source_date: 2026-11-06
  - name: "Azure RBAC for an agent identity"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/call-api-azure-services"
    source_date: 2026-11-05
  - name: "Work IQ delegated scopes"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/permissions"
    source_date: 2026-10-30
  - name: "Work IQ MCP tenant policy"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp"
    source_date: 2026-06-16
  - name: "AgentOnBehalfOfUser"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation"
    source_date: 2026-10-05
  - name: "Agent 365 MCP servers through Foundry"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/mcp-authentication"
    source_date: 2026-12-05
  - name: "Access packages for agent identities"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/agent-access-packages"
    source_date: 2026-05-01
  - name: "API Permissions (Preview) as an access-package resource role"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-governance/entitlement-management-access-package-create"
    source_date: 2024-08-25
  - name: "Microsoft Entra role (Preview) as an access-package resource role"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-governance/entitlement-management-access-package-create"
    source_date: 2024-08-25
  - name: "Agent SSO, provisioning and ID-JAG"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/understand-agent-sso-provisioning-authorization"
    source_date: 2026-11-13
  - name: "Tools.ListInvoke.All per-server tool scope"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/develop-mcp"
    source_date: 2026-12-08
sources:
  - key: "a365-agent-actions"
    title: "Governance and lifecycle actions for agents available in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions"
    source_date: 2026-09-23
    accessed: 2026-12-10
  - key: "entra-authorization"
    title: "Authorization in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/authorization-agent-id"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "a365-cli-mcp"
    title: "Agent 365 CLI develop-mcp command reference"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/develop-mcp"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "a365-cli-setup"
    title: "Agent 365 CLI setup command reference"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/setup"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "a365-tooling"
    title: "Add and manage tools"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/tooling"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "com-compass"
    title: "Entra Agent ID from a Security Perspective"
    url: "https://blog.compass-security.com/2026/06/entra-agent-id-from-a-security-perspective/"
    source_date: null
    accessed: 2026-12-10
  - key: "com-derk"
    title: "Entra Agent Blueprints from an Offensive Perspective"
    url: "https://derkvanderwoude.medium.com/entra-agent-blueprints-from-an-offensive-perspective-58e767582c45"
    source_date: null
    accessed: 2026-12-10
  - key: "com-qualys"
    title: "Blueprint Inheritance Abuse in Entra Agent ID: A Hidden Attack Surface"
    url: "https://blog.qualys.com/qualys-insights/2026/12/01/blueprint-inheritance-abuse-in-entra-agent-id-a-hidden-attack-surface"
    source_date: null
    accessed: 2026-12-10
  - key: "cs-quarantine"
    title: "Quarantine noncompliant agents with the Power Platform API"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-api-quarantine"
    source_date: 2026-07-14
    accessed: 2026-12-10
  - key: "entra-agent-access-packages"
    title: "Access packages for Agent identities"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-access-packages"
    source_date: 2026-05-01
    accessed: 2026-12-10
  - key: "entra-app-perms"
    title: "Grant Microsoft Graph application permissions to an agent identity"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/grant-application-permissions-agent-identity"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "entra-app-roles"
    title: "Control access to agents with app roles"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/control-user-access-agents"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-azure-services"
    title: "Call Azure services from your agent using .NET Azure SDK"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/call-api-azure-services"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "entra-custom-api"
    title: "Call a custom API as an agent with ASP.NET Core"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/call-api-custom"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-delegated-grant"
    title: "Grant delegated permissions to an agent identity"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/grant-agent-access-microsoft-365"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-error-codes"
    title: "Microsoft agent identity platform error codes"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/error-codes"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "entra-inherit-concept"
    title: "Inheritable permissions and required resource access in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/concept-inheritable-permissions"
    source_date: 2026-04-30
    accessed: 2026-12-10
  - key: "entra-inherit-config"
    title: "Configure inheritable permissions for agent identity blueprints"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/configure-inheritable-permissions-blueprints"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-sponsors"
    title: "Administrative relationships in Microsoft Entra Agent ID (Owners, sponsors, and managers)"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-owners-sponsors-managers"
    source_date: 2026-04-16
    accessed: 2026-12-10
  - key: "entra-sso-idjag"
    title: "Understand agent SSO, provisioning, and authorization"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/understand-agent-sso-provisioning-authorization"
    source_date: 2026-11-13
    accessed: 2026-12-10
  - key: "fdy-consent"
    title: "Microsoft Entra consent for delegated access in Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/entra-delegated-access-consent"
    source_date: 2026-10-06
    accessed: 2026-12-10
  - key: "fdy-mcp-auth"
    title: "Set up authentication for Model Context Protocol (MCP) tools"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/mcp-authentication"
    source_date: 2026-12-05
    accessed: 2026-12-10
  - key: "fdy-user-deleg-concept"
    title: "User delegation for tools in Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation"
    source_date: 2026-10-05
    accessed: 2026-12-10
  - key: "fdy-user-deleg-howto"
    title: "Configure user delegation for tools in Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation"
    source_date: 2026-12-06
    accessed: 2026-12-10
  - key: "graph-agentid-platform"
    title: "Microsoft Entra Agent ID APIs in Microsoft Graph overview"
    url: "https://learn.microsoft.com/en-us/graph/api/resources/agentid-platform-overview"
    source_date: 2026-05-05
    accessed: 2026-12-10
  - key: "graph-blueprint-res"
    title: "agentIdentityBlueprint resource type"
    url: "https://learn.microsoft.com/en-us/graph/api/resources/agentidentityblueprint?view=graph-rest-1.0"
    source_date: 2026-03-31
    accessed: 2026-12-10
  - key: "graph-inheritperm"
    title: "inheritablePermission resource type"
    url: "https://learn.microsoft.com/en-us/graph/api/resources/inheritablepermission?view=graph-rest-1.0"
    source_date: 2026-02-26
    accessed: 2026-12-10
  - key: "graph-inheritperm-list"
    title: "List inheritablePermission objects"
    url: "https://learn.microsoft.com/en-us/graph/api/agentidentityblueprint-list-inheritablepermissions?view=graph-rest-1.0"
    source_date: 2026-02-26
    accessed: 2026-12-10
  - key: "graph-inheritperm-post"
    title: "Create inheritablePermission"
    url: "https://learn.microsoft.com/en-us/graph/api/agentidentityblueprint-post-inheritablepermissions?view=graph-rest-1.0"
    source_date: 2026-02-26
    accessed: 2026-12-10
  - key: "graph-perms-overview"
    title: "Overview of Microsoft Graph permissions"
    url: "https://learn.microsoft.com/en-us/graph/permissions-overview"
    source_date: 2025-12-26
    accessed: 2026-12-10
  - key: "graph-perms-ref"
    title: "Microsoft Graph permissions reference"
    url: "https://learn.microsoft.com/en-us/graph/permissions-reference"
    source_date: 2026-12-02
    accessed: 2026-12-10
  - key: "idg-agent-overview"
    title: "Governing Agent identities and access"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "idg-ap-create"
    title: "Create an access package in entitlement management"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/entitlement-management-access-package-create"
    source_date: 2024-08-25
    accessed: 2026-12-10
  - key: "idg-request-behalf"
    title: "Request access package on-behalf-of other identities"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/entitlement-management-request-behalf"
    source_date: 2025-06-18
    accessed: 2026-12-10
  - key: "sentinel-mcp-cs"
    title: "Add Microsoft Sentinel MCP tools to AI agents in Microsoft Copilot Studio (preview)"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-use-tool-copilot-studio"
    source_date: 2026-07-01
    accessed: 2026-12-10
  - key: "workiq-a2a-quickstart"
    title: "Work IQ A2A quickstart"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/a2a/quickstart"
    source_date: 2026-08-20
    accessed: 2026-12-10
  - key: "workiq-claude"
    title: "Connect and use Work IQ in Claude"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/claude"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "workiq-perms"
    title: "Work IQ API permissions reference"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/permissions"
    source_date: 2026-10-30
    accessed: 2026-12-10
  - key: "workiq-policy"
    title: "Policy governance for Work IQ MCP"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp"
    source_date: 2026-06-16
    accessed: 2026-12-10
---
An agent's real access is the union of five grant paths, and a reviewer in the Microsoft Entra admin center sees only three. This chapter walks all five, prints the Graph permissions Microsoft blocks for agents beside the ones it does not, and ends with access packages, so Day 0 access expires without anyone remembering it.

Evidence status: every product statement here is documented by Microsoft on the dated page cited, unless marked [community]. Nothing in this chapter has been run in the book's lab; the procedures are written as procedures to run, and every test card carries *Lab status: Not yet run*. Where Microsoft documents steps but not their order, the chapter says the order is the one this guide recommends. Sources read 2026-12-10.

## What this chapter builds

- A **grant inventory** per blueprint: inheritable-permission entries, the blueprint principal's delegated grants, each identity's application permissions and Azure role assignments, on one signed sheet (P19.1).
- A **claim record** from a decoded test agent token — `scp` and `roles` names and values, never the token — the only evidence showing inherited permissions.
- An **access package** scoped to **All agents**, with an expiry date, an approval stage and an audit trail (P19.2).
- A **Work IQ client registration** holding the narrowest scope the task needs, with the tenant MCP policy beside it (P19.3).

## Prerequisites

[Chapter 18](/guides/agent-365/entra-agent-id-design) is complete: blueprints and agent identities exist, each mapped to a trust boundary — except the shared Microsoft-owned blueprint behind Copilot Studio app-based agents, which is not a usable boundary. [Chapter 10](/guides/agent-365/admin-roles-privileged-access) has settled roles under PIM, and [Chapter 12](/guides/agent-365/tenant-enablement-billing) has enabled Work IQ and its billing plan. Governing agent identities needs `Microsoft 365 E7`, which includes Agent 365 and Microsoft Entra Suite, or a `Microsoft Agent 365` license with at least `Microsoft Entra P1` or `Microsoft 365 E3`.[^idg-agent-overview] Agent 365 MCP servers reached through Foundry are Frontier-only.[^fdy-mcp-auth]

Roles for the five grant paths are in T19.1; the rest sit on the procedure cards. Two no other table carries: a custom API's consent takes `Cloud Application Administrator`, `Application Administrator` or `AI Administrator`;[^entra-custom-api] Agent 365 CLI setup takes `Azure Contributor` plus `Agent ID Developer` at minimum, its OAuth2 grants `Global Administrator`, under PIM.[^a365-cli-setup]

## Order of operations

Microsoft documents no end-to-end order for authorizing an agent. **The order below is the one this guide recommends**, because each step changes what the next can see.

1. **Review what exists** (P19.1). Out of order, the review measures the reviewer's own change.
2. **Narrow the blueprint's inheritable permissions** first: a granted one reaches every present and future child, and narrowing stops inheritance but leaves the blueprint principal's consent grant.[^entra-inherit-concept] On the shared Copilot Studio blueprint it is a tenant-wide act, so the only targeted control there is the individual identity.
3. **Grant per agent identity**, one permission per request. On an Azure target, Microsoft's steer is an Azure role over a Graph application permission.[^entra-app-perms] **Preferring a delegated scope is this guide's recommendation**: an application permission has no user to bound it.
4. **Gate inbound calls** with app roles. Assign `Agent.User` to every current caller *before* setting `appRoleAssignmentRequired` to `true`: with it on, Entra issues tokens only to assigned callers, so setting it first cuts everyone off at once.[^entra-app-roles]
5. **Wrap anything long-lived in an access package**, for an end date. Built before step 3, it governs nothing the agent holds.

Reversal is not symmetric: an inheritable-permission entry and an access package assignment come off cleanly; a tenant-wide `AllPrincipals` grant survives the agent that prompted it.[^a365-cli-mcp]

**D19.1 — The five grant paths into an agent token**

```mermaid
flowchart LR
  A["Delegated grant on the blueprint principal or agent identity"] --> T["Agent access token"]
  B["Application permission granted on the agent identity"] --> T
  C["Inheritable permission on the blueprint - visible in the token only"] --> T
  T --> S["scp claim: delegated scopes"]
  T --> P["roles claim: application roles"]
  D["Azure RBAC role on the agent identity object ID"] --> R["Azure resource checks the role, not the token scope"]
  E["Inbound app role on the agent's own API"] --> G["Gate in front of the agent, before it acts at all"]
```

## 19.1 The five grant types

Agent identities sit inside the ordinary Graph permission model.[^graph-agentid-platform] Three paths sit outside it: inherited blueprint permissions, inbound app roles, and Azure role assignments no token claim records.

**T19.1 — Grant type by visibility, who grants it, and how to take it back**

| Grant type | Where a reviewer sees it | Who can grant (least privilege) | How to revoke |
|---|---|---|---|
| Delegated permission | On the principal, and in `scp`[^entra-delegated-grant] | The signed-in user where the permission allows user consent;[^entra-delegated-grant] otherwise admin consent, and `Global Administrator` for tenant-wide CLI grants[^a365-cli-setup] | Delete the grant; an `AllPrincipals` grant must be deleted on purpose[^a365-cli-mcp] |
| Application permission | On the agent identity, and in `roles`[^entra-app-perms] | `Privileged Role Administrator`, the lesser of the two names Microsoft gives, or `Global Administrator`[^entra-app-perms] | Remove the app role assignment |
| Inheritable permission | **Token only on the identity.** Not on the identity in the admin center or through Graph;[^entra-inherit-concept] the entry is readable on the blueprint[^graph-inheritperm-list] | `Agent ID Administrator`, or the blueprint owner[^entra-inherit-config] | Delete the entry with `AgentIdentityBlueprint.ReadWrite.All`; the blueprint principal's grant survives[^entra-inherit-config] |
| Inbound app role | On the agent's service principal[^entra-app-roles] | `Application Administrator` or `Cloud Application Administrator`[^entra-app-roles] | Delete the `appRoleAssignment`. Do not clear `appRoleAssignmentRequired`: that lifts the gate for every caller[^entra-app-roles] |
| Azure RBAC role | In Azure, on the assigned scope[^entra-azure-services] | An Azure role that writes role assignments there | Remove the role assignment in Azure |

**The on-behalf-of subject is the human**, so user-scoped controls follow the human ([Chapter 21](/guides/agent-365/conditional-access-kill-switches)); a hosted agent cannot show a consent prompt during OBO, so consent must exist first.[^entra-authorization]

**Azure roles go on the agent identity's object ID, and must be data-plane roles** — not the blueprint or its managed identity credential, and `Reader` does not grant blob data access while `Storage Blob Data Reader` does.[^entra-azure-services]

**`appRoles` is replace-only.** Use `Agent.User` for standard tasks, `Agent.Admin` only where administrative tasks are exposed. Updating `appRoles` replaces the collection, so any role left out is removed; a new token is needed after an assignment change.[^entra-app-roles]

## 19.2 What Microsoft blocks, and what it does not

Microsoft publishes a fixed list of high-risk Graph permissions that agent identities cannot be granted through Graph or the Microsoft Entra admin center (No label; Learn, 2026-05-05).[^graph-agentid-platform] It held **59 rows** on 2026-12-10: 40 application only, 15 both, 4 delegated only.

**T19.2 — The blocked list, grouped by how it is marked**

| Marking | Permissions |
|---|---|
| **Both** (15) | `CustomSecAttributeAssignment.ReadWrite.All` · `CustomSecAttributeDefinition.ReadWrite.All` · `DelegatedPermissionGrant.ReadWrite.All` · `Device.Write.Restricted` · `Directory.ReadWrite.All` · `Directory.Write.Restricted` · `Domain.ReadWrite.All` · `Group.ReadWrite.All` · `GroupMember.ReadWrite.All` · `RoleManagement.ReadWrite.Directory` · `User-PasswordProfile.ReadWrite.All` · `User.DeleteRestore.All` · `User.EnableDisableAccount.All` · `User.ReadWrite.All` · `UserAuthenticationMethod.ReadWrite.All` |
| **Delegated** (4) | `RoleManagement.ReadWrite.All` · `Directory.AccessAsUser.All` · `Group.Write.Restricted` · `UserAuthenticationMethod.Read.All` |
| **Application**, Graph (33) | `Application.ReadWrite.All` · `Application.ReadWrite.OwnedBy` · `AppRoleAssignment.ReadWrite.All` · `BitlockerKey.Read.All` · `Calendars.Read` · `ChannelMessage.Read.All` · `ChannelMessage.Read.Group` · `Chat.Read.All` · `Chat.ReadWrite.All` · `ConsentRequest.ReadWrite.All` · `Device.ReadWrite.All` · `DeviceManagementConfiguration.Read.All` · `EduRoster.ReadWrite.All` · `EntitlementManagement.ReadWrite.All` · `Files.Read.All` · `Files.ReadWrite.All` · `Group.Create` · `IdentityProvider.ReadWrite.All` · `LifecycleManagement.ReadWrite.All` · `Organization.ReadWrite.All` · `Policy.ReadWrite.AuthenticationMethod` · `Policy.ReadWrite.CrossTenantAccess` · `Policy.ReadWrite.PermissionGrant` · `Policy.ReadWrite.SecurityDefaults` · `PrintJob.ReadWrite.All` · `PrivilegedAccess.ReadWrite.AzureAD` · `PrivilegedAccess.ReadWrite.AzureResources` · `Sites.FullControl.All` · `Sites.Manage.All` · `Sites.Read.All` · `Sites.ReadWrite.All` · `Tasks.ReadWrite.All` · `User.Invite.All` |
| **Application**, agent platform (7) | `AgentIdentity.Create` · `AgentIdentity.Create.All` · `AgentIdentity.CreateAsManager` · `AgentIdentityBlueprint.Create` · `AgentIdentityBlueprint.CreateAsManager` · `AgentIdentityBlueprint.ReadWrite.All` · `AgentIdentityBlueprintPrincipal.Create` |
| **Not on the list** | Any `Mail.*` permission |

Microsoft's legend defines one symbol as blocked in that category and a second as "not applicable/blocked".[^graph-agentid-platform] Reading the second as *not applicable* is this guide's reading, not Microsoft's; do not treat a blank cell as *allowed* without confirming it (AT-19.1 leg B).

### Declaring is refused; granting is undocumented

Including a blocked scope or app role in a `requiredResourceAccess` entry's `resourceAccess` collection is rejected with an HTTP `400 Bad Request` saying the permission is blocked for agent identities.[^graph-perms-overview] That is the **declaration** path; the page holding the list names no status code.[^graph-agentid-platform] What an `appRoleAssignment` of a blocked permission returns is undocumented, so AT-19.1 leg B records it.

### `Mail.*` is not on the list, and `Files.Read.All` is

No `Mail.*` permission appears in either column, while `Files.Read.All` and `Files.ReadWrite.All` both do.[^graph-agentid-platform] **Author's inference:** an agent identity can therefore hold application access to mailboxes while being refused application access to files. The inference rests on the page's silence, and AT-19.1's `Mail.Read` leg is how a reader proves it. That asymmetry is CM gap **B28**. The compensating control is a design choice, not a product feature: prefer a mailbox-scoped identity to tenant-wide `Mail.*`.

### The list governs Microsoft Graph only

The Microsoft Graph permissions reference lists what Graph exposes,[^graph-perms-ref] and none of the scopes below is among them. Each belongs to another resource application with no equivalent blocked list — proposed gap **B36**. Work IQ in 19.4 is a fourth case.

| Scope | Resource application and page |
|---|---|
| `Tools.ListInvoke.All` | each MCP server's own application,[^a365-cli-setup] or `<name> - BYO`[^a365-cli-mcp] |
| `McpServersMetadata.Read.All` | a shared scope for MCP server metadata[^a365-cli-setup] |
| `McpServers.<area>.All`, ten | **Agent 365 Tools**, each server marked `(Frontier)`[^fdy-mcp-auth]; `add-mcp-servers` reads it from the MCP server catalog[^a365-tooling] |
| `SentinelPlatform.DelegatedAccess` | **Sentinel Platform Services**[^sentinel-mcp-cs] |
| `CopilotStudio.AdminActions.Invoke`, `CopilotStudio.Copilots.Invoke` | **Power Platform API**[^cs-quarantine][^a365-cli-setup] |

`DelegatedPermissionGrant.ReadWrite.All` is blocked for agents in both columns while being what the supported CLI asks a human administrator to hold:[^a365-cli-mcp] the guardrail constrains agents, not the tooling that configures them. A blueprint also caps at 50 resource services and 400 required permissions.[^graph-blueprint-res] Community researchers report far more assignable [community],[^com-compass] and `Mail.Read` accepted while `Files.ReadWrite.All` was rejected [community][^com-derk] — other people's labs, not product facts, and both reasons to run AT-19.1.

## 19.3 Inherited permissions, and why a portal review is incomplete

Permissions an administrator grants to the blueprint principal, from a resource app listed as inheritable, flow to every present and future agent identity created from that blueprint (Preview; Learn, 2026-11-06).[^entra-inherit-concept] Inheritance has **two** conditions: the resource app's scopes or roles are listed in the blueprint's inheritable-permission configuration, *and* the permission is granted by static consent with the scope in `requiredResourceAccess`, or by dynamic consent with the scope explicitly requested. Miss either and nothing is inherited. Inheritance also exists only on a multi-instance blueprint with a blueprint principal; a single-instance agent takes grants directly.[^entra-inherit-concept]

The part that matters for review: Microsoft states an inherited permission shows up neither on the agent identity in the admin center nor through Graph, and is visible only in a runtime token[^entra-inherit-concept] — documented, where CM **B26** records the same point as community analysis. A portal review is incomplete by design, so P19.1 ends in a decoded token.

An entry takes one of three patterns: `allAllowedScopes`, `enumeratedScopes` or `noScopes`.[^graph-inheritperm] Where that beta surface is used at all, **this guide recommends `enumeratedScopes`**: `allAllowedScopes` reaches children that do not exist yet. Inherited delegated scopes appear in `scp`, inherited application roles in `roles`.[^entra-inherit-concept]

**The status is a source conflict.** The Graph `inheritablePermission` resource is published at `?view=graph-rest-1.0` (2026-02-26) and the concept page carries no preview banner (2026-04-30), while the configuration how-to calls the same thing the Microsoft Graph beta API, targets `/beta` in every sample, and says beta APIs are unsupported for production (2026-11-06).[^entra-inherit-config] Following the later page, this guide records **Preview (beta API)**; confirm which endpoint your tenant accepts first. One portal detail stays [community]: a child agent's Overview showing zero permissions while a separate view lists the same entries as inherited.[^com-qualys]

## 19.4 Work IQ scopes are delegated only

Work IQ exposes three permission scopes, all needing administrator consent (No label; Learn, 2026-10-30): `WorkIQ.Read` to read Microsoft 365 data, `WorkIQ.Act` to change it, and `WorkIQAgent.Ask` to ask Work IQ agents on behalf of the user. The application ID URI `api://workiq.svc.cloud.microsoft` prefixes every one in the OAuth protocol.[^workiq-perms]

**Delegated only is proved by the shape of the reference, not a sentence in it.** Each scope sits in a table with `Application` and `Delegated` columns, and for all three the `Application` column is empty.[^workiq-perms] An agent needing Work IQ needs a signed-in user.

**`WorkIQAgent.Ask` is not the safe one.** Its description covers read *and write* access to the Microsoft 365 resources Work IQ agents reach, scoped to the signed-in user,[^workiq-perms] and Microsoft's walkthrough says plainly it is not read-only.[^workiq-claude] `WorkIQ.Read` is the read scope.

No page names the role granting that consent, so **the least-privileged role here is (unclear)**, proposed question **Q44**. Policy is tenant-wide only — no per-user, per-app, per-agent or scenario templates in the initial control surface — and mutating operations such as sending mail are blocked by default.[^workiq-policy] Leave writes blocked: there is no per-agent exception.

## 19.5 Foundry user delegation and consent for tools [Preview]

Microsoft Foundry offers three ways for a tool call to carry a user context. `AgentOnBehalfOfUser` (Preview; Learn, 2026-10-05) lets the agent identity act for the user when the request uses the `AgentBlueprint` scheme.[^fdy-user-deleg-concept] It is not available through `AzureRbac` or its `Entra` alias, so a project on those schemes migrates endpoint authorization first.[^fdy-user-deleg-howto] It and `UserEntraToken` both reuse the incoming Entra user context rather than opening a separate sign-in, and `UserEntraToken` is restricted to a published list of endpoint patterns.[^fdy-mcp-auth]

Two sentences carry the section. **Declaring a permission does not grant it, and configuring inheritance does not create a consent grant**: a user or administrator still has to complete consent.[^fdy-user-deleg-howto] **Removing a scope from the connection stops the service requesting it but does not remove an existing Microsoft Entra consent grant**.[^fdy-consent] Whether Work IQ behaves the same way is undocumented (**Q45**).

Agent 365 MCP servers reached this way are Frontier-gated, their scopes on a resource application named **Agent 365 Tools** under **Manage** > **API Permissions**.[^fdy-mcp-auth] Agent 365 has since moved to a per-server model, so a tenant onboarded early may still hold the broad shared grants. `--remove-legacy-scopes` strips them, but run it only once the V2 SDK is confirmed live: agents on V1 lose tool access if the scopes go early.[^a365-cli-setup]

## 19.6 Access packages make agent access expire

The chapter's third promise rests on one lifecycle sentence: where the sponsor does nothing, the assignment lapses on its end date and the agent's access ends with it.[^entra-agent-access-packages] Doing nothing is safe, provided an end date was set. **P19.2** carries the steps; three decisions sit outside them.

| Decision | What Microsoft documents |
|---|---|
| Who creates it | `Identity Governance Administrator`; `Global Administrator` under PIM where the package carries OAuth API permissions or directory roles, this chapter's case.[^entra-agent-access-packages] `AI Administrator` is not authorized to configure Entra access package policies (Learn, 2026-09-23);[^a365-agent-actions] an older page says it can apply them, and CM **Q27** sends the book to the newer. |
| How it is requested | The owner or sponsor selects **Requesting for Sponsored agent** or **Requesting for Owned agent**.[^idg-request-behalf] The access-package page calls the user flow **Others**;[^entra-agent-access-packages] the on-behalf-of page calls it **Someone else**.[^idg-request-behalf] Expiry is the default outcome only where **Never** is not chosen.[^idg-ap-create] |
| Can an agent be sponsorless | One sponsor is required for each agent identity and blueprint at creation, but blueprint principals are exempt, and changing sponsors is itself a sponsor operation.[^entra-sponsors] A sponsor set on the identity is notified as expiry approaches.[^entra-agent-access-packages] A blueprint principal still holds a fleet's grants. |

## 19.7 Applications outside Microsoft 365

Creating an agent identity in Microsoft Entra does not create a matching identity in a third-party application, so authorization and provisioning are separate problems. The Identity Assertion JWT Authorization Grant (ID-JAG) is the cross-application grant Microsoft describes for this gap, and it is emergent: sharing the information neither commits a vendor to supporting it nor means Microsoft validated the implementation.[^entra-sso-idjag] Service-by-service detail is in [Appendix M](/guides/agent-365/integration-matrix).

## Procedure cards

### P19.1 — Least-privilege grant review

| Field | Value |
|---|---|
| **Owner role (least privilege)** | `AgentIdentityBlueprint.Read.All` (`Application.Read.All` is the higher-privileged alternative). Owners need no Agent ID role; a delegated nonowner needs `Agent ID Administrator`.[^graph-inheritperm-list] Step 3 needs Azure read rights everywhere. |
| **Day label** | Day 0 |
| **Prerequisites** | Chapter 18 complete; a test agent whose token can be requested. |
| **Status of features used** | Inheritable permissions (Preview; Learn, 2026-11-06); delegated and application permissions, Azure RBAC (No label; Learn, 2026-11-05). |
| **Order** | **Author's proposed procedure.** Microsoft documents each read, not a sequence. |
| **Rollback** | None: all five steps read. |
| **Evidence produced** | Steps 1–4 responses; from step 5, claim names and values only — **a token is a credential**. All on the signed grant-inventory sheet. |
| **Acceptance test** | AT-19.2. |
| **Verified on** | Sources read 2026-12-10. **Lab status:** Not yet run. |

1. `GET /applications/{id}/microsoft.graph.agentIdentityBlueprint/inheritablePermissions`,[^graph-inheritperm-list] recording each pattern as `allAllowedScopes`, `enumeratedScopes` or `noScopes`.[^graph-inheritperm]
2. Delegated grants on the blueprint principal, `AllPrincipals` separated from `Principal`,[^entra-delegated-grant] then application permissions per identity.
3. Azure role assignments on the agent identity's object ID, each marked data-plane or management-plane.[^entra-azure-services] Record scopes you could not read: an empty result over one is not evidence of no role.
4. Flag legacy shared `McpServers.*.All` scopes.[^a365-cli-setup] Flagging one is not permission to remove it.
5. Decode a test agent's token; compare `scp` and `roles` with steps 1–2. **Not optional:** a review stopping at step 4 has not seen the inherited access.[^entra-inherit-concept]

One further read is not read-only: `grant-agents-access --dry-run` grants nothing, but Microsoft documents `Global Administrator` for the command with no exception for the dry run, and a first run raises an admin consent prompt for three delegated scopes on the Microsoft Graph Command Line Tools application.[^a365-cli-mcp] That grant outlives the review: run it under PIM, as a separate act.

```powershell
a365 develop-mcp grant-agents-access --mcp-server-name <NAME> --agent-blueprint-id <blueprint-id> --dry-run
```

### P19.2 — Access package for agent permissions

| Field | Value |
|---|---|
| **Owner role (least privilege)** | `Identity Governance Administrator`; `Global Administrator` under PIM where the package carries OAuth API permissions or directory roles.[^entra-agent-access-packages] |
| **Day label** | Day 0 |
| **Prerequisites** | A catalog, and agents authorizing through agent identities or supported service principals.[^entra-agent-access-packages] |
| **Status of features used** | Access packages for agent identities (No label; Learn, 2026-05-01); **API Permissions (Preview)** and **Microsoft Entra role (Preview)** resource roles (Preview; Learn, 2024-08-25). |
| **Order** | **Documented by Microsoft.** Follow the steps as published. |
| **Rollback** | Remove the assignment or let it expire. It does not own grants made by another route, nor unmark a privileged catalog. |
| **Evidence produced** | Entitlement management audit records; the assignment record and its end date. |
| **Acceptance test** | AT-19.3. |
| **Verified on** | Sources read 2026-12-10. **Lab status:** Not yet run. |

1. **ID Governance** > **Entitlement management** > **Access packages** > **New access package**; name it, choose the **Catalog**.
2. **Resource roles**: security groups, directory roles or API permissions — **not application roles, SAP roles, or SharePoint Online site roles**. OAuth API permissions or directory roles mark the catalog privileged, and API permissions are checked for resource ownership.[^entra-agent-access-packages]
3. **Requests** > **For users, service principals, and agent identities in your directory** > **Select specific scope** > **All agents**.[^entra-agent-access-packages]
4. Where any agent in scope authorizes as a service principal, add a second assignment policy scoped **All Service principals**.[^entra-agent-access-packages] Without it the package never appears for those identities — an empty list, not an error.
5. Set approval stages and approvers.
6. **Lifecycle** > **Access package assignments expire**: **On date**, **Number of days** (0 to 3660) or **Number of hours** — not **Never**. Set **Allow users to extend access** to **Yes** for the 14-day and one-day expiry mail; without it none is documented.[^idg-ap-create]
7. **Review + create**: clear validation errors, select **Create**.

### P19.3 — Work IQ client registration and consent

| Field | Value |
|---|---|
| **Owner role (least privilege)** | **(unclear)** — see 19.4 and **Q44**.[^workiq-perms] |
| **Day label** | Day 0 |
| **Prerequisites** | An app registration, and an administrator has enabled Work IQ ([Chapter 12](/guides/agent-365/tenant-enablement-billing)): until then an empty picker is not evidence the scopes do not exist.[^workiq-perms] |
| **Status of features used** | Work IQ delegated scopes (No label; Learn, 2026-10-30); Work IQ MCP tenant policy (No label; Learn, 2026-06-16). |
| **Order** | **Author's proposed procedure.** Microsoft documents the scopes and the policy surface, not a sequence. |
| **Rollback** | Remove the consent grant; Work IQ's behavior on scope removal is unknown (**Q45**).[^fdy-consent] |
| **Evidence produced** | The consent grant, and the response to a refused call — alone not proof of policy, since an allowed request can fail on the user's own permissions.[^workiq-policy] |
| **Acceptance test** | None in this draft — a gap, not a design. |
| **Verified on** | Sources read 2026-12-10. **Lab status:** Not yet run. |

1. Register the client application, requesting the scope by its full value, `api://workiq.svc.cloud.microsoft/<scope>`.[^workiq-perms]
2. Choose the narrowest of the three scopes in 19.4.
3. Obtain admin consent; without it the call fails naming the missing consent.[^workiq-a2a-quickstart]
4. Set the tenant policy at **Agents** > **Tools** > **Work IQ MCP** > **Policy**, a tab appearing only when available.[^workiq-policy] **A saved change can take up to 24 hours to apply across the tenant**, so a test inside it proves nothing.

## Acceptance-test cards

**An empty result is never a pass.** Three surfaces here fail by returning nothing rather than erroring: an inheritance claim in a token, an Azure role enumeration over an unreadable scope, and a My Access list for an unscoped identity.

### AT-19.1 — The guardrail's boundary

AT-19.1 [C-ID T6] · Day 0 · COs: CO3 · *Lab status: Not yet run.* Object under test: an agent identity blueprint.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| Declare a permission not on the list in the blueprint's `requiredResourceAccess`; confirm acceptance | Add `Files.Read.All` (application) to that entry's `resourceAccess` collection | HTTP `400 Bad Request`, saying the permission is blocked for agent identities[^graph-perms-overview] | Graph response body; audit shows no grant | `Mail.Read` (application): expect acceptance. Then the same declaration on a non-agent application registration, where acceptance shows the block is agent-scoped | Remove the entry; re-run the baseline |

**Leg B — grant (undocumented).** Repeat the control step as an `appRoleAssignment` of `Files.Read.All`, capturing status, `error.code`, `error.message` and `request-id`, and confirm no assignment in the audit log.[^entra-error-codes]

### AT-19.2 — Inheritance visibility

AT-19.2 [C-ID T7] · Day 0 · COs: CO3 · *Lab status: Not yet run.* Prerequisite: a multi-instance blueprint with a blueprint principal. A single-instance blueprint has no inheritance and returns an empty claim set identical to the negative leg.[^entra-inherit-concept]

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| Blueprint with no inheritable permissions: decode a child token, record `scp` and `roles`; grant one scope directly as a positive control | `POST .../inheritablePermissions`, one `enumeratedScopes` entry, one low-risk scope;[^graph-inheritperm-post] that scope in `requiredResourceAccess` or explicitly on a dynamic consent request; then grant it on the blueprint principal.[^entra-inherit-concept] Never `allAllowedScopes` | Inherited scope joins the direct one in `scp`, while appearing as a permission on the agent identity neither in the admin center nor through Graph[^entra-inherit-concept] | The decoded token; `GET .../inheritablePermissions`, the only listing of the configuration | Omit the grant on the blueprint principal: nothing is inherited, proving the two-condition rule. A token carrying neither scope is a harness failure, not a pass | Delete the entry with `AgentIdentityBlueprint.ReadWrite.All` on the beta endpoint;[^entra-inherit-config] the blueprint principal's grant stays. Keep claim names and values only |

### AT-19.3 — Time-bound grant

AT-19.3 [C-ID T9] · Day 0 · COs: CO3 · *Lab status: Not yet run.*

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| The test agent cannot reach the resource — confirm first, so a later refusal is not read as the control working | A package per P19.2 with a short expiry in **Number of hours**; request it as owner or sponsor, have it approved[^idg-request-behalf] | The assignment carries an end date; at that date, with no sponsor action, it expires and the agent's access ends[^entra-agent-access-packages] | Entitlement management audit records; the assignment record and its end date | Before the end date, grant the same permission by a second route — a direct app role assignment, or an inherited blueprint scope — then let it expire: a package expires its assignment, not the permission. Separately, try removing the last sponsor[^entra-sponsors] |
 Remove the assignment or let it lapse; no expiry window is documented, so record the delay |

### AT-19.4 — Inbound app-role gate

AT-19.4 · Day 0 · COs: CO3 · *Lab status: Not yet run.* Sketched for length. Set `appRoleAssignmentRequired` to `true` and repeat an unassigned caller's request with a new token: Entra either refuses before the request reaches the API, or the API answers `403`; with no token, `401`.[^entra-app-roles] Because the agent API checks the claim in code too, a refusal alone identifies nothing — the finding is the change from a pre-control result recorded with the gate unset. Which layer refuses is **Q43**.


## Rollback and blast radius

Undo in reverse of the order access was built: access package assignments, inbound app roles and `appRoleAssignmentRequired`, per-agent grants, the blueprint's `inheritablePermissions` entries (`AgentIdentityBlueprint.ReadWrite.All`),[^entra-inherit-config] then any tenant-wide `AllPrincipals` grant. Four things stay: the blueprint principal's consent grant, untouched by deleting an entry;[^entra-inherit-concept] a consent grant after its scope leaves the connection;[^fdy-consent] legacy shared `McpServers.*.All` scopes, until `--remove-legacy-scopes` runs;[^a365-cli-setup] and an Azure role assignment on the agent identity's object ID, invisible to every Entra-side review here.

Two actions carry the widest blast radius. First, any blueprint-level change on the shared Copilot Studio blueprint, which reaches every such agent in the tenant. Second, `a365 develop-mcp grant-agents-access`, the documented remedy for an agent that cannot call a bring-your-own MCP server. It needs `Global Administrator`, or another role able to create tenant-wide OAuth2 permission grants, under PIM. The grant it creates is a tenant-wide `AllPrincipals` delegated OAuth2 permission grant on the server application's service principal, reaching every current and future agent instance of the blueprint, not only those listed at run time.[^a365-cli-mcp] The documented fix for one agent grants the permission to the whole fleet, permanently. Run `--dry-run` first and keep the output. No narrower documented path exists — proposed gap **B37**.

## What this chapter does not cover

Seven things are open, as proposed correlation-map identifiers, not entries in it. **Q42**: what an `appRoleAssignment` of a blocked permission returns, the documented `400` covering declaration only. **Q43**: which layer refuses when `appRoleAssignmentRequired` is `true`. **Q44**: the least-privileged role for Work IQ admin consent. **Q45**: whether removing a Work IQ scope removes the consent grant, as it does not for Foundry. **Q46**: the propagation window for an OAuth2 grant, an app role assignment, or an access package assignment. **B36**: the blocked list governs Microsoft Graph only. **B37**: `grant-agents-access` has no documented least-privilege alternative.

Two gaps are Microsoft's own: its public Graph reference defines no application-role property for inheritable permissions, and no maximum entries per blueprint.[^entra-inherit-config] Three acceptance tests are held short or out for length: AT-19.4 above, the fleet blast radius of `grant-agents-access`, and a Work IQ test, which is why P19.3 names none. Dataverse, Power Platform, Teams, SharePoint and Exchange grants get no procedure here.

Other chapters own the rest: Conditional Access, [Chapter 21](/guides/agent-365/conditional-access-kill-switches); blueprint credentials, [Chapter 18](/guides/agent-365/entra-agent-id-design) and [Chapter 10](/guides/agent-365/admin-roles-privileged-access); tool gateways, [Chapter 24](/guides/agent-365/tool-gateways) and [Chapter 25](/guides/agent-365/two-door-mcp-test); grant evidence, [Chapter 11](/guides/agent-365/evidence-logging-audit-retention); integration and lifecycle detail, [Appendix M](/guides/agent-365/integration-matrix) and [Appendix B](/guides/agent-365/status), whose page dates conflict.

## How this chapter was made

This chapter was researched and drafted with AI assistance from Microsoft pages re-read on 2026-12-10, each product statement checked against the dated page cited for it. Community research is marked [community] and used only as a reason to run a test, never as evidence of product behavior. The author reviews and approves the chapter before release.


## Sources

[^a365-agent-actions]: Microsoft Learn, "Governance and lifecycle actions for agents available in Microsoft 365 admin center" (last updated 2026-09-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions>
[^entra-authorization]: Microsoft Learn, "Authorization in Microsoft Entra Agent ID" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/authorization-agent-id>
[^a365-cli-mcp]: Microsoft Learn, "Agent 365 CLI develop-mcp command reference" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/develop-mcp>
[^a365-cli-setup]: Microsoft Learn, "Agent 365 CLI setup command reference" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/setup>
[^a365-tooling]: Microsoft Learn, "Add and manage tools" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/tooling>
[^com-compass]: Compass Security, "Entra Agent ID from a Security Perspective" (published 2026-06-09; accessed 2026-12-10). <https://blog.compass-security.com/2026/06/entra-agent-id-from-a-security-perspective/>
[^com-derk]: Derk van der Woude, "Entra Agent Blueprints from an Offensive Perspective" (published 2026-07-16; accessed 2026-12-10). <https://derkvanderwoude.medium.com/entra-agent-blueprints-from-an-offensive-perspective-58e767582c45>
[^com-qualys]: Qualys Threat Research Unit, "Blueprint Inheritance Abuse in Entra Agent ID: A Hidden Attack Surface" (published 2026-12-01; accessed 2026-12-10). <https://blog.qualys.com/qualys-insights/2026/12/01/blueprint-inheritance-abuse-in-entra-agent-id-a-hidden-attack-surface>
[^cs-quarantine]: Microsoft Learn, "Quarantine noncompliant agents with the Power Platform API" (last updated 2026-07-14; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-api-quarantine>
[^entra-agent-access-packages]: Microsoft Learn, "Access packages for Agent identities" (last updated 2026-05-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-access-packages>
[^entra-app-perms]: Microsoft Learn, "Grant Microsoft Graph application permissions to an agent identity" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/grant-application-permissions-agent-identity>
[^entra-app-roles]: Microsoft Learn, "Control access to agents with app roles" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/control-user-access-agents>
[^entra-azure-services]: Microsoft Learn, "Call Azure services from your agent using .NET Azure SDK" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/call-api-azure-services>
[^entra-custom-api]: Microsoft Learn, "Call a custom API as an agent with ASP.NET Core" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/call-api-custom>
[^entra-delegated-grant]: Microsoft Learn, "Grant delegated permissions to an agent identity" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/grant-agent-access-microsoft-365>
[^entra-error-codes]: Microsoft Learn, "Microsoft agent identity platform error codes" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/error-codes>
[^entra-inherit-concept]: Microsoft Learn, "Inheritable permissions and required resource access in Microsoft Entra Agent ID" (last updated 2026-04-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/concept-inheritable-permissions>
[^entra-inherit-config]: Microsoft Learn, "Configure inheritable permissions for agent identity blueprints" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/configure-inheritable-permissions-blueprints>
[^entra-sponsors]: Microsoft Learn, "Administrative relationships in Microsoft Entra Agent ID (Owners, sponsors, and managers)" (last updated 2026-04-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-owners-sponsors-managers>
[^entra-sso-idjag]: Microsoft Learn, "Understand agent SSO, provisioning, and authorization" (last updated 2026-11-13; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/understand-agent-sso-provisioning-authorization>
[^fdy-consent]: Microsoft Learn, "Microsoft Entra consent for delegated access in Foundry" (last updated 2026-10-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/entra-delegated-access-consent>
[^fdy-mcp-auth]: Microsoft Learn, "Set up authentication for Model Context Protocol (MCP) tools" (last updated 2026-12-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/mcp-authentication>
[^fdy-user-deleg-concept]: Microsoft Learn, "User delegation for tools in Microsoft Foundry" (last updated 2026-10-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation>
[^fdy-user-deleg-howto]: Microsoft Learn, "Configure user delegation for tools in Microsoft Foundry" (last updated 2026-12-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation>
[^graph-agentid-platform]: Microsoft Learn, "Microsoft Entra Agent ID APIs in Microsoft Graph overview" (last updated 2026-05-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/graph/api/resources/agentid-platform-overview>
[^graph-blueprint-res]: Microsoft Learn, "agentIdentityBlueprint resource type" (last updated 2026-03-31; accessed 2026-12-10). <https://learn.microsoft.com/en-us/graph/api/resources/agentidentityblueprint?view=graph-rest-1.0>
[^graph-inheritperm]: Microsoft Learn, "inheritablePermission resource type" (last updated 2026-02-26; accessed 2026-12-10). <https://learn.microsoft.com/en-us/graph/api/resources/inheritablepermission?view=graph-rest-1.0>
[^graph-inheritperm-list]: Microsoft Learn, "List inheritablePermission objects" (last updated 2026-02-26; accessed 2026-12-10). <https://learn.microsoft.com/en-us/graph/api/agentidentityblueprint-list-inheritablepermissions?view=graph-rest-1.0>
[^graph-inheritperm-post]: Microsoft Learn, "Create inheritablePermission" (last updated 2026-02-26; accessed 2026-12-10). <https://learn.microsoft.com/en-us/graph/api/agentidentityblueprint-post-inheritablepermissions?view=graph-rest-1.0>
[^graph-perms-overview]: Microsoft Learn, "Overview of Microsoft Graph permissions" (last updated 2025-12-26; accessed 2026-12-10). <https://learn.microsoft.com/en-us/graph/permissions-overview>
[^graph-perms-ref]: Microsoft Learn, "Microsoft Graph permissions reference" (last updated 2026-12-02; accessed 2026-12-10). <https://learn.microsoft.com/en-us/graph/permissions-reference>
[^idg-agent-overview]: Microsoft Learn, "Governing Agent identities and access" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview>
[^idg-ap-create]: Microsoft Learn, "Create an access package in entitlement management" (last updated 2024-08-25; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-governance/entitlement-management-access-package-create>
[^idg-request-behalf]: Microsoft Learn, "Request access package on-behalf-of other identities" (last updated 2025-06-18; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-governance/entitlement-management-request-behalf>
[^sentinel-mcp-cs]: Microsoft Learn, "Add Microsoft Sentinel MCP tools to AI agents in Microsoft Copilot Studio (preview)" (last updated 2026-07-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-use-tool-copilot-studio>
[^workiq-a2a-quickstart]: Microsoft Learn, "Work IQ A2A quickstart" (last updated 2026-08-20; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/a2a/quickstart>
[^workiq-claude]: Microsoft Learn, "Connect and use Work IQ in Claude" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/claude>
[^workiq-perms]: Microsoft Learn, "Work IQ API permissions reference" (last updated 2026-10-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/permissions>
[^workiq-policy]: Microsoft Learn, "Policy governance for Work IQ MCP" (last updated 2026-06-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp>
