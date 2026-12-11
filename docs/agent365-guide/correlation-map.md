# Microsoft Agent 365: cross-service correlation map

Part of the *Microsoft Agent 365 Deployment Guide*. Research cut-off: 2026-12-03, two weeks after Microsoft Ignite 2026 (17-20 November 2026).

**Audience.** Security, identity and platform architects who deploy Agent 365 together with Microsoft Entra, Microsoft Defender, Microsoft Sentinel, Security Copilot, Microsoft Purview, Microsoft Intune, Windows 365 for Agents, Microsoft Foundry, Azure API Management (AI gateway), Copilot Studio and Power Platform, the Microsoft 365 admin center, Microsoft 365 Copilot and Work IQ.

**What this chapter answers.** How the Microsoft features fit together around Agent 365: who owns which decision, where each control is enforced, where the evidence lands, how to follow one agent across every portal, in which order to switch things on, and where the gaps are.

**How it was built.** It consolidates six research lenses (identity, discovery, enforcement, data, security operations, lifecycle and operations), twelve domain catalogs, their verification logs and seven external sweeps. Load-bearing facts were spot-checked against Microsoft Learn pages fetched on 2026-12-03. Every sentence is a paraphrase. Identifiers (UI labels, role names, scopes, cmdlets, tables, columns, error codes, SKUs) are exact.

**Conventions.**

| Term | Meaning |
|---|---|
| GA, Preview, Frontier preview, Deprecated | Status exactly as Microsoft states it. Frontier preview is the early-access program and has no SLA [3][38]. |
| No label | The Learn page carries no GA or preview banner. Treated as unconfirmed unless another dated Microsoft source states a status. |
| Unclear / (unclear) | Microsoft sources disagree or say nothing. Every such item is repeated in section 10. |
| Core / Premium | Columns of the Agent 365 service description [2]. Core needs no Agent 365 licence; Premium needs Agent 365 or Microsoft 365 E7. |
| [community] | A non-Microsoft source. Used only as a lead or to report lab findings. |
| [n] | Numbered source in section 11. Dates in the source list are Microsoft's last-updated date (ms_date) of the page. |
| MAC | Microsoft 365 admin center. |
| PPAC | Power Platform admin center. |
| GSA | Microsoft Entra Global Secure Access (Internet Access). |
| MDE, MDA | Defender for Endpoint, Defender for Cloud Apps. |

---

## Contents

1. The one-page answer
2. Reference architecture and layered model
3. Master correlation matrix (control objective by service)
4. Join keys: following one agent across services
5. Signal-flow map
6. Deployment dependency graph and recommended order
7. Licensing and role prerequisites per capability
8. Coverage by agent type
9. Gaps, bypass paths, compensating controls and preview-only coverage
10. Open questions
11. Sources

---

## 1. The one-page answer

**Agent 365 does not enforce everything itself.** It is the place where agents are counted, owned, approved, blocked and measured, and it distributes intent into the products that actually stop traffic. Learn now calls it "the observability platform for AI" built on four pillars (management, governance, security, business value) [1]; the service description still calls it a centralized control plane [2]. Both descriptions are true at different layers. Agent 365 has been GA for commercial customers, licensed per user, since 2026-05-01 [1][142].

The Microsoft features correlate around Agent 365 in seven planes:

| Plane | Owner | What it does | The fact that matters most |
|---|---|---|---|
| **Control plane** | Agent 365 in MAC (`Agents`) | Registry, Tools registry, requests and approvals, block and delete, owners, tags, tenant agent settings, management rules, policy templates, agent instances | It writes into other products: policy templates push Entra, SharePoint, Purview and Defender settings at activation [10]; connecting a Tools gateway lets Agent 365 write a managed policy into Azure API Management [122]; `Block` on a local agent writes an Intune policy [4]. Its own enforcement points are narrow: host catalogs and the Tooling Gateway [8][20]. |
| **System of record** | Agent 365 registry | One list of agents from Microsoft, partners, custom code and other clouds | The registry's `Total agents` count is the reference figure that Entra, Defender and Purview are designed to match; other portals are role-specific views of the same agent definition [7]. Local agents and Entra-only identities are "not available yet" in that count for all tenants [7]. |
| **Identity anchor** | Microsoft Entra Agent ID | Blueprint, blueprint principal, agent identity, agent user; owners and sponsors; Conditional Access; ID Protection; ID Governance | For an agent identity, the object ID and the client ID (`appId`) are the same value [44]. That single GUID links Entra, tokens, Defender, Power Platform and Agent 365 telemetry. Most runtime decisions happen when Entra issues a token [57]. |
| **Enforcement plane** | Many products | Token issuance, agent harness checks, network edge, tool gateway, tool server, endpoint, data-loss prevention | There is no single policy enforcement point. Each layer governs only traffic that passes through it. Agent 365 does not route agents through a customer gateway automatically, and a gateway block does not stop direct calls to the server [20][122]. |
| **Data-protection plane** | Microsoft Purview (plus SharePoint, Exchange, Teams) | Labels, DLP, IRM, retention, eDiscovery, Compliance Manager | Purview treats each Agent 365 agent instance like a user. Audit, data classification and AI-regulation assessments apply automatically; every other control applies only when the instance is added to the policy [93]. Agents on other platforms inherit whatever coverage their parent app has [103]. |
| **Signal plane** | Agent 365 observability, Defender, Purview, Entra, GSA, APIM, Sentinel | OpenTelemetry spans, sign-in and audit logs, endpoint and network sensors | Spans land in the Agent 365 observability store for 30 days and feed the admin center, Defender and Purview [17]. Microsoft states that Foundry findings are not automatically correlated across Foundry, Agent 365, Purview and Defender [120]. The deployer must build the join, usually in Sentinel or Log Analytics. |
| **Commercial and lifecycle plane** | Licensing, Copilot Credits cost management, Frontier | Entitlement, spend, pre-release access | Licences attach to people (delegating users, owners, sponsors, managers), not to agents [140]. Spending policies are both a budget and an access gate for metered agent services [35]. Frontier features carry no SLA [3]. |

**Five design rules follow from this picture.**

1. **Intent is not enforcement.** A setting in a portal proves nothing until the data plane refuses a benign test call that should be refused, and a matching baseline call still succeeds.
2. **A block is only as wide as the enforcement point that reads it.** Examples: a Tools registry block binds only gateway-routed calls [20]; Conditional Access on a Copilot Studio agent identity is enforced only in the Teams channel [127]. "Block" also names two different controls. The **admin center `Block`** is a catalog-availability control: for Agent Builder and Copilot Studio agents it removes the agent from Copilot and other hosts such as Outlook and Teams, but for SharePoint and Foundry agents it removes availability only in Copilot Chat [8]. The **Entra block (disable)** is a runtime control: it stops the agent identity from authenticating [48], and Foundry honours it only for agents created on or after 2026-10-23 16:00 UTC [117]. Agents without an Agent ID (Agent Builder; SharePoint not stated) have no Entra block to press [127].
3. **Identity is the join key, and not every agent has one.** Agent Builder and SharePoint agents have no Entra Agent ID [127][7]; synced connected-platform agents get no Entra identity by default [12]. They fall outside token-time controls and identity joins.
4. **Evidence decays fast.** The observability store, `AgentsInfo`, the Activity tab and Entra portal logs keep 7 to 30 days [17][81][47]. Export before you need it.
5. **Decide first, collect second, block last.** Data collection starts by itself once Agent 365 terms are accepted (Defender `Security for AI` is on by default after onboarding; Foundry exports by default) [72][116]. Privacy and residency decisions come before activation; evidence pipelines come before blocks.

---

## 2. Reference architecture and layered model

### 2.1 Reference architecture

```mermaid
flowchart TB
  subgraph COM["Commercial plane"]
    LIC["Licences: Agent 365, E7, E5 prerequisites"]
    FRO["Frontier program"]
    CRD["Copilot Credits and spending policies"]
  end
  subgraph SRC["Agent sources"]
    M365A["M365 Copilot agents: Agent Builder, SharePoint"]
    CSA["Copilot Studio agents"]
    FDA["Foundry agents"]
    SDKA["Agent 365 SDK custom agents"]
    CPA["Connected platforms: Bedrock, Vertex AI, Agentforce, others"]
    LOC["Local agents on devices"]
    SHD["Shadow AI apps"]
  end
  subgraph CP["Control plane"]
    REG["Agent 365 registry: system of record"]
    TREG["Tools registry"]
    TPL["Policy templates, settings, rules"]
    EID["Entra Agent ID: blueprint, agent identity, agent user"]
    CAP["Conditional Access, ID Protection, ID Governance"]
    PPC["PPAC data policies and quarantine"]
    FGV["Foundry governance and Azure Policy"]
    PVP["Purview policies"]
    DFS["Defender Security for AI settings"]
    INT["Intune policies"]
  end
  subgraph DP["Data plane: enforcement points"]
    TOK["Entra token service"]
    HAR["Agent harness checks: Defender real-time protection, Copilot Studio threat detection, Foundry guardrails"]
    NET["GSA client and edge"]
    GW["Tool gateways: Agent 365 Tooling Gateway, APIM and AI Gateway"]
    RES["MCP servers and M365 data: Exchange, SharePoint, Teams, Work IQ"]
    DLP["Purview DLP and label rights"]
    EPT["Endpoint: MDE runtime protection, Intune block"]
  end
  subgraph SIG["Signal plane"]
    OBS["Agent 365 observability store, 30 days"]
    XDR["Defender tables: AgentsInfo, CloudAppEvents, BehaviorInfo"]
    AUD["Purview unified audit"]
    ELOG["Entra sign-in and audit logs"]
    NLOG["GSA traffic and Generative AI Insights"]
    APPI["App Insights: activity sync, APIM, Foundry traces"]
  end
  subgraph SOC["Detect and respond"]
    INC["Defender incidents"]
    SEN["Sentinel analytics and data lake"]
    SCP["Security Copilot"]
    RISK["Registry Risks roll-up"]
  end
  LIC --> REG
  FRO --> REG
  CRD --> HAR
  M365A --> REG
  CSA --> REG
  FDA --> REG
  SDKA --> REG
  CPA -->|"manual sync"| REG
  LOC -->|"MDE detections"| REG
  SHD -->|"MDE detections"| REG
  CSA --> EID
  FDA --> EID
  SDKA --> EID
  EID --> TOK
  CAP --> TOK
  TPL --> CAP
  TPL --> PVP
  TPL --> DFS
  TREG -->|"managed policy"| GW
  REG -->|"Block writes Intune policy"| INT
  INT --> EPT
  DFS --> HAR
  PVP --> DLP
  PPC --> HAR
  FGV --> HAR
  TOK --> HAR --> NET --> GW --> RES
  RES --> DLP
  TOK -.->|"direct call bypasses gateway"| RES
  CSA --> OBS
  FDA --> OBS
  SDKA --> OBS
  M365A --> OBS
  OBS --> XDR
  OBS --> AUD
  OBS --> APPI
  TOK --> ELOG
  NET --> NLOG
  GW --> APPI
  EPT --> XDR
  XDR --> INC
  AUD --> SEN
  ELOG --> SEN
  XDR --> SEN
  APPI --> SEN
  INC --> SCP
  XDR --> RISK
  CAP --> RISK
  PVP --> RISK
  RISK --> REG
```

How to read it:
- Every agent source should end up in the registry, but by different routes: automatic for Copilot Studio, Agent Builder and published Foundry agents [126][115]; explicit registration for custom SDK agents [23]; a manual pull for connected platforms [12]; Defender detections for local and shadow agents [4][5].
- The solid path from token to resource passes every enforcement layer. The dotted path is the bypass the deployer must close: a valid token used directly against an MCP server skips the gateway and the network edge [20][122].
- Response actions are control-plane writes (disable, block, quarantine, rule) that only take effect when a data-plane point reads them.

### 2.2 Layered model

| Layer | Question it answers | Main services and objects | Plane | Typical owner role |
|---|---|---|---|---|
| L0 Entitlement | May this tenant and this person use the capability at all? | Agent 365 or E7 per user, E5-class prerequisites, Frontier enrolment, Copilot Credits spending policies [140][3][35] | Commercial | Global Administrator, Billing Administrator |
| L1 Sources and sensors | Where do agents run and how are they found? | Self-registration, `a365` CLI and bulk scripts, connected-platform sync, MDE process discovery, GSA traffic discovery, MDA cloud discovery, Intune properties catalog [12][22][23][85][68][90][109] | Data plane (observation) | AI Administrator, Security Administrator |
| L2 System of record | What agents exist, who owns them, are they blocked? | Agent 365 registry and Tools registry; Power Platform inventory and Foundry Fleet as platform subsets [6][19][133] | Control | AI Administrator, AI Reader |
| L3 Identity anchor | What is this agent in the directory and what can it get a token for? | Blueprint, agent identity, agent user; owners and sponsors; grants; custom security attributes [42][43][50] | Control | Agent ID Administrator, Agent ID Developer |
| L4 Policy authoring | What is allowed? | Policy templates, tenant agent settings, CA, ID Governance, Purview policies, Defender rules, PPAC data policies, Foundry Azure Policy, Intune, APIM policy [10][11][57][131][118] | Control | Product administrators |
| L5 Enforcement points | Is this one request allowed now? | L5a token (CA, disabled objects); L5b harness (Defender real-time protection, Copilot Studio threat detection, Foundry guardrails); L5c network (GSA); L5d tool gateway (Tooling Gateway, APIM, tool threat protection); L5e server and resource (Entra-protected MCP, Work IQ policy, SharePoint RAC, label rights); L5f endpoint (MDE, Intune); L5g data (Purview DLP) [57][77][129][119][67][22][23][54][40][106][87][98] | Data | Mixed |
| L6 Signals and evidence | What happened, and can we prove it? | Observability store, `AgentsInfo`, `CloudAppEvents`, `BehaviorInfo`, Purview audit, Entra logs, GSA logs, Application Insights [17][74][75][83][94][47][69][18] | Signal | SOC, compliance |
| L7 Detection and response | Is something wrong, and how do we contain it? | Defender detections and incidents, ID Protection, IRM, registry risk roll-up, Sentinel, Security Copilot [76][60][101][6][136][139] | Analytics, then control-plane writes | Security Operator, Security Administrator |
| L8 Lifecycle and value | Is the agent still owned, needed and worth its cost? | Requests, templates, lifecycle policies, sponsor tasks, soft delete, cost management, Business Analytics [30][62][64][8][35][36] | Control and commercial | AI Administrator, Identity Governance Administrator |

Control plane versus data plane in one sentence each:
- **Control plane** decides what an agent is and what it could do. Changes are not transactional across products: one agent can have a lifecycle state in the registry, in Entra, in its runtime and in billing at the same time.
- **Data plane** decides whether one call goes through. Most decisions happen at token issuance; after that only the resource, the gateway, the network edge, the harness and the endpoint can stop a call. A control-plane change (disable, grant removal) takes effect at the next token issuance, or sooner only where Continuous Access Evaluation applies [57][48].

---
## 3. Master correlation matrix

Ten control objectives, each broken down by service. Columns: what the service contributes, its status as Microsoft states it, the licence Microsoft names, and where the evidence shows up. Licence shorthand: "Premium" means Agent 365 or E7 per the service description [2].

### 3.1 Discover

| Service | Capability | Status | Licence | Where evidence shows up | Src |
|---|---|---|---|---|---|
| Agent 365 | Registry with `Total agents`, cards for agents without owners, unmanaged agents, agents at risk; CSV export | No label; registry is Core | Core; at least one Agent 365 or E7 user to enable Agent 365 | `Agents` > `All agents` > `Registry`; export CSV | [6][7][2][1] |
| Agent 365 | Connected platforms: read-only, key-based pull from Amazon Bedrock, Google Vertex AI, Salesforce Agentforce, Databricks Genie, Anthropic Claude Managed Agents, Oracle, Snowflake; manual `Sync agents` | Unclear (Learn unlabelled; Microsoft sources disagree) | Core per service description; Licensing FAQ lists registry sync as premium (conflict) | Connection detail (last run, sync status, errors); registry entries | [12][2][140] |
| Agent 365 | Third-party observability for five platforms (sessions, exceptions, runtime) | Frontier preview, not for production | Premium | Agent `Activity` tab; Defender | [13] |
| Agent 365 | `Local Agents (Frontier)` and `Shadow AI` pages, fed by Defender detections | Frontier preview (local page body also says public preview) | Local: M365 E3 to view (detections need MDE P2); Shadow AI: M365 E5 | `Detected devices`; traffic tiles need GSA | [4][5] |
| Agent 365 | Agent Map grouped by build platform | No label; Single Agent Map is Preview | Premium | Map export | [14][2] |
| Graph | Package Management API (`GET /copilot/admin/catalog/packages`, `agentIdentityId`) | List and Get v1.0; Block and Reassign beta preview | Agent 365 licence; global cloud only | API results | [34] |
| Defender for Endpoint | Local AI agent discovery, including the MCP servers each agent uses | GA on supported Windows and macOS devices; Preview for WSL (no MCP discovery) and for the macOS VS Code extension entries; native Linux not documented as supported | MDE Plan 2 (in E5, E7); commercial cloud only (no sovereign or national clouds); risk level, indicators and recommendations need E7, or Agent 365 plus MDE P2 | `AgentsInfo` where `Platform == "LocalAgents"`; `ExposureGraphNodes` | [85][86] |
| Defender XDR | AI agent inventory and `AgentsInfo` table | Inventory no label; `AgentsInfo` Preview per What's new | Agent 365 for cloud agents; MDE P2 for local | `Assets` > `AI agents`; `AgentsInfo` (30 days) | [73][74][84] |
| Entra GSA | AI agent discovery: local agents, Copilot Studio agents, unclassified agentic traffic | Preview | Entra Internet Access; client `2.34.222.0` or later | `Global Secure Access` > `Agents` > `Discovered agents` | [68] |
| Defender for Cloud Apps | Cloud discovery of AI apps (`Generative AI`, `AI – Model Provider`, `AI – MCP Server`) | GA | MDA (MDE P2 for the endpoint feed) | Discovered apps; `Unsanctioned` tag becomes an MDE block indicator | [88][90] |
| Intune | Properties catalog `Local AI Agent` (install-based inventory) | No label | Intune | Device inventory | [109] |
| Power Platform | Inventory of Copilot Studio and Agent Builder agents with `entraAgentId` | GA | Power Platform admin roles | PPAC `Manage` > `Inventory`; inventory API | [133] |
| Defender for Cloud | AI security posture for gen-AI workloads; since 2026-07-01 agent discovery and security posture for Foundry agents and third-party cloud agents need an Agent 365 licence (third-party cloud agents are no longer found through its connectors); Defender CSPM still discovers Foundry accounts and projects | Workload view no label | Defender CSPM (accounts and projects); Agent 365 (agent level) | Cloud Security Explorer | [91][78] |
| Security Dashboard for AI | Inventory and recommendations; AI agents tab shows only agents registered in Agent 365 | GA (April 2026, What's new); page no label | Security Reader to view | `https://ai.security.microsoft.com` | [92] |

### 3.2 Identify

| Service | Capability | Status | Licence | Where evidence shows up | Src |
|---|---|---|---|---|---|
| Entra Agent ID | Blueprint (template and credential holder; disable stops every child), blueprint principal, agent identity (object ID equals `appId`, no own credentials), agent user (linked 1:1 through `identityParentId`) | Platform GA (April 2026) | Available to all Entra customers; extending Entra security features to agents needs Agent 365 | Audit `agentType` (`agenticApp`, `agenticAppInstance`, `agentIdentityBlueprintPrincipal`, `agentIDuser`) and `blueprintId`; sign-in type `agentSignIn` | [42][43][44][47][65][66] |
| Entra Agent ID | Token claims that mark the actor: `xms_act_fct`, `xms_sub_fct` (11 agent identity, 13 agent user), `xms_par_app_azp` (blueprint), `idtyp` | GA | n/a | Resource-side token validation | [45] |
| Copilot Studio | New agents get an agent identity automatically under one Microsoft-managed shared blueprint (`25664c89-cea5-4ab6-b924-a54fd8a19ae0`); creator becomes sponsor; legacy agents keep app registrations until migrated | GA wording; start date differs between pages (May vs July 2026) | Copilot Studio | Agent `Settings` > `Advanced` > `Metadata`; PPAC `entraAgentId` | [126][127] |
| Copilot Studio | Agent Builder (lite) agents get no Agent ID | Behaviour as documented | n/a | Registry only | [127] |
| Foundry | Own blueprint and agent identity per agent; new identities start with no permissions | Identity creation documented; endpoint auth modes `AgentBlueprint` and on-behalf-of Preview | Azure | Entra; Foundry | [114] |
| Agent 365 SDK and CLI | `a365 setup all` creates blueprint, configures `--authmode obo`, `s2s` or `both`, grants permissions and registers; `--agent-registration-only` registers existing blueprints | No banner; some features in `-preview` builds | Agent 365 tenant; Agent ID Developer plus Azure `Contributor` | `a365.generated.config.json`; registry | [22] |
| Entra Agent ID | Third-party clouds create their own blueprint and agent identities and authenticate with workload identity federation (app-only) | Unclear per platform | Entra | Sign-in logs | [52] |
| Entra Agent ID | Local agents: single-instance agent with auth code plus PKCE, or a Client ID Metadata Document client | Preview | Unclear | Sign-in logs per identity, not per device | [53] |
| Agent 365 | Agentic user instances (AI teammates) created from templates; deleted instances purged after 30 days | Frontier preview | Microsoft 365 Frontier for AI Teammates licences, or Microsoft 365 Resources for Agents (100 Copilot Credits per agent per month plus usage) | Entra `Add user` with `agentIDuser`; registry `Data & Tools` | [27][28][37][3] |
| Entra Agent ID | Owners (technical), sponsors (accountable humans, up to 100, no more than 5 groups), managers on agent users | No label | Free | My Account `https://myaccount.microsoft.com/agents` | [50] |
| Entra | Creation control `Users can create agent blueprints`; restricting user consent | No label | Free | Audit of blueprint creation | [46] |

### 3.3 Authorize

| Service | Capability | Status | Licence | Where evidence shows up | Src |
|---|---|---|---|---|---|
| Entra Conditional Access | Policies that target agent identities, blueprints (covers their children), all agents, or custom security attributes; grant control is `Block access` | Overview page has no preview label; `Agent risk (Preview)` condition | E7, or Agent 365 plus Entra ID P1 or M365 E3 | Sign-in logs, CA tab; report-only results | [57][58] |
| Entra Conditional Access | Agent-user policies: `All agent users (Preview)`, compliant device and compliant network, scoped by `Agent execution environments (Preview)` | Preview (CA for Windows 365 for Agents called GA in Entra blog) | Same as above | Sign-in logs | [59][144] |
| Entra Conditional Access | Kill-switch templates `Block agent identity authentication`, `Block agent's user account authentication`, `Block users signing into agents` | No label | Entra ID P1 | Sign-in logs | [48][58] |
| Entra ID Protection | Risky agents (offline detections); `Confirm compromise`, `Confirm safe`, `Dismiss risk`, `Disable` | Preview | Entra ID P2 during preview; Agent 365 requirement "starting soon" (date unclear) | `ID Protection` > `Risky Agents`; Graph beta `riskyAgents`, `agentRiskDetections` (90 days) | [60][65] |
| Graph and Entra | Delegated and application grants to agent identities; a built-in list of high-risk permissions that cannot be granted to agents (for example `Sites.Read.All`, `Files.Read.All`). `Mail.*` is not on the list | GA (list dated 2026-05-05) | Free | Audit "Add app role assignment"; grant API returns 400 | [56] |
| Entra Agent ID | Inheritable permissions: scopes granted on a blueprint flow to child identities and are not shown in the portal | Preview (beta) | n/a | Token `scp` only | [51] |
| Entra Agent ID | Inbound access: app role `Agent.User` plus `appRoleAssignmentRequired` decide who may call an agent | No label | Free | Token `roles` | [156] |
| Entra ID Governance | Access packages for agents (time-bound groups; API permissions and Entra roles as resources) | GA; API permission and role resources Preview | Premium (E7, or Agent 365 plus P1/E3) | Entitlement management audit | [61] |
| Work IQ | Delegated-only access (`WorkIQAgent.Ask`, `WorkIQ.Read`, `WorkIQ.Act`); no app-only path | GA reference page | Unclear which licence applies to agents | Work IQ refusal | [39] |
| SharePoint Advanced Management | Restricted access control limits a site to up to 10 groups (agent users included); sharing ignores it unless `AllowSharingOutsideRestrictedAccessControlGroups` is set to `$false` | GA | SAM or at least one Copilot licence | SharePoint audit; `Get-SPORestrictedAccessForSitesInsights` | [106] |

### 3.4 Constrain tools

| Service | Capability | Status | Licence | Where evidence shows up | Src |
|---|---|---|---|---|---|
| Agent 365 | Tools registry: plugins, skills, MCP servers; block or unblock; scope plugins; restrict publisher categories | GA per Microsoft blog; Learn page no label | Core; not in GCC | Registry status `Available` / `Blocked` | [19][143][2] |
| Agent 365 | MCP server requests and tenant-wide consent; approved servers reach Copilot Studio within about 30 minutes | `Requests (preview)` | Core (inferred, unclear) | Request state | [19] |
| Agent 365 | Bring-your-own MCP server behind the Tooling Gateway | Preview | Not stated | `CloudAppEvents` `ExecuteToolByGateway` | [20] |
| Agent 365 + Azure API Management | Tools gateway on APIM v2 or AI Gateway tier. Server block returns HTTP 403 `AccessBlockedByGateway` with `x-correlation-id`; tool block returns HTTP 200 with `isError: true` and `ToolNotAvailable` | Preview | Agent 365 plus APIM billing; Global Administrator connects it | APIM logs; Application Insights `requests` | [21][122][124] |
| Azure AI Gateway + Defender + Purview | Agent 365 tool threat protection: evaluates tool name and arguments before the call and the result after; fails closed on evaluator error; needs a delegated user token | Preview | "Defender or Purview licence" (SKU not named) | HTTP 200 `isError` with `ToolEvaluation*` codes | [23] |
| Defender XDR | Real-time protection: inspects user request, model response, tool request, tool response; `Default` rule audits; custom rules block | GA for Agent 365 Tooling Servers; Preview for Foundry and Copilot Studio (tool invocations, standard harness) | Premium; not in GCC | `BehaviorInfo`, `BehaviorEntities` | [77][83] |
| Copilot Studio | External threat detection: plan and inputs posted to a provider before each tool call; 1-second timeout; default error behaviour allows | Preview | Not stated | Provider logs | [129] |
| Copilot Studio | Built-in prompt-attack blocking for published agents | GA | Copilot Studio | `Security analytics` | [130] |
| Power Platform | Data policies (connector groups, MCP connectors) and advanced connector policies (default-deny allowlist, whole MCP servers) | GA; endpoint filtering Preview | Power Platform; Managed Environments for some | Maker-time denial; background re-evaluation 1 to 24 hours | [131][132] |
| Foundry | Approved-tools Azure Policy, project `toolControls` with `defaultAction: Deny`, `require_approval`, guardrails at tool-call and tool-response points (MCP tools not on the supported list) | Preview | Azure | Foundry run results | [118][119] |
| Entra GSA | MCP firewall on remote MCP traffic (streamable HTTP and SSE), bound to Conditional Access by a security profile | Preview | Entra Internet Access | GSA traffic logs | [67] |
| Work IQ | Tenant-wide MCP policy (Rego); writes and tenant-wide operations blocked by default; changes up to 24 hours | Unclear ("initial release") | Work IQ access | Work IQ refusal | [40] |
| Entra | Entra-protected MCP server validates issuer, audience, tenant, client and scopes; 401 for bad token, 403 for missing scope or role | Guidance | Free | Server logs | [54] |

### 3.5 Protect data

| Service | Capability | Status | Licence | Where evidence shows up | Src |
|---|---|---|---|---|---|
| Purview | Agent instance treated as a user: audit, data classification and `Assessments for AI regulations` apply at creation; other controls need the instance added | No label | Audit and eDiscovery search Core; the rest Premium; none in GCC | Policy scope | [93][2] |
| Purview DLP | DLP scoped to agent instances (or a security group of instances) for agent-human traffic in Teams, OneDrive and SharePoint, and email; the agent is not told it was blocked | No label | Premium | DLP alerts, activity explorer | [93] |
| Purview DLP | Location `Microsoft Copilot, Copilot Chat, and Copilot Cowork`: label-based processing block; prompt sensitive-information-type block | Label block no label; prompt SIT block Preview | Enterprise Copilot plans | `CopilotInteraction` (`AccessedResources`, `DLPEvaluationDeferred`) | [98][95] |
| Purview Information Protection | Encrypted content reaches an agent instance only if it holds VIEW and EXTRACT; org-wide grants are not enough. Output label inheritance for Agent 365 agents conflicts between pages | Labels GA; inheritance Unclear | Premium per service description | Label and file audit events | [93][2] |
| Purview DLP | Network data security through GSA; Endpoint DLP; Edge for Business inline DLP | Network: some features Preview; Endpoint GA | GSA path per seat (for example E7, or Purview E5 plus Entra Internet Access) | Activity explorer | [99][100] |
| Purview SDK | `processContent` app-side checks in custom and Foundry apps; enforced only with user context | Graph beta | Pay-as-you-go | App logs; DLP activity | [102] |
| Purview IRM | `Risky Agents` (agent as subject); `Risky AI usage` (people) | Risky Agents Preview | Premium | IRM alerts; registry `Risks` | [101] |
| Purview | eDiscovery and retention of agent interactions (agent-human only documented) | GA / no tag | Content search Core; DLM Premium | Mailbox item classes | [104][105] |
| SharePoint Advanced Management | Restricted content discovery, data access governance reports, agent access insights (`Start-SPOM365AgentAccessInsightsReport`) | GA | SAM or a Copilot licence | SharePoint admin center reports | [107] |
| Teams, Exchange | Default Teams user policies applied to new agent users; Exchange controls page redirects to generic EAC guidance | Unclear | Teams, Exchange | Teams admin center; message trace | [41][31] |
| Purview | DLP for local agents | Conflict: "now in preview" (Ignite blog) vs preview January 2027 (roadmap 577862) | Unpublished | n/a | [143][147] |

### 3.6 Detect

| Service | Capability | Status | Licence | Where evidence shows up | Src |
|---|---|---|---|---|---|
| Defender XDR | `Settings` > `Security for AI` master switch; on by default after Agent 365 onboarding | No label | Agent 365; Security Administrator | Checklist `Agent 365` = `Done` | [72] |
| Defender for Cloud Apps | Microsoft 365 app connector with at least `Microsoft 365 activities` and `Microsoft Entra ID Management events` selected (`Microsoft Entra Users and groups` is selected by default and is a prerequisite for all monitoring); it provides investigation and advanced hunting for agent activity, and without it Copilot Studio agent alerts and incidents do not appear in Defender. Tenants that connected before January 2026 must select all default components and connect again | GA | MDA | `CloudAppEvents` | [72][89] |
| Defender XDR | Agent threat detection (jailbreak, cross-prompt injection, secret leakage and others); detect only; Foundry agents only once published (unpublished and playground-only agents are not supported) | Preview | Agent 365 (since 2026-07-01) | `AlertInfo`, `AlertEvidence`, incidents | [76][78] |
| Defender XDR | Agent posture risk and recommendations | Preview; not in GCC | Agent 365 | `Assets` > `AI agents` risk columns | [80] |
| Defender for Endpoint | AI agent runtime protection for local agents (`Disabled`/`Audit`/`Block`); Windows only | Learn: Preview (2026-11-20); Ignite blog: GA (conflict) | MDE P2, M365 E5, Agent 365 or E7 | Alert `Suspicious AI prompt injection` | [87][143] |
| Entra ID Protection | Offline agent risk; in on-behalf-of flows risk is attributed to the user | Preview | P2 during preview | `riskyAgents` | [60] |
| Agent 365 | Registry `Risks` column combining Entra, Defender and Purview; can lag up to 1 hour | Updated experience rolling out | Premium | Registry | [6] |
| Microsoft Sentinel | "Agent 365" solution: connector writes `UnifiedAgentObservability`; Agent Identities connector writes `EntraAgentIdentities`, `EntraAgentIdentityBlueprintPrincipals`, `EntraAgentIdentityBlueprints`, `EntraAgentUsers`; ships no analytics rules | Public preview per Microsoft GitHub and blog; not on Learn | Sentinel meters | Sentinel data lake tables | [146] |
| Microsoft (cross-product) | Dynamic Agent Risk: one risk level per agent across portals | Announced as preview; no Learn page | Not stated | Not documented | [143] |

### 3.7 Respond

| Service | Capability | Scope and caveat | Status | Evidence | Src |
|---|---|---|---|---|---|
| Entra | `Disable` an agent identity or a blueprint (`Disable in all tenants` for multitenant blueprints); sponsors can disable but not re-enable | New tokens refused; already-issued tokens until expiry except where CAE applies (unclear) | No label | Sign-in failures; audit | [48][50] |
| Entra | CA kill-switch templates | Tenant-wide; does not stop creation of identities | No label | CA results | [48] |
| Entra ID Protection | `Confirm compromise` with a risk-based CA block | Offline detections lag | Preview | `riskyAgents` | [60][58] |
| Agent 365 | Registry `Block`, soft `Delete` (30 days), `Permanently delete` | Agent Builder and Copilot Studio blocked in Copilot and other hosts; SharePoint and Foundry agents only in Copilot Chat; credentials and connections are not revoked | No label; Core | Soft-delete, restore and permanent-delete events are recorded in the audit log, operation name not given [8]; no page maps a registry action to `BlockedAgent` or `DeletedAgent`, which sit under `Microsoft 365 Admin Center Agent Management activities`, scoped to Copilot agents in the admin center [94]; a `Block` is not documented to write any record (B32, Q17) | [8][94] |
| Agent 365 | Tools registry server or tool block | Gateway-routed calls only | See 3.4 | 403 or 200 `ToolNotAvailable` | [19][122] |
| Defender XDR | Real-time protection Block rule | Cannot undo a side effect that already happened; Agent 365 Block rules defined before 2026-07-01 stopped enforcing on that date and must be redefined under `Settings` > `Security for AI` > `Policies & rules` > `Real-time protection` [78]; Copilot Studio rules from the legacy onboarding must be re-created before 2026-12-23 | See 3.4 | `BehaviorInfo` (replaced legacy rule alerts from 2026-07-01 [78]) | [77][78] |
| Power Platform | Quarantine (`SetAsQuarantined`) or PPAC `Block`; admin delete removes the agent and its Agent ID | Quarantine stops all channels except maker test; delete destroys evidence | No banner | `isBotQuarantined` | [128][133] |
| Foundry | Block, SoftDelete, HardDelete through Agent 365 or Entra; endpoint disable or deployment stop for older agents | Only agents created on or after 2026-10-23 16:00 UTC obey Entra and Agent 365; up to 10 minutes | No label | Foundry `state` | [117] |
| Intune via Agent 365 | `Block` on Local Agents or Shadow AI writes an Intune policy (for example `A365 - Block OpenClaw`) | All Intune-enrolled managed Windows devices; 15 minutes to 8 hours; Node.js run type shared by several agents | Frontier preview | Intune policy status | [4][5] |
| Agent 365 | Instance `Block` or `Delete` for agent users | Deletion purges after 30 days; licences not released automatically | No label | Instance list; audit | [28] |

### 3.8 Audit

| Service | Capability | Status | Licence | Where evidence shows up | Src |
|---|---|---|---|---|---|
| Purview Audit | Runtime operations `AIInvokeAgent`, `AIExecuteTool`, `AIInferenceCall`, `AIGuardrail`; admin operations `BlockedAgent`, `UnblockedAgent`, `DeployedAgent`, `RemovedAgent`, `DeletedAgent`, `UpdatedAgent`, `UpdatedTenantSettings` | GA | Core; Audit Standard keeps 180 days | Unified audit log; `Search-UnifiedAuditLog` | [94][97] |
| Purview Audit | `CopilotInteraction` with `AgentId`, `AgentName`, `JailbreakDetected`, `XPIADetected` | GA | Audit Standard | Unified audit log | [95] |
| Entra | Agent sign-ins (`agentSignIn`, `Is Agent` filter) and audit with `agentType`, `blueprintId` | Portal GA; Graph access beta | 7 days Free, 30 days P1/P2 | Entra `Monitoring & health` | [47] |
| Azure Monitor | `SigninLogs.Agent` and `Agent` columns in the service-principal, non-interactive and managed-identity sign-in tables | GA | Log Analytics charges | Log Analytics / Sentinel | [135] |
| Defender XDR | `CloudAppEvents` agent action types `InvokeAgent`, `InferenceCall`, `ExecuteToolBySDK`, `ExecuteToolByGateway`, `ExecuteToolByMCPServer` | Table GA; agent action types unclear | MDA connector | Advanced hunting | [75][24] |
| Agent 365 | Observability store (30 days, tenant default geography) and agent activity sync to Application Insights (`OTelSpans`, `OTelEvents`, `OTelResources`; up to 10 syncs) | Store no label; sync Preview | Sync free for first-party agents; Premium for third-party | Application Insights | [17][18] |
| Azure API Management | MCP request rows with tool name and conversation ID; agent identity not a default dimension | No label | APIM tier | Application Insights `requests` | [124] |

### 3.9 Govern lifecycle

| Service | Capability | Status | Licence | Where evidence shows up | Src |
|---|---|---|---|---|---|
| Agent 365 | Publish requests and approval (`Publish to store`, `Reject submission`); updates return to review | No label | Core | Request state; Package API `requestStatus` | [30][34] |
| Agent 365 | Policy templates: two locked defaults plus custom templates; apply only to new activations | No label; AI-teammate templates Frontier | Premium | Owning portals | [10] |
| Agent 365 | Agent management rules (`Apply template` one-time, ownerless rules), tags, tenant access settings | No label | Rules Premium; settings Core | Rule runs | [11] |
| Entra ID Governance | Custom agent lifecycle policies (sponsor reconfirmation every 30 to 730 days, minimum sponsors, inactivity) | Conflict: GA in Entra blogs, Preview in licensing table | Premium | Notifications; object state | [62][65][144] |
| Entra ID Governance | Default inactivity policy: notify at 60 days, disable at 90, delete at 455 | Preview | All tiers including Free | Object state | [63] |
| Entra ID Governance | Lifecycle Workflows sponsor tasks for movers and leavers | GA | Premium | Workflow run history | [64] |
| Entra | Delete and restore (30-day soft delete per object; restoring an application does not restore its service principal or children) | Documented | Entra | Entra audit | [49] |
| Agent 365 | Multi-tenant agent management through GDAP or Entra Tenant Governance | Public preview; not GCC | Core; risk and activity need Agent 365 on the end user | Per-tenant results | [16] |

### 3.10 Measure value

| Service | Capability | Status | Licence | Where evidence shows up | Src |
|---|---|---|---|---|---|
| Agent 365 | Overview dashboard (active users, agent run-time, registry sync) and per-agent `Activity` tab | No label | First-party insights Core; third-party Premium | MAC; CSV | [15][2] |
| Agent 365 | Usage insights for Microsoft-built agents without an Agent 365 licence | "Now GA" per Ignite blog | Qualifying M365 subscription | MAC | [143] |
| Copilot cost management | Copilot Credits, identity and resource spending policies; consumption by user, group, agent, service | GA | Core rows in service description | `Copilot` > `Cost Management` | [35][2] |
| Agent 365 Business Analytics | Spend, adoption, use cases, assisted hours | Frontier preview | 50 Copilot licences per Learn vs 1 per Ignite blog (conflict); third-party data Premium | `https://aka.ms/a365analytics` | [36][143] |
| Agent 365 | Use-case classification of agent sessions | Frontier preview; on by default; no backfill | Frontier tenants with at least 50 Copilot licences | Activity tab; Agent Map `Group by` | [157] |

---
## 4. Join keys: following one agent across services

No single identifier appears in every surface. The agent identity GUID comes closest, because for an agent identity the object ID and `appId` are equal [44]. Use object IDs for directory joins and client IDs for token and log joins [55].

### 4.1 Join-key table

| Identifier | Agent 365 | Entra | Defender | Purview | Sentinel / Log Analytics | Intune / Windows 365 | Foundry | Copilot Studio / Power Platform |
|---|---|---|---|---|---|---|---|---|
| **Agent identity ID** (object ID = `appId`) | Registry `Data & Tools` `Agent ID`; Package API `agentIdentityId`; span `gen_ai.agent.id` | Agent identities `Object ID`; token `oid`, `azp`/`appid`; sign-in app ID column | `AgentsInfo.EntraAgentId`; `CloudAppEvents.RawEventData.TargetAgentId` (invoke records) or `AgentId` (tool and chat records); real-time protection `Exclude` list | Not documented as a column (unclear) | `AADServicePrincipalSignInLogs.ServicePrincipalId` / `AppId`; `SigninLogs.Agent` | n/a | Agent identity per agent; Azure RBAC assignments target this ID | PPAC `entraAgentId`; agent `Metadata` |
| **Blueprint `appId`** | Span `microsoft.a365.agent.blueprint.id`; `a365.generated.config.json` | Audit `blueprintId`; token `xms_par_app_azp`; `Blueprint App ID` filter | `AgentsInfo.EntraBlueprintId` (whether app ID or object ID is not stated); `RawEventData.TargetAgentBlueprintID` / `AgentBlueprintId` | n/a | `SigninLogs.Agent.parentAppId` | n/a | One blueprint per Foundry agent | PPAC `entraAgentBlueprintId`; all Copilot Studio agents share `25664c89-cea5-4ab6-b924-a54fd8a19ae0` |
| **Agent user object ID and UPN** | Registry `Agent User ID`; span `microsoft.agent.user.id`, `microsoft.agent.user.email` | User object linked by `identityParentId`; token `idtyp=user`, `xms_sub_fct` 13; audit `agentIDuser` | `RawEventData.UserId` on tool and chat records | Policy scopes, IRM, eDiscovery custodian (instance as user) | Sign-in tables `UserId` | Windows 365 for Agents pool assignment; Cloud PC sessions | n/a | n/a |
| **Human user** (on-behalf-of caller) | Span `user.id`; active-user export (UPN) | Token subject in on-behalf-of flows | `CloudAppEvents.AccountObjectId`; `AlertEvidence.AccountObjectId`; `BehaviorInfo.AccountObjectId` | Audit `UserId`; prompt copies in the running user's mailbox | `OTelSpans` `user.id`, `user.email` (activity sync) | Device primary user | `callerObjectId` in diagnostic logs (Entra-authenticated calls) | PPAC `ownerId`, `createdBy`; threat detection payload user object ID |
| **Inventory agent ID** | Package `id` (example values start `P_`) | n/a | `AgentsInfo.AgentId` (string; new value after a local-agent reinstall); `ExposureGraphNodes` `NodeProperties.rawData.aiAgentMetadata.id` | n/a | Same columns if streamed (support unclear) | n/a | n/a | n/a |
| **Platform / observability ID** | Span `microsoft.a365.agent.platform.id`; Copilot Studio `gen_ai.agent.platformid` = `<environmentId>_<botId>` | n/a | `AgentsInfo.ObservabilityId`, `SourceAgentId`; `RawEventData.PlatformTargetAgentId` | `CopilotInteraction.AgentId` (for example `CopilotStudio.Declarative.<guid>`) | n/a | n/a | Azure resource ID in registry `Platform details` | `botId`, `environmentId` |
| **Conversation and session** | Span `gen_ai.conversation.id`, `microsoft.session.id` | Sign-in correlation ID (one token issuance) | `RawEventData.ConversationId`, `SessionIdentity` | `CopilotInteraction` thread data | `OTelSpans` trace and span IDs | Windows 365 `sessionId` | `customDimensions` `gen_ai.conversation.id` | Threat detection `conversationId`, `planId` |
| **Device** | Local Agents `Detected devices` (`Device name` only) | Device ID in sign-in device details | `localAgentMetadata.aadDeviceId`; `DeviceId` in `BehaviorInfo`, `AlertEvidence` | Endpoint DLP device attribute | Device tables | Entra device ID; Cloud PCs named `CPCA-`, model `Cloud PC for Agents` | n/a | n/a |
| **MCP server and tool** | Tools registry name (for example `mcp_MailTools`); BYO `serverName`; span `gen_ai.tool.name` | Each Entra-protected server has its own service principal | `AgentsInfo.McpServers` (URLs); `localAgentMetadata.localMcps`; `ExecuteToolByGateway` rows | `AIExecuteTool` | GSA `NetworkAccessGenerativeAIInsights` (`tools/call`) | n/a | `allowed_tools`; `approvedMcpEndpoints` | MCP connector in data policies |
| **Gateway correlation ID** | Tools registry block response | n/a | n/a | n/a | APIM `x-correlation-id`; `ApiManagementGatewayLlmLog.CorrelationId` | n/a | Foundry gateway `X-Correlation-Id` | Copilot Studio `x-ms-correlation-id` |
| **Tenant ID** | Span `microsoft.tenant.id`; ingestion route | Token `tid` | n/a | n/a | `TenantId` | n/a | n/a | n/a |

Sources for the table: [24][34][6][15][44][45][47][74][75][83][85][95][93][135][18][112][114][117][126][133][22][124][69][129].

### 4.2 Recommended join spine

1. Start from the registry or `AgentsInfo` latest row (`summarize arg_max(Timestamp, *) by AgentId`) [74].
2. Pivot on `EntraAgentId` to Entra objects, sign-in logs, PPAC inventory and Azure role assignments [74][133].
3. Pivot on the agent identity GUID to `CloudAppEvents` runtime events (`TargetAgentId` on invoke records) [24].
4. Pivot on `ConversationId` to tool calls, gateway logs and Application Insights spans [24][124].
5. For local agents, pivot on `aadDeviceId` and the exposure graph `NodeId` to devices and accounts [85].
6. For agents without an Entra identity (Agent Builder, SharePoint, most local and synced connected-platform agents), the spine stops at `AgentId` plus `ObservabilityId` or `SourceAgentId` [74][127].

Draft KQL (untested; validate in a lab before relying on it):

```kusto
// Resolve the invoked agent on Agent 365 runtime events and attach inventory
let Inventory = AgentsInfo
    | summarize arg_max(Timestamp, *) by AgentId
    | project EntraAgentId = tostring(EntraAgentId), AgentId, Platform, LifecycleStatus;
CloudAppEvents
| where ActionType in ("InvokeAgent", "InferenceCall", "ExecuteToolBySDK", "ExecuteToolByGateway", "ExecuteToolByMCPServer")
| extend InvokedAgent = tostring(coalesce(RawEventData.TargetAgentId, RawEventData.AgentId)),
         ConversationId = tostring(RawEventData.ConversationId)
| join kind=leftouter Inventory on $left.InvokedAgent == $right.EntraAgentId
```

### 4.3 Join pitfalls

| Pitfall | Effect | Workaround | Src |
|---|---|---|---|
| On invoke records, `AgentId` describes the **caller**; for a human caller it is all zeros | Joining on `AgentId` returns nothing or the wrong agent | Use `TargetAgentId` on invoke records | [24] |
| Classic app registrations (unmigrated Copilot Studio agents, custom agents not built from a blueprint) have `appId` different from the service principal object ID | Equality joins between telemetry and `EntraAgentId` fail | Map through the service principal object; migrate to Agent ID | [74][24] |
| All Copilot Studio agents share one blueprint | Blueprint pivots cannot separate Copilot Studio agents | Pivot on the agent identity or `botId` | [127] |
| `EntraIdSpnSignInEvents` has no agent column | Defender-only hunting cannot tell agent sign-ins apart | Export Entra logs to Log Analytics and use `SigninLogs.Agent`, or join on known agent IDs from `AgentsInfo` | [82][135] |
| `ObservabilityId` formats differ by platform (community reports `T_` for Agent Builder, plain GUID for Copilot Studio, `SPO_` for SharePoint) and are empty for local agents | String joins miss rows | Resolve all IDs from the inventory row first | [148] [community] |
| Usage report "Agent ID" is a Microsoft 365 app ID, not an Entra object | Value reports cannot be joined directly to security data | Map through the Package API | [34] |
| Some Entra audit records leave `agentType` empty; Graph beta needs `Prefer: include-unknown-enum-members` for agent enum values | Detections miss agents | Watchlist of agent IDs from `AgentsInfo` and Graph | [47][154] [community] |
| Local agents can share one single-instance identity across every installation | Sign-ins cannot be tied to a device or person | Attribute per device from MDE `aadDeviceId` and GSA `Devices` | [53][85][68] |

---

## 5. Signal-flow map

### 5.1 Diagram

```mermaid
flowchart LR
  subgraph RT["Agent runtimes"]
    CSR["Copilot Studio"]
    FDR["Foundry"]
    SDR["SDK agents with the OpenTelemetry Distro"]
    M3R["Agent Builder and Copilot agents"]
    TPR["Connected platforms"]
    LCR["Local agents"]
  end
  subgraph EPS["Enforcement points"]
    TOK["Entra token service"]
    GWY["Tooling gateway and APIM"]
    RTP["Defender real-time protection"]
    GSAE["GSA client"]
    MDER["MDE sensor"]
  end
  subgraph STO["Stores"]
    OBS["Agent 365 observability store, 30 days"]
    XDR["Defender advanced hunting"]
    PVA["Purview unified audit"]
    LAW["Log Analytics and App Insights"]
    LAKE["Sentinel data lake"]
  end
  subgraph USE["Consumers"]
    MAC["MAC registry, Activity, Risks"]
    INC["Defender incidents"]
    IDP["ID Protection"]
    IRM["Purview IRM and DSPM"]
    SEN["Sentinel analytics"]
  end
  CSR -->|"spans"| OBS
  FDR -->|"spans if a365LoggingEnabled"| OBS
  SDR -->|"spans"| OBS
  M3R -->|"spans"| OBS
  TPR -->|"pull, Frontier"| OBS
  FDR -->|"traces"| LAW
  OBS -->|"CloudAppEvents via M365 connector"| XDR
  OBS -->|"AIInvokeAgent family"| PVA
  OBS -->|"activity sync, preview"| LAW
  OBS -->|"Sentinel connector, preview"| LAKE
  OBS --> MAC
  TOK -->|"sign-in logs"| LAW
  TOK -->|"offline risk"| IDP
  GWY -->|"requests, correlation ID"| LAW
  GWY -->|"ExecuteToolByGateway"| XDR
  RTP -->|"BehaviorInfo"| XDR
  LCR --> MDER
  LCR --> GSAE
  MDER -->|"AgentsInfo LocalAgents, alerts"| XDR
  MDER -->|"detections"| MAC
  GSAE -->|"GenAI Insights, traffic"| LAW
  XDR --> INC
  XDR --> SEN
  PVA --> SEN
  PVA --> IRM
  LAW --> SEN
  LAKE --> SEN
  IDP --> MAC
  INC --> MAC
  IRM --> MAC
```

### 5.2 Who sends what to whom

| From | Signal | To | Table, field or view | Latency stated | Retention | Status | Src |
|---|---|---|---|---|---|---|---|
| Copilot Studio | Agent identity and registry entry at creation, drafts included | Entra, registry | Entra audit; registry | At creation (seconds) | n/a | GA wording | [126][127] |
| Copilot Studio, Agent Builder | Inventory rows | PPAC inventory | `entraAgentId`, `botId` | About 15 minutes | n/a | GA | [133] |
| Foundry (published agents) | Registry entry and activity | Agent 365 | `a365Status` `Enabled` / `Disabled` / `NotLicensed` | Not documented | 30 days | No label; ARM API `2026-03-15-preview` | [115][116] |
| Custom SDK agents | OpenTelemetry spans (`invoke_agent`, `execute_tool`, `chat`) | Agent 365 ingestion | Ingestion results per sink | Not stated; HTTP 200 does not prove ingestion; spans rejected with `tenant_not_licensed` unless at least one user has Agent 365 or E7 assigned | 30 days | No label; Distro recommended | [25][26] |
| Connected platforms | Agent lists | Registry | Connection detail | Manual `Sync agents` only on Learn | Records persist until deleted manually | Unclear | [12] |
| Connected platforms (5) | Sessions, exceptions, runtime | Activity tab, Defender | Activity | Anthropic 5 to 10 minutes; Salesforce at each sync, first sessions up to 2 hours | 30 days | Frontier preview | [13][32][33] |
| Agent 365 store | Runtime events | Defender | `CloudAppEvents` agent action types | Not stated; needs the MDA Microsoft 365 connector | 30 days in advanced hunting; up to 90 days from 2026-11-15 for eligible customers (Defender Suite, M365 E5 or E7; ISOC Preview) | Table GA | [75][72][81] |
| Agent 365 store | Audit operations | Purview | `AIInvokeAgent`, `AIExecuteTool`, `AIInferenceCall`, `AIGuardrail` | Audit search typically 60 to 90 minutes | 180 days (Standard) | GA | [94][96][97] |
| Agent 365 store | Spans | Customer Application Insights | `OTelSpans`, `OTelEvents`, `OTelResources` | Continuous | Per workspace | Preview | [18] |
| Agent 365 store | Unified observability | Sentinel data lake | `UnifiedAgentObservability` | Not stated | Up to 12 years in the lake | Public preview (GitHub, blog); community reports empty tables | [146][136] |
| Agent 365 registry | Inventory snapshot | Defender | `AgentsInfo` | Snapshot cadence not published | 30 days; excluded from the 90-day ISOC extension | Preview | [74][81] |
| Entra token service | Agent sign-ins, CA results | Entra logs, Log Analytics | `agentSignIn`; `SigninLogs.Agent` | Near real time (not quantified) | 7 days Free, 30 days P1/P2 in portal | GA | [47][135] |
| Entra ID Protection | Agent risk | CA, registry `Risks` | `riskyAgents`, `agentRiskDetections` | Offline detections | 90 days | Preview | [60] |
| Entra, Defender, Purview | Risk signals | Registry `Risks` | `Risks` column | Up to 1 hour behind the security portals | n/a | Rolling out | [6] |
| All portals | Agent counts | Each portal | `Total agents` | Should converge within a few days | n/a | Shared definition available | [7] |
| Defender real-time protection | Block and audit decisions | Defender | `BehaviorInfo`, `BehaviorEntities` | Inline | 30 days; up to 90 days from 2026-11-15 for supported, enabled behavior sources (eligible customers) | Rule status see 3.4; both tables Preview and not available in GCC | [77][83][81] |
| MDE sensor | Local agents and MCP servers | Defender, Agent 365 pages | `AgentsInfo` `LocalAgents`; `ExposureGraphNodes` | Not stated | 30 days in hunting | GA (Windows, macOS); WSL and macOS VS Code extension entries Preview | [85][86] |
| MDE via MDA | Cloud app usage from devices | Defender for Cloud Apps | Discovered apps | Within 2 hours | 90 days | GA | [88] |
| MDA Microsoft 365 connector | Service-principal activity | Defender | `CloudAppEvents` | 24 to 72 hours after first enablement | 30 days in hunting; up to 90 days from 2026-11-15 for eligible customers | GA | [89][81] |
| GSA client | Prompts (supported apps, TLS inspection) and MCP `tools/call` content | Log Analytics | `NetworkAccessGenerativeAIInsights` (joins traffic logs by Transaction ID) | Not stated | Not stated | Preview | [69] |
| APIM / AI Gateway | MCP request per call | Application Insights | `requests` with `gen_ai.tool.name`, `gen_ai.conversation.id` | Not stated | Per workspace | No label | [124] |
| Agent 365 Tools registry | MCP approval | Copilot Studio | Tool availability | Up to 30 minutes | n/a | Preview tab | [19] |
| Agent 365 Local Agents / Shadow AI | Block | Intune | Intune policy | 15 minutes to 8 hours | n/a | Frontier preview | [4] |
| Agent 365 or Entra | Block or delete | Foundry runtime | Foundry `state` | Up to 10 minutes | n/a | No label | [117] |
| Work IQ admin | MCP policy change | Work IQ service | Policy | Up to 24 hours | n/a | Unclear | [40] |
| Purview | DLP policy (Copilot location) | Copilot orchestration | DLP evaluation | Up to 4 hours | DLP alerts 30 days | Mixed | [98] |
| Power Platform | Data policy re-evaluation | Agents | Runtime enforcement | Usually within 1 hour, up to 24 hours | n/a | GA | [131] |
| MAC Frontier setting | Feature exposure | Users | Feature visibility | About 3 hours | n/a | Frontier | [38] |

---
## 6. Deployment dependency graph and recommended order

### 6.1 Dependency graph

An arrow means "must be in place before". Steps in the same row of the table below can run in parallel once their arrows are satisfied.

```mermaid
flowchart TD
  S0["S0 Data-handling decisions: privacy review, Foundry opt-outs, prompt evidence"]
  S1["S1 Licences and eligibility; Frontier decision"]
  S2["S2 Roles through PIM"]
  S3["S3 Close uncontrolled creation and consent channels"]
  S4["S4 Evidence pipeline: audit, Entra export, MDA connector, Sentinel"]
  S5["S5 Accept Agent 365 terms; confirm automatic registration and Security for AI"]
  S6["S6 Identity foundation: blueprints, sponsors, attributes, migrate legacy agents"]
  S7["S7 Conditional Access in report-only; kill switches staged"]
  S8["S8 Data pre-staging: labels, SharePoint limits, Teams and Exchange"]
  S9["S9 Tenant agent settings and policy templates"]
  S10["S10 ID Governance: access packages, sponsor tasks, lifecycle policies"]
  S11["S11 Register non-automatic agents; instrument telemetry"]
  S12["S12 Tool governance: registry, gateway, locked backends, tool threat protection"]
  S13["S13 Harness runtime protection: audit then block"]
  S14["S14 Network: GSA forwarding, TLS inspection, MCP and prompt policies"]
  S15["S15 Purview DLP simulation then enforcement; IRM; retention"]
  S16["S16 Endpoint: MDE, runtime protection, Intune blocks, compliance plus CA"]
  S17["S17 Connected platforms and reconciliation"]
  S18["S18 Detections, Sentinel analytics, SOC agents"]
  S19["S19 Agent instances and billing gates (Frontier)"]
  S20["S20 Acceptance tests and kill-switch drill"]
  S21["S21 Multi-tenant and value reporting"]
  S0 --> S1 --> S2 --> S3 --> S4 --> S5
  S5 --> S6 --> S7
  S5 --> S8
  S6 --> S9
  S7 --> S9
  S8 --> S9
  S6 --> S10
  S5 --> S11
  S6 --> S11
  S11 --> S12
  S7 --> S12
  S4 --> S13
  S11 --> S13
  S7 --> S14
  S8 --> S15
  S14 --> S15
  S7 --> S16
  S4 --> S16
  S5 --> S17
  S4 --> S18
  S13 --> S18
  S9 --> S19
  S10 --> S19
  S12 --> S20
  S13 --> S20
  S15 --> S20
  S16 --> S20
  S18 --> S20
  S19 --> S20
  S17 --> S20
  S20 --> S21
```

### 6.2 Steps, prerequisites and reasons

| Step | Do this | Prerequisites | Why here | Src |
|---|---|---|---|---|
| S0 | Privacy and works-council review; set `a365LoggingEnabled=false` on Foundry resources with residency limits; decide Defender prompt evidence, MDE `PromptEvidenceCollection`, GSA prompt logging, Copilot Studio cross-region setting | None | Collection starts automatically once terms are accepted and cannot be backfilled or undone. Defender agent data is stored in the EU (EU and UK tenants) or the US (all others); the observability store has no Advanced Data Residency | [116][17][72][79][87] |
| S1 | Confirm eligibility (M365 E5, or E3 plus Defender Suite and Purview Suite, Business Premium, A5, or E7); assign Agent 365 to delegating users, owners and sponsors; P1 for CA, P2 for agent risk; Entra Internet Access for GSA; MDE P2 for local agents; SAM or a Copilot licence for SharePoint controls; decide Frontier separately | S0 | Most enforcement points are Premium and missing in GCC. Telemetry is rejected unless at least one user has Agent 365 or E7 assigned | [140][2][65][25][3] |
| S2 | Put Global Administrator, AI Administrator, Agent ID Administrator, Privileged Role Administrator, Conditional Access Administrator and Security Administrator behind PIM; keep Global Administrator for consent, Frontier terms, activity sync and CLI permission grants | S1 | Several steps hard-require Global Administrator; separating duties limits blast radius | [9][22] |
| S3 | Set `Users can create agent blueprints` to No; restrict user consent; Managed Environments for Copilot Studio makers | S2 | By default any user can create blueprints; every blueprint principal is a new creation channel; consent phishing through multitenant blueprints has been demonstrated [community] | [46][151] |
| S4 | Verify unified audit (`Get-AdminAuditLogConfig`); export Entra sign-in, audit, risk and Graph activity logs to the Sentinel workspace; connect the MDA Microsoft 365 connector with both extra components, keeping the default `Microsoft Entra Users and groups` (tenants that connected before January 2026 reselect all default components and connect again); onboard Sentinel to the Defender portal | S3 | Every later control needs evidence. Entra portal retention is 7 or 30 days; only Log Analytics tables carry the `Agent` column | [47][135][72][89] |
| S5 | Accept Agent 365 terms; confirm `Settings` > `Security for AI` > `Get started` shows `Enable` On and `Agent 365` Done; confirm Copilot Studio, Agent Builder and Foundry agents appear; keep the Copilot Studio blueprint enterprise app enabled | S4 | Built-in registration happens without work, but identity provisioning fails if the shared blueprint app is disabled | [72][126][115] |
| S6 | Inventory legacy agents (app registrations, unmigrated Copilot Studio agents, Foundry agents created before 2026-10-23 16:00 UTC); define custom security attributes; one blueprint per trust boundary with federated credentials; assign owners and sponsors; avoid or document inheritable permissions | S5 | CA and ID Protection for agents act only on Agent ID objects; the blueprint is both blast radius and kill switch; inherited scopes are invisible in the portal | [57][117][42][51][155] |
| S7 | CA in report-only: block-all for agent identities with an attribute allow-list; agent-user policies; agent-risk policy; kill-switch templates staged; then switch on | S6; Intune enrolment for compliance conditions; GSA for compliant network | "Users" policies do not reach agent users. Without `Agent execution environments (Preview)` cloud agents fail compliance with no way to comply | [57][58][59] |
| S8 | Labels with VIEW and EXTRACT grants that name agent identities; `EnableAIPIntegration`; DSPM data risk assessment; RAC, RCD, DAG reports; decide `AllowSharingOutsideRestrictedAccessControlGroups`; Teams policies and Exchange mail flow for agent users | S5 | Own-identity agents accumulate access, and anything shared with them can reach anyone who talks to them | [93][106][107][29][41] |
| S9 | Tenant agent settings (`Agent and plugin access`, `User access`, `Sharing`); custom policy templates referencing existing CA, access packages and attributes; verify each default-template policy is on in its own portal | S6, S7, S8 | Templates apply only to new activations and reference Entra objects that must already exist | [10][11] |
| S10 | Access packages for agent permissions; Lifecycle Workflows sponsor tasks; a scoped custom lifecycle policy pilot; review exclusions before enabling the default inactivity policy | S6 | Without a sponsor, expiry and reconfirmation notices go nowhere; the default policy can disable rarely run agents | [61][64][62][63] |
| S11 | Register agents that do not self-register (`a365 setup all --agent-registration-only`, bulk `AgentRegistration` rows); instrument custom agents with the Microsoft OpenTelemetry Distro and check ingestion results | S5, S6 | An Entra identity alone does not create a registry record; uninstrumented agents produce no runtime evidence | [22][23][26][25] |
| S12 | Publish MCP servers on APIM v2 or the AI Gateway resource with static tool lists and `validate-azure-ad-token`; lock backends so the gateway is the only caller; connect the Tools gateway (Global Administrator); add tool threat protection (pre-invocation first) | S7, S11 | A block written before traffic is forced through the gateway gives false assurance. The `AIGateway` SKU of API Management stops working on 2027-01-15 | [122][21][125] |
| S13 | Defender real-time protection `Default` rule in audit, then scoped Block rules (re-create legacy Copilot Studio rules before 2026-12-23); Copilot Studio external threat detection with `Block the query`; Foundry guardrails and `toolControls` | S4, S11 | Audit data tunes detection types; block rules can only exclude agents that have an Entra agent ID | [77][129][118][119] |
| S14 | GSA forwarding profile, client and TLS inspection; MCP firewall (allow by default while discovering); prompt-injection policies; Secure Web and AI Gateway for Copilot Studio environments (re-save custom connectors) | S7 | Every GSA AI feature needs forwarding and TLS inspection, and MCP and prompt policies bind only through a CA security profile | [67][70][71] |
| S15 | Purview DLP in simulation (Copilot location, agent instances by security group, endpoint, network), then enforce; IRM so `Risky Agents` appears; Communication Compliance, retention and eDiscovery runbooks | S8, S14 | Simulation never blocks; network DLP needs the GSA enforcement point; only audit, classification and Compliance Manager are automatic | [98][99][93][101] |
| S16 | MDE onboarding in active mode with real-time protection (platform `4.18.26090.9` or later for discovery); runtime protection in Audit on a pilot, then Block; Intune properties catalog; Agent 365 Block only after impact review; software compliance plus CA | S4, S7 | Local pages depend on MDE; the Intune block targets all enrolled Windows devices and one Node.js run type shared by several agents | [85][87][4][109][145] |
| S17 | Connected platforms with least-privilege keys (trim the published Bedrock cross-account policy); allow the Agent 365 outbound IPs; sync and reconciliation runbook | S5 | Sync is manual and source deletions are not reconciled | [12] |
| S18 | Migrate `AIAgentsInfo` content to `AgentsInfo`; custom detections and Sentinel analytics on GA tables; give SOC agents (Security Copilot, Sentinel MCP clients) their own identities and least privilege | S4, S13 | Detection features are mostly Preview; SOC agents are agents too | [74][78][137][139] |
| S19 | Frontier only: AI Teammates licences or Resources for Agents billing; spending policies that cover agent users; activate templates; create instances | S9, S10 | Windows 365 for Agents checkout fails if no spending policy covers the agent user | [27][37][35][113] |
| S20 | Run acceptance tests (section 9.5) and a kill-switch drill, including the Foundry legacy exception | All above | Proves each layer and its bypass closure | [117] |
| S21 | Multi-tenant through GDAP or Tenant Governance; Business Analytics access policies; value baselines | S20 | Tenants where the admin has only read-only access stay visible, but actions such as Block can't be applied there [16] | [16][36] |

---

## 7. Licensing and role prerequisites per capability

Licence column gives the minimum Microsoft states. "Premium" = Agent 365 or E7 [2]. Role names are exact Entra built-in roles unless marked Azure or product roles.

| Capability | Licence (minimum stated) | Service description class | GCC | Least role to configure | Least role to view | Src |
|---|---|---|---|---|---|---|
| Enable Agent 365 | One user with Agent 365 or E7; eligible base (E5, or E3 plus Defender Suite and Purview Suite, Business Premium, A5) | n/a | Agent 365 purchasable in GCC since 2026-10-01; GCC High and DoD not announced (unclear) | Global Administrator (terms) | AI Reader | [1][140][2][158][159] |
| Registry, governance actions, owners | Core | Core | Yes | AI Administrator | AI Reader, Global Reader | [2][9] |
| Agent Map, management rules, policy templates, Graph registry API | Premium | Premium | Map, rules, templates yes; Graph API no | AI Administrator | AI Reader | [2][14][10] |
| Connected platforms sync | Core per service description; premium per Licensing FAQ (conflict) | Core | Yes | AI Administrator | AI Reader | [2][140][12] |
| Tools registry and tool control | Core | Core | Tools registry no | AI Administrator | AI Reader | [2][19] |
| Tools gateway (APIM / AI Gateway) | Agent 365 plus APIM or AI Gateway billing | Not stated (unclear) | Unclear | Global Administrator to connect; Azure role `A365 MCP Gateway Policy Operator` held by Agent 365 | APIM reader roles | [21][122] |
| Tool threat protection | "Defender or Purview licence" (SKU not named) | Not listed | Unclear | Azure APIM owner; mode in Defender | n/a | [23] |
| Entra Agent ID objects | All Entra customers | Core | Yes | Agent ID Administrator; Agent ID Developer to create blueprints | Viewing needs no admin role | [65][2] |
| Graph application permission grants to agents | Free | n/a | Yes | Privileged Role Administrator (Application Administrator cannot grant Graph app roles) | Global Reader | [56][23] |
| Conditional Access for agents | E7, or Agent 365 plus Entra ID P1 or M365 E3 | Premium | Yes | Conditional Access Administrator | Security Reader | [57][2] |
| Agent risk CA and ID Protection for agents | Above plus Entra ID P2 or M365 E5; P2 during preview | Premium | Yes | Security Administrator | Security Reader | [60][65] |
| Access packages and sponsor workflows | Premium (E7, or Agent 365 plus P1/E3) | Premium | Yes | Identity Governance Administrator; Lifecycle Workflows Administrator | Global Reader | [61][64][2] |
| Agent lifecycle policies | Agent 365 or E7 | Premium | Yes | Lifecycle Workflows Administrator or AI Administrator | Global Reader | [62][65] |
| Default inactivity policy | All tiers including Free | n/a | Yes | Lifecycle Workflows Administrator (unclear) | Global Reader | [63][65] |
| GSA network controls for agents (MCP firewall, prompt injection, discovery) | Entra Internet Access (or Entra Suite, E7) and Agent 365 | Premium (SASE row) | No | Global Secure Access Administrator plus Conditional Access Administrator | Global Secure Access Log Reader | [67][68][2] |
| Defender agent inventory, posture, detection, real-time protection | Agent 365 (since 2026-07-01) | Premium | Discovery only in GCC | Security Administrator | Security Reader; URBAC `Security data basics (Read)` | [78][73][2] |
| Local agent discovery | MDE Plan 2 (E5, E7); commercial only. Risk level, risk indicators and recommendations for local agents need E7, or Agent 365 plus MDE P2; MDE P2 alone gives discovery, inventory and advanced hunting | Shadow sync Core with E5/E7 footnote | No | Security Administrator | Security Reader | [85][2] |
| Local agent runtime protection | MDE P2, M365 E5, Agent 365 or E7 | n/a | No | Security Administrator; Intune Administrator for the profile | Security Reader | [87] |
| Local Agents and Shadow AI pages; OpenClaw block | Frontier; E3 to view Local Agents; E5 to view Shadow AI; block needs E5 or E7 | Core and Premium with E5/E7 footnote | No | AI Administrator (which role can press Block is unclear) | One of the roles listed on the page | [4][5][2] |
| Intune device compliance in agent CA; Windows 365 for Agents enrolment | Premium; Windows 365 for Agents billing | Premium | Compliance yes; enrolment no | Intune Administrator; Windows 365 Administrator | Global Reader | [2][111][112] |
| Purview audit and eDiscovery search of agent activity | Core | Core | No | Compliance Administrator | Audit Logs role group | [2][94] |
| Purview DLP, labels, IRM, Communication Compliance, DSPM AI observability, retention for agents | Premium | Premium | No | Compliance Administrator | Content viewers separately (`Content Explorer Content Viewer`) | [2][93] |
| Purview for non-Microsoft AI apps and agents | Pay-as-you-go through Azure | n/a | No | Compliance Administrator | n/a | [102][103] |
| SharePoint RAC, RCD, agent access insights | SAM or at least one Microsoft Copilot licence | n/a | Unclear | SharePoint Administrator | SharePoint Administrator | [106][107] |
| Copilot Studio Agent ID, quarantine, data policies | Copilot Studio / Power Platform; Managed Environments for some controls | n/a | Copilot Studio in GCC and GCC High | Power Platform Administrator; PP API `CopilotStudio.AdminActions.Invoke` | Global Reader | [126][128][131] |
| Foundry identity, availability governance, approved tools | Azure; Agent 365 licence for data into Agent 365 | n/a | Unclear | Foundry roles (Foundry User to disable endpoints); `Azure AI Owner` for start and stop from MAC | Azure Reader | [114][117][115] |
| Agent activity sync | Free for first-party agents; Premium for third-party; Azure Monitor charges | n/a | Unclear | Global Administrator; Azure `Monitoring Metrics Publisher` on the DCR | Workspace reader | [18] |
| Sentinel Agent 365 solution | Sentinel meters | n/a | Lake not in Azure Government regions | Global Administrator for the connector | Security Reader | [146][136] |
| Agent instances (AI teammates) | Frontier; AI Teammates licence or Resources for Agents credits | n/a | No | Global Administrator or AI Administrator | AI Reader | [27][37] |
| Copilot Credits spending policies | Copilot Credits (pay-as-you-go, packs, P3) | Core rows | No | Billing Administrator or Global Administrator (AI Administrator can edit, not create) | Reports Reader | [35][2] |
| Business Analytics | Frontier; 50 Copilot licences per Learn, 1 per Ignite blog; Premium for third-party data | Core/Premium split by row | No | Global Administrator, AI Administrator or Viva Insights administrator | Access-policy members | [36][143][2] |
| Security Copilot agents used by the SOC | Security Compute Units; E5 and E7 include 400 SCU per 1,000 users per month up to 10,000 | n/a | Unclear | Security Administrator | Security Reader | [139] |

Licensing rules that shape the design:
- Licences attach to people. Required: users who delegate their access to on-behalf-of agents, and the owner, sponsor or manager of agents with their own access. No multiplexing. An agent tied to an unlicensed user is out of compliance, enforced contractually, not technically [140].
- The same FAQ also says licences are needed only for users of premium capabilities, which conflicts with the rule above (unclear) [140].
- Since 2026-07-01, Defender security for Copilot Studio and Foundry agents needs an Agent 365 licence; Defender for Cloud Apps and Defender for Cloud licences no longer cover it [78]. Defender for Cloud words the scope as agent discovery and security posture for Foundry agents and third-party cloud agents; Defender CSPM still discovers Foundry accounts and projects, and Defender for AI Services still protects Foundry Models such as Azure OpenAI [91][78]. The page does not define an "Agent 365-eligible license". An admin-led Agent 365 trial covers 25 seats for 30 days, with a banner in the Microsoft 365 admin center showing days left; enterprise customers are told to contact their Microsoft account team [78].
- Viewing the registry needs a role, not a licence [9].

---
## 8. Coverage by agent type

Key: **Yes** = Microsoft documents the control for this agent type. **Cond** = works only under the stated condition. **No** = Microsoft says it does not apply, or no path exists. **?** = not stated (unclear; see section 10).

### 8.1 Matrix

| Control | M365 Copilot agents (Agent Builder, SharePoint) | Copilot Studio | Foundry | SDK / custom (Agent 365 SDK, own code) | Connected platforms (AWS, Google Cloud, Salesforce, others) | Local agents (OpenClaw, Claude Code, Copilot CLI, others) | Shadow AI (unsanctioned SaaS and apps) |
|---|---|---|---|---|---|---|---|
| Registry record | Yes, automatic [6][7] | Yes, automatic [6][126] | Yes, automatic when Agent 365 integration is on [115] | Cond: CLI or bulk registration [22][23] | Cond: after a manual sync [12] | Cond: separate Local Agents page, not in `Total agents` [4][7] | Cond: separate Shadow AI page [5] |
| Entra Agent ID (own identity) | No: Agent Builder agents get no Agent ID [127]; SharePoint agents not stated (unclear) | Cond: new agents get one by default since mid-2026 (start date unclear); legacy agents need migration [126] | Cond: agents created on or after 2026-10-23 16:00 UTC [114][117] | Yes, through blueprint and agent identity [42][22] | ? Most platforms; documented through `configure-third-party-agents` for some [52][12] | Cond: through `authenticate-local-agent` where the agent supports it [53] | No |
| Agent-targeted Conditional Access | No (users' own CA applies) | Cond: enforced only in Teams channel [126] | Cond: Agent ID agents only [57][117] | Yes [57] | ? | Cond: device compliance plus CA on the human sign-in [145] | Cond: through GSA and user CA only [68] |
| ID Protection agent risk | No | Cond: Agent ID agents [60] | Cond [60] | Yes [60] | ? | No | No |
| ID Governance (access packages, lifecycle) | No | Cond [61][62] | Cond [61][62] | Yes [61][62] | ? | No | No |
| Admin center `Block` (catalog availability) | Cond: Agent Builder agents are blocked in Copilot and other hosts (Outlook, Teams, other Microsoft 365 apps); SharePoint agents only in Copilot Chat [8] | Yes: Copilot and other host products [8] | Cond: Copilot Chat availability only [8] | ? Not stated in [8] (unclear) | ? Block mapping to the source platform unclear [12] | Cond: Local Agents page Block writes the Intune OpenClaw baseline only [4][108] | No direct block; use Defender for Cloud Apps unsanctioning [90] |
| Entra block or disable (runtime) | No for Agent Builder (no Agent ID) [127]; SharePoint agents not stated (unclear) | Cond: agents with an Agent ID; Microsoft notes a Teams agent can stop responding without an error when its Agent ID is disabled or blocked; other channels not stated (unclear) [127][48] | Cond: runtime disablement only for agents created on or after 2026-10-23 16:00 UTC; earlier agents keep running under a legacy exception [117] | Yes: a disabled agent identity can't authenticate; takes effect at token refresh (B9) [48] | No by default: synced agents get no Entra identity [12] | Cond: only where the agent signs in with an Agent ID [53] | No |
| Tools gateway (APIM) | No | Cond: MCP tools routed through the gateway [21] | Cond: through Foundry tool governance or APIM [118] | Cond: only if the agent is pointed at the gateway [21] | No | No | No |
| Tool threat protection (APIM) | No | Cond: delegated tokens only [123] | Cond: delegated tokens only [123] | Cond: delegated tokens only [123] | No | No | No |
| Defender inventory and posture | Yes [73] | Yes [73] | Yes [73] | Cond: if registered and instrumented [73][13] | Cond: through Agent 365 sync (unclear depth) [73] | Yes: MDE device discovery [85] | Cond: Cloud App discovery [90] |
| Defender real-time protection (harness) | No | Preview: tool invocations, standard harness only [77][129] | Preview [77] | Cond: GA for calls to Agent 365 Tooling Servers; other tools not stated [77] | No | No | No |
| MDE runtime protection | No | No | No | No | No | Preview per Learn, GA per Ignite blog (conflict) [87][143] | No |
| Purview audit | Yes [94][95] | Yes [94] | Cond: through Purview for Foundry and data collection [102][116] | Cond: if instrumented with the distro [13][26] | Cond: pay-as-you-go for some non-Microsoft agents [103] | No (endpoint DLP events only) [100] | Cond: network DLP and DSPM through GSA [99] |
| Purview DLP | Yes, Copilot location [98] | Yes, agent-to-human traffic [98][93] | Cond [102] | Cond [93] | ? | Conflict: Ignite blog vs roadmap 577862 [143][147] | Cond: network DLP through GSA [99] |
| Insider Risk for agents | Cond: `Risky AI usage` scores the user [101][93] | Yes: `Risky Agents` (Preview) [101] | Yes: `Risky Agents` (Preview) [101] | Cond: instance named in policy; `Risky Agents` coverage unclear [93][101] | No | ? | No |
| GSA network controls | Cond: user traffic only | Cond: Secure Web and AI Gateway for environments [71] | ? | Cond: if traffic flows through a GSA client | No | Cond: HTTP MCP only; stdio not visible [67] | Yes [68][70] |
| Intune block or compliance | No | No | No | No | No | Cond: OpenClaw baseline, coarse `node.exe` block [108][145] | No |
| OpenTelemetry observability into Agent 365 | Yes, built in | Yes, built in | Cond: `a365LoggingEnabled` [116] | Cond: Microsoft OpenTelemetry Distro [26] | Cond: third-party observability [13] | No | No |

### 8.2 Reading the matrix

- Only SDK and custom agents built on Agent ID reach the full stack. Every other type loses at least one plane.
- Agent Builder and SharePoint agents run under the user's identity. They inherit the user's CA and DLP but cannot be targeted as agents in Entra [57][98].
- Copilot Studio is the most common type. Its agent-targeted CA applies only in Teams, so the harness (real-time protection, external threat detection) and Power Platform data policies carry the load [126][129][131].
- Foundry splits at 2026-10-23 16:00 UTC. Agents created earlier do not have Agent ID and miss the Entra and registry-block controls [117].
- Connected-platform agents are records, not enforcement subjects. Control stays on the source platform. Agent 365 shows them after a manual sync [12].
- Local agents depend on MDE and Intune. They are outside `Total agents` and are visible only on the Frontier pages [4][7].
- Shadow AI is a network and SaaS discovery problem (GSA, Defender for Cloud Apps), not a registry problem [5][68][90].

---
## 9. Gaps, bypass paths, compensating controls and preview-only items

### 9.1 Consolidated gap register

Status tag: **[P]** means the affected control is Preview or Frontier preview. "Plane" refers to section 1.

| # | Gap or bypass path | Plane | Consequence | Compensating controls | Src |
|---|---|---|---|---|---|
| B1 | Gateway bypass: Agent 365 does not route agents through a customer tools gateway. Registry tool blocks and BYO block or delete act only on gateway traffic | Enforcement | A blocked tool is still callable directly with a valid token | Lock backends so only the gateway can call them (`validate-azure-ad-token` with the gateway as only allowed client, private networking); server-side authorisation; bypass test in section 9.5 | [21][20][122] |
| B2 | Silent denials: tool-level blocks and tool threat protection return HTTP 200 with `isError: true` (`ToolNotAvailable`); only server blocks return 403 `AccessBlockedByGateway` | Signal | Monitoring keyed on HTTP status misses blocks; agents may retry or improvise | Parse JSON-RPC bodies; alert on `ToolNotAvailable`; keep `x-correlation-id` | [21][123] |
| B3 | Tool threat protection needs a delegated user token; app-only callers are not supported **[P]** | Enforcement | Autonomous agents, the riskiest class, get no gateway content checks | Defender real-time protection for Agent 365 Tooling Servers (GA); server-side argument checks; deny-by-default tool lists | [123][77] |
| B4 | Copilot Studio external threat detection allows the call when the provider does not answer within about 1 second, unless set to `Block the query` **[P]** | Enforcement | A slow or failed provider fails open | Set `Block the query`; watch provider health | [129] |
| B5 | Copilot Studio enforces agent-targeted CA only in the Teams channel | Identity | Other channels skip agent CA | Power Platform data policies limiting channels; advanced connector policies; GSA for Copilot Studio | [126][131][132] |
| B6 | Agent-targeted CA does not apply to on-behalf-of tokens; the human is the subject. Agent users are not covered by "Users" policies | Identity | Assistive agents pass with the user's CA result; existing MFA or location policies skip agent users | Target the agent's resource app in user CA; dedicated agent-user policies | [57][59] |
| B7 | CA covers only Entra token flows: not API keys, classic service principals, blueprint tokens creating identities, or security defaults | Identity | Non-Entra credentials escape every identity control | Inventory and remove API keys; migrate to Agent ID; network and gateway controls | [57] |
| B8 | Foundry agents created before 2026-10-23 16:00 UTC ignore Entra and Agent 365 Block and Delete; no end date for the exception | Response | Kill switch appears to work but legacy agents keep running | Disable endpoints or stop deployments in Foundry; re-create on Agent ID; inventory by creation date | [117][114] |
| B9 | Disable or block takes effect at token refresh; continuous access evaluation applies only to some resources (agent CAE behaviour unclear) | Response | Tokens keep working for up to their lifetime | Short token lifetimes; revoke at the resource; time the kill switch in the drill | [48][57] |
| B10 | Admin center `Block` does not necessarily revoke connected-service permissions or credentials, and its reach depends on the agent type: SharePoint and Foundry agents are blocked only in Copilot Chat [8]. Runtime disablement is a separate Entra control (8.1) | Response | A blocked agent may still act through other hosts | Pair with Entra disable, grant revocation and source-platform action | [8][117] |
| B11 | No Agent ID for Agent Builder agents or connected-platform registry entries (SharePoint agents not stated) | Identity | Agent CA, ID Protection and ID Governance do not see them | Govern through user access, Microsoft 365 admin center controls, Purview; treat registry-only agents as unmanaged | [127][12] |
| B12 | `Total agents` excludes local agents and Entra-only identities | Discover | Inventory under-counts | Reconcile Entra agent identities, `AgentsInfo`, Local Agents page and registry; register with CLI or bulk | [7][22][23] |
| B13 | Connected-platform sync is manual and does not reconcile deletions at the source | Discover | Stale or missing records | Scheduled sync runbook; reconcile against source inventory | [12] |
| B14 | Purview DLP for agent instances documents only agent-to-human traffic (Teams, email, OneDrive and SharePoint); agent-to-tool and agent-to-agent are not listed; the agent is not told it was blocked | Data | Data can leave through tools | Gateway and tool controls; Defender real-time protection `Secret exfiltration`; test V4 pattern | [93][98] |
| B15 | Purview data security for Foundry and SDK agents applies only with user context; app-only is audit-only | Data | App-only agents get no DLP enforcement | Restrict app-only agents to non-sensitive tools; gateway checks | [102] |
| B16 | Label inheritance for agent output is described differently across pages (unclear) | Data | Output may carry a weaker label | Test with sample files; DLP on output locations | [93][98] |
| B17 | Policy templates apply only to new activations; `Apply template` is one-time | Govern | Older agents drift | Scheduled re-apply; compare template targets with live CA | [10] |
| B18 | Lifecycle state is not transactional across the registry, Entra, runtimes and billing; only Foundry documents a 1:1 mapping | Govern | An agent shown as blocked can still run elsewhere | Per-platform runbook with verification at each store | [117][8] |
| B19 | The local-agent Block is coarse and slow: blocks `node.exe` at two paths shared by several agents, targets all Intune-enrolled Windows devices, takes 15 minutes to 8 hours | Endpoint | Collateral damage and delay; non-Intune devices untouched | Impact review first; MDE runtime protection; software compliance plus CA | [108][4][145] |
| B20 | MDE runtime protection is Windows only and misses certificate-pinned or HTTP/3 traffic; post-tool checks cannot undo actions | Endpoint | macOS and Linux agents and some traffic escape | Intune and device compliance; GSA; restrict developer agents to managed Windows or Cloud PCs | [87] |
| B21 | GSA sees only forwarded and TLS-inspected traffic; stdio MCP servers and JSON-RPC batches are invisible; MCP firewall rules can silently fail to match [community] **[P]** | Network | False confidence for local tools and cloud runtimes | MDE for local; gateway for cloud; test each rule | [67][150] |
| B22 | Secure Web and AI Gateway for Copilot Studio misses orchestration, Bing, Dataverse and SQL knowledge, Computer Use and child agents; old custom connectors bypass it until re-saved | Network | Uncovered exfiltration paths | Re-save connectors; data policies; Defender real-time protection | [71] |
| B23 | Observability stores keep 30 days; Purview Audit Standard keeps 180 days | Audit | Evidence decays before many investigations start | Export to Sentinel or the data lake; Audit Premium; activity sync to Azure Monitor | [17][18][97] |
| B24 | Telemetry and prompt evidence hold sensitive content | Data | Collection itself becomes a data-protection risk | S0 decisions; role-scoped content viewers; residency settings | [17][79][116] |
| B25 | Users can create blueprints by default; multitenant blueprints have been used for consent phishing [community] | Identity | Shadow agents and attacker-controlled blueprints | Creation toggle off; restrict consent; review blueprint principals | [46][151] |
| B26 | Inheritable permissions are invisible in the portal [community analysis] **[P]** | Identity | Reviewers miss real access | Query Graph beta; decode test tokens; access reviews on blueprints | [51][152] |
| B27 | Blueprint credentials can create and impersonate every child identity [community analysis] | Identity | One stolen secret compromises a fleet | Federated credentials, no secrets; one blueprint per trust boundary | [42][155] |
| B28 | `Mail.*` application permissions are not blocked for agents | Data | An agent could read every mailbox | Do not grant tenant-wide `Mail.*`; scope Exchange access (support for agent identities unclear) | [56] |
| B29 | Work IQ MCP policy is tenant-wide only and takes up to 24 hours | Constrain tools | No per-agent rule; slow rollback | Choose scopes carefully; keep writes blocked by default | [40][39] |
| B30 | Most Premium controls are absent in GCC; GCC High and DoD are not covered (unclear) | All | Missing enforcement in government clouds | Check each service description row; compensate with native product controls | [2] |
| B31 | Identifier chaos: object ID equals appId for agent identities, empty `agentType` on some records, no agent column in `EntraIdSpnSignInEvents`, usage report `Agent ID` is an app ID | Signal | Joins fail silently; detections miss agents | Watchlist of agent appIds from `AgentsInfo`; join on the spine in section 4.2 | [45][82][74] |
| B32 | Many admin actions have no named audit operation (tools approve or block, gateway connect, template changes, instance creation) | Audit | Control changes may lack evidence | Change records; Azure Activity Log for APIM policy writes; recheck Purview audit periodically | [94][8] |
| B33 | Tool poisoning: server operators can change tools after approval | Constrain tools | An approved server may expose new tools | Static allowed-tool lists in the gateway; re-evaluation on change | [21][20] |
| B34 | Instrumentation-dependent visibility: custom agents are visible only if they emit a root `invoke_agent` span with tenant and agent IDs | Signal | Uninstrumented agents produce no evidence | Require the distro; reject deployment without ingestion proof | [26][25][24] |
| B35 | Licence lapse quietly stops telemetry (`tenant_not_licensed`) and Defender agent features | Signal | Detection stops without an alert | Licence monitoring; ingestion health alerts | [25][78] |

### 9.2 Preview-only and Frontier-only capabilities

Anything here should be labelled as such in the guide and kept out of a production control baseline unless the organisation accepts preview terms.

| Capability | Status as Microsoft states it | Src |
|---|---|---|
| Local Agents page, Shadow AI page, local agent Block | Frontier preview | [4][5][3] |
| Agent instances (AI teammates), agentic users, Business Analytics | Frontier preview | [27][36][3] |
| CA conditions `Agent risk (Preview)`, `All agent users (Preview)`, `Agent execution environments (Preview)` | Preview | [57][58][59] |
| ID Protection for agents | Preview | [60] |
| Agent lifecycle policies | Unclear (see 10) | [62] |
| GSA MCP firewall, AI agent discovery, prompt-injection protection | Preview | [67][68][70] |
| Defender real-time protection for Foundry and Copilot Studio | Preview (Tooling Servers GA) | [77] |
| Defender agent threat detection, agent posture risk (cloud and local), `AgentsInfo`, `BehaviorInfo` and `BehaviorEntities` | Preview | [76][80][84][83] |
| MDE runtime protection for local agents | Preview on Learn, GA per Ignite blog | [87][143] |
| Tool threat protection (APIM / AI Gateway) | Preview | [123] |
| Tools gateway connect and BYO MCP servers | Preview | [21][20] |
| IRM `Risky Agents` | Preview | [101] |
| Sentinel Agent 365 solution | Public preview (GitHub and blog only) | [146] |
| Copilot Studio external threat detection | Preview | [129] |
| Foundry tool-level guardrail intervention points | Preview | [119] |

### 9.3 Status conflicts between sources

| Item | Source A | Source B | Treatment in the guide |
|---|---|---|---|
| MDE runtime protection for local agents | Preview [87] | GA [143] | Treat as Preview until the Learn page changes |
| Purview DLP for local agents | Available per Ignite blog [143] | Roadmap item with a later date [147] | Treat as not yet available; open question |
| Connected platforms licence | Core in service description [2] | Premium per Licensing FAQ [140] | Plan for Premium; open question |
| Business Analytics licence threshold | 50 Copilot licences [36] | 1 licence [143] | Use the Learn figure; open question |
| Copilot Studio Agent ID default start (end of the environment opt-out) | May 2026 on the identity pages `admin-use-entra-agent-identities` [126] and `govern-agents-identities-overview` [127] (both 2026-08-21) | July 2026 on the Copilot Studio What's new page, under its July 2026 heading [160] (2026-11-04) | Cite both and plan for a May-July 2026 rollout window; check the blueprint creation date in the tenant; open question Q21 |
| AI Administrator and access packages (Q27) | AI Administrators may not configure Entra access package policies: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions (2026-09-23) [8] | The AI admin can create and apply access packages; both pages agree it cannot do Conditional Access: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template (2026-07-08) [10] | Follow the newer page: give template access packages to an Identity Governance role, not AI Administrator; test in the lab |
| Licence for first-party (Foundry) data collection (Q28) | Agent 365 licences are needed for data collection only for third-party agents: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview (2026-10-20) | Foundry data collection needs an active Agent 365 licence, tenant consent and `a365LoggingEnabled`; `a365Status` can read `NotLicensed`: https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection (2026-09-29) [116] | Plan a licence for Foundry collection; check `a365Status` in the lab |
| Default template licence auto-assignment (Q29) | The default template assigns the licence to every hired agent instance at activation: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions (2026-09-23) [8] | At GA, licensing is per user and agents need no licence of their own; per-instance licences are a Frontier (AI teammates) model: https://learn.microsoft.com/en-us/microsoft-agent-365/frontier (2026-11-30) [3] | Treat auto-assignment as Frontier-only (unclear); watch licence counts during the pilot |
| Agent ID 250-creation cap (Q30) | A blueprint principal holding `AgentIdentity.CreateAsManager` is limited to 250 creations: https://learn.microsoft.com/en-us/entra/agent-id/agent-id-creation-channels (2026-11-05) [46] | 250 agent identities per blueprint, only for non-Microsoft platforms using app-only permissions; delegated calls, Foundry and Copilot Studio exempt: https://learn.microsoft.com/en-us/entra/agent-id/faq (2026-11-13) [55] | Plan to the lower reading (250 lifetime creations per principal) until tested |
| Early hard delete to free limits (Q30) | `AgentBlueprint_LimitExceeded` and `AgentIdentity_LimitExceeded` count soft-deleted items and tell you to permanently delete: https://learn.microsoft.com/en-us/entra/agent-id/error-codes (2026-11-16) | Permanent deletion of a blueprint principal is blocked; quota frees only after 30 days: https://learn.microsoft.com/en-us/entra/agent-id/faq (2026-11-13) [55] | Assume a 30-day hold on quota for blueprint principals; test hard delete per object type |
| Cascade cleanup on blueprint delete (Q31) | Deleting a blueprint or its principal starts asynchronous cascade cleanup of child identities and agent users: https://learn.microsoft.com/en-us/entra/agent-id/faq (2026-11-13) [55]; Agent ID What's new mentions an "automated cascade cleanup process": https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id (2026-10-23) | Graph does not document cascade; do not rely on it; record child object IDs and check each one: https://learn.microsoft.com/en-us/entra/agent-id/concept-agent-identity-deletion (2026-11-06) and https://learn.microsoft.com/en-us/entra/agent-id/howto-delete-agent-identity (2026-11-06) [49] | Do not rely on cascade; delete and verify each child object in the decommissioning runbook |
| Default inactivity policy disable point (Q32) | Notify at 60 days, disable at 90, delete at 455; Preview: https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy (2026-10-13) [63] | Disables agents inactive for 60 days (Microsoft Tech Community, Entra Ignite blog, 2026-11-17): https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456 | Use the Learn timings; confirm in the lab before enabling |
| ID Protection agent risk detections (Q33) | Eight offline detection types, no Preview label on the page: https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents (2026-06-17) [60] | Six offline risk types: https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin (2026-11-06) | List the eight named detections; keep the status as Preview (3.6) until Learn is consistent |
| Bedrock cross-account policy scope (Q34) | `MAC-AgentSync-Policy` grants `bedrock:InvokeModel`, `bedrock:InvokeAgent`, `bedrock:InvokeInlineAgent`, `bedrock:DeleteAgent` and seven `bedrock-agentcore:Delete*` actions: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/configure-amazon-bedrock-cross-account-access (2026-09-14) | Do not grant delete permissions for a read-only connection: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-amazon-bedrock (2026-09-28); Agent 365 never invokes source agents: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms (2026-11-05) [12] | Remove the Invoke and Delete actions for read-only sync (S17) |
| Agent 365 MCP server status (Q35) | Agent 365 MCP servers are only available to Frontier tenants; scopes labelled (Frontier): https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/mcp-authentication (2026-11-17) | Workload servers labelled (preview), kept for backward compatibility only, not for production or new projects; use Work IQ MCP: https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview (2026-11-18) | Treat as legacy preview behind Frontier; build new labs on Work IQ MCP |
| BYO MCP service principal (Q36) | Prerequisite: the Agent 365 service principal `ea9ffc3e-8a23-4a7d-836d-234d7c7565c1`: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server (2026-11-05) [20] | The same app ID is the "legacy shared" resource app with `McpServers.*.All` scopes, replaced by per-server `Tools.ListInvoke.All`: https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/setup (2026-10-01) | Follow the BYO page for BYO registration; flag for re-check |
| Missing licence on direct OTel ingestion (Q37) | `200 OK` with each span result `rejected`, reason `tenant_not_licensed`: https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts (2026-10-01) and [25] (2026-10-01) | HTTP 403 Forbidden for missing tenant licensing: https://learn.microsoft.com/en-us/microsoft-agent-365/developer/microsoft-opentelemetry (2026-11-10) [26] | Alert on both signals (B35) |
| Agent 365 Frontier eligibility (Q38) | At least one Microsoft E7 licence for Agent 365 preview features: https://learn.microsoft.com/en-us/microsoft-agent-365/frontier (2026-11-30) [3] | Frontier needs at least one Microsoft 365 Copilot or E7 licence: https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents (2026-11-25) [37]; the Frontier page's own FAQ offers Copilot or E7 for the Copilot Frontier setting | Require E7 for Agent 365 Frontier labs |
| Local Agents licence (Q40) | Microsoft 365 E3 to view Local Agents: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local (2026-09-04) [4] | OpenClaw blocking with Intune and syncing Defender-discovered shadow AI agents need Microsoft 365 E5 or E7: https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365 (2026-11-18) [2] | Plan E5 or E7 for blocking; test what an E3-only tenant sees |
| Agent instance deletion (Q41) | Instance accounts and data permanently deleted after 30 days; audit logs kept: https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-agent-instances (2025-11-21) [28] | Deleting can't be undone, yet resources remain 30 days: https://learn.microsoft.com/en-us/microsoft-agent-365/onboard (2026-11-30) | Treat instance delete as irreversible; prefer Block |

### 9.4 Key dates

| Date | Event | Src |
|---|---|---|
| 2026-05-01 | Agent 365 generally available (commercial) | [142] |
| 2026-07-01 | Defender security for Copilot Studio and Foundry agents moves to the Agent 365 licence; existing Agent 365 real-time protection rules set to Block stop enforcing (redefine them under `Policies & rules` > `Real-time protection`) and legacy rule alerts are replaced by `BehaviorInfo` behaviors; `AIAgentsInfo` stays accessible only until this date | [78][74] |
| 2026-10-01 | Agent 365 available to buy in GCC (with Microsoft 365 G7) | [158][159] |
| 2026-10-23 16:00 UTC | Foundry agents created from this point get Agent ID and honour Entra and Agent 365 Block | [117] |
| 2026-11-15 | Eligible customers start receiving up to 90 days of included retention for supported Microsoft Defender data | [81] |
| 2026-12-15 | Power Platform: unmanaged developer environments suspended (lead, not verified) | [134] |
| 2026-12-23 | Legacy Copilot Studio real-time protection onboarding retires; block settings do not migrate | [77] |
| 2027-01-01 | Azure AI Gateway paid billing begins (free allowance 10,000 requests per gateway per month per the GA blog; an Azure Updates entry reportedly says per subscription, unclear). No cached Learn AI Gateway page states pricing or this date | [164] |
| 2027-01-06 | Defender for Cloud Apps file policies retire; recreate them as Microsoft Purview DLP or auto-labelling policies before then | [89][161] |
| 2027-01-15 | APIM `AIGateway` SKU stops working | [125] |
| 2027-01-15 | Power Platform: suspended unmanaged developer environments deleted (lead, not verified) | [134] |
| 2027-03-31 | Sentinel no longer supported in the Azure portal | [138] |
| 2027-05-07 | Foundry Control Plane deprecates custom agents (the pages also say new custom agents can no longer be added); the replacement, external agents, shares only OpenTelemetry telemetry and gives no AI Gateway proxying or gateway-based blocking | [162][163] |

Outline open question O10 (the unexplained 2027-01-06 date in the research notes) is resolved: it is the Defender for Cloud Apps file-policy retirement [89][161].

### 9.5 How to sign off a control

Each control in this map counts as proven only after four legs pass.

1. **Benign baseline.** Run an allowed action through the governed route and see it succeed. A broken route also produces refusals, so a refusal without a passing baseline proves nothing.
2. **Enforce.** Run the forbidden action and see it denied, in the right format (403 or 200 with `isError`, a CA failure, a DLP block).
3. **Evidence.** Find the event in each store named in section 5.2 and join it on the spine in section 4.2.
4. **Bypass leg.** Try the same action by a path that skips the control (direct server call, app-only token, non-Teams channel, device without the GSA client, legacy Foundry agent). Record whether it is blocked or a documented residual risk.

---
## 10. Open questions

Each item is marked (unclear) in the body. Resolve it in a lab tenant or with Microsoft before the guide states it as fact.

| # | Question | Why it matters | Where it appears | Src |
|---|---|---|---|---|
| Q1 | Does continuous access evaluation revoke agent identity and agent user tokens at once on disable, or only at refresh? | Sets the real kill-switch latency | B9, 5.2 | [48][57] |
| Q2 | Which sign-in error code shows that agent CA blocked a token? | Needed for detections and the drill | 3.3, 9.5 | [47][57] |
| Q3 | Are Entra agent lifecycle policies GA or Preview? | Production baseline decision | 7, 9.2 | [62][66] |
| Q4 | When does ID Protection for agents move from P2 to the Agent 365 licence? | Licence planning | 7 | [60][65] |
| Q5 | Which of the connected platforms produce an Entra Agent ID and which produce registry-only records? | Determines identity coverage | 8, B11 | [12][52] |
| Q6 | Is connected-platform sync only manual, and is it Core or Premium? | Inventory freshness and cost | 7, B13 | [12][2][140] |
| Q7 | What is the exact value format of `AgentsInfo.EntraBlueprintId` and how does it map to the blueprint appId? | Join reliability | 4.1 | [74] |
| Q8 | Does the Copilot package admin API ID equal the observability agent ID? | Join reliability | 4.1 | [34][24] |
| Q9 | Is MDE runtime protection for local agents GA or Preview? | Status conflict | 9.3 | [87][143] |
| Q10 | When does Purview DLP for local agents become available? | Status conflict | 9.3 | [143][147] |
| Q11 | Which sensitivity label does agent output inherit when sources carry different labels? | Data protection design | B16 | [93][98] |
| Q12 | What item class or location does eDiscovery use for agent instance content? | Investigation runbooks | 3.7 | [104][93] |
| Q13 | Does Purview DLP cover agent-to-tool and agent-to-agent traffic? | Largest data-exfiltration gap | B14 | [93][98] |
| Q14 | Which identity does the Agent 365 Tooling Gateway present to BYO MCP servers? | Backend lock design | B1 | [20][21] |
| Q15 | Does the Agent 365 Tools gateway support the new AI Gateway resource, and when? | 2027-01-15 SKU removal | 9.4 | [125][122] |
| Q16 | What is the scope of the `A365 MCP Gateway Policy Operator` role (subscriptions, future subscriptions)? | Standing privilege review | 7 | [21][122] |
| Q17 | What are the audit operation names for tools approval, gateway connect, template changes and instance creation? | Evidence for control changes | B32 | [94] |
| Q18 | How does admin center `Block` map to each non-Foundry runtime (SDK, connected platforms)? Does one admin center `Block` click also set the Entra block that Foundry lists under the Agent 365 label `Block`? (The SharePoint scope is answered: Copilot Chat only [8].) | Kill-switch scope | B10, 8.1 | [8][117] |
| Q19 | Is the Business Analytics threshold 50 Copilot licences or 1? | Eligibility | 9.3 | [36][143] |
| Q20 | Which Agent 365 features are available in GCC High and DoD? | Government deployments | B30 | [2][158] |
| Q21 | Did Copilot Studio start creating Agent IDs by default in May 2026 (identity pages) or July 2026 (What's new)? | Migration scope | 8, 9.3 | [126][127][160] |
| Q22 | What does the "Restrict external sharing by agents" tenant setting cover, and which agent types does it reach? | Data sharing design | 3.6 | [11] |
| Q23 | Which role can press Block on the Local Agents page? | Role design | 7 | [4] |
| Q24 | Does the default inactivity policy need a specific role to manage, and which licence tier enforces it? | Lifecycle design | 7 | [63] |
| Q25 | Which SKU satisfies "a Defender or Purview licence" for tool threat protection? | Licence planning | 7 | [123] |
| Q26 | Are the Power Platform environment suspension and deletion dates (2026-12-15, 2027-01-15) current? | Copilot Studio maker environments | 9.4 | [134] |
| Q27 | Can AI Administrator create and apply access packages in a policy template? One page says no, the other says yes; both say no Conditional Access | Least-privilege role design for templates | 3.9, 6.2 S9, 7, 9.3 | [8][10] |
| Q28 | Does Foundry agent data collection need an Agent 365 licence? The admin overview says licences are needed only for third-party agents; the Foundry page needs an active licence plus consent | Licence plan and privacy decision | 3.8, 7, 9.3 | [116]; https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview (2026-10-20) |
| Q29 | Does the default template still auto-assign a licence to each agent instance at GA, or only for Frontier AI teammates? | Unplanned licence consumption | 3.9, 7, 9.3 | [8][3] |
| Q30 | Is the 250-creation cap per blueprint or per blueprint principal, lifetime or current count; do soft-deleted objects count; which objects can be hard-deleted early? | Capacity planning and decommissioning | 3.9, 9.3 | [46][55]; https://learn.microsoft.com/en-us/entra/agent-id/error-codes (2026-11-16) |
| Q31 | Does deleting a blueprint cascade to child agent identities and agent users? The FAQ and What's new say yes; the deletion pages say do not rely on it | Decommissioning completeness | 3.9, B18, 9.3 | [55][49]; https://learn.microsoft.com/en-us/entra/agent-id/concept-agent-identity-deletion (2026-11-06) |
| Q32 | Does the default inactivity policy disable agents at 60 days (Entra Ignite blog) or 90 days (Learn)? | Unexpected agent outages | 3.9, 7, 9.3 | [63]; Entra Ignite blog 2026-11-17 (see 9.3) |
| Q33 | Does ID Protection for agents have eight or six risk detection types, and is it still Preview? | Detection coverage | 3.6, 9.3 | [60]; https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin (2026-11-06) |
| Q34 | Is the Invoke and Delete scope in the published Bedrock `MAC-AgentSync-Policy` a documentation error or intended, given the read-only sync model? | Least privilege on connected platforms | 3.1, 6.2 S17, 9.3 | [12]; https://learn.microsoft.com/en-us/microsoft-agent-365/admin/configure-amazon-bedrock-cross-account-access (2026-09-14) |
| Q35 | Are Agent 365 MCP servers Frontier-only (Foundry page) or preview and legacy (Agent 365 page)? | Tool chapters and lab licensing | 3.4, 9.2, 9.3 | https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/mcp-authentication (2026-11-17); https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview (2026-11-18) |
| Q36 | Is `ea9ffc3e-8a23-4a7d-836d-234d7c7565c1` still the right service principal for BYO MCP registration, given the CLI calls it a legacy shared resource app? | BYO MCP setup | 3.4, 9.3 | [20]; https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/setup (2026-10-01) |
| Q37 | Which response does a missing licence produce on direct OTel ingestion: `200 OK` with `tenant_not_licensed`, or HTTP 403? Does it depend on the route? | Health alerting | B35, 5.2, 9.3 | [25][26] |
| Q38 | Does Agent 365 Frontier need at least one E7 licence, or is a Copilot licence enough? | Lab and reader entitlement | 6.2 S19, 9.2, 9.3 | [3][37] |
| Q39 | Are audit records for agent instances treated as non-user-entity records with a fixed one-year retention, and how long are they kept after the instance is deleted? | Evidence retention | 3.8, B23 | [28]; https://learn.microsoft.com/en-us/purview/audit-solutions-overview (2026-05-18) |
| Q40 | Which licence lets an admin press Block on the Local Agents page (E3 to view versus E5 or E7 in the service description)? Do macOS devices that Defender discovers appear there? Related to Q23 (role) | Local-agent decision matrix | 3.7, 7, B19, 9.3 | [4][2][85] |
| Q41 | Can a deleted agent instance be restored within the 30-day window? | Rollback | 3.7, 9.3 | [28]; https://learn.microsoft.com/en-us/microsoft-agent-365/onboard (2026-11-30) |

---

## 11. Sources

Microsoft Learn pages unless marked. Dates are the page `ms.date` or update date where recorded, as read between 2026-11-25 and 2026-12-03. Community sources are labelled [community] and are never the only support for a status claim.

Entries 110, 121, 141, 149 and 153 are background reading for later chapters and are not cited inline in this map.

1. https://learn.microsoft.com/en-us/microsoft-agent-365/overview (2026-11-11)
2. https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365 (2026-11-18)
3. https://learn.microsoft.com/en-us/microsoft-agent-365/frontier (2026-11-30)
4. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local (2026-09-04)
5. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai (2026-08-25)
6. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview (2026-11-06)
7. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count (2026-11-18)
8. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions (2026-09-23)
9. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms (2026-05-08)
10. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template (2026-07-08)
11. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings (2026-09-03)
12. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms (2026-11-05)
13. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability (2026-09-28)
14. https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map (2026-10-15)
15. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-details (2026-10-20)
16. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-multi-tenant (2026-11-09)
17. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance (2026-10-20)
18. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor (2026-11-17)
19. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers (2026-11-24)
20. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server (2026-11-05)
21. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway (2026-11-05)
22. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-onboarding-cli (2026-09-22)
23. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/bulk-agent-365-onboarding (2026-09-24)
24. https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-attribute-reference (2026-11-10)
25. https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-troubleshooting (2026-10-01)
26. https://learn.microsoft.com/en-us/microsoft-agent-365/developer/microsoft-opentelemetry (2026-11-10)
27. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/create-agentic-user-instances (2026-09-23)
28. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-agent-instances
29. https://learn.microsoft.com/en-us/microsoft-agent-365/share (2026-04-28)
30. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-requests (2026-09-02)
31. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/exchange-online-integration
32. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-anthropic-claude
33. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-salesforce-agent-force
34. https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/package/overview (2026-11-13)
35. https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-credits
36. https://learn.microsoft.com/en-us/a365-business-analytics/introduction (2026-11-23)
37. https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents (2026-11-25)
38. https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier (2026-11-16)
39. https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/permissions (2026-10-30)
40. https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp (2026-06-16)
41. https://learn.microsoft.com/en-us/microsoftteams/manage-policies-for-agents (2025-11-14)
42. https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint (2026-11-06)
43. https://learn.microsoft.com/en-us/entra/agent-id/agent-users (2026-11-06)
44. https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-provision-agent-identities (2026-11-05)
45. https://learn.microsoft.com/en-us/entra/agent-id/agent-token-claims (2026-11-06)
46. https://learn.microsoft.com/en-us/entra/agent-id/agent-id-creation-channels (2026-11-05)
47. https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents (2026-11-06)
48. https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities (2026-11-05)
49. https://learn.microsoft.com/en-us/entra/agent-id/howto-delete-agent-identity (2026-11-06)
50. https://learn.microsoft.com/en-us/entra/agent-id/agent-owners-sponsors-managers (2026-04-16)
51. https://learn.microsoft.com/en-us/entra/agent-id/concept-inheritable-permissions (2026-04-30)
52. https://learn.microsoft.com/en-us/entra/agent-id/configure-third-party-agents (2026-11-06)
53. https://learn.microsoft.com/en-us/entra/agent-id/authenticate-local-agent (2026-11-05)
54. https://learn.microsoft.com/en-us/entra/agent-id/secure-mcp-server-with-entra-id (2026-11-05)
55. https://learn.microsoft.com/en-us/entra/agent-id/faq (2026-11-13)
56. https://learn.microsoft.com/en-us/graph/api/resources/agentid-platform-overview (2026-05-05)
57. https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id (2026-07-31)
58. https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents (2026-07-31)
59. https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-agent-user (2026-07-31)
60. https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents (2026-06-17)
61. https://learn.microsoft.com/en-us/entra/agent-id/agent-access-packages (2026-05-01)
62. https://learn.microsoft.com/en-us/entra/id-governance/agent-lifecycle-policies (2026-10-06)
63. https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy (2026-10-13)
64. https://learn.microsoft.com/en-us/entra/id-governance/agent-sponsor-tasks
65. https://learn.microsoft.com/en-us/entra/fundamentals/licensing (2026-10-07)
66. https://learn.microsoft.com/en-us/entra/fundamentals/whats-new
67. https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall (2026-08-06)
68. https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery (2026-11-22)
69. https://learn.microsoft.com/en-us/entra/global-secure-access/concept-generative-ai-insights
70. https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-ai-prompt-injection-protection (2026-08-28)
71. https://learn.microsoft.com/en-us/entra/global-secure-access/concept-secure-web-ai-gateway-agents (2025-11-03)
72. https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai (2026-10-30)
73. https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory (2026-11-03)
74. https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table (2026-06-03)
75. https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table (2025-05-15)
76. https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection (2026-08-07)
77. https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection (2026-07-01)
78. https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365 (2026-06-02)
79. https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/privacy-defender-agent-365 (2026-05-03)
80. https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment (2026-10-26)
81. https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention (2026-11-24)
82. https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-entraidspnsigninevents-table (2026-07-27)
83. https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table (2026-01-12)
84. https://learn.microsoft.com/en-us/defender-xdr/whats-new (2026-11-16)
85. https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents (2026-11-02)
86. https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix (2026-11-12)
87. https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection (2026-11-20)
88. https://learn.microsoft.com/en-us/defender-cloud-apps/mde-integration (2026-07-03)
89. https://learn.microsoft.com/en-us/defender-cloud-apps/protect-office-365 (2026-07-03)
90. https://learn.microsoft.com/en-us/defender-cloud-apps/set-up-cloud-discovery
91. https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-security-posture (2026-05-18)
92. https://learn.microsoft.com/en-us/security/security-for-ai/security-dashboard-for-ai (2026-04-28)
93. https://learn.microsoft.com/en-us/purview/ai-agent-365 (2026-05-01)
94. https://learn.microsoft.com/en-us/purview/audit-log-activities (2026-11-03)
95. https://learn.microsoft.com/en-us/purview/audit-copilot (2026-08-26)
96. https://learn.microsoft.com/en-us/purview/audit-search
97. https://learn.microsoft.com/en-us/purview/audit-solutions-overview
98. https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about (2026-11-09)
99. https://learn.microsoft.com/en-us/purview/dlp-create-policy-ai-network-data-security (2026-11-23)
100. https://learn.microsoft.com/en-us/purview/endpoint-dlp-learn-about (2026-08-05)
101. https://learn.microsoft.com/en-us/purview/insider-risk-management-monitoring-agents (2026-08-04)
102. https://learn.microsoft.com/en-us/purview/ai-azure-foundry
103. https://learn.microsoft.com/en-us/purview/ai-agents (2026-05-27)
104. https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data (2026-06-19)
105. https://learn.microsoft.com/en-us/purview/retention-policies-copilot
106. https://learn.microsoft.com/en-us/sharepoint/restricted-access-control (2026-07-30)
107. https://learn.microsoft.com/en-us/sharepoint/insights-on-agent-access (2026-05-13)
108. https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings (2026-05-29)
109. https://learn.microsoft.com/en-us/intune/device-configuration/collect-device-properties (2026-07-01)
110. https://learn.microsoft.com/en-us/intune/whats-new/in-development (2026-11-30)
111. https://learn.microsoft.com/en-us/windows-365/agents/identity-security (2026-05-01)
112. https://learn.microsoft.com/en-us/windows-365/agents/device-management-cloud-pcs-agents (2026-07-23)
113. https://learn.microsoft.com/en-us/windows-365/agents/billing-w365a (2026-07-31)
114. https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-identity (2026-10-28)
115. https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration (2026-08-26)
116. https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection (2026-09-29)
117. https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin (2026-10-09)
118. https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools (2026-11-17)
119. https://learn.microsoft.com/en-us/azure/foundry/guardrails/intervention-points (2026-03-02)
120. https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview
121. https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-agent-setup (2026-07-31)
122. https://learn.microsoft.com/en-us/azure/api-management/agent-365 (2026-09-24)
123. https://learn.microsoft.com/en-us/azure/ai-gateway/policy-tool-threat (2026-09-24)
124. https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers (2026-06-23)
125. https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource (2026-10-06)
126. https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities (2026-08-21)
127. https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview (2026-08-21)
128. https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-api-quarantine (2026-07-14)
129. https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider (2026-12-01)
130. https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-agent-runtime-view
131. https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention (2026-10-14)
132. https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies (2026-11-18)
133. https://learn.microsoft.com/en-us/power-platform/admin/power-platform-inventory (2026-11-06)
134. https://learn.microsoft.com/en-us/power-platform/important-changes-coming (not cached; dates are a lead to re-check)
135. https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/signinlogs (2026-08-27)
136. https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-overview
137. https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-get-started (2026-05-07)
138. https://learn.microsoft.com/en-us/azure/sentinel/whats-new (2026-11-16)
139. https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion (2026-06-19)
140. Microsoft Licensing FAQ for Agent 365 (Microsoft): https://www.microsoft.com/licensing/faqs/122
141. Microsoft Agent 365 product page (Microsoft): https://www.microsoft.com/microsoft-agent-365
142. Microsoft Security Blog, Agent 365 generally available (Microsoft, 2026-05-01): https://www.microsoft.com/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/
143. What's new in Microsoft Agent 365, Ignite 2026 (Microsoft Tech Community blog, 2026-11-17, revised 2026-12-02): https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753
144. What's new in Microsoft Entra, December 2026 (Microsoft Tech Community blog): https://techcommunity.microsoft.com/blog/microsoft-entra-blog/whats-new-in-microsoft-entra-december-2026/4556459
145. A guide to governing local AI agents with Intune (Microsoft Tech Community blog, 2026-11-17): https://techcommunity.microsoft.com/blog/IntuneCustomerSuccess/a-guide-to-governing-local-ai-agents-with-intune/4573284
146. Sentinel Agent 365 solution (Microsoft GitHub): https://github.com/Azure/Azure-Sentinel/tree/master/Solutions/Agent%20365
147. Microsoft 365 roadmap item 577862 (Microsoft): https://www.microsoft.com/releasecommunications/api/v1/m365/577862
148. [community] AgentsInfo and CloudAppEvents correlation: https://hybridbrothers.com/posts/agentinfo-cloudappevents-correlation/
149. [community] Agent 365, API Management and MCP governance: https://www.techfabric.com/blog/agent-365-api-management-mcp-governance
150. [community] Entra Internet Access MCP firewall notes: https://cybergeeks.cloud/2026/11/entra-internet-access-mcp-firewall/
151. [community] Consent phishing through third-party agent blueprints: https://www.proofpoint.com/us/blog/threat-insight/BluePhishing-Initial-Access-via-Third-Party-Agent-Blueprint-Consent
152. [community] Blueprint inheritance abuse in Entra Agent ID: https://blog.qualys.com/qualys-insights/2026/12/01/blueprint-inheritance-abuse-in-entra-agent-id-a-hidden-attack-surface
153. [community] Foundry Entra agent identity logging: https://www.cyphora.io/blog/microsoft-foundry/microsoft-foundry-entra-id-agent-identity-logging/
154. [community] Entra ID and AI workflow detection: https://redcanary.com/blog/threat-detection/entra-id-ai-workflows/
155. [community] Agent ID blueprint blast radius: https://securitylabs.datadoghq.com/articles/agent-id-blueprint-blast-radius/
156. https://learn.microsoft.com/en-us/entra/agent-id/control-user-access-agents
157. https://learn.microsoft.com/en-us/microsoft-agent-365/admin/business-use-case-for-agents
158. Introducing Microsoft 365 G7 (Microsoft Cloud Blog, US Government, 2026-09-15, updated 2026-10-01): https://www.microsoft.com/en-us/microsoft-cloud/blog/us-government/2026/09/15/introducing-microsoft-365-g7-intelligence-trust-for-the-mission-ahead/
159. Microsoft Product Terms, Agent 365 (Microsoft): https://www.microsoft.com/licensing/terms/productoffering/Agent365/EAEAS
160. https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new (2026-11-04)
161. https://learn.microsoft.com/en-us/defender-cloud-apps/release-notes (2026-12-03; June 2026 entry)
162. https://learn.microsoft.com/en-us/azure/foundry/control-plane/register-custom-agent (2026-10-28)
163. https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/register-external-agent (2026-11-11)
164. Azure AI Gateway is now generally available (Microsoft Tech Community blog, 2026-11-17): https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-ai-gateway-is-now-generally-available-ship-faster-stay-in-control/4572644
