# Claim check for draft-v3 (2026-12-03)

All 30 checked entries, in the order they were supplied. Each cited Microsoft Learn page was downloaded again on 2026-12-03 as full HTML. I read the whole article body, every section, note and table. None of the 12 pages has tabs or pivots. "Supported" means the cited page states every part of the sentence. Advice and instructions in the author's voice ("record both", "compare it too") are not counted as claims.

Result: 22 supported, 8 partly, 0 unsupported. My verdicts match all 30 supplied verdicts. Entries 2 and 22 are the same sentence, so 29 distinct sentences were checked. In draft-v3, 7 sentences were replaced, none were cut and 22 were kept as they were.

Pages and their "Last updated" dates on 2026-12-03:

| Footnote | Page | Last updated |
| --- | --- | --- |
| 47a288 | Govern tools with Microsoft Agent 365 and AI Gateway | 2026-11-18 |
| e62618 | Manage Tools Gateway | 2026-11-06 (`updated_at` metadata 2026-11-16) |
| 52376a | Discover local AI agents with Microsoft Defender for Endpoint | 2026-11-03 |
| a4aac5 | AgentsInfo table in the advanced hunting schema | 2026-10-13 |
| 19f3df | Govern MCP tools by using a gateway (Foundry) | 2026-11-17 (metadata 2026-11-24) |
| cdec1b | Bring your own (BYO) MCP server | 2026-11-16 |
| 40aebb | Configure Global Secure Access MCP firewall (preview) | 2026-08-06 |
| 93cea7 | Protect AI agents in real time using Microsoft Defender | 2026-11-23 (metadata 2026-11-25) |
| 350f6b | Agent identities in Microsoft Entra Agent ID | 2026-11-17 |
| bcb695 | Governing Agent identities and access | 2026-11-16 |
| f5fc11 | Governance and lifecycle actions for agents | 2026-10-23 (metadata 2026-11-16) |
| 0b2f3b | Connected platforms in Microsoft Agent 365 | 2026-11-06 |

---

## 1. Supported

**Sentence:** Microsoft says Agent 365 doesn't automatically put a customer-hosted gateway in an agent's path and leaves direct access for you to restrict, for example by making the gateway the server's only permitted caller.[^src-learn-microsoft-com-47a288]

**Evidence (47a288, Preview limitations, Note):** "Microsoft Agent 365 doesn't automatically route agents through a customer-hosted gateway. An agent developer must configure the agent to use the gateway's MCP endpoint. To prevent direct access, restrict MCP server connectivity so the gateway is the only permitted caller or use private networking or network-level access controls when supported."

**v3:** kept.

## 2. Partly

**Sentence:** Foundry is not a supported client on the Agent 365 bring-your-own MCP path during the preview, so its route to Agent 365 tool policy is a connected gateway such as Azure AI Gateway.[^src-learn-microsoft-com-cdec1b][^src-learn-microsoft-com-e62618]

**Evidence:** cdec1b, intro Note: "Supported client surfaces during preview are Copilot Studio, Visual Studio Code, Claude Code, and GitHub Copilot CLI. Azure AI Foundry and Microsoft 365 Declarative Agents aren't supported." e62618, intro: "Connect Azure AI Gateway or a LiteLLM gateway to Microsoft Agent 365 to discover and govern the Model Context Protocol (MCP) servers registered with the gateway." Neither page mentions Foundry using a connected gateway or calls that its route to Agent 365 tool policy. The "so its route..." clause is the author's inference.

**v3:** replaced with the wording supplied for entry 22: "Foundry isn't a supported client on the Agent 365 bring-your-own MCP path during the preview, while a connected gateway such as Azure AI Gateway lets Agent 365 discover and govern the MCP servers registered with that gateway.[^src-learn-microsoft-com-cdec1b][^src-learn-microsoft-com-e62618]" Re-check: supported. cdec1b's Note supports the first clause and e62618's intro supports the second. I didn't use this entry's alternative ("...; separately, you can connect Azure AI Gateway or a LiteLLM gateway..."). It brings in LiteLLM, which the article doesn't otherwise mention, and it breaks the paragraph's "Two points ... apply to Foundry" framing.

## 3. Supported

**Sentence:** The enable label above comes from the AI Gateway page, updated 18 November 2026; the older Manage Tools Gateway page shows a toggle next to Microsoft Azure instead, so record your tenant's label.[^src-learn-microsoft-com-47a288][^src-learn-microsoft-com-e62618]

**Evidence:** 47a288, Grant access to Microsoft Agent 365, step 5: "Enable AI Gateway service and AI Gateway." The page shows "Last updated on 2026-11-18". e62618, Connect the Azure gateway to Microsoft 365: "Next to Microsoft Azure, turn on the toggle to connect an Azure API Management service or Azure AI Gateway." That page shows "Last updated on 2026-11-06" and its metadata says 2026-11-16, so it is the older page by either date. "Record your tenant's label" is the author's instruction.

**v3:** kept.

## 4. Supported

**Sentence:** Without that list, Agent 365 can't see the tools, and the block has to be made in the AI Gateway portal.[^src-learn-microsoft-com-47a288]

**Evidence (47a288):** The last step of "Control access to individual tools" says: "When the MCP Server doesn't have an static list of allowed tools configured, Microsoft Agent 365 can't retrieve the list of tools available. In those cases, use the AI Gateway portal to block the tool." Preview limitations adds: "Tool-level governance for MCP servers with dynamic allowed tools isn't available. Use a static list of tools."

**v3:** kept.

## 5. Supported

**Sentence:** The page describes no argument-level rules and no deny-by-default decision for calls that no block covers, so I don't assume either exists.[^src-learn-microsoft-com-47a288]

**Evidence (47a288):** I read every section of the page: intro, Prerequisites, How it works, Grant access, Discover, Control access to individual tools, Block or unblock an MCP server, Tool threat protection and Preview limitations. The only controls are:

- a server block, through a managed `return-response` policy (HTTP 403)
- a named-tool block (HTTP 200 with `isError`)
- Defender and Purview tool threat protection, configured in the gateway

No argument-level rule or default deny for unblocked calls is described. The intro says "Existing agents can continue using their configured gateway endpoints."

**v3:** kept.

## 6. Supported

**Sentence:** An Agent 365 tool threat protection policy, set in the AI Gateway portal, has Defender and Purview evaluate tool requests and results.[^src-learn-microsoft-com-e62618]

**Evidence (e62618, Protect Azure AI Gateway tool calls with Microsoft Defender):** "configure the Agent 365 tool threat protection policy in the AI Gateway portal. The policy uses Microsoft Defender and Microsoft Purview to evaluate tool requests and results."

**v3:** kept.

## 7. Supported

**Sentence:** It needs the AI Gateway tier of Azure API Management and a delegated Entra user token, and Microsoft doesn't support app-only service-to-service calls.[^src-learn-microsoft-com-e62618]

**Evidence (e62618, same section):** "This protection requires the AI Gateway tier in Azure API Management and a delegated Microsoft Entra ID user token. App-only service-to-service calls aren't supported."

**v3:** kept.

## 8. Supported

**Sentence:** On Azure AI Gateway, a preview integration, the block answers HTTP 403 with the error code `AccessBlockedByGateway` and a correlation ID; record both, and require no successful execution in the server's log.[^src-learn-microsoft-com-47a288]

**Evidence (47a288, Block or unblock an MCP server):** "The gateway returns HTTP status `403` for requests to that MCP server." The sample response is `HTTP/1.1 403 Forbidden` with an `x-correlation-id` header, `"code": "AccessBlockedByGateway"` and a `correlationId`. The page's "Preview limitations" section covers "the integration with Microsoft Agent 365", which supports "a preview integration". "Record both" and the log check are the author's test steps.

**v3:** kept.

## 9. Supported

**Sentence:** A named-tool block instead returns HTTP 200 with `isError` true, a `ToolNotAvailable` denial code and its own correlation ID.[^src-learn-microsoft-com-47a288]

**Evidence (47a288, Control access to individual tools):** "A blocked tool call results in a 200 response but agents receive a JSON-RPC response with `isError=True` and a description of the error." The sample is `HTTP/1.1 200 OK` with an `x-correlation-id` header and `"isError": true`. Its `_meta` `com.microsoft.azure.ai.gateway/denial` object holds `"code": "ToolNotAvailable"` and a `correlationId`.

**v3:** kept.

## 10. Supported

**Sentence:** That consent covers every MCP server in the connected gateway,[^src-learn-microsoft-com-e62618] and the role it grants lets Agent 365, under its own app-only identity, read gateway resources, read and write API-scoped policies, and discover supported resources in current and future subscriptions.[^src-learn-microsoft-com-47a288]

**Evidence:** e62618, Connect the Azure gateway to Microsoft 365: "You need to provide consent once per tenant, and it applies to all MCP servers in the connected gateway." 47a288, Grant access: a one-time, tenant-level consent grants the A365 MCP Gateway Policy Operator Azure role. The grant lets the Agent 365 service identity:

- "Read AI Gateway resources."
- "Read API-scoped policies."
- "Write API-scoped policies."
- "Discover supported resources in existing and future tenant subscriptions."

The same section says "After you grant consent, governance operations run under Microsoft Agent 365's app-only identity."

**v3:** kept.

## 11. Supported

**Sentence:** Under Assets > AI agents > Local agents, an agent's details pane lists each configured MCP server's name, type and endpoint; for a local server, Defender records the command that starts it.[^src-learn-microsoft-com-52376a]

**Evidence (52376a):** View local AI agents in the inventory: "select Assets > AI agents", then "Select the Local agents tab". View the details of a local AI agent: "MCP servers lists the MCP servers configured for the agent, with the name, type, and endpoint of each server." Work with local AI agent profiles: `localMcps` is "MCP servers that run locally on the device, including the command that starts each one". The MCP query section also says a local server's "`Location` holds the command that starts it". The sentence doesn't place the command in the pane, whose "Local MCP servers" section "lists the local MCP entries discovered on the device".

**v3:** kept.

## 12. Partly

**Sentence:** A per-ring checklist stops anyone from reading a missing entry as a missing agent, and MCP configuration discovery needs every line of it.[^src-learn-microsoft-com-52376a]

**Evidence (52376a, Prerequisites and Licensing):** The prerequisites cover every checklist line:

- commercial cloud ("Sovereign and national clouds aren't supported")
- Defender for Endpoint Plan 2 ("the minimum license for local AI agent discovery")
- onboarded devices
- a supported Windows or macOS version, with minimum versions `4.18.26090.9` (2609) "or later" and `101.26072.0017` "or later"
- Defender Antivirus "running in active mode ... with real-time protection enabled"

The Note adds: "MCP server configuration discovery still requires antivirus active mode and real-time protection." The page says nothing about checklists or about reading a missing entry as a missing agent. That clause is inference.

**v3:** replaced with "MCP configuration discovery needs every line of the checklist below.[^src-learn-microsoft-com-52376a]" Re-check: supported. Each line is a listed prerequisite, and the VS Code inventory exception doesn't cover MCP server configuration discovery.

## 13. Partly

**Sentence:** A ring that misses one has a blind spot, so its count is a floor, and even a full count measures installations, one per agent, device and account.[^src-learn-microsoft-com-52376a]

**Evidence (52376a):** Prerequisites: "Before you can discover local AI agents on endpoints, make sure you meet the following requirements". View local AI agents in the inventory: "The list shows one entry for each agent installation, so an agent that runs on several devices, or under several accounts on the same device, appears more than once." Get an inventory of local AI agents: "Each `AgentId` represents one agent profile, which is a single agent on a single device for a single account." The page never says what a missed prerequisite does to the counts, and it never calls a count a floor. Both are inference.

**v3:** replaced with "Microsoft lists each line as a requirement to meet before you can discover local AI agents, and even then the inventory counts installations, one entry per agent, device and account.[^src-learn-microsoft-com-52376a]" Re-check: supported.

## 14. Partly

**Sentence:** Microsoft says the inventory of certain VS Code extensions, which needs only an onboarded, reporting client, doesn't indicate runtime protection support, and its macOS entries remain in preview.[^src-learn-microsoft-com-52376a]

**Evidence (52376a, Prerequisites Note):** Inventory discovery for the VS Code extensions marked with footnote 1 "uses an onboarded, running, and reporting Defender for Endpoint client". "This inventory collection doesn't require antivirus active mode or the extension to run." "This exception doesn't indicate runtime protection support. The macOS extension entries remain in preview." "Needs only" overstates this. The exception lifts only the active-mode and real-time-protection line ("except for the Windows and macOS VS Code extension inventory entries"). It doesn't lift the cloud, license, onboarding, OS or minimum-version requirements.

**v3:** replaced with "Certain VS Code extensions are inventoried through an onboarded, running and reporting client without requiring antivirus active mode, but Microsoft says this exception doesn't indicate runtime protection support, and the macOS extension entries remain in preview.[^src-learn-microsoft-com-52376a]" Re-check: supported.

## 15. Supported

**Sentence:** The old `AIAgentsInfo` table stayed accessible only until July 1, 2026, so any saved query that still reads it needs rewriting.[^src-learn-microsoft-com-a4aac5]

**Evidence (a4aac5, Important note):** "The `AIAgentsInfo` table is transitioning to the `AgentsInfo` table. Microsoft Agent 365 customers should use the `AgentsInfo` table today. The `AIAgentsInfo` table remains accessible until July 1, 2026. Migrate your queries from `AIAgentsInfo` to `AgentsInfo` before this date." The page was last updated 2026-10-13 and still uses the present tense. It doesn't separately confirm that access ended. The past tense restates the page's own cutoff date as of 2026-12-03.

**v3:** kept.

## 16. Supported

**Sentence:** The query keeps each agent's latest record, because `AgentsInfo` adds one whenever a profile is updated.[^src-learn-microsoft-com-52376a]

**Evidence (52376a, Work with local AI agent profiles):** "`AgentsInfo` adds a record each time an agent profile is updated, so a single agent usually has several records. To return only the most recent record for each agent, summarize with `arg_max` on `Timestamp`". The draft's KQL uses `summarize arg_max(Timestamp, *) by AgentId`. The same section notes that a reinstalled agent can get a new `AgentId`, which leaves the earlier record marked `Deleted`. It says to "filter out `Deleted` and `Uninstalled` records when you want a current inventory". The draft's query doesn't do this. Per instructions, I left the code block untouched.

**v3:** kept.

## 17. Supported

**Sentence:** Defender for Endpoint keeps its own inventory of supported local agents on onboarded Windows and macOS devices, with each agent's configured MCP servers.[^src-learn-microsoft-com-52376a]

**Evidence (52376a):**

- Intro: "Microsoft Defender discovers supported AI agents and their MCP servers on onboarded devices. It surfaces these agents in the AI agent inventory and advanced hunting."
- Prerequisites: "a supported version of Windows or macOS".
- Licensing: Plan 2 covers "Discover local AI agents and view them in the AI agent inventory, including the agent details, the device and account, and the configured MCP servers".

"Its own" fairly describes Defender's inventory. The page doesn't mention the Agent 365 registry.

**v3:** kept.

## 18. Supported

**Sentence:** Where a project connection supplies the endpoint, Foundry uses it instead of the tool's own server URL, so compare it too.[^src-learn-microsoft-com-19f3df]

**Evidence (19f3df):** The Troubleshooting row "The tool still calls the MCP server directly." gives this cause: "When a project connection endpoint differs from `server_url`, Foundry uses the project connection endpoint." Its resolution: "If a project connection provides the endpoint, update that endpoint too." The Confirm routing and Verify sections say to check that the configured endpoint is the gateway-routed one, not the direct backend URL.

**v3:** kept. The supplied fix text was identical to the sentence.

## 19. Supported

**Sentence:** It needs TLS inspection and sees only remote servers over Streamable HTTP or Server-Sent Events, so a local stdio server never reaches it; it also skips JSON-RPC batches.[^src-learn-microsoft-com-40aebb]

**Evidence (40aebb):** Prerequisites: "Transport Layer Security (TLS) inspection enabled. ... Without TLS inspection, Global Secure Access can't parse or enforce MCP policy." Known limitations:

- "The MCP firewall inspects MCP traffic over streamable HTTP and Server-Sent Events transport only. MCP traffic over stdio or other non-HTTP transport isn't supported."
- "Only remote MCP servers are inspected. Local MCP servers that run on a device aren't visible to Global Secure Access."
- "JSON-RPC batches aren't inspected."

**v3:** kept. The supplied fix text was identical.

## 20. Supported

**Sentence:** Inspection scope differs by platform: for Agent 365 Tooling Servers it's generally available, working through Work IQ MCP and extending to customer MCP tools onboarded to Agent 365.[^src-learn-microsoft-com-93cea7]

**Evidence (93cea7, How real-time protection works):** "Coverage depends on the agent type: Agent 365 Tooling Servers (GA): Defender integrates with Work IQ MCP to evaluate tool invocations and responses, including invocations of customer MCP tools onboarded to Agent 365." The Note at the top lists "Agent 365 Tooling Servers (WorkIQ and Custom MCP)".

**v3:** kept. The supplied fix text was identical.

## 21. Supported

**Sentence:** Foundry agents get broader coverage in preview, from user requests to tool responses, while Copilot Studio coverage, also preview, is limited to tool invocations by agents on the standard agent harness.[^src-learn-microsoft-com-93cea7]

**Evidence (93cea7, same section):**

- "Foundry agents (Preview): Protection evaluates user requests, agent responses, tool invocations and responses." That is a superset of the Tooling Servers and Copilot Studio scopes, so "broader" holds.
- "Copilot Studio agents (Preview): Protection currently evaluates tool invocations only."
- Note: "Real-time protection for Copilot Studio agents is supported only for agents built using the standard agent harness."

**v3:** kept. The supplied fix text was identical.

## 22. Partly (same sentence as entry 2)

**Sentence:** Foundry is not a supported client on the Agent 365 bring-your-own MCP path during the preview, so its route to Agent 365 tool policy is a connected gateway such as Azure AI Gateway.[^src-learn-microsoft-com-cdec1b][^src-learn-microsoft-com-e62618]

**Evidence:** cdec1b's intro Note names the preview clients (Copilot Studio, Visual Studio Code, Claude Code, GitHub Copilot CLI) and says "Azure AI Foundry and Microsoft 365 Declarative Agents aren't supported." e62618's intro says connecting Azure AI Gateway or LiteLLM lets Agent 365 discover and govern the MCP servers registered with that gateway. Neither page names a gateway as Foundry's route to Agent 365 tool policy. That link is inference.

**v3:** this entry's fix is the one applied (see entry 2). Re-check: supported.

## 23. Supported

**Sentence:** Identities inherit delegated scopes from their blueprint, though each identity and agent user can also hold distinct access rights.[^src-learn-microsoft-com-bcb695]

**Evidence (bcb695):** Assigning access to agent identities: "When created, agent identities have limited permissions, such as OAuth 2 delegated permission scopes inherited from their parent agent identity blueprint." Agent identities basics: "Each agent identity and agent user can have distinct access rights."

**v3:** kept.

## 24. Partly

**Sentence:** The blueprint is the wider boundary, because it holds the credentials and, in multi-instance mode, impersonates each child identity.[^src-learn-microsoft-com-350f6b]

**Evidence (350f6b):**

- Intro: "Its blueprint defines authentication settings and holds any client credentials. In multi-instance mode, the blueprint impersonates its child agent identities."
- Anatomy: "Credentials are configured on the blueprint, not the agent identity."
- Authorizing agent identities: "Credentials reside on the blueprint, not the agent identity."

The page never calls the blueprint a wider boundary or compares its reach with an identity's. That is inference.

**v3:** replaced with "Credentials live on the blueprint, not the agent identity, and in multi-instance mode the blueprint impersonates each of its child agent identities.[^src-learn-microsoft-com-350f6b]" Re-check: supported.

## 25. Supported

**Sentence:** Until an agent is published, it authenticates with a default agent identity shared by every agent in its project.[^src-learn-microsoft-com-bcb695]

**Evidence (bcb695, Agent identities in other Microsoft products and portals, Foundry bullet):** "When the first agent in a Foundry project is created, Microsoft Foundry provisions a default agent identity blueprint and a default agent identity for the project, and agents in the project authenticate by using the shared project's agent identity. Publishing an agent automatically creates a dedicated agent identity blueprint and agent identity, and the agent will authenticate by using the unique agent identity." The Foundry scope comes from the draft's preceding sentence, "Foundry adds a catch."

**v3:** kept.

## 26. Partly

**Sentence:** For an agent built in Microsoft Foundry, a registry block affects only its availability in Microsoft Copilot Chat, so it is no evidence that the agent's MCP calls stopped.[^src-learn-microsoft-com-f5fc11]

**Evidence (f5fc11):** Block or unblock agents: "blocking an agent that you created by using SharePoint or Microsoft Foundry only impacts its availability in Microsoft Copilot Chat." Intro: "Agent approval or blocking doesn't necessarily grant or revoke connected-service permissions or credentials. To manage plugins, skills, and MCP servers, use Agents > Tools." The page says nothing about a Foundry agent's MCP calls. The "so it is no evidence..." clause is inference.

**v3:** replaced with "For an agent built in Microsoft Foundry, a registry block affects only its availability in Microsoft Copilot Chat, and Microsoft notes that blocking an agent doesn't necessarily revoke connected-service permissions or credentials.[^src-learn-microsoft-com-f5fc11]" Re-check: supported. The article quotes the same f5fc11 sentence again in "Join the denial to the right agent before closing the incident" ("Agent approval or blocking doesn't necessarily grant or revoke ..."), so v3 makes this point twice.

## 27. Supported

**Sentence:** The BYO page's sample Advanced Hunting query reads `CloudAppEvents` where `ActionType` is `ExecuteToolByGateway`.[^src-learn-microsoft-com-cdec1b]

**Evidence (cdec1b, Monitor and observe MCP server activity):** The sample Defender advanced hunting KQL is `CloudAppEvents | where ActionType in ( "ExecuteToolByGateway") | where RawEventData contains "tool name"`.

**v3:** kept.

## 28. Supported

**Sentence:** An administrator can act on every agent identity created from one blueprint at once, for example by disabling them all or revoking a permission grant for all of them.[^src-learn-microsoft-com-350f6b]

**Evidence (350f6b, Blueprints: Consistent security for agent identities):** Every identity is created from the same blueprint, so "This feature allows the Microsoft Entra administrator to take actions like":

- "Apply a conditional access policy to all Sales Assistant Agents."
- "Disable all Sales Assistant agents."
- "Revoke a permission grant for all Sales Assistant agents."

Blueprints let the administrator "secure agent identities at scale by setting rules and performing operations based on the kind of agent".

**v3:** kept.

## 29. Supported

**Sentence:** Sync is manual, so re-run `Sync agents` after source changes and before any review that depends on current registry data.[^src-learn-microsoft-com-0b2f3b]

**Evidence (0b2f3b):** Current limitations: "Manual synchronization only. Agent 365 doesn't currently sync on a schedule ... Re-run Sync agents after you add, update, or remove agents in the source platform, and before reviews that depend on current registry data." Create a platform connection: "You need to manually synchronize the agents."

**v3:** kept.

## 30. Partly

**Sentence:** A registered server can't be republished as a new version during the preview, so get its tool descriptions right first.[^src-learn-microsoft-com-cdec1b]

**Evidence (cdec1b):** How a BYO MCP server works, Note: "You can't republish new versions of your remote MCP server during preview." The page doesn't link this to tool descriptions or advise getting them right first. Evaluate MCP servers: "You can evaluate the quality of your MCP tool definitions by using the `a365 develop-mcp evaluate` command. This command inspects your server's tool schemas and generates a report with actionable guidance for improving tool names, descriptions, and parameter schemas."

**v3:** replaced with "A registered server can't be republished as a new version during the preview, and the `a365 develop-mcp evaluate` command reports how to improve its tool names, descriptions and parameter schemas.[^src-learn-microsoft-com-cdec1b]" Re-check: supported.

---

## Not in the 30

flagged.json also lists two sentences that have no citation. They aren't among the 30 checked entries, and v3 leaves them unchanged:

- "So a Foundry agent's tool call is in scope, under a preview, and only an enabled custom rule blocks it." This was flagged as unsupported.
- "Keep Azure AI Gateway separate from the Agent 365 Tooling Gateway, which serves the Bring Your Own MCP Server path." This was flagged as uncited.
