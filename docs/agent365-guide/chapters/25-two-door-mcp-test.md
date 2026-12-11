---
title: "Bypass-resistant MCP servers and the two-door acceptance test"
slug: "two-door-mcp-test"
part: "Part VI. Phase 5: Constrain tools and the agent runtime"
chapter: "25"
order: 25
summary: "How to build MCP servers that refuse every caller except their gateway, and how to prove it with the author's proposed two-door acceptance test."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses: ["Microsoft Agent 365 or Microsoft 365 E7", "Azure subscription with Azure API Management or AI Gateway", "Microsoft Defender Suite, Microsoft 365 E5 or Microsoft 365 E7 (90-day hunting retention with ISOC, Preview)", "Microsoft Entra Internet Access (MCP firewall)", "Microsoft Defender for Cloud Apps (CloudAppEvents)"]
  roles: ["AI Administrator", "Global Administrator", "Global Secure Access Administrator", "Conditional Access Administrator", "API Management Service Contributor (Azure role, policy edits)", "Security Administrator (Microsoft Entra diagnostic settings)"]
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
  - name: "Bring your own (BYO) MCP server and the Agent 365 Tooling Gateway"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
  - name: "Agent 365 CLI develop-mcp evaluate"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
  - name: "Agent 365 tool threat protection on Azure AI Gateway (Manage Tools Gateway page)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
  - name: "Foundry MCP tool governance through a gateway"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance"
    source_date: 2026-11-06
  - name: "API Management authentication-managed-identity policy"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/authentication-managed-identity-policy"
    source_date: 2026-05-05
  - name: "API Management validate-azure-ad-token policy"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy"
    source_date: 2026-08-18
  - name: "API Management MCP server telemetry and trace policy"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers"
    source_date: 2026-06-23
  - name: "API Management exposure of existing MCP servers"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/expose-existing-mcp-server"
    source_date: 2026-04-28
  - name: "API Management REST API exposed as an MCP server"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server"
    source_date: 2026-04-28
  - name: "Microsoft Entra v2.0 access tokens and claims"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference"
    source_date: 2023-05-26
  - name: "Microsoft Entra agent token claims"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/agent-token-claims"
    source_date: 2026-11-06
  - name: "API Management credential manager (OAuth 2.0 tokens for MCP back ends)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers"
    source_date: 2026-09-11
  - name: "Agent 365 CLI per-server MCP permissions (one app ID per server)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/setup"
    source_date: 2026-12-08
  - name: "AADManagedIdentitySignInLogs table"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadmanagedidentitysigninlogs"
    source_date: 2026-08-27
  - name: "Agent identity blueprint instance modes (single-instance and multi-instance)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint"
    source_date: 2026-11-06
  - name: "App role assignment required on an agent API"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/control-user-access-agents"
    source_date: 2026-11-06
  - name: "AgentsInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
  - name: "CloudAppEvents advanced hunting table"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table"
    source_date: 2025-05-15
  - name: "ISOC in Microsoft Defender (90-day included retention)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
  - name: "Agent 365 observability (OpenTelemetry ingestion)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts"
    source_date: 2026-10-01
  - name: "App Service access restrictions"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/app-service/app-service-ip-restrictions"
    source_date: 2025-02-03
  - name: "API Management outbound virtual network integration (Standard v2, Premium v2)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/integrate-vnet-outbound"
    source_date: 2026-12-01
  - name: "AI Gateway private endpoints"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
  - name: "API Management AIGateway SKU (replaced by the Microsoft.ApiManagement/aigateways resource)"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
  - name: "Global Secure Access MCP firewall"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall"
    source_date: 2026-08-06
  - name: "Work IQ MCP policy governance"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp"
    source_date: 2026-06-16
  - name: "Foundry project toolControls"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools"
    source_date: 2026-11-17
  - name: "Power Platform advanced connector policies (MCP server block)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies"
    source_date: 2026-11-18
  - name: "Copilot Studio data policies (connector blocks that cover MCP tools)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention"
    source_date: 2026-10-01
  - name: "Agent 365 governance of a connected LiteLLM gateway (server block)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
  - name: "Foundry custom MCP server on Azure Functions"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/mcp/build-your-own-mcp-server"
    source_date: 2026-09-21
  - name: "Foundry Agent Service private MCP endpoints (Standard agent setup)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/mcp/build-your-own-mcp-server"
    source_date: 2026-09-21
  - name: "Microsoft MCP management MCP server"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-management"
    source_date: 2026-11-04
  - name: "Microsoft MCP server certification"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-certification"
    source_date: 2026-11-23
  - name: "Agent 365 app-specific Microsoft 365 MCP servers (legacy)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview"
    source_date: 2026-11-18
sources:
  - key: "author-two-door"
    title: "Agent 365 MCP tool policy: an acceptance test from discovery to SecOps"
    url: "https://jatinmadan.com/blog/verifying-mcp-enforcement-with-microsoft-agent-365"
    source_date: null
    accessed: 2026-12-03
  - key: "apim-agent365"
    title: "Govern tools with Microsoft Agent 365 and Azure API Management (preview)"
    url: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
    accessed: 2026-12-03
  - key: "aigw-agent365"
    title: "Govern tools with Microsoft Agent 365 and AI Gateway"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365"
    source_date: 2026-09-24
    accessed: 2026-12-03
  - key: "aigw-concepts"
    title: "AI Gateway concepts"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/concepts"
    source_date: 2026-10-23
    accessed: 2026-12-03
  - key: "aigw-migrate"
    title: "Migrate from the AI Gateway tier in API Management"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
    accessed: 2026-12-03
  - key: "a365-byo-mcp"
    title: "Bring your own (BYO) MCP server"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "a365-tools-gateway"
    title: "Manage Tools Gateway"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "a365-tools-manage"
    title: "Manage plugins, skills, and MCP servers"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
    accessed: 2026-12-03
  - key: "tc-a365-ignite-2026"
    title: "What's new in Microsoft Agent 365: Ignite 2026"
    url: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
    accessed: 2026-12-04
  - key: "apim-ignite-blog"
    title: "What's new in Azure API Management at Microsoft Ignite 2026"
    url: "https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194"
    source_date: 2026-11-17
    accessed: 2026-12-04
  - key: "a365-roles"
    title: "Agent management roles and permissions in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms"
    source_date: 2026-05-08
    accessed: 2026-12-03
  - key: "a365-tooling-servers"
    title: "Understand MCP server options in Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "a365-mcp-mail"
    title: "Mail reference (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/mcp-server-reference/mail"
    source_date: 2026-08-03
    accessed: 2026-12-03
  - key: "a365-mcp-sharepoint"
    title: "SharePoint reference (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/mcp-server-reference/sharepoint"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "a365-cli-setup"
    title: "Agent 365 CLI setup command reference"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/setup"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "a365-otel-concepts"
    title: "Agent 365 observability concepts"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts"
    source_date: 2026-10-01
    accessed: 2026-12-03
  - key: "a365-otel-attributes"
    title: "Agent 365 observability attribute reference"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-attribute-reference"
    source_date: 2026-11-10
    accessed: 2026-12-03
  - key: "a365-otel-troubleshoot"
    title: "Troubleshoot direct OTel observability"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-troubleshooting"
    source_date: 2026-10-01
    accessed: 2026-12-03
  - key: "apim-secure-mcp"
    title: "Secure access to MCP servers in API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers"
    source_date: 2026-09-11
    accessed: 2026-12-03
  - key: "apim-mi-auth"
    title: "Authenticate with managed identity"
    url: "https://learn.microsoft.com/en-us/azure/api-management/authentication-managed-identity-policy"
    source_date: 2026-05-05
    accessed: 2026-12-03
  - key: "apim-validate-token"
    title: "Validate Microsoft Entra token"
    url: "https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy"
    source_date: 2026-08-18
    accessed: 2026-12-03
  - key: "apim-monitor-mcp"
    title: "Monitor MCP server traffic in Azure API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers"
    source_date: 2026-06-23
    accessed: 2026-12-03
  - key: "apim-expose-mcp"
    title: "Expose and govern an existing MCP server"
    url: "https://learn.microsoft.com/en-us/azure/api-management/expose-existing-mcp-server"
    source_date: 2026-04-28
    accessed: 2026-12-03
  - key: "apim-rest-mcp"
    title: "Expose REST API in API Management as an MCP server"
    url: "https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server"
    source_date: 2026-04-28
    accessed: 2026-12-03
  - key: "entra-claims"
    title: "Access token claims reference"
    url: "https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference"
    source_date: 2023-05-26
    accessed: 2026-12-03
  - key: "entra-mcp-server"
    title: "Secure a Model Context Protocol server with Microsoft Entra ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/secure-mcp-server-with-entra-id"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "entra-validate-tokens"
    title: "Secure a web API with Microsoft Entra ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/how-to-validate-agent-tokens-downstream-api"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "entra-agent-claims"
    title: "Token claims reference for agents"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-token-claims"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "entra-custom-api-user"
    title: "Call a custom API as a user with ASP.NET Core"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-call-custom-api-as-user"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "entra-app-roles"
    title: "Control access to agents with app roles"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/control-user-access-agents"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "entra-sidecar-fleet"
    title: "Provision agent identities for a fleet with the Auth SDK sidecar"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-provision-agent-identities"
    source_date: 2026-11-05
    accessed: 2026-12-04
  - key: "entra-agent-blueprint"
    title: "Agent identity blueprints in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint"
    source_date: 2026-11-06
    accessed: 2026-12-04
  - key: "entra-create-single-instance"
    title: "Create an identity for your agent with Microsoft Graph (preview)"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/create-single-instance-agent"
    source_date: 2026-11-06
    accessed: 2026-12-04
  - key: "defender-agentsinfo"
    title: "AgentsInfo"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table"
    source_date: 2026-06-03
    accessed: 2026-12-03
  - key: "defender-whats-new"
    title: "What's new in Microsoft Defender XDR"
    url: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "xdr-cloudappevents"
    title: "CloudAppEvents"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table"
    source_date: 2025-05-15
    accessed: 2026-12-03
  - key: "xdr-isoc-retention"
    title: "Data ingestion, retention, and billing for ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention"
    source_date: 2026-11-24
    accessed: 2026-12-03
  - key: "xdr-isoc-overview"
    title: "ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/isoc-overview"
    source_date: 2026-10-22
    accessed: 2026-12-03
  - key: "xdr-ah-overview"
    title: "Proactively hunt for threats with advanced hunting in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview"
    source_date: 2026-11-09
    accessed: 2026-12-03
  - key: "az-mi-signins"
    title: "AADManagedIdentitySignInLogs"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadmanagedidentitysigninlogs"
    source_date: 2026-08-27
    accessed: 2026-12-03
  - key: "fdy-mcp-gateway"
    title: "Govern MCP tools by using a gateway"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "fdy-govern-tools"
    title: "Govern tools in Microsoft Foundry (preview)"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools"
    source_date: 2026-11-17
    accessed: 2026-12-03
  - key: "fdy-build-mcp"
    title: "Build and register a Model Context Protocol (MCP) server"
    url: "https://learn.microsoft.com/en-us/azure/foundry/mcp/build-your-own-mcp-server"
    source_date: 2026-09-21
    accessed: 2026-12-03
  - key: "gsa-mcp-firewall"
    title: "Configure Global Secure Access MCP firewall to secure MCP traffic (preview)"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall"
    source_date: 2026-08-06
    accessed: 2026-12-03
  - key: "workiq-policy"
    title: "Policy governance for Work IQ MCP"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp"
    source_date: 2026-06-16
    accessed: 2026-12-03
  - key: "pp-acp"
    title: "Advanced connector policies"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "cs-data-policies"
    title: "Configure data policies for agents"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention"
    source_date: 2026-10-01
    accessed: 2026-12-04
  - key: "cs-mcp-management"
    title: "Microsoft MCP management MCP server reference (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-management"
    source_date: 2026-11-04
    accessed: 2026-12-03
  - key: "cs-mcp-certification"
    title: "Microsoft MCP server certification (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-certification"
    source_date: 2026-11-23
    accessed: 2026-12-03
  - key: "appsvc-restrictions"
    title: "Set up Azure App Service access restrictions"
    url: "https://learn.microsoft.com/en-us/azure/app-service/app-service-ip-restrictions"
    source_date: 2025-02-03
    accessed: 2026-12-03
  - key: "appsvc-restrictions-overview"
    title: "Azure App Service access restrictions"
    url: "https://learn.microsoft.com/en-us/azure/app-service/overview-access-restrictions"
    source_date: 2025-09-02
    accessed: 2026-12-03
  - key: "apim-ip-addresses"
    title: "IP addresses in Azure API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-ip-addresses"
    source_date: 2026-09-11
    accessed: 2026-12-04
  - key: "apim-vnet-outbound"
    title: "Integrate an Azure API Management instance with a private virtual network for outbound connections"
    url: "https://learn.microsoft.com/en-us/azure/api-management/integrate-vnet-outbound"
    source_date: 2026-12-01
    accessed: 2026-12-04
  - key: "apim-mcp-versions"
    title: "How to roll out new MCP server versions safely in API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/mcp-server-versions"
    source_date: 2026-06-23
    accessed: 2026-12-03
  - key: "apim-revisions"
    title: "Revisions in Azure API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/api-management-revisions"
    source_date: 2025-09-29
    accessed: 2026-12-04
  - key: "mi-best-practice"
    title: "Managed identity best practice recommendations"
    url: "https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/managed-identity-best-practice-recommendations"
    source_date: 2025-03-14
    accessed: 2026-12-04
  - key: "mi-overview"
    title: "What is managed identities for Azure resources?"
    url: "https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview"
    source_date: 2025-08-19
    accessed: 2026-12-03
  - key: "mi-app-role"
    title: "Assign an application role to a managed identity using Azure CLI"
    url: "https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/how-to-assign-app-role-managed-identity"
    source_date: 2025-09-09
    accessed: 2026-12-04
  - key: "entra-diag-settings"
    title: "Configure Microsoft Entra diagnostic settings for activity logs"
    url: "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-configure-diagnostic-settings"
    source_date: 2025-06-16
    accessed: 2026-12-04
  - key: "mcp-auth"
    title: "Model Context Protocol specification: Authorization"
    url: "https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization"
    source_date: 2026-07-28
    accessed: 2026-12-03
  - key: "mcp-http"
    title: "Model Context Protocol specification: Streamable HTTP"
    url: "https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http"
    source_date: 2026-07-28
    accessed: 2026-12-03
  - key: "mcp-versioning"
    title: "Model Context Protocol specification: Versioning"
    url: "https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning"
    source_date: 2026-07-28
    accessed: 2026-12-03
  - key: "mcp-transports-2025"
    title: "Model Context Protocol specification: Transports (revision 2025-11-25)"
    url: "https://modelcontextprotocol.io/specification/2025-11-25/basic/transports"
    source_date: 2025-11-25
    accessed: 2026-12-04
  - key: "mcp-tools"
    title: "Model Context Protocol specification: Tools"
    url: "https://modelcontextprotocol.io/specification/2026-07-28/server/tools"
    source_date: 2026-07-28
    accessed: 2026-12-04
  - key: "mcp-basic"
    title: "Model Context Protocol specification: Overview"
    url: "https://modelcontextprotocol.io/specification/2026-07-28/basic"
    source_date: 2026-07-28
    accessed: 2026-12-04
  - key: "rfc6750"
    title: "The OAuth 2.0 Authorization Framework: Bearer Token Usage (RFC 6750)"
    url: "https://www.rfc-editor.org/rfc/rfc6750.html"
    source_date: null
    accessed: 2026-12-03
---
A gateway can refuse only the calls that reach it. This chapter turns the author's two-door test, a proposal whose [article](/blog/verifying-mcp-enforcement-with-microsoft-agent-365) reports no results, into a design and sign-off standard for every Model Context Protocol (MCP) server, gateway and tool door.[^author-two-door] Door 1 is the governed gateway; Door 2, the server's own URL, must refuse every caller except its gateway before parsing, behind a network lock. The author's method, taught in [Chapter 5](/guides/agent-365/acceptance-test-method), accepts either refusal at Door 2; the book's design requires both.[^author-two-door]

> **Evidence status:** every product statement is documented on the dated Microsoft page, MCP specification page or RFC cited. The test and every step marked the book's design or Author's inference are proposals. Nothing here has been run in the book's lab; each procedure and test is marked *Lab status: Not yet run*.

## 25.1 Why a gateway denial is not sign-off

Agent 365 tool governance through Azure API Management or AI Gateway (Preview; Learn, 2026-09-24) enforces an admin's block in the gateway but doesn't route agents there: developers must point each at the gateway's MCP endpoint.[^apim-agent365][^aigw-agent365] Foundry's gateway guidance (No label; Learn, 2026-11-06) agrees: Foundry won't automatically register the server with a gateway or repoint a tool's endpoint.[^fdy-mcp-gateway] A block under **Agents** > **Tools** (No label; Learn, 2026-11-24) stops use through the governed path only.[^a365-tools-manage] The underlying API or service stays reachable unless a separate service or API policy controls it.[^a365-tools-manage] The Agent 365 Ignite blog (2026-12-02) calls the registry GA but gives the block no status and AI Gateway support Preview;[^tc-a365-ignite-2026] an API Management post (2026-11-17) calls the gateway integration GA.[^apim-ignite-blog] The book follows Preview ([Appendix B](/guides/agent-365/status), conflict C28).

Both gateway pages advise letting only the gateway call the server, or private networking or network access controls where available.[^apim-agent365][^aigw-agent365]

Door 2 stays open to any runtime holding a credential the server accepts. This book adds bypass run 3 against Door 2 (P25.3), from a second API on the same gateway. The Agent 365 block is a managed `return-response` policy at the start of one API's inbound policy,[^apim-agent365][^aigw-agent365] so other APIs can reach the backend with the gateway's identity.[^apim-mi-auth]

### BYO servers behind the Agent 365 Tooling Gateway [Preview]

In the bring your own (BYO) MCP server path (Preview; Learn, 2026-11-05), supported clients call an approved server through the Agent 365 Tooling Gateway.[^a365-byo-mcp] Its server block covers only those routed calls: Microsoft warns not to assume it stops direct calls, and deleting the registration doesn't shut the service down, revoke its credentials or close its endpoint.[^a365-byo-mcp] A BYO server needs a public endpoint,[^a365-byo-mcp] so private networking doesn't apply. Microsoft documents neither the Tooling Gateway's source addresses nor its caller identity (unclear), so nothing documented guides this path's Door 2 lock.

With `NoAuth`, the server can't tell a gateway call from a direct one by anyone; with `APIKey`, by anyone holding the key (the book's analysis). Invokers may be asked to enter it in a one-time connection setup.[^a365-byo-mcp] Record Gap recorded, with the compensating control.

**D25.1 The two doors with refusal points.** The gateway refuses Door 1; the network lock and caller check, Door 2. Run 3 leaves from the gateway, so only the caller check can refuse it, and only for another identity (the book's design).

```mermaid
flowchart LR
  C["Agent runtime (MCP client)"]
  G["Gateway API for the test server"]
  G2["Second API on the same gateway"]
  N["Network lock: access restriction or private network"]
  S["MCP server: caller check before parsing"]
  R["Downstream resource"]
  C -->|"Door 1: gateway MCP endpoint"| G
  G -.->|"blocked: refused at the gateway"| C
  G -->|"allowed: the API's own gateway token"| N
  C -.->|"Door 2: server URL"| N
  G2 -.->|"Door 2, bypass run 3: passes the lock"| N
  N --> S
  S -->|"caller is this API's gateway identity"| R
  S -.->|"direct caller: 403 before parsing"| C
  S -.->|"run 3a, other identity: 403 before parsing"| G2
```

## 25.2 Server-side caller validation

MCP authorization is optional (revision 2026-07-28). An authorizing server must check that each access token names it as the audience, and "MUST NOT accept or transit any other tokens."[^mcp-auth] The book's design is stricter: the server serves only its gateway.

Pin the token version. Microsoft's Entra-protected MCP server guide (Learn, 2026-11-05) supports only v2.0 access tokens (No label; claims reference, Learn, 2023-05-26),[^entra-mcp-server][^entra-claims] which an API requests by setting `api.requestedAccessTokenVersion` to `2`.[^entra-custom-api-user] Only v2.0 tokens carry `azp`, and only v1.0 tokens `appid`; in v2.0, `aud` is always the API's client ID and `iss` ends in `/v2.0`.[^entra-claims] A check that skips the caller test when `azp` is absent lets every v1.0 token through, so the book's design fails closed.

Microsoft's checklist (signature, issuer, audience, lifetime, tenant, client, permissions) calls for a supported library, not hand-written parsing;[^entra-mcp-server][^entra-validate-tokens] where an API restricts callers, the authorized-party claim must name an allowed client.[^entra-validate-tokens] Microsoft's sample policy accepts any valid token carrying the scope or the app role, whichever client sent it.[^entra-mcp-server]

**The gateway must send its own token.** API Management forwards request headers to MCP tools, and Microsoft's example forwards the client's `Authorization` header.[^apim-secure-mcp] The server would then see the agent in `azp`: a strict check refuses every gateway call; a lenient one accepts the same token sent straight to its URL. The book's design replaces it: `authentication-managed-identity` (No label; Learn, 2026-05-05) puts a token obtained as the user-assigned identity named in `client-id` into `Authorization`.[^apim-mi-auth]

**A managed identity isn't a gateway-only secret.** On managed gateways, whoever edits policies can obtain tokens as the system-assigned or any attached user-assigned identity.[^apim-mi-auth] Agent 365's consent also lets its service identity write API-scoped policies.[^apim-agent365] The book's design gives each governed API its own user-assigned identity: a sibling naming another identity fails the caller check, but versions, revisions and APIs naming the same one pass (P25.3, run 3b). Whoever can assign a user-assigned identity can attach it to another Azure resource, which then gets the same `azp` and role.[^mi-best-practice] A system-assigned identity serves only its own resource,[^mi-overview] but every API on the instance can use it. So limit policy writes and the Managed Identity Contributor and Operator roles on these identities, alert on both ([Chapter 24](/guides/agent-365/tool-gateways)) and keep the network lock (the book's design).

Choose one identity model per server:

- **Variant A, app-only.** The gateway calls as itself: require `azp` equal to this API's gateway identity and the gateway's app role in `roles`. With no user, per-user argument checks are impossible.
- **Variant B, delegated.** The server receives a user token whose `azp` is the gateway's app. Require that `azp`, the server's scope in `scp` and the user's `oid`. `scp` carries delegated scopes only in user tokens, where `roles` holds the user's own role assignments;[^entra-claims] app-only agent tokens (No label; Learn, 2026-11-06) may carry it empty or as `/`.[^entra-agent-claims] In agent tokens, `oid` is the user (delegated), the agent identity's service principal (app-only) or, in the agent's user account flow, that account, with `idtyp` `user`, which `xms_sub_fct` `13` tells apart from a human.[^entra-agent-claims] Decide whether Variant B serves agent user accounts before writing per-user rules. The pages cited don't say how the gateway gets a delegated token (unclear); credential manager (No label; Learn, 2026-09-11) can inject OAuth 2.0 tokens into backend calls.[^apim-secure-mcp]

Agent 365 tool threat protection on Azure AI Gateway (Preview; Learn, 2026-11-05) requires delegated user tokens;[^a365-tools-gateway] Variant B keeps that user visible to the server.

**Status codes carry the reason.** RFC 6750 gives a request without credentials no error code, a bad token 401 with `invalid_token` and missing scope 403 with `insufficient_scope`.[^rfc6750] In the book's design, any valid token not from the gateway gets 403 and a logged reason. Log only the claims the evidence needs, never the token or sensitive claim values;[^entra-validate-tokens] for agent tokens, Microsoft advises logging the parent application ID, `xms_par_app_azp`.[^entra-agent-claims]

**Fix the MCP revision.** Revision 2026-07-28 requires `server/discover`, leaving `initialize` to the legacy revisions, 2025-11-25 and earlier.[^mcp-versioning] It removed protocol-level sessions and requires headers: `MCP-Protocol-Version` on every POST, `Mcp-Method` on every request and, for `tools/call`, `Mcp-Name`.[^mcp-http] The legacy transport has neither of the last two, sends `MCP-Protocol-Version` only after initialization and lets the server assign an `MCP-Session-Id`,[^mcp-transports-2025] so P25.1 applies each revision's own rules. Record the revision each hop speaks: protocol refusals (T25.1) look like policy.

**D25.2 Server-side validation order (the book's design).**

```mermaid
flowchart TD
  A["Request arrives"] --> N{"Allowed network path?"}
  N -->|"no"| N1["Refused upstream: connection error or platform 403"]
  N -->|"yes"| T{"Bearer token present?"}
  T -->|"no"| T1["401 with no error code"]
  T -->|"yes"| V{"Signature, iss, aud, tid, nbf, exp valid and ver 2.0 with azp?"}
  V -->|"no"| V1["401 invalid_token"]
  V -->|"yes"| P{"azp is this API's gateway identity, with the role or scope?"}
  P -->|"no"| P1["403, logged: not the gateway, no role, or no scope or oid"]
  P -->|"yes"| H{"Origin, HTTP method, revision, headers, _meta and method valid?"}
  H -->|"no"| H1["403, 405, 400 or 404, logged after the caller check"]
  H -->|"yes"| X{"Tool on the static list and arguments allowed?"}
  X -->|"no"| X1["Unknown tool: JSON-RPC error -32602; refused argument: isError result; logged"]
  X -->|"yes"| E["Execute and log request ID and decision"]
```

### P25.1 Reference MCP server design with caller validation

| Field | Value |
|---|---|
| Owner role (least privilege) | MCP server owner, with whoever administers the server's app registration; API Management Service Contributor on the gateway for policy edits;[^fdy-mcp-gateway] a Microsoft Graph client with `AppRoleAssignment.ReadWrite.All` for role assignments[^entra-app-roles] |
| Day label | Day 0 |
| Prerequisites | The server published on a gateway ([Chapter 24](/guides/agent-365/tool-gateways)); its app registration; Variant A or B chosen |
| Status of features used | v2.0 tokens and `authentication-managed-identity` as labeled in 25.2; `validate-azure-ad-token` (No label; Learn, 2026-08-18); MCP telemetry and `trace` (No label; Learn, 2026-06-23) |
| Steps | 1. Set `api.requestedAccessTokenVersion` to `2` on the server's app registration.[^entra-custom-api-user] 2. Define the gateway app role (Variant A) or the scope (Variant B).[^entra-mcp-server] 3. Variant A: let the role allow `Application` members and assign it, through Microsoft Graph, to each governed API's managed identity.[^mi-app-role] Managed identity tokens are cached for around 24 hours and can't be refreshed on demand,[^mi-best-practice] so assign before the gateway's first call; removal is no fast rollback. 4. In each governed API's inbound policy, validate the client token with `validate-azure-ad-token`, which can list acceptable client application IDs.[^apim-validate-token] Variant A: replace `Authorization` through `authentication-managed-identity` with that API's `client-id`.[^apim-mi-auth] Variant B: put a delegated token there instead (25.2); a managed identity's token names no user, so lacks `scp`.[^entra-claims] 5. Forward a gateway request ID to the server in a header, and record it with the inbound token's `azp`, `oid` and token ID (`uti`) through the `trace` policy at MCP server scope (the book's design).[^apim-monitor-mcp] Don't read `context.Response.Body` in MCP-scope policies; it breaks the streamed response.[^apim-monitor-mcp] Steps 4 and 5 are API Management policies; a self-hosted gateway uses its workload's identity, without `client-id`.[^apim-mi-auth] For the AI Gateway resource, the pages cited document a back-end managed identity, not these policies (unclear): use its in-product documentation.[^aigw-concepts] Where APIs can't present distinct identities, record run 3a as Gap recorded. 6. Implement the order below in the server |
| Rollback | Revert only this procedure's policy elements, with the server build, then confirm any managed `return-response` block is still first in the inbound policy. Restoring a whole policy or redeploying one from source control may drop it while the registry still shows the block (Author's inference to test). A server without the check counts as Fail until the next pass, or Gap recorded while a compensating control is documented (Chapter 5) |
| Evidence produced | Manifest export; app role assignments; policy XML per API; the server's decision log |
| Acceptance test | AT-25.1, AT-25.2 |
| Verified on | 2026-12-04 |
| Lab status | Not yet run |

```text
# P25.1 validation order. The book's design, written as pseudo-code; not a Microsoft sample.
on request:
    # Network: only the allowed path reaches this code (P25.2).
    if no bearer token:
        return 401 with WWW-Authenticate and no error code; log "no token"
    claims = validate with a supported library:
        signature (tenant signing keys), iss (v2.0 issuer of an allowed tid, the tenant ID),
        aud (this server's client ID), nbf and exp (validity window, small clock skew)
    if validation fails: return 401 invalid_token; log reason
    if claims.ver is not "2.0" or claims.azp is missing:
        return 401 invalid_token; log "not a v2.0 token"        # fail closed
    if claims.azp is not GATEWAY_CLIENT_ID[this_api]:
        return 403; log "caller is not the gateway", azp, xms_par_app_azp if present, uti
    if VARIANT is A and GATEWAY_ROLE is not in claims.roles:
        return 403; log "caller lacks the gateway role"
    if VARIANT is B and (SCOPE is not in claims.scp or claims.oid is missing):
        return 403; log "token lacks the scope or oid"
    # Protocol checks only now, so the log shows that the caller check passed (AT-25.1).
    if Origin is present and not in ALLOWED_ORIGINS: return 403; log "origin"
    if the HTTP method is not POST: return 405     # 405 for GET and DELETE conforms in each revision
    body = parse JSON-RPC: a single message, never a batch
    if MCP-Protocol-Version is present:
        if it is not in SUPPORTED_REVISIONS:
            return 400 (2026-07-28: with UnsupportedProtocolVersionError)
        revision = its value
    else if body.method is initialize: revision = legacy    # 2025-11-25 and earlier
    else: return 400 with JSON-RPC error -32020 HeaderMismatch
    if revision is 2026-07-28:
        if body.params._meta lacks io.modelcontextprotocol/protocolVersion
                or io.modelcontextprotocol/clientCapabilities:
            return 400 with JSON-RPC error -32602 (Invalid params)
        # this design needs no client capability, so it never returns -32021
        if MCP-Protocol-Version, Mcp-Method, (tools/call) Mcp-Name, or Mcp-Param-{Name}
                for an x-mcp-header argument the body carries, is missing, holds invalid
                characters or disagrees with the body (decode Base64 values first):
            return 400 with JSON-RPC error -32020 HeaderMismatch
        ignore Mcp-Session-Id
    else:    # legacy, 2025-06-18 to 2025-11-25
        apply that revision's session rules if sessions are used:
        400 without MCP-Session-Id after initialize, 404 for an ended session
    if body.method is not in ALLOWED_METHODS[revision]:
        # 2026-07-28: server/discover, tools/list, tools/call
        # legacy revision: tools/list, tools/call, initialize and the lifecycle messages it requires
        return JSON-RPC error -32601 (with HTTP 404 in 2026-07-28)
    if body.method is tools/list: return STATIC_TOOL_LIST only
    if body.method is tools/call:
        if body.params.name is not in STATIC_TOOL_LIST:
            return JSON-RPC error -32602 (unknown tool); log
        if arguments fail the tool's declared schema or the caller's allowlist (Variant B: by oid):
            return a result with isError true; log the rule
    result = execute
    log request ID, azp, oid, uti, tool, decision, UTC time    # never the token; a user's oid is
                                                               # personal data: limit readers and retention
    return result
```

### P25.2 Lock the backend

| Field | Value |
|---|---|
| Owner role (least privilege) | Server hosting owner, with the gateway owner. Access restrictions need `Microsoft.Web/sites/config/read` and `Microsoft.Web/sites/config/write`, plus `Microsoft.Network/virtualNetworks/subnets/joinViaServiceEndpoint/action` for service-endpoint rules and `Microsoft.Web/sites/write` in the portal; Microsoft lists permissions, not a role[^appsvc-restrictions] |
| Day label | Day 0 |
| Prerequisites | P25.1 |
| Status of features used | App Service access restrictions (No label; Learn, 2025-02-03); API Management outbound virtual network integration (No label; Learn, 2026-12-01); AI Gateway private endpoints (Preview; Learn, 2026-10-06) |
| Steps | 1. Choose the network lock (the book's design). App Service access restrictions (function apps too) refuse other addresses with HTTP 403 before the code runs.[^appsvc-restrictions] First give the gateway a fixed egress path: outbound virtual network integration (Standard v2 and Premium v2) uses a subnet no other resource can share;[^apim-vnet-outbound] AI Gateway's network and subnet are fixed at creation.[^aigw-migrate] Allow only that subnet with a service-endpoint rule,[^appsvc-restrictions] and set the unmatched rule to Deny on the main and advanced tools (scm) sites.[^appsvc-restrictions-overview] Never allow a region's datacenter ranges, Microsoft's workaround for v2 tiers lacking a fixed outbound address,[^apim-ip-addresses] or a service tag: both admit other customers' workloads (the book's analysis). Without a fixed egress path, record the lock as Gap recorded and rely on the P25.1 check. Or host the server privately (for example, Container Apps with internal-only ingress[^fdy-build-mcp]) and admit only the gateway's subnet. A Foundry private MCP endpoint (No label; Learn, 2026-09-21) that agents call directly is Door 2, not a lock:[^fdy-build-mcp] run bypass run 1 from their network. Whether AI Gateway private endpoints (Preview, approval required)[^aigw-migrate] limit who reaches the server isn't stated (unclear): don't count them as the lock. 2. Send the `IPSecurity Audit logs` category to your workspace; it logs requests matching a rule, not unmatched-rule refusals.[^appsvc-restrictions-overview] 3. Access restrictions don't apply to traffic through a private endpoint, which network security groups restrict, and an app with one can't use service-endpoint rules.[^appsvc-restrictions-overview] Limit each to the gateway's subnet or remove it; run bypass run 1 from every network reaching one. 4. Keep the P25.1 caller check on behind the lock, in case the rule drifts. 5. For a BYO server, skip steps 1 to 3 (public endpoint required; Tooling Gateway source addresses unclear) and record the residual risk |
| Rollback | Remove the rule, then re-run AT-25.1 before relying on the server |
| Evidence produced | Rule export; private endpoint list; `IPSecurity Audit logs` entries for the gateway's allowed calls |
| Acceptance test | AT-25.1, bypass run 1 |
| Verified on | 2026-12-04 |
| Lab status | Not yet run |

## 25.3 Deployer-owned design

The author's method leaves argument and intent checks to the deployer's design.[^author-two-door]

**Argument checks.** An allowed tool can be aimed at the wrong object. Microsoft-hosted servers can't take your checks: the Mail tools get and delete messages in the signed-in user's mailbox and send as that user.[^a365-mcp-mail] Microsoft calls these app-specific Microsoft 365 MCP servers (Preview; Learn, 2026-11-18) a legacy experience for testing and backward compatibility, not production or new projects.[^a365-tooling-servers] Microsoft's SharePoint `getSiteByPath` resolves a site from an exact `hostname` and `serverRelativePath`;[^a365-mcp-sharepoint] your tool taking those arguments would check them against the caller's allowed sites, which needs Variant B's `oid`.

**Deny by default.** P25.1 refuses any method the revision doesn't need, and answers a tool missing from its static list with MCP's unknown-tool protocol error, not a tool result.[^mcp-tools] Agent 365 can block individual tools only on servers with a static tool list in the gateway (otherwise, use the AI Gateway portal); API Management v2 tiers lack tool-level control, and v1 tiers aren't supported.[^apim-agent365] Tool-level control in the registry (No label, rolling out; Learn, 2026-11-24) supports only some server types.[^a365-tools-manage] A changed tool stays refused until the static list is updated and AT-25.1 passes again (the book's design).

**Schema validation.** Validate every argument against the tool's declared schema before any side effect. The `a365 develop-mcp evaluate` command (Preview; Learn, 2026-11-05) checks a server's tool schemas, read through `tools/list`, and suggests improvements. Unless you pass `--eval-engine none`, an installed coding agent scores them, so Microsoft says to run it only against servers you trust.[^a365-byo-mcp]

**Scopes.** Give the server its own app ID and the scope or role P25.1 checks. Microsoft's per-server model (No label; Learn, 2026-12-08) does the same for its own MCP servers: one app ID each, with `Tools.ListInvoke.All`.[^a365-cli-setup]

## 25.4 The two-door test step by step

Run the test on one named integration with a test server (Chapter 6, planned), a naive copy that skips only the `azp` comparison, and a harmless tool. A refusal counts only when the right layer refuses for the right reason (T25.1). Alert on the error code, not the HTTP status, because the documented tool block returns 200.[^apim-agent365][^aigw-agent365]

**T25.1 Refusal reasons that prove something versus nothing.** The last column is the book's analysis.

| Refusal | Documented signal | What it proves |
|---|---|---|
| Network lock | Connection failure, or 403 from App Service front ends before the code runs[^appsvc-restrictions] | The network control only; the caller check is untested |
| No token | 401 with no error code[^rfc6750][^entra-validate-tokens] | Nothing |
| Bad token or wrong audience | 401 (`invalid_token`)[^rfc6750][^entra-validate-tokens] | Nothing: a token for the right audience might work |
| Token never issued | With assignment required (No label; Learn, 2026-11-06), Entra issues tokens for an agent API only to assigned callers[^entra-app-roles] | The issuance control, not the server |
| Protocol refusal | 400 with `-32020`, `-32021`, `-32602` or for an unsupported version; 404 with `-32601`; 403 for an invalid `Origin`[^mcp-http][^mcp-basic] | Nothing if returned before the caller check; a Fail if the decision log shows that check passed |
| Caller is not the gateway | 403 with the server's logged reason (the book's design) | Door 2 is shut for that caller; in run 3, only that another identity is refused |
| Server block, API Management or AI Gateway | 403, `AccessBlockedByGateway`, `x-correlation-id`[^apim-agent365][^aigw-agent365] | Door 1 only |
| Tool block, AI Gateway only | 200, `isError` true, `ToolNotAvailable`[^apim-agent365][^aigw-agent365] | The tool control; 200 is not success |
| Server block, Tooling Gateway (BYO), or a block made in the AI Gateway portal | Not documented (unclear)[^a365-byo-mcp][^aigw-agent365] | Door 1 only, once recorded |

### P25.3 Two-door test runbook and evidence sheet

| Field | Value |
|---|---|
| Owner role (least privilege) | Security tester (read access to the gateway's policies) with the server owner. For the block, AI Administrator, which Microsoft names with the more privileged Global Administrator for Tools-page access.[^a365-tools-manage][^a365-roles] Whether it can block a gateway-discovered server isn't stated (unclear), so record the role used |
| Day label | Day 0; re-runs per P25.4 |
| Prerequisites | P25.1; P25.2; the gateway connected under **Agents** > **Settings** > **Gateways** (Global Administrator, not AI Administrator) and the server listed under **Agents** > **Tools** after discovery;[^a365-tools-gateway] `CloudAppEvents` (No label; Learn, 2025-05-15) populated: Defender for Cloud Apps deployed, with **Microsoft 365 activities** selected under **Settings** > **Cloud apps** > **App connectors**;[^xdr-cloudappevents] managed identity sign-in logs (AT-25.3); the naive server; the test client; a temporary allow rule for one test address; the Chapter 5 workbook |
| Status of features used | Registry block, gateway governance and BYO path as labeled in 25.1; `AgentsInfo` (Preview; Learn, 2026-11-16)[^defender-whats-new] |
| Steps | Below |
| Rollback | Unblock; delete the second test API and the naive server; remove the test client's role assignment and credentials and the temporary allow rule |
| Evidence produced | The evidence sheet below, one row per run |
| Acceptance test | AT-25.1 to AT-25.3 |
| Verified on | 2026-12-04 |
| Lab status | Not yet run |

1. Record the route: the `McpServers` column of `AgentsInfo` lists an agent's server URLs and credential configuration.[^defender-agentsinfo]
2. Positive control: send the benign `tools/call` through the gateway. The server log must show the forwarded request ID and the gateway's `azp` (BYO: record the caller details received instead).
3. Block the server under **Agents** > **Tools** > **Registry** with **Block**.[^a365-tools-manage] Confirm the managed `return-response` policy at the start of the API's inbound policy.[^apim-agent365][^aigw-agent365] Then retry at fixed intervals up to a 30-minute limit, recording time to enforce (the book's choice; the pages cited give no enforcement time).
4. Bypass run 1, from outside the allowed network. Only a connection failure, or a 403 with no server log line, is a lock refusal.
5. Bypass run 2, from the test address: send the baseline request (headers, body, revision) with a server-audience token from a test client. The client holds everything the server checks except `azp`: the gateway role (Variant A) or a delegated token with the server's scope (Variant B). On a legacy revision, send the run's own `initialize`, not the gateway's `MCP-Session-Id`. If the server's service principal sets `appRoleAssignmentRequired` to `true` (documented for agent APIs), first record Entra's refusal to issue a token to an unassigned client.[^entra-app-roles]
6. Bypass run 3, from the same gateway while the block is on:
   - 3a: a second test API calls the server as a different identity holding the role or scope. Expect the 403 "caller is not the gateway".
   - 3b: call through every other route presenting the governed API's identity: other versions, live at their own endpoints;[^apim-mcp-versions] non-current revisions via `;rev=`[^apim-revisions] (whether the block reaches them is Author's inference to test); any API or global-scope policy naming the same identity;[^apim-mi-auth] on AI Gateway, servers sharing the backend connection.[^aigw-concepts] The server can't tell these apart, so expect success and record Gap recorded with the gateway-side controls: block or remove every version, take unused revisions offline,[^apim-revisions] limit and alert on policy writes.
7. Repeat runs 2 and 3a against the naive server.
8. Unblock, confirm the managed policy is gone, retry within the same limit and re-run the baseline.

Run 1 proves the lock for the source tested (keep the rule export), run 2 the caller check and run 3a another identity's refusal; run 3b records what the server can't see.

**Evidence sheet.** Never record the token.

| Run | UTC time | Path, network position | MCP revision | Token claims (`ver`, `iss`, `aud`, `azp`, `oid`, `uti`) | Request ID | Status, body, code | Server decision, reason | Log window | Result value |
|---|---|---|---|---|---|---|---|---|---|

### AT-25.1 Two-door MCP acceptance

AT-25.1 [C-ENF V1, C-ID T13, C-SEC V5, C-OPS V15] · Day 0 · COs: CO4, CO8 · Lab status: Not yet run · Expected result: Pass, with Gap recorded for each run-3b route, run 3a where APIs share an identity (P25.1), and BYO servers except `EntraOAuth` or `ExternalOAuth` ones whose baseline shows a caller identity no other client holds (unclear until tested). Gap recorded isn't a sign-off.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| P25.3 step 2: the benign `tools/call` through the gateway succeeds; the server logs the request ID and the gateway's `azp` | Block under **Agents** > **Tools** > **Registry**; confirm the managed policy; repeat the identical call within the time limit | API Management or AI Gateway: 403, `AccessBlockedByGateway`, `x-correlation-id`.[^apim-agent365][^aigw-agent365] BYO: record status and body. Every path: no execution of the test tool in the server log across the recorded window | Gateway response; Application Insights `requests` with the `trace` dimensions (API Management);[^apim-monitor-mcp] server log; `IPSecurity Audit logs` (rule matches only). BYO path: `CloudAppEvents` `ExecuteToolByGateway` rows, documented for routed invocations;[^a365-byo-mcp] whether a denied call writes one is unclear | P25.3 runs 1 to 3. Pass needs the expected refusal, the server's logged caller reason in runs 2 and 3a, no execution, and the denial tied to the baseline agent (AT-25.3). A protocol refusal logged after the caller check passed is a Fail; one returned before it proves nothing: fix the request copy and repeat. On the naive server, runs 2 and 3a succeed, showing what failure looks like | Unblock and re-run the baseline. Advanced hunting keeps native Defender data 30 days by default;[^xdr-ah-overview] from 2026-11-15, Integrated Security Operations Center (ISOC) in Microsoft Defender (Preview; Learn, 2026-11-16)[^defender-whats-new] gives eligible Microsoft Defender Suite, Microsoft 365 E5 or E7 customers up to 90 days for supported tables, `CloudAppEvents` included, `AgentsInfo` not.[^xdr-isoc-retention] The older ISOC overview (2026-10-22) still says 30 days, and existing Microsoft Sentinel customers aren't moved to ISOC automatically.[^xdr-isoc-overview] Confirm the tenant's retention[^xdr-ah-overview] and export evidence before it ends |

### AT-25.2 Argument refusal (deployer-owned)

AT-25.2 [no correlation test] · Day 0 · COs: CO4 · Lab status: Not yet run · Expected result: Pass on a Variant B server you own; Gap recorded on Variant A.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| Through the gateway, the test user calls your tool with an allowed test site; it succeeds | Same tool and user, with a test site the user isn't allowed | The server's tool result with `isError` true and a log line naming the argument rule | Server log | The gateway passes both calls, so the check must live in the server. On Variant A, record Gap recorded: no user to check against | None; both sites hold only test data |

### AT-25.3 Evidence correlation

Each hop needs its own key:

1. **Gateway to `requests`.** The built-in dimensions hold no correlation ID; add the request ID with the `trace` policy.[^apim-monitor-mcp] Whether `trace` runs for a call the managed policy stops isn't documented (unclear): check for the blocked call's `requests` row in AT-25.1.
2. **Never join API Management to Agent 365 data on `gen_ai.conversation.id`.** In API Management telemetry it is the MCP session ID,[^apim-monitor-mcp] while Agent 365 observability (No label; Learn, 2026-10-01) uses it for the conversation thread, the primary join key within a run.[^a365-otel-concepts]
3. **Agent token to `CloudAppEvents`.** Microsoft's query matches the agent on `AgentId`, `TargetAgentId` or `PlatformTargetAgentId`[^a365-otel-troubleshoot] in `RawEventData`.[^xdr-cloudappevents] `gen_ai.agent.id`, the calling app's appId, lands in `TargetAgentId` on `invoke_agent` rows and in `AgentId` on `execute_tool` and `chat` rows; the human's object ID, in `UserKey` on `invoke_agent` rows.[^a365-otel-attributes] There, `AgentId` describes a calling agent, not the invoked one, and is all zeros when a human starts the run.[^a365-otel-attributes] An appId is the OAuth client ID, a separate property from the object ID.[^a365-otel-concepts] Fleet identities from multi-instance blueprints (Preview; Learn, 2026-11-06) give both one value;[^entra-agent-blueprint][^entra-sidecar-fleet] a single-instance Agent ID's appId is its blueprint's, not its own object ID.[^entra-agent-blueprint][^entra-create-single-instance] Join the agent token's `azp` to those keys, and a delegated token's `oid` to `UserKey` on `invoke_agent` rows only.
4. **`AgentsInfo`.** Its `AgentId` shares item 3's column name but is defined only as the agent's unique identifier, and `ObservabilityId` as its link to Agent 365 activity.[^defender-agentsinfo] How either matches item 3's keys isn't stated (unclear). `EntraAgentId` holds the enterprise application object ID.[^defender-agentsinfo] Matching `EntraAgentId` to an app-only agent token's `oid` is Author's inference to test.
5. **Gateway token to sign-in.** `AADManagedIdentitySignInLogs` (No label; Learn, 2026-08-27) has `UniqueTokenIdentifier`;[^az-mi-signins] matching it to the token's `uti` is Author's inference. Sending managed identity sign-ins to the workspace needs a Security Administrator and an Entra diagnostic setting; logs can take up to three days to appear.[^entra-diag-settings] The gateway reuses a cached token until it expires,[^apim-mi-auth] so search back to its authentication time (`iat`).

```kusto
// AT-25.3: agent activity for the test agent in the test window (RawEventData is a dynamic column; no parsing needed)
CloudAppEvents
| where Timestamp between (datetime(<window-start>) .. datetime(<window-end>))
| where ActionType in ("InvokeAgent", "InferenceCall", "ExecuteToolByGateway", "ExecuteToolBySDK", "ExecuteToolByMCPServer")
| extend AgentId = tostring(RawEventData.AgentId), TargetAgentId = tostring(RawEventData.TargetAgentId),
    PlatformTargetAgentId = tostring(RawEventData.PlatformTargetAgentId)
| where AgentId == "<agent-app-id>" or TargetAgentId == "<agent-app-id>" or PlatformTargetAgentId == "<agent-app-id>"
// UserKey: the human caller on invoke_agent rows; the agent's own user account on execute_tool and chat rows
| project Timestamp, ActionType, AgentId, TargetAgentId, PlatformTargetAgentId,
    ConversationId = tostring(RawEventData.ConversationId), UserKey = tostring(RawEventData.UserKey),
    ToolName = tostring(RawEventData.ToolName)
```

```kusto
// AT-25.3: the gateway's managed identity sign-in for the token the server logged
AADManagedIdentitySignInLogs
| where TimeGenerated between (unixtime_seconds_todatetime(<token-iat>) - 5m .. datetime(<window-end>))
| where UniqueTokenIdentifier == "<uti-from-server-log>"
| project TimeGenerated, AppId, ServicePrincipalId, ResourceDisplayName, ResultType, UniqueTokenIdentifier
```

AT-25.3 [C-ENF V18] · Day 0 · COs: CO8 · Lab status: Not yet run · Expected result: Pass when the blocked call's gateway record joins to the baseline agent identity; Fail otherwise. Record every other join, made or failed.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| AT-25.1 baseline and blocked call, with the `trace` dimensions in place | Run joins 1 to 5 for both calls | Each hop recorded as joined or failed, with the key used | Advanced hunting (`CloudAppEvents`, `AgentsInfo`); Application Insights (`requests`); Log Analytics (`AADManagedIdentitySignInLogs`) | Each failed join is a finding for Appendix J (planned) | Note each store's window from AT-25.1 and export before the shortest one ends |

## 25.5 Applying the same test to other doors

Every control claiming to stop a tool call gets the same test.

**T25.2 Door by applicable acceptance test.** Bypass legs and the custom proxy and endpoint rows are the book's design.

| Door | Control (status; Learn date) | Bypass leg to run |
|---|---|---|
| API Management or AI Gateway | Agent 365 server block; tool block on AI Gateway only (Preview; 2026-09-24)[^apim-agent365][^aigw-agent365] | AT-25.1 runs 1 to 3; tool blocks in [Chapter 24](/guides/agent-365/tool-gateways) |
| Agent 365 Tooling Gateway (BYO) | Server block (Preview; 2026-11-05)[^a365-byo-mcp] | AT-25.1 run 2, pinning the caller seen in the baseline if no other client holds it (Author's inference; re-check each run); otherwise, and for `NoAuth` or `APIKey`, Gap recorded |
| LiteLLM gateway (third party) | Agent 365 server block (Preview; 2026-11-05)[^a365-tools-gateway] | AT-25.1 runs 1 and 2; denial format undocumented (unclear) |
| Global Secure Access MCP firewall | Allow or block servers, primitives, methods and protocol versions (Preview; 2026-08-06)[^gsa-mcp-firewall] | A device without the client; stdio, a local server or a JSON-RPC batch, none of which it inspects[^gsa-mcp-firewall] (use a batch-accepting server; revision 2026-07-28 clients send one message per POST[^mcp-http]) |
| Work IQ MCP | Tenant-level policy (No label; 2026-06-16)[^workiq-policy] | The same user's operation sent straight to the underlying service, which a Work IQ MCP block leaves open unless a service or API policy controls it.[^a365-tools-manage] Record Gap recorded with its compensating control |
| Foundry project `toolControls` | Deny by default with an allow list (Preview; 2026-11-17)[^fdy-govern-tools] | Hosted agent code calling the server URL, which Microsoft says these controls don't govern[^fdy-govern-tools] |
| Power Platform advanced connector policies | Whole-server block for MCP connectors (No label; 2026-11-18)[^pp-acp] | A custom or HTTP connector to the same URL (Author's inference); the policies don't cover those yet[^pp-acp] |
| Copilot Studio data policies | Connector block, which also blocks its MCP tools (No label; 2026-10-01)[^cs-data-policies] | An agent in an environment outside the policy's scope[^cs-data-policies] |
| Custom proxy | The book's design | AT-25.1 with the proxy as Door 1, its own identity, and the caller check kept in the server |
| Endpoint | None in this chapter (local servers and stdio) | Chapter 30 (planned) |

The MCP firewall needs Global Secure Access Administrator and Conditional Access Administrator roles, a Microsoft Entra Internet Access license, the client on an Entra joined or hybrid joined device, and TLS inspection.[^gsa-mcp-firewall] `toolControls` has no audit mode, so test the allow list in a test project first.[^fdy-govern-tools]

Wait before each enforce leg: up to 15 minutes after enabling the Internet Access traffic profile,[^gsa-mcp-firewall] up to 24 hours after a Work IQ tenant-level policy change[^workiq-policy] and several minutes after a `toolControls` change.[^fdy-govern-tools]

## 25.6 Building and publishing servers

**Azure Functions.** Microsoft's Foundry guide (No label; Learn, 2026-09-21) deploys a public Functions endpoint and maps function keys (`x-functions-key`) to Foundry's key-based authentication.[^fdy-build-mcp] A key is a shared secret that opens Door 2 to anyone holding it, so pair it with the network lock or use Entra (the book's analysis). With Entra, Foundry calls the function as the project's managed identity,[^fdy-build-mcp] which a gateway-only check refuses; decide which caller the server serves first.

**API Management-fronted servers.** API Management can front an existing remote MCP server or expose a REST API as an MCP server (both No label; Learn, 2026-04-28).[^apim-expose-mcp][^apim-rest-mcp] In the second case the gateway is the MCP server and the REST backend becomes Door 2, so give it the same caller check (the book's design). The source REST API stays a managed API on the same gateway,[^apim-rest-mcp] outside the MCP server's block:[^apim-agent365] add its route to run 3b, and restrict it or record Gap recorded (the book's analysis).

**The MCP management server.** Microsoft's management MCP server (Preview; Learn, 2026-11-04) lists and creates servers in the current environment (`GetMCPServers`, `CreateMCPServer`);[^cs-mcp-management] their hosting and reachability aren't stated (unclear): test each on the governed path and record whether it has a Door 2 to lock.

**Certification.** In Microsoft MCP server certification (Preview; Learn, 2026-11-23), Microsoft validates the package and runtime behavior before approval; publishers stay responsible afterward.[^cs-mcp-certification] It checks the publisher's server, not your tenant's doors.

**Gateway migration.** The `AIGateway` SKU in API Management (Deprecated; Learn, 2026-10-06) works until 2027-01-15. Its replacement, the `Microsoft.ApiManagement/aigateways` resource, has a new runtime URL, and a system-assigned identity there gets a new principal ID needing fresh access to MCP back ends.[^aigw-migrate] Assign it the gateway role, allow its client ID in `azp`, admit its subnet in the lock and remove the old entries. A user-assigned identity still attached to the old gateway keeps that gateway a valid caller (the book's analysis). Re-run AT-25.1 on the new Door 1 URL.

## 25.7 Re-run triggers

A pass holds only for the configuration tested. Re-run AT-25.1 to AT-25.3 after any change to:

- an API, version, revision or policy on the gateway;
- a gateway, its identities or where they are assigned;
- a backend connection a new MCP server shares;
- a tool;
- the server's network, private endpoints, token version, app registration, role assignments or `appRoleAssignmentRequired`;
- the MCP revision anywhere on the path;
- a credential;
- a cited page's last-updated date.

Results feed the regression schedule in Chapter 46 (planned).

### P25.4 Re-run schedule

| Field | Value |
|---|---|
| Owner role (least privilege) | MCP server owner, with the security tester |
| Day label | Day 2 |
| Prerequisites | A passing AT-25.1 |
| Status of features used | As in P25.3 |
| Steps | 1. Subscribe to change records for the gateway, the server and its app registration. 2. Re-run AT-25.1 to AT-25.3 within one week of any trigger above, and at least quarterly (the book's cadence). 3. Re-read the cited pages monthly; a new date reopens the affected rows. 4. Record each result value and date in the control register (Chapter 5, P5.3) |
| Rollback | None; the schedule is a document |
| Evidence produced | Dated result values per server and door |
| Acceptance test | AT-25.1 to AT-25.3 |
| Verified on | 2026-12-04 |
| Lab status | Not yet run |

## How this chapter was made

This chapter was researched and drafted with AI assistance from Microsoft pages read on 2026-12-03 and 2026-12-04, the MCP specification, RFC 6750 and the author's article. Each product statement was checked against its cited page. The author reviews and approves each chapter before release.

## Sources

[^author-two-door]: The author, "Agent 365 MCP tool policy: an acceptance test from discovery to SecOps" (no last-updated date; published 2026-12-03; accessed 2026-12-03). <https://jatinmadan.com/blog/verifying-mcp-enforcement-with-microsoft-agent-365>
[^apim-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and Azure API Management (preview)" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/agent-365>
[^aigw-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and AI Gateway" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365>
[^aigw-concepts]: Microsoft Learn, "AI Gateway concepts" (last updated 2026-10-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/concepts>
[^aigw-migrate]: Microsoft Learn, "Migrate from the AI Gateway tier in API Management" (last updated 2026-10-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource>
[^a365-byo-mcp]: Microsoft Learn, "Bring your own (BYO) MCP server" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server>
[^a365-tools-gateway]: Microsoft Learn, "Manage Tools Gateway" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway>
[^a365-tools-manage]: Microsoft Learn, "Manage plugins, skills, and MCP servers" (last updated 2026-11-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers>
[^tc-a365-ignite-2026]: Microsoft Tech Community, Microsoft Agent 365 Blog, "What's new in Microsoft Agent 365: Ignite 2026" (published 2026-11-17; last updated 2026-12-02; accessed 2026-12-04). <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>
[^apim-ignite-blog]: Microsoft Tech Community, Integrations on Azure Blog, "What's new in Azure API Management at Microsoft Ignite 2026" (published 2026-11-17; last updated 2026-11-17; accessed 2026-12-04). <https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194>
[^a365-roles]: Microsoft Learn, "Agent management roles and permissions in Microsoft 365 admin center" (last updated 2026-05-08; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms>
[^a365-tooling-servers]: Microsoft Learn, "Understand MCP server options in Agent 365" (last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview>
[^a365-mcp-mail]: Microsoft Learn, "Mail reference (preview)" (last updated 2026-08-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/mcp-server-reference/mail>
[^a365-mcp-sharepoint]: Microsoft Learn, "SharePoint reference (preview)" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/mcp-server-reference/sharepoint>
[^a365-cli-setup]: Microsoft Learn, "Agent 365 CLI setup command reference" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/reference/cli/setup>
[^a365-otel-concepts]: Microsoft Learn, "Agent 365 observability concepts" (last updated 2026-10-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts>
[^a365-otel-attributes]: Microsoft Learn, "Agent 365 observability attribute reference" (last updated 2026-11-10; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-attribute-reference>
[^a365-otel-troubleshoot]: Microsoft Learn, "Troubleshoot direct OTel observability" (last updated 2026-10-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-troubleshooting>
[^apim-secure-mcp]: Microsoft Learn, "Secure access to MCP servers in API Management" (last updated 2026-09-11; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers>
[^apim-mi-auth]: Microsoft Learn, "Authenticate with managed identity" (last updated 2026-05-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/authentication-managed-identity-policy>
[^apim-validate-token]: Microsoft Learn, "Validate Microsoft Entra token" (last updated 2026-08-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy>
[^apim-monitor-mcp]: Microsoft Learn, "Monitor MCP server traffic in Azure API Management" (last updated 2026-06-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers>
[^apim-expose-mcp]: Microsoft Learn, "Expose and govern an existing MCP server" (last updated 2026-04-28; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/expose-existing-mcp-server>
[^apim-rest-mcp]: Microsoft Learn, "Expose REST API in API Management as an MCP server" (last updated 2026-04-28; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server>
[^entra-claims]: Microsoft Learn, "Access token claims reference" (last updated 2023-05-26; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference>
[^entra-mcp-server]: Microsoft Learn, "Secure a Model Context Protocol server with Microsoft Entra ID" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/secure-mcp-server-with-entra-id>
[^entra-validate-tokens]: Microsoft Learn, "Secure a web API with Microsoft Entra ID" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/how-to-validate-agent-tokens-downstream-api>
[^entra-agent-claims]: Microsoft Learn, "Token claims reference for agents" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/agent-token-claims>
[^entra-custom-api-user]: Microsoft Learn, "Call a custom API as a user with ASP.NET Core" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-call-custom-api-as-user>
[^entra-app-roles]: Microsoft Learn, "Control access to agents with app roles" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/control-user-access-agents>
[^entra-sidecar-fleet]: Microsoft Learn, "Provision agent identities for a fleet with the Auth SDK sidecar" (last updated 2026-11-05; accessed 2026-12-04). <https://learn.microsoft.com/en-us/entra/agent-id/sidecar-fleet-provision-agent-identities>
[^entra-agent-blueprint]: Microsoft Learn, "Agent identity blueprints in Microsoft Entra Agent ID" (last updated 2026-11-06; accessed 2026-12-04). <https://learn.microsoft.com/en-us/entra/agent-id/agent-blueprint>
[^entra-create-single-instance]: Microsoft Learn, "Create an identity for your agent with Microsoft Graph (preview)" (last updated 2026-11-06; accessed 2026-12-04). <https://learn.microsoft.com/en-us/entra/agent-id/create-single-instance-agent>
[^defender-agentsinfo]: Microsoft Learn, "AgentsInfo" (last updated 2026-06-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table>
[^defender-whats-new]: Microsoft Learn, "What's new in Microsoft Defender XDR" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/whats-new>
[^xdr-cloudappevents]: Microsoft Learn, "CloudAppEvents" (last updated 2025-05-15; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table>
[^xdr-isoc-retention]: Microsoft Learn, "Data ingestion, retention, and billing for ISOC in Microsoft Defender" (last updated 2026-11-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention>
[^xdr-isoc-overview]: Microsoft Learn, "ISOC in Microsoft Defender" (last updated 2026-10-22; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/isoc-overview>
[^xdr-ah-overview]: Microsoft Learn, "Proactively hunt for threats with advanced hunting in Microsoft Defender" (last updated 2026-11-09; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview>
[^az-mi-signins]: Microsoft Learn, "AADManagedIdentitySignInLogs" (last updated 2026-08-27; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/azure-monitor/reference/tables/aadmanagedidentitysigninlogs>
[^fdy-mcp-gateway]: Microsoft Learn, "Govern MCP tools by using a gateway" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance>
[^fdy-govern-tools]: Microsoft Learn, "Govern tools in Microsoft Foundry (preview)" (last updated 2026-11-17; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools>
[^fdy-build-mcp]: Microsoft Learn, "Build and register a Model Context Protocol (MCP) server" (last updated 2026-09-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/mcp/build-your-own-mcp-server>
[^gsa-mcp-firewall]: Microsoft Learn, "Configure Global Secure Access MCP firewall to secure MCP traffic (preview)" (last updated 2026-08-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall>
[^workiq-policy]: Microsoft Learn, "Policy governance for Work IQ MCP" (last updated 2026-06-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp>
[^pp-acp]: Microsoft Learn, "Advanced connector policies" (last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies>
[^cs-data-policies]: Microsoft Learn, "Configure data policies for agents" (last updated 2026-10-01; accessed 2026-12-04). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-data-loss-prevention>
[^cs-mcp-management]: Microsoft Learn, "Microsoft MCP management MCP server reference (preview)" (last updated 2026-11-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-management>
[^cs-mcp-certification]: Microsoft Learn, "Microsoft MCP server certification (preview)" (last updated 2026-11-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-certification>
[^appsvc-restrictions]: Microsoft Learn, "Set up Azure App Service access restrictions" (last updated 2025-02-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/app-service/app-service-ip-restrictions>
[^appsvc-restrictions-overview]: Microsoft Learn, "Azure App Service access restrictions" (last updated 2025-09-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/app-service/overview-access-restrictions>
[^apim-ip-addresses]: Microsoft Learn, "IP addresses in Azure API Management" (last updated 2026-09-11; accessed 2026-12-04). <https://learn.microsoft.com/en-us/azure/api-management/api-management-howto-ip-addresses>
[^apim-vnet-outbound]: Microsoft Learn, "Integrate an Azure API Management instance with a private virtual network for outbound connections" (last updated 2026-12-01; accessed 2026-12-04). <https://learn.microsoft.com/en-us/azure/api-management/integrate-vnet-outbound>
[^apim-mcp-versions]: Microsoft Learn, "How to roll out new MCP server versions safely in API Management" (last updated 2026-06-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/mcp-server-versions>
[^apim-revisions]: Microsoft Learn, "Revisions in Azure API Management" (last updated 2025-09-29; accessed 2026-12-04). <https://learn.microsoft.com/en-us/azure/api-management/api-management-revisions>
[^mi-best-practice]: Microsoft Learn, "Managed identity best practice recommendations" (last updated 2025-03-14; accessed 2026-12-04). <https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/managed-identity-best-practice-recommendations>
[^mi-overview]: Microsoft Learn, "What is managed identities for Azure resources?" (last updated 2025-08-19; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview>
[^mi-app-role]: Microsoft Learn, "Assign an application role to a managed identity using Azure CLI" (last updated 2025-09-09; accessed 2026-12-04). <https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/how-to-assign-app-role-managed-identity>
[^entra-diag-settings]: Microsoft Learn, "Configure Microsoft Entra diagnostic settings for activity logs" (last updated 2025-06-16; accessed 2026-12-04). <https://learn.microsoft.com/en-us/entra/identity/monitoring-health/howto-configure-diagnostic-settings>
[^mcp-auth]: Model Context Protocol, "Authorization" (specification revision 2026-07-28; accessed 2026-12-03). <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>
[^mcp-http]: Model Context Protocol, "Streamable HTTP" (specification revision 2026-07-28; accessed 2026-12-03). <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
[^mcp-versioning]: Model Context Protocol, "Versioning" (specification revision 2026-07-28; accessed 2026-12-03). <https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning>
[^mcp-transports-2025]: Model Context Protocol, "Transports" (specification revision 2025-11-25; accessed 2026-12-04). <https://modelcontextprotocol.io/specification/2025-11-25/basic/transports>
[^mcp-tools]: Model Context Protocol, "Tools" (specification revision 2026-07-28; accessed 2026-12-04). <https://modelcontextprotocol.io/specification/2026-07-28/server/tools>
[^mcp-basic]: Model Context Protocol, "Overview" (specification revision 2026-07-28; accessed 2026-12-04). <https://modelcontextprotocol.io/specification/2026-07-28/basic>
[^rfc6750]: IETF, RFC 6750, "The OAuth 2.0 Authorization Framework: Bearer Token Usage" (no last-updated date; published October 2012; accessed 2026-12-03). <https://www.rfc-editor.org/rfc/rfc6750.html>
