---
title: "Conditional Access, ID Protection and kill switches"
slug: "conditional-access-kill-switches"
part: "Part V. Phase 4: Identify and authorize"
chapter: "21"
order: 21
summary: "Make token issuance the enforcement point for agent identities and agent users, start every policy in report-only, and prepare the tenant kill switches."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses:
    - "Microsoft 365 E7, which includes Agent 365 and Microsoft Entra Suite"
    - "Microsoft Agent 365 license paired with at least Microsoft Entra P1 or Microsoft 365 E3"
    - "Microsoft Entra ID P2 or Microsoft 365 E5 for agent risk-based Conditional Access"
    - "Microsoft 365 E7 for Dynamic agent risk"
    - "Microsoft 365 E7, or Agent 365 with at least Microsoft Entra ID P2 or Microsoft 365 E5, for ID Protection for agents"
  roles:
    - "Conditional Access Administrator"
    - "Security Administrator"
    - "Security Reader"
    - "Agent ID Administrator"
    - "Attribute Definition Administrator"
    - "Attribute Assignment Administrator"
    - "Privileged Role Administrator"
    - "Reports Reader"
control_objectives: ["CO3", "CO4", "CO7", "CO9"]
features:
  - name: "Conditional Access for agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
  - name: "Agent user targeting in Conditional Access"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-agent-user"
    source_date: 2026-07-31
  - name: "Agent risk (Preview) condition"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities"
    source_date: 2026-07-31
  - name: "Agent execution environments (Preview) condition"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities"
    source_date: 2026-07-31
  - name: "Conditional Access policy plans"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-policy-plans"
    source_date: 2026-11-05
  - name: "Microsoft Entra Conditional Access Optimization Agent"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-optimization"
    source_date: 2026-06-23
  - name: "Risky agents report"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents"
    source_date: 2026-12-09
  - name: "Dynamic agent risk"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents"
    source_date: 2026-12-09
  - name: "Disable agent identities and agent identity blueprints"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities"
    source_date: 2026-11-05
  - name: "Intune compliance for prohibited local AI agents"
    status: "Announced"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/intune/whats-new/in-development"
    source_date: 2026-11-30
  - name: "Local AI Agent Baseline - OpenClaw"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings"
    source_date: 2026-05-29
  - name: "Custom security attributes as Conditional Access targeting keys"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/fundamentals/custom-security-attributes-overview"
    source_date: 2024-10-28
sources:
  - key: "entra-ca-agents"
    title: "Conditional Access for agents"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
    accessed: 2026-12-10
  - key: "entra-ca-target"
    title: "Target agent identities in Microsoft Entra Conditional Access policies"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities"
    source_date: 2026-07-31
    accessed: 2026-12-10
  - key: "entra-ca-autonomous"
    title: "Secure autonomous agents with Conditional Access"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents"
    source_date: 2026-07-31
    accessed: 2026-12-10
  - key: "entra-ca-agent-user"
    title: "Secure agents that act as users with Conditional Access"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-agent-user"
    source_date: 2026-07-31
    accessed: 2026-12-10
  - key: "ca-overview"
    title: "What is Conditional Access?"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview"
    source_date: 2026-04-27
    accessed: 2026-12-10
  - key: "ca-report-only"
    title: "Analyze Conditional Access Policy Impact"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-report-only"
    source_date: 2026-06-01
    accessed: 2026-12-10
  - key: "ca-cae"
    title: "Continuous access evaluation"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-continuous-access-evaluation"
    source_date: 2026-04-08
    accessed: 2026-12-10
  - key: "ca-troubleshoot"
    title: "Troubleshoot sign-in problems with Conditional Access"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/troubleshoot-conditional-access"
    source_date: 2026-03-24
    accessed: 2026-12-10
  - key: "ca-policy-plans"
    title: "What are Microsoft Entra Conditional Access policy plans? (preview)"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-policy-plans"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "ca-optimization"
    title: "Microsoft Entra Conditional Access Optimization Agent"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-optimization"
    source_date: 2026-06-23
    accessed: 2026-12-10
  - key: "entra-idp-agents"
    title: "Risky agents (preview)"
    url: "https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents"
    source_date: 2026-12-09
    accessed: 2026-12-10
  - key: "export-risk-data"
    title: "How To: Export risk data"
    url: "https://learn.microsoft.com/en-us/entra/id-protection/howto-export-risk-data"
    source_date: 2025-09-30
    accessed: 2026-12-10
  - key: "def-posture"
    title: "Understand AI agent risk in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "graph-riskyagent"
    title: "riskyAgent resource type"
    url: "https://learn.microsoft.com/en-us/graph/api/resources/riskyagent"
    source_date: 2025-11-27
    accessed: 2026-12-10
  - key: "tbl-riskyagents"
    title: "AADRiskyAgents"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadriskyagents"
    source_date: 2026-07-27
    accessed: 2026-12-10
  - key: "tbl-agentriskevents"
    title: "AADAgentRiskEvents"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadagentriskevents"
    source_date: 2026-07-27
    accessed: 2026-12-10
  - key: "disable-agents"
    title: "Disable agent identities in your tenant"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "entra-manage-agents"
    title: "Manage agent identities in your organization"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "best-practices-agent-id"
    title: "Best practices for Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/best-practices-agent-id"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-agent-users"
    title: "The agent's user account in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-users"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-agent-logs"
    title: "Microsoft Entra Agent ID logs"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "agent-architecture"
    title: "Plan your agent identity architecture"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/how-to-plan-agent-identity-architecture"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-agent-claims"
    title: "Token claims reference for agents"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-token-claims"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "security-for-ai"
    title: "Microsoft Entra security for AI overview"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/security-for-ai-overview"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "entra-error-codes"
    title: "Microsoft agent identity platform error codes"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/error-codes"
    source_date: 2026-11-16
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
  - key: "aadsts-codes"
    title: "Microsoft Entra authentication and authorization error codes"
    url: "https://learn.microsoft.com/en-us/entra/identity-platform/reference-error-codes"
    source_date: 2025-02-03
    accessed: 2026-12-10
  - key: "graph-ca-policy"
    title: "conditionalAccessPolicy resource type"
    url: "https://learn.microsoft.com/en-us/graph/api/resources/conditionalaccesspolicy"
    source_date: 2024-07-22
    accessed: 2026-12-10
  - key: "tbl-signinlogs"
    title: "SigninLogs"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs"
    source_date: 2026-08-27
    accessed: 2026-12-10
  - key: "tbl-sp-signinlogs"
    title: "AADServicePrincipalSignInLogs"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadserviceprincipalsigninlogs"
    source_date: 2026-08-27
    accessed: 2026-12-10
  - key: "az-mi-signins"
    title: "AADManagedIdentitySignInLogs"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadmanagedidentitysigninlogs"
    source_date: 2026-08-27
    accessed: 2026-12-10
  - key: "tbl-nonint-signinlogs"
    title: "AADNonInteractiveUserSignInLogs"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadnoninteractiveusersigninlogs"
    source_date: 2026-08-27
    accessed: 2026-12-10
  - key: "foundry-entra-admin"
    title: "Manage Microsoft Foundry agent availability as an administrator"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
    accessed: 2026-12-10
  - key: "intune-properties"
    title: "Use Intune properties catalog to collect device properties from Windows devices"
    url: "https://learn.microsoft.com/en-us/intune/device-configuration/collect-device-properties"
    source_date: 2026-07-01
    accessed: 2026-12-10
  - key: "intune-openclaw"
    title: "Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune"
    url: "https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings"
    source_date: 2026-05-29
    accessed: 2026-12-10
  - key: "cs-identities"
    title: "Agent identities and authentication for Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview"
    source_date: 2026-08-21
    accessed: 2026-12-10
  - key: "cs-conditional-access"
    title: "Troubleshoot Conditional Access policy issues"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-conditional-access"
    source_date: 2026-04-06
    accessed: 2026-12-10
  - key: "a365-policy-templates"
    title: "Policy templates"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template"
    source_date: 2026-07-08
    accessed: 2026-12-10
  - key: "a365-local-agents"
    title: "Local agents in Microsoft 365 admin center (Preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
    accessed: 2026-12-10
  - key: "intune-in-development"
    title: "In development for Microsoft Intune"
    url: "https://learn.microsoft.com/en-us/intune/whats-new/in-development"
    source_date: 2026-11-30
    accessed: 2026-12-10
  - key: "intune-whats-new"
    title: "What's new in Microsoft Intune"
    url: "https://learn.microsoft.com/en-us/intune/whats-new/index"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "a365-sd"
    title: "Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
    accessed: 2026-12-10
---

Conditional Access is the last place a tenant can refuse an agent before a resource sees a token. Entra ID evaluates policy when it issues or refreshes an access token, which fixes this chapter's reach: requests that pass through Entra token issuance, and no others.[^entra-ca-agents] The chapter makes token issuance the enforcement point for three subjects, holds every policy in report-only until the logs justify enforcement, and writes down the switches that stop agent activity tenant-wide.

Evidence status: every product statement is documented by Microsoft on the dated page cited, unless marked [community]. Nothing here has been run in the book's lab; every procedure is one to run, and every acceptance test carries *Lab status: Not yet run*. Where Microsoft documents a sequence's parts but not the sequence, the order is the author's design and is marked. Sources were read on 2026-12-10.

## What this chapter builds

- **An agent sign-in inventory**: the principals already requesting tokens, by agent type (P21.1).
- **A targeting decision**: which [Chapter 10](/guides/agent-365/admin-roles-privileged-access) attribute a policy filters on (P21.2).
- **Eight named policies, all at `Report-only`**: two for agent identities, three for agent users, three kill-switch templates (P21.3 to P21.5, P21.7).
- **A diagnostic setting exporting agent risk** to the [Chapter 11](/guides/agent-365/evidence-logging-audit-retention) workspace (P21.6).
- **A kill-switch runbook**: which switch to pull, in which order, who holds the role, what the undo restores.

## Prerequisites

| What must already be true | Where it comes from |
|---|---|
| Agent identities, blueprints and agent user accounts exist as separate objects | [Chapter 18](/guides/agent-365/entra-agent-id-design) |
| Grants and consent are settled, so a block is a policy decision and not a missing grant | [Chapter 19](/guides/agent-365/permissions-consent-access-packages) |
| Sign-in and audit logs stream to a workspace with a known retention | [Chapter 11](/guides/agent-365/evidence-logging-audit-retention) |
| The roles below are assigned through PIM, and the attribute scheme exists | [Chapter 10](/guides/agent-365/admin-roles-privileged-access) P10.3 |
| A Global Secure Access client, which `Require compliant network` reads | [Chapter 13](/guides/agent-365/device-network-azure-foundations) |
| Windows 365 Cloud PCs for Agents, the only surface where agent-user device compliance works | Chapter 31 (planned) |
| Security defaults off; while on, no policy here is evaluated[^entra-ca-agents] | A tenant setting |
| An emergency-access account, excluded from every policy built here | The author's design; without one a mis-scoped block locks the tenant out[^ca-troubleshoot] |

Conditional Access for agents needs `Microsoft 365 E7, which includes Agent 365 and Microsoft Entra Suite`, or a `Microsoft Agent 365 license paired with at least Microsoft Entra P1 or Microsoft 365 E3`.[^entra-ca-agents] On the pairing path, risk-based policies raise the paired license to `Microsoft Entra ID P2 or Microsoft 365 E5`; the E7 path states no extra requirement.[^entra-ca-autonomous] ID Protection for agents takes the same floor, and Dynamic agent risk needs E7.[^entra-idp-agents] The service description lists the capability as Premium and GCC, not Core.[^a365-sd] A lapsed license is not a rollback: policies are not disabled or deleted when licenses expire.[^ca-overview]

Roles, least privilege first: `Security Reader` to read policies,[^ca-overview] `Conditional Access Administrator` to write them,[^entra-ca-target] `Reports Reader` for sign-in logs,[^entra-agent-logs] `Security Administrator` for diagnostic settings and for confirm compromise, confirm safe and dismiss risk,[^export-risk-data][^entra-idp-agents] `Agent ID Administrator` to disable agent objects,[^disable-agents] and the two attribute roles, assigned by a `Privileged Role Administrator` at attribute-set scope.[^csa-overview] The Agent 365 AI admin applies access packages but lacks the privilege for either.[^a365-policy-templates]

## Order of operations

Microsoft documents each part and publishes no sequence, so this order is the author's design.

1. **Inventory first** (P21.1). Read-only. Enforcing first blocks agents nobody knew existed.
2. **Settle attribute targeting** (P21.2). Partly reversible: values come off, a definition deactivates.[^entra-csa-add]
3. **Export agent risk** (P21.6). Forward only,[^export-risk-data] so configuring it later leaves the report-only window with no durable risk evidence.
4. **Agent identity policies at `Report-only`** (P21.3, P21.4). A policy toggled `Off` keeps its object and history.
5. **Agent user policies at `Report-only`** (P21.5), only once the Cloud PC estate exists (Chapter 31, planned), or the compliance policy blocks with no remediation path.[^entra-ca-agent-user]
6. **Build the kill switches, leave them at `Report-only`** (P21.7).
7. **Review gate.** Read the sign-in logs. **Policy impact (preview)** covers interactive sign-ins, so it is the wrong instrument.[^ca-report-only]
8. **Move the chosen policies to `On`.** Reversible as a toggle; the business impact is not.

```mermaid
flowchart TD
  A["1. Inventory agent sign-ins (read-only)"] --> B["2. Settle attribute targeting"]
  B --> E["3. Export RiskyAgents and AgentRiskEvents"]
  E --> C["4. Agent identity policies at Report-only"]
  C --> D["5. Agent user policies at Report-only"]
  D --> F["6. Kill switches built, left at Report-only"]
  F --> G["7. Review gate: read sign-in logs"]
  G --> H["8. Move chosen policies to On"]
  C -.->|"inventory skipped"| X["Blocks agents nobody knew existed"]
  C -.->|"export built later"| Z["Report-only window leaves no risk rows"]
  D -.->|"no Cloud PC estate"| Y["Agent users blocked with no path to compliance"]
```

*D21.1 — Order of operations. Steps 2 to 8 are reversible; step 1 changes nothing.*

## 21.1 Where enforcement happens, and where it does not

Conditional Access for agents (No label; Learn, 2026-07-31) is a token-time control, and some resources also support continuous access evaluation for specific events.[^entra-ca-agents] The gaps matter more than the coverage: each is a path an agent can take while the portal shows a healthy policy.

**T21.1 — Where Conditional Access does not apply**

| Boundary | What still happens | What to use instead | Source |
|---|---|---|---|
| A blueprint takes a Graph token to create an agent identity or agent user | Creation succeeds; the new objects are then in scope | Remove `AgentIdentity.Create.All`; unassign `Agent ID Administrator` | 2026-07-31[^entra-ca-agents]; 2026-11-05[^disable-agents] |
| An exchange at the **AAD Token Exchange Endpoint: Public** | The later token request is evaluated; these tokens cannot call Graph | Enforce on the agent identity and agent user | 2026-07-31[^entra-ca-agents] |
| Security defaults are enabled | They enforce their own baseline, as `AADSTS530035` | Turn them off; use named policies | 2026-07-31[^entra-ca-agents]; 2025-02-03[^aadsts-codes] |
| An agent calls a resource with an API key | The call bypasses the Entra token pipeline | Gateway enforcement ([Chapter 24](/guides/agent-365/tool-gateways)) | 2026-07-31[^entra-ca-agents] |
| A tool or MCP server with no enterprise application in the tenant | The agent reaches it; no policy evaluates it | Register the tool, then the gateway | 2026-07-31[^entra-ca-target] |
| A Copilot Studio agent runs outside Microsoft Teams | The agent runs, unenforced | Restrict channels, then the gateway | 2026-08-21[^cs-identities] |

The `Users` assignment never reaches agent user accounts, whether it names all users, selected users, groups, directory roles or external users;[^entra-ca-agents] group membership cannot scope them either;[^entra-ca-agent-user] and a policy targeting agent identities, directly or through their blueprint, stops short of the agent's user account.[^entra-ca-agents] Assignment is also not application: a policy assigned to an agent that does not authenticate with its Entra identity may go unenforced at runtime.[^a365-policy-templates] On Copilot Studio, enforcement on the agent identity reaches only agents in Microsoft Teams, because other channels authenticate connector calls differently;[^cs-identities] [Chapter 18](/guides/agent-365/entra-agent-id-design) 18.5 owns that surface.

## 21.2 Three subjects, three policy sets

An agent is up to three separate subjects in Entra ID, and a policy aimed at one never covers another: naming the agent identity leaves out the requests it makes on behalf of a user.[^entra-ca-agents]

**T21.2 — Subject, target, conditions, controls, evidence**

| Access pattern | Token subject | Policy target | Conditions | Controls | Evidence |
|---|---|---|---|---|---|
| On behalf of a user | The user | `Users`; the exchange is also evaluated[^entra-ca-agents] | Full user set | Full user set | `SigninLogs`[^tbl-signinlogs] |
| With its own identity | The agent identity | `All agent identities`, `Select agent identities`, a blueprint, an attribute | One: `Agent risk (Preview)`[^entra-ca-target] | One: `Block access`[^entra-ca-target] | `AADServicePrincipalSignInLogs`[^tbl-sp-signinlogs] |
| As a user, own account | The agent's user account | `All agent users (Preview)` or `Select agent users (Preview)` | Five: `Agent risk (Preview)`, `Agent execution environments (Preview)`, `Device platforms`, `Filter for devices`, `Network`[^entra-ca-target] | Three: `Block access`, `Require device to be marked as compliant`, `Require compliant network`[^entra-ca-agent-user] | `SigninLogs`,[^tbl-signinlogs] `AADNonInteractiveUserSignInLogs`[^tbl-nonint-signinlogs] |

The `idtyp` claim alone does not separate a human user from an agent's user account; `xms_sub_fct` does, `11` for an agent identity and `13` for an agent user.[^entra-agent-claims]

```mermaid
flowchart LR
  U["Signed-in user in on-behalf-of flow"] --> UT["Policy targeting Users"]
  AI["Agent identity with its own token"] --> AIT["Policy targeting agent identities"]
  BP["Policy targeting an agent blueprint"] --> AI
  AU["Agent's user account"] --> AUT["Policy targeting agent users"]
  AIT -. "does not reach" .-> AU
  UT -. "does not reach" .-> AU
  BP -. "does not reach" .-> AU
```

*D21.2 — Token subjects and the targets that cover them. Dashed edges are documented gaps.*

Human controls do not substitute. Microsoft says the grants built for people — a compliant-device check, multifactor authentication, a terms-of-use prompt — break against an agent because nobody is there to answer them,[^agent-architecture] and tells administrators to write agent-specific policies around identity filters, risk signals and named locations.[^best-practices-agent-id]

## 21.3 Targeting agents at scale

**The enhanced object picker.** Its exclusion step offers the `All`, `Agent blueprint principals` and `Agent identities` tabs, so one list can mix blueprints and individual identities.[^entra-ca-autonomous]

**Blueprint targeting.** A policy targeting a blueprint applies to every agent identity created from it, including later ones.[^entra-ca-agents] On Copilot Studio it covers all of them, because every app-based agent there is a child of one tenant-wide, Microsoft-owned blueprint.[^cs-identities] Excluding that blueprint allow-lists every such agent in the tenant, acting against it is a tenant-wide outage, and the only targeted control left is the individual identity. Microsoft's agent-user article instead assigns the policy to agents or their blueprint,[^entra-ca-agent-user] contradicting the boundary above; this guide follows the stricter reading, and no card settles the conflict — verify it in your own tenant.

**Custom security attributes.** Microsoft suggests organization-wide attributes such as `Environment`, `Department` or `DataSensitivity`.[^best-practices-agent-id] [Chapter 10](/guides/agent-365/admin-roles-privileged-access) P10.3 builds the set under `Attribute Definition Administrator`, within 500 definitions and 500 sets per tenant, 100 predefined values per definition, 64-character values and 50 per object.[^csa-overview] The `Attribute Assignment Administrator` role predates Agent ID and is documented against users and service principals, so its reach over agent identities is unstated;[^csa-overview] the Agent 365 AI admin cannot do this work at all.[^a365-policy-templates]

## 21.4 Agent identity policies [Preview]

An agent identity holding its own token has one condition and one control: `Agent risk (Preview)`, the only condition available when a policy targets all or selected agent identities, and `Block access`, because no interactive remediation is possible.[^entra-ca-target]

Microsoft's guidance is a block policy excluding approved agent identities or blueprints, started in report-only so the effect can be reviewed before enforcement.[^entra-ca-autonomous] P21.3 has the steps; the exclusion list is the allow-list, so adding an agent is a policy edit and an audit record. The second policy blocks on risk (P21.4), as Microsoft's own baseline does with Microsoft Managed Policies blocking high-risk agents.[^security-for-ai]

## 21.5 Agent user policies [Preview]

An agent's user account gets five conditions and three controls; P21.5 builds a risk block, a compliant-device requirement and a compliant-network requirement.[^entra-ca-agent-user] The same page also summarizes that blocking is the only option while its own procedures configure both requirements;[^entra-ca-agent-user] this guide follows the procedures.

**The `Agent execution environments (Preview)` condition carries the most risk of omission.** It scopes a policy to sessions starting from an endpoint — `All agent user sessions` or `Agent user sessions initiated from endpoints` — and is one of the conditions that exist only when the policy targets agents' user accounts, not agent identities or blueprints.[^entra-ca-target] **Without it, a device-compliance policy blocks agents running in cloud infrastructure with no path to compliance**, because a cloud-run agent has no device to check.[^entra-ca-target][^entra-ca-agent-user] Compliance also requires Intune enrollment, supported today only on Windows 365 Cloud PCs for Agents.[^entra-ca-agent-user]

Three nearby surfaces are easy to merge, and [Chapter 13](/guides/agent-365/device-network-azure-foundations) owns the first two. An Intune compliance setting Microsoft lists as in development (Announced; Learn, 2026-11-30) marks a device noncompliant when prohibited local AI agents such as OpenClaw are found;[^intune-in-development] that changes a *device's* state, read when the *human* on it requests a token, and neither raises agent risk nor blocks the agent's token. Shadow AI detection and blocking shipped in parts: the `Local AI Agent` properties category (No label; Learn, 2026-07-01),[^intune-properties] `Local AI Agent Baseline - OpenClaw` (Preview; Learn, 2026-05-29),[^intune-openclaw] and Device Query.[^intune-whats-new] Agent 365's own local-agent block is the third, taking 15 minutes to 8 hours to apply.[^a365-local-agents]

## 21.6 Risky agents and Dynamic agent risk [Preview]

Risky agents (Preview; Learn, 2026-12-09) presents Dynamic agent risk (Preview; Learn, 2026-12-09), correlating Entra ID Protection, Microsoft Defender and Microsoft Purview signals across three dimensions: exposure risk from configuration, blast radius from what an attacker could reach, and runtime risk from alerts. It requires Microsoft 365 E7.[^entra-idp-agents]

Nothing reaches high overall risk on configuration alone: runtime activity has to reach medium or high, or an administrator has to confirm compromise, and without one an agent stops at medium however exposed it is.[^entra-idp-agents] A learning-mode period also suppresses behavioral alerts for agents with too little activity history, except Early life malicious activity.[^entra-idp-agents]

**T21.3 — Dynamic agent risk coverage by agent type**[^entra-idp-agents]

| Agent type | Overall | Exposure | Runtime | Blast radius |
|---|---|---|---|---|
| Acting under their own identity | Assessed | Assessed | Assessed | Assessed |
| Local agents on Windows devices | Per instance | Per instance | Per instance | Per instance |
| Acting on behalf of a user | No | Assessed | No | Assessed |
| Cloud agents outside the Microsoft cloud | Not supported | Not supported | Not supported | Not supported |
| Local agents on non-Windows devices | No | Assessed | No | Assessed |

Entra ID Protection adds eight detections keyed by `riskEventType` (`adminConfirmedAgentCompromised`, `earlyLifeMaliciousActivity`, `entraDirectoryReconnaissance`, `failedAccessAttempt`, `threatIntelligenceAccount`, `signInSpike`, `suspiciousCredentialUsage`, `unfamiliarResourceAccess`), all calculated offline and applying to autonomous activity; in on-behalf-of flows the risky activity raises the user's risk instead.[^entra-idp-agents] The 2026-11-06 management page lists six of them,[^entra-manage-agents] and this guide follows the newer page.

The report offers four response actions: confirm compromise, disable, dismiss risk and confirm safe.[^entra-idp-agents] A `Security Administrator` can confirm compromise, confirm safe and dismiss risk;[^entra-idp-agents] disabling needs `Agent ID Administrator`.[^disable-agents] `Confirm compromise` raises overall risk to High pending resolution, and such an agent is blocked where a policy blocks on high agent risk.[^entra-idp-agents][^entra-manage-agents] Dismissal is not symmetric: `Dismiss risk` clears all risk, but only exposure indicators stay cleared — similar runtime risk can be flagged again.[^entra-idp-agents]

Three places hold the data, which matters for [Chapter 11](/guides/agent-365/evidence-logging-audit-retention): the report at **ID Protection** > **Risky agents**; the Graph beta endpoints `/identityProtection/riskyAgents` and `/identityProtection/agentRiskDetections`,[^entra-idp-agents] over a `riskyAgent` resource whose methods are dismiss, confirm compromised and confirm safe;[^graph-riskyagent] and the export categories `RiskyAgents` and `AgentRiskEvents`, landing in `AADRiskyAgents` and `AADAgentRiskEvents`.[^export-risk-data][^tbl-riskyagents][^tbl-agentriskevents] Some detail reaches neither,[^entra-idp-agents] so the report stays the authority and exported rows the durable evidence. Detections stay viewable for 90 days,[^entra-manage-agents] and Defender warns that `N/A` is not an absence of risk.[^def-posture] The compounding also applies to policies written before it, so a threshold that caught a few agents may now catch many; Microsoft asks administrators to re-read the effect in report-only.[^entra-idp-agents]

## 21.7 Policy plans [Preview] and the Optimization Agent

Conditional Access policy plans (Preview; Learn, 2026-11-05) group related rules under shared assignments and conditions, with up to 100 rules per plan and 100 plans per tenant. Identity type must be consistent in shared conditions: a plan cannot target both users and agents at the plan level, and Microsoft's workaround is to leave identity to the rules, so one rule targets users and another agents inside the same plan. A plan-level exclusion can never be overridden or removed by a rule, so such exclusions accumulate privilege rather than constrain it. Each rule is evaluated independently and appears separately in the sign-in logs.[^ca-policy-plans]

The Conditional Access Optimization Agent (No label; Learn, 2026-06-23) needs at least Entra ID P1 and security compute units, one billed monthly even when none is consumed. Three suggestions touch this chapter: a risky-agents policy and agent-assisted flows (preview), both needing Entra ID P2, and least-privileged access for agent identities (preview), which recommends removing unused or overly broad Graph permissions rather than writing policy. Every policy it suggests is created in report-only mode.[^ca-optimization] Microsoft lists it among the experiences that might fail when agent identities are disabled,[^disable-agents] so the tool that proposes policy sits inside the blast radius of 21.8.

## 21.8 Kill switches, token afterlife and blast radius

A disable in the Entra admin center reaches one named object; a Conditional Access policy reaches a whole class of identity at the token and edits no object.[^disable-agents] The policies do not stop creation: existing and new agent identities stop authenticating, but new ones keep appearing.[^disable-agents] Disabling a blueprint does stop new agent identities being created from it.[^entra-manage-agents] Otherwise the creation control is removing permissions and roles ([Chapter 10](/guides/agent-365/admin-roles-privileged-access)).

**T21.4 — Kill switches by scope, reversibility, latency and evidence**

| Switch | Scope | Reversible | Latency | Evidence |
|---|---|---|---|---|
| `Disable` an agent identity | One object | Yes; re-enabling restores token issuance[^entra-manage-agents] | (unclear); see below | Audit log; agent sign-in logs[^entra-agent-logs] |
| `Disable` a blueprint | It, its children and any new child.[^entra-manage-agents] On Copilot Studio: every app-based agent in the tenant[^cs-identities] | Yes | (unclear) | Audit log |
| `Disable in all tenants` | Child identities in other tenants[^disable-agents] | Yes, cross-tenant | (unclear) | Audit log |
| "Policy 1: Block agent identity authentication" | All agent identities | Toggle `Off` | Next issue or refresh | Sign-in log names it |
| "Policy 2: Block agent's user account authentication" | All agent users | Toggle `Off` | Next issue or refresh | Sign-in log names it |
| "Policy 3: Block users signing into agents" | Users reaching `All agent resources`, never enumerated (unclear)[^entra-ca-target] | Toggle `Off` | Next issue or refresh | Sign-in log names it |
| Any of these against a Foundry agent created before 2026-10-23 16:00 UTC | None: a legacy exception bypasses Entra-state enforcement, with no published end[^foundry-entra-admin] | n/a | Effective state up to 10 minutes[^foundry-entra-admin] | Foundry, not Entra |

Microsoft warns that a tenant-wide disable can break running agents, reduce what its own products do, and send teams back to ordinary service principals,[^entra-manage-agents] naming Copilot Studio agents, Security Copilot scenario agents and the Optimization Agent; a multi-tenant blueprint disabled everywhere can make related agents in other tenants fail.[^disable-agents]

**A disable is not instant.** Policy is evaluated at token issue and refresh,[^entra-ca-agents] so a token already in an agent's hands works until it expires: 1 hour by default without CAE-capable clients, up to 28 hours in a CAE session, with critical-event propagation up to 15 minutes where CAE applies.[^ca-cae] That page does not mention agents, and none states that disabling an agent emits a CAE event. **Author's inference:** plan a tenant hold on those lifetimes, worst case 28 hours, and treat anything faster as unproven. AT-21.6 would narrow it; CM Q1 stays open.

The code to look for is `AADSTS53003`, BlockedByConditionalAccess,[^aadsts-codes] with `53000` for a non-compliant device.[^ca-troubleshoot] The Agent ID error-code page documents Graph object errors and no Conditional Access code,[^entra-error-codes] so nothing agent-specific exists to filter on, and a Copilot Studio record can land in several sign-in categories depending on who made the request.[^cs-conditional-access]

## Procedure cards

Each card is a procedure to run; none has been run. P21.1, P21.2, P21.6, then P21.3 is this guide's recommended order, because Microsoft documents the parts and not the sequence.

### P21.1 — Inventory the agents that already request tokens

**Owner role (least privilege):** `Security Reader` for policies,[^ca-overview] `Reports Reader` for logs.[^entra-agent-logs] **Day 0.** **Needs:** logs streaming to the Chapter 11 workspace. **Status:** sign-in log agent filters (No label; Learn, 2026-11-06).[^entra-manage-agents] **Verified on:** 2026-12-10, sources only. *Lab status: Not yet run.*

1. List existing policies; record which target `Users`.[^entra-ca-agents]
2. **Entra ID** > **Monitoring & health** > **Sign-in logs**; filter **Is Agent** = `Yes`, then split by **Agent type**: `Agent ID user`, `Agent Identity`, `Agent Identity Blueprint`, `Not Agentic`.[^entra-manage-agents]
3. Run the query across all four sign-in log types.[^entra-agent-logs][^tbl-signinlogs][^tbl-nonint-signinlogs][^tbl-sp-signinlogs][^az-mi-signins]

```kql
// Agent sign-ins by Conditional Access outcome, last 7 days.
// Every table and column is on its Microsoft Learn schema page (2026-08-27).
// Filter on the agent type, not on presence: non-agent sign-ins also carry
// the Agent attribute, with the value notAgentic. Agent is dynamic on
// SigninLogs and string on the other three, so one expression cannot serve all.
SigninLogs
| where TimeGenerated > ago(7d) and tostring(Agent.agentType) !in ("", "notAgentic")
| summarize Requests = count() by ConditionalAccessStatus, ResourceDisplayName
| union (
    AADNonInteractiveUserSignInLogs
    | where TimeGenerated > ago(7d) and isnotempty(Agent) and Agent !has "notAgentic"
    | summarize Requests = count() by ConditionalAccessStatus, ResourceDisplayName
), (
    AADServicePrincipalSignInLogs
    | where TimeGenerated > ago(7d) and isnotempty(Agent) and Agent !has "notAgentic"
    | summarize Requests = count() by ConditionalAccessStatus, ResourceDisplayName
), (
    AADManagedIdentitySignInLogs
    | where TimeGenerated > ago(7d) and isnotempty(Agent) and Agent !has "notAgentic"
    | summarize Requests = count() by ConditionalAccessStatus, ResourceDisplayName
)
| order by Requests desc
```

A zero count on any leg proves nothing on its own. Confirm the category streams (Chapter 11) and that security defaults are off before reading silence as safety.

**Rollback:** none; read-only. **Evidence:** agent principals, types and resources, filed with the Chapter 11 evidence set. **Test:** AT-21.1.

### P21.2 — Settle which attribute a policy filters on

**Owner role (least privilege):** `Attribute Assignment Administrator`, assigned at attribute-set scope by a `Privileged Role Administrator`.[^csa-overview] **Day 0.** **Needs:** P21.1, and [Chapter 10](/guides/agent-365/admin-roles-privileged-access) P10.3, which builds the set. **Status:** attributes as targeting keys (No label; Learn, 2024-10-28).[^csa-overview] **Verified on:** 2026-12-10, sources only. *Lab status: Not yet run.*

1. Pick the attribute P21.3 filters on; reconcile its name with P10.3.[^best-practices-agent-id]
2. Assign a value to every agent identity P21.1 found, within 50 attributes per object and 64-character values.[^csa-overview]
3. List the agents carrying no value: `Select agent identities` does not reach them.[^entra-ca-target]

**Rollback:** partial; values come off, a definition deactivates.[^entra-csa-add] **Evidence:** an audit entry per assignment, plus the no-value list. **Test:** P21.3's attribute variant, read by AT-21.1.

### P21.3 — Allow-list policy for agent identities

**Owner role (least privilege):** `Conditional Access Administrator`. **Day 1.** **Needs:** P21.1, P21.2, P21.6. **Status:** Conditional Access for agents (No label; Learn, 2026-07-31); the assignment blade prints `(Preview)`.[^entra-ca-target] **Verified on:** 2026-12-10, sources only. *Lab status: Not yet run.*

1. **Conditional Access** > **Policies** > **New policy** > **Assignments** > **Users, agents or workload identities** > `Agents`; include `All agent identities`.
2. **Exclude** > `Select individual agent identities`, across the `All`, `Agent blueprint principals` and `Agent identities` tabs.[^entra-ca-autonomous] On Copilot Studio exclude identities, never the blueprint principal, which allow-lists every app-based agent in the tenant (21.3).[^cs-identities]
3. **Target resources** > `All resources (formerly 'All cloud apps')` — every resource protected by Entra ID, which leaves out any tool with no enterprise application.[^entra-ca-target]
4. **Grant** > `Block`; **Enable policy** = `Report-only`; create.
5. **Optional attribute variant:** the same policy with **Include** = `Select agent identities`, chosen by the P21.2 attribute.[^entra-ca-target]
6. After the review gate — a named reviewer reading the sign-in logs, not the impact view[^ca-report-only] — a separate step sets `On`.

**Rollback:** toggle to `Off`; the object and its history survive. **Evidence:** the policy object, its audit entry, `Report-only:` rows. **Test:** AT-21.1.

### P21.4 — Agent-risk block for agent identities

**Owner role (least privilege):** `Conditional Access Administrator`.[^entra-idp-agents] **Day 1.** **Needs:** P21.3, and P21.6 before this card so the report-only window leaves durable rows; on the pairing path `Microsoft Entra ID P2 or Microsoft 365 E5`.[^entra-ca-autonomous] **Status:** `Agent risk` (Preview; Learn, 2026-07-31);[^entra-ca-target] Dynamic agent risk (Preview; Learn, 2026-12-09).[^entra-idp-agents] **Verified on:** 2026-12-10, sources only. *Lab status: Not yet run.*

1. Create a policy, or start from `https://aka.ms/CreateAgentRiskPolicy`.[^entra-idp-agents]
2. Include `All agent identities`; under **Conditions** configure `Agent risk (Preview)` and select `High`, which Microsoft recommends while saying the right level differs by organization.[^entra-ca-autonomous]
3. Decide whether to add `Medium`, which the same blade offers.[^entra-ca-target] `High` alone misses an agent whose risk is only exposure and blast radius, since those stop at medium (21.6); `Medium` widens the blocked set to agents nothing has attacked.
4. Grant `Block`; **Enable policy** = `Report-only`; hold it there across a full re-evaluation cycle, since changes are picked up a few times a day.[^entra-idp-agents]
5. After the review gate, a separate step: move to `On`.[^entra-idp-agents]

**Rollback:** toggle to `Off`. **Evidence:** the policy object, `Report-only:` rows, `AADRiskyAgents` rows for agents it would have blocked. **Test:** AT-21.6.

### P21.5 — The three agent-user policies

**Owner role (least privilege):** `Conditional Access Administrator`. **Day 1.** **Needs:** agent user accounts from Chapter 18; for (a) on the pairing path `Microsoft Entra ID P2 or Microsoft 365 E5`;[^entra-ca-autonomous] for (b) an Intune-enrolled Windows 365 Cloud PC for Agents (Chapter 31, planned); for (c) the same plus a Global Secure Access client ([Chapter 13](/guides/agent-365/device-network-azure-foundations)). **Status:** agent user targeting (Preview; Learn, 2026-07-31).[^entra-ca-agent-user] **Verified on:** 2026-12-10, sources only. *Lab status: Not yet run.*

All three include `All agent users (Preview)` with resources `All resources (formerly 'All cloud apps')`, and end at `Report-only`.

1. **(a) Block risky agent users.** `Agent risk (Preview)`; select `Medium` and `High`; grant `Block`.
2. Before (b), confirm the Cloud PC is enrolled and has reported a compliance state; a device with no reported state is not a non-compliant one.
3. **(b) Require a compliant device.** Under **Conditions** configure `Agent execution environments (Preview)`, include `Agent user sessions initiated from endpoints`; grant `Require device to be marked as compliant`.
4. **(c) Require a compliant network.** Same condition; grant `Require compliant network`.
5. Microsoft publishes no compliance-evaluation window for a Cloud PC for Agents (unclear); the nearest documented figure is the 15 minutes to 8 hours its local-agent block takes through Intune, a different control.[^a365-local-agents] **Author's inference:** plan to that envelope; a sooner read proves nothing.
6. After the review gate, a separate step: move each to `On`, one at a time.

**Do not enable (b) or (c) without the execution-environment condition**, or cloud-hosted agents are blocked with no path to compliance; agents not on a device are then excluded from evaluation rather than blocked.[^entra-ca-agent-user][^entra-ca-target]

**Rollback:** toggle each to `Off`. **Evidence:** three policy objects, `Report-only:` rows per policy. **Test:** AT-21.3, AT-21.5.

### P21.6 — Export agent risk to the evidence store

**Owner role (least privilege):** `Security Administrator`, least privileged for tenant diagnostic settings.[^export-risk-data] **Day 0, before any risk policy.** **Needs:** the Chapter 11 workspace. **Status:** risk data export (No label; Learn, 2025-09-30).[^export-risk-data] **Verified on:** 2026-12-10, sources only. *Lab status: Not yet run.*

1. Open the Entra diagnostic settings; add one, or edit the setting Chapter 11 created.
2. Select the `RiskyAgents` and `AgentRiskEvents` categories; send them to that workspace.[^export-risk-data]
3. Wait about 15 minutes before expecting rows. The workspace holds data only from the moment streaming starts.[^export-risk-data]

**Rollback:** remove the two categories; rows already written stay for the workspace retention. **Evidence:** the `AADRiskyAgents` and `AADAgentRiskEvents` tables. **Test:** AT-21.6.

### P21.7 — Prepare, do not arm, the kill switches

**Owner role (least privilege):** `Conditional Access Administrator` for the policies, `Agent ID Administrator` for the object-scoped disables.[^disable-agents] **Day 1.** **Needs:** P21.1, so the blast radius is known first. **Status:** kill-switch templates and disable paths (No label; Learn, 2026-11-05).[^disable-agents] **Verified on:** 2026-12-10, sources only. *Lab status: Not yet run.*

Policies 1 and 3 exclude `None`; Microsoft's Policy 2 procedure states no exclusion.[^disable-agents] Put the emergency-access account in every Exclude list first — the author's design, not Microsoft's step. All three end at `Report-only`.

1. **Policy 1: Block agent identity authentication** — include `All agent identities`; resources `All resources (formerly 'All cloud apps')`; grant `Block`.
2. **Policy 2: Block agent's user account authentication** — **Include** > `Select agents` > `agents acting as users` > `All agents acting as users`; same resources; grant `Block access`.[^disable-agents]
3. **Policy 3: Block users signing into agents** — include `All users`; resources `All agent resources`. Microsoft never enumerates that set, so size it from P21.1 and treat the result as a floor.[^entra-ca-target]
4. Record the object-scoped paths: **Entra ID** > **Agents** > **Agent identities** > `Disable`; the same under **Agent blueprints**; and the blueprint `Disable` menu > `Disable in all tenants`.[^disable-agents]
5. Record who may move each switch and what approval it needs.

**No step here moves a policy to `On`**, because arming a kill switch in advance makes the preparation the outage. Portal wording differs by article: the agent-user include is `All agent users (Preview)`[^entra-ca-target] or `All agents acting as users`.[^disable-agents]

**Rollback:** toggle to `Off`; re-enable any disabled object. **Evidence:** three policy objects at `Report-only`, plus the runbook. **Test:** AT-21.2.

## Acceptance-test cards

Each card is a test to run; the lab has run none. Retention is the Chapter 11 workspace retention. Two conventions are the author's design: a card that enforces uses a throwaway policy scoped to the test subject alone,[^entra-ca-target] so no test is the production cutover; and an exclusion is a carve-out inside a control, checked in the control step, while a bypass leg names a route the control cannot reach.

### AT-21.1 — A report-only policy records a decision without changing one

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| An agent identity **not** excluded by P21.3 takes a token it may have | Enable P21.3 at `Report-only`; in the same step check the carve-out, where an excluded identity gives `Report-only: Not applied`[^ca-report-only] | `Report-only: Failure` naming the policy, the request still succeeding[^ca-report-only] | Sign-in logs, Conditional Access tab; `AADServicePrincipalSignInLogs`[^tbl-sp-signinlogs] | An API-key call by the same agent succeeds, outside the token pipeline[^entra-ca-agents] | Toggle `Off` |

*Lab status: Not yet run.* Name two identities first; one on both legs reads `Not applied` twice and proves nothing.

### AT-21.2 — An enforced block is visible and attributable to a named policy

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| The same identity succeeding under P21.3 at `Report-only` | Move a throwaway copy of P21.3 to `On`, **Include** `Select agent identities` naming only the test agent;[^entra-ca-target] P21.3 stays at `Report-only` | The request fails and the event names the policy; `AADSTS53003` is the general code[^aadsts-codes] | Sign-in logs on **Is Agent** = `Yes`; for Copilot Studio, **App registrations** > **Essentials** > **Managed application in local directory**[^cs-conditional-access] | Two routes it cannot reach: an API-key call, and an on-behalf-of request under the agent-identity policy[^entra-ca-agents] | Delete the copy from a second admin session |

*Lab status: Not yet run.* [Chapter 5](/guides/agent-365/acceptance-test-method) requires both routes: the evidence is no token issued, not no call made.

### AT-21.3 — A policy targeting `All users` does not protect an agent user account

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| An agent user account gets a token normally | A block policy: **Include** `All users`, **Exclude** the emergency-access account, **Target resources** > `Select resources` naming only the resource that agent user requests. Set `On` for that policy alone | The request succeeds and the user-targeted policy shows as not applied. Record the policy name and identifier, the result and the agent type | The agent user's sign-in event, Conditional Access tab; cross-check `AADNonInteractiveUserSignInLogs`[^tbl-nonint-signinlogs] | The same request under an `All agent users (Preview)` policy is blocked[^entra-ca-agent-user] | Delete it from a second admin session held open throughout |

*Lab status: Not yet run.* The chapter's most expensive assumption: a control narrative claiming agent coverage from a tenant-wide user policy is wrong.[^entra-ca-agents] Never run it with `All resources`, which locks out the administrator running it.[^ca-troubleshoot]

### AT-21.4 — Group membership does not scope an agent-user policy

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| The agent user is in an Entra group; these accounts join groups, dynamic ones included, but not role-assignable groups[^entra-agent-users] | A policy: **Include** `All agent users (Preview)`, **Exclude** that group. Show first that it applies with no exclusion, so the exclusion is the only variable | The exclusion does not take effect. Record both halves: membership in the directory, and an event showing it was not honored | The sign-in event's Conditional Access tab, beside the group membership | The same policy scoped with `Select agent users (Preview)` takes effect | Remove the test policy |

*Lab status: Not yet run.*

### AT-21.5 — The execution-environment condition excludes cloud agents instead of blocking them

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| One agent user on an Intune-enrolled Cloud PC for Agents, one agent in cloud infrastructure with no device | P21.5(b) with `Agent user sessions initiated from endpoints` | The endpoint agent is evaluated; the cloud agent is excluded rather than blocked[^entra-ca-target] | Sign-in logs for both agent users | Without the condition the cloud agent is blocked with no path to compliance; run that leg at `Report-only`[^entra-ca-agent-user] | Toggle `Off` |

*Lab status: Not yet run.* Read nothing before P21.5 step 5's inferred envelope closes.

### AT-21.6 — `Confirm compromise` raises risk and a risk policy reacts

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A disposable agent identity at low risk, under a throwaway copy of P21.4 scoped to it alone and set `On`[^entra-ca-target] | A `Security Administrator` applies `Confirm compromise` in **ID Protection** > **Risky agents**[^entra-idp-agents] | Risk goes to High and the next token request is blocked;[^entra-manage-agents] the issued token works until it expires[^ca-cae] | The report; after 15 minutes or more, `AADRiskyAgents` rows with `RiskState` = `confirmedCompromised`[^export-risk-data][^tbl-riskyagents] | An API-key call by the same agent keeps working, never reaching token issuance[^entra-ca-agents] | `Confirm safe`, or `Dismiss risk` knowing runtime risk can return while exposure indicators will not[^entra-idp-agents] |

*Lab status: Not yet run.* The only direct read on CM Q1. An empty result is not evidence the confirmation failed: the export carries nothing from before it was switched on.[^export-risk-data]

## Rollback and blast radius

The undo order is the author's design: Microsoft documents each undo and no sequence. It is not a strict reverse of the build, because the diagnostic setting comes off last so the rollback itself is captured.

1. **Move every enforced policy to `Report-only`, then `Off`.** Object, identifier and audit history survive the undo.
2. **Re-enable any disabled agent object.** Re-enabling at any scope restores access and token issuance.[^entra-manage-agents] One disabled with `Disable in all tenants` comes back with its cross-tenant consequences.[^disable-agents]
3. **Remove the P21.2 attribute values.** A definition deactivates rather than deletes, so the scheme stays.[^entra-csa-add]
4. **Remove the diagnostic categories last.**

What stays broken: rows never exported cannot be recovered,[^export-risk-data] agents that failed during an enforced window may have left partial work downstream, a team that rebuilt a blocked agent as a plain service principal has left the agent policy scope,[^entra-manage-agents] and exposure indicators cleared with `Dismiss risk` are not flagged again.[^entra-idp-agents] Foundry agents created before 2026-10-23 16:00 UTC were never stopped by any of this.[^foundry-entra-admin]

## What this chapter does not cover

- **Whether continuous access evaluation reaches agents (CM Q1, gap B9).** Microsoft's CAE page does not mention agents.[^ca-cae] Open; AT-21.6 is the read.
- **An agent-specific Conditional Access error code (CM Q2).** Microsoft names no agent variant of `AADSTS53003`.[^entra-error-codes] Open.
- **Scripting these policies.** The documented `conditionalAccessPolicy` resource carries `conditions`, `grantControls`, `sessionControls` and a `state`, and no agent properties.[^graph-ca-policy] The kill-switch article's **Microsoft Graph API** tabs render client-side and could not be read,[^disable-agents] so that path is unverified rather than absent.
- **The custom-security-attribute walkthrough**, which also renders client-side.
- **Whether `All agent resources` is enumerable**, which bounds Policy 3's blast radius.[^entra-ca-target]
- **Sizing impact before traffic happens**: report-only records only requests that occur, and **Policy impact (preview)** is scoped to interactive sign-ins.[^ca-report-only]
- **Enforcement past the token**: [Chapter 24](/guides/agent-365/tool-gateways) for gateways, [Appendix M](/guides/agent-365/integration-matrix) for per-service wiring, [Chapter 5](/guides/agent-365/acceptance-test-method) for the test method.
- **The agent lifecycle inactivity window.** [Appendix M](/guides/agent-365/integration-matrix) M.5 carries the figures; the lifecycle chapter (planned) owns the conflict.

## How this chapter was made

The chapter was researched and drafted with AI assistance from Microsoft documentation re-read on 2026-12-10, every product statement checked against the dated page cited beside it. Sequences Microsoft does not publish are marked as the order this guide recommends, and envelopes beyond the documentation are the author's inference. Dates on Learn can lag a page's body, one page here changed without its date moving, and the author reviews each chapter before release.
## Sources

[^entra-ca-agents]: Microsoft Learn, "Conditional Access for agents" (last updated 2026-07-31; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id>
[^entra-ca-target]: Microsoft Learn, "Target agent identities in Microsoft Entra Conditional Access policies" (last updated 2026-07-31; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities>
[^entra-ca-autonomous]: Microsoft Learn, "Secure autonomous agents with Conditional Access" (last updated 2026-07-31; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents>
[^entra-ca-agent-user]: Microsoft Learn, "Secure agents that act as users with Conditional Access" (last updated 2026-07-31; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-agent-user>
[^ca-overview]: Microsoft Learn, "What is Conditional Access?" (last updated 2026-04-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview>
[^ca-report-only]: Microsoft Learn, "Analyze Conditional Access Policy Impact" (last updated 2026-06-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-report-only>
[^ca-cae]: Microsoft Learn, "Continuous access evaluation" (last updated 2026-04-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-continuous-access-evaluation>
[^ca-troubleshoot]: Microsoft Learn, "Troubleshoot sign-in problems with Conditional Access" (last updated 2026-03-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/troubleshoot-conditional-access>
[^ca-policy-plans]: Microsoft Learn, "What are Microsoft Entra Conditional Access policy plans? (preview)" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-conditional-access-policy-plans>
[^ca-optimization]: Microsoft Learn, "Microsoft Entra Conditional Access Optimization Agent" (last updated 2026-06-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-optimization>
[^entra-idp-agents]: Microsoft Learn, "Risky agents (preview)" (last updated 2026-12-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents>
[^export-risk-data]: Microsoft Learn, "How To: Export risk data" (last updated 2025-09-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-protection/howto-export-risk-data>
[^def-posture]: Microsoft Learn, "Understand AI agent risk in Microsoft Defender" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment>
[^graph-riskyagent]: Microsoft Learn, "riskyAgent resource type" (last updated 2025-11-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/graph/api/resources/riskyagent>
[^tbl-riskyagents]: Microsoft Learn, "AADRiskyAgents" (last updated 2026-07-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadriskyagents>
[^tbl-agentriskevents]: Microsoft Learn, "AADAgentRiskEvents" (last updated 2026-07-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadagentriskevents>
[^disable-agents]: Microsoft Learn, "Disable agent identities in your tenant" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities>
[^entra-manage-agents]: Microsoft Learn, "Manage agent identities in your organization" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin>
[^best-practices-agent-id]: Microsoft Learn, "Best practices for Microsoft Entra Agent ID" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/best-practices-agent-id>
[^entra-agent-users]: Microsoft Learn, "The agent's user account in Microsoft Entra Agent ID" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-users>
[^entra-agent-logs]: Microsoft Learn, "Microsoft Entra Agent ID logs" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents>
[^agent-architecture]: Microsoft Learn, "Plan your agent identity architecture" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/how-to-plan-agent-identity-architecture>
[^entra-agent-claims]: Microsoft Learn, "Token claims reference for agents" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-token-claims>
[^security-for-ai]: Microsoft Learn, "Microsoft Entra security for AI overview" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/security-for-ai-overview>
[^entra-error-codes]: Microsoft Learn, "Microsoft agent identity platform error codes" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/error-codes>
[^csa-overview]: Microsoft Learn, "What are custom security attributes in Microsoft Entra ID?" (last updated 2024-10-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/fundamentals/custom-security-attributes-overview>
[^entra-csa-add]: Microsoft Learn, "Add or deactivate custom security attribute definitions in Microsoft Entra ID" (last updated 2025-05-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/fundamentals/custom-security-attributes-add>
[^aadsts-codes]: Microsoft Learn, "Microsoft Entra authentication and authorization error codes" (last updated 2025-02-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity-platform/reference-error-codes>
[^graph-ca-policy]: Microsoft Learn, "conditionalAccessPolicy resource type" (last updated 2024-07-22; accessed 2026-12-10). <https://learn.microsoft.com/en-us/graph/api/resources/conditionalaccesspolicy>
[^tbl-signinlogs]: Microsoft Learn, "SigninLogs" (last updated 2026-08-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs>
[^tbl-sp-signinlogs]: Microsoft Learn, "AADServicePrincipalSignInLogs" (last updated 2026-08-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadserviceprincipalsigninlogs>
[^az-mi-signins]: Microsoft Learn, "AADManagedIdentitySignInLogs" (last updated 2026-08-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadmanagedidentitysigninlogs>
[^tbl-nonint-signinlogs]: Microsoft Learn, "AADNonInteractiveUserSignInLogs" (last updated 2026-08-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadnoninteractiveusersigninlogs>
[^foundry-entra-admin]: Microsoft Learn, "Manage Microsoft Foundry agent availability as an administrator" (last updated 2026-10-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin>
[^intune-properties]: Microsoft Learn, "Use Intune properties catalog to collect device properties from Windows devices" (last updated 2026-07-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/intune/device-configuration/collect-device-properties>
[^intune-openclaw]: Microsoft Learn, "Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune" (last updated 2026-05-29; accessed 2026-12-10). <https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings>
[^cs-identities]: Microsoft Learn, "Agent identities and authentication for Copilot Studio" (last updated 2026-08-21; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview>
[^cs-conditional-access]: Microsoft Learn, "Troubleshoot Conditional Access policy issues" (last updated 2026-04-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-conditional-access>
[^a365-policy-templates]: Microsoft Learn, "Policy templates" (last updated 2026-07-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template>
[^a365-local-agents]: Microsoft Learn, "Local agents in Microsoft 365 admin center (Preview)" (last updated 2026-09-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local>
[^intune-in-development]: Microsoft Learn, "In development for Microsoft Intune" (last updated 2026-11-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/intune/whats-new/in-development>
[^intune-whats-new]: Microsoft Learn, "What's new in Microsoft Intune" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/intune/whats-new/index>
[^a365-sd]: Microsoft Learn, "Microsoft Agent 365" (last updated 2026-11-18; accessed 2026-12-10). <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>
