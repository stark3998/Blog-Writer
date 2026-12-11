# Source register: Microsoft documentation read for the Agent 365 guide

Fetched 2026-12-03. 1177 Microsoft Learn pages, grouped by research domain. "Updated" is Microsoft's own last-updated date (ms.date) for each page. Web sources found by the external sweeps (announcements, community, code, licensing, frameworks and publishing) are listed in each sweep's own file.

| Domain | Pages |
|---|---|
| Agent 365: discovery (connected platforms, local agents, shadow AI) | 14 |
| Agent 365: tools, MCP servers, Tools Gateway | 38 |
| Agent 365: SDK, CLI, identity blueprints, observability, publishing | 84 |
| Agent 365: identity, data access, agents with their own identity | 15 |
| Agent 365: platform, registry, agent map, lifecycle, settings, compliance | 93 |
| Microsoft Entra: Agent ID, Conditional Access, ID Protection, ID Governance, Global Secure Access | 152 |
| Microsoft Defender: XDR, Endpoint, Cloud Apps, Cloud, advanced hunting | 121 |
| Sentinel, Security Copilot, Azure Monitor, security architecture guidance | 54 |
| Microsoft Purview: DSPM for AI, DLP, labels, audit, IRM, eDiscovery, retention | 85 |
| Intune, Windows 365 for Agents, devices | 43 |
| Microsoft Foundry: agent service, identity, guardrails, control plane, observability | 148 |
| Copilot Studio and Power Platform governance | 217 |
| Microsoft 365 Copilot: agents, Work IQ, billing, business analytics | 110 |
| Reference pages (grep only) | 3 |

## Agent 365: discovery (connected platforms, local agents, shadow AI)

| Page | Updated |
|---|---|
| [Local agents in Microsoft 365 admin center (Preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local) | 2026-09-04 |
| [Shadow AI in Microsoft 365 admin center (Preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai) | 2026-08-25 |
| [Configure cross-account access for Amazon Bedrock (Frontier)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/configure-amazon-bedrock-cross-account-access) | 2026-09-14 |
| [Configure cross-project access for Google Vertex AI (Frontier)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/configure-google-vertex-cross-project-access) | 2026-11-19 |
| [Connected platforms in Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms) | 2026-11-05 |
| [Connect Amazon Bedrock to Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-amazon-bedrock) | 2026-09-28 |
| [Connect Anthropic Claude managed agents to Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-anthropic-claude) | 2026-09-28 |
| [Connect Databricks Genie to Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-databricks-genie) | 2026-10-15 |
| [Connect Google Vertex AI to Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-google-vertex-ai) | 2026-11-19 |
| [Connect Oracle generative AI agents to Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-oracle-generative-ai) | 2026-09-28 |
| [Connect Salesforce Agentforce to Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-salesforce-agent-force) | 2026-10-02 |
| [Connect Snowflake Cortex to Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-snowflake-cortex) | 2026-09-28 |
| [Third-party agent observability with Microsoft Agent 365 (Frontier)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability) | 2026-09-28 |
| [Troubleshoot connected platforms in Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/troubleshoot-connected-platforms) | 2026-11-05 |

## Agent 365: tools, MCP servers, Tools Gateway

| Page | Updated |
|---|---|
| [Govern tools with Microsoft Agent 365 and Azure API Management (preview)](https://learn.microsoft.com/en-us/azure/api-management/agent-365) | 2026-09-24 |
| [Import an A2A agent API](https://learn.microsoft.com/en-us/azure/api-management/agent-to-agent-api) | 2026-05-06 |
| [Protect tool calls with tool threat protection in AI Gateway](https://learn.microsoft.com/en-us/azure/api-management/ai-gateway-policy-tool-threat) | 2026-09-24 |
| [Import an Amazon Bedrock passthrough language model API](https://learn.microsoft.com/en-us/azure/api-management/amazon-bedrock-passthrough-llm-api) | 2026-02-26 |
| [Authenticate and authorize access to LLM APIs by using Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/api-management-authenticate-authorize-ai-apis) | 2025-12-19 |
| [Log token usage, prompts, and completions for language model APIs](https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-llm-logs) | 2026-06-12 |
| [Import a Microsoft Foundry API](https://learn.microsoft.com/en-us/azure/api-management/azure-ai-foundry-api) | 2026-03-30 |
| [Import an Azure OpenAI API as a REST API](https://learn.microsoft.com/en-us/azure/api-management/azure-openai-api-from-specification) | 2025-12-18 |
| [Enable semantic caching for LLM APIs in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/azure-openai-enable-semantic-caching) | 2026-08-24 |
| [Expose REST API in API Management as an MCP server](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server) | 2026-04-28 |
| [Expose and govern an existing MCP server](https://learn.microsoft.com/en-us/azure/api-management/expose-existing-mcp-server) | 2026-04-28 |
| [AI gateway in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities) | 2026-05-29 |
| [Govern MCP servers with API Management products](https://learn.microsoft.com/en-us/azure/api-management/govern-mcp-server-products) | 2026-06-23 |
| [Enforce content safety checks on LLM requests](https://learn.microsoft.com/en-us/azure/api-management/llm-content-safety-policy) | 2026-08-18 |
| [Emit metrics for consumption of large language model tokens](https://learn.microsoft.com/en-us/azure/api-management/llm-emit-token-metric-policy) | 2026-09-15 |
| [Get cached responses of large language model API requests](https://learn.microsoft.com/en-us/azure/api-management/llm-semantic-cache-lookup-policy) | 2026-08-18 |
| [Cache responses to large language model API requests](https://learn.microsoft.com/en-us/azure/api-management/llm-semantic-cache-store-policy) | 2026-06-02 |
| [Limit large language model API token usage](https://learn.microsoft.com/en-us/azure/api-management/llm-token-limit-policy) | 2026-04-01 |
| [Manage MCP servers programmatically in API Management](https://learn.microsoft.com/en-us/azure/api-management/manage-mcp-servers-rest-api) | 2026-06-23 |
| [About MCP servers in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-overview) | 2026-09-11 |
| [How to roll out new MCP server versions safely in API Management](https://learn.microsoft.com/en-us/azure/api-management/mcp-server-versions) | 2026-06-23 |
| [Monitor MCP server traffic in Azure API Management](https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers) | 2026-06-23 |
| [Import an OpenAI-compatible Google Gemini API](https://learn.microsoft.com/en-us/azure/api-management/openai-compatible-google-gemini-api) | 2026-02-26 |
| [Import a language model API](https://learn.microsoft.com/en-us/azure/api-management/openai-compatible-llm-api) | 2026-02-26 |
| [Secure access to MCP servers in API Management](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers) | 2026-09-11 |
| [Use token authentication for the self-hosted gateway](https://learn.microsoft.com/en-us/azure/api-management/self-hosted-gateway-default-authentication) | 2026-02-19 |
| [Create and manage a unified model API](https://learn.microsoft.com/en-us/azure/api-management/unified-model-api) | 2026-11-17 |
| [Validate Microsoft Entra token](https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy) | 2026-08-18 |
| [List of all MCP servers \| Microsoft Learn](https://learn.microsoft.com/en-us/connectors/connector-reference/connector-reference-mcpserver-connectors) | 2026-03-17 |
| [Verified publisher certification process](https://learn.microsoft.com/en-us/connectors/custom-connectors/submit-for-certification) | 2026-11-17 |
| [Overview of the Tools page in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/manage-tools-for-agent) | 2026-11-06 |
| [Deploy connectors in the Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-365/copilot/connectors/deployment-overview) | 2026-10-26 |
| [Use developer experiences to manage MCP servers](https://learn.microsoft.com/en-us/microsoft-agent-365/add-mcp-tools-developer-experiences) | 2026-10-08 |
| [Overview of the Tools page in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-tools-overview) | 2026-11-06 |
| [Bring your own (BYO) MCP server](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server) | 2026-11-05 |
| [Manage plugins, skills, and MCP servers](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers) | 2026-11-24 |
| [Manage Tools Gateway](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway) | 2026-11-05 |
| [Understand MCP server options in Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview) | 2026-11-18 |

## Agent 365: SDK, CLI, identity blueprints, observability, publishing

| Page | Updated |
|---|---|
| [Agent Framework documentation](https://learn.microsoft.com/en-us/agent-framework/) | 2026-10-23 |
| [Microsoft Agent 365 SDK for .NET](https://learn.microsoft.com/en-us/dotnet/api/agent365-sdk-dotnet/agent365-overview) | 2026-11-06 |
| [Microsoft OpenTelemetry Distro for .NET reference](https://learn.microsoft.com/en-us/dotnet/api/opentelemetry-dotnet/opentelemetry-overview) | 2026-11-12 |
| [Microsoft Agent 365 SDK for JavaScript](https://learn.microsoft.com/en-us/javascript/api/agent365-sdk-node/agent365-overview) | 2026-11-06 |
| [Microsoft OpenTelemetry Distro JavaScript reference](https://learn.microsoft.com/en-us/javascript/api/opentelemetry-javascript/opentelemetry-overview) | 2026-11-12 |
| [Microsoft 365 Agents SDK documentation](https://learn.microsoft.com/en-us/microsoft-365/agents-sdk/) | 2025-05-09 |
| [Test your agent locally in Microsoft 365 Agents Playground](https://learn.microsoft.com/en-us/microsoft-365/agents-sdk/test-with-toolkit-project) | 2026-07-24 |
| [Microsoft 365 Agents Toolkit](https://learn.microsoft.com/en-us/microsoft-365/developer/overview-m365-agents-toolkit) | 2026-01-26 |
| [Microsoft Agent 365 SDK and CLI](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/) | 2026-10-19 |
| [Install and use the Agent 365 CLI](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-cli) | 2026-10-01 |
| [Microsoft Agent 365 SDK overview](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-sdk) | 2026-11-05 |
| [Agent 365 Skills for guided agent setup](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-skills) | 2026-10-15 |
| [Agent messaging endpoint](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-messaging-endpoint) | 2026-07-07 |
| [Deprecated Agent 365 Observability SDK](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/archive/observability-sdk) | 2026-10-01 |
| [Choose an Agent 365 integration option](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/choose-integration-option) | 2026-09-30 |
| [Configure the Agent 365 CLI for US Government clouds](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/configure-cloud-endpoints) | 2026-10-20 |
| [Create agent instances](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/create-instance) | 2026-07-07 |
| [Custom client app registration for Agent 365 CLI](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/custom-client-app-registration) | 2026-08-31 |
| [Build an Agent 365 agent deployed in Amazon Web Services (AWS)](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/deploy-agent-aws) | 2026-07-07 |
| [Deploy agent to Azure](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/deploy-agent-azure) | 2026-10-01 |
| [Build an Agent 365 agent deployed in Google Cloud Platform (GCP)](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/deploy-agent-gcp) | 2026-07-28 |
| [Integrate agent observability using direct OTel](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-integration) | 2026-10-01 |
| [Troubleshoot direct OTel observability](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-troubleshooting) | 2026-10-01 |
| [Agent 365 SDK frequently asked questions](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/faq) | 2026-10-15 |
| [Quickstart: Connect an existing agent to Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/get-started) | 2026-10-15 |
| [Agent 365 identity](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/identity) | 2026-08-10 |
| [Handle messages](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/message-handling) | 2026-07-07 |
| [Microsoft OpenTelemetry Distro](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/microsoft-opentelemetry) | 2026-11-10 |
| [Mock tooling server](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/mock-tooling-server) | 2026-07-07 |
| [Notify agents](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/notification) | 2026-11-05 |
| [Agent 365 observability attribute reference](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-attribute-reference) | 2026-11-10 |
| [Observability authentication setup](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-authentication-setup) | 2026-10-01 |
| [Agent 365 observability concepts](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts) | 2026-10-01 |
| [Publish agent to Microsoft admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/publish) | 2026-07-07 |
| [Quickstart: Set up and run the JavaScript Claude Agent SDK sample agent](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/quickstart-nodejs-claude) | 2026-10-01 |
| [Quickstart: Set up and run the JavaScript LangChain sample agent](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/quickstart-nodejs-langchain) | 2026-10-01 |
| [Quickstart: Set up and run the Python Agent framework sample agent](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/quickstart-python-agent-framework) | 2026-10-01 |
| [Agent 365 CLI reference](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/) | 2026-07-07 |
| [Agent 365 CLI cleanup command reference](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/cleanup) | 2026-09-24 |
| [Agent 365 CLI develop command reference](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/develop) | 2026-10-01 |
| [Agent 365 CLI develop-mcp command reference](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/develop-mcp) | 2026-10-20 |
| [Agent 365 CLI logs command reference](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/logs) | 2026-07-07 |
| [Agent 365 CLI publish command reference](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/publish) | 2026-07-07 |
| [Agent 365 CLI query-entra command reference](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/query-entra) | 2026-07-07 |
| [Agent 365 CLI setup command reference](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/setup) | 2026-10-01 |
| [Setup agent blueprint](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/registration) | 2026-09-30 |
| [Agent 365 SDK samples and prompts](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/samples) | 2026-10-22 |
| [Migrate to Microsoft Agent 365 SDK 2.0](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/sdk-2-0-migration) | 2026-11-05 |
| [Create a Microsoft Marketplace offer for your AI agents extended with Microsoft Agent 365 in Partner Center](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/submit-agent-partner-center) | 2026-07-07 |
| [Test agents by using Dev Tunnels](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/test-with-devtunnels) | 2026-07-07 |
| [Test agents by using the Microsoft Agent 365 SDK](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/testing) | 2026-10-01 |
| [Integrate Microsoft Entra Agent ID with third-party identity providers](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/third-party-identity-providers) | 2026-08-10 |
| [Add and manage tools](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/tooling) | 2026-11-05 |
| [Agent 365 troubleshooting guide](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/troubleshooting) | 2026-10-01 |
| [Agent 365 SDK validation checklist](https://learn.microsoft.com/en-us/microsoft-agent-365/developer/validation-checklist) | 2026-08-10 |
| [Manage your apps in Developer Portal](https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/build-and-test/manage-your-apps-in-developer-portal) | 2026-09-24 |
| [Create a Partner Center developer account](https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/deploy-and-publish/appsource/prepare/create-partner-center-dev-account) | 2022-12-20 |
| [Agent Store Validation Guidelines](https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/deploy-and-publish/appsource/prepare/review-copilot-validation-guidelines) | 2026-08-13 |
| [Prepare your Teams Store submission](https://learn.microsoft.com/en-us/microsoftteams/platform/concepts/deploy-and-publish/appsource/prepare/submission-checklist?tabs=desktop) | 2026-08-05 |
| [Microsoft 365 Agents Playground](https://learn.microsoft.com/en-us/microsoftteams/platform/toolkit/debug-your-agents-playground) | 2026-09-02 |
| [Microsoft 365 Agents Playground](https://learn.microsoft.com/en-us/microsoftteams/platform/toolkit/debug-your-agents-playground?tabs=vscode%2Cclijs) | 2026-09-02 |
| [Microsoft Agent 365 SDK for Python](https://learn.microsoft.com/en-us/python/api/agent365-sdk-python/agent365-overview) | 2026-11-06 |
| [Microsoft OpenTelemetry Distro Python reference](https://learn.microsoft.com/en-us/python/api/opentelemetry-python/opentelemetry-overview) | 2026-11-11 |
| [Agent Framework Sample Agent - Python](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/agent-framework-sample-agent---python/) | 2026-11-13 |
| [Agent Framework (Simple) Sample](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/agent-framework-simple-sample/) | 2026-11-13 |
| [Autonomous Agent — .NET Sample](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/autonomous-agent--net-sample/) | 2026-11-13 |
| [Autonomous Agent — Node.js Sample](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/autonomous-agent--nodejs-sample/) | 2026-11-13 |
| [Autonomous Agent — Python Sample](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/autonomous-agent--python-sample/) | 2026-11-13 |
| [Claude Sample Agent - Node.js](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/claude-sample-agent---nodejs/) | 2026-11-13 |
| [Claude Sample Agent - Python](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/claude-sample-agent---python/) | 2026-11-13 |
| [Copilot Studio Sample Agent - Node.js](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/copilot-studio-sample-agent---nodejs/) | 2026-11-13 |
| [CrewAI Agent Sample - Python](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/crewai-agent-sample---python/) | 2026-11-13 |
| [Devin Sample Agent - Node.js](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/devin-sample-agent---nodejs/) | 2026-11-13 |
| [Google ADK Sample Agent - Python](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/google-adk-sample-agent---python/) | 2026-11-13 |
| [LangChain Sample Agent - Node.js](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/langchain-sample-agent---nodejs/) | 2026-11-13 |
| [Observability — Agent 365 SDK alongside Azure Monitor](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/observability--agent-365-sdk-alongside-azure-monitor/) | 2026-11-06 |
| [Observability — Agent 365 SDK with LangGraph](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/observability--agent-365-sdk-with-langgraph/) | 2026-11-06 |
| [Observability — Agent 365 SDK with manual OTel + manual instrumentation](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/observability--agent-365-sdk-with-manual-otel--manual-instrumentation/) | 2026-11-06 |
| [OpenAI Sample Agent - Node.js](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/openai-sample-agent---nodejs/) | 2026-11-13 |
| [OpenAI Sample Agent - Python](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/openai-sample-agent---python/) | 2026-11-13 |
| [Perplexity Sample Agent - Node.js](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/perplexity-sample-agent---nodejs/) | 2026-11-13 |
| [Semantic Kernel Sample Agent - C#/.NET](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/semantic-kernel-sample-agent---cnet/) | 2026-11-13 |
| [Vercel AI SDK Sample Agent - Node.js](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/vercel-ai-sdk-sample-agent---nodejs/) | 2026-11-13 |
| [W365 Computer Use Sample](https://learn.microsoft.com/en-us/samples/microsoft/agent365-samples/w365-computer-use-sample/) | 2026-11-14 |

## Agent 365: identity, data access, agents with their own identity

| Page | Updated |
|---|---|
| [Exchange admin center in Exchange Online](https://learn.microsoft.com/en-us/Exchange/permissions-exo/agent-365-exchange-policies) | 2026-07-08 |
| [Manage Teams policies for Microsoft Agent 365 agents](https://learn.microsoft.com/en-us/MicrosoftTeams/manage-policies-for-agents) | 2025-11-14 |
| [Get started with Copilot in SharePoint](https://learn.microsoft.com/en-us/SharePoint/copilot-in-sharepoint-get-started) | 2026-09-25 |
| [Protect agent identities with Microsoft Entra](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/capabilities-entra) | 2026-05-12 |
| [Microsoft Agent 365 integration with SharePoint Online and OneDrive](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sharepoint-integration) | 2025-11-10 |
| [Discover, create, and onboard agents with their own identity (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/onboard) | 2026-11-30 |
| [Understand how content is shared with agents in Microsoft 365](https://learn.microsoft.com/en-us/microsoft-agent-365/share) | 2026-04-28 |
| [Use and collaborate with agents with their own identity in Agent 365 (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/use) | 2026-11-30 |
| [Unified agent and app management](https://learn.microsoft.com/en-us/microsoftteams/uam-tac-mac) | 2026-04-14 |
| [What is SharePoint Advanced Management?](https://learn.microsoft.com/en-us/sharepoint/advanced-management) | 2026-10-28 |
| [Data access governance reports for SharePoint and OneDrive sites](https://learn.microsoft.com/en-us/sharepoint/data-access-governance-reports) | 2026-07-09 |
| [What is SharePoint Embedded?](https://learn.microsoft.com/en-us/sharepoint/dev/embedded/overview) | 2026-07-13 |
| [Monitor agent access to SharePoint and OneDrive](https://learn.microsoft.com/en-us/sharepoint/insights-on-agent-access) | 2026-05-13 |
| [Insights report on agents in SharePoint](https://learn.microsoft.com/en-us/sharepoint/insights-on-sharepoint-agents) | 2026-05-13 |
| [Restrict SharePoint site access with Microsoft 365 groups and Microsoft Entra security groups](https://learn.microsoft.com/en-us/sharepoint/restricted-access-control) | 2026-07-30 |

## Agent 365: platform, registry, agent map, lifecycle, settings, compliance

| Page | Updated |
|---|---|
| [Supplementary terms of service for enterprise apps and agents](https://learn.microsoft.com/en-us/legal/microsoft-365/supplemental-terms) | 2026-03-23 |
| [Microsoft IQ](https://learn.microsoft.com/en-us/legal/work-iq-apis/terms-of-use) | n/a |
| [Microsoft Copilot Agents usage report](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-365-copilot-agents-new) | 2026-07-28 |
| [Microsoft 365 Copilot Connectors usage report](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-365-copilot-connectors-usage) | 2026-06-25 |
| [Microsoft Copilot Credits report](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-365-copilot-credits) | 2026-04-03 |
| [Microsoft Copilot readiness report](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-365-copilot-readiness) | 2026-04-03 |
| [Microsoft Copilot Search usage report](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-365-copilot-search-usage) | 2026-04-03 |
| [Microsoft Copilot usage report](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-365-copilot-usage) | 2026-07-14 |
| [Microsoft Copilot Chat usage report](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-copilot-usage) | 2026-07-10 |
| [About administrator roles in the Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/about-admin-roles) | 2026-10-07 |
| [AI adoption category in Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/ai-adoption-score) | 2026-05-20 |
| [Use Agent Map in the Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map) | 2026-10-15 |
| [Microsoft Copilot Managed Runtime overview for admins](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/) | 2026-12-02 |
| [Set up Microsoft Copilot Managed Runtime for Lovable](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/configure-lovable) | 2026-11-17 |
| [FAQ about Microsoft Copilot Managed Runtime](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/faq-about-apps) | 2026-11-17 |
| [Manage licensing and Copilot Credits for apps on Copilot Managed Runtime](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/licensing-credits) | 2026-11-17 |
| [Copilot Managed Runtime licensing FAQ](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/licensing-faq) | 2026-11-17 |
| [Manage the lifecycle of personal environments](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/apps/personal-environments-lifecycle-copilot-managed-runtime) | 2026-11-17 |
| [Get started with the Microsoft Frontier Program](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier) | 2026-11-16 |
| [Manage Copilot for legal](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/manage-copilot-for-legal) | 2026-10-13 |
| [Track new and changed features in the Microsoft 365 Message center](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/message-center?view=o365-worldwide&preserve-view=true) | 2026-10-02 |
| [Deploy and manage Office Add-ins through the integrated apps portal](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/office-addins) | 2026-08-20 |
| [Use the Microsoft Copilot Roadmap](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/roadmap) | 2026-08-25 |
| [SaaS linked apps](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/saas-linked-apps) | 2026-11-23 |
| [Integrate Microsoft 365 with ServiceNow Virtual Agent](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/servicenow-virtual-agent-integration) | 2025-04-28 |
| [Apps for Microsoft 365 that work across application hosts](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/teams-apps-work-on-outlook-and-m365) | 2025-08-26 |
| [Teams apps that only work on Teams](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/teams-apps-work-only-on-teams) | 2025-08-26 |
| [Get started with the integrated apps portal](https://learn.microsoft.com/en-us/microsoft-365/admin/manage/test-and-deploy-microsoft-365-apps) | 2025-08-26 |
| [Manage multiple tenants in the Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-365/admin/multi-tenant/manage) | 2026-11-03 |
| [Secure Microsoft Copilot for small businesses](https://learn.microsoft.com/en-us/microsoft-365/admin/security-and-compliance/m365b-copilot-security) | 2025-08-14 |
| [Microsoft Agent 365 documentation](https://learn.microsoft.com/en-us/microsoft-agent-365/) | 2026-11-06 |
| [Agent 365 administration overview](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/administer-ai-estate) | 2026-11-16 |
| [Onboard a single agent with the Agent 365 CLI](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-onboarding-cli) | 2026-09-22 |
| [Agent management in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview) | 2026-10-20 |
| [Governance and lifecycle actions for agents available in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions) | 2026-09-23 |
| [Understand agent details in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-details) | 2026-10-20 |
| [Manage agents across multiple tenants in the Microsoft 365 admin center (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-multi-tenant) | 2026-11-09 |
| [Manage agent registry in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview) | 2026-11-06 |
| [Manage agent requests in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-requests) | 2026-09-02 |
| [Agent management roles and permissions in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms) | 2026-05-08 |
| [Agent settings in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings) | 2026-09-03 |
| [Agent 365 bulk onboarding with PowerShell](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/bulk-agent-365-onboarding) | 2026-09-24 |
| [Understand use case classification in Microsoft Cowork and Agent 365 (Frontier)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/business-use-case-for-agents) | 2026-11-16 |
| [Create agentic user instances on behalf of managers](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/create-agentic-user-instances) | 2026-09-23 |
| [Data handling, data residency, and compliance in Agent 365 observability](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance) | 2026-10-20 |
| [Data handling and data residency for Agent 365 observability for Azure agents](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance-azure-agents) | 2026-10-07 |
| [Microsoft Agent 365 and Exchange Online integration](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/exchange-online-integration) | 2025-11-11 |
| [Graph API for agent registry and agent details](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/graph-api) | 2026-02-24 |
| [Manage agent instances in Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-agent-instances) | 2025-11-21 |
| [Manage connected agents in the Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-connected-agents) | 2026-09-17 |
| [Manage agents in the Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-copilot-agents-integrated-apps) | 2026-07-09 |
| [Policy templates](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template) | 2026-07-08 |
| [Responsible AI FAQ for Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/responsible-ai-faq) | 2026-05-01 |
| [Agent activity sync to Azure Monitor overview (preview)](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor) | 2026-11-17 |
| [Understand the total agent count in Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count) | 2026-11-18 |
| [Agent registry integration for Copilot Studio](https://learn.microsoft.com/en-us/microsoft-agent-365/builder/agent-registry) | 2026-04-28 |
| [Agent identity integration for Copilot Studio](https://learn.microsoft.com/en-us/microsoft-agent-365/builder/identity) | 2026-05-19 |
| [Observability integration for Copilot Studio](https://learn.microsoft.com/en-us/microsoft-agent-365/builder/observability) | 2026-10-01 |
| [Build agents with Copilot Studio and Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/builder/overview) | 2026-04-06 |
| [Connect existing agents to Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/connect-existing-agents) | 2026-10-01 |
| [Preview Microsoft Agent 365 features through the Frontier program](https://learn.microsoft.com/en-us/microsoft-agent-365/frontier) | 2026-11-30 |
| [Get started with Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/get-started) | 2026-05-01 |
| [Microsoft Agent 365 guidance documentation](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/) | 2026-10-08 |
| [How can an organization govern an agent regardless of who built it?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/agent-365-sdk) | 2026-10-22 |
| [Who is responsible for an agent's actions?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/agent-accountability) | 2026-10-22 |
| [How does an agent get approved for use?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/agent-approval) | 2026-10-22 |
| [Does an agent act as itself, or on a person's behalf?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/agent-authority) | 2026-10-22 |
| [Can an enterprise govern many agents with one decision?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/agent-blueprint) | 2026-10-22 |
| [What makes an agent governable?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/agent-identity) | 2026-10-22 |
| [Does an agent need to appear in the org chart?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/agentic-users) | 2026-10-22 |
| [How does Agent 365 connect agents from non-Microsoft platforms?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/connected-platforms) | 2026-10-22 |
| [Can an agent see more than the person it works for?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/data-reach) | 2026-10-22 |
| [How does Microsoft Defender support Agent 365?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/defender-agent-365) | 2026-07-30 |
| [How do enterprises know which agents are risky?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/detect-risky-agents) | 2026-09-25 |
| [How does Microsoft Entra support Agent 365?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/entra-agent-365) | 2026-07-30 |
| [How do we start governing agents without slowing innovation?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/govern-agents-support-innovation) | 2026-10-01 |
| [Why do local agents need their own governance?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/govern-local-agents) | 2026-09-25 |
| [Why does Shadow AI governance matter for the enterprise?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/govern-shadow-ai) | 2026-08-18 |
| [How do enterprises control what agents can do?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/govern-tools) | 2026-08-18 |
| [How does Microsoft Intune support Agent 365?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/intune-agent-365) | 2026-07-30 |
| [How does Microsoft Purview support Agent 365?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/purview-agent-365) | 2026-07-30 |
| [How can you enforce agent policies at scale?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/scale-governance) | 2026-09-25 |
| [Why is securing AI agents a new kind of problem?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/secure-agents) | 2026-08-18 |
| [Why does an enterprise need Agent 365?](https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/why-agent-365-for-enterprise) | 2026-07-30 |
| [Observe agent activity in Teams](https://learn.microsoft.com/en-us/microsoft-agent-365/observe) | 2026-10-01 |
| [View agent activity in Microsoft Copilot](https://learn.microsoft.com/en-us/microsoft-agent-365/observe-agents-microsoft-365-copilot) | 2026-10-01 |
| [Overview of Microsoft Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/overview) | 2026-11-11 |
| [Ecosystem partner agents available in Agent 365](https://learn.microsoft.com/en-us/microsoft-agent-365/third-party-agents) | 2026-10-01 |
| [Microsoft Purview service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description) | 2026-11-18 |
| [Microsoft Agent 365](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365) | 2026-11-18 |
| [Microsoft Copilot](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-copilot) | 2026-08-05 |
| [Microsoft 365 Resources for Agents](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents) | 2026-11-25 |
| [Microsoft 365 and Office 365 platform service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/office-365-platform-service-description) | 2026-09-29 |

## Microsoft Entra: Agent ID, Conditional Access, ID Protection, ID Governance, Global Secure Access

| Page | Updated |
|---|---|
| [Microsoft Entra Agent ID documentation](https://learn.microsoft.com/en-us/entra/agent-id/) | 2026-06-19 |
| [Access packages for Agent identities](https://learn.microsoft.com/en-us/entra/agent-id/agent-access-packages) | 2026-05-01 |
| [OAuth 2.0 authorization code grant](https://learn.microsoft.com/en-us/entra/agent-id/agent-authorization-code-oauth-flow) | 2026-11-05 |
| [Agent autonomous app OAuth flow - App-only protocol](https://learn.microsoft.com/en-us/entra/agent-id/agent-autonomous-app-oauth-flow) | 2026-11-03 |
| [Agent identity blueprints in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint) | 2026-11-06 |
| [AI-guided setup for Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/agent-id-ai-guided-setup) | 2026-11-05 |
| [How are agent identities created?](https://learn.microsoft.com/en-us/entra/agent-id/agent-id-creation-channels) | 2026-11-05 |
| [View and filter agent identities in your tenant](https://learn.microsoft.com/en-us/entra/agent-id/agent-lists) | 2026-05-01 |
| [Choose an authentication protocol for an agent](https://learn.microsoft.com/en-us/entra/agent-id/agent-oauth-protocols) | 2026-11-03 |
| [Agent OAuth flows: On behalf of flow](https://learn.microsoft.com/en-us/entra/agent-id/agent-on-behalf-of-oauth-flow) | 2026-11-03 |
| [Administrative relationships in Microsoft Entra Agent ID (Owners, sponsors, and managers)](https://learn.microsoft.com/en-us/entra/agent-id/agent-owners-sponsors-managers) | 2026-04-16 |
| [Agent Registry convergence with Microsoft Agent 365](https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence) | 2026-04-05 |
| [Agent identities, service principals, and applications](https://learn.microsoft.com/en-us/entra/agent-id/agent-service-principals) | 2026-11-03 |
| [Token claims reference for agents](https://learn.microsoft.com/en-us/entra/agent-id/agent-token-claims) | 2026-11-06 |
| [Tokens in Microsoft agent identity platform](https://learn.microsoft.com/en-us/entra/agent-id/agent-tokens) | 2026-11-06 |
| [Use an agent's user account with Microsoft 365](https://learn.microsoft.com/en-us/entra/agent-id/agent-user-oauth-flow) | 2026-11-05 |
| [The agent's user account in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/agent-users) | 2026-11-06 |
| [Authenticate users to an ASP.NET Core agent API](https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-authenticate-users) | 2026-11-06 |
| [Call an Azure service as a user with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-call-azure-api-as-user) | 2026-11-05 |
| [Call a custom API as a user with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-call-custom-api-as-user) | 2026-11-06 |
| [Call Microsoft Graph as a user with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-call-graph-as-user) | 2026-11-05 |
| [Authenticate users and route requests to agents in a fleet with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-fleet-authenticate-users) | 2026-11-05 |
| [Call APIs as an agent in a fleet with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-fleet-call-apis-as-agent) | 2026-11-05 |
| [Call APIs as an agent's user account in a fleet with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-fleet-call-apis-as-agent-user) | 2026-11-05 |
| [Call APIs as a user in a fleet with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-fleet-call-apis-as-user) | 2026-11-05 |
| [Provision agent identities for a fleet with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-fleet-provision-agent-identities) | 2026-11-05 |
| [Sign in users from a local agent (preview)](https://learn.microsoft.com/en-us/entra/agent-id/authenticate-local-agent) | 2026-11-05 |
| [Call APIs as a user from a local agent (preview)](https://learn.microsoft.com/en-us/entra/agent-id/authenticate-local-agent-call-apis) | 2026-11-05 |
| [Single-instance agent authentication overview (preview)](https://learn.microsoft.com/en-us/entra/agent-id/authenticate-single-instance-agent) | 2026-11-06 |
| [Authentication with Microsoft Entra ID Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/authentication-with-auth-sdk-sidecar) | 2026-11-05 |
| [Authorization in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/authorization-agent-id) | 2026-11-05 |
| [Call a custom API as an agent with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/autonomous-agent-authentication-authorization-flow) | 2026-11-06 |
| [Best practices for Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/best-practices-agent-id) | 2026-11-06 |
| [Call Azure services from your agent using .NET Azure SDK](https://learn.microsoft.com/en-us/entra/agent-id/call-api-azure-services) | 2026-11-05 |
| [Call a custom API as an agent with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/call-api-custom) | 2026-11-06 |
| [Call Microsoft Graph as an agent with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/call-api-microsoft-graph) | 2026-11-05 |
| [Choose an integration path for an agent](https://learn.microsoft.com/en-us/entra/agent-id/choose-agent-integration-path) | 2026-11-06 |
| [Client ID Metadata Documents in Microsoft Entra ID (preview)](https://learn.microsoft.com/en-us/entra/agent-id/client-id-metadata-documents) | 2026-10-30 |
| [Microsoft Entra Agent ID design patterns](https://learn.microsoft.com/en-us/entra/agent-id/concept-agent-id-design-patterns) | 2026-04-03 |
| [Agent identity deletion](https://learn.microsoft.com/en-us/entra/agent-id/concept-agent-identity-deletion) | 2026-11-06 |
| [Inheritable permissions and required resource access in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/concept-inheritable-permissions) | 2026-04-30 |
| [Configure a client to use a Client ID Metadata Document (preview)](https://learn.microsoft.com/en-us/entra/agent-id/configure-client-id-metadata-document) | 2026-11-05 |
| [Configure inheritable permissions for agent identity blueprints](https://learn.microsoft.com/en-us/entra/agent-id/configure-inheritable-permissions-blueprints) | 2026-11-06 |
| [Choose an integration path for an agent](https://learn.microsoft.com/en-us/entra/agent-id/configure-third-party-agents) | 2026-11-06 |
| [Control access to agents with app roles](https://learn.microsoft.com/en-us/entra/agent-id/control-user-access-agents) | 2026-11-06 |
| [Create an agent identity blueprint](https://learn.microsoft.com/en-us/entra/agent-id/create-blueprint) | 2026-11-06 |
| [Create agent identities in agent identity platform](https://learn.microsoft.com/en-us/entra/agent-id/create-delete-agent-identities) | 2026-11-06 |
| [Create and delete an agent's user account](https://learn.microsoft.com/en-us/entra/agent-id/create-delete-agent-user-account) | 2026-10-29 |
| [Create an identity for your agent with Microsoft Graph (preview)](https://learn.microsoft.com/en-us/entra/agent-id/create-single-instance-agent) | 2026-11-06 |
| [Disable agent identities in your tenant](https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities) | 2026-11-05 |
| [Microsoft agent identity platform error codes](https://learn.microsoft.com/en-us/entra/agent-id/error-codes) | 2026-11-16 |
| [Frequently asked questions about Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/faq) | 2026-11-13 |
| [Govern agent access to data in Azure Database for PostgreSQL flexible server](https://learn.microsoft.com/en-us/entra/agent-id/govern-agent-access-azure-postgresql) | 2026-10-28 |
| [Grant delegated permissions to an agent identity](https://learn.microsoft.com/en-us/entra/agent-id/grant-agent-access-microsoft-365) | 2026-11-06 |
| [Grant Microsoft Graph application permissions to an agent identity](https://learn.microsoft.com/en-us/entra/agent-id/grant-application-permissions-agent-identity) | 2026-11-05 |
| [Plan your agent identity architecture](https://learn.microsoft.com/en-us/entra/agent-id/how-to-plan-agent-identity-architecture) | 2026-11-06 |
| [Secure a web API with Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/agent-id/how-to-validate-agent-tokens-downstream-api) | 2026-11-05 |
| [How to delete and restore agent identity objects](https://learn.microsoft.com/en-us/entra/agent-id/howto-delete-agent-identity) | 2026-11-06 |
| [Agent identity blueprints in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/identity-platform/agent-blueprint) | 2026-11-06 |
| [Agent Registry convergence with Microsoft Agent 365](https://learn.microsoft.com/en-us/entra/agent-id/identity-platform/agent-registry-convergence) | 2026-04-05 |
| [What is the Microsoft agent identity platform](https://learn.microsoft.com/en-us/entra/agent-id/identity-platform/what-is-agent-id-platform) | 2026-11-05 |
| [Access packages for Agent identities](https://learn.microsoft.com/en-us/entra/agent-id/identity-professional/agent-access-packages) | 2026-05-01 |
| [Configure inheritable permissions for agent identity blueprints](https://learn.microsoft.com/en-us/entra/agent-id/identity-professional/configure-inheritable-permissions-blueprints) | 2026-11-06 |
| [What is Microsoft Entra Agent ID?](https://learn.microsoft.com/en-us/entra/agent-id/identity-professional/microsoft-entra-agent-identities-for-ai-agents) | 2026-04-14 |
| [Use an AWS workload identity with Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/integrate-aws-agent) | 2026-11-05 |
| [Secure an Amazon Bedrock agent with Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/integrate-aws-bedrock-agent) | 2026-11-06 |
| [Use Microsoft Entra Agent ID with Copilot Studio](https://learn.microsoft.com/en-us/entra/agent-id/integrate-copilot-studio-agent) | 2026-10-28 |
| [Use a Google Cloud workload identity with Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/integrate-google-cloud-agent) | 2026-11-05 |
| [Use Microsoft Entra Agent ID with Microsoft Foundry](https://learn.microsoft.com/en-us/entra/agent-id/integrate-microsoft-foundry-agent) | 2026-10-28 |
| [Secure an n8n agent with Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/integrate-n8n-agent) | 2026-11-05 |
| [Call a custom API as a user with ASP.NET Core](https://learn.microsoft.com/en-us/entra/agent-id/interactive-agent-authentication-authorization-flow) | 2026-11-06 |
| [Microsoft Entra Agent ID key concepts](https://learn.microsoft.com/en-us/entra/agent-id/key-concepts) | 2026-11-06 |
| [View and manage agent identity blueprints in your tenant](https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-blueprint) | 2026-04-27 |
| [Manage agent identities in your organization](https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin) | 2026-11-06 |
| [Manage Agents in end user experience](https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-end-user) | 2026-11-06 |
| [Manage CIMD clients in Microsoft Entra ID (preview)](https://learn.microsoft.com/en-us/entra/agent-id/manage-client-id-metadata-document-clients) | 2026-10-30 |
| [Add and manage owners and sponsors for agent identities and blueprints](https://learn.microsoft.com/en-us/entra/agent-id/manage-owners-sponsors-agents) | 2026-11-05 |
| [Configure the Microsoft Entra ID Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/microsoft-entra-sdk-for-agent-identities) | 2026-11-06 |
| [Recreate Copilot Studio agents in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/migrate-copilot-studio-agents-to-agent-id) | 2026-11-05 |
| [Migrate custom app registrations to Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/migrate-custom-app-registrations-to-agent-id) | 2026-11-06 |
| [Plan an agent fleet on a shared runtime](https://learn.microsoft.com/en-us/entra/agent-id/plan-agent-fleet) | 2026-11-05 |
| [Secure a Model Context Protocol server with Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/agent-id/secure-mcp-server-with-entra-id) | 2026-11-05 |
| [Microsoft Entra security for AI overview](https://learn.microsoft.com/en-us/entra/agent-id/security-for-ai-overview) | 2026-11-05 |
| [Set up an agent identity blueprint for a fleet](https://learn.microsoft.com/en-us/entra/agent-id/set-up-blueprint-agent-fleet) | 2026-11-05 |
| [Authenticate users with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-authenticate-users) | 2026-11-06 |
| [Call Azure services as an agent with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-call-azure-api-as-agent) | 2026-11-06 |
| [Call Azure services as a user with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-call-azure-api-as-user) | 2026-11-06 |
| [Call a custom API as an agent with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-call-custom-api-as-agent) | 2026-11-06 |
| [Call a custom API as a user with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-call-custom-api-as-user) | 2026-11-06 |
| [Call Microsoft Graph as an agent with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-call-graph-as-agent) | 2026-11-06 |
| [Call Microsoft Graph as a user with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-call-graph-as-user) | 2026-11-06 |
| [Access Microsoft 365 as an agent's user account with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-call-microsoft-365-as-agent-user) | 2026-11-05 |
| [Control user access to agents with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-control-user-access-agents) | 2026-11-06 |
| [Authenticate users and route requests to agents in a fleet with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-authenticate-users) | 2026-11-05 |
| [Call APIs as an agent in a fleet with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-call-apis-as-agent) | 2026-11-05 |
| [Call APIs as an agent's user account in a fleet with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-call-apis-as-agent-user) | 2026-11-04 |
| [Call APIs as a user in a fleet with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-call-apis-as-user) | 2026-11-05 |
| [Provision agent identities for a fleet with the Auth SDK sidecar](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-provision-agent-identities) | 2026-11-05 |
| [Run the Auth SDK sidecar for local development](https://learn.microsoft.com/en-us/entra/agent-id/sidecar-local-development) | 2026-11-06 |
| [Microsoft Entra Agent ID logs](https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents) | 2026-11-06 |
| [Microsoft Entra Agent ID sign-in process](https://learn.microsoft.com/en-us/entra/agent-id/sign-in-process) | 2026-11-06 |
| [Understand agent SSO, provisioning, and authorization](https://learn.microsoft.com/en-us/entra/agent-id/understand-agent-sso-provisioning-authorization) | 2026-11-13 |
| [What are agent identities](https://learn.microsoft.com/en-us/entra/agent-id/what-are-agent-identities) | 2026-11-05 |
| [What is the Microsoft agent identity platform](https://learn.microsoft.com/en-us/entra/agent-id/what-is-agent-id-platform) | 2026-11-05 |
| [What is Microsoft Entra Agent ID?](https://learn.microsoft.com/en-us/entra/agent-id/what-is-microsoft-entra-agent-id) | 2026-04-14 |
| [What's new in Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id) | 2026-10-23 |
| [What are custom security attributes in Microsoft Entra ID?](https://learn.microsoft.com/en-us/entra/fundamentals/custom-security-attributes-overview) | 2024-10-28 |
| [What is Microsoft Entra?](https://learn.microsoft.com/en-us/entra/fundamentals/what-is-entra) | 2026-06-18 |
| [AI agent discovery in Global Secure Access (preview)](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery) | 2026-11-22 |
| [Generative AI Insights in Global Secure Access (preview)](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-generative-ai-insights) | 2026-06-04 |
| [Learn about Secure Web And AI Gateway for Microsoft Copilot Studio agents](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-secure-web-ai-gateway-agents) | 2025-11-03 |
| [Shadow AI discovery in Global Secure Access](https://learn.microsoft.com/en-us/entra/global-secure-access/concept-shadow-ai-discovery) | 2026-06-04 |
| [Protect enterprise generative AI applications with prompt injection protection](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-ai-prompt-injection-protection) | 2026-08-28 |
| [Protect enterprise generative AI applications with prompt injection protection](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-ai-prompt-shield) | 2026-08-28 |
| [Configure Global Secure Access MCP firewall to secure MCP traffic (preview)](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall) | 2026-08-06 |
| [Configure Secure Web and AI Gateway for Microsoft Copilot Studio agents](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-secure-web-ai-gateway-agents) | 2025-11-03 |
| [View Generative AI Insights logs in Global Secure Access (preview)](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-view-generative-ai-insights-logs) | 2026-06-04 |
| [How to view MCP traffic logs in Global Secure Access (Preview)](https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-view-model-context-protocol-logging) | 2026-03-31 |
| [Troubleshoot prompt injection protection](https://learn.microsoft.com/en-us/entra/global-secure-access/troubleshoot-prompt-injection-protection) | 2026-11-06 |
| [Tutorial: Enable Internet Access traffic forwarding](https://learn.microsoft.com/en-us/entra/global-secure-access/tutorial-internet-access-enable-traffic-forwarding) | 2026-03-07 |
| [Governing Agent identities and access](https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview) | 2026-11-16 |
| [Agent identity sponsor tasks in Lifecycle Workflows](https://learn.microsoft.com/en-us/entra/id-governance/agent-sponsor-tasks) | 2025-10-25 |
| [Create an access package in entitlement management](https://learn.microsoft.com/en-us/entra/id-governance/entitlement-management-access-package-create) | 2024-08-25 |
| [Automate identity lifecycle management with Microsoft Entra ID Governance](https://learn.microsoft.com/en-us/entra/id-governance/scenarios/automate-identity-lifecycle) | 2026-11-03 |
| [Set up a governance relationship](https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/how-to-set-up-governance-relationship) | 2026-11-30 |
| [What is Microsoft Entra Tenant Governance?](https://learn.microsoft.com/en-us/entra/id-governance/tenant-governance/overview) | 2026-11-11 |
| [Tutorial: Mitigate permission risk of agents in Snowflake with Microsoft Entra dynamic permissions](https://learn.microsoft.com/en-us/entra/id-governance/tutorial-dynamic-permissions-prevent-excessive-permissions) | 2026-11-16 |
| [ID Protection for agents](https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents) | 2026-06-17 |
| [Identity Risk Management Agent (Preview)](https://learn.microsoft.com/en-us/entra/id-protection/identity-risk-management-agent-get-started) | 2025-12-01 |
| [Review agent findings](https://learn.microsoft.com/en-us/entra/id-protection/identity-risk-management-agent-risky-user-report) | 2025-11-08 |
| [Identity Risk Management Agent (Preview) settings](https://learn.microsoft.com/en-us/entra/id-protection/identity-risk-management-agent-settings) | 2025-10-20 |
| [Register an application in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity-platform/quickstart-register-app) | 2026-05-14 |
| [Microsoft identity platform and OAuth 2.0 authorization code flow](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-auth-code-flow) | 2026-01-09 |
| [Microsoft identity platform and the OAuth 2.0 client credentials flow](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-client-creds-grant-flow) | 2026-01-30 |
| [Microsoft identity platform and OAuth 2.0 On-Behalf-Of flow](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-on-behalf-of-flow) | 2025-01-04 |
| [Conditional Access for agents](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id) | 2026-07-31 |
| [Conditional Access for agents](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id?tabs=custom-security-attributes) | 2026-07-31 |
| [Microsoft Entra Conditional Access Optimization Agent](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-optimization) | 2026-06-23 |
| [Chat with the Conditional Access Optimization Agent](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-optimization-chat) | 2026-05-22 |
| [View logs and metrics for the Conditional Access Optimization Agent](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-optimization-logs-metrics) | 2026-03-16 |
| [Conditional Access Optimization Agent phased rollout](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-optimization-phased-rollout) | 2026-05-22 |
| [Review and apply suggestions from the Conditional Access Optimization Agent](https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-optimization-review-suggestions) | 2026-06-30 |
| [Target agent identities in Microsoft Entra Conditional Access policies](https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities) | 2026-07-31 |
| [What is Conditional Access?](https://learn.microsoft.com/en-us/entra/identity/conditional-access/overview) | 2026-04-27 |
| [Secure agents that act as users with Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-agent-user) | 2026-07-31 |
| [Secure autonomous agents with Conditional Access](https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents) | 2026-07-31 |
| [Grant tenant-wide admin consent to an application](https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/grant-admin-consent) | 2025-03-25 |
| [What is managed identities for Azure resources?](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview) | 2025-08-19 |
| [Delegate app registration permissions in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/delegate-app-roles) | 2026-10-12 |
| [Least privileged roles by task in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/delegate-by-task) | 2026-06-17 |
| [oAuth2PermissionGrant resource type](https://learn.microsoft.com/en-us/graph/api/resources/oauth2permissiongrant) | 2024-07-22 |
| [Overview of Microsoft Graph permissions](https://learn.microsoft.com/en-us/graph/permissions-overview) | 2025-12-26 |

## Microsoft Defender: XDR, Endpoint, Cloud Apps, Cloud, advanced hunting

| Page | Updated |
|---|---|
| [Configure agentless code scanning (Preview)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/agentless-code-scanning) | 2026-07-03 |
| [Malware scanning](https://learn.microsoft.com/en-us/azure/defender-for-cloud/agentless-malware-scanning) | 2025-02-19 |
| [Vulnerability management for containers](https://learn.microsoft.com/en-us/azure/defender-for-cloud/agentless-vulnerability-assessment-azure) | 2026-06-17 |
| [Configure vulnerability assessment for Docker Hub](https://learn.microsoft.com/en-us/azure/defender-for-cloud/agentless-vulnerability-assessment-docker-hub) | 2026-07-03 |
| [Configure vulnerability assessment for JFrog Artifactory](https://learn.microsoft.com/en-us/azure/defender-for-cloud/agentless-vulnerability-assessment-jfrog-artifactory) | 2026-07-03 |
| [AI model security (Preview)](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-model-security) | 2026-04-14 |
| [Enable threat protection for AI services](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-onboarding) | 2026-07-29 |
| [Overview - AI security posture management](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-security-posture) | 2026-05-18 |
| [AI threat protection in Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/ai-threat-protection) | 2026-05-19 |
| [Alerts for AI services](https://learn.microsoft.com/en-us/azure/defender-for-cloud/alerts-ai-workloads) | 2026-07-06 |
| [Azure Monitor Agent (AMA) in Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/auto-deploy-azure-monitoring-agent) | 2026-07-03 |
| [Agentless container posture in Defender CSPM](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-agentless-containers) | 2026-05-18 |
| [Agentless machine scanning](https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-agentless-data-collection) | 2026-04-19 |
| [Microsoft Security Copilot in Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/copilot-security-in-defender-for-cloud) | 2025-09-25 |
| [Data and AI security dashboard](https://learn.microsoft.com/en-us/azure/defender-for-cloud/data-aware-security-dashboard-overview) | 2025-05-01 |
| [Delegate recommendations with Microsoft Security Copilot](https://learn.microsoft.com/en-us/azure/defender-for-cloud/delegate-with-copilot) | 2026-07-03 |
| [Enable agentless machine scanning](https://learn.microsoft.com/en-us/azure/defender-for-cloud/enable-agentless-scanning-vms) | 2026-08-24 |
| [Secure your AI applications from code to runtime](https://learn.microsoft.com/en-us/azure/defender-for-cloud/episode-fifty) | 2025-10-05 |
| [Agentless malware detection](https://learn.microsoft.com/en-us/azure/defender-for-cloud/episode-forty-four) | 2025-10-05 |
| [Microsoft Security Copilot integration with Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/episode-forty-nine) | 2025-10-05 |
| [Agentless secrets scanning for virtual machines](https://learn.microsoft.com/en-us/azure/defender-for-cloud/episode-forty-two) | 2025-11-13 |
| [Agentless code scanning](https://learn.microsoft.com/en-us/azure/defender-for-cloud/episode-sixty-three) | 2025-07-22 |
| [Agentless container posture management](https://learn.microsoft.com/en-us/azure/defender-for-cloud/episode-thirty-three) | 2025-10-05 |
| [Exclude machines from agentless scanning](https://learn.microsoft.com/en-us/azure/defender-for-cloud/exclude-machines-agentless-scanning) | 2026-06-02 |
| [Explore risks to pre-deployment generative AI artifacts](https://learn.microsoft.com/en-us/azure/defender-for-cloud/explore-ai-risk) | 2026-07-03 |
| [Common questions about Copilot in Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/azure/defender-for-cloud/faq-copilot) | 2025-05-18 |
| [Prepare for retirement of the Log Analytics agent](https://learn.microsoft.com/en-us/azure/defender-for-cloud/faq-data-collection-agents) | 2026-07-03 |
| [Gain application and end-user context for AI alerts](https://learn.microsoft.com/en-us/azure/defender-for-cloud/gain-end-user-context-ai) | 2026-07-03 |
| [Onboard agentless containers for CSPM](https://learn.microsoft.com/en-us/azure/defender-for-cloud/how-to-enable-agentless-containers) | 2026-07-03 |
| [Discover generative AI workloads](https://learn.microsoft.com/en-us/azure/defender-for-cloud/identify-ai-workload-model) | 2026-07-03 |
| [Identify SQL Servers protected by Microsoft Monitoring Agent](https://learn.microsoft.com/en-us/azure/defender-for-cloud/identify-sql-servers-protected-by-monitor-agent) | 2026-11-25 |
| [Migrate from the Microsoft Monitoring Agent or the Azure Monitor Agent](https://learn.microsoft.com/en-us/azure/defender-for-cloud/migrate-file-integrity-monitoring) | 2026-07-03 |
| [Understand data collection in Defender for Servers](https://learn.microsoft.com/en-us/azure/defender-for-cloud/plan-defender-for-servers-agents) | 2025-02-19 |
| [AI security recommendations](https://learn.microsoft.com/en-us/azure/defender-for-cloud/recommendations-reference-ai) | 2025-05-18 |
| [Remediate code with Microsoft Security Copilot](https://learn.microsoft.com/en-us/azure/defender-for-cloud/remediate-code-with-copilot) | 2026-07-03 |
| [Remediate recommendations with Microsoft Security Copilot](https://learn.microsoft.com/en-us/azure/defender-for-cloud/remediate-with-copilot) | 2026-07-03 |
| [Resolve agentless scan error](https://learn.microsoft.com/en-us/azure/defender-for-cloud/resolve-disk-scanning-error) | 2026-07-03 |
| [Summarize recommendations with Microsoft Security Copilot](https://learn.microsoft.com/en-us/azure/defender-for-cloud/summarize-with-copilot) | 2026-07-03 |
| [Test agentless malware scanning alerts](https://learn.microsoft.com/en-us/azure/defender-for-cloud/test-agentless-malware-scanning) | 2026-07-03 |
| [Attest your apps](https://learn.microsoft.com/en-us/defender-cloud-apps/attest-your-app) | 2025-06-30 |
| [Enrich cloud discovery data with Microsoft Entra usernames](https://learn.microsoft.com/en-us/defender-cloud-apps/cloud-discovery-aad-enrichment) | 2026-07-03 |
| [Cloud discovery data anonymization](https://learn.microsoft.com/en-us/defender-cloud-apps/cloud-discovery-anonymizer) | 2026-07-03 |
| [Add custom apps to cloud discovery](https://learn.microsoft.com/en-us/defender-cloud-apps/cloud-discovery-custom-apps) | 2026-07-03 |
| [Create cloud discovery policies](https://learn.microsoft.com/en-us/defender-cloud-apps/cloud-discovery-policies) | 2026-07-03 |
| [Integrate Defender for Cloud Apps with Corrata](https://learn.microsoft.com/en-us/defender-cloud-apps/corrata-integration) | 2026-07-03 |
| [Create snapshot cloud discovery reports](https://learn.microsoft.com/en-us/defender-cloud-apps/create-snapshot-cloud-discovery-reports) | 2026-07-03 |
| [Use a custom log parser](https://learn.microsoft.com/en-us/defender-cloud-apps/custom-log-parser) | 2023-12-20 |
| [Configure automatic log upload for Defender for Cloud Apps continuous reports](https://learn.microsoft.com/en-us/defender-cloud-apps/discovery-docker) | 2026-07-03 |
| [Configure automatic log upload using on-premises Docker on Linux](https://learn.microsoft.com/en-us/defender-cloud-apps/discovery-docker-ubuntu) | 2026-07-03 |
| [Configure automatic log upload using Docker in Azure](https://learn.microsoft.com/en-us/defender-cloud-apps/discovery-docker-ubuntu-azure) | 2026-07-03 |
| [Configure automatic log upload using on-premises Docker on Windows](https://learn.microsoft.com/en-us/defender-cloud-apps/discovery-docker-windows) | 2026-07-03 |
| [Configure automatic log upload using Docker on Azure Kubernetes Service (AKS)](https://learn.microsoft.com/en-us/defender-cloud-apps/discovery-kubernetes) | 2024-06-02 |
| [Configure automatic log upload using Podman](https://learn.microsoft.com/en-us/defender-cloud-apps/discovery-linux-podman) | 2026-07-03 |
| [Integrate Defender for Cloud Apps with iboss](https://learn.microsoft.com/en-us/defender-cloud-apps/iboss-integration) | 2026-07-03 |
| [Advanced log collector management](https://learn.microsoft.com/en-us/defender-cloud-apps/log-collector-advanced-management) | 2026-07-03 |
| [Integrate Microsoft Defender for Endpoint with Microsoft Defender for Cloud Apps](https://learn.microsoft.com/en-us/defender-cloud-apps/mde-integration) | 2026-07-03 |
| [Integrate Defender for Cloud Apps with Menlo Security](https://learn.microsoft.com/en-us/defender-cloud-apps/menlo-integration) | 2023-01-29 |
| [Migrate from Defender for Cloud Apps SIEM agent to supported APIs](https://learn.microsoft.com/en-us/defender-cloud-apps/migrate-to-supported-api-solutions) | 2025-05-19 |
| [Integrate Defender for Cloud Apps with Open Systems](https://learn.microsoft.com/en-us/defender-cloud-apps/open-systems-integration) | 2026-07-03 |
| [Create cloud discovery policies in Defender for Cloud Apps](https://learn.microsoft.com/en-us/defender-cloud-apps/policies-cloud-discovery) | 2026-07-03 |
| [How Defender for Cloud Apps helps protect your Microsoft 365 environment](https://learn.microsoft.com/en-us/defender-cloud-apps/protect-office-365) | 2026-07-03 |
| [Find your cloud app and calculate risk scores](https://learn.microsoft.com/en-us/defender-cloud-apps/risk-score) | 2026-07-03 |
| [Cloud app discovery overview](https://learn.microsoft.com/en-us/defender-cloud-apps/set-up-cloud-discovery) | 2023-12-20 |
| [Submit an App Catalog update request](https://learn.microsoft.com/en-us/defender-cloud-apps/submit-app-catalog-update-request) | 2026-07-03 |
| [Troubleshooting App Connector errors](https://learn.microsoft.com/en-us/defender-cloud-apps/troubleshooting-api-connectors-errors) | 2023-01-29 |
| [Troubleshooting cloud discovery errors](https://learn.microsoft.com/en-us/defender-cloud-apps/troubleshooting-cloud-discovery) | 2025-02-19 |
| [Tutorial: Discover and manage shadow IT](https://learn.microsoft.com/en-us/defender-cloud-apps/tutorial-shadow-it) | 2023-01-29 |
| [View discovered apps with the Cloud discovery dashboard](https://learn.microsoft.com/en-us/defender-cloud-apps/working-with-cloud-discovery-data) | 2026-07-03 |
| [Integrate Defender for Cloud Apps with Zscaler](https://learn.microsoft.com/en-us/defender-cloud-apps/zscaler-integration) | 2026-07-03 |
| [AI agent runtime protection with Microsoft Defender for Endpoint (Preview)](https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-runtime-protection-overview) | 2026-11-20 |
| [Microsoft Defender for Endpoint AI agent support matrix](https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix) | 2026-11-12 |
| [Migrate servers to Microsoft Defender for Endpoint by using Configuration Manager](https://learn.microsoft.com/en-us/defender-endpoint/application-deployment-via-mecm) | 2026-08-13 |
| [Set up AI agent runtime protection with Microsoft Defender for Endpoint (Preview)](https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection) | 2026-11-20 |
| [AI agent runtime protection demonstration](https://learn.microsoft.com/en-us/defender-endpoint/defender-endpoint-demonstration-ai-agent-runtime-protection) | 2026-09-18 |
| [Discover local AI agents with Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents) | 2026-11-02 |
| [Investigate agent health issues](https://learn.microsoft.com/en-us/defender-endpoint/health-status) | 2024-11-04 |
| [Local AI agent discovery with Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/local-agent-discovery-overview) | 2026-11-02 |
| [Troubleshoot agent health issues](https://learn.microsoft.com/en-us/defender-endpoint/mac-health-status) | 2025-06-06 |
| [Updating MMA on Windows devices for Microsoft Defender for Endpoint](https://learn.microsoft.com/en-us/defender-endpoint/update-agent-mma-windows) | 2026-07-02 |
| [AgentsInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table) | 2026-06-03 |
| [AlertEvidence](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-alertevidence-table) | 2026-08-07 |
| [AlertInfo](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-alertinfo-table) | 2026-08-07 |
| [BehaviorEntities (Preview)](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorentities-table) | 2026-01-12 |
| [BehaviorInfo (Preview)](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table) | 2026-01-12 |
| [CloudAppEvents](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table) | 2025-05-15 |
| [Proactively hunt for threats with advanced hunting in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview) | 2026-11-09 |
| [Microsoft Security Copilot in advanced hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-security-copilot) | 2026-07-02 |
| [Microsoft Security Copilot advanced hunting query assistant](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-security-copilot-query-assistant) | 2026-07-02 |
| [Microsoft Security Copilot Threat Hunting Assistant in advanced hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-security-copilot-threat-hunting-assistant) | 2026-07-02 |
| [Application card: Microsoft Copilot in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/application-card-copilot-defender) | 2026-04-12 |
| [Summarize device information with Microsoft Copilot in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/copilot-in-defender-device-summary) | 2025-04-25 |
| [File analysis with Microsoft Copilot in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/copilot-in-defender-file-analysis) | 2025-04-25 |
| [Data security and retention in Microsoft Defender XDR](https://learn.microsoft.com/en-us/defender-xdr/data-privacy) | 2026-10-15 |
| [Defend against threats to get ready for AI](https://learn.microsoft.com/en-us/defender-xdr/defend-against-threats-to-get-ready-for-ai) | 2026-10-26 |
| [Create and edit workbooks with Copilot for ISOC in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/defender-copilot-workbooks) | 2026-09-02 |
| [Microsoft Security Copilot Dynamic Threat Detection Agent](https://learn.microsoft.com/en-us/defender-xdr/dynamic-threat-detection-agent) | 2025-12-22 |
| [Incidents and alerts in the Microsoft Defender portal](https://learn.microsoft.com/en-us/defender-xdr/incidents-overview) | 2026-11-26 |
| [Microsoft Security Copilot Phishing Triage Agent in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/phishing-triage-agent) | 2026-07-02 |
| [Application card: Microsoft Copilot in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/responsible-ai-copilot-defender) | 2026-04-12 |
| [Microsoft Security Copilot Security Alert Triage Agent in Microsoft Defender (Preview)](https://learn.microsoft.com/en-us/defender-xdr/security-alert-triage-agent) | 2026-11-18 |
| [Microsoft Security Copilot Security Analyst Agent overview](https://learn.microsoft.com/en-us/defender-xdr/security-analyst-agent) | 2026-07-02 |
| [Deploy AI agents in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-copilot-agents-defender) | 2026-11-12 |
| [Use Microsoft Security Copilot for threat intelligence](https://learn.microsoft.com/en-us/defender-xdr/security-copilot-and-defender-threat-intelligence) | 2026-07-30 |
| [Summarize identity information with Microsoft Copilot in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-copilot-defender-identity-summary) | 2024-10-14 |
| [Microsoft Security Copilot and Chat in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-copilot-in-microsoft-365-defender) | 2026-07-17 |
| [Microsoft Security Copilot and Chat in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-copilot-in-microsoft-365-defender?tabs=defender-chat) | 2026-07-17 |
| [Create an incident report with Microsoft Copilot in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-copilot-m365d-create-incident-report) | 2026-07-02 |
| [Triage and investigate incidents with guided responses from Microsoft Copilot in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-copilot-m365d-guided-response) | 2024-11-18 |
| [Summarize an incident with Microsoft Copilot in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-copilot-m365d-incident-summary) | 2026-06-15 |
| [Script analysis with Microsoft Copilot in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-copilot-m365d-script-analysis) | 2026-07-02 |
| [Detect and investigate threats to AI agents using Microsoft Defender (Preview)](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection) | 2026-08-07 |
| [Discover AI agents and assess security posture using Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory) | 2026-11-03 |
| [Protect AI agents in real time using Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection) | 2026-07-01 |
| [AI agent posture risk in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment) | 2026-10-26 |
| [Protect AI assets from emerging threats and vulnerabilities using Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/defender-security-for-ai) | 2026-11-16 |
| [Enable security for AI agents using Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai) | 2026-10-30 |
| [Data handling and privacy in Microsoft Defender as part of Agent 365](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/privacy-defender-agent-365) | 2026-05-03 |
| [Protect AI agents from trusted-identity attacks (preview)](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/protect-ai-agents-from-trusted-identity-attacks) | 2026-11-16 |
| [Transition Microsoft Copilot Studio and Microsoft Foundry agent security capabilities to Microsoft Agent 365](https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365) | 2026-06-02 |
| [Microsoft Security Copilot Threat Intelligence Briefing Agent in Microsoft Defender](https://learn.microsoft.com/en-us/defender-xdr/threat-intel-briefing-agent-defender) | 2026-07-02 |
| [Microsoft Defender for US Government](https://learn.microsoft.com/en-us/defender-xdr/usgov) | 2021-12-07 |

## Sentinel, Security Copilot, Azure Monitor, security architecture guidance

| Page | Updated |
|---|---|
| [Add and modify OpenTelemetry for .NET, Java, Node.js, and Python applications](https://learn.microsoft.com/en-us/azure/azure-monitor/app/opentelemetry-add-modify) | 2026-09-11 |
| [Configure OpenTelemetry in Application Insights](https://learn.microsoft.com/en-us/azure/azure-monitor/app/opentelemetry-configuration) | 2026-09-11 |
| [Introduction to Application Insights - OpenTelemetry observability](https://learn.microsoft.com/en-us/azure/azure-monitor/app/opentelemetry-overview) | 2025-11-14 |
| [Use OpenTelemetry with Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/containers/collect-use-observability-data) | 2026-11-09 |
| [Audit log for Microsoft Sentinel data lake and graph in Microsoft Purview portal](https://learn.microsoft.com/en-us/azure/sentinel/datalake/auditing-lake-activities) | 2026-07-01 |
| [Custom Graph overview (preview)](https://learn.microsoft.com/en-us/azure/sentinel/datalake/custom-graphs-overview) | 2026-08-07 |
| [What is Microsoft Sentinel graph?](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-graph-overview) | 2026-08-07 |
| [What is Microsoft Sentinel data lake?](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-overview) | 2025-08-11 |
| [Create AI agents with agent creation collection](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-agent-creation-tool) | 2026-07-01 |
| [Application card: Microsoft Sentinel MCP server](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-application-card) | 2026-05-07 |
| [Understand Microsoft Sentinel MCP server pricing, limits, and availability](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-billing) | 2026-05-04 |
| [Use the Microsoft Sentinel MCP connector in ChatGPT or Claude (preview)](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-chatgpt-claude-connector) | 2026-07-01 |
| [Create and use custom Microsoft Sentinel MCP tools (preview)](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-create-custom-tool) | 2025-11-24 |
| [Explore Microsoft Sentinel data lake with data exploration collection](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-data-exploration-tool) | 2026-07-01 |
| [Get started with Microsoft Sentinel MCP server](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-get-started) | 2026-05-07 |
| [Build logic apps with Microsoft Sentinel MCP tools (preview)](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-logic-apps) | 2026-07-01 |
| [What is Microsoft Sentinel’s support for Model Context Protocol (MCP)?](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-overview) | 2026-05-07 |
| [Tool collection in Microsoft Sentinel MCP server](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-tools-overview) | 2026-05-04 |
| [Prioritize incidents and hunt for threats with triage collection](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-triage-tool) | 2026-06-18 |
| [Use Microsoft Sentinel MCP tools in Microsoft Foundry (preview)](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-use-tool-azure-ai-foundry) | 2026-07-01 |
| [Add Microsoft Sentinel MCP tools to AI agents in Microsoft Copilot Studio (preview)](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-use-tool-copilot-studio) | 2026-07-01 |
| [Use Microsoft Sentinel MCP tools in Microsoft Security Copilot](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-use-tool-security-copilot) | 2026-07-01 |
| [Use an MCP tool in Visual Studio Code](https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-use-tool-visual-studio-code) | 2026-07-01 |
| [Microsoft Sentinel MCP tool collection best practices and troubleshooting](https://learn.microsoft.com/en-us/azure/sentinel/datalake/troubleshoot-sentinel-mcp) | 2026-07-01 |
| [Trigger Security Copilot agents from Azure Logic Apps](https://learn.microsoft.com/en-us/copilot/security/connector-logicapp-agent-trigger) | 2026-04-10 |
| [Discover agents in Microsoft Security Copilot](https://learn.microsoft.com/en-us/copilot/security/discover-agents) | 2026-03-18 |
| [Security Copilot Logic Apps Connector error codes](https://learn.microsoft.com/en-us/copilot/security/logic-apps-error-codes) | 2025-08-25 |
| [Microsoft Security Store in Microsoft Security Copilot](https://learn.microsoft.com/en-us/copilot/security/security-store-integration) | 2025-09-30 |
| [Configure authentication for agents (preview)](https://learn.microsoft.com/en-us/power-platform/admin/security/configure-authentication-controls-for-agents) | 2026-06-11 |
| [Configure channel publishing and connected agent access (preview)](https://learn.microsoft.com/en-us/power-platform/admin/security/configure-channel-connected-agent-publishing) | 2026-11-30 |
| [Control sharing agents with embedded maker credentials (preview)](https://learn.microsoft.com/en-us/power-platform/admin/security/control-sharing-agents-with-embedded-maker-credentials) | 2026-11-04 |
| [Data storage and governance in Power Platform](https://learn.microsoft.com/en-us/power-platform/admin/security/data-storage) | 2026-10-01 |
| [Configure Global Secure Access, the Secure Web, and AI Gateway for agents](https://learn.microsoft.com/en-us/power-platform/admin/security/secure-web-ai-gateway-agents) | 2026-04-04 |
| [SecOps implementation patterns](https://learn.microsoft.com/en-us/security/saf/disciplines/security-operations/implementation-patterns) | 2026-11-04 |
| [AI security in the Security Adoption Framework](https://learn.microsoft.com/en-us/security/saf/foundations/ai-security-governance) | 2026-11-08 |
| [Security Foundations for SAF](https://learn.microsoft.com/en-us/security/saf/foundations/overview) | 2026-11-04 |
| [Plan cryptographic agility and post-quantum readiness](https://learn.microsoft.com/en-us/security/saf/foundations/post-quantum-cryptography-readiness) | 2026-11-04 |
| [Defend with agents using SAF](https://learn.microsoft.com/en-us/security/saf/scenarios/ai-security/agent-assisted-defense) | 2026-11-08 |
| [Secure your agentic insider with SAF](https://learn.microsoft.com/en-us/security/saf/scenarios/ai-security/ai-agent-security) | 2026-11-08 |
| [Security for the AI era](https://learn.microsoft.com/en-us/security/saf/scenarios/ai-security/overview) | 2026-11-17 |
| [Secure your foundations](https://learn.microsoft.com/en-us/security/saf/scenarios/ai-security/security-foundations) | 2026-11-17 |
| [Secure AI with Zero Trust](https://learn.microsoft.com/en-us/security/saf/technologies/ai/overview) | 2026-11-04 |
| [Discover, protect, and govern AI apps and data](https://learn.microsoft.com/en-us/security/security-for-ai/) | 2025-03-24 |
| [Secure AI agents at scale using Microsoft Agent 365](https://learn.microsoft.com/en-us/security/security-for-ai/agent-365-security) | 2026-11-10 |
| [Discover AI apps and data](https://learn.microsoft.com/en-us/security/security-for-ai/discover) | 2025-04-01 |
| [Govern AI apps and data for regulatory compliance](https://learn.microsoft.com/en-us/security/security-for-ai/govern) | 2025-04-02 |
| [Build a strong security posture for AI](https://learn.microsoft.com/en-us/security/security-for-ai/posture) | 2026-11-10 |
| [Prepare for AI security](https://learn.microsoft.com/en-us/security/security-for-ai/prepare) | 2025-04-01 |
| [Protect your organization’s use of AI apps and data](https://learn.microsoft.com/en-us/security/security-for-ai/protect) | 2025-04-02 |
| [Assess your organization's AI risk with Microsoft Security Dashboard for AI](https://learn.microsoft.com/en-us/security/security-for-ai/security-dashboard-for-ai) | 2026-04-28 |
| [Transparency documentation for Microsoft AI security products](https://learn.microsoft.com/en-us/security/security-for-ai/transparency-application-cards-security) | 2026-06-17 |
| [What's new in Microsoft AI security](https://learn.microsoft.com/en-us/security/security-for-ai/whats-new) | 2026-04-28 |
| [Establish an Access and Identities discipline](https://learn.microsoft.com/en-us/security/zero-trust/security-adoption-discipline-identity-access) | 2026-11-04 |
| [Zero Trust as a security foundation](https://learn.microsoft.com/en-us/security/zero-trust/zero-trust-overview) | 2026-11-04 |

## Microsoft Purview: DSPM for AI, DLP, labels, audit, IRM, eDiscovery, retention

| Page | Updated |
|---|---|
| [Microsoft compliance offerings](https://learn.microsoft.com/en-us/compliance/regulatory/offering-home) | 2023-10-06 |
| [Use Microsoft Purview to manage data security & compliance for Microsoft Agent 365](https://learn.microsoft.com/en-us/purview/ai-agent-365) | 2026-05-01 |
| [Use Microsoft Purview to manage data security & compliance for AI agents](https://learn.microsoft.com/en-us/purview/ai-agents) | 2026-05-27 |
| [Use Microsoft Purview to manage data security & compliance for Microsoft Foundry](https://learn.microsoft.com/en-us/purview/ai-azure-foundry) | 2026-05-01 |
| [Use Microsoft Purview to manage data security & compliance for ChatGPT Enterprise](https://learn.microsoft.com/en-us/purview/ai-chatgpt-enterprise) | 2026-05-01 |
| [Use Microsoft Purview to manage data security & compliance for Anthropic Claude (Enterprise)](https://learn.microsoft.com/en-us/purview/ai-claude-enterprise) | 2026-08-04 |
| [Use Microsoft Purview to manage data security & compliance for Microsoft 365 Copilot Cowork](https://learn.microsoft.com/en-us/purview/ai-copilot-cowork) | 2026-11-09 |
| [Use Microsoft Purview to manage data security & compliance for Copilot in Fabric](https://learn.microsoft.com/en-us/purview/ai-copilot-fabric) | 2026-05-01 |
| [Use Microsoft Purview to manage data security & compliance for Microsoft Copilot Studio](https://learn.microsoft.com/en-us/purview/ai-copilot-studio) | 2026-05-01 |
| [Use Microsoft Purview to manage data security & compliance for Entra-registered AI apps](https://learn.microsoft.com/en-us/purview/ai-entra-registered) | 2026-05-01 |
| [Use Microsoft Purview to manage data security & compliance for Microsoft 365 Copilot & Microsoft 365 Copilot Chat](https://learn.microsoft.com/en-us/purview/ai-m365-copilot) | 2026-05-01 |
| [Considerations to manage Microsoft 365 Copilot and Channel Agent in Teams for security and compliance](https://learn.microsoft.com/en-us/purview/ai-m365-copilot-considerations) | 2026-06-30 |
| [Microsoft Purview data security and compliance protections for generative AI apps](https://learn.microsoft.com/en-us/purview/ai-microsoft-purview) | 2026-05-27 |
| [Considerations for DSPM for AI to manage data security and compliance protections for AI interactions - (classic)](https://learn.microsoft.com/en-us/purview/ai-microsoft-purview-considerations) | 2026-05-01 |
| [Permissions for Data Security Posture Management for AI - (classic)](https://learn.microsoft.com/en-us/purview/ai-microsoft-purview-permissions) | 2026-04-01 |
| [List of AI sites supported by Microsoft Purview Data Security Posture Management (DSPM) and DSPM for AI (classic)](https://learn.microsoft.com/en-us/purview/ai-microsoft-purview-supported-sites) | 2025-12-15 |
| [Use Microsoft Purview to manage data security & compliance for other AI apps](https://learn.microsoft.com/en-us/purview/ai-other-apps) | 2026-05-01 |
| [Use Microsoft Purview to manage data security & compliance for Microsoft Security Copilot](https://learn.microsoft.com/en-us/purview/ai-security-copilot) | 2026-05-01 |
| [Use Microsoft Purview to manage data security & compliance for Channel Agent in Teams](https://learn.microsoft.com/en-us/purview/ai-teams-channel-agent) | 2026-05-01 |
| [Use Microsoft Purview to manage data security & compliance for Microsoft Facilitator](https://learn.microsoft.com/en-us/purview/ai-teams-facilitator) | 2026-05-01 |
| [Connect to and manage ChatGPT Enterprise AI interactions in Microsoft Purview (preview)](https://learn.microsoft.com/en-us/purview/archive-chatgpt-interactions) | 2026-10-13 |
| [Audit logs for Copilot and AI applications](https://learn.microsoft.com/en-us/purview/audit-copilot) | 2026-08-26 |
| [Turn auditing on or off](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable) | 2026-06-19 |
| [Search the audit log](https://learn.microsoft.com/en-us/purview/audit-search) | 2026-06-19 |
| [Learn about auditing solutions in Microsoft Purview](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) | 2026-05-18 |
| [Learn about Communication Compliance](https://learn.microsoft.com/en-us/purview/communication-compliance) | 2025-02-27 |
| [Configure a Communication Compliance policy to detect generative AI interactions](https://learn.microsoft.com/en-us/purview/communication-compliance-copilot) | 2026-06-22 |
| [Microsoft Purview Compliance Manager](https://learn.microsoft.com/en-us/purview/compliance-manager) | 2025-12-03 |
| [Build and manage assessments in Compliance Manager](https://learn.microsoft.com/en-us/purview/compliance-manager-assessments) | 2026-07-01 |
| [Security Copilot agents in Microsoft Purview overview](https://learn.microsoft.com/en-us/purview/copilot-in-purview-agents-overview) | 2026-03-23 |
| [Security Copilot in Microsoft Purview Overview](https://learn.microsoft.com/en-us/purview/copilot-in-purview-overview) | 2026-02-24 |
| [Get started with the Data Security Posture Agent](https://learn.microsoft.com/en-us/purview/copilot-in-purview-posture-agent-get-started) | 2026-06-23 |
| [Microsoft Security Copilot in Microsoft Purview prompts and promptbooks](https://learn.microsoft.com/en-us/purview/copilot-in-purview-promptbooks) | 2026-02-24 |
| [Get started with the Microsoft Purview Triage Agent in Data Loss Prevention](https://learn.microsoft.com/en-us/purview/copilot-in-purview-triage-dlp-agent-get-started) | 2026-06-25 |
| [Configure Microsoft Teams for the Data Security Triage Agent remediation messages](https://learn.microsoft.com/en-us/purview/copilot-in-purview-triage-dlp-agent-teams-config) | 2026-05-05 |
| [Get started with the Microsoft Purview Triage Agent in Insider Risk Management](https://learn.microsoft.com/en-us/purview/copilot-in-purview-triage-irm-agent-get-started) | 2026-06-26 |
| [Get started with activity explorer](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer) | 2026-07-22 |
| [Deploy Microsoft Purview data lifecycle and records management solutions](https://learn.microsoft.com/en-us/purview/data-governance-solution) | 2026-02-26 |
| [Learn about data lifecycle management](https://learn.microsoft.com/en-us/purview/data-lifecycle-management) | 2024-05-06 |
| [Learn about AI analysis in Data Security Investigations](https://learn.microsoft.com/en-us/purview/data-security-investigations-ai) | 2026-06-11 |
| [Use AI analysis in Data Security Investigations](https://learn.microsoft.com/en-us/purview/data-security-investigations-ai-analysis) | 2026-06-11 |
| [Application card: Microsoft Purview Data Security Investigations](https://learn.microsoft.com/en-us/purview/data-security-investigations-application-card) | 2026-06-17 |
| [Get started with the Data Security Posture agent (preview) in Data Security Investigations](https://learn.microsoft.com/en-us/purview/data-security-investigations-posture-agent) | 2026-03-23 |
| [Privacy FAQ for Data Security Investigations](https://learn.microsoft.com/en-us/purview/data-security-investigations-privacy-faq) | 2025-08-19 |
| [Learn about Data Security Posture Management - (classic)](https://learn.microsoft.com/en-us/purview/data-security-posture-management) | 2025-12-15 |
| [Application card: Microsoft Purview Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-application-card) | 2026-04-16 |
| [Considerations for Microsoft Purview Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-considerations) | 2026-05-01 |
| [Use Microsoft Security Copilot with Data Security Posture Management - (classic)](https://learn.microsoft.com/en-us/purview/data-security-posture-management-copilot) | 2025-12-15 |
| [Get started with Data Security Posture Management - (classic)](https://learn.microsoft.com/en-us/purview/data-security-posture-management-get-started) | 2025-12-15 |
| [Learn about Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about) | 2026-05-01 |
| [Permissions for Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-permissions) | 2026-06-15 |
| [Take action with Data Security Posture Management recommendations - (classic)](https://learn.microsoft.com/en-us/purview/data-security-posture-management-recommendations) | 2025-12-15 |
| [Use Data Security Posture Management analytics trends and reports - (classic)](https://learn.microsoft.com/en-us/purview/data-security-posture-management-reports) | 2025-12-15 |
| [Setup tasks for Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-setup) | 2026-05-01 |
| [Default sensitivity labels and policies to protect your data](https://learn.microsoft.com/en-us/purview/default-sensitivity-labels-policies) | 2026-05-01 |
| [Onboard Windows devices into Microsoft 365 overview](https://learn.microsoft.com/en-us/purview/device-onboarding-overview) | 2026-06-26 |
| [Use Network Data Security to help prevent sharing sensitive information with unmanaged AI](https://learn.microsoft.com/en-us/purview/dlp-create-policy-ai-network-data-security) | 2026-11-23 |
| [Help prevent sharing via Microsoft Edge for Business to unmanaged AI apps from managed devices](https://learn.microsoft.com/en-us/purview/dlp-create-policy-block-to-ai-via-edge) | 2026-06-26 |
| [Learn about data loss prevention](https://learn.microsoft.com/en-us/purview/dlp-learn-about-dlp) | 2026-06-26 |
| [Learn about the default data loss prevention policy for Microsoft 365 Copilot location](https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-default-policy) | 2026-03-11 |
| [Learn about using Microsoft Purview Data Loss Prevention to protect interactions with Microsoft 365 Copilot, Copilot Chat, and Cowork](https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about) | 2026-11-09 |
| [Learn about Data Security Posture Management for AI - (classic)](https://learn.microsoft.com/en-us/purview/dspm-for-ai) | 2025-12-15 |
| [Considerations for DSPM for AI to manage data security and compliance protections for AI interactions - (classic)](https://learn.microsoft.com/en-us/purview/dspm-for-ai-considerations) | 2026-05-01 |
| [Find familiar tasks that you did in DSPM for AI or in DSPM](https://learn.microsoft.com/en-us/purview/dspm-task-mapping) | 2026-05-01 |
| [Learn about eDiscovery](https://learn.microsoft.com/en-us/purview/edisc) | 2026-06-29 |
| [Manage review sets in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-review-set-manage) | 2026-04-02 |
| [Search for and delete AI application data in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) | 2026-06-19 |
| [Create a search for a case in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-query) | 2026-09-19 |
| [Search for and delete Copilot data](https://learn.microsoft.com/en-us/purview/ediscovery-search-and-delete-copilot-data) | 2024-10-31 |
| [Restrict access to content by using sensitivity labels to apply encryption](https://learn.microsoft.com/en-us/purview/encryption-sensitivity-labels) | 2026-04-15 |
| [Learn about Endpoint data loss prevention](https://learn.microsoft.com/en-us/purview/endpoint-dlp-learn-about) | 2026-08-05 |
| [Get started with sensitivity labels](https://learn.microsoft.com/en-us/purview/get-started-with-sensitivity-labels) | 2026-04-16 |
| [Learn about Information Barriers](https://learn.microsoft.com/en-us/purview/information-barriers) | 2026-03-30 |
| [Learn about Insider Risk Management](https://learn.microsoft.com/en-us/purview/insider-risk-management) | 2026-06-26 |
| [Monitoring agents in Insider Risk Management](https://learn.microsoft.com/en-us/purview/insider-risk-management-monitoring-agents) | 2026-08-04 |
| [Learn about Insider Risk Management policy templates](https://learn.microsoft.com/en-us/purview/insider-risk-management-policy-templates) | 2025-07-18 |
| [Protect sensitive data to get ready for AI](https://learn.microsoft.com/en-us/purview/protect-sensitive-data-to-get-ready-for-ai) | 2026-10-23 |
| [Learn about Microsoft Purview](https://learn.microsoft.com/en-us/purview/purview) | 2026-05-15 |
| [Learn about the Microsoft Purview portal](https://learn.microsoft.com/en-us/purview/purview-portal) | 2026-08-05 |
| [Microsoft Purview posture reports overview](https://learn.microsoft.com/en-us/purview/purview-reports) | 2026-05-20 |
| [Learn about retention policies and retention labels](https://learn.microsoft.com/en-us/purview/retention) | 2026-07-22 |
| [Learn about retention for Copilot & AI apps](https://learn.microsoft.com/en-us/purview/retention-policies-copilot) | 2025-09-23 |
| [Learn about sensitivity labels](https://learn.microsoft.com/en-us/purview/sensitivity-labels) | 2026-10-29 |
| [Use sensitivity labels with Microsoft Loop](https://learn.microsoft.com/en-us/purview/sensitivity-labels-loop) | 2026-03-31 |
| [Enable sensitivity labels for files in SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files) | 2026-12-01 |

## Intune, Windows 365 for Agents, devices

| Page | Updated |
|---|---|
| [Microsoft Intune Management Agent for macOS](https://learn.microsoft.com/en-us/intune/app-management/deployment/management-agent-macos) | 2024-07-12 |
| [Microsoft Copilot in Intune](https://learn.microsoft.com/en-us/intune/copilot/) | 2026-11-16 |
| [Security Copilot agents in Intune overview](https://learn.microsoft.com/en-us/intune/copilot/agents/) | 2026-11-16 |
| [Use the Vulnerability Remediation Agent](https://learn.microsoft.com/en-us/intune/copilot/agents/manage-vulnerability-remediation-agent) | 2026-05-28 |
| [Vulnerability Remediation Agent in Microsoft Intune](https://learn.microsoft.com/en-us/intune/copilot/agents/vulnerability-remediation-agent) | 2026-05-28 |
| [Explore Intune data with natural language and take action](https://learn.microsoft.com/en-us/intune/copilot/explorer) | 2025-11-11 |
| [Microsoft Copilot in Intune FAQ](https://learn.microsoft.com/en-us/intune/copilot/faq) | 2026-05-26 |
| [Security Copilot in Microsoft Intune](https://learn.microsoft.com/en-us/intune/copilot/security-copilot) | 2025-09-17 |
| [Use Microsoft Copilot in Intune to troubleshoot devices](https://learn.microsoft.com/en-us/intune/copilot/troubleshoot-devices) | 2026-05-26 |
| [Assign policies in Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-configuration/assign-device-profile) | 2026-06-10 |
| [Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings) | 2026-05-29 |
| [Windows 365 for Agents security baseline settings reference for Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-windows-365-agents-settings) | 2026-08-13 |
| [Software update agent error codes and descriptions in Microsoft Intune](https://learn.microsoft.com/en-us/intune/device-updates/windows/ref-agent-error-codes) | 2026-01-14 |
| [What is Microsoft Intune?](https://learn.microsoft.com/en-us/intune/fundamentals/what-is-intune) | 2026-05-06 |
| [Manage AI on Android with Intune - A Guide for IT Admins](https://learn.microsoft.com/en-us/intune/solutions/ai/manage-ai-android) | 2025-11-11 |
| [Apple Intelligence](https://learn.microsoft.com/en-us/intune/solutions/education/tutorial-school-deployment/ref-ai-restrictions-settings-ipados) | 2024-10-16 |
| [Windows 365 for Agents documentation](https://learn.microsoft.com/en-us/windows-365/agents/) | 2026-05-01 |
| [Agent authentication model](https://learn.microsoft.com/en-us/windows-365/agents/agent-authentication-model) | 2026-05-01 |
| [Agent session lifecycle](https://learn.microsoft.com/en-us/windows-365/agents/agent-session-lifecycle) | 2026-05-01 |
| [Architecture overview](https://learn.microsoft.com/en-us/windows-365/agents/architecture-overview) | 2026-05-01 |
| [Attended vs. unattended execution for computer-using agents](https://learn.microsoft.com/en-us/windows-365/agents/attended-unattended) | 2026-06-02 |
| [Set up billing for Windows 365 for Agents](https://learn.microsoft.com/en-us/windows-365/agents/billing-w365a) | 2026-07-31 |
| [Cloud PC agent pools](https://learn.microsoft.com/en-us/windows-365/agents/cloud-pc-agent-pools) | 2026-05-19 |
| [Create a provisioning policy (agents)](https://learn.microsoft.com/en-us/windows-365/agents/create-provisioning-policy-agents) | 2026-11-10 |
| [Data governance with Microsoft Purview](https://learn.microsoft.com/en-us/windows-365/agents/data-governance-purview) | 2026-06-02 |
| [Delete a provisioning policy (agents)](https://learn.microsoft.com/en-us/windows-365/agents/delete-provisioning-policy-agents) | 2026-05-01 |
| [Device grouping and preparation for Cloud PC agent pools](https://learn.microsoft.com/en-us/windows-365/agents/device-grouping-preparation) | 2026-08-18 |
| [Manage and monitor Cloud PCs for Agents in Microsoft Intune](https://learn.microsoft.com/en-us/windows-365/agents/device-management-cloud-pcs-agents) | 2026-07-23 |
| [Edit a provisioning policy (agents)](https://learn.microsoft.com/en-us/windows-365/agents/edit-provisioning-policy-agents) | 2026-05-19 |
| [Governance and auditability](https://learn.microsoft.com/en-us/windows-365/agents/governance-auditability) | 2026-06-02 |
| [Identity security overview](https://learn.microsoft.com/en-us/windows-365/agents/identity-security) | 2026-05-01 |
| [In development for Windows 365 for Agents](https://learn.microsoft.com/en-us/windows-365/agents/in-development) | 2026-11-19 |
| [What is Windows 365 for Agents?](https://learn.microsoft.com/en-us/windows-365/agents/introduction-windows-365-for-agents) | 2026-07-23 |
| [W365 for Agents API overview](https://learn.microsoft.com/en-us/windows-365/agents/mcp-tool-overview) | 2026-05-01 |
| [Network security with Global Secure Access (GSA)](https://learn.microsoft.com/en-us/windows-365/agents/network-security-globalsecureaccess) | 2026-06-22 |
| [On-premises resource access for agent users with Microsoft Entra Kerberos (Preview)](https://learn.microsoft.com/en-us/windows-365/agents/onpremise-access-agents) | 2026-10-28 |
| [Pricing for Windows 365 for Agents](https://learn.microsoft.com/en-us/windows-365/agents/pricing-paygo-always-available) | 2026-05-01 |
| [Security overview](https://learn.microsoft.com/en-us/windows-365/agents/security-overview) | 2026-06-02 |
| [Threat protection with Microsoft Defender](https://learn.microsoft.com/en-us/windows-365/agents/threat-protection-defender) | 2026-06-02 |
| [Windows 365 for Agents in Agent 365](https://learn.microsoft.com/en-us/windows-365/agents/w365a-availability-a365) | 2026-05-01 |
| [What's new in Windows 365 for Agents](https://learn.microsoft.com/en-us/windows-365/agents/whats-new) | 2026-11-17 |
| [When to use Windows 365 for computer-using agents (CUA) vs. robotic process automation (RPA)](https://learn.microsoft.com/en-us/windows-365/agents/when-to-use-w365a) | 2026-05-06 |
| [Windows 365 for Agents Security Baseline](https://learn.microsoft.com/en-us/windows-365/agents/windows365foragentssecuritybaseline) | 2026-08-20 |

## Microsoft Foundry: agent service, identity, guardrails, control plane, observability

| Page | Updated |
|---|---|
| [Create and deploy an Azure OpenAI in Microsoft Foundry Models resource (classic)](https://learn.microsoft.com/en-us/azure/ai-services/openai/how-to/create-resource) | 2025-11-26 |
| [Computer Use in Azure OpenAI (classic)](https://learn.microsoft.com/en-us/azure/foundry-classic/openai/how-to/computer-use) | 2026-03-09 |
| [Microsoft Agent 365 integration with Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration) | 2026-08-26 |
| [Agent endpoint authorization in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-endpoint-authorization) | 2026-11-18 |
| [Agent identity concepts in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-identity) | 2026-10-28 |
| [Agent2Agent (A2A) authentication](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-to-agent-authentication) | 2026-10-04 |
| [Deep dive into Foundry Agent Service networking](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agents-networking-deep-dive) | 2026-11-24 |
| [Autopilot lifecycle in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/autopilot-lifecycle) | 2026-08-25 |
| [What is an autopilot in Microsoft Foundry?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/autopilot-overview) | 2026-08-25 |
| [Microsoft Entra consent for delegated access in Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/entra-delegated-access-consent) | 2026-10-06 |
| [What are hosted agents?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents) | 2026-11-16 |
| [Identity and access overview for Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/identity-access-overview) | 2026-10-06 |
| [Networking options for Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/networking-options) | 2026-10-28 |
| [User delegation for tools in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation) | 2026-10-05 |
| [What is Foundry IQ?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq) | 2026-11-04 |
| [Memory in Microsoft Foundry Agent Service (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-memory) | 2026-06-02 |
| [Add a human-in-the-loop approval step](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/add-human-in-the-loop) | 2026-10-14 |
| [Quickstart: Build your first autopilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/agent-365) | 2026-08-26 |
| [Bring your own model to Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/ai-gateway) | 2026-11-06 |
| [Configure Agent 365 data collection for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection) | 2026-09-29 |
| [Configure agent endpoint authorization in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-endpoint-authorization) | 2026-12-01 |
| [Configure user delegation for tools in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation) | 2026-10-05 |
| [Deploy a hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/deploy-hosted-agent) | 2026-11-04 |
| [Deploy a hosted agent with a private Azure Container Registry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/deploy-hosted-agent-private-azure-container-registry) | 2026-07-21 |
| [Set up private inbound connectivity](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-tutorial-private-inbound) | 2026-06-26 |
| [Set up private outbound connectivity](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-tutorial-private-outbound) | 2026-11-04 |
| [Tutorial: Deploy private agentic retrieval for Foundry IQ (Azure AI Search)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-tutorial-private-overview) | 2026-11-04 |
| [Validate end-to-end private agentic retrieval](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-tutorial-private-retrieval) | 2026-11-09 |
| [Govern Microsoft Foundry hosted agent egress with Azure Policy (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/govern-hosted-agent-egress-azure-policy) | 2026-12-01 |
| [Grant Agent 365 observability permissions](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/grant-agent-365-permissions) | 2026-06-23 |
| [Manage Grounding with Bing in Microsoft Foundry and Azure](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/manage-grounding-with-bing) | 2026-05-13 |
| [Set up authentication for Model Context Protocol (MCP) tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/mcp-authentication) | 2026-11-17 |
| [Connect agents to services that use a private certificate authority](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/private-certificate-authority) | 2026-11-18 |
| [Create a private skill catalog (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/private-skill-catalog) | 2026-09-14 |
| [Create a private tool catalog (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/private-tool-catalog) | 2026-08-19 |
| [Publish agents to Microsoft Copilot and Microsoft Teams in the Foundry portal](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot) | 2026-11-12 |
| [Publish agents to Microsoft Copilot and Microsoft Teams by using the REST API](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot-virtual-network) | 2026-11-12 |
| [Publish agents to Microsoft Copilot and Microsoft Teams in the Foundry portal](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/publish-copilot?tabs=portal) | 2026-11-12 |
| [Register external agents for observability and evaluation](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/register-external-agent) | 2026-11-11 |
| [Connect to an A2A agent endpoint from Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent) | 2026-10-28 |
| [What is Browser automation tool?](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/browser-automation) | 2026-10-29 |
| [Add managed MCP servers powered by connector namespaces (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors) | 2026-08-19 |
| [Govern MCP tools by using a gateway](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance) | 2026-11-06 |
| [Connect agents to Model Context Protocol servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol) | 2026-11-17 |
| [Monitor toolbox usage in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/monitor-toolbox) | 2026-11-03 |
| [Use skills in Foundry (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills) | 2026-11-20 |
| [How toolbox authentication works in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication) | 2026-08-19 |
| [Network isolation for a toolbox in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox-network-isolation) | 2026-08-03 |
| [Web grounding tools overview](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-overview) | 2026-10-31 |
| [Troubleshoot hosted agent virtual network connectivity](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/troubleshoot-hosted-agent-networking) | 2026-11-09 |
| [Troubleshoot publishing agents to Microsoft Copilot and Microsoft Teams](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/troubleshoot-publish-copilot) | 2026-11-18 |
| [Troubleshoot authorization errors for agents published to Microsoft Copilot and Teams](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/troubleshoot-publish-copilot-authorization) | 2026-09-29 |
| [Set up private networking for Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/virtual-networks) | 2026-11-17 |
| [Agents in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/overview) | 2026-10-26 |
| [Quickstart: Create a prompt agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent) | 2026-11-04 |
| [Elevated-role tasks in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/administrator-guide) | 2026-09-11 |
| [AI Red Teaming Agent](https://learn.microsoft.com/en-us/azure/foundry/concepts/ai-red-teaming-agent) | 2026-08-19 |
| [Microsoft Foundry architecture](https://learn.microsoft.com/en-us/azure/foundry/concepts/architecture) | 2026-08-21 |
| [Authentication and authorization in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/authentication-authorization-foundry) | 2026-08-05 |
| [Built-in evaluators reference](https://learn.microsoft.com/en-us/azure/foundry/concepts/built-in-evaluators) | 2026-09-09 |
| [Microsoft Foundry Notification Center](https://learn.microsoft.com/en-us/azure/foundry/concepts/concept-notification-center) | 2026-09-18 |
| [Customer-managed key encryption in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/customer-managed-keys) | 2026-11-05 |
| [Configure customer-managed keys for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/encryption-keys-portal) | 2026-08-24 |
| [Custom evaluators (preview)](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/custom-evaluators) | 2026-11-11 |
| [Rubric evaluators](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/rubric-evaluators) | 2026-11-10 |
| [Evaluation in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-overview) | 2026-10-14 |
| [Consolidated view for Foundry Tools in the Azure portal](https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-consolidated-view) | 2026-09-18 |
| [Role-based access control for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry) | 2026-11-18 |
| [Configure Azure AI Gateway in your Foundry resources](https://learn.microsoft.com/en-us/azure/foundry/configuration/enable-ai-api-management-gateway-portal) | 2026-11-09 |
| [Manage Microsoft Foundry agent availability as an administrator](https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin) | 2026-10-09 |
| [Govern tools in Microsoft Foundry (preview)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools) | 2026-11-17 |
| [Manage agents at scale in Microsoft Foundry Control Plane](https://learn.microsoft.com/en-us/azure/foundry/control-plane/how-to-manage-agents) | 2026-07-15 |
| [Monitor AI governance and compliance in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/control-plane/how-to-manage-compliance-security) | 2026-11-08 |
| [Migrate custom agents to external agents](https://learn.microsoft.com/en-us/azure/foundry/control-plane/migrate-custom-to-external-agent) | 2026-10-27 |
| [Monitor your agent fleet in Microsoft Foundry (preview)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/monitor-fleet) | 2026-11-18 |
| [Monitor agent and model operations in Microsoft Foundry (preview)](https://learn.microsoft.com/en-us/azure/foundry/control-plane/monitor-operations) | 2026-11-18 |
| [Monitor agent health and performance across your fleet](https://learn.microsoft.com/en-us/azure/foundry/control-plane/monitoring-across-fleet) | 2026-05-12 |
| [Foundry governance](https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview) | 2026-11-10 |
| [Register and manage custom agents](https://learn.microsoft.com/en-us/azure/foundry/control-plane/register-custom-agent) | 2026-10-28 |
| [Compare hosting options for Claude models in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison) | 2026-09-21 |
| [Configure keyless authentication with Microsoft Entra ID](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/configure-entra-id) | 2026-08-31 |
| [Monitor model deployments in Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/monitor-models) | 2026-09-08 |
| [Default Guardrail policies for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/guardrails/default-safety-policies) | 2026-10-08 |
| [Guardrails and controls overview in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview) | 2026-11-02 |
| [Configure guided guardrail set-up for an agent (preview)](https://learn.microsoft.com/en-us/azure/foundry/guardrails/guided-set-up) | 2026-05-21 |
| [How to configure guardrails and controls in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/guardrails/how-to-create-guardrails) | 2026-10-15 |
| [Intervention points](https://learn.microsoft.com/en-us/azure/foundry/guardrails/intervention-points) | 2026-03-02 |
| [Agentic Workflows: Task Adherence (preview)](https://learn.microsoft.com/en-us/azure/foundry/guardrails/task-adherence) | 2026-04-02 |
| [Integrate third-party guardrails](https://learn.microsoft.com/en-us/azure/foundry/guardrails/third-party-integrations) | 2026-03-16 |
| [Access on-premises resources from your Microsoft Foundry managed network](https://learn.microsoft.com/en-us/azure/foundry/how-to/access-on-premises-resources) | 2026-08-20 |
| [Add Microsoft Foundry to a network security perimeter](https://learn.microsoft.com/en-us/azure/foundry/how-to/add-foundry-to-network-security-perimeter) | 2026-08-17 |
| [Govern agent kinds and hosted agent container images](https://learn.microsoft.com/en-us/azure/foundry/how-to/agent-deployment-policy) | 2026-12-01 |
| [Foundry Agent Service disaster recovery](https://learn.microsoft.com/en-us/azure/foundry/how-to/agent-service-disaster-recovery) | 2026-05-12 |
| [Foundry Agent Service resource and data loss recovery](https://learn.microsoft.com/en-us/azure/foundry/how-to/agent-service-operator-disaster-recovery) | 2026-05-12 |
| [Foundry Agent Service platform outage recovery](https://learn.microsoft.com/en-us/azure/foundry/how-to/agent-service-platform-disaster-recovery) | 2026-05-12 |
| [Connect to your own storage](https://learn.microsoft.com/en-us/azure/foundry/how-to/bring-your-own-azure-storage-foundry) | 2026-08-11 |
| [Connect your own storage for Speech and Language services](https://learn.microsoft.com/en-us/azure/foundry/how-to/bring-your-own-azure-storage-speech-language-services) | 2026-08-19 |
| [How to configure network isolation for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/how-to/configure-private-link) | 2026-09-29 |
| [Add a new connection to your project](https://learn.microsoft.com/en-us/azure/foundry/how-to/connections-add) | 2026-11-18 |
| [Create custom policies for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/how-to/custom-policy-definition) | 2026-12-02 |
| [Run AI Red Teaming Agent in the cloud](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/run-ai-red-teaming-cloud) | 2026-09-03 |
| [Run AI Red Teaming Agent locally (preview)](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/run-scans-ai-red-teaming-agent) | 2026-04-10 |
| [Enable diagnostic logging for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/how-to/diagnostic-logging) | 2026-11-25 |
| [Disable preview features in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/how-to/disable-preview-features) | 2026-09-04 |
| [High availability and resiliency for Microsoft Foundry projects and Agent Services](https://learn.microsoft.com/en-us/azure/foundry/how-to/high-availability-resiliency) | 2026-09-21 |
| [Configure managed virtual network for Microsoft Foundry projects](https://learn.microsoft.com/en-us/azure/foundry/how-to/managed-virtual-network) | 2026-08-18 |
| [Built-in policies for model deployment in Microsoft Foundry portal](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-deployment-policy) | 2026-08-18 |
| [Set up an Azure Key Vault connection in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/how-to/set-up-key-vault-connection) | 2026-08-14 |
| [Build and register a Model Context Protocol (MCP) server](https://learn.microsoft.com/en-us/azure/foundry/mcp/build-your-own-mcp-server) | 2026-09-21 |
| [Agent tracing overview](https://learn.microsoft.com/en-us/azure/foundry/observability/concepts/trace-agent-concept) | 2026-08-28 |
| [Tracing and data handling](https://learn.microsoft.com/en-us/azure/foundry/observability/concepts/trace-data) | 2026-06-02 |
| [Find recurring issues with insights](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/agent-insights) | 2026-11-10 |
| [Set up continuous and scheduled evaluation](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/continuous-scheduled-evaluation) | 2026-11-11 |
| [Evaluation datasets in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/evaluation-datasets) | 2026-08-26 |
| [Human in the loop (preview)](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/human-in-the-loop) | 2026-11-11 |
| [Log end user feedback (preview)](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/log-end-user-feedback) | 2026-09-03 |
| [Project-level monitoring (preview)](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/monitor-project) | 2026-11-09 |
| [Add client-side tracing to Foundry agents (preview)](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-agent-client-side) | 2026-09-03 |
| [Configure tracing for AI agent frameworks (preview)](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-agent-framework) | 2026-06-02 |
| [Review agent interactions with Trace Replay (preview)](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-agent-replay) | 2026-05-13 |
| [Set up tracing in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-agent-setup) | 2026-07-31 |
| [Annotate traces with human feedback (preview)](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-annotations) | 2026-09-30 |
| [Configure Microsoft Entra authentication for Foundry agent trace ingestion](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/trace-ingestion-entra-authentication) | 2026-08-06 |
| [Restrict access to sensitive content in Microsoft Foundry traces (preview)](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/traces-sensitive-content) | 2026-07-21 |
| [Convert agent traces into evaluation datasets](https://learn.microsoft.com/en-us/azure/foundry/observability/how-to/traces-to-dataset) | 2026-11-10 |
| [Abuse monitoring](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/abuse-monitoring) | 2026-05-13 |
| [Groundedness detection filter](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-groundedness) | 2026-09-08 |
| [Personally identifiable information (PII) filter](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-personal-information) | 2026-09-08 |
| [Prompt Shields in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-prompt-shields) | 2026-09-08 |
| [Protected material detection filter](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-protected-material) | 2026-09-08 |
| [Harm categories and severity levels in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-filter-severity-levels) | 2026-09-08 |
| [Content streaming](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/content-streaming) | 2026-09-08 |
| [Planning red teaming for large language models (LLMs) and their applications](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/red-teaming) | 2026-05-13 |
| [Safety system message templates](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/safety-system-message-templates) | 2026-07-29 |
| [Safety system messages](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/system-message) | 2026-05-13 |
| [Monitor model router in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/monitor-model-router) | 2026-11-17 |
| [Quickstart: Get started with Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code) | 2026-12-02 |
| [Invoke the latest toolbox version through MCP](https://learn.microsoft.com/en-us/azure/foundry/reference/rest/invoke-latest-toolbox-mcp) | n/a |
| [Data, privacy, and security for Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/agents/data-privacy-security) | 2025-11-19 |
| [Transparency Note for Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/agents/transparency-note) | 2025-11-17 |
| [Data, privacy, and security for Claude models in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/claude-models/data-privacy) | 2026-06-23 |
| [Enable text watermarking for Microsoft Foundry GPT model deployments](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/content-safety/enable-text-watermarking-gpt-models) | 2026-11-17 |
| [Content provenance for Foundry models](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/content-safety/provenance-disclosure) | 2026-11-17 |
| [Customer Copyright Commitment Required Mitigations](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/customer-copyright-commitment) | 2024-05-21 |
| [Limited access for Foundry Models sold by Azure](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/limited-access) | 2023-11-03 |
| [Overview of responsible AI practices for Azure OpenAI models](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/overview) | 2025-07-28 |
| [Transparency note for Azure OpenAI](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/transparency-note) | 2026-09-21 |
| [Responsible AI for Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/responsible-use-of-ai-overview) | 2026-07-21 |

## Copilot Studio and Power Platform governance

| Page | Updated |
|---|---|
| [Microsoft Copilot Studio documentation](https://learn.microsoft.com/en-us/microsoft-copilot-studio/) | 2026-11-19 |
| [Work IQ in Copilot Studio (Microsoft Copilot)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/add-work-iq) | 2026-10-22 |
| [Microsoft Copilot Studio Agent inventory](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-agent-inventory) | 2026-06-04 |
| [Delete agents programmatically by using the Power Platform API](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-api-delete) | 2026-11-23 |
| [Quarantine noncompliant agents with the Power Platform API](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-api-quarantine) | 2026-07-14 |
| [Reassign ownership of orphaned agents with the Power Platform API](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-api-reassign-ownership-orphaned-agent) | 2026-09-11 |
| [Block unauthorized self-service sign-ups and purchases](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-block-viral-signups) | 2026-01-28 |
| [Ensure compliance with Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-certification) | 2024-12-20 |
| [Bypass connector consent cards for an agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-connector-consent-bypass) | 2026-08-25 |
| [Configure customer-managed encryption keys](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-customer-managed-keys) | 2025-11-19 |
| [Configure data policies for agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention) | 2026-10-01 |
| [Troubleshoot data policy enforcement for Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-dlp-troubleshooting) | 2026-01-06 |
| [Use IP firewalls for inbound connections to agents and Copilot Studio (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-network-isolation-firewall) | 2026-04-06 |
| [Configure Virtual Network support for outbound connections from agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-network-isolation-vnet) | 2026-04-29 |
| [Share agents with other users](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-share-bots) | 2026-07-30 |
| [Control how agents are shared](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-sharing-controls-limits) | 2026-11-04 |
| [Control transcript access and retention](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-transcript-controls) | 2026-08-27 |
| [Microsoft Entra Agent IDs for Copilot Studio agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities) | 2026-08-21 |
| [Administer computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/administer-computer-use) | 2026-05-07 |
| [Agent-level telemetry with Application Insights](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-bot-framework-composer-capture-telemetry) | 2026-07-28 |
| [Use Power Platform connectors as tools in Copilot Studio agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-connectors) | 2026-08-18 |
| [Configure OBO authentication for custom connectors](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-custom-connector-on-behalf-of) | 2026-05-28 |
| [Add user authentication to topics](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-end-user-authentication) | 2025-09-06 |
| [Environment-level telemetry with Application Insights (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-environment-level-agent-telemetry) | 2026-09-17 |
| [Send proactive Microsoft Teams messages](https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-proactive-message) | 2026-11-11 |
| [Extend your agent with Model Context Protocol](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-extend-action-mcp) | 2026-11-19 |
| [Agent usage estimator](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-usage-estimator) | 2026-08-03 |
| [Work IQ in Copilot Studio (Microsoft Copilot)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/add-work-iq) | 2026-10-22 |
| [Overview of usage-based billing](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-credit-overview) | 2026-10-06 |
| [Understand estimated credit usage](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-credit-understand-display) | 2026-09-28 |
| [Purchase and manage Copilot Credits](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/billing-manage-buy-credits) | 2026-08-18 |
| [Connect to Microsoft Copilot Studio with MCP](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/copilot-studio-mcp) | 2026-10-16 |
| [Configure access to Copilot Studio MCP](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/copilot-studio-mcp-configure) | 2026-10-16 |
| [Connect to Copilot Studio MCP with Visual Studio Code and GitHub Copilot CLI](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/copilot-studio-mcp-vscode-copilot-cli) | 2026-10-16 |
| [Enforcement policy for agents consuming Copilot Credits](https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/enforcement-policy-credits) | 2026-11-18 |
| [Trigger agent evaluations with connectors](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-automate-tools) | 2026-04-13 |
| [Create a single response test set](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-create) | 2026-10-05 |
| [Change the details of a test set](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-edit) | 2026-10-05 |
| [Modify test cases within a test set](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-edit-cases) | 2026-03-19 |
| [About agent evaluation](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-intro) | 2026-10-05 |
| [Create a conversational test set](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-multi-turn) | 2026-11-25 |
| [Choose evaluation methods](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-overview) | 2026-11-25 |
| [Automate agent evaluations with Power Platform API](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-rest-api) | 2026-05-13 |
| [Run evaluations and view results](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-agent-evaluation-results) | 2026-10-07 |
| [View agent's billing consumption](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-consumption) | 2026-11-09 |
| [Monitor time and cost savings for agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-cost-savings) | 2025-09-18 |
| [Monitor your agent with custom metrics (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-custom-metrics) | 2026-11-04 |
| [Monitor drill-down lists](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-drill-down-lists) | 2026-04-17 |
| [Monitor conversational agent effectiveness](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-improve-agent-effectiveness) | 2026-11-04 |
| [Monitor autonomous agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-improve-agent-health) | 2026-06-01 |
| [Monitor agent performance in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-overview) | 2026-10-21 |
| [Explore user questions, session, and feedback data](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-questions-sessions) | 2026-06-01 |
| [Monitor user questions by theme (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-themes) | 2026-06-01 |
| [Understand downloaded conversation transcripts from Power Apps](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-transcripts-powerapps) | 2026-08-27 |
| [Understand downloaded session data from Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-transcripts-studio) | 2026-08-27 |
| [View aggregated analytics in Viva Insights](https://learn.microsoft.com/en-us/microsoft-copilot-studio/analytics-viva-insights) | 2025-01-26 |
| [Add an event trigger](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-trigger-event) | 2026-09-09 |
| [Set topic triggers](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers) | 2026-11-17 |
| [Event trigger overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-triggers-about) | 2026-11-03 |
| [Licensing for agents powered by the standard harness](https://learn.microsoft.com/en-us/microsoft-copilot-studio/billing-licensing) | 2026-11-04 |
| [Choose knowledge sources for agents built in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/choose-knowledge-sources) | 2026-10-19 |
| [Automate web and desktop apps with computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use) | 2026-12-02 |
| [Add standalone computer use tools to agents and agent flows (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/computer-use-standalone) | 2026-06-04 |
| [Configure user authentication with Microsoft Entra ID](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-authentication-azure-ad) | 2026-08-19 |
| [Configure user authentication in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-end-user-authentication) | 2026-10-21 |
| [Configure handoff to Dynamics 365 Customer Service](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configuration-hand-off-omnichannel) | 2025-11-25 |
| [Configure user authentication for tools](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-enduser-authentication) | 2026-10-14 |
| [Configure handoff to any generic engagement hub](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-generic-handoff) | 2026-09-16 |
| [Control maker-provided credentials for authentication](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-no-maker-authentication) | 2025-09-01 |
| [Configure a privacy statement link for Microsoft Copilot Studio agents (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-privacy-statement-link) | 2026-10-08 |
| [Configure single sign-on with Microsoft Entra ID](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-sso) | 2026-10-21 |
| [Configure single sign-on with a generic OAuth provider](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-sso-3p) | 2025-03-27 |
| [Configure single sign-on with Microsoft Entra ID for agents in Microsoft Teams](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-sso-teams) | 2026-04-30 |
| [Configure web and Direct Line channel security](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-web-security) | 2026-10-21 |
| [Configure where computer use runs](https://learn.microsoft.com/en-us/microsoft-copilot-studio/configure-where-computer-use-runs) | 2026-11-13 |
| [Hand off to Genesys](https://learn.microsoft.com/en-us/microsoft-copilot-studio/customer-copilot-genesys-handoff) | 2025-09-06 |
| [Hand off to LivePerson](https://learn.microsoft.com/en-us/microsoft-copilot-studio/customer-copilot-liveperson-handoff) | 2025-09-06 |
| [Agents for customer engagement and handoff](https://learn.microsoft.com/en-us/microsoft-copilot-studio/customer-copilot-overview) | 2025-09-06 |
| [Hand off to Salesforce Einstein bot](https://learn.microsoft.com/en-us/microsoft-copilot-studio/customer-copilot-salesforce-handoff) | 2026-03-12 |
| [Hand off conversations to ServiceNow](https://learn.microsoft.com/en-us/microsoft-copilot-studio/customer-copilot-servicenow) | 2026-10-21 |
| [Data locations in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/data-location) | 2026-11-16 |
| [Data, privacy, and security for web search](https://learn.microsoft.com/en-us/microsoft-copilot-studio/data-privacy-security-web-search) | 2026-01-30 |
| [Work with Power Platform environments in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/environments-first-run-experience) | 2026-11-23 |
| [Enable external threat detection and protection for Copilot Studio custom agents (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider) | 2026-12-01 |
| [Build a runtime threat detection system for Copilot Studio agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-webhooks-interface-developers) | 2025-09-02 |
| [FAQ for Copilot Studio billing and licensing](https://learn.microsoft.com/en-us/microsoft-copilot-studio/faq-billing-licensing) | 2026-10-19 |
| [FAQ for the computer use tool](https://learn.microsoft.com/en-us/microsoft-copilot-studio/faqs-computer-use) | 2026-09-23 |
| [Copilot Studio overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/fundamentals-what-is-copilot-studio) | 2026-10-27 |
| [Geographic data residency in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/geo-data-residency) | 2024-09-18 |
| [Data residency when building apps in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/geo-data-residency-build-apps) | 2026-11-17 |
| [Security and geographic data residency in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/geo-data-residency-security) | 2026-01-06 |
| [Agent identities and authentication for Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview) | 2026-08-21 |
| [Migrate Copilot Studio agents to Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-migrate-api-entra-agent-identity) | 2026-09-24 |
| [Harnesses in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview) | 2026-11-13 |
| [Human supervision of computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/human-supervision-computer-use) | 2026-10-20 |
| [Control image rendering and embedded URLs](https://learn.microsoft.com/en-us/microsoft-copilot-studio/image-render-embedded-url) | 2026-07-29 |
| [Manage data storage powered by Microsoft 365 services](https://learn.microsoft.com/en-us/microsoft-copilot-studio/manage-activity-data-m365) | 2025-09-18 |
| [Configure data movement across geographic locations for generative AI](https://learn.microsoft.com/en-us/microsoft-copilot-studio/manage-data-movement-outside-us) | 2024-10-16 |
| [Manage extensions for Sales in Microsoft Copilot (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/manage-sales-m365-copilot) | 2025-11-25 |
| [Add tools and resources from a Model Context Protocol (MCP) server to your agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-components-to-agent) | 2026-10-30 |
| [Connect your agent to an existing Model Context Protocol (MCP) server](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent) | 2026-11-18 |
| [Calendar reference (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-calendar-tools) | 2026-08-03 |
| [Microsoft MCP server certification (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-certification) | 2026-11-23 |
| [Copilot reference (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-copilot-tools) | 2026-08-03 |
| [Create a new Model Context Protocol (MCP) server](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-create-new-server) | 2026-11-05 |
| [Dataverse MCP Server reference (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-dataverse) | 2026-06-02 |
| [Fabric IQ Ontology MCP (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-fabric-iq-ontology) | 2026-06-02 |
| [Mail reference (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-mail-tools) | 2026-08-03 |
| [Microsoft MCP management MCP server reference (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-management) | 2026-11-04 |
| [OneDrive reference (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-onedrive-tools) | 2026-08-03 |
| [Microsoft MCP server certification](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-server-certification) | 2026-06-02 |
| [SharePoint reference (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-sharepoint-tools) | 2026-11-16 |
| [Teams reference (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-teams-tools) | 2026-08-03 |
| [Troubleshooting Model Context Protocol (MCP) integration](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-troubleshooting) | 2026-11-12 |
| [User reference (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-user-tools) | 2026-08-03 |
| [Windows 365 for Agents MCP server reference](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-windows-365-agents) | 2026-06-25 |
| [Word reference (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-word-tools) | 2026-08-03 |
| [Monitor computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/monitor-computer-use) | 2026-11-13 |
| [Best practices, troubleshooting, and additional information (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/multi-tenant-best-practices-roadmap) | 2026-10-29 |
| [Make your multitenant agent available in Teams or Microsoft Copilot (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/multi-tenant-make-agent-available-teams-microsoft-365-copilot) | 2026-10-29 |
| [Overview of multitenant mode in Copilot Studio (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/multi-tenant-overview) | 2026-10-29 |
| [Publish an agent to Facebook](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-facebook) | 2025-03-06 |
| [Connect and configure an agent for Teams and Microsoft Copilot](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-microsoft-teams) | 2026-11-19 |
| [Publish an agent to Power Pages](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-power-pages) | 2024-10-15 |
| [Publish an agent to SharePoint](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-sharepoint) | 2026-08-18 |
| [Publish an agent to WhatsApp](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-add-bot-to-whatsapp) | 2026-10-15 |
| [Add a display name suffix to identify agents across environments (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-agent-display-name-suffix) | 2026-04-01 |
| [Integrate with native apps using the Agents Client SDK](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-communicate-with-agent-from-native-app) | 2025-07-16 |
| [Publish an agent to Azure Bot Service channels](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-connect-bot-to-azure-bot-service-channels) | 2026-03-24 |
| [Publish an agent to mobile or custom apps](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-connect-bot-to-custom-application) | 2026-10-21 |
| [Publish an agent to a live or demo website](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-connect-bot-to-web-channels) | 2026-10-14 |
| [Key concepts - Publish and deploy your agent](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-fundamentals-publish-channels) | 2026-09-16 |
| [Create a privacy statement and terms of use in Microsoft Teams](https://learn.microsoft.com/en-us/microsoft-copilot-studio/publication-terms-of-use-teams) | 2026-09-16 |
| [Agent identities and authentication for Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-certificates-configuration-values) | 2026-08-21 |
| [Assign licenses and manage access to Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing) | 2026-05-04 |
| [Copilot Studio for US Government customers](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-gcc) | 2026-07-20 |
| [Get access to Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-subscriptions) | 2026-10-27 |
| [Billing rates and management](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management) | 2026-11-24 |
| [Quotas and limits](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-quotas) | 2026-10-27 |
| [Manage sessions and capacity](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-sessions-management) | 2025-08-22 |
| [Agent runtime protection status](https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-agent-runtime-view) | 2026-05-01 |
| [Key concepts - Copilot Studio security and governance](https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-and-governance) | 2026-09-24 |
| [Troubleshoot Conditional Access policy issues](https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-conditional-access) | 2026-04-06 |
| [Security FAQs for Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-faq) | 2026-12-01 |
| [Automatic security scan in Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-scan) | 2024-11-11 |
| [Telemetry with Application Insights overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/telemetry-overview) | 2026-07-28 |
| [Troubleshooting and limitations of computer use](https://learn.microsoft.com/en-us/microsoft-copilot-studio/troubleshooting-computer-use) | 2026-12-02 |
| [Use Cloud PC pool for computer use runs (preview)](https://learn.microsoft.com/en-us/microsoft-copilot-studio/use-cloud-pc-pool) | 2026-11-13 |
| [Monitor real-time voice agents by using Application Insights](https://learn.microsoft.com/en-us/microsoft-copilot-studio/voice-realtime-monitor-application-insights) | 2026-07-17 |
| [Publish real-time agents](https://learn.microsoft.com/en-us/microsoft-copilot-studio/voice-realtime-publish) | 2026-07-14 |
| [View Power Platform connector activity logs in Microsoft Purview](https://learn.microsoft.com/en-us/power-platform/admin/activity-logging-auditing/activity-logs-connectors) | 2026-04-03 |
| [Advanced connector policies](https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies) | 2026-11-18 |
| [Create Entra agent users](https://learn.microsoft.com/en-us/power-platform/admin/agent-users) | 2026-11-27 |
| [Agentic Support frequently asked questions](https://learn.microsoft.com/en-us/power-platform/admin/agentic-support-faq) | 2026-10-01 |
| [Allow external language models for generative responses](https://learn.microsoft.com/en-us/power-platform/admin/allow-llm-generative-responses) | 2026-10-12 |
| [Access audit data with Azure Synapse Link for Dataverse and Power BI](https://learn.microsoft.com/en-us/power-platform/admin/audit-data-azure-synapse-link) | 2026-10-09 |
| [Audit security roles](https://learn.microsoft.com/en-us/power-platform/admin/audit-security-roles) | 2023-06-23 |
| [Create custom dashboards by using Power Platform inventory and usage data (preview)](https://learn.microsoft.com/en-us/power-platform/admin/build-custom-reports) | 2026-11-23 |
| [Manage AI experience access to Business Applications in Work IQ](https://learn.microsoft.com/en-us/power-platform/admin/business-applications-work-iq/manage-ai-experience-access) | 2026-11-17 |
| [Review user, agent, and application access for Business Applications in Work IQ](https://learn.microsoft.com/en-us/power-platform/admin/business-applications-work-iq/review-data-access) | 2026-11-17 |
| [Connector action control](https://learn.microsoft.com/en-us/power-platform/admin/connector-action-control) | 2026-04-07 |
| [Connector endpoint filtering (preview)](https://learn.microsoft.com/en-us/power-platform/admin/connector-endpoint-filtering) | 2026-06-15 |
| [New connectors disabled by default in GCC High and DoD](https://learn.microsoft.com/en-us/power-platform/admin/connector-off-by-default) | 2025-09-24 |
| [Track, manage, and scale Copilot adoption in the Power Platform](https://learn.microsoft.com/en-us/power-platform/admin/copilot/copilot-hub) | 2026-05-26 |
| [Cross-tenant inbound and outbound restrictions](https://learn.microsoft.com/en-us/power-platform/admin/cross-tenant-restrictions) | 2025-04-23 |
| [Manage your customer-managed encryption key](https://learn.microsoft.com/en-us/power-platform/admin/customer-managed-key) | 2026-05-18 |
| [Manage data with governance policies in Dataverse](https://learn.microsoft.com/en-us/power-platform/admin/dataverse-governance-policies) | 2026-09-29 |
| [Environment routing for Copilot Managed Runtime](https://learn.microsoft.com/en-us/power-platform/admin/default-environment-routing-copilot-managed-runtime) | 2026-10-16 |
| [Environment routing](https://learn.microsoft.com/en-us/power-platform/admin/default-environment-routing?tabs=new) | 2026-10-06 |
| [Search with the discovery agent](https://learn.microsoft.com/en-us/power-platform/admin/discovery-agent) | 2025-05-27 |
| [Combined effect of multiple data policies](https://learn.microsoft.com/en-us/power-platform/admin/dlp-combined-effect-multiple-policies) | 2024-05-03 |
| [Connector classification](https://learn.microsoft.com/en-us/power-platform/admin/dlp-connector-classification) | 2026-11-18 |
| [Data policies for custom connectors](https://learn.microsoft.com/en-us/power-platform/admin/dlp-custom-connector-parity) | 2026-11-18 |
| [Impact of data policies on apps and flows](https://learn.microsoft.com/en-us/power-platform/admin/dlp-impact-policies-apps-flows) | 2024-05-03 |
| [Known limitations](https://learn.microsoft.com/en-us/power-platform/admin/dlp-known-issues) | 2025-02-05 |
| [View data policies](https://learn.microsoft.com/en-us/power-platform/admin/dlp-policy-scope) | 2025-11-19 |
| [Environment group rules gallery](https://learn.microsoft.com/en-us/power-platform/admin/environment-group-rules-gallery) | 2026-07-21 |
| [Environment groups](https://learn.microsoft.com/en-us/power-platform/admin/environment-groups) | 2025-07-28 |
| [Rules for environment groups](https://learn.microsoft.com/en-us/power-platform/admin/environment-groups-rules) | 2026-10-14 |
| [Move data across regions for Copilots, AI agents, and generative AI features](https://learn.microsoft.com/en-us/power-platform/admin/geographical-availability-copilot) | 2026-11-10 |
| [Security and governance considerations in Power Platform](https://learn.microsoft.com/en-us/power-platform/admin/governance-considerations) | 2026-04-07 |
| [Identify blocked Power Automate flows from data policies](https://learn.microsoft.com/en-us/power-platform/admin/identify-blocked-flows-data-policies) | 2025-03-12 |
| [Understand agent counts across admin surfaces](https://learn.microsoft.com/en-us/power-platform/admin/inventory-agent-counts) | 2026-10-30 |
| [Power Platform inventory API](https://learn.microsoft.com/en-us/power-platform/admin/inventory-api) | 2026-09-28 |
| [Compare data export inventory to the Power Platform inventory API](https://learn.microsoft.com/en-us/power-platform/admin/inventory-data-availability-differences) | 2026-11-03 |
| [Power Platform inventory sample queries](https://learn.microsoft.com/en-us/power-platform/admin/inventory-sample-queries) | 2026-11-06 |
| [Power Platform inventory schema reference](https://learn.microsoft.com/en-us/power-platform/admin/inventory-schema) | 2026-11-06 |
| [IP firewall in Power Platform environments](https://learn.microsoft.com/en-us/power-platform/admin/ip-firewall) | 2026-05-18 |
| [Configure knowledge sources for agents in the Power Platform admin center (preview)](https://learn.microsoft.com/en-us/power-platform/admin/knowledge-sources-for-agents-rule) | 2026-10-21 |
| [Configure maker guidelines for Copilot Studio (preview)](https://learn.microsoft.com/en-us/power-platform/admin/maker-guidelines) | 2026-09-30 |
| [Manage Copilot Credits and capacity for Copilot Studio](https://learn.microsoft.com/en-us/power-platform/admin/manage-copilot-studio-copilot-credits-capacity) | 2026-11-18 |
| [Manage Dataverse auditing](https://learn.microsoft.com/en-us/power-platform/admin/manage-dataverse-auditing) | 2026-10-07 |
| [Overview of the msdyn_copilotinteraction table](https://learn.microsoft.com/en-us/power-platform/admin/manage-storage-msdyn-copilotinteraction-table) | 2024-08-01 |
| [Manage costs for agents powered by the Customer Conversation harness](https://learn.microsoft.com/en-us/power-platform/admin/manage-usage-customer-conversation-harness) | 2026-10-13 |
| [Manage costs for agents powered by the Microsoft Copilot harness](https://learn.microsoft.com/en-us/power-platform/admin/manage-usage-microsoft-copilot-harness) | 2026-10-28 |
| [Data policies for managed environments](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-data-policies) | 2025-11-20 |
| [Enable managed environments](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-enable) | 2026-06-24 |
| [Licensing requirements for managed environments](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-licensing) | 2026-08-31 |
| [Managed environments overview](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-overview) | 2026-10-08 |
| [Solution checker enforcement in managed environments](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-solution-checker) | 2025-11-24 |
| [Usage insights](https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-usage-insights) | 2025-11-24 |
| [Managed governance](https://learn.microsoft.com/en-us/power-platform/admin/managed-governance) | 2025-03-12 |
| [Metrics and recommendations for Copilot Studio](https://learn.microsoft.com/en-us/power-platform/admin/monitoring/monitor-copilot-studio) | 2026-11-05 |
| [Power Platform inventory](https://learn.microsoft.com/en-us/power-platform/admin/power-platform-inventory) | 2026-11-06 |
| [Manage data policies](https://learn.microsoft.com/en-us/power-platform/admin/prevent-data-loss) | 2026-04-07 |
| [Preview and experimental AI models](https://learn.microsoft.com/en-us/power-platform/admin/preview-experimental-ai-models-rule) | 2025-08-25 |
| [Tutorial: Land Copilot Credit usage reports in a Microsoft Fabric lakehouse (preview)](https://learn.microsoft.com/en-us/power-platform/admin/programmability-tutorial-copilot-credit-fabric) | 2026-11-23 |
| [Tutorial: Download Copilot Credit usage reports programmatically (preview)](https://learn.microsoft.com/en-us/power-platform/admin/programmability-tutorial-download-copilot-credit-usage-reports) | 2026-11-18 |
| [Tutorial: Manage advanced connector policies programmatically](https://learn.microsoft.com/en-us/power-platform/admin/programmability-tutorial-manage-advanced-connector-policies) | 2026-11-18 |
| [Tutorial: Manage Copilot Credits allocations programmatically](https://learn.microsoft.com/en-us/power-platform/admin/programmability-tutorial-manage-copilot-credit-allocations) | 2026-08-28 |
| [Recover database space by deleting audit logs](https://learn.microsoft.com/en-us/power-platform/admin/recover-database-space-deleting-audit-logs) | 2025-11-25 |
| [Microsoft 365 environment for recurring Copilot prompts](https://learn.microsoft.com/en-us/power-platform/admin/recurring-copilot-prompts) | 2025-09-17 |
| [Set up Microsoft Power Platform self-service analytics to export inventory and usage data (preview)](https://learn.microsoft.com/en-us/power-platform/admin/self-service-analytics) | 2026-11-23 |
| [Configure skills in the Power Platform admin center](https://learn.microsoft.com/en-us/power-platform/admin/skills-copilot-studio-rule) | 2026-10-14 |
| [Discover what drives engagement in Power Platform by using the Usage page (preview)](https://learn.microsoft.com/en-us/power-platform/admin/usage) | 2026-02-10 |
| [Enable maker welcome content](https://learn.microsoft.com/en-us/power-platform/admin/welcome-content) | 2026-09-28 |
| [Data policies](https://learn.microsoft.com/en-us/power-platform/admin/wp-data-loss-prevention) | 2026-10-14 |

## Microsoft 365 Copilot: agents, Work IQ, billing, business analytics

| Page | Updated |
|---|---|
| [Agent 365 Business Analytics documentation](https://learn.microsoft.com/en-us/a365-business-analytics/) | 2026-11-17 |
| [How to use the A365 Business Analytics Cowork plugin and MCP server (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/advanced/cowork-plugin) | 2026-11-17 |
| [How to export data from Agent 365 Business Analytics (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/advanced/export) | 2026-11-17 |
| [How to move Agent 365 Business Analytics data with Microsoft Fabric Copy job (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/advanced/fabric-copy) | 2026-11-24 |
| [How to use the Agent 365 Business Analytics Labs page (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/advanced/labs) | 2026-11-17 |
| [How to use the Reports page and Advanced Analysis (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/advanced/reports-advanced-analysis) | 2026-11-17 |
| [How to use the Agent 365 Business Analytics Cost & forecast page (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/cost-forecast) | 2026-11-17 |
| [How to use Interactive insights (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/interactive-insights) | 2026-11-17 |
| [Introduction to Agent 365 Business Analytics (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/introduction) | 2026-11-23 |
| [Manage access in Agent 365 Business Analytics (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/manage/access) | 2026-11-17 |
| [How to make configurations in Agent 365 Business Analytics (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/manage/configurations) | 2026-11-17 |
| [How to delegate access to insights and reports (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/manage/delegation) | 2026-11-17 |
| [Introduction to the Admin section in Agent 365 Business Analytics (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/manage/introduction) | 2026-11-17 |
| [How to use the Agent 365 Business Analytics Overview page (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/overview) | 2026-11-17 |
| [Understand AI assisted hours and AI value (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/reference/ai-value) | 2026-11-17 |
| [Data, privacy, and security for Interactive insights (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/reference/interactive-insights-data-privacy-security) | 2026-11-17 |
| [Agent 365 Business Analytics metrics (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/reference/metrics) | 2026-11-17 |
| [How to use the Agent 365 Business Analytics Agents page (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/services/agents) | 2026-11-17 |
| [How to use the Agent 365 Business analytics All services page (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/services/all-services) | 2026-11-17 |
| [How to use the Agent 365 Business Analytics GitHub Copilot page (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/services/github-copilot) | 2026-11-17 |
| [How to use the Agent 365 Business Analytics Microsoft Copilot page (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/services/microsoft-copilot) | 2026-11-17 |
| [How to use the Agent 365 Business Analytics Use cases page (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/use-cases) | 2026-11-17 |
| [How to use the Agent 365 Business Analytics Users & groups page (Frontier)](https://learn.microsoft.com/en-us/a365-business-analytics/users-groups) | 2026-11-17 |
| [Autopilot (Frontier) overview](https://learn.microsoft.com/en-us/copilot/autopilot/overview) | 2026-11-10 |
| [Copilot Code (Frontier)](https://learn.microsoft.com/en-us/copilot/code) | 2026-11-12 |
| [Discovery setting for AI experiences enabled by usage-based billing](https://learn.microsoft.com/en-us/copilot/implement/discovery-setting-ai-experiences) | 2026-06-15 |
| [Usage-based billing guidance for CSPs, partner-managed customers, and MACC](https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-copilot-credits-csp-partner-macc) | 2026-10-01 |
| [Monitor Copilot Credit spending](https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-copilot-credits-monitor-spending) | 2026-11-17 |
| [Set up usage-based billing for Copilot Credits](https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-copilot-credits-setup) | 2026-10-30 |
| [Managing AI experiences enabled by usage-based billing](https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-credits) | 2026-10-30 |
| [Manage Copilot Studio costs in the Microsoft 365 admin center](https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-studio-costs) | 2026-10-30 |
| [Manage agent registry in Microsoft 365 admin center](https://learn.microsoft.com/en-us/copilot/microsoft-365/agent-essentials/agent-lifecycle/agent-upload-agents) | 2026-11-06 |
| [License options for Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-licensing) | 2026-10-19 |
| [Researcher with Computer Use frequently asked questions](https://learn.microsoft.com/en-us/copilot/microsoft-365/researcher-agent-computer-use-faq) | 2025-11-18 |
| [Microsoft Copilot overview](https://learn.microsoft.com/en-us/copilot/plan/copilot-overview) | 2026-11-30 |
| [Microsoft Copilot pay-as-you-go service overview](https://learn.microsoft.com/en-us/copilot/plan/pay-as-you-go-overview) | 2026-07-17 |
| [Understand usage-based billing and cost management for Copilot Credits](https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits) | 2026-10-30 |
| [Understanding the user subscription license (USL) and usage-based billing (UBB)](https://learn.microsoft.com/en-us/copilot/plan/user-subscription-license-usage-based-billing) | 2026-10-05 |
| [Consume ontology (preview) as an MCP server](https://learn.microsoft.com/en-us/fabric/iq/ontology/how-to-use-ontology-mcp-server) | 2026-11-06 |
| [Add knowledge sources to an agent in Agent Builder](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge) | 2026-11-20 |
| [Build agents in Agent Builder](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents) | 2026-11-16 |
| [Get Copilot package details](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/api/admin-settings/package/copilotpackagedetail-get) | 2026-11-17 |
| [List packages](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/api/admin-settings/package/copilotpackages-list) | 2026-10-30 |
| [Agent 365 Package Management API overview](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/api/admin-settings/package/overview) | 2026-11-13 |
| [Add knowledge sources to an agent in Agent Builder](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/copilot-studio-lite-knowledge) | 2026-11-20 |
| [Extend the capabilities of your agent](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/overview-business-applications) | 2026-11-17 |
| [Data, Privacy, and Security for Microsoft Copilot](https://learn.microsoft.com/en-us/microsoft-365-copilot/microsoft-365-copilot-privacy) | 2026-07-09 |
| [Set up and manage pay-as-you-go billing in the Billing node of the Microsoft 365 admin center](https://learn.microsoft.com/en-us/microsoft-365/commerce/services/pay-as-you-go-setup-billing-node) | 2026-07-17 |
| [Understand Agents in Microsoft Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/copilot-agent-store) | 2026-12-01 |
| [Frontier Tuning overview (Frontier)](https://learn.microsoft.com/en-us/microsoft-365/copilot/copilot-tuning-overview) | 2026-12-01 |
| [Manage Copilot Cowork for your organization](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/cowork-admin-governance) | 2026-11-17 |
| [Build plugins for Copilot Cowork](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/cowork-plugin-development) | 2026-11-16 |
| [Copilot Cowork overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/index) | 2026-11-17 |
| [Discovery setting for AI experiences enabled by usage-based billing](https://learn.microsoft.com/en-us/microsoft-365/copilot/discovery-setting-ai-experiences) | 2026-06-15 |
| [Agent Builder overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder) | 2026-11-12 |
| [Microsoft 365 Copilot Cost Management API overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/api/admin-settings/cost-management/overview) | 2026-11-17 |
| [Custom engine agents for Microsoft 365 overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview-custom-engine-agent) | 2026-11-09 |
| [Declarative agents for Microsoft 365 Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/overview-declarative-agent) | 2026-11-16 |
| [MCP servers as plugin capabilities](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/plugin-type-mcp-servers) | 2026-11-16 |
| [Choose how to publish and distribute your plugin](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/publish) | 2026-11-16 |
| [Work IQ overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq) | 2026-11-19 |
| [Work IQ overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/) | 2026-11-19 |
| [Work IQ Agent-to-Agent (A2A) overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/a2a/overview) | 2026-08-20 |
| [Work IQ A2A quickstart](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/a2a/quickstart) | 2026-08-20 |
| [Work IQ API overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/api-overview) | 2026-11-03 |
| [Set up Work IQ in ChatGPT](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/chatgpt-plugin) | 2026-11-17 |
| [Connect and use Work IQ in Claude](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/claude) | 2026-11-17 |
| [Microsoft Work IQ CLI](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/cli) | 2026-09-25 |
| [Enable your tenant for Work IQ](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/enable-work-iq) | 2026-06-16 |
| [Engage Tools for Work IQ (preview)](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/engage-tools-for-work-iq) | 2026-11-10 |
| [Connect and use Work IQ in Gemini Enterprise](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/gemini-enterprise) | 2026-11-17 |
| [Work IQ Listen developer guide (preview)](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/listen) | 2026-11-13 |
| [Work IQ MCP entity model](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/entity-model) | 2026-11-02 |
| [Migrate agentic retrieval workflows to Work IQ MCP](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/migrate-retrieval-api) | 2026-11-11 |
| [Work IQ MCP overview](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/overview) | 2026-11-10 |
| [Policy governance for Work IQ MCP](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp) | 2026-06-16 |
| [Connect a Microsoft Foundry project to Work IQ](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/quickstart/foundry) | 2026-06-23 |
| [Connect GitHub Copilot CLI to the Work IQ MCP server](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/quickstart/github-copilot-cli) | 2026-09-25 |
| [Use the retrieve tool in Work IQ MCP](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/retrieve) | 2026-11-11 |
| [Work IQ MCP tool reference](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/tool-reference) | 2026-11-16 |
| [Office Document Tools for Work IQ (preview)](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/office-agent-iq) | 2026-11-16 |
| [Copilot Pages Tools for Work IQ (preview)](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/pages-iq) | 2026-11-16 |
| [Work IQ API permissions reference](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/permissions) | 2026-10-30 |
| [Work IQ real-time transcripts developer guide (preview)](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/real-time-transcripts) | 2026-11-14 |
| [Work IQ - copilotConversation: chat](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/copilotconversation-chat) | 2026-08-20 |
| [Work IQ - copilotConversation: chatOverStream](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/copilotconversation-chatoverstream) | 2026-06-24 |
| [Work IQ - Create copilotConversation](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/copilotroot-post-conversations) | 2026-06-24 |
| [Overview of the Work IQ REST API](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/overview) | 2026-08-20 |
| [Work IQ - copilotContextMessage resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotcontextmessage) | 2026-06-24 |
| [Work IQ - copilotContextualResources resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotcontextualresources) | 2026-06-24 |
| [Work IQ - copilotConversation resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotconversation) | 2026-06-24 |
| [Work IQ - copilotConversationAttribution resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotconversationattribution) | 2026-10-02 |
| [Work IQ - copilotConversationLocation resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotconversationlocation) | 2026-06-24 |
| [Work IQ - copilotConversationReference resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotconversationreference) | 2026-06-24 |
| [Work IQ - copilotConversationReferenceMap resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotconversationreferencemap) | 2026-06-24 |
| [Work IQ - copilotConversationRequestMessageParameter resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotconversationrequestmessageparameter) | 2026-06-24 |
| [Work IQ - copilotConversationResponseMessage resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotconversationresponsemessage) | 2026-10-02 |
| [Work IQ - copilotFile resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotfile) | 2026-06-24 |
| [Work IQ - copilotWebContext resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/copilotwebcontext) | 2026-06-24 |
| [Work IQ - searchSensitivityLabelInfo resource type](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/rest/resources/searchsensitivitylabelinfo) | 2026-10-02 |
| [SharePoint Tools for Work IQ](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/sharepoint-iq) | 2026-10-30 |
| [License options for Microsoft Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-licensing) | 2026-10-19 |
| [Get started with Opal in Microsoft Copilot](https://learn.microsoft.com/en-us/microsoft-365/copilot/opal-settings-manage) | 2026-11-18 |
| [Managing AI experiences enabled by usage-based billing](https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-manage-copilot-credits) | 2026-10-30 |
| [Understand usage-based billing and cost management for Copilot Credits](https://learn.microsoft.com/en-us/microsoft-365/copilot/usage-based-billing-overview-copilot-credits) | 2026-10-30 |
| [Advanced Data Residency: Overview and requirements](https://learn.microsoft.com/en-us/microsoft-365/enterprise/advanced-data-residency) | 2026-10-08 |
| [What is Microsoft 365 Data Residency?](https://learn.microsoft.com/en-us/microsoft-365/enterprise/m365-dr-overview) | 2026-10-08 |
| [Data Residency for Microsoft Purview](https://learn.microsoft.com/en-us/microsoft-365/enterprise/m365-dr-service-purview) | 2026-10-08 |
| [Microsoft Copilot Managed Runtime](https://learn.microsoft.com/en-us/microsoft-365/managed-apps) | 2026-11-17 |
| [Control access to features in Microsoft 365](https://learn.microsoft.com/en-us/viva/feature-access-management) | 2026-09-05 |

## Reference pages (searched, not read in full)

- [Microsoft Entra built-in roles](https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference) (updated 2026-11-03)
- [Microsoft Graph permissions reference](https://learn.microsoft.com/en-us/graph/permissions-reference) (updated 2026-12-02)
- [Audit log activities](https://learn.microsoft.com/en-us/purview/audit-log-activities) (updated 2026-11-03)
