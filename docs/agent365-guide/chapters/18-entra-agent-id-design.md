---
title: "Entra Agent ID design by build surface"
slug: "entra-agent-id-design"
part: "Part V. Phase 4: Identify and authorize"
chapter: "18"
order: 18
summary: "Blueprints hold credentials, agent identities hold permissions, and blueprint count is a blast-radius decision, surface by surface."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses:
    - "Microsoft Agent 365 or Microsoft 365 E7 (to extend Entra security features to agents)"
    - "Microsoft Entra ID P1 (Conditional Access for agent identities)"
    - "Agent ID itself is available to all Microsoft Entra customers"
  roles:
    - "Agent ID Administrator"
    - "Agent ID Developer"
    - "AI Administrator"
    - "User Administrator"
    - "Conditional Access Administrator"
    - "Foundry Account Owner (formerly Azure AI Account Owner)"
    - "Foundry User (formerly Azure AI User)"
control_objectives: ["CO2"]
features:
  - name: "Microsoft Entra Agent ID"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
  - name: "Agent identity blueprint"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
  - name: "Agent identity"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
  - name: "Agent identity blueprint instance modes"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint"
    source_date: 2026-11-06
  - name: "Agent token claims"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/agent-token-claims"
    source_date: 2026-11-06
  - name: "Client ID Metadata Documents (CIMD)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/client-id-metadata-documents"
    source_date: 2026-10-30
  - name: "Securing an MCP server with Microsoft Entra ID"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/secure-mcp-server-with-entra-id"
    source_date: 2026-11-05
  - name: "Local agent authentication"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/authenticate-local-agent"
    source_date: 2026-11-05
  - name: "Foundry per-agent blueprint and agent identity"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-identity"
    source_date: 2026-12-09
  - name: "Copilot Studio automatic Entra Agent ID"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview"
    source_date: 2026-08-21
  - name: "AI-guided setup for Agent ID"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/agent-id-ai-guided-setup"
    source_date: 2026-11-05
  - name: "Agent ID design patterns"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/concept-agent-id-design-patterns"
    source_date: 2026-04-03
sources:
  - key: a365-key-concepts
    title: "Microsoft Entra Agent ID key concepts"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/key-concepts"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: a365-agent-identities
    title: "Agent identities in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-identities"
    source_date: 2026-11-03
    accessed: 2026-12-10
  - key: entra-agent-blueprint
    title: "Agent identity blueprints in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: a365-sp
    title: "Agent identities, service principals, and applications"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-service-principals"
    source_date: 2026-11-03
    accessed: 2026-12-10
  - key: a365-what-are
    title: "What are agent identities"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: entra-agent-users
    title: "The agent's user account in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-users"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: entra-agent-claims
    title: "Token claims reference for agents"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-token-claims"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: a365-protocols
    title: "Choose an authentication protocol for an agent"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-oauth-protocols"
    source_date: 2026-11-03
    accessed: 2026-12-10
  - key: a365-creation-channels
    title: "How are agent identities created?"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-id-creation-channels"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: disable-agents
    title: "Disable agent identities in your tenant"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: entra-error-codes
    title: "Microsoft agent identity platform error codes"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/error-codes"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: a365-ai-setup
    title: "AI-guided setup for Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-id-ai-guided-setup"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: a365-design-patterns
    title: "Microsoft Entra Agent ID design patterns"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/concept-agent-id-design-patterns"
    source_date: 2026-04-03
    accessed: 2026-12-10
  - key: a365-cimd
    title: "Client ID Metadata Documents in Microsoft Entra ID (preview)"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/client-id-metadata-documents"
    source_date: 2026-10-30
    accessed: 2026-12-10
  - key: entra-mcp-server
    title: "Secure a Model Context Protocol server with Microsoft Entra ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/secure-mcp-server-with-entra-id"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: a365-local-agent
    title: "Sign in users from a local agent (preview)"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/authenticate-local-agent"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: entra-agentid-whats-new
    title: "What's new in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
    accessed: 2026-12-10
  - key: a365-integrate-cs
    title: "Use Microsoft Entra Agent ID with Copilot Studio"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/integrate-copilot-studio-agent"
    source_date: 2026-10-28
    accessed: 2026-12-10
  - key: a365-integrate-fdy
    title: "Use Microsoft Entra Agent ID with Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/integrate-microsoft-foundry-agent"
    source_date: 2026-10-28
    accessed: 2026-12-10
  - key: a365-integrate-gcp
    title: "Use a Google Cloud workload identity with Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/integrate-google-cloud-agent"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: a365-integrate-aws
    title: "Use an AWS workload identity with Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/integrate-aws-agent"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: entra-bedrock-agent
    title: "Secure an Amazon Bedrock agent with Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/integrate-aws-bedrock-agent"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: a365-integrate-n8n
    title: "Secure an n8n agent with Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/integrate-n8n-agent"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: entra-sidecar-fleet
    title: "Provision agent identities for a fleet with the Auth SDK sidecar"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-provision-agent-identities"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: entra-create-blueprint
    title: "Create an agent identity blueprint"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/create-blueprint"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: a365-deletion
    title: "Agent identity deletion"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/concept-agent-identity-deletion"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: entra-agentid-faq
    title: "Frequently asked questions about Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/faq"
    source_date: 2026-11-13
    accessed: 2026-12-10
  - key: cs-identities
    title: "Agent identities and authentication for Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview"
    source_date: 2026-08-21
    accessed: 2026-12-10
  - key: fdy-agent-identity
    title: "Agent identity concepts in Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-identity"
    source_date: 2026-12-09
    accessed: 2026-12-10
  - key: foundry-entra-admin
    title: "Manage Microsoft Foundry agent availability as an administrator"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
    accessed: 2026-12-10
---
An agent identity blueprint holds the credential. The agent identity made from it holds the permissions and the audit identity.[^a365-sp] A blueprint compromise reaches every identity under it, so blueprint count is a blast-radius decision, taken at design time and, for instance mode, permanently.[^entra-agent-blueprint] This chapter sets out the object model, how each build surface assigns identity, and what the kill switch misses.

> **Evidence status:** every product statement is documented by Microsoft on the dated page cited, read 2026-12-10. Statements labeled the author's design or rule are the author's. Nothing here has been run in the book's lab: every procedure is one to run, and every test card carries *Lab status: Not yet run*.

## What this chapter builds

- A dated **design record per trust boundary**: blueprint count, instance mode, credential type, sponsor (P18.1).
- **Blueprints** with a federated credential and no secret, each with its principal and children (P18.2).
- A **decoded reference token per operating mode** (P18.3).
- A **blast-radius figure per blueprint** (AT-18.4), and a closed self-service path for Client ID Metadata Document (CIMD) clients (P18.4).

## Prerequisites

[Chapter 10](/guides/agent-365/admin-roles-privileged-access) covers the roles and creation controls assumed here; Chapter 17 (planned) produces P18.1's inventory.

Agent ID itself "is available for all Microsoft Entra customers".[^a365-what-are] Extending Entra security features to agents needs **Microsoft Agent 365**: included with **Microsoft 365 E7**, an add-on to **E5/A5/Business Premium** or to **Microsoft Defender Suite** plus **Microsoft Purview Suite**.[^a365-what-are] Conditional Access for agents needs E7, or Agent 365 with at least **Microsoft Entra ID P1** or **Microsoft 365 E3**; the P1-only line on the disable page is conflict **C8** ([Appendix B](/guides/agent-365/status)).[^disable-agents]

Roles by task: `Agent ID Developer` creates blueprints and identities; `Agent ID Administrator`, or `User Administrator` for that step alone, covers agents' user accounts; `AI Administrator` creates identities only.[^a365-creation-channels] Granting Graph permissions is a different role: `Privileged Role Administrator` for application permissions, `Cloud Application Administrator` or `Application Administrator` for delegated ones.[^a365-ai-setup] `Conditional Access Administrator` writes the agent policies.[^disable-agents] Foundry uses `Foundry Account Owner` and `Foundry User`.[^fdy-agent-identity]

Check capacity: `Agent_Directory_QuotaExceeded` fires at 80 percent of the agent-object quota and a separate 95 percent directory threshold, and a principal is capped at 250 creations.[^entra-error-codes][^a365-creation-channels] Set **Users can create agent blueprints** to **No**, or any user can create one without an Agent ID role.[^entra-create-blueprint]

## Order of operations

```mermaid
flowchart TD
  S1["1. Decide the trust boundary and instance mode (P18.1). Nothing is created"]
  S2["2. Create the blueprint: typed endpoint, OData header, identifierUris, sponsor"]
  S3["3. Add the federated identity credential on the blueprint's object ID path"]
  S4["4. Create the blueprint principal explicitly. Fleet blueprints only"]
  S5["5. Create the agent identities against the blueprint's appId"]
  S6["6. Grant permissions: on the principal for a fleet baseline, on each identity for differentiated access"]
  S7["7. Decode one token per operating mode (P18.3)"]
  S8["8. Close the self-service CIMD path, or record the decision not to (P18.4)"]
  S1 --> S2 --> S3 --> S4 --> S5 --> S6 --> S7 --> S8
```

The order is this guide's; Microsoft documents the steps, not their sequence. Two dependencies are documented rather than chosen: identities cannot precede the principal, and omitting the OData header can silently create a standard application.[^a365-ai-setup] Steps 3 and 6 reverse freely; 2, 4 and 5 only by a **permanent** delete, which alone frees quota.[^entra-error-codes] Step 1 does not reverse: `isSingleInstance` is fixed at creation.[^entra-agent-blueprint]

## 18.1 The object model

**The agent identity blueprint** defines authentication settings for one or more agent identities and holds any credential they use; policies applied to it, Conditional Access among them, reach its identities.[^a365-key-concepts][^entra-agent-blueprint] Agent ID as a whole is GA (Learn, 2026-12-06); the construct pages carry no status label.[^entra-agentid-whats-new]

**The blueprint principal** is a multi-instance blueprint's per-tenant service principal. It lets the blueprint obtain app-only Graph tokens, which a blueprint cannot do directly,[^a365-sp] and audit logs record it for blueprint actions. Graph does not create it; single-instance blueprints have none.[^a365-key-concepts][^a365-creation-channels]

**The agent identity** is a single-tenant service principal with an agent subtype whose credentials sit on its blueprint,[^a365-sp][^a365-key-concepts] issued tokens only in its creation tenant.[^a365-agent-identities] It holds the permissions and the audit identity.

**The agent's user account** is an optional Entra user object decorated as an agent, paired 1:1 with an identity, immutably.[^a365-agent-identities][^a365-what-are] It holds no credential, authenticates only with that identity's token, and cannot take privileged roles.[^entra-agent-users]

**D18.1 The object model**

```mermaid
flowchart TD
  BP["Agent identity blueprint: credentials, policies, template"]
  BPP["Blueprint principal: tokens, creation, audit (multi-instance only)"]
  AI["Agent identity: permissions and audit identity, no credentials"]
  AU["Agent's user account: optional, holds no credential"]
  BP -->|"template and credential"| AI
  BP -->|"multi-instance only"| BPP
  BPP -->|"creates and acts for"| AI
  AI -->|"paired, immutable"| AU
```

### Identifiers: the correction that matters most

A client ID identifies an OAuth client or resource; an object ID one directory object in one tenant. The two "aren't interchangeable, even when both are GUIDs".[^a365-key-concepts] Blueprint and Agent ID are **separate directory objects in both instance modes**; single-instance mode shares an OAuth client ID, not an object ID.[^entra-agent-blueprint][^a365-agent-identities]

So a query keying the **blueprint** by an object ID equalling its `appId` returns wrong rows without failing. A fleet agent identity is the opposite: its own `id` and `appId` are the same value.[^entra-sidecar-fleet] Fleet provisioning sets `agentIdentityBlueprintId` to the blueprint's `appId`, and an object ID there returns `AgentIdentity_IncompatibleParentType`; single-instance provisioning and the federated-credential path take the blueprint **object ID**, and a permission grant the agent's **service principal object ID**.[^a365-key-concepts][^entra-error-codes]

## 18.2 One blueprint per trust boundary

Microsoft defines the term and declines to apply it. A trust boundary "refers to the shared risk surface where a single compromise is assumed to affect the entire perimeter", and agents on separate platforms with separate service accounts, secrets and network segments do not share one. Drawing it is a threat-modeling decision Agent ID does not make for you.[^a365-design-patterns]

**One blueprint per trust boundary is this guide's rule**, built on that definition: the blueprint is where a stolen credential lands, so one spanning two risk surfaces merges them.

### Sizing the fleet

Microsoft names three shapes to avoid: an identity per scale-out replica, which adds objects with no audit benefit; one per memory or session context; and per-object identities at high volume, which it calls impractical with directory-level identities today, preferring session identifiers at the application layer.[^a365-design-patterns] Instance mode agrees: it "doesn't count running processes, replicas, or user sessions".[^entra-agent-blueprint]

Instance modes (Preview; Learn, 2026-11-06) carry no service-level agreement, and the choice is immutable: set `isSingleInstance` in the Graph beta API at creation. Public-client agents on devices must be single-instance.[^entra-agent-blueprint]

### Blast radius and the kill switch

Disabling a blueprint stops its identities authenticating,[^entra-agent-blueprint] so its reach is the child count P18.1 records. Two limits bound it. Disabling identities can make dependent experiences — Copilot Studio agents, Security Copilot scenario agents, the Conditional Access Optimization Agent — "fail or fall back to standard service principals that lack agent-specific tracking and controls": a governed agent becomes an ungoverned one that keeps working, which AT-18.4's bypass leg tests for. And Conditional Access stops use, not creation.[^disable-agents]

**The Copilot Studio constraint recurs across this wave.** When the first identity is created in an environment, Copilot Studio adds a Microsoft-owned **Microsoft Copilot Studio agent identity blueprint** and manages it and its credentials.[^a365-integrate-cs] Microsoft does not say whether one exists per tenant or per environment (unclear); this guide plans for the tenant-wide case, the larger blast radius. That blueprint is no trust boundary, as [Chapter 10](/guides/agent-365/admin-roles-privileged-access) and [Chapter 12](/guides/agent-365/tenant-enablement-billing) also state; the only targeted control is the individual identity. The 250-creation cap[^a365-creation-channels] does not apply to a Microsoft-owned blueprint.[^cs-identities]

## 18.3 Where the credential lives

A blueprint may hold federated credentials, certificates and keys, or client secrets.[^a365-agent-identities] Microsoft advises against secrets rather than forbidding them: "Client secrets shouldn't be used as client credentials in production environments for agent identity blueprints due to security risks."[^a365-protocols] Advice, not a limit, so a reviewer must go looking.

For an Azure-hosted agent Microsoft prefers a managed identity trusted through a federated credential on the blueprint.[^a365-sp] Three of its statements are easy to get wrong: the token authenticates the **parent blueprint**, not the agent; the managed identity alone grants no API access; and an Azure CLI sign-in is not a managed identity.[^a365-protocols]

The platform limit sits lower. **Credentials cannot go on an agent identity**: a password returns `PropertyNotCompatibleWithAgentIdentity`,[^a365-ai-setup] the general case `AgentIdentity_CredentialsNotSupported`.[^entra-error-codes]

Foundry shows the chain end to end (No label; Learn, 2026-12-09): its federated credential trusts the first-party application **Azure Machine Learning**, not **Azure Machine Learning Services**, which signs users in to the portal, and with it in place "No client secret or certificate is needed". At stage 4 the audience names the resource accepting the token, not the tool endpoint.[^fdy-agent-identity]

**D18.3 The Foundry credential chain**

```mermaid
flowchart TD
  S1["1. Blueprint authentication: Agent Service presents the blueprint's OAuth credentials"]
  S2["2. Agent identity token issued for the specific agent identity"]
  S3["3. Scoped token requested for the downstream audience"]
  S4["4. Authenticated tool call: resource validates the token and checks RBAC"]
  S1 --> S2 --> S3 --> S4
```

## 18.4 Protocols and claims

**T18.3 Authentication mode by subject and Conditional Access target.** The first four columns are Microsoft's (Learn, 2026-11-03); the last two this guide's.[^a365-protocols]

| Use case | Protocol | Access | Client | Subject | CA target |
|---|---|---|---|---|---|
| Local agent signs the user in | Auth code with PKCE | Delegated | Public | The user | User signing in |
| Hosted agent acts for that user | On-Behalf-Of | Delegated | Confidential | The user | User signing in |
| Hosted agent acts as itself | Client credentials; blueprint impersonation | Application | Confidential | The agent identity | The agent identity |
| Agent needs a user-only resource | Agent-user impersonation | Delegated | Confidential | The agent's user account | The agent user |

Microsoft's three disable templates are tenant-wide: all agent identities, all agents acting as users, or all users signing in to agent resources;[^disable-agents] a policy can instead be scoped to one blueprint, reaching every identity under it.[^entra-agent-blueprint] Policy design and the license gate are [Chapter 21](/guides/agent-365/conditional-access-kill-switches)'s. Single-instance uses the blueprint client ID directly, with no impersonation token.[^a365-protocols]

**T18.2 Claim shapes by scenario** (No label; Learn, 2026-11-06; in v2 tokens `azp` replaces `appid`).[^entra-agent-claims]

| Claim | On behalf of a human | Autonomous, app-only | Via the agent's user account |
|---|---|---|---|
| `idtyp` | `user` | `app` | `user` |
| `xms_idrel` | contains `1` | contains `7` | contains `1` |
| `azp` or `appid` | Agent identity | Agent identity | Agent identity |
| `oid` | The user | The agent identity | Agent's user account |
| `scp` or `roles` | `scp`, delegated | `roles`; `scp` empty or `/` | `scp`, delegated |
| `xms_act_fct` | contains `11` | contains `11` | contains `11` |
| `xms_sub_fct` | Not listed | contains `11` | contains `13` |

**`xms_act_fct`, `xms_sub_fct`, `xms_tnt_fct` and `xms_idrel` are multivalued**, holding space-separated values documented as always odd numbers from 1 up; for the facet claims Microsoft adds that irrelevant values should be ignored and no order assumed. Yet its sample autonomous token shows `xms_act_fct` of `3 9 11`, `xms_sub_fct` of `9 3 11` and an even `xms_idrel`, so parity is no check either.[^entra-agent-claims] **Every assertion is membership. Never equality, never position.**

The same integers differ by claim: in the facet claims `11` is the agent identity and `13` the agent's user account, while in `xms_idrel` they are a GDAP user and an SPLess application. So reading `11` from `xms_idrel` as "agent identity" returns partner sign-ins and looks plausible. `idtyp` alone does not separate a human from an agent user either; `xms_sub_fct` carrying `13` does. And `xms_par_app_azp` is a correlation key only: it "isn't recommended to use the parent application ID for authorization decisions, as it would result in widespread access by many agents".[^entra-agent-claims]

## 18.5 How each build surface gets its identity

**T18.1 Build surface by identity outcome, credential holder, kill switch and status.** Each Status cell carries the date of the page stating it; absent one it reads No label.

| Build surface | Identity outcome and blueprint topology | Credential holder | Kill switch | Status |
|---|---|---|---|---|
| Copilot Studio, standard harness | At creation, creator as sponsor; one shared Microsoft blueprint | Microsoft | Identity only | No label (2026-08-21) |
| Copilot Studio, Microsoft Copilot harness | At first publish, not draft save; same blueprint | Microsoft | Same; a draft has none | No label (2026-08-21); harness status in [Chapter 1](/guides/agent-365/what-agent-365-is) |
| Copilot Studio before the rollout, and Agent Builder | App registration, or neither; no agent identity | Customer, or none | Application controls, or none | No label (2026-08-21) |
| Foundry, current model | Blueprint per agent; identity has no permissions | Platform, trusting **Azure Machine Learning** | Yes, from the cutoff below | No label (2026-12-09) |
| Foundry, legacy or Agent Applications | Shared blueprint and identity per project | Platform | Legacy exception may bypass | No label (2026-10-09) |
| Custom code using Microsoft Graph | Developer-created blueprint and identities | Customer | Yes | No label (2026-11-05) |
| Local agent, registered | Single-instance public client; one client ID, no principal | None | Yes | Preview (2026-11-05) |
| Local agent or MCP client, CIMD | Keyed to the metadata URL; read-only blueprint, no principal | Client owner | Partly: remove identity, block consent | Preview (2026-10-30) |
| Google Cloud, AWS | Customer blueprint, credential federated in; app-only | The platform | Remove the credential | No label (2026-11-05) |
| Amazon Bedrock, n8n | Customer blueprint; credential in a sidecar or node; app-only or OBO | The host | Remove it | No label (2026-11-05, 2026-11-06) |
| Security Copilot, Conditional Access Optimization Agent | Identities; topology not stated | Not stated | Delete Security Compute Unit capacity; else standard | No label (2026-11-05) |
| Agent users | One per instance, bound 1:1; needs a grant | The blueprint | Delete the agent user | No label (2026-11-06) |
| SharePoint agents | Not stated | — | — | Unclear |

Microsoft's integrated-products list names three — Copilot Studio, Security Copilot and Microsoft Foundry, printed under its former name — as products it includes, not a closed list.[^a365-creation-channels] Earlier versions fall under ordinary service principal policy.[^disable-agents]

**On Copilot Studio the harness matters most.** The Microsoft Copilot harness provisions the Agent ID at first publish, not at draft save, so a draft agent is invisible to identity-based discovery; automatic creation cannot be turned off.[^a365-integrate-cs] That page dates the cutover to May 2026, a later one to a different month (**C29**), so the book plans for May to July ([Section 46.2](/guides/agent-365/deadline-register)). Credential ownership is decisive — "No one in your tenant - including tenant administrators - can generate tokens by using the agent identity" — and Conditional Access is enforced only in **Microsoft Teams**, the one channel authenticating end to end with it.[^cs-identities]

**Foundry carries two separate facts about one date, often fused.** Creating an agent provisions a unique blueprint and a default-instance identity with no permissions; a role assignment there takes the object ID.[^fdy-agent-identity][^a365-integrate-fdy] Separately, Foundry enforces admin state for agents created on or after 2026-10-23 at 16:00 UTC, while "Agents created before this cutoff bypass Entra-state enforcement through a legacy exception", which no published date ends. A kill-switch test on a pre-cutoff agent can fail for that alone, and effective state takes up to 10 minutes.[^foundry-entra-admin]

Third-party clouds split in two. For Google Cloud and AWS, Microsoft documents workload identity federation identically: the external workload's token authenticates the blueprint while the resource authorizes the Agent ID, app-only, with no user authentication and no On-Behalf-Of flow.[^a365-integrate-gcp][^a365-integrate-aws] The Amazon Bedrock and n8n samples instead hold the blueprint credential locally, in an Auth SDK sidecar or a community node, with both app-only and OBO flows.[^entra-bedrock-agent][^a365-integrate-n8n] Chapter 15 (planned) covers the registration paths.

## 18.6 [Preview] CIMD and MCP servers

A CIMD (Preview; Learn, 2026-10-30) lets an OAuth client use a public HTTPS metadata URL as its client ID, so an MCP client can reach an Entra-protected server without prior registration.[^entra-agentid-whats-new] The preview has no service-level agreement.[^a365-cimd]

It breaks the 18.1 model in three places. A CIMD client has a **read-only** blueprint in each tenant and **no blueprint service principal**; its configuration lives outside the directory, with the client owner; and the URL is the durable identity, immutable in Entra, so moving the document creates a different identity with none of its permissions. For review: "CIMD proves that a client controls a URL. It doesn't prove that the client is trustworthy or should receive access to organizational data."[^a365-cimd]

There is no tenant-managed domain allowlist, so the documented levers are consent policy, preapproval, and Conditional Access blocking tokens for unapproved agent identities;[^a365-cimd][^disable-agents] losing the URL or its domain can affect every tenant trusting that client identity. Under the default consent policy an ordinary user signing in creates an agent identity, scope-limited to roughly `openid` and `User.Read`.[^a365-cimd] P18.4 closes that path.

The server side is a separate procedure (No label; Learn, 2026-11-05): register the server as an API, publish protected-resource metadata at `/.well-known/oauth-protected-resource`, and validate every token first. One string decides whether CIMD clients reach it: advertise `https://login.microsoftonline.com/<tenant>/oauth21/2026-08` in `authorization_servers`, because the ordinary `/v2.0` identifier "doesn't select the versioned CIMD endpoints".[^entra-mcp-server] Gateway and test: [Chapter 24](/guides/agent-365/tool-gateways), [Chapter 25](/guides/agent-365/two-door-mcp-test).

## 18.7 [Preview] Local agents

An agent on a device cannot securely store a credential, so Microsoft's design (Preview; Learn, 2026-11-05) is an OAuth public client using the authorization code flow with PKCE.

The registered route needs a single-instance blueprint and three prohibitions: every installation uses the same client ID, no Agent ID per device, and "don't add a client secret, certificate, or federated identity credential for this flow". A fourth: never authorize API access on the account name or ID token.[^a365-local-agent]

The two local routes are **not** interchangeable. A registered Agent ID can sign a user in and return an ID token; CIMD issues no ID tokens and exists for delegated API access, and Microsoft prefers the registered route.[^a365-local-agent] The route is the client's choice, not the tenant's: its CIMD table lists Claude Code, Claude and Codex as supported, plus custom clients publishing a document on a domain they control; **GitHub Copilot** and **Visual Studio Code** as unsupported first-party clients; and ChatGPT as unsupported, the preview not taking its confidential-client flow.[^a365-cimd]

## 18.8 Architecture patterns and AI-guided setup

Microsoft publishes five named deployment patterns (No label; Learn, 2026-04-03, the oldest page this chapter leans on), from low-code singleton to autonomous digital worker.[^a365-design-patterns]

It also publishes the fleet build as a skill an AI coding assistant can execute; P18.2 is that workflow as a card. Two limits decide whether to use it. Scope: it is not the single-instance or local public-client procedure, so running it locally produces a fleet. Accountability: the operator still reviews and approves, because "Skill behavior depends on its version and the assistant; its completion summary isn't evidence of runtime authorization".[^a365-ai-setup]

## 18.9 The offensive view

Two Microsoft-documented mechanisms make the blueprint an inheritance and impersonation primitive. For a multi-instance Agent ID the blueprint authenticates first and obtains a token-exchange token its child presents as a client assertion.[^a365-protocols] It then acquires tokens for each child, so the identity appears as the client in the token and in audit logs though the blueprint did the exchange.[^a365-sp] Microsoft's warning against authorizing on `xms_par_app_azp` is that mechanism from the resource side.[^entra-agent-claims]

**The documented bounds matter as much.** Agent identities cannot create other agent identities, a blueprint cannot create identities under another blueprint, and applications can create them only under themselves.[^entra-error-codes] A stolen credential reaches its own subtree, large but bounded.

Two gaps stay live. A blueprint **owner** can create identities through a client granted `AgentIdentity.Create.All`, `AgentIdentity.ReadWrite.All` or `AgentIdentity.ReadWrite.ManagedBy`, with no Agent ID role.[^a365-creation-channels] Withholding the two Agent ID roles does not close that route; withholding those delegated permissions does.[^disable-agents] Neither closes the **Users can create agent blueprints** route.[^entra-create-blueprint] Both belong with [Chapter 10](/guides/agent-365/admin-roles-privileged-access).

## Procedure cards

### P18.1 Record the blueprint topology decision before creating anything

| Field | Value |
|---|---|
| Owner role (least privilege) | None in Entra. The threat-model owner |
| Day label | Day 0 |
| Prerequisites | The Chapter 17 (planned) inventory. No license or role |
| Status of features used | Trust boundary (No label; Learn, 2026-04-03); instance modes (Preview; 2026-11-06) |
| Steps | 1. Name each boundary by Microsoft's definition, which Microsoft declines to draw for you.[^a365-design-patterns] 2. Apply this guide's rule, one blueprint per boundary. 3. Choose the instance mode, recording that it is immutable.[^entra-agent-blueprint] 4. Size it against 18.2's anti-patterns. 5. Record surface, credential holder (T18.1), credential type, sponsor, and the expected child count AT-18.4 checks |
| Rollback | None. Supersede with a dated revision |
| Evidence produced | A dated design record per boundary, filed with the architecture decisions |
| Acceptance test | None; a design record is untestable |
| Verified on | Sources 2026-12-10. *Lab status: Not yet run* |

### P18.2 Create a multi-instance blueprint with a federated credential, then its identities

| Field | Value |
|---|---|
| Owner role (least privilege) | `Agent ID Developer`; `Agent ID Administrator`, or `User Administrator` for that step alone, if agent users are in scope.[^a365-creation-channels] Step 7 needs a grantor: `Privileged Role Administrator` for application permissions, `Cloud Application Administrator` or `Application Administrator` for delegated ones.[^a365-ai-setup] Not `Global Administrator` |
| Day label | Day 1 |
| Prerequisites | P18.1. A sponsor: a user, dynamic-membership group or Microsoft 365 group; security and role-assignable groups are rejected.[^entra-create-blueprint] A managed identity to federate from.[^a365-sp] A client using `Connect-MgGraph` with explicit scopes, or `client_credentials`: Azure CLI and `DefaultAzureCredential` tokens carry `Directory.AccessAsUser.All`, which these APIs reject with 403.[^a365-ai-setup] Quota and cap checked |
| Status of features used | Blueprint, principal, identity (GA; Learn, 2026-12-06).[^entra-agentid-whats-new] Instance modes (Preview), `isSingleInstance` a Graph beta property.[^entra-agent-blueprint] AI-guided setup (No label; 2026-11-05) |
| Steps | 1. Send `OData-Version: 4.0` on every call; omitting it can silently create a standard application. 2. Create the blueprint at `/applications/microsoft.graph.agentIdentityBlueprint`, with `sponsors` bound by `@odata.bind` (the wizard takes only `/users/{objectId}`, so use Graph for a group) and `identifierUris` set explicitly, unset by default, without which `api://{appId}/.default` will not resolve.[^a365-ai-setup] 3. Set the instance mode here; it is immutable.[^entra-agent-blueprint] 4. Add the federated credential on the blueprint's **object ID** path; add no secret.[^a365-protocols] 5. Create the principal at `POST /servicePrincipals/microsoft.graph.agentIdentityBlueprintPrincipal` with the blueprint's `appId`: Graph does not create it,[^a365-key-concepts] identities cannot come first, single-instance blueprints use none.[^a365-creation-channels] Check first for one whose `appId` matches; the setup is not idempotent.[^entra-create-blueprint] 6. Create identities with `agentIdentityBlueprintId` set to that `appId`; an object ID returns `AgentIdentity_IncompatibleParentType`, and no credential may go on an identity.[^entra-error-codes] 7. Assert the type (AT-18.3), then grant through the grantor role above: `requiredResourceAccess` declares, it does not grant; a grant on the principal reaches every child;[^entra-agent-blueprint] and the principal creates nothing until granted `AgentIdentity.CreateAsManager`.[^a365-creation-channels] 8. Check `Get-MgContext` before reading a post-grant 403 as propagation delay.[^a365-ai-setup] |
| Rollback | `Agent ID Administrator`, not `Agent ID Developer`. Delete the agent's user account first: the identity delete API does not say what happens to it.[^a365-deletion] Then identities, principal, blueprint. Permanent deletion frees quota for identities and blueprints;[^entra-error-codes] for a principal it is blocked, so that quota frees after 30 days.[^entra-agentid-faq] |
| Evidence produced | Audit log: blueprint as *add application*, identities as *add service principal*, carrying `agentType`.[^disable-agents] Record both object IDs, both `appId` values and the credential's issuer, subject, audience |
| Acceptance test | AT-18.1 and AT-18.3 |
| Verified on | Sources 2026-12-10. *Lab status: Not yet run* |

### P18.3 Decode and record a reference token for each operating mode

| Field | Value |
|---|---|
| Owner role (least privilege) | The agent's operator, plus a log reader role |
| Day label | Day 1 (after P18.2) |
| Prerequisites | An agent able to acquire a token; for agent-user mode, a paired account; the agent claims set as optional claims |
| Status of features used | Agent token claims (No label; 2026-11-06) |
| Steps | 1. Acquire one token per mode in use: on-behalf-of, autonomous app-only, agent-user impersonation. 2. Decode each against T18.2, recording `xms_act_fct` and `xms_sub_fct` as the **whole space-separated string**, never one value, and `xms_par_app_azp` as a correlation key only.[^entra-agent-claims] 3. Note absent claims per mode. 4. Store the shapes in the P18.1 record |
| Rollback | None; read-only. Discard raw tokens, keep the shapes |
| Evidence produced | A per-mode claim table, feeding [Chapter 21](/guides/agent-365/conditional-access-kill-switches) and [Chapter 24](/guides/agent-365/tool-gateways) |
| Acceptance test | AT-18.1 |
| Verified on | Sources 2026-12-10. *Lab status: Not yet run* |

### P18.4 [Preview] Preapprove a CIMD client instead of letting users consent to one

| Field | Value |
|---|---|
| Owner role (least privilege) | An administrator able to change user consent and add agent identities. Microsoft names no role; this guide invents none |
| Day label | Day 1 |
| Prerequisites | Each client's CIMD URL, on a domain its publisher controls |
| Status of features used | CIMD (Preview; Learn, 2026-10-30), no service-level agreement.[^a365-cimd] |
| Steps | 1. Decide whether CIMD is warranted; Microsoft prefers pre-registration. 2. Set user consent to **Do not allow user consent**, or restrict it to verified publishers; either stops non-admins adding CIMD clients.[^a365-cimd] The blast radius is tenant-wide: Microsoft says it also blocks onboarding of legitimate non-agent SaaS apps and grants to existing ones, and that where that cost is too high the alternative is Conditional Access blocking tokens for unapproved identities ([Chapter 21](/guides/agent-365/conditional-access-kill-switches)).[^disable-agents] 3. Add each approved client by its URL, recording it as the client's durable identity.[^a365-cimd] 4. Monitor sign-ins and remove identities no longer needed |
| Rollback | Remove the agent identity. Restoring the consent setting reopens the self-service path and non-agent SaaS onboarding.[^disable-agents] A publisher URL change creates a different identity, leaving the old one until removed.[^a365-cimd] |
| Evidence produced | The identity in inventory, audit and sign-in logs. Record the URL, the client and the decision |
| Acceptance test | AT-18.5; AT-18.2 server side |
| Verified on | Sources 2026-12-10. *Lab status: Not yet run* |

## Acceptance-test cards

### AT-18.1 Token anatomy

AT-18.1 [no correlation test] · Day 1 · COs: CO2 · *Lab status: Not yet run* · Expected result: Pass, or Gap.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| Configure the facet claims as optional claims first: an absent `xms_act_fct` means they were not, not that the identity is wrong. Then the agent gets a token the resource accepts[^entra-agent-claims] | None; the assertion is on the token's shape, per mode | The T18.2 row for the mode. **Assert membership of `11` in the space-separated `xms_act_fct`, never equality and never position**[^entra-agent-claims] | The decoded token from P18.3; sign-in logs, where `agentSignIn` marks agentic events; audit logs on `agentType`[^disable-agents] | Get the same resource's token from a classic service principal with the identical permission, and have it make its own successful call first; a refusal for a missing role proves nothing. If the resource accepts both alike it reads no agent claims: Gap, not Fail | Read-only. Discard raw tokens; export before retention ends |

### AT-18.2 The MCP three-leg test

AT-18.2 [no correlation test] · Day 1 · COs: CO2 · *Lab status: Not yet run* · Expected result: Pass. Server from [Chapter 25](/guides/agent-365/two-door-mcp-test).

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| An authorized client performs a real tool operation; HTTP success from a placeholder verifies nothing | Repeat with no token, then remove the client's scope assignment and repeat with a token that now lacks it | `401 Unauthorized` with a `WWW-Authenticate: Bearer` challenge naming `resource_metadata` and the scope; `403 Forbidden` when the token lacks scope and role[^entra-mcp-server] | The response, the middleware log, the absent tool-execution line | Call the server directly, outside any gateway. Then relay a token minted for another resource: it must be intended for the agent's blueprint[^a365-protocols] | Restore the scope assignment, re-run the baseline |

### AT-18.3 The object-type check

AT-18.3 [no correlation test] · Day 1 · COs: CO2 · *Lab status: Not yet run* · Expected result: Pass..

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A blueprint created per P18.2 with the header, through the typed endpoint | Read it back and assert its type, then create its principal and one child, which a plain application cannot parent | It reads back as a blueprint; the audit log records *add application* with `agentType`;[^disable-agents] the child creation succeeds | The Graph response and the audit log | In a scratch tenant, repeat without the header; the documented outcome is a silent standard application[^a365-ai-setup] | **Permanently** delete what the negative leg created; a soft delete frees no quota[^entra-error-codes] |

### AT-18.4 Does the kill switch actually kill, or just blind you?

AT-18.4 [no correlation test] · Day 1 · COs: CO2 · *Lab status: Not yet run* · Expected result: Pass, or Gap.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| The agent performs its normal operation, visible downstream and as an `agentSignIn` event | **Entra ID** > **Agents** > **Agent identities**, select, **Disable** (`Agent ID Administrator`). No propagation window is documented (unclear): retry to a limit set before the run, forcing a fresh token, and record Fail only after it. For blast radius, **Agent blueprints** > **Disable** in a lab tenant, or use the recorded child count[^disable-agents] | Token issuance stops and the operation fails; the object and its metadata stay[^disable-agents] | Sign-in logs, the agent's error, the resource log | **The point of the test.** First prove the query can see a classic service principal at all: run it against a known operation by one on the same resource and confirm rows come back — an empty result is never a pass. Then search the post-disable window for that operation under a classic service principal, what a disabled agent may fall back to.[^disable-agents] On Foundry wait out the 10-minute window and check the agent is post-cutoff;[^foundry-entra-admin] on Copilot Studio the leg means anything only in Teams[^cs-identities] | Re-enable and re-run the baseline; on Foundry wait again and check `state`, `state_source` and `configuration_state`, since lifting an Entra restriction does not enable an agent disabled in its own configuration.[^foundry-entra-admin] **Disable in all tenants** reaches other tenants.[^disable-agents] Export before retention ends |

### AT-18.5 [Preview] Can a non-admin still add a CIMD client?

AT-18.5 [no correlation test] · Day 1 · COs: CO2 · *Lab status: Not yet run* · Expected result: Pass.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A non-admin signs in to a CIMD client and an identity appears, scope-limited to roughly `openid` and `User.Read`[^a365-cimd] | Apply **Do not allow user consent**, or restrict to verified publishers. No propagation window is documented (unclear): set a retry limit first. **Remove the baseline identity, or use a second CIMD client with no identity in the tenant** — the control blocks adding a client and granting scopes, neither of which a repeat sign-in attempts, so a successful repeat proves nothing | The user can neither add the client nor grant scopes[^a365-cimd] | Identity inventory, audit and sign-in logs | Two legs. An administrator adds the client by URL, proving preapproval works. Then the publisher changes the document: Entra re-reads it without tenant approval[^a365-cimd] | Restoring the setting reopens the path.[^disable-agents] Remove any identity the run created. Use a lab tenant |

## Rollback and blast radius

Undo in dependency order, under `Agent ID Administrator`: each agent's user account, then identities, principal, blueprint, explicitly rather than by cascade. Only a **permanent** delete frees quota, and for a principal it is blocked, so that quota frees after 30 days.[^entra-agentid-faq] [Chapter 10](/guides/agent-365/admin-roles-privileged-access)'s role table lists that blocked delete among `Agent ID Administrator`'s capabilities; where the two differ this guide follows the FAQ. Restore is not symmetric either: restoring an application does not restore its service principal.[^a365-deletion]

Three things stay broken. A disabled identity may leave the workload running under a classic service principal lacking agent-specific tracking and controls.[^disable-agents] Removing the two Agent ID roles closes neither the blueprint-owner route nor the **Users can create agent blueprints** route.[^a365-creation-channels][^entra-create-blueprint] And removing a CIMD identity does not revoke the publisher's control of the document.[^a365-cimd] A blueprint's blast radius is its child count; on Copilot Studio, every agent under it.[^cs-identities]

## What this chapter does not cover

- **SharePoint agents.** Microsoft does not state whether they get an Agent ID; absence from the integrated list is no statement (**B11**).
- **Whether a disable stops the agent or only the telemetry**, given the documented fallback to standard service principals, and **creation routes that survive role removal** — blueprint ownership and the **Users can create agent blueprints** setting. Two proposed new gaps; the second relates to **B25**. AT-18.4 tells on the first.
- **Application-object controls blind to CIMD clients**: a proposed new gap. Microsoft's own list of its MCP servers, which it calls non-exhaustive, marked both Microsoft servers as not supporting CIMD on 2026-10-30; whether any now does is a proposed open question.
- **Inheritable permissions.** [Chapter 19](/guides/agent-365/permissions-consent-access-packages) states from a Microsoft page that they show only in token contents at runtime — a stronger basis than CM **B26**, community analysis.
- **The blueprint deletion cascade** (**Q31**) and **the creation cap and principal hold** (**Q30**): the FAQ, the deletion pages and the roles page disagree.
- **A least-privilege role for adding a CIMD client.** None is documented; this guide invents none.
- **The GA date.** Microsoft states general availability on a page dated 2026-12-06;[^entra-agentid-whats-new] a page date is no release date ([Appendix B](/guides/agent-365/status)).

## How this chapter was made

This chapter was researched and drafted with AI assistance from thirty Microsoft Learn pages read on 2026-12-10. Each product statement was checked against its cited page; the trust-boundary rule, the step order and T18.3's last two columns are the author's. The author reviews and approves each chapter before release.

## Sources

[^a365-key-concepts]: Microsoft Learn, "Microsoft Entra Agent ID key concepts" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/key-concepts>
[^a365-agent-identities]: Microsoft Learn, "Agent identities in Microsoft Entra Agent ID" (last updated 2026-11-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-identities>
[^entra-agent-blueprint]: Microsoft Learn, "Agent identity blueprints in Microsoft Entra Agent ID" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint>
[^a365-sp]: Microsoft Learn, "Agent identities, service principals, and applications" (last updated 2026-11-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-service-principals>
[^a365-what-are]: Microsoft Learn, "What are agent identities" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities>
[^entra-agent-users]: Microsoft Learn, "The agent's user account in Microsoft Entra Agent ID" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-users>
[^entra-agent-claims]: Microsoft Learn, "Token claims reference for agents" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-token-claims>
[^a365-protocols]: Microsoft Learn, "Choose an authentication protocol for an agent" (last updated 2026-11-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-oauth-protocols>
[^a365-creation-channels]: Microsoft Learn, "How are agent identities created?" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-id-creation-channels>
[^disable-agents]: Microsoft Learn, "Disable agent identities in your tenant" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities>
[^entra-error-codes]: Microsoft Learn, "Microsoft agent identity platform error codes" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/error-codes>
[^a365-ai-setup]: Microsoft Learn, "AI-guided setup for Microsoft Entra Agent ID" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-id-ai-guided-setup>
[^a365-design-patterns]: Microsoft Learn, "Microsoft Entra Agent ID design patterns" (last updated 2026-04-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/concept-agent-id-design-patterns>
[^a365-cimd]: Microsoft Learn, "Client ID Metadata Documents in Microsoft Entra ID (preview)" (last updated 2026-10-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/client-id-metadata-documents>
[^entra-mcp-server]: Microsoft Learn, "Secure a Model Context Protocol server with Microsoft Entra ID" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/secure-mcp-server-with-entra-id>
[^a365-local-agent]: Microsoft Learn, "Sign in users from a local agent (preview)" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/authenticate-local-agent>
[^entra-agentid-whats-new]: Microsoft Learn, "What's new in Microsoft Entra Agent ID" (last updated 2026-12-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id>
[^a365-integrate-cs]: Microsoft Learn, "Use Microsoft Entra Agent ID with Copilot Studio" (last updated 2026-10-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/integrate-copilot-studio-agent>
[^a365-integrate-fdy]: Microsoft Learn, "Use Microsoft Entra Agent ID with Microsoft Foundry" (last updated 2026-10-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/integrate-microsoft-foundry-agent>
[^a365-integrate-gcp]: Microsoft Learn, "Use a Google Cloud workload identity with Microsoft Entra Agent ID" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/integrate-google-cloud-agent>
[^a365-integrate-aws]: Microsoft Learn, "Use an AWS workload identity with Microsoft Entra Agent ID" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/integrate-aws-agent>
[^entra-bedrock-agent]: Microsoft Learn, "Secure an Amazon Bedrock agent with Microsoft Entra Agent ID" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/integrate-aws-bedrock-agent>
[^a365-integrate-n8n]: Microsoft Learn, "Secure an n8n agent with Microsoft Entra Agent ID" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/integrate-n8n-agent>
[^entra-sidecar-fleet]: Microsoft Learn, "Provision agent identities for a fleet with the Auth SDK sidecar" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-provision-agent-identities>
[^entra-create-blueprint]: Microsoft Learn, "Create an agent identity blueprint" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/create-blueprint>
[^a365-deletion]: Microsoft Learn, "Agent identity deletion" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/concept-agent-identity-deletion>
[^entra-agentid-faq]: Microsoft Learn, "Frequently asked questions about Microsoft Entra Agent ID" (last updated 2026-11-13; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/faq>
[^cs-identities]: Microsoft Learn, "Agent identities and authentication for Copilot Studio" (last updated 2026-08-21; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview>
[^fdy-agent-identity]: Microsoft Learn, "Agent identity concepts in Microsoft Foundry" (last updated 2026-12-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-identity>
[^foundry-entra-admin]: Microsoft Learn, "Manage Microsoft Foundry agent availability as an administrator" (last updated 2026-10-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin>
