---
title: "Tool gateways: Agent 365 Tooling Gateway, API Management and AI Gateway"
slug: "tool-gateways"
part: "Part VI. Phase 5: Constrain tools and the agent runtime"
chapter: "24"
order: 24
summary: "Publish an MCP server on a gateway, block it two ways, and make both denials findable, including the one that answers HTTP 200."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses: ["Microsoft Agent 365 or Microsoft 365 E7", "An Azure subscription with Azure API Management on a supported tier, or an AI Gateway resource", "Microsoft Defender and Microsoft Purview, for tool threat protection (Preview)"]
  roles: ["Global Administrator", "AI Administrator", "API Management Service Contributor", "Monitoring Contributor", "Security Reader", "AI Gateway Models User", "AI Gateway Tools User"]
control_objectives: ["CO4", "CO8"]
features:
  - name: "Agent 365 tool governance with Azure API Management"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
  - name: "Agent 365 tool governance with AI Gateway"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365"
    source_date: 2026-09-24
  - name: "Agent 365 Tooling Gateway"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
  - name: "Bring your own (BYO) MCP server registration and server block"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
  - name: "MCP server block in the Agent 365 Tools registry"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
  - name: "Tool-level control in the Agent 365 Tools registry (rolling out)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
  - name: "Tool threat protection with Microsoft Defender and Microsoft Purview"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
  - name: "API Management AIGateway SKU"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
  - name: "Azure AI Gateway resource (Microsoft.ApiManagement/aigateways)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/overview"
    source_date: 2026-10-23
  - name: "MCP servers in Azure API Management (REST-as-MCP and passthrough)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview"
    source_date: 2026-09-11
  - name: "Programmatic MCP server management in API Management"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/manage-mcp-servers-rest-api"
    source_date: 2026-06-23
  - name: "API Management products as the MCP access group"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/govern-mcp-server-products"
    source_date: 2026-06-23
  - name: "MCP server telemetry in Application Insights"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers"
    source_date: 2026-06-23
  - name: "API Management return-response policy"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/return-response-policy"
    source_date: 2024-07-23
  - name: "API Management trace policy"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/trace-policy"
    source_date: 2024-07-23
  - name: "AI Gateway migration tooling (migrate-apim)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/migrate-api-management"
    source_date: 2026-10-25
  - name: "Foundry project toolControls (boundary)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools"
    source_date: 2026-11-17
  - name: "Defender for Endpoint AI agent runtime protection (boundary)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection"
    source_date: 2026-11-20
sources:
  - key: "a365-tools-gateway"
    title: "Manage Tools Gateway"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "a365-byo-mcp"
    title: "Bring your own (BYO) MCP server"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "a365-tools-manage"
    title: "Manage plugins, skills, and MCP servers"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
    accessed: 2026-12-10
  - key: "apim-agent365"
    title: "Govern tools with Microsoft Agent 365 and Azure API Management (preview)"
    url: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
    accessed: 2026-12-10
  - key: "apim-mcp-overview"
    title: "About MCP servers in Azure API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview"
    source_date: 2026-09-11
    accessed: 2026-12-10
  - key: "apim-secure-mcp"
    title: "Secure access to MCP servers in API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers"
    source_date: 2026-09-11
    accessed: 2026-12-10
  - key: "apim-validate-token"
    title: "Validate Microsoft Entra token"
    url: "https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy"
    source_date: 2026-08-18
    accessed: 2026-12-10
  - key: "apim-monitor-mcp"
    title: "Monitor MCP server traffic in Azure API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers"
    source_date: 2026-06-23
    accessed: 2026-12-10
  - key: "apim-rest-mcp"
    title: "Expose REST API in API Management as an MCP server"
    url: "https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server"
    source_date: 2026-04-28
    accessed: 2026-12-10
  - key: "apim-expose-mcp"
    title: "Expose and govern an existing MCP server"
    url: "https://learn.microsoft.com/en-us/azure/api-management/expose-existing-mcp-server"
    source_date: 2026-04-28
    accessed: 2026-12-10
  - key: "apim-products"
    title: "Govern MCP servers with API Management products"
    url: "https://learn.microsoft.com/en-us/azure/api-management/govern-mcp-server-products"
    source_date: 2026-06-23
    accessed: 2026-12-10
  - key: "apim-mcp-rest"
    title: "Manage MCP servers programmatically in API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/manage-mcp-servers-rest-api"
    source_date: 2026-06-23
    accessed: 2026-12-10
  - key: "apim-genai"
    title: "AI gateway in Azure API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities"
    source_date: 2026-05-29
    accessed: 2026-12-10
  - key: "apim-llm-logs"
    title: "Log token usage, prompts, and completions for language model APIs"
    url: "https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-llm-logs"
    source_date: 2026-06-12
    accessed: 2026-12-10
  - key: "apim-return-response"
    title: "Return response"
    url: "https://learn.microsoft.com/en-us/azure/api-management/return-response-policy"
    source_date: 2024-07-23
    accessed: 2026-12-10
  - key: "apim-trace"
    title: "Trace"
    url: "https://learn.microsoft.com/en-us/azure/api-management/trace-policy"
    source_date: 2024-07-23
    accessed: 2026-12-10
  - key: "aigw-agent365"
    title: "Govern tools with Microsoft Agent 365 and AI Gateway"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365"
    source_date: 2026-09-24
    accessed: 2026-12-10
  - key: "aigw-tool-threat"
    title: "Protect tool calls with tool threat protection in AI Gateway"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/policy-tool-threat"
    source_date: 2026-09-24
    accessed: 2026-12-10
  - key: "aigw-migrate"
    title: "Migrate from the AI Gateway tier in API Management"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
    accessed: 2026-12-10
  - key: "aigw-overview"
    title: "What is AI Gateway?"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/overview"
    source_date: 2026-10-23
    accessed: 2026-12-10
  - key: "aigw-concepts"
    title: "AI Gateway concepts"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/concepts"
    source_date: 2026-10-23
    accessed: 2026-12-10
  - key: "aigw-compare"
    title: "AI Gateway and Azure API Management service"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/compare-api-management-service"
    source_date: 2026-10-24
    accessed: 2026-12-10
  - key: "aigw-move"
    title: "Move AI workloads to AI Gateway"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/migrate-api-management"
    source_date: 2026-10-25
    accessed: 2026-12-10
  - key: "fdy-mcp-gateway"
    title: "Govern MCP tools by using a gateway"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "fdy-govern-tools"
    title: "Govern tools in Microsoft Foundry (preview)"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "mde-runtime"
    title: "Set up AI agent runtime protection with Microsoft Defender for Endpoint (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection"
    source_date: 2026-11-20
    accessed: 2026-12-10
  - key: "xdr-cloudappevents"
    title: "CloudAppEvents"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table"
    source_date: 2025-05-15
    accessed: 2026-12-10
  - key: "aigw-ga-blog"
    title: "Azure AI Gateway is now generally available: Ship faster, stay in control"
    url: "https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-ai-gateway-is-now-generally-available-ship-faster-stay-in-control/4572644"
    source_date: 2026-12-04
    accessed: 2026-12-10
  - key: "apim-ignite-blog"
    title: "What's new in Azure API Management at Microsoft Ignite 2026"
    url: "https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "reinhard-prove-block"
    title: "Agent 365 MCP Governance: Prove the Block, Not the Badge"
    url: "https://jannikreinhard.com/agent-365-apim-mcp-governance/"
    source_date: 2026-10-22
    accessed: 2026-12-10
  - key: "xcom-8.2"
    title: "Agent 365 and API Management for MCP tool governance"
    url: "https://www.techfabric.com/blog/agent-365-api-management-mcp-governance"
    source_date: 2026-10-12
    accessed: 2026-12-10
  - key: "xcom-8.3"
    title: "azure-apim-mcp architecture guide"
    url: "https://github.com/jamesiford/azure-apim-mcp/blob/main/docs/architecture-guide.md"
    source_date: null
    accessed: 2026-12-10
---
A gateway block that nobody can see is a policy, not a control. Microsoft documents two denial shapes for a governed Model Context Protocol (MCP) server, and only one is an HTTP error: a blocked server answers `403`, a blocked tool `200`, with a JSON-RPC body carrying `isError`.[^apim-agent365] A dashboard counting non-2xx responses stays flat while every call to that tool is refused.

> **Evidence status:** every product statement here is documented by Microsoft on the dated page cited, read on 2026-12-10, unless marked [community]. Statements labeled Author's inference join documented parts and say so. Nothing here has been run in the book's lab; every test carries *Lab status: Not yet run*.

## What this chapter builds

- An MCP server with a static tool list and a product binding (P24.1).
- A recorded consent: date, approving role, subscriptions in scope (P24.2).
- Four captured exchanges: baseline, server blocked, tool blocked, sibling (P24.3).
- Two saved queries and the `trace` they read (P24.4).
- An Activity Log alert on policy writes and managed-identity roles (P24.5).
- A dated plan off the `AIGateway` SKU (P24.6).

## Prerequisites

| Prerequisite | Detail |
|---|---|
| Earlier chapters | [Chapter 10](/guides/agent-365/admin-roles-privileged-access), [Chapter 11](/guides/agent-365/evidence-logging-audit-retention), [Chapter 12](/guides/agent-365/tenant-enablement-billing), [Chapter 13](/guides/agent-365/device-network-azure-foundations), [Chapter 18](/guides/agent-365/entra-agent-id-design), [Chapter 19](/guides/agent-365/permissions-consent-access-packages) |
| Licenses | Agent 365 or Microsoft 365 E7; an Azure subscription with API Management on a supported tier, or an AI Gateway resource |
| Entra roles | `Global Administrator` to connect the gateway: Microsoft states `AI Administrator` does not support that operation.[^a365-tools-gateway] `AI Administrator` or `Global Administrator` to review and approve a registration, the only roles named for the **Tools** page; none is named for **Block**[^a365-tools-manage] |
| Azure roles | `API Management Service Contributor`, `Monitoring Contributor`, `Security Reader`; **AI Gateway Models User** and **AI Gateway Tools User** on a migrated gateway[^aigw-move] |
| Already true | A telemetry destination configured before anyone relies on it;[^aigw-concepts] a `tools/call` that succeeds; a static tool list[^aigw-agent365] |

## Order of operations

Microsoft documents each step but publishes no sequence, so this is the order this guide recommends.

```mermaid
flowchart TD
  A["P24.1 Publish the MCP server on the chosen target"]
  B["Baseline: a tools/call that succeeds"]
  C["P24.2 Connect the gateway, confirm discovery"]
  D["P24.4 Telemetry destination, trace, two queries"]
  E["P24.3 Block the server, then one tool"]
  F["P24.5 Activity Log alert on policy writes"]
  G["P24.6 Plan the move off the AIGateway SKU"]
  A --> B
  B --> C
  C --> D
  D --> E
  C --> F
  F --> E
  C --> G
```

Four edges carry a reason. The target belongs to P24.1, because tool-level control needs the AI Gateway tier or resource[^apim-agent365] and a wrong target shows up only after the server works. The baseline precedes the block: a refusal with no matching success proves only that something is broken. Telemetry precedes it, because nothing re-emits an unrecorded denial. So do the alert rules: a block written before they exist is never attributed.

Unblocking removes the managed policy,[^apim-agent365] so the block reverses; consent can be withdrawn, though no page says that removes policies already inserted; and the move off the `AIGateway` SKU does not reverse after 2027-01-15.[^aigw-migrate]

## 24.1 Four things are called a gateway

**T24.1 Four objects, one phrase.** The last column is the name used from here on.

| Object | What it is | Status | This book calls it |
|---|---|---|---|
| AI gateway capabilities in API Management | Policies extending the existing API gateway, not a separate offering[^apim-genai] | No label (Learn, 2026-05-29) | API Management's AI gateway policies |
| `AIGateway` SKU on `Microsoft.ApiManagement/service` | The AI Gateway tier | Deprecated (Learn, 2026-10-06)[^aigw-migrate] | the `AIGateway` SKU |
| `Microsoft.ApiManagement/aigateways` | A managed gateway for model and MCP traffic[^aigw-overview] | No Learn label; GA per the blog published 2026-11-17, updated 2026-12-04[^aigw-ga-blog] | the AI Gateway resource |
| **AI Gateway** in the publisher column | The string on discovered servers under **Agents** > **Tools**[^aigw-agent365] | No label (Learn, 2026-09-24) | the **AI Gateway** publisher |

Microsoft concedes the collision: the phrase "AI gateway in API Management documentation can refer to those capabilities rather than the AI Gateway product".[^aigw-compare] The status split matters more. No Learn page gives the AI Gateway resource a status, and its general-availability claim is a blog's.[^aigw-ga-blog] Learn holds the Agent 365 integration at Preview,[^aigw-agent365] while the API Management Ignite post of 2026-11-17 calls that integration generally available.[^apim-ignite-blog] The AI Gateway announcement does not: it calls the product generally available and the tool protection a preview.[^aigw-ga-blog] This book follows Learn, recording the disagreement as C28 in [Appendix B](/guides/agent-365/status).

## 24.2 Publishing an MCP server on API Management

Decide the target first; it fixes what this chapter can enforce. API Management serves MCP routes on supported classic (v1) and v2 tiers,[^fdy-mcp-gateway] but Agent 365 does not support v1, and v2 gets the inventory and the server block only: Microsoft marks tool-level blocking, tool activity observability and tool threat protection for the AI Gateway tier alone.[^apim-agent365] That tier is the `AIGateway` SKU 24.9 retires, and no new ones can be created,[^aigw-migrate] so a new build takes the AI Gateway resource. On v2, P24.3 step 5, AT-24.1's tool leg and 24.5 have no control to reach.

Two publishing modes exist: REST-as-MCP, where a REST API's operations become tools, and passthrough, where API Management fronts an external server.[^apim-mcp-overview] A proxied server has no stored tool list, because API Management forwards `tools/list` upstream,[^aigw-move] so passthrough cannot be governed tool by tool: decide that here, not at P24.3. Streamable HTTP at `/mcp` replaces SSE.[^apim-mcp-overview] Policies at MCP scope apply to every operation exposed as a tool in that server,[^apim-mcp-overview] so the server is the unit of policy, and one product key authorizes calls to every MCP server in the product.[^apim-products]

**Community, unconfirmed.** One practitioner guide puts `validate-azure-ad-token` in the **MCP Server Policy** rather than the API-level policy, because translating to REST reportedly drops `Authorization`.[^xcom-8.3] Microsoft's reference documents the policy, not that placement.[^apim-validate-token]

### P24.1 Publish an MCP server on API Management

Chapter 25's P25.1 assumes a published server. This card produces it.

| Field | Value |
|---|---|
| Owner role (least privilege) | `API Management Service Contributor`, matching the documented need to write APIs, tools, policies and product bindings[^apim-mcp-rest] (the book's reading) |
| Day label | Day 0 |
| Prerequisites | An instance on a supported tier, plus the AI Gateway tier or an AI Gateway resource for anything tool-level: v2 tiers block servers only.[^apim-agent365] A backing REST API with at least one operation, or a reachable external server; an existing product[^apim-mcp-rest] |
| Status of features used | Both publishing modes: No label (Learn, 2026-04-28).[^apim-rest-mcp][^apim-expose-mcp] Programmatic management: No label (Learn, 2026-06-23); pin api-version `2025-09-01-preview` or later[^apim-mcp-rest] |
| Steps | 1. Pick the mode: operations of an existing API,[^apim-rest-mcp] or an external base URL on Streamable HTTP.[^apim-expose-mcp] Passthrough forgoes tool-level control. 2. Set `type` to `"mcp"` with a `path` unique in the instance; `400 Bad Request` usually means one of those.[^apim-mcp-rest] 3. Add the tool sub-resources.[^apim-mcp-rest] 4. Attach the API-scope policy. For outbound access Microsoft documents credential manager, which injects OAuth 2.0 tokens into the calls a server's tools make;[^apim-secure-mcp] avoiding a long-lived shared secret is this guide's preference, not that page's. 5. Bind to a product and record the inbound credential AT-24.1's baseline must present: a valid key where the product requires subscriptions,[^apim-mcp-rest] in `Ocp-Apim-Subscription-Key`.[^apim-products] 6. Record the tool list[^aigw-agent365] |
| Rollback | Remove the product binding, the tools, then the server, and remove tool references before the operations behind them. Deletions need `If-Match`, or the call answers `412 Precondition Failed`[^apim-mcp-rest] |
| Evidence produced | The resource ID and `path`; the tool list; the policy document |
| Acceptance test | AT-24.1 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

## 24.3 Connecting Agent 365, and the grant that comes with it

One toggle, three printed names. The 2026-11-05 page says to turn on the toggle next to **Microsoft Azure**;[^a365-tools-gateway] the API Management page prints **Azure API Management service and AI Gateway**,[^apim-agent365] the AI Gateway page **AI Gateway service and AI Gateway**.[^aigw-agent365] Follow the newest label and expect the others.

Consent is the real decision. Granting it assigns the **A365 MCP Gateway Policy Operator** Azure role at tenant level, and that role discovers supported resources in existing and future tenant subscriptions.[^apim-agent365] A subscription created next year is in scope with nobody approving it again. Governance then runs under Agent 365's app-only identity, so administrators need no separate Azure permissions for actions over AI assets in that gateway.[^apim-agent365] That is this chapter's least-privilege position, and not a choice: Microsoft documents one grant at one scope. Attribution compensates — record who approved it, review its reach, and alert on its writes (P24.5).

### P24.2 Connect Agent 365 to a gateway and verify discovery

| Field | Value |
|---|---|
| Owner role (least privilege) | `Global Administrator`, under PIM and activated for this change only. Microsoft requires it and states `AI Administrator` does not support the operation,[^a365-tools-gateway] so there is no lower option |
| Day label | Day 1 |
| Prerequisites | P24.1 complete; the server registered with the gateway; a static tool list[^aigw-agent365] |
| Status of features used | Integration: Preview (Learn, 2026-09-24).[^aigw-agent365] Agent 365 supports Azure AI Gateway and LiteLLM, each with its own connection process[^a365-tools-gateway] |
| Steps | 1. Open **Agents** > **Settings** > **Gateways**. 2. Turn on the toggle next to **Microsoft Azure**.[^a365-tools-gateway] 3. Grant consent, assigning the role at tenant level.[^apim-agent365] 4. Record the approving role, the date and the subscriptions in scope. 5. In **Agents** > **Tools**, filter on publisher **AI Gateway**; discovery might take a few minutes,[^a365-tools-gateway] so an early check proves nothing. 6. Confirm the list matches P24.1 |
| Rollback | Withdraw consent, then read the policy document: no page states that withdrawal removes policies already inserted |
| Evidence produced | The consent state and date; the approving role; the registry row |
| Acceptance test | AT-24.2 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

A server with a dynamic tool list cannot be governed tool by tool; Microsoft sends you to the AI Gateway portal instead.[^aigw-agent365] And [community]: one practitioner reported a tenant in October 2026 where **Agents** > **Settings** showed no **Gateways** entry, with no cause established.[^reinhard-prove-block] If the entry is missing, this procedure stops.

## 24.4 Two doors, two denials

Blocking a server inserts a managed `return-response` policy at the beginning of inbound; blocking a tool inserts one that prevents execution.[^aigw-agent365] What differs is the answer. A blocked server answers `403`, and unblocking removes the policy.[^apim-agent365] The placeholder stands in for Microsoft's sample correlation value.

```http
HTTP/1.1 403 Forbidden
x-correlation-id: <correlation-id>

{ "error": { "code": "AccessBlockedByGateway", "message": "...", "target": "...",
             "correlationId": "<correlation-id>" } }
```

A blocked tool answers `200`. The refusal travels inside the JSON-RPC result, which sets `isError` and explains why.[^apim-agent365]

```http
HTTP/1.1 200 OK
x-correlation-id: <correlation-id>

{ "jsonrpc": "2.0", "id": 1, "result": { "content": [ ... ], "isError": true,
  "_meta": { "com.microsoft.azure.ai.gateway/denial": {
    "code": "ToolNotAvailable", "correlationId": "<correlation-id>" } } } }
```

The parse path is the difference that bites. The second denial sits three levels inside a successful result, so a client needs a code path it probably lacks: retry logic keyed on status treats the `200` denial as success [community].[^xcom-8.2] Tool threat protection reuses that envelope with its own codes,[^aigw-tool-threat] so one shape carries three populations — a governance decision, a threat verdict, an evaluator outage. Count it without splitting on `code` and an outage reads as governance working.

**T24.2 Denial shapes.** The two Agent 365 shapes carry a correlation ID in header and body;[^apim-agent365] for a threat-protection outcome Microsoft documents only a code and correlation ID in the error result,[^aigw-tool-threat] so AT-24.3 records whether the header is there.

| Trigger | Status | Body | Code | `_meta` key | Status-only monitor sees |
|---|---|---|---|---|---|
| Server blocked | `403` | JSON error object | `AccessBlockedByGateway` | none | an error |
| Tool blocked | `200` | JSON-RPC, `isError` true | `ToolNotAvailable` | `com.microsoft.azure.ai.gateway/denial` | a success |
| Threat protection outcome | `200` | JSON-RPC, `isError` true | five `ToolEvaluation*` codes | same | a success |
| Tooling Gateway block (Preview; Learn, 2026-11-05),[^a365-tools-gateway] or a block made in the AI Gateway portal | not documented | not documented | not documented | not documented | unknown |

**D24.1 One tool call and every gate it passes.** Three facts about the order are documented: the gateway runs authentication, authorization and policy processing before tool threat protection and does not send a rejected request for evaluation,[^aigw-tool-threat] the managed block is a `return-response`, which cancels pipeline execution,[^apim-return-response] and `tools/list` triggers none.[^aigw-tool-threat] Microsoft publishes no full sequence, and puts the managed block at the beginning of inbound,[^aigw-agent365] so the arrangement below joins those facts and is the author's design.

```mermaid
flowchart TD
  N["Network path to the gateway"]
  A["Gateway authentication, authorization and policy processing"]
  S["initialize and tools/list: no evaluation"]
  M["Managed Agent 365 block at the start of inbound"]
  P["Tool threat protection, before invocation"]
  X["Tool executes on the backend"]
  Q["Tool threat protection, after invocation"]
  R["Response to the agent"]
  N --> A
  A --> S
  S --> R
  A -->|"rejected: not sent for threat evaluation"| R
  A --> M
  M -->|"403, or 200 with ToolNotAvailable: pipeline ends here"| R
  M --> P
  P -->|"denied: 200 with a ToolEvaluation code"| R
  P --> X
  X --> Q
  Q -->|"denied: result withheld, the tool already ran"| R
  Q --> R
```

### P24.3 Block a server, then one tool, and record both denial shapes

| Field | Value |
|---|---|
| Owner role (least privilege) | No page names a role for **Block** or **Unblock**. Microsoft names `AI Administrator` and `Global Administrator` as the two roles meeting both requirements for reviewing and approving a registration.[^a365-tools-manage] Attempt this card as `AI Administrator`, keep `Global Administrator` activated under PIM as the fallback, and record which role completed it |
| Day label | Day 1 |
| Prerequisites | P24.2, P24.4 and P24.5 complete; a captured baseline `tools/call`; a static tool list; for step 5, the AI Gateway tier or an AI Gateway resource[^apim-agent365] |
| Status of features used | Server block through a gateway: Preview (Learn, 2026-09-24).[^aigw-agent365] Tool-level control: No label, rolling out (Learn, 2026-11-24), supporting only specific server types[^a365-tools-manage] |
| Steps | 1. Capture the baseline immediately before the change. 2. **Agents** > **Tools** > **Registry**, select the server to open its overview pane, then **Block**.[^a365-tools-manage] The gateway pages print that path without the **Registry** tab,[^apim-agent365] so expect either. 3. Repeat the call; record status, the `x-correlation-id` header and body. 4. **Unblock**; confirm the baseline succeeds. 5. On the server's **Tools** tab set one tool's toggle to **Disabled**, then **Save**; nothing applies until **Save**, and the toggle reaches that tool, not the server or plugin package.[^a365-tools-manage] 6. Repeat to that tool and a sibling. 7. Time every leg. No page publishes a window for a block taking effect, so set the retry interval and limit beforehand as Chapter 5 requires; this guide reuses Chapter 25's 30 minutes, the book's choice. The one published window is a different thing: up to 30 minutes for an approved server to reach all Copilot Studio environments[^a365-tools-manage] |
| Rollback | Set the tool back to **Enabled** and **Save**, unblock the server, then re-run the baseline. Unblock the server before any dependent plugin, which stays unusable until then[^a365-tools-manage] |
| Evidence produced | Four exchanges with status, header and body; the policy document before and after |
| Acceptance test | AT-24.1, AT-24.3 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

## 24.5 Tool threat protection [Preview]

Tool threat protection (Preview; Learn, 2026-11-05, where the label sits in Microsoft's link text, not on the policy reference)[^a365-tools-gateway][^aigw-tool-threat] sends a tool call to Microsoft Defender and Microsoft Purview for a verdict on malicious content, injected instructions and sensitive data leaving the tenant.[^aigw-tool-threat] It weighs the name and arguments before invocation and the result after it, calling or returning only when the evaluation allows.[^aigw-tool-threat] Microsoft marks it for the AI Gateway tier alone; v2 tiers do not support it.[^apim-agent365][^a365-tools-gateway]

| Mode | Documented behavior |
|---|---|
| Disabled | No inspection at all, and the state fails open permanently[^aigw-tool-threat] |
| Audit | Evaluates without blocking; if the service lags or drops out it fails open to prevent user disruption[^aigw-tool-threat] |
| Block | Enforces: only a valid allow verdict continues, and every other outcome, a timeout or an unreachable evaluator included, denies[^aigw-tool-threat] |

The identity requirement is where the feature stops for a class of agents. Evaluation uses an on-behalf-of exchange, and app-only service-to-service calls are not supported because that exchange needs a delegated user token.[^aigw-tool-threat] Microsoft gives the outcome: such an invocation fails before evaluation,[^aigw-tool-threat] and in Block mode a token-exchange failure fails closed with `ToolEvaluationIdentityRequired`.[^aigw-tool-threat] So an autonomous agent is neither inspected nor able to call a protected server. One policy applies per MCP server, covering every tool and caller and settable neither at gateway scope nor per tool,[^aigw-tool-threat] so Block mode takes every app-only caller of that server offline: inventory them first, and roll back by removing the policy in the AI Gateway portal. That is gap B3; on an unprotected server, deny-by-default tool lists and server-side argument checks compensate ([Chapter 25](/guides/agent-365/two-door-mcp-test)).

Four codes join it in that envelope: `ToolEvaluationDenied`, `ToolEvaluationInvalidRequest`, `ToolEvaluationRequestTooLarge`, and `ToolEvaluationUnavailable` for an exchange or evaluation that failed, timed out or returned an invalid verdict[^aigw-tool-threat] — an outage wearing the clothes of a control. Discovery and session management are not evaluated, so a poisoned tool description arriving through `tools/list` is outside the policy.[^aigw-tool-threat] And a post-invocation denial cannot undo what the tool completed: the gateway withholds the result without reversing the call,[^aigw-tool-threat] a design rule for irreversible writes [community].[^reinhard-prove-block]

No end-to-end test ships here. Policy mode is set in Microsoft Defender, not at the gateway,[^aigw-tool-threat] yet the link for setting it points at a Defender for Endpoint page of per-device antivirus preferences.[^mde-runtime] A per-device preference cannot set a cloud gateway's mode, so either the cross-link is wrong or a tenant surface exists that no page names.

## 24.6 Making a denial findable

Every MCP request leaves a `requests` row in Application Insights with the MCP dimensions and the standard duration field.[^apim-monitor-mcp] That records the call, not the denial, which lives in the response body. No documented API Management telemetry carries the denial code: the `trace` policy writes Trace telemetry, and its `metadata` element adds a property there,[^apim-trace] not to the `requests` row. Query 1 classifies only what the built-in schema sees, and never counts a call it cannot classify as allowed.

```kusto
// Query 1. Denials by shape, over API Management MCP traffic.
// requests, customDimensions, success, timestamp and the gen_ai dimensions are the
// built-in schema: Monitor MCP server traffic (Learn, 2026-06-23).
// No built-in dimension carries a denial code, and the trace policy writes Trace
// telemetry, not requests rows: Trace policy (Learn, 2024-07-23). Join the two on
// operation_Id to name the shape of a 200 denial.
requests
| where customDimensions["api.type"] == "Mcp"
  and customDimensions["gen_ai.operation.name"] == "tools/call"
| summarize calls = count()
    by bin(timestamp, 1h),
       shape = case(success == false, "http_error", "unclassified"),
       tool = tostring(customDimensions["gen_ai.tool.name"])
```

The correlation ID is the second problem: the schema has no field for it. Microsoft's guidance is a `trace` at MCP server scope, with a correlation ID as the example.[^apim-monitor-mcp] Sampling does not affect it, but a severity below the diagnostic setting's verbosity writes nothing.[^apim-trace] Two rules travel with it: take the agent identity from the validated token, never a caller-set header, whatever Microsoft's `agent-id` sample does;[^apim-rest-mcp] and never read `context.Response.Body` at MCP scope, where responses are streamed and reading breaks the stream.[^apim-monitor-mcp] Two joins mislead: `gen_ai.conversation.id` is the MCP session ID,[^apim-monitor-mcp] not the Agent 365 thread, and `ApiManagementGatewayLlmLog` is the model log,[^apim-llm-logs] where a tool call leaves nothing.

Defender advanced hunting records the Tooling Gateway path in `CloudAppEvents`, with an `ActionType` column.[^xdr-cloudappevents] Defender for Cloud Apps fills that table, and without it the query returns nothing,[^xdr-cloudappevents] so an empty result is an unconfigured store, not a pass.

```kusto
// Query 2. Tool calls routed through the Agent 365 Tooling Gateway.
// CloudAppEvents, ActionType and Timestamp: CloudAppEvents schema (Learn, 2025-05-15).
// Documented for routed invocations. Whether a DENIED call writes a row is not documented,
// so this is AT-24.2's baseline; it does not detect blocks.
CloudAppEvents
| where Timestamp > ago(24h)
| where ActionType == "ExecuteToolByGateway"
| summarize calls = count() by bin(Timestamp, 1h)
```

**D24.2 Where a denial leaves a trace.**

| Denial | Client's response | `requests` | `ApiManagementGatewayLlmLog` | `CloudAppEvents` |
|---|---|---|---|---|
| `403` server block | Status, headers, body | Undocumented: AT-24.3 records whether a row appears, and its dimensions | Empty: model traffic | Not this path |
| `200` tool block | Denial in `_meta` | As above; no built-in dimension carries the code | Empty | Not this path |
| `200` threat outcome | Same envelope, `ToolEvaluation*` | As above | Empty | Not this path |
| Tooling Gateway block | Undocumented: record it | Not this path | Not this path | Rows are documented for routed invocations;[^a365-byo-mcp] a denied call's is not |

**Author's inference, with a test.** The managed block sits at the beginning of inbound[^aigw-agent365] and `return-response` cancels pipeline execution,[^apim-return-response] so a later `trace` probably never runs for a blocked call. AT-24.3 tests it.

### P24.4 Make a gateway denial findable in telemetry

| Field | Value |
|---|---|
| Owner role (least privilege) | `API Management Service Contributor` for the policy, `Monitoring Contributor` for telemetry, `Security Reader` for `CloudAppEvents`. The book's reading |
| Day label | Day 1 |
| Prerequisites | P24.2 complete; an Application Insights resource linked to the API Management instance;[^apim-monitor-mcp] Defender for Cloud Apps deployed in Defender XDR, or Query 2 returns nothing;[^xdr-cloudappevents] a telemetry destination configured before anyone relies on it[^aigw-concepts] |
| Status of features used | MCP telemetry and `trace`: No label (Learn, 2026-06-23 and 2024-07-23).[^apim-monitor-mcp][^apim-trace] `ApiManagementGatewayLlmLog`: No label (Learn, 2026-06-12)[^apim-llm-logs] |
| Steps | 1. Confirm MCP traffic reaches `requests`.[^apim-monitor-mcp] 2. Add a `trace` at MCP server scope recording a request ID and the caller identity from the validated token (Chapter 18's P18.3 names the claim), at or above the diagnostic setting's verbosity, or it writes nothing.[^apim-trace] 3. Read no response body at MCP scope.[^apim-monitor-mcp] 4. Save both queries, each confirmed to return rows at baseline; alert on `shape`, not status. 5. Record each store's retention |
| Rollback | Remove only the `trace` elements added here, then confirm the managed `return-response` is still first in inbound |
| Evidence produced | The two saved queries; the `trace` policy; each store's retention |
| Acceptance test | AT-24.3 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

### P24.5 Detect a change to a gateway's policies

Chapter 25 defers two alerts to this card by name, and both are here.

| Field | Value |
|---|---|
| Owner role (least privilege) | `Monitoring Contributor` for the rules, with ownership of the action group. The book's reading |
| Day label | Day 1, before P24.3: a block written before these rules exist is never attributed |
| Prerequisites | P24.2 complete, so the grant exists and something writes policies |
| Status of features used | Activity Log alerting is a platform feature outside this chapter's scope; the grant it watches is Preview (Learn, 2026-09-24)[^apim-agent365] |
| Steps | 1. Alert on writes to API-scope policy resources on every in-scope gateway. 2. Alert on role assignments granting Managed Identity Contributor or Operator. 3. Scope both at management group or tenant root, not a subscription list, since the grant covers future subscriptions[^apim-agent365] (the book's design). 4. Route both somewhere somebody reads. 5. Expect Agent 365's own blocks to fire the first alert[^apim-agent365] |
| Rollback | Disable the rules, which removes the only published way to see the standing grant being used |
| Evidence produced | The two rule definitions; the action group; one fired alert from the next block after the rules exist |
| Acceptance test | AT-24.5 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

## 24.7 What a block is not

Microsoft documents three ways around a gateway block.

| Bypass | What Microsoft documents | What closes it |
|---|---|---|
| Direct to backend | A block stops governed consumption; it does not by itself revoke direct access to the backend outside Agent 365's governance boundaries[^a365-tools-manage] | Server-side caller validation and a network lock ([Chapter 25](/guides/agent-365/two-door-mcp-test)) |
| No automatic routing | Agent 365 does not route agents through a customer-hosted gateway; a developer must point the agent at its endpoint[^apim-agent365] | Restricting connectivity so the gateway is the only permitted caller, or private networking[^apim-agent365] |
| Stale project connection | In Foundry, when a project connection endpoint differs from `server_url`, Foundry uses the connection endpoint[^fdy-mcp-gateway] | Repointing each tool by hand; no chapter in this edition owns it |

The first is why AT-24.1 carries a bypass leg expected to succeed: a gateway cannot refuse a request it never receives, so that success is a pass and a finding. That is gap B1. A registry badge records an intention; the enforced boundary is wherever the traffic has to pass.

## 24.8 Policy drift and the deployment pipeline

Two documented facts sit next to each other and Microsoft never joins them. An API-scope policy write creates or replaces the policy document attached to an MCP server, evaluated for every tool invocation.[^apim-mcp-rest] The Agent 365 block is a managed `return-response` at the beginning of that document.[^aigw-agent365]

**Author's inference.** A pipeline redeploying that document from source control may remove the block while the registry still shows **Blocked**. Chapter 25 carries the same inference, and no page says the managed policy is protected, re-applied or reconciled. AT-24.4 is the test. Tool resources, by contrast, change in CI/CD without recreating the server,[^apim-mcp-rest] a different risk.

## 24.9 The `AIGateway` SKU stops working on 2027-01-15

From 2026-10-14, API Management moved AI Gateway to the resource type `Microsoft.ApiManagement/aigateways`.[^aigw-migrate] Existing `AIGateway` SKU resources work until January 15, 2027, then are permanently removed.[^aigw-migrate] The general-availability announcement mentions neither the SKU nor the retirement,[^aigw-ga-blog] so a reader who meets the product there is never told it ends. Paid billing starts earlier, on 2027-01-01, beyond a free monthly allowance whose scope the announcement states both ways; [the deadline register](/guides/agent-365/deadline-register) holds both dates and the re-checks.

Whether an Agent 365 block survives the move is undocumented, the open half of Q15. Permission to configure a gateway does not automatically grant permission to call its models or tools, and runtime API keys grant gateway-wide access,[^aigw-concepts] so this is the moment to stop depending on one.

### P24.6 Plan the move off the `AIGateway` SKU

| Field | Value |
|---|---|
| Owner role (least privilege) | Reader on the API Management instance and on any Foundry or Azure OpenAI account to resolve its deployments; permission to create resources in the target resource group, and to assign roles where managed identity reaches model backends[^aigw-move] |
| Day label | Day 0 decision, Day 2 execution |
| Prerequisites | An inventory of every `Microsoft.ApiManagement/service` resource on the `AIGateway` SKU and its clients, plus the documented tooling: Azure CLI 2.75.0 or later signed in with `az login` and the `az aigateway` extension, Python 3.10 or later, and a coding agent with the AI Gateway plugin, which ships `migrate-apim`[^aigw-move] |
| Status of features used | `AIGateway` SKU: Deprecated (Learn, 2026-10-06), and no new ones can be created.[^aigw-migrate] The AI Gateway resource: no Learn label; GA per the blog published 2026-11-17, updated 2026-12-04[^aigw-ga-blog] |
| Steps | 1. Run `migrate-apim collect` for `inventory.json`, then `migrate-apim summary` to read it with the workload owners.[^aigw-move] 2. Read `collection.coverage` first: a failed read is an unknown, not an absence.[^aigw-move] 3. Work the plan by item status — `ready`, `needs-decision`, `adapted`, `excluded`, `stale` — as a design assessment, not a conversion.[^aigw-move] 4. Apply in the documented phase order `gateway`, `identity`, `providers`, `models`, `aliases`, `toolServers`, `policies`, `keys`, driving the loop with `--next-phase`: `--preflight`, then a rehearsal without `--execute`, which writes nothing and prints each step's command.[^aigw-move] 5. For a passthrough server run `discover-tools` first.[^aigw-move] 6. Assign **AI Gateway Models User** and **AI Gateway Tools User**; old resource-scoped assignments do not carry over.[^aigw-move][^aigw-migrate] 7. Validate the target with real traffic, re-run AT-24.1 there, move clients to `properties.frontend.defaultHostname` with `Authorization: Bearer`, not `api-key`,[^aigw-migrate] and retire the source last[^aigw-move] |
| Rollback | Before 2027-01-15, keep the old resource and point clients back. After it there is none: the source is removed.[^aigw-migrate] A deadline, not a preference |
| Evidence produced | `inventory.json`, `plan.json`, `journal.json`; preflight output; the cutover list |
| Acceptance test | AT-24.4, plus this card's check that every client moves in time |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

## 24.10 Boundaries, and what to read next

Four controls are mistaken for this one. Foundry's native tool governance (Preview; Learn, 2026-11-17) covers tools without a gateway: Microsoft states it "doesn't require an AI gateway", and warns that an accepted update is not proof of runtime propagation.[^fdy-govern-tools] Defender for Endpoint AI agent runtime protection (Preview; Learn, 2026-11-20) inspects a local agent on a device,[^mde-runtime] so its blocks never reach gateway telemetry. The Global Secure Access MCP firewall blocks at the network edge ([Chapter 13](/guides/agent-365/device-network-azure-foundations)). LiteLLM is connectable but unsupported by Microsoft.[^a365-tools-gateway] The gateway is one door; [Chapter 25](/guides/agent-365/two-door-mcp-test) builds the other.

## Acceptance tests

Five cards, none of them run.

### AT-24.1 Two denial shapes from one gateway

AT-24.1 [C-ENF G1, G2, G17] · Day 1 · COs: CO4, CO8 · Lab status: Not yet run · Expected result: Pass; Gap for dynamic tool lists and the Tooling Gateway path. On a v2 tier the tool leg is a Gap, never a Fail: the control does not exist there.[^apim-agent365]

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| The same `tools/call` succeeding, with status, header, body and backend log line | P24.3: block the server, repeat, unblock; set one tool **Disabled** and **Save**, repeat to it and a sibling. Retry every 2 minutes to the 30-minute limit before recording Fail | `403` with `AccessBlockedByGateway`, then `200` with `ToolNotAvailable`; sibling unchanged | The response; `requests`; the backend log | Prove the direct backend call succeeds with a named credential before the block, then repeat it while blocked and expect success.[^a365-tools-manage] Without that first leg, record Not run, never Pass | Set the tool back to **Enabled** and **Save**, unblock the server, then the baseline; the server before any plugin[^a365-tools-manage] |

A Pass needs both refusals, the sibling working, and no execution in the backend log. A refusal with an execution is a Fail.

### AT-24.2 The Tooling Gateway's denial shape

AT-24.2 [C-ENF G3] · Day 1 · COs: CO4 · Lab status: Not yet run · Expected result: Unknown. Record what the tenant returns; Gap until Microsoft publishes the format.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A successful Tooling Gateway call from a supported client, with its `ExecuteToolByGateway` row[^a365-byo-mcp] | Block the approved BYO server (Preview; Learn, 2026-11-05) and repeat. Microsoft documents only that supported clients are prevented from invoking it[^a365-byo-mcp] | Unspecified. Record status, code, body, header and elapsed time | The client transcript; Query 2's rows, confirmed non-empty at baseline | Call the server's own public endpoint directly, baselined the same way: Microsoft warns against assuming a block prevents that[^a365-byo-mcp] | Unblock; re-run the baseline. Re-check when the page's date moves |

### AT-24.3 A denial that monitoring can see

AT-24.3 [C-ENF G18, C-OPS] · Day 1 · COs: CO8 · Lab status: Not yet run · Expected result: Record on both legs, since no page says whether a stopped call reaches `requests` at all. The `200` leg is a Gap wherever monitoring keys on status.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A saved query over a window in which the baseline calls succeeded, confirmed to return rows | Re-run the blocked legs; for each denial record whether a row appears, its dimensions, and whether the `trace` ran | Whatever the tenant writes. No documented telemetry field carries `x-correlation-id`, so join client-side: the header against the `trace`'s request ID | `requests` and its MCP dimensions;[^apim-monitor-mcp] P24.4's `trace`; `ApiManagementGatewayLlmLog`, which should be empty[^apim-llm-logs] | Count only non-2xx responses: the tool leg should vanish | Remove only the test `trace` elements; confirm the managed policy is still first |

### AT-24.4 Does a pipeline run drop the managed block?

AT-24.4 [C-ENF G23] · Day 2 · COs: CO4 · Lab status: Not yet run · Expected result: Unknown. Record whichever way it falls; Gap until it is settled for that pipeline.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A blocked server with the `403` reproducing, and the document showing the block first | Run the pipeline that writes that document from source control; repeat the call | In order: is the policy present; does the call answer `403`; does the registry show **Blocked** | The document before and after; the response; the badge; the Activity Log | Repeat with a pipeline touching only tool sub-resources, which change without recreating the server[^apim-mcp-rest] | Unblock and re-block, then re-run AT-24.1. If the block was lost, treat that pipeline's servers as suspect |

### AT-24.5 Is the standing grant being exercised, and by whom?

AT-24.5 [C-ENF G23, C-ID] · Day 2 · COs: CO4, CO8 · Lab status: Not yet run · Expected result: Pass if every policy write in the window is attributable; Gap for any that is not.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| P24.5's rules live and quiet over a window in which nobody changed anything | Block something known (P24.3), confirm the alert fires, then attribute every write in a longer window | The block is attributed to Agent 365's app-only identity, not the administrator who chose **Block**[^apim-agent365] | Azure Activity Log on each in-scope gateway, at management group or tenant root | Put a gateway in a new subscription and see whether it is discovered without further consent[^apim-agent365] | Nothing to restore; this test only reads. Confirm retention and export before it ages out |

## Rollback and blast radius

Undo in reverse: unblock the tool, then the server, then re-run the baseline; remove only the `trace` elements P24.4 added; disable P24.5's rules; withdraw the consent; remove the product binding, the tools, then the server.

- Withdrawal is not documented to remove managed policies already inserted. Read the policy document and remove anything left by hand.
- Disabling the alert rules removes the only published way to notice the standing grant being used.
- Blocking and unblocking reach every tool a server exposes and every dependent plugin,[^a365-tools-manage] so the rollback's blast radius equals the change's.

## What this chapter does not cover

| Gap | What is missing | ID |
|---|---|---|
| The Tooling Gateway's denial format | Status, code, body, window; AT-24.2 records the tenant's | — |
| A propagation window for a block | None published for either gateway | — |
| Inspection for app-only callers | Needs a delegated user token | B3 |
| The direct-to-backend path | Closed in [Chapter 25](/guides/agent-365/two-door-mcp-test) | B1 |
| Monitoring keyed on HTTP status | The `200` denial stays invisible | B2 |
| Whether a block survives the SKU migration | Discovery of the new resource is documented; carry-over is not. Re-run AT-24.1 after cutover | Q15 |
| Which role can block an MCP server | Unnamed on every page; Chapter 25 agrees | — |
| Audit operation names for connect and block | Unnamed, hence P24.5's alert | B32, Q17 |
| Tool changes after approval | `tools/list` is not evaluated | B33 |
| The **A365 MCP Gateway Policy Operator** grant's reach | What it writes, what withdrawal undoes | Q16 |
| The identity the Tooling Gateway presents to BYO servers | Chapter 25's subject | Q14 |
| Testing tool threat protection end to end | Its mode is set by a surface no page names | — |
| Whether a denial reaches API Management telemetry | No page says; AT-24.3 records it | — |

## How this chapter was made

Researched and drafted with AI assistance from Microsoft pages read on 2026-12-10, with every product statement checked against the dated page cited. Statements joining documented parts are labeled Author's inference; community reports are labeled [community] and used as leads. The author reviews and approves each chapter.

## Sources

[^a365-tools-gateway]: Microsoft Learn, "Manage Tools Gateway" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway>
[^a365-byo-mcp]: Microsoft Learn, "Bring your own (BYO) MCP server" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server>
[^a365-tools-manage]: Microsoft Learn, "Manage plugins, skills, and MCP servers" (last updated 2026-11-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers>
[^apim-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and Azure API Management (preview)" (last updated 2026-09-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/agent-365>
[^apim-mcp-overview]: Microsoft Learn, "About MCP servers in Azure API Management" (last updated 2026-09-11; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview>
[^apim-secure-mcp]: Microsoft Learn, "Secure access to MCP servers in API Management" (last updated 2026-09-11; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers>
[^apim-validate-token]: Microsoft Learn, "Validate Microsoft Entra token" (last updated 2026-08-18; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy>
[^apim-monitor-mcp]: Microsoft Learn, "Monitor MCP server traffic in Azure API Management" (last updated 2026-06-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers>
[^apim-rest-mcp]: Microsoft Learn, "Expose REST API in API Management as an MCP server" (last updated 2026-04-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server>
[^apim-expose-mcp]: Microsoft Learn, "Expose and govern an existing MCP server" (last updated 2026-04-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/expose-existing-mcp-server>
[^apim-products]: Microsoft Learn, "Govern MCP servers with API Management products" (last updated 2026-06-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/govern-mcp-server-products>
[^apim-mcp-rest]: Microsoft Learn, "Manage MCP servers programmatically in API Management" (last updated 2026-06-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/manage-mcp-servers-rest-api>
[^apim-genai]: Microsoft Learn, "AI gateway in Azure API Management" (last updated 2026-05-29; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities>
[^apim-llm-logs]: Microsoft Learn, "Log token usage, prompts, and completions for language model APIs" (last updated 2026-06-12; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-llm-logs>
[^apim-return-response]: Microsoft Learn, "Return response" (last updated 2024-07-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/return-response-policy>
[^apim-trace]: Microsoft Learn, "Trace" (last updated 2024-07-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/trace-policy>
[^aigw-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and AI Gateway" (last updated 2026-09-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365>
[^aigw-tool-threat]: Microsoft Learn, "Protect tool calls with tool threat protection in AI Gateway" (last updated 2026-09-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/policy-tool-threat>
[^aigw-migrate]: Microsoft Learn, "Migrate from the AI Gateway tier in API Management" (last updated 2026-10-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource>
[^aigw-overview]: Microsoft Learn, "What is AI Gateway?" (last updated 2026-10-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/overview>
[^aigw-concepts]: Microsoft Learn, "AI Gateway concepts" (last updated 2026-10-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/concepts>
[^aigw-compare]: Microsoft Learn, "AI Gateway and Azure API Management service" (last updated 2026-10-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/compare-api-management-service>
[^aigw-move]: Microsoft Learn, "Move AI workloads to AI Gateway" (last updated 2026-10-25; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/migrate-api-management>
[^fdy-mcp-gateway]: Microsoft Learn, "Govern MCP tools by using a gateway" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance>
[^fdy-govern-tools]: Microsoft Learn, "Govern tools in Microsoft Foundry (preview)" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools>
[^mde-runtime]: Microsoft Learn, "Set up AI agent runtime protection with Microsoft Defender for Endpoint (Preview)" (last updated 2026-11-20; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection>
[^xdr-cloudappevents]: Microsoft Learn, "CloudAppEvents" (last updated 2025-05-15; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table>
[^aigw-ga-blog]: Microsoft Tech Community, "Azure AI Gateway is now generally available: Ship faster, stay in control" (published 2026-11-17, last updated 2026-12-04; accessed 2026-12-10). <https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-ai-gateway-is-now-generally-available-ship-faster-stay-in-control/4572644>
[^apim-ignite-blog]: Microsoft Tech Community, "What's new in Azure API Management at Microsoft Ignite 2026" (last updated 2026-11-17; accessed 2026-12-10). <https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194>
[^reinhard-prove-block]: Jannik Reinhard, "Agent 365 MCP Governance: Prove the Block, Not the Badge" [community] (page dated 2026-10-22; accessed 2026-12-10). <https://jannikreinhard.com/agent-365-apim-mcp-governance/>
[^xcom-8.2]: TechFabric, "Agent 365 and API Management for MCP tool governance" (last updated 2026-10-12; accessed 2026-12-10). <https://www.techfabric.com/blog/agent-365-api-management-mcp-governance>
[^xcom-8.3]: jamesiford, "azure-apim-mcp architecture guide" (no last-updated date; accessed 2026-12-10). <https://github.com/jamesiford/azure-apim-mcp/blob/main/docs/architecture-guide.md>
