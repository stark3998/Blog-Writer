A gateway denial alone does not earn my sign-off for an Agent 365 tool policy while the agent runtime can still call the Model Context Protocol (MCP) server directly. Microsoft says Agent 365 doesn't automatically put a customer-hosted gateway in an agent's path and leaves direct access for you to restrict, for example by making the gateway the server's only permitted caller.[^src-learn-microsoft-com-47a288]

I need three pieces of proof from the tenant, not the admin center's word for them. The first is the route: the agent's configured MCP URL points at the gateway, and a benign baseline call through it succeeds and is correlated to the agent. The second is a block that holds end to end: the gateway denies the call, and the server refuses the same call sent to its own URL. The third is evidence SecOps can tie to that named agent.

This is the acceptance test I hold teams to, and I report no results from running it here. Each section builds part of it from Microsoft's documentation and marks what is still preview.

## Defender discovery gives you a lead to follow

Defender for Endpoint keeps its own inventory of supported local agents on onboarded Windows and macOS devices, with each agent's configured MCP servers.[^src-learn-microsoft-com-52376a]

An entry answers a narrow question. For process-based discovery, a running agent process can be enough, even if the user never sent a prompt or lacks permission for the agent's service.[^src-learn-microsoft-com-52376a] In Microsoft's words, "Discovery doesn't prove active use or successful access to an AI service."[^src-learn-microsoft-com-52376a]

Under Assets > AI agents > Local agents, an agent's details pane lists each configured MCP server's name, type and endpoint; for a local server, Defender records the command that starts it.[^src-learn-microsoft-com-52376a] Treat the configuration as evidence separate from the agent record and check where each endpoint points. If nothing appears, record the route as unknown and check the agent's MCP coverage in Microsoft's support matrix and the device's prerequisites before you read anything into the gap.[^src-learn-microsoft-com-52376a]

MCP configuration discovery needs every line of the checklist below.[^src-learn-microsoft-com-52376a]

```yaml
# Suggested device-ring checklist: MCP configuration discovery
Microsoft Defender for Endpoint: Plan 2 or higher, commercial cloud
devices: onboarded, supported Windows or macOS version
minimum Defender version:
  Windows: Defender Antivirus platform 4.18.26090.9 (2609)
  macOS: Defender for Endpoint 101.26072.0017
Defender Antivirus: active mode
real-time protection: enabled
```

Where a ring meets every line, discovery starts on its own.[^src-learn-microsoft-com-52376a] Microsoft lists each line as a requirement to meet before you can discover local AI agents, and even then the inventory counts installations, one entry per agent, device and account.[^src-learn-microsoft-com-52376a] None of this implies runtime protection. Certain VS Code extensions are inventoried through an onboarded, running and reporting client without requiring antivirus active mode, but Microsoft says this exception doesn't indicate runtime protection support, and the macOS extension entries remain in preview.[^src-learn-microsoft-com-52376a] Check runtime protection's status separately.

The registry has the same limit. Agents built on Amazon Bedrock or Google Vertex AI can be synchronized into it through Connected platforms, but the connection is read-only by design, and Agent 365 never invokes, executes or interacts with agents on the source platform.[^src-learn-microsoft-com-0b2f3b] Sync is manual, so re-run `Sync agents` after source changes and before any review that depends on current registry data.[^src-learn-microsoft-com-0b2f3b] A synchronized Bedrock agent is visible in the registry. None of its calls pass through it.

## The configured MCP URL decides which policy can act

An access decision made in the Microsoft 365 admin center reaches only the calls that travel a governed route, so start from the route.

The agent's MCP client sends each tool call to the URL configured for an MCP server, so only a control on that URL's path can see it. Microsoft says Agent 365 defines the access decisions and Azure AI Gateway "enforces policies inline for traffic to MCP servers and tools."[^src-learn-microsoft-com-47a288] The Manage Tools Gateway page warns: "Don't assume the gateway covers every MCP integration or calls made outside that gateway."[^src-learn-microsoft-com-e62618]

Microsoft Foundry doesn't rewrite existing direct MCP URLs or update an existing tool's endpoint.[^src-learn-microsoft-com-19f3df] So the URL comparison comes first. List every Foundry agent's MCP tool connections and compare each server URL with the Azure AI Gateway endpoint. Where a project connection supplies the endpoint, Foundry uses it instead of the tool's own server URL, so compare it too.[^src-learn-microsoft-com-19f3df] Anything pointing straight at a server is calling it directly, whatever the Tools page shows.

```mermaid
flowchart TD
  accTitle: Only the gateway route may reach the resource
  accDescr: An MCP client holding an Entra token calls Azure AI Gateway, which applies Agent 365 decisions before the MCP server and resource. A direct call to the server URL must be refused by the server itself; the test has to show that refusal.
  A[MCP client] -->|gateway URL| B[AI Gateway]
  B -->|allowed| C[MCP server]
  A -.->|must be refused| C
  C --> D[Resource authorizes]
```

Two points from my reading of the docs apply to Foundry. Foundry isn't a supported client on the Agent 365 bring-your-own MCP path during the preview, while a connected gateway such as Azure AI Gateway lets Agent 365 discover and govern the MCP servers registered with that gateway.[^src-learn-microsoft-com-cdec1b][^src-learn-microsoft-com-e62618] Foundry's tool-call guardrails also do not cover MCP tools, so I do not count them as the control.

```yaml
# Connect Azure AI Gateway to Agent 365 (Microsoft 365 admin center)
role: Global Administrator
path: Agents > Settings > Gateways
enable: AI Gateway service and AI Gateway
consent: one-time, tenant level
Azure role granted: A365 MCP Gateway Policy Operator
discovers: Microsoft.ApiManagement/aigateways
```

This onboarding runs through Manage Tools Gateway, a preview feature, so the preview label covers the Azure AI Gateway route itself, and only a Global Administrator can connect it; its servers can take a few minutes to reach the Tools page.[^src-learn-microsoft-com-e62618] The enable label above comes from the AI Gateway page, updated 18 November 2026; the older Manage Tools Gateway page shows a toggle next to Microsoft Azure instead, so record your tenant's label.[^src-learn-microsoft-com-47a288][^src-learn-microsoft-com-e62618]

That consent covers every MCP server in the connected gateway,[^src-learn-microsoft-com-e62618] and the role it grants lets Agent 365, under its own app-only identity, read gateway resources, read and write API-scoped policies, and discover supported resources in current and future subscriptions.[^src-learn-microsoft-com-47a288] Connect the gateway for one pilot server and every server behind it is connected too.

Keep Azure AI Gateway separate from the Agent 365 Tooling Gateway, which serves the Bring Your Own MCP Server path. That path is also preview, and it supports neither Foundry nor Microsoft 365 Declarative Agents as clients.[^src-learn-microsoft-com-cdec1b] Microsoft notes that "Registration and approval in this flow apply to the MCP server, not to a whole plugin package."[^src-learn-microsoft-com-cdec1b] A registered server can't be republished as a new version during the preview, and the `a365 develop-mcp evaluate` command reports how to improve its tool names, descriptions and parameter schemas.[^src-learn-microsoft-com-cdec1b] Name the exact integration in the sign-off record, and file a pass on either path as pilot evidence until Microsoft drops the preview label.

The Global Secure Access MCP firewall, also in preview, is a third route, with `Allow` and `Block` rules for servers, tools, resources, prompt templates, methods and protocol versions, but only for traffic routed through Global Secure Access.[^src-learn-microsoft-com-40aebb] It needs TLS inspection and sees only remote servers over Streamable HTTP or Server-Sent Events, so a local stdio server never reaches it; it also skips JSON-RPC batches.[^src-learn-microsoft-com-40aebb] The server still has to authorize each action, the subject of [scoping agent egress with the Global Secure Access MCP firewall](https://jatinmadan.com/blog/scoping-agent-egress-with-entra-global-secure-access).

## An approved tool can still run the wrong action

Route coverage settles which calls a policy can see. Whether an allowed call does what the user meant needs a threat model. Take a hypothetical multi-agent SecOps workflow: a triage agent with read-only access to incident records summarizes an alert, then hands off to a response agent that holds write access to response tools.

The assets are the incident records, the response tools and the credentials behind them, meaning the response agent's identity and its tokens. The blast radius is whatever those credentials reach, regardless of what the triage agent was asked to look at. A related threat model, from an alert read to a case write, is worked through in [enforcing MCP tool and skill grants across an agent fleet at runtime](https://jatinmadan.com/blog/governing-mcp-tools-and-skills-with-runtime-policy).

| Boundary | What crosses it | Threat | Control outside the model |
| --- | --- | --- | --- |
| User to model | Analyst request | Prompt injection | Least privilege on the agent identity |
| Evidence to model | Alert text, mail, tickets | Indirect prompt injection | Retrieved content stays data; no write from a read context |
| Tool metadata to model | Tool names and descriptions | Tool poisoning | Review each server's declared tools before approval |
| Triage to response agent | Handoff summary | Injected instruction carried forward | Response agent rechecks against the incident record |
| Model to execution | `tools/call` with arguments | Approved tool, wrong action | Deterministic check or human-in-the-loop approval |

The last row worries me most. Researchers studying implicit tool poisoning in MCP reported that poisoned metadata can lead an agent to call a legitimate high-privilege tool while the poisoned tool itself is never called, because the instructions enter the agent's context when the server is registered.[^src-arxiv-org-21a854] A call-time block on the poisoned tool comes too late, and an allowlist passes the high-privilege call because that tool is on the list, so the metadata row asks for review before approval. On the MCPTox dataset across 12 LLM agents, the authors reported attack success rates up to 84.2% and malicious-tool detection rates as low as 0.3%.[^src-arxiv-org-21a854] Those are benchmark extremes. The abstract describes no test of Agent 365 or any Microsoft gateway, and neither figure is a rate for any tenant.[^src-arxiv-org-21a854] I want write checks outside the model, where an injected instruction cannot argue with them.

## Tool access, threat inspection and write policy are three separate controls

For Azure AI Gateway, Microsoft documents two levels of Agent 365 control, both in preview.[^src-learn-microsoft-com-e62618] Admins can block a whole MCP server, or block named tools when the server has a static list of allowed tools configured in the gateway.[^src-learn-microsoft-com-47a288] Without that list, Agent 365 can't see the tools, and the block has to be made in the AI Gateway portal.[^src-learn-microsoft-com-47a288] The page describes no argument-level rules and no deny-by-default decision for calls that no block covers, so I don't assume either exists.[^src-learn-microsoft-com-47a288]

Threat inspection is a separate control, also in preview. An Agent 365 tool threat protection policy, set in the AI Gateway portal, has Defender and Purview evaluate tool requests and results.[^src-learn-microsoft-com-e62618] It needs the AI Gateway tier of Azure API Management and a delegated Entra user token, and Microsoft doesn't support app-only service-to-service calls.[^src-learn-microsoft-com-e62618] An app-only agent on the governed route gets no such inspection.

Checks on arguments and intent stay design work you own. Put a deny-by-default rule at a layer you control, either a policy on the gateway-routed MCP endpoint in the AI Gateway portal or the MCP server itself.[^src-learn-microsoft-com-19f3df] Test it with two benign requests, one that matches no rule and one that calls an allowed tool with an argument outside the expected business operation. Both should be refused, and the record should say which layer refused each.

Defender inspection has a different default. Its default real-time protection rule audits all agents without blocking them; only custom rules block.[^src-learn-microsoft-com-93cea7] Work IQ MCP has its own policy: "A separate tenant policy layer evaluates each tool request and blocks mutation operations by default."[^src-learn-microsoft-com-4050d0] Each create, update, delete or action request that administrators enable there is a write exception.[^src-learn-microsoft-com-4050d0] Review those in that policy, apart from anything Defender audits.

Inspection scope differs by platform: for Agent 365 Tooling Servers it's generally available, working through Work IQ MCP and extending to customer MCP tools onboarded to Agent 365.[^src-learn-microsoft-com-93cea7] Foundry agents get broader coverage in preview, from user requests to tool responses, while Copilot Studio coverage, also preview, is limited to tool invocations by agents on the standard agent harness.[^src-learn-microsoft-com-93cea7] So a Foundry agent's tool call is in scope, under a preview, and only an enabled custom rule blocks it.

```yaml
# Defender real-time protection: Copilot Studio agents
prerequisites:
  Security for AI agents: on
  Microsoft 365 app connector: connected
legacy onboarding: Settings > Security for AI > Get started > Copilot Studio
default rule: audit mode
blocking: custom rule recreated, enabled, tested
```

Meeting the prerequisites doesn't turn on blocking.[^src-learn-microsoft-com-93cea7] The legacy onboarding retires on December 23, 2026 without migrating its blocking settings, and agents without an enabled blocking rule then run in audit mode.[^src-learn-microsoft-com-93cea7] Before then, disable it at the path above and recreate, enable and test each rule under Settings > Security for AI > Policies & rules > Real-time protection.[^src-learn-microsoft-com-93cea7]

## The token subject tells you whose permissions were in play

An agent identity is a special Entra service principal created from a reusable template, the agent identity blueprint.[^src-learn-microsoft-com-350f6b] Identities inherit delegated scopes from their blueprint, though each identity and agent user can also hold distinct access rights.[^src-learn-microsoft-com-bcb695] Keep write grants on the individual identity, so one stolen token can't reach what every sibling reaches. Credentials live on the blueprint, not the agent identity, and in multi-instance mode the blueprint impersonates each of its child agent identities.[^src-learn-microsoft-com-350f6b]

With app-only access, the agent identity is the token subject.[^src-learn-microsoft-com-38c743] With delegated access, the signed-in human is the subject and the agent identity is the actor.[^src-learn-microsoft-com-350f6b] When a resource requires an Entra user account, the agent's linked agent user, a separate ID in a 1:1 relationship with the agent identity, is the token subject.[^src-learn-microsoft-com-350f6b][^src-learn-microsoft-com-38c743] The registry entry alone cannot tell an investigator which of these subjects acted. Foundry adds a catch. Until an agent is published, it authenticates with a default agent identity shared by every agent in its project.[^src-learn-microsoft-com-bcb695] Its app-only tokens therefore name the project's identity.

Token issuance and authorization are separate decisions. An MCP server must be registered in Entra to be the audience of an Entra token.[^src-learn-microsoft-com-38c743] When a Conditional Access policy applies, Entra evaluates it against the subject and the target resource whenever it issues or refreshes a token; the resource then validates the token and makes its own authorization decision.[^src-learn-microsoft-com-38c743] Mapping those subjects to policy targets is covered in [Conditional Access for agents, from token to tool](https://jatinmadan.com/blog/agent-conditional-access-from-token-to-tool).

The MCP server makes two decisions that are easy to merge. The first is whether to accept the caller; in my acceptance test, the server accepts only the gateway's credential. That credential authenticates the gateway but doesn't say which human or agent asked, and the second decision, whether that subject may perform this operation on this resource, depends on exactly that. The design record should name the credential and audience on each hop and say how the resource verifies the effective subject.[^src-learn-microsoft-com-38c743] If only the gateway's identity reaches the resource, the resource is authorizing the gateway, and I would not claim per-agent authorization for that design.

## Sign off only after both paths refuse the benign call

Run the test on one named integration with the team that owns the MCP server, using a test server and a harmless operation. First record the intended token audience, the agent identity and its grants, so a refusal can be traced to policy rather than to a wrong audience or a missing grant.[^src-learn-microsoft-com-38c743]

1. Record the discovered configuration, such as the server URLs in the `McpServers` column of `AgentsInfo`.[^src-learn-microsoft-com-a4aac5] Confirm that a benign baseline call succeeds through the intended gateway to the intended server, and correlate it to the agent. A broken route also produces refusals, and those prove nothing about policy.
2. With the server owner, block the test server under Agents > Tools and repeat the benign call from the agent. On Azure AI Gateway, a preview integration, the block answers HTTP 403 with the error code `AccessBlockedByGateway` and a correlation ID; record both, and require no successful execution in the server's log.[^src-learn-microsoft-com-47a288] A named-tool block instead returns HTTP 200 with `isError` true, a `ToolNotAvailable` denial code and its own correlation ID.[^src-learn-microsoft-com-47a288] A Defender audit can't stand in for either denial, because the default rule doesn't block.[^src-learn-microsoft-com-93cea7]
3. From the authorized test runtime, get the ordinary token that runtime can obtain without the gateway and send the same harmless `tools/call` to the server's own URL. Record the token's audience, the server's stated reason for refusal and the execution-log window you checked. The server must refuse before it parses the request and log no tool execution in that window. If you deployed private networking or a network-level access control instead, which Microsoft's guidance allows where supported, record that refusal.[^src-learn-microsoft-com-47a288] A refusal caused by a missing token or the wrong audience proves nothing, because a credential the runtime can actually obtain might still work. If one does, any agent whose tool URL was never updated bypasses the gateway.[^src-learn-microsoft-com-19f3df]
4. Require a record of the gateway denial that SecOps can tie to the baseline agent identity within the test window. Check the server outcome separately.

Step 2 tests routed server policy. A registry block on a selected agent is a different action: it applies to that agent, and Microsoft directs admins to manage tools separately under Agents > Tools.[^src-learn-microsoft-com-f5fc11] For an agent built in Microsoft Foundry, a registry block affects only its availability in Microsoft Copilot Chat.[^src-learn-microsoft-com-f5fc11] What a block leaves in place is covered under closing containment below.

For a Work IQ fixture, call the `fetch` tool through `tools/call` with a harmless collection's relative path in `entityUrls`, and leave `$top` out so the documented default of 25 applies.[^src-learn-microsoft-com-4050d0] Work IQ MCP is Microsoft's server, so it fits only the baseline; step 3 needs a server whose credential checks you control.

For step 4, the evidence has to land where the SOC looks. The BYO page's sample Advanced Hunting query reads `CloudAppEvents` where `ActionType` is `ExecuteToolByGateway`.[^src-learn-microsoft-com-cdec1b] On Azure AI Gateway, Foundry's guidance is to confirm the request and its policy result in the gateway's own logs and traces, which need an observability destination first.[^src-learn-microsoft-com-19f3df] Neither page says whether a refused call writes a `CloudAppEvents` row. Test that in your tenant. In the Agent 365 data model a run is a tree of spans sharing a `traceId`, and `gen_ai.conversation.id`, shown in `CloudAppEvents` as `ConversationId`, is its primary join key, so use those keys to find the baseline run and then the denied attempt for the same agent in the test window.[^src-learn-microsoft-com-43f49e] If any step fails, I don't sign off; I treat that agent as shadow AI until it's fixed.

### Pitfalls the test does not catch on its own

- Counting a Defender inventory entry, or a record synchronized through Connected platforms, as enforcement coverage.
- Taking a Conditional Access block as proof that no call executed. Conditional Access acts when Entra issues or refreshes a token, and an API-key call, which Foundry MCP tools support, never reaches it.[^src-learn-microsoft-com-38c743][^src-learn-microsoft-com-19f3df]
- Reading HTTP 200 as success. A tool blocked at Azure AI Gateway and a failed Work IQ tool call both return 200 with `isError` true.[^src-learn-microsoft-com-47a288][^src-learn-microsoft-com-4050d0]

## Join the denial to the right agent before closing the incident

Inventory and telemetry use different identifiers, and a careless join attaches the denial to the wrong agent. Advanced Hunting's agent inventory now lives in `AgentsInfo`, the table Microsoft tells Agent 365 customers to use.[^src-learn-microsoft-com-a4aac5] The old `AIAgentsInfo` table stayed accessible only until July 1, 2026, so any saved query that still reads it needs rewriting.[^src-learn-microsoft-com-a4aac5]

```kql
AgentsInfo
| summarize arg_max(Timestamp, *) by AgentId
| project AgentId, SourceAgentId, EntraAgentId, EntraBlueprintId, ObservabilityId
```

The query keeps each agent's latest record, because `AgentsInfo` adds one whenever a profile is updated.[^src-learn-microsoft-com-52376a] Four of its columns are identifiers the schema keeps apart: the table's own agent ID, the source platform's native ID, the Entra enterprise-application object ID and the blueprint ID.[^src-learn-microsoft-com-a4aac5] The fifth, `ObservabilityId`, links the agent to its usage and activity data in Agent 365,[^src-learn-microsoft-com-a4aac5] but the schema doesn't say which telemetry field it matches, so check that against the baseline run before you join on it.

Agent 365 observability uses the OAuth client identifier, and its docs say: "Throughout these docs, 'agent id' and 'blueprint id' both mean an appId."[^src-learn-microsoft-com-43f49e] Entra treats the object ID and the client ID as separate identifiers and warns against substituting one for the other in Graph requests, and a single-instance agent identity even shares its blueprint's client ID while keeping its own object ID.[^src-learn-microsoft-com-350f6b]

```yaml
agent:
  AgentsInfo:
    AgentId: <agentsinfo-id>
    EntraAgentId: <object-id>
    ObservabilityId: <observability-id>
  appId: <agent-identity-app-id>
run:
  gen_ai.conversation.id: <conversation-id>
  traceId: <trace-id>
token subject: agent identity, human or agent user
gateway decision: denied
gateway correlation ID: <correlation-id>
server outcome: no execution after block
```

I propose this as an incident template. The two tables reuse a name. `AgentId` in `CloudAppEvents` is mapped from `gen_ai.agent.id`, which must hold the agent identity's appId, while `AgentId` in `AgentsInfo` is that table's own identifier for the agent.[^src-learn-microsoft-com-43f49e][^src-learn-microsoft-com-a4aac5] Where those logs reach Microsoft Sentinel, the same fields and timestamps belong in the incident. I would not assume a connector delivers the gateway decision or the server outcome until I have seen them arrive.

Close containment on downstream evidence. Microsoft's governance page says "Agent approval or blocking doesn't necessarily grant or revoke connected-service permissions or credentials."[^src-learn-microsoft-com-f5fc11] The BYO page adds that the gateway enforces a server block only on calls routed through it, and that deleting the registration neither shuts the service down nor revokes its credentials.[^src-learn-microsoft-com-cdec1b] Review the tool grants under Agents > Tools and the connected-service credentials as separate items, each with its own owner. My closure criteria ask for a benign call that is now denied, and gateway and MCP-server logs that show nothing executed after the block.

Entra adds a lever for a whole class of agents. An administrator can act on every agent identity created from one blueprint at once, for example by disabling them all or revoking a permission grant for all of them.[^src-learn-microsoft-com-350f6b] Pulling it also stops every sibling of the compromised agent.

On Monday, run the URL comparison across your Foundry agents, then pick one direct connection and its server owner. Update the tool, and its project connection if one supplies the endpoint, to the complete gateway-routed MCP endpoint, and capture a correlated baseline call.[^src-learn-microsoft-com-19f3df] Then run both denials. Until SecOps can tie the denied attempt to that agent, don't count the tool as governed.

[^src-learn-microsoft-com-47a288]: Microsoft. *Govern tools with Microsoft Agent 365 and AI Gateway | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365)
[^src-learn-microsoft-com-52376a]: Microsoft. *Discover local AI agents with Microsoft Defender for Endpoint - Microsoft Defender for Endpoint | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents)
[^src-learn-microsoft-com-0b2f3b]: Microsoft. *Connected platforms in Microsoft Agent 365 | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms)
[^src-learn-microsoft-com-e62618]: Microsoft. *Manage Tools Gateway in Microsoft 365 admin center | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway)
[^src-learn-microsoft-com-19f3df]: Microsoft. *Govern MCP Tools by Using a Gateway - Microsoft Foundry | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance)
[^src-learn-microsoft-com-cdec1b]: Microsoft. *Bring your own (BYO) MCP server in Microsoft 365 admin center | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server)
[^src-learn-microsoft-com-40aebb]: Microsoft. *Configure Global Secure Access MCP firewall to secure Model Context Protocol traffic - Global Secure Access | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall)
[^src-arxiv-org-21a854]: arXiv. *\[2601.07395\] MCP-ITP: An Automated Framework for Implicit Tool Poisoning in MCP*. [arxiv.org](https://arxiv.org/abs/2601.07395)
[^src-learn-microsoft-com-93cea7]: Microsoft. *Protect AI agents in real time using Microsoft Defender - Microsoft Defender XDR | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection)
[^src-learn-microsoft-com-4050d0]: Microsoft. *Work IQ MCP tool reference | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/tool-reference)
[^src-learn-microsoft-com-350f6b]: Microsoft. *Overview of agent identities in Microsoft Entra | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/entra/agent-id/agent-identities)
[^src-learn-microsoft-com-bcb695]: Microsoft. *Governing Agent identities and access - Microsoft Entra ID Governance | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview)
[^src-learn-microsoft-com-38c743]: Microsoft. *Conditional Access for Agents in Microsoft Entra - Microsoft Entra ID | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id)
[^src-learn-microsoft-com-a4aac5]: *AgentsInfo table in the advanced hunting schema - Microsoft Defender ...*. [learn.microsoft.com](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table)
[^src-learn-microsoft-com-f5fc11]: Microsoft. *Governance and Lifecycle actions for agents available in Microsoft 365 admin center | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions)
[^src-learn-microsoft-com-43f49e]: Microsoft. *Agent 365 Observability Data Model and Concepts | Microsoft Learn*. [learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts)
