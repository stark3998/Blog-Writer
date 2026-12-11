---
title: "What Agent 365 is in December 2026"
slug: "what-agent-365-is"
part: "Part I. Foundations: architecture, threats and method"
chapter: "1"
order: 1
summary: "Agent 365 as documented on 2026-12-03 and 2026-12-04: capabilities by pillar, status labels, Frontier, local agents, dates, agent types, renames, licensing."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses: ["Microsoft Agent 365 or Microsoft 365 E7", "An eligible base license, such as Microsoft 365 E5 (licensing FAQ)", "Microsoft 365 E3 (view Local Agents)", "Microsoft 365 E5 or E7 (Shadow AI, Intune OpenClaw block)", "Microsoft Defender for Endpoint Plan 2 (local agent discovery)", "At least one Microsoft E7 license (Agent 365 Frontier)", "Microsoft 365 Copilot: 50 assigned (Learn) or at least one (Book of News, Ignite blog), unclear (Business Analytics)", "Entra Internet Access, Entra Suite or Microsoft 365 E7 (Global Secure Access details for local agents)"]
  roles: ["Global Administrator (Agent 365 Frontier terms, Azure AI Gateway or LiteLLM connection)", "AI Administrator", "Security Administrator", "Office Apps Administrator (Frontier opt-in)", "Azure AI Owner, being renamed Foundry Owner (start or stop a Foundry agent)"]
control_objectives: ["CO1", "CO2", "CO3", "CO4", "CO5", "CO6", "CO7", "CO8", "CO9", "CO10"]
features:
  - name: "Microsoft Agent 365"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/overview"
    source_date: 2026-12-03
  - name: "Agent registry (dynamic agent risk, Agents At risk count, ownerless and unmanaged agents, export, pinning, custom views)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
  - name: "Microsoft Graph API for Agent Registry and Agent Details"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
  - name: "Connected platforms (registry sync)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms"
    source_date: 2026-11-05
  - name: "Agent observability data collection from connected platforms"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms"
    source_date: 2026-11-05
  - name: "Agent Map"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map"
    source_date: 2026-10-15
  - name: "Single Agent Map"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map"
    source_date: 2026-10-15
  - name: "Multi-tenant agent management in the Microsoft 365 admin center"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-multi-tenant"
    source_date: 2026-11-09
  - name: "Agent requests and approval"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-requests"
    source_date: 2026-09-02
  - name: "Agent governance actions in the Microsoft 365 admin center (install, activate, block, delete, restore, start or stop, assign a new owner)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions"
    source_date: 2026-09-23
  - name: "Rules-based agent management, Agents with exceptions view and the Agent overview page"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview"
    source_date: 2026-12-04
  - name: "Tools registry"
    status: "GA"
    evidence: "documented"
    source: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
  - name: "Plugins and skills governance"
    status: "GA"
    evidence: "documented"
    source: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
  - name: "Tool controls for plugins, skills and MCP servers (Learn page)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
  - name: "Tool requests tab (Requests (preview))"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
  - name: "Power Platform connector usage view on the Tools page"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-tools-overview"
    source_date: 2026-11-06
  - name: "Policy templates"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template"
    source_date: 2026-07-08
  - name: "AI teammates and AI scenario templates"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template"
    source_date: 2026-07-08
  - name: "Microsoft Purview for Agent 365"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/ai-agent-365"
    source_date: 2026-05-01
  - name: "Microsoft Entra Agent ID"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
  - name: "Conditional Access for agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
  - name: "Agent execution environments condition in Conditional Access"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
  - name: "ID Protection for agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin"
    source_date: 2026-11-06
  - name: "Access packages for agent identities"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/agent-access-packages"
    source_date: 2026-05-01
  - name: "Entra ID Governance lifecycle workflows for agent sponsors"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Threat detection and investigation for AI agents in Microsoft Defender"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
  - name: "Real-time protection for Agent 365 Tooling Servers"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Real-time protection for Foundry and Copilot Studio agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Security for AI agents onboarding in Microsoft Defender"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
  - name: "AI agent inventory and posture assessment in Microsoft Defender"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory"
    source_date: 2026-12-01
  - name: "AI agent runtime protection for local agents in Microsoft Defender for Endpoint"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection"
    source_date: 2026-11-20
  - name: "Network controls for Copilot Studio agents"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-and-governance"
    source_date: 2026-09-24
  - name: "Network controls for agents on user devices"
    status: "Preview"
    evidence: "documented"
    source: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
  - name: "Device compliance for agents and Intune enrollment of Windows 365 for Agents Cloud PCs"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Agent 365 Cost Management"
    status: "Preview"
    evidence: "documented"
    source: "https://news.microsoft.com/events/ignite/2026/book-of-news/"
    source_date: 2026-11-19
  - name: "Spending policies and limits for usage-based AI services"
    status: "Preview"
    evidence: "documented"
    source: "https://news.microsoft.com/events/ignite/2026/book-of-news/"
    source_date: 2026-11-19
  - name: "Spend forecasts and optimization recommendations in Agent 365 Cost Management"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://news.microsoft.com/events/ignite/2026/book-of-news/"
    source_date: 2026-11-19
  - name: "Agent 365 Business Analytics"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/a365-business-analytics/introduction"
    source_date: 2026-11-23
  - name: "End-user cost and credit views (Microsoft service costs, Copilot Studio, Copilot Code)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Ecosystem partner agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/third-party-agents"
    source_date: 2026-10-01
  - name: "Agent 365 Frontier"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
  - name: "Microsoft Frontier program (organization opt-in)"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier"
    source_date: 2026-11-16
  - name: "Microsoft 365 Resources for Agents"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents"
    source_date: 2026-12-04
  - name: "Local agents in the Microsoft 365 admin center"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
  - name: "Block agent for local agents (A365 - Block OpenClaw Intune policy)"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
  - name: "Global Secure Access usage details for local agents"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
  - name: "Shadow AI in the Microsoft 365 admin center"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai"
    source_date: 2026-08-25
  - name: "Local AI agent discovery in Microsoft Defender for Endpoint"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
  - name: "Local AI agent discovery in Windows Subsystem for Linux"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
  - name: "Local AI Agent Baseline - OpenClaw (Intune security baseline)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings"
    source_date: 2026-05-29
  - name: "Total agents count"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count"
    source_date: 2026-11-18
  - name: "Usage insights for Microsoft agents without Agent 365 licensing"
    status: "GA"
    evidence: "documented"
    source: "https://news.microsoft.com/events/ignite/2026/book-of-news/"
    source_date: 2026-11-19
  - name: "Agent 365 purchase in GCC"
    status: "Announced"
    evidence: "documented"
    source: "https://www.microsoft.com/en-us/microsoft-cloud/blog/us-government/2026/09/15/introducing-microsoft-365-g7-intelligence-trust-for-the-mission-ahead/"
    source_date: 2026-10-01
  - name: "Local agent authentication in Microsoft Entra Agent ID"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
  - name: "Automatic Entra Agent ID for local agents discovered by Defender or Global Secure Access"
    status: "Preview"
    evidence: "documented"
    source: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
  - name: "Tools Gateway (Azure AI Gateway or LiteLLM connection)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
  - name: "Bring your own (BYO) MCP server"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
  - name: "AI Gateway tier (AIGateway SKU) in Azure API Management"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
  - name: "Microsoft MCP Server for IT Admins"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/graph/mcp-server/overview"
    source_date: 2026-11-17
  - name: "Microsoft MCP Server for Enterprise (/enterprise endpoint)"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/graph/mcp-server/overview"
    source_date: 2026-11-17
  - name: "Microsoft Foundry governance"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview"
    source_date: 2026-11-10
  - name: "Foundry custom agents"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/migrate-custom-to-external-agent"
    source_date: 2026-10-27
  - name: "Foundry external agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/register-external-agent"
    source_date: 2026-11-11
  - name: "AgentsInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
  - name: "AIAgentsInfo advanced hunting table"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365"
    source_date: 2026-06-02
  - name: "BehaviorInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table"
    source_date: 2026-01-12
  - name: "Legacy Copilot Studio onboarding for Defender real-time protection"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Automatic tenant-level onboarding of Copilot Studio agents for Defender real-time protection"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Microsoft Copilot harness (Copilot Studio)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new"
    source_date: 2026-11-04
  - name: "Customer Conversation harness (Copilot Studio)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new"
    source_date: 2026-11-04
  - name: "Copilot Studio standard harness"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview"
    source_date: 2026-11-13
  - name: "Microsoft Entra Agent ID for Copilot Studio agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
  - name: "Agent identities and authentication for Copilot Studio"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview"
    source_date: 2026-08-21
  - name: "Environment-level opt-out from Entra Agent ID in Copilot Studio"
    status: "Retired"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
  - name: "Microsoft Agent 365 integration with Foundry"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration"
    source_date: 2026-12-10
  - name: "Foundry autopilots"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/agent-365"
    source_date: 2026-12-07
  - name: "Foundry enforcement of Microsoft Entra admin state"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
  - name: "Microsoft Agent 365 SDK"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-sdk"
    source_date: 2026-11-05
  - name: "Agent 365 Observability SDK"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-sdk"
    source_date: 2026-11-05
  - name: "Microsoft OpenTelemetry Distro"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/microsoft-opentelemetry"
    source_date: 2026-12-08
  - name: "Microsoft Perception"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-overview"
    source_date: 2026-12-03
  - name: "Windows 365 for Agents"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/windows-365/agents/whats-new"
    source_date: 2026-11-17
sources:
  - key: "a365-overview"
    title: "Overview of Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/overview"
    source_date: 2026-12-03
    accessed: 2026-12-10
  - key: "entra-agentid-whats-new"
    title: "What's new in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
    accessed: 2026-12-10
  - key: "a365-tools-gateway"
    title: "Manage Tools Gateway"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "a365-local-agents"
    title: "Local agents in Microsoft 365 admin center (Preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
    accessed: 2026-12-03
  - key: "mcp-it-admins"
    title: "Overview of Microsoft MCP Server for IT Admins"
    url: "https://learn.microsoft.com/en-us/graph/mcp-server/overview"
    source_date: 2026-11-17
    accessed: 2026-12-03
  - key: "cs-agent-id"
    title: "Microsoft Entra Agent IDs for Copilot Studio agents"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
    accessed: 2026-12-03
  - key: "cs-whats-new"
    title: "What's new in Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new"
    source_date: 2026-11-04
    accessed: 2026-12-03
  - key: "a365-registry"
    title: "Manage agent registry in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "blog-g7"
    title: "Introducing Microsoft 365 G7: Intelligence + Trust for the mission ahead"
    url: "https://www.microsoft.com/en-us/microsoft-cloud/blog/us-government/2026/09/15/introducing-microsoft-365-g7-intelligence-trust-for-the-mission-ahead/"
    source_date: 2026-10-01
    accessed: 2026-12-03
  - key: "m365-frontier-start"
    title: "Get started with the Microsoft Frontier Program"
    url: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "a365-frontier"
    title: "Preview Microsoft Agent 365 features through the Frontier program"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
    accessed: 2026-12-03
  - key: "m365-res-agents"
    title: "Microsoft 365 Resources for Agents"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents"
    source_date: 2026-12-04
    accessed: 2026-12-10
  - key: "defender-transition"
    title: "Transition Microsoft Copilot Studio and Microsoft Foundry agent security capabilities to Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365"
    source_date: 2026-06-02
    accessed: 2026-12-03
  - key: "foundry-a365-integration"
    title: "Microsoft Agent 365 integration with Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "a365-sd"
    title: "Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "a365-connected-platforms"
    title: "Connected platforms in Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "agent-map"
    title: "Use Agent Map in the Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map"
    source_date: 2026-10-15
    accessed: 2026-12-03
  - key: "a365-multitenant"
    title: "Manage agents across multiple tenants in the Microsoft 365 admin center (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-multi-tenant"
    source_date: 2026-11-09
    accessed: 2026-12-03
  - key: "a365-agent-requests"
    title: "Manage agent requests in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-requests"
    source_date: 2026-09-02
    accessed: 2026-12-03
  - key: "a365-agent-actions"
    title: "Governance and lifecycle actions for agents available in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions"
    source_date: 2026-09-23
    accessed: 2026-12-03
  - key: "a365-agent-management"
    title: "Agent management in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview"
    source_date: 2026-12-04
    accessed: 2026-12-10
  - key: "book-of-news-2026"
    title: "Microsoft Ignite 2026 Book of News"
    url: "https://news.microsoft.com/events/ignite/2026/book-of-news/"
    source_date: 2026-11-19
    accessed: 2026-12-03
  - key: "a365-tools-manage"
    title: "Manage plugins, skills, and MCP servers"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
    accessed: 2026-12-03
  - key: "a365-tools-overview"
    title: "Overview of the Tools page in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-tools-overview"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "a365-policy-templates"
    title: "Policy templates"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template"
    source_date: 2026-07-08
    accessed: 2026-12-03
  - key: "purview-a365"
    title: "Use Microsoft Purview to manage data security & compliance for Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/purview/ai-agent-365"
    source_date: 2026-05-01
    accessed: 2026-12-03
  - key: "entra-ca-agents"
    title: "Conditional Access for agents"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
    accessed: 2026-12-03
  - key: "entra-idp-agents"
    title: "Risky agents (preview)"
    url: "https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents"
    source_date: 2026-12-09
    accessed: 2026-12-10
  - key: "entra-manage-agents"
    title: "Manage agent identities in your organization"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "entra-agent-access-packages"
    title: "Access packages for Agent identities"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-access-packages"
    source_date: 2026-05-01
    accessed: 2026-12-03
  - key: "xdr-agent-detect"
    title: "Detect and investigate threats to AI agents using Microsoft Defender (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
    accessed: 2026-12-03
  - key: "defender-rtp"
    title: "Protect AI agents in real time using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
    accessed: 2026-12-03
  - key: "defender-ai-get-started"
    title: "Enable security for AI agents using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
    accessed: 2026-12-03
  - key: "defender-ai-inventory"
    title: "Discover AI agents and assess security posture using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory"
    source_date: 2026-12-01
    accessed: 2026-12-10
  - key: "mde-runtime"
    title: "Set up AI agent runtime protection with Microsoft Defender for Endpoint (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection"
    source_date: 2026-11-20
    accessed: 2026-12-03
  - key: "cs-sec-gov"
    title: "Key concepts - Copilot Studio security and governance"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-and-governance"
    source_date: 2026-09-24
    accessed: 2026-12-03
  - key: "tc-a365-ignite-2026"
    title: "What's new in Microsoft Agent 365: Ignite 2026"
    url: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
    accessed: 2026-12-04
  - key: "blog-a365-ga"
    title: "Microsoft Agent 365, now generally available, expands capabilities and integrations"
    url: "https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/"
    source_date: 2026-05-01
    accessed: 2026-12-04
  - key: "licensing-faq"
    title: "Microsoft Licensing FAQs: Microsoft Agent 365"
    url: "https://www.microsoft.com/licensing/faqs/122"
    source_date: null
    accessed: 2026-12-03
  - key: "copilot-credits-billing"
    title: "Understand usage-based billing and cost management for Copilot Credits"
    url: "https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "copilot-credits-manage"
    title: "Managing AI experiences enabled by usage-based billing"
    url: "https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-credits"
    source_date: 2026-10-30
    accessed: 2026-12-03
  - key: "a365-business-analytics"
    title: "Introduction to Agent 365 Business Analytics (Frontier)"
    url: "https://learn.microsoft.com/en-us/a365-business-analytics/introduction"
    source_date: 2026-11-23
    accessed: 2026-12-03
  - key: "a365-partner-agents"
    title: "Ecosystem partner agents available in Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/third-party-agents"
    source_date: 2026-10-01
    accessed: 2026-12-03
  - key: "blog-ignite-2025"
    title: "Microsoft Agent 365: The control plane for AI agents"
    url: "https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/18/microsoft-agent-365-the-control-plane-for-ai-agents/"
    source_date: 2025-11-18
    accessed: 2026-12-03
  - key: "defender-behaviorinfo"
    title: "BehaviorInfo (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table"
    source_date: 2026-01-12
    accessed: 2026-12-03
  - key: "foundry-entra-admin"
    title: "Manage Microsoft Foundry agent availability as an administrator"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
    accessed: 2026-12-03
  - key: "defender-whats-new"
    title: "What's new in Microsoft Defender XDR"
    url: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "a365-total-agents"
    title: "Understand the total agent count in Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "cs-harnesses"
    title: "Harnesses in Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview"
    source_date: 2026-11-13
    accessed: 2026-12-03
  - key: "cs-identities"
    title: "Agent identities and authentication for Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview"
    source_date: 2026-08-21
    accessed: 2026-12-03
  - key: "fdy-autopilot"
    title: "Quickstart: Build your first autopilot"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/agent-365"
    source_date: 2026-12-07
    accessed: 2026-12-10
  - key: "foundry-autopilot"
    title: "What is an autopilot in Microsoft Foundry?"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/autopilot-overview"
    source_date: 2026-08-25
    accessed: 2026-12-03
  - key: "a365-sdk"
    title: "Microsoft Agent 365 SDK overview"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-sdk"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "mde-discover-local-agents"
    title: "Discover local AI agents with Microsoft Defender for Endpoint"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents"
    source_date: 2026-11-02
    accessed: 2026-12-03
  - key: "a365-shadow-ai"
    title: "Shadow AI in Microsoft 365 admin center (Preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai"
    source_date: 2026-08-25
    accessed: 2026-12-03
  - key: "a365-manage-agents-mac"
    title: "Manage agents in the Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-copilot-agents-integrated-apps"
    source_date: 2026-07-09
    accessed: 2026-12-03
  - key: "intune-openclaw"
    title: "Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune"
    url: "https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings"
    source_date: 2026-05-29
    accessed: 2026-12-03
  - key: "mde-support-matrix"
    title: "Microsoft Defender for Endpoint AI agent support matrix"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
    accessed: 2026-12-03
  - key: "w365a-intro"
    title: "What is Windows 365 for Agents?"
    url: "https://learn.microsoft.com/en-us/windows-365/agents/introduction-windows-365-for-agents"
    source_date: 2026-07-23
    accessed: 2026-12-03
  - key: "w365a-whatsnew"
    title: "What's new in Windows 365 for Agents"
    url: "https://learn.microsoft.com/en-us/windows-365/agents/whats-new"
    source_date: 2026-11-17
    accessed: 2026-12-03
  - key: "w365a-pricing"
    title: "Pricing for Windows 365 for Agents"
    url: "https://learn.microsoft.com/en-us/windows-365/agents/pricing-paygo-always-available"
    source_date: 2026-05-01
    accessed: 2026-12-03
  - key: "perception-overview"
    title: "What is Microsoft Perception?"
    url: "https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-overview"
    source_date: 2026-12-03
    accessed: 2026-12-03
  - key: "mcp-it-admins-start"
    title: "Get started with Microsoft MCP Server for IT Admins"
    url: "https://learn.microsoft.com/en-us/graph/mcp-server/get-started"
    source_date: 2026-11-17
    accessed: 2026-12-04
  - key: "foundry-governance"
    title: "Foundry governance"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview"
    source_date: 2026-11-10
    accessed: 2026-12-03
  - key: "foundry-migrate-custom"
    title: "Migrate custom agents to external agents"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/migrate-custom-to-external-agent"
    source_date: 2026-10-27
    accessed: 2026-12-03
  - key: "foundry-external"
    title: "Register external agents for observability and evaluation"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/register-external-agent"
    source_date: 2026-11-11
    accessed: 2026-12-03
  - key: "a365-otel-distro"
    title: "Microsoft OpenTelemetry Distro"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/microsoft-opentelemetry"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "defender-agentsinfo"
    title: "AgentsInfo"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table"
    source_date: 2026-06-03
    accessed: 2026-12-03
  - key: "blog-frontier-suite"
    title: "Introducing the First Frontier Suite built on Intelligence + Trust"
    url: "https://blogs.microsoft.com/blog/2026/03/09/introducing-the-first-frontier-suite-built-on-intelligence-trust/"
    source_date: 2026-03-09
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
  - key: "a365-data-residency"
    title: "Data handling, data residency, and compliance in Agent 365 observability"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
    accessed: 2026-12-03
---
Microsoft Agent 365 (GA for the commercial segment; Learn, 2026-12-03) lists an organization's AI agents in one place, whoever built them, and Microsoft's overview now calls it "the observability platform for AI".[^a365-overview] This chapter defines it from Microsoft pages read on 2026-12-03 and 2026-12-04, with changed pages re-read on 2026-12-10. Decision makers start here and with Chapters 2 and 4; the reading map adds Chapters 7, 9 and 48 and part openers (all planned).

> **Evidence status:** every product statement here is documented by Microsoft on the dated page cited; statements labeled *Author's analysis*, *inference* or *advice* are the author's. This chapter has no procedures or tests, and nothing in it has been run in the book's lab.

## How this guide labels status

At first mention in each chapter, every Microsoft feature carries a status label and its page's last-updated date. Headings on Preview or Frontier features carry a [Preview] or [Frontier] tag; core-path readers (no Frontier enrollment) can skip the [Frontier] ones. Where Microsoft sources disagree, this guide gives both with dates and follows Learn unless a later dated one supersedes it.

**T1.1 Status labels**

| Label | Meaning in this guide | Example |
|---|---|---|
| GA | Generally available on the dated Microsoft page | Microsoft Entra Agent ID (GA; Learn, 2026-12-06)[^entra-agentid-whats-new] |
| Preview | Public preview, or private preview where stated | Tools Gateway (Preview; Learn, 2026-11-05)[^a365-tools-gateway] |
| Frontier preview | Early access through the Frontier program, with no specific service level agreement (SLA) | Local agents page (Frontier preview; Learn, 2026-09-04)[^a365-local-agents] |
| Deprecated | Microsoft calls it deprecated or has announced its end, with any date given | The `/enterprise` endpoint of Microsoft MCP (Model Context Protocol) Server for Enterprise (Deprecated; Learn, 2026-11-17)[^mcp-it-admins] |
| Retired | Microsoft has removed it | Copilot Studio's environment-level opt-out from Entra Agent ID (Retired; Learn, 2026-08-21 and 2026-11-04)[^cs-agent-id][^cs-whats-new] |
| Unclear | Sources disagree, or Microsoft says nothing | Which admin role may block a local agent (Unclear) |
| No label | The Learn page has no GA or preview banner; treated as unconfirmed | Agent registry (No label; Learn, 2026-12-10)[^a365-registry] |
| Announced | Announced by Microsoft, not documented on Learn | Agent 365 purchase in GCC (Government Community Cloud) (Announced, not on Learn as of 2026-12-03)[^blog-g7] |

### The Frontier program [Frontier]

Frontier gives enrolled users eligible Microsoft 365 features before general availability.[^m365-frontier-start] Agent 365 needs two steps.

| Step | Where | Who | License | Wait |
|---|---|---|---|---|
| Microsoft Frontier program opt-in (Learn, 2026-11-16) | **Settings** > **Org settings** > **Organization profile** > **Release preferences** (rolling out from mid-November 2026), or **Copilot** > **Settings** > **View all** > **Copilot Frontier**; toggle **Turn on Frontier** to **On**, choose **All users** or **Specific users and groups**, and select **Save**[^m365-frontier-start] | AI Administrator, Security Administrator or Office Apps Administrator[^m365-frontier-start] | None for users, who see Frontier features only for licensed products; until the unified experience arrives, the opting-in admin needs a license including Copilot[^m365-frontier-start] | Can take three hours[^m365-frontier-start] |
| Agent 365 Frontier terms (Learn, 2026-11-30) | **Agents** > **Overview**, or **Home** > **Dashboard View**, then **Try now** > **I agree**[^a365-frontier] | Global Administrator only[^a365-frontier] | At least one Microsoft E7 license, which this guide follows; its FAQ and the Resources for Agents page also accept Copilot[^a365-frontier][^m365-res-agents] | None stated (unclear) |

Check that the Agent 365 Terms of Service are accepted and 25 Microsoft 365 Frontier for AI Teammates licenses are active under **Billing** > **Licenses**; each agent instance needs one before creation.[^a365-frontier] Blueprints reaching public preview move to Microsoft 365 Resources for Agents (Frontier preview from 2026-11-30 or 2026-12-07 by product; Learn, 2026-12-04): 100 Copilot Credits a month per agent for its account and Microsoft 365 resources, plus consumption billing for all its activity.[^a365-frontier][^m365-res-agents]

The Agent 365 page clears the CLI error `Forbidden – Access denied by Frontier access control` by switching an unnamed setting (unclear) to **Specific users** or **No access** and back to **All users**; this can take up to an hour.[^a365-frontier]

Agent 365 Frontier has no specific SLA, is not for product evaluations and may lose feature support at any time; preview terms apply, and Microsoft points evaluators to 30-day, 25-seat trials.[^a365-frontier][^defender-transition] Frontier lacks HIPAA Business Associate Agreement coverage and ISO 27001, 27002 and 27018 compliance, though Microsoft calls enrolling users from production tenants safe.[^m365-frontier-start] Frontier agents also need **Allow agents and plugins built by Microsoft** (**Agent** > **Settings** > **Agent and plugin access**); one turned off in the Agent view stays off even for enrolled users, and installing or pinning one needs its users enrolled first.[^m365-frontier-start] Frontier agents published since 2026-03-29 reach only enrolled users.[^m365-frontier-start]

## 1.1 From control plane to observability platform

The overview builds Agent 365 on four pillars: management, governance, security and business value; the Foundry integration page (2026-12-10) lists five — Registry, Access control, Visualization, Interoperability and Security — but points to the overview for the full list, which this guide follows.[^a365-overview][^foundry-a365-integration] The service description (Learn, 2026-11-18) still calls it a centralized control plane for AI agents.[^a365-sd] Author's analysis: both hold at different layers. Agent 365 inventories, approves and blocks agents; the services it connects do most enforcement (section 1.7).

For tier and GCC availability, see the [status matrix](/guides/agent-365/status).[^a365-sd]

**D1.1 The four pillars and the services that carry them out** (Learn overview, 2026-12-03)

```mermaid
flowchart LR
  A["Agent 365"] --> M["Management"]
  A --> G["Governance"]
  A --> S["Security"]
  A --> B["Business value"]
  M --> MAC1["Microsoft 365 admin center: registry, Agent Map, connected platforms"]
  G --> MAC2["Microsoft 365 admin center: approvals, owners, tools, policy templates"]
  G --> PV1["Microsoft Purview: activity record for audits"]
  S --> EN["Microsoft Entra: agent identity and access"]
  S --> PV2["Microsoft Purview: oversharing and leak protection"]
  S --> DF["Microsoft Defender: threat detection and real-time protection"]
  S --> MAC3["Microsoft 365 admin center: block a risky agent"]
  B --> MAC4["Microsoft 365 admin center: Agent overview"]
  B --> CM["Cost management: Copilot Credits and spending limits"]
  B --> BA["Agent 365 Business Analytics"]
```

**Capabilities named by the overview and (marked +) its linked pages**

| Pillar | Capability | Status (page date) | Planned chapter |
|---|---|---|---|
| Management | Agent registry: agents from Microsoft, partners and your own teams, with owner, usage and risk[^a365-overview]; + **Unmanaged agents** count; status, publisher type, channel, platform and data-source filters; custom views; CSV and 30-day active-user exports; up to three admin-pinned agents per user; Graph API; a Copilot Studio agent may appear twice, by design[^a365-registry] | No label (2026-12-10); Graph API Preview (AI Administrator)[^a365-registry] | 14 |
| Management | Agents built on other platforms, through connected platforms[^a365-overview]; + read-only, key-based connections (network-restricted platforms must allow Agent 365's outbound IP addresses, or connecting fails with `Authentication failed`); observability on the **Activity** tab, on by default for new connections (provider charges possible); Oracle and Snowflake coming soon, Databricks Genie through Frontier[^a365-connected-platforms] | No label (2026-11-05); observability Frontier preview; manual sync, which this guide follows over the partner agents page (2026-10-01), where Vertex AI and Bedrock agents can appear automatically[^a365-connected-platforms][^a365-partner-agents] | 15 |
| Management | Agent Map: agents on a visual map, grouped by platform[^a365-overview]; + Single Agent Map of one agent's top 50 users and tools; Excel export; **Assign new owner**, **Block**, **Unblock**, **Install** and **Pin for users**[^agent-map] | No label (2026-10-15); Single Agent Map Preview; E7 (Agent 365) license; Global Administrator or AI Administrator; usage data and filters only below 4,000 agents or users (the page says both; unclear)[^agent-map] | 14 |
| Management | + Multi-tenant management through GDAP or Microsoft Entra Tenant Governance; risk and activity views need Agent 365 licenses[^a365-multitenant] | Preview (2026-11-09) | 45 |
| Governance | Review and approve agents before publishing, and choose who can use them[^a365-overview] | No label (2026-09-02)[^a365-agent-requests] | 42 |
| Governance | Find agents that lost their owner and assign a new one[^a365-overview]; + install, uninstall, activate, delete, restore, and stop or start a Foundry agent's compute (**Azure AI Owner**)[^a365-agent-actions]; + rules-based lifecycle automation and **Agents with exceptions** view[^a365-agent-management] | No label (2026-09-23; 2026-12-04); owner reassignment only for shared Agent Builder and Copilot Studio agents[^a365-agent-actions] | 42 |
| Governance | Control which tools agents can connect to[^a365-overview]; + one Tools Registry of Microsoft, third-party and custom plugins, skills and MCP servers[^a365-sd] | Tools Registry and plugins and skills governance GA per the Ignite blog (2026-12-02)[^tc-a365-ignite-2026][^book-of-news-2026]; no label on Learn (2026-11-24), where the **Requests (preview)** tab is Preview and tool-level control still rolling out[^a365-tools-manage]; connector usage view Preview (2026-11-06)[^a365-tools-overview] | 23 |
| Governance | Policy templates applied to each new agent[^a365-overview]; + 12 default policies (Purview audit, DSPM for AI interactions, Purview AI compliance assessment, identity protection, network visibility, agent lifecycle management, agent access insights, restricted external site sharing, site and OneDrive access control, content permissions insights, AI real-time protection and investigation, advanced hunting); custom Entra Conditional Access, access package and custom security attribute policies, created in Entra first[^a365-policy-templates] | No label (2026-07-08); new activations only; custom Entra policies need an Agent 365 license; only Conditional Access policies naming an agent identity appear, and one scoped to all agent identities is preselected, with no override; custom security attributes need Attribute Assignment Administrator; AI templates and AI teammates Frontier preview[^a365-policy-templates] | 22, 42 |
| Governance | Purview record of agent activity for audits[^a365-overview]; + eDiscovery[^purview-a365] | No label (2026-05-01); automatic audit for each agent instance; for eDiscovery, identify it as you would a user[^purview-a365] | 34 |
| Security | Risk signals from Defender, Entra and Purview in the registry[^a365-overview]; + an **Agents At risk** count of agents at any risk level; Dynamic agent risk, combining them with an agent's exposure and blast radius into one overall level of low, medium or high; investigation continues in the source portal, under its own permissions[^a365-registry] | No label (2026-12-10); Dynamic agent risk Preview, its risk details experience still rolling out; E7 or Agent 365 license; the page now names no role for risk access[^a365-registry] | 14, 37 |
| Security | Entra control of what each agent can access[^a365-overview]; + Conditional Access (E7, or Agent 365 with Entra P1 or Microsoft 365 E3; **Agent execution environments** condition Preview)[^entra-ca-agents], ID Protection (needs Microsoft 365 E7, or an Agent 365 license paired with at least Entra ID P2 or Microsoft 365 E5)[^entra-idp-agents] and access packages[^entra-agent-access-packages] for agents; lifecycle workflows for sponsor-driven automation[^a365-sd] | Entra Agent ID GA (2026-12-06)[^entra-agentid-whats-new]; ID Protection Preview (2026-12-09), its licensing now in force, superseding the earlier Entra ID P2 during preview (2026-11-06)[^entra-idp-agents][^entra-manage-agents]; the others No label (2026-07-31; 2026-05-01; 2026-11-18) | 18 to 21 |
| Security | Purview protection against oversharing and leaks[^a365-overview] | No label (2026-05-01): data loss prevention, sensitivity labels, Insider Risk Management, Communication Compliance, Data Lifecycle Management, Compliance Manager, and DSPM only through **AI observability**; no encryption without labels; new agent content unlabeled[^purview-a365], though the service description (2026-11-18) lists label inheritance as premium[^a365-sd]; this guide follows the more detailed Purview page | 32 to 35 |
| Security | Defender threat detection and blocking[^a365-overview] | Threat detection Preview (2026-08-07)[^xdr-agent-detect]; real-time protection GA for Agent 365 Tooling Servers, Preview for Foundry and standard-harness Copilot Studio agents (2026-07-01)[^defender-rtp]. Onboarding (No label; 2026-10-30) turns on discovery, posture assessment and threat detection[^defender-ai-get-started], not blocking: the built-in **Default** rule only audits, so blocking needs custom rules[^defender-rtp] | 26, 37 |
| Security | + Defender agent inventory, risk levels, recommendations and attack-surface relationships (GCC: discovery and inventory only)[^defender-ai-inventory]; incident investigation and Advanced Hunting, with Copilot Studio alerts once the **Microsoft 365 connector** shows **Connected**[^xdr-agent-detect][^defender-ai-get-started] | No label (2026-12-01); investigation Preview (2026-08-07) | 17, 36, 37 |
| Security | + Defender for Endpoint runtime protection for local agents, Audit or Block mode on Windows (Plan 2, Microsoft 365 E5, Agent 365 or E7)[^mde-runtime] | Preview (Learn, 2026-11-20), which this guide follows; GA on Windows for supported agents per the Book of News (2026-11-19) and Ignite blog (2026-12-02) (unclear; [Appendix B](/guides/agent-365/status), C13)[^mde-runtime][^book-of-news-2026][^tc-a365-ignite-2026] | 30 |
| Security | + Network controls (SASE) for Copilot Studio agents and agents on user devices, through Global Secure Access[^a365-sd] | Copilot Studio agents GA (Learn, 2026-09-24)[^cs-sec-gov]; device agents Preview per the Ignite blog (2026-12-02), though the GA post (2026-05-01) called both GA[^tc-a365-ignite-2026][^blog-a365-ga] | 29 |
| Security | + Device compliance for agents' Conditional Access; Intune enrollment of Windows 365 for Agents (GA; Learn, 2026-11-17) Cloud PCs[^a365-sd][^w365a-whatsnew] | No label (2026-11-18) | 21, 31 |
| Security | Block a risky agent at once[^a365-overview] | No label (2026-09-23)[^a365-agent-actions]; reach depends on the build surface (section 1.7) | 21, 42 |
| Business value | Agent overview page: people using agents, hours agents run, trending agents, and analytics by creator, platform and active users[^a365-overview][^a365-agent-management] | No label (2026-12-04); third-party data needs Agent 365 licenses, from activation; Foundry analytics for V2 agents only[^a365-agent-management] | 14, 47 |
| Business value | Cost management: Copilot Credits by user, group, agent and service, with per-group and per-user caps and a list of users nearing theirs[^a365-overview]; + spending policies and alerts per agent and environment; spend dashboards; per-group model families; chargeback and data-connector export; delegated policy management; credit requests to custom URLs; Graph APIs; spend projections; use-case and outcome tracking; end-user cost, credit-history, live Copilot Studio credit and Copilot Code credit views[^a365-sd] | Book of News (2026-11-19): spending policies, limits, alerts and Fabric chargeback Preview; spend forecasts Frontier preview; value insights and delegation to business leaders due December 2026. No label on Learn (2026-12-10)[^book-of-news-2026][^copilot-credits-billing]. Microsoft advises user limits of at least 2,000 credits a month; users at a limit lose access until next month[^copilot-credits-manage] | 44 |
| Business value | Agent 365 Business Analytics[^a365-overview]; + organizational-attribute filters, Pulse feedback, team spend forecasts, Cowork task categories and assisted hours, export to Fabric, Power BI, data warehouses and MCP, and custom or pre-built reports[^a365-sd] | Frontier preview (2026-11-23), though the overview's link says preview; Copilot licenses: at least 50 assigned on that page, or one in the tenant per the Book of News (2026-11-19) and Ignite blog (2026-12-02) (unclear; [Appendix B](/guides/agent-365/status), C21); Agent 365 for third-party data; spending policies and billing on for cost insights[^a365-overview][^a365-business-analytics][^book-of-news-2026][^tc-a365-ignite-2026] | 47 |
| Availability | Partner agents deployed from the admin center[^a365-overview] | No label (2026-10-01); 23 integrations, including agent factories (Kasisto, Kore, n8n, Nvidia) whose agents get an Entra Agent ID automatically; five coming soon; AI teammates Frontier-only[^a365-partner-agents] | 15, 22 |

## 1.2 Timeline

**T1.2 Dated timeline, November 2025 to January 2027**

| Date | Event, as Microsoft dated it | Source and status |
|---|---|---|
| 2025-11-18 | Agent 365 announced at Ignite 2025 as "the control plane for AI agents", starting through the Frontier program[^blog-ignite-2025] | Microsoft 365 blog, 2025-11-18 |
| 2026-05-01 | GA for commercial customers, licensed per user, in E7 or standalone[^blog-a365-ga][^a365-overview] | Microsoft Security blog, 2026-05-01; Learn, 2026-12-03 |
| 2026-07-01 | Defender security for Copilot Studio and Foundry agents needs an Agent 365 license; Agent 365 real-time protection **Block** rules stop blocking unless redefined under **Policies & rules** (Copilot Studio protection through Defender for Cloud Apps unchanged), and their alerts become behaviors (T1.4)[^defender-transition] | Transition page, Learn, 2026-06-02, written before the date |
| 2026-10-01 | GCC purchase of Agent 365 and Microsoft 365 G7, per a 2026-09-15 post, with more purchasing options from 2026-11-01 and workloads following authorization milestones; its 2026-10-01 update confirms only G7, so a standalone Agent 365 purchase in GCC is (unclear).[^blog-g7] For GCC features, the post cites the service description (Learn, 2026-11-18)[^blog-g7][^a365-sd] | Announced, not on Learn as of 2026-12-03 (Microsoft Cloud blog) |
| 2026-10-23 16:00 UTC | Foundry starts enforcing Entra admin state for agents created from then[^foundry-entra-admin] | No label (Learn, 2026-10-09) |
| 2026-11-17 to 2026-11-20 | Ignite 2026: usage and activity insights for Microsoft prebuilt agents and agents built on Microsoft platforms no longer need Agent 365 licensing (GA); Microsoft Perception is called GA[^book-of-news-2026] (this guide: No label; Learn, 2026-12-03)[^perception-overview] | Book of News, 2026-11-19 |
| 2026-11-22 | Automatic tenant-level onboarding of supported Copilot Studio agents for Defender real-time protection starts rolling out (Preview)[^defender-rtp] | Learn, 2026-07-01 |
| 2026-12-23 | Legacy Copilot Studio onboarding for Defender real-time protection retires; its blocking settings do not migrate, and agents without an enabled blocking rule then only audit[^defender-rtp] | Deprecated (Learn, 2026-07-01), over the transition page (2026-06-02), which called Copilot Studio's Defender for Cloud Apps path unchanged[^defender-transition] (Author's inference: the same path, testable per [Section 26.2](/guides/agent-365/copilot-studio-protection-retirement)) |
| 2027-01-15 | API Management resources with the `AIGateway` SKU stop working after this date and are permanently removed; migrate to `Microsoft.ApiManagement/aigateways`[^aigw-migrate] | Deprecated (Learn, 2026-10-06); see [Section 46.2](/guides/agent-365/deadline-register) |

**GCC.** The service description marks many capabilities, such as Purview audit and threat detection, unavailable in GCC, and says Agent 365 "meets all FedRAMP High controls reviewed by Microsoft's independent third-party assessor" as of 2026-10-01, with final authorization pending.[^a365-sd] No source read dates GCC High or Department of Defense clouds (unclear); see Chapter 45 (planned).

**The 2026-07-01 change.** Author's inference: rules not redefined have not blocked since then; check for custom **Block** rules under **Settings** > **Security for AI** > **Policies & rules** > **Real-time protection**.[^defender-rtp] Chapter 26 (planned) covers these rules, [Chapter 5](/guides/agent-365/acceptance-test-method) the test method.

## 1.3 Seven agent types

This guide's seven types group agents by build surface and how Agent 365 sees them; the registry page (2026-12-10) uses Microsoft, external partner-built, published by your org, and shared by creator; an older page (2026-07-09) adds Frontier agents.[^a365-registry][^a365-manage-agents-mac]

**T1.3 Agent types (this guide's classification)**

| Type | Build surfaces (Microsoft's terms) | Status (page date) | Own Entra identity | How it reaches Agent 365 |
|---|---|---|---|---|
| Microsoft 365 Copilot agents | Agent Builder; SharePoint agents[^a365-total-agents] | Unclear | No Entra Agent ID[^a365-total-agents] | Counted in **Total agents** (No label; Learn, 2026-11-18)[^a365-total-agents] |
| Copilot Studio agents | Microsoft Copilot harness, Customer Conversation harness, standard harness[^cs-harnesses] | Microsoft Copilot (production-ready preview since June 2026) and Customer Conversation harnesses: Preview (What's new, 2026-11-04); standard harness: No label (2026-11-13)[^cs-whats-new][^cs-harnesses] | Entra Agent ID at creation (standard harness) or first publish (Microsoft Copilot harness; drafts have none); Customer Conversation harness (unclear); agents created before the rollout keep app registrations.[^cs-identities] Rollout May 2026 (Learn, 2026-08-21) or July 2026 (What's new, 2026-11-04); plan for May to July 2026 ([Section 46.2](/guides/agent-365/deadline-register))[^cs-agent-id][^cs-whats-new] | Counted in **Total agents**[^a365-total-agents] |
| Foundry agents | Prompt agents; hosted agents; autopilots, whose blueprint is created from a hosted agent[^foundry-a365-integration] | No label (2026-12-10); autopilots Frontier preview (2026-12-07)[^fdy-autopilot] | Every Foundry agent has an agent identity; an autopilot also has an agent user account[^foundry-autopilot] and needs Frontier enrollment, the Agent 365 terms and one free seat per instance in a 25-seat preview subscription[^fdy-autopilot] | Published prompt and hosted agents sync to the registry automatically[^foundry-a365-integration] |
| Custom agents | Your own code, connected with the Agent 365 SDK[^a365-sdk] | No label (2026-11-05) | Entra-backed agent identity from a blueprint; agents with their own user account need Frontier[^a365-sdk] | Appears as an agent instance[^a365-agent-management] |
| Connected-platform agents | Amazon Bedrock, Google Vertex AI, Salesforce Agentforce, Databricks Genie, Anthropic Claude (Managed Agents), Oracle Generative AI Agents and Snowflake Cortex[^a365-connected-platforms] | No label (2026-11-05) | (unclear) | Manual sync into the registry[^a365-connected-platforms] |
| Local agents [Frontier] | Developer tools on devices, such as IDE plugins, CLIs and code editors[^a365-local-agents] | Frontier preview (2026-09-04) | Optional OAuth public-client sign-in through Entra Agent ID (Preview; 2026-12-06)[^entra-agentid-whats-new]; Defender records the account a discovered agent runs under[^mde-discover-local-agents]; Entra Agent ID assigns one automatically to supported agents that Defender or Global Secure Access finds, starting with Claude Code and GitHub Copilot CLI (Preview; Ignite blog, 2026-12-02)[^tc-a365-ignite-2026] | **Local Agents (Frontier)** page; in **Total agents** by design, not yet for all tenants[^a365-total-agents] |
| Shadow AI [Frontier] | Consumer AI apps and standalone agents used without IT approval; of the seven listed, only OpenClaw can be blocked[^a365-shadow-ai] | Frontier preview (2026-08-25) | (unclear) | **Shadow AI (Frontier)** page[^a365-shadow-ai] |

### Local agents [Frontier]

The **Local Agents (Frontier)** page (under **All Agents** in the admin center) has Preview in its title, Frontier in its banner and public preview in a note; this guide follows the banner.[^a365-local-agents]

**What detection shows.** An agent's **Details** tab gives activity dates, devices, users and traffic; **Detected devices** gives each device's name, model, operating system and **Last Seen**. Without Global Secure Access, only the first-accessed date and device count are filled.[^a365-local-agents]

**What can be blocked.** Of 23 listed agents, sixteen can only be detected: Antigravity (CLI, Desktop, IDE), Claude Code, Codex (CLI, Desktop), Cursor, Devin Desktop, GitHub Copilot (App, CLI), Junie CLI, Kiro (CLI, IDE), Microsoft Scout, Warp and Windsurf. Seven can also be blocked: Gemini CLI, a Node.js agent, through the Intune policy below, and six VS Code extensions (Claude Code, Cline, Codex, Gemini Code Assist, GitHub Copilot and Roo Code) through a VS Code extension policy on managed devices; whether **Block agent** creates it is (unclear).[^a365-local-agents]

**How Block works.** In the agent's details pane, select **Security policies** > **Block agent** > **Apply Policies**. This creates an Intune policy (**A365 - Block OpenClaw** here and on the Shadow AI page) that stops common ways of running the agent on every Intune-managed Windows device, not a pilot group; it reaches devices in 15 minutes to 8 hours, by Intune setup, and admins can edit it in Intune.[^a365-local-agents][^a365-shadow-ai] Microsoft links it to the **Local AI Agent Baseline - OpenClaw** (Preview; Learn, 2026-05-29), whose Windows Subsystem for Linux (WSL) settings and `node.exe` outbound TCP firewall rules may miss some execution paths and block other processes.[^intune-openclaw] Node.js-based agents (OpenClaw, QClaw, Claw/Nanobot and Gemini CLI) share one run type, so blocking or unblocking one also affects the others and every process of that type; first confirm no business process depends on them.[^a365-local-agents] Which of the eight listed roles, among them Global Reader and Security Reader, may block is (unclear).[^a365-local-agents]

Author's advice: try **Block agent** in a test tenant first, keeping the policy's Intune assignment and status as evidence. Microsoft documents only viewing and editing it, so narrowing its assignment or deleting it to unblock is (unclear).[^a365-local-agents]

**Prerequisites: five pages disagree.**

| Page (last updated) | What it requires |
|---|---|
| Local agents (2026-09-04) | Microsoft 365 E3 to view; one of eight roles; Intune-enrolled Windows devices; Frontier opt-in; Global Secure Access (Entra Internet Access, Entra Suite or E7) for usage detail[^a365-local-agents] |
| Shadow AI (2026-08-25) | Defender for Endpoint on devices; Microsoft 365 E5 to view; Intune-enrolled Windows devices; Frontier opt-in[^a365-shadow-ai] |
| Defender for Endpoint discovery (2026-11-02) | Plan 2 (in E5 and E7); onboarded devices; antivirus in active mode with real-time protection, except for VS Code extension inventory[^mde-support-matrix]; platform version `4.18.26090.9` (Windows) or `101.26072.0017` (macOS) or later; commercial cloud only; E7 or Agent 365 for risk levels[^mde-discover-local-agents] |
| Service description (2026-11-18); licensing FAQ (undated) | E5 or E7 for the Intune OpenClaw block and the Defender shadow-AI sync, neither in GCC[^a365-sd]; without E5, no Defender detection of local agents[^licensing-faq] |

Defender for Endpoint discovery is GA on Windows and macOS except scenarios its support matrix marks Preview, such as WSL (Learn, 2026-11-12); this guide follows the matrix over Defender's June 2026 Preview entry.[^mde-support-matrix][^defender-whats-new] Following the later pages, plan for E5 or E7 (both include Plan 2), onboarded devices at minimum versions, the Frontier opt-in, and Intune-managed Windows devices, since **Block agent** does not reach macOS.[^a365-sd][^mde-discover-local-agents][^a365-local-agents]

## 1.4 The services Agent 365 connects

| Service | What it does for agents | Deployed in (planned) |
|---|---|---|
| Microsoft 365 admin center | Registry, Agent Map, requests, owner and block actions, and tool controls[^a365-overview][^a365-agent-requests][^a365-agent-actions] | Parts IV and X (Chapters 14, 15 and 42) |
| Microsoft Entra | Agent identities (Microsoft Entra Agent ID)[^entra-agentid-whats-new] and control of what each agent can access[^a365-overview] | Part V (Chapters 18 to 22) |
| Microsoft Purview | Audit records, and protection against oversharing and leaks[^a365-overview] | Part VIII (Chapters 32 to 35) |
| SharePoint Online | Four default policy-template controls for agent access and content discovery, set in the SharePoint admin center; needs a Microsoft 365 Copilot license[^a365-policy-templates] | Part VIII (Chapter 32) |
| Microsoft Defender | Threat detection, and blocking through custom rules[^a365-overview][^defender-rtp] | Parts VI and IX (Chapters 26 and 37) |
| Microsoft Defender for Endpoint | Discovery of local agents and their MCP servers on onboarded Windows and macOS devices[^mde-discover-local-agents] | Parts IV and VII (Chapters 16 and 30) |
| Microsoft Intune | The policy blocking local agents on managed Windows devices[^a365-local-agents] | Part VII (Chapter 30) |
| Global Secure Access | Network controls for agents; usage detail for local agents[^a365-sd][^a365-local-agents] | Parts IV and VII (Chapters 16 and 29) |
| Azure AI Gateway or LiteLLM | A Tools Gateway (Preview) governing registered MCP servers[^a365-tools-gateway] | Part VI (Chapter 24) |
| Windows 365 for Agents | Intune-managed Cloud PCs for agents, sold separately[^w365a-intro][^w365a-whatsnew][^licensing-faq]; through Agent 365, new customers pay in Copilot Credits from the week of 2026-11-16, and existing customers may keep dollar billing: $0.40 an hour plus $5 a month per always-available Cloud PC in the US[^w365a-whatsnew][^w365a-pricing] | Part VII (Chapter 31) |
| Cost management for Copilot Credits | AI spend and spending policies[^copilot-credits-billing][^copilot-credits-manage] | Parts III and X (Chapters 12 and 44) |

## 1.5 Renamed and retired items

**T1.4 Renamed and retired items**

| Older name or item | Now | Status (page date) | What to do |
|---|---|---|---|
| Project Perception | Microsoft Perception | No label (Learn, 2026-12-03)[^perception-overview]; GA per the Book of News (2026-11-19), limited preview per a Learn service description (2026-12-04); this guide follows the latest Learn page[^book-of-news-2026][^m365-res-agents] | Search older material under both names |
| Microsoft MCP Server for Enterprise, `https://mcp.svc.cloud.microsoft/enterprise` | Microsoft MCP Server for IT Admins, `https://mcp.svc.cloud.microsoft/admin` | `/enterprise` Deprecated, working "for a few months" (end date unclear); `/admin` No label (2026-11-17)[^mcp-it-admins] | Per client: its own app registration with Graph permissions for the old `MCP.*` scopes plus the three required ones (`MCP.Server.Access`, `User.Read`, `EntitlementMgmt-SubjectAccess.ReadWrite`); admin consent; the `/admin` URL; a new sign-in.[^mcp-it-admins-start] After the last client, revoke the old grants but keep `MCP.Server.Access`[^mcp-it-admins-start] |
| Foundry Control Plane | Microsoft Foundry governance | No label (2026-11-10)[^foundry-governance] | Update names in runbooks |
| Foundry custom agents | External agents (No label; Learn, 2026-11-11)[^foundry-external] | Deprecated on 2027-05-07; no new custom agents (2026-10-27)[^foundry-migrate-custom] | Keep the original registration and API Management API: external agents only link telemetry, with no proxying or gateway blocking[^foundry-migrate-custom] |
| Azure AI User, Owner, Account Owner and Project Manager roles | Foundry User, Owner, Account Owner and Project Manager | Rename rolling out (2026-10-27)[^foundry-migrate-custom] | Expect both names[^a365-agent-actions] |
| Agent 365 Observability SDK | Microsoft OpenTelemetry Distro (No label; Learn, 2026-12-08)[^a365-otel-distro] | Deprecated (2026-11-05)[^a365-sdk] | Migrate existing integrations, not only new work: Agent 365 SDK 3.0 no longer publishes these packages[^a365-otel-distro] |
| `AIAgentsInfo` table | `AgentsInfo`, a new table: Preview in What's new (2026-11-16), which this guide follows over its unlabeled schema page (2026-06-03)[^defender-whats-new][^defender-agentsinfo] | `AIAgentsInfo` Deprecated: accessible until 2026-07-01 per the AgentsInfo page (2026-06-03), which this guide follows, but kept for licensed tenants until they migrate per the transition page (2026-06-02); see [Section 46.2](/guides/agent-365/deadline-register)[^defender-agentsinfo][^defender-transition] | Port queries to the new table (Chapter 36, planned) |
| Alerts from Agent 365 real-time protection rules | Behaviors in `BehaviorInfo` (Preview; Learn, 2026-01-12)[^defender-behaviorinfo] | Changed 2026-07-01 (2026-06-02)[^defender-transition] | Move detections and automation to behaviors |

The Book of News calls the MCP server GA under its old name; this guide follows Learn.[^book-of-news-2026][^mcp-it-admins]

## 1.6 Licensing

Agent 365 is licensed per user, standalone or in Microsoft 365 E7; agents need no license of their own, Frontier instances aside.[^licensing-faq][^a365-frontier] Turning it on needs at least one user with a qualifying license,[^a365-overview] but the licensing FAQ (undated) requires one for every user who delegates access to an agent and every owner, sponsor or manager of an agent with its own access; elsewhere, only for users who use, manage or sponsor premium-capability agents.[^licensing-faq] Author's analysis: these scopes differ. Multiplexing (pooling to cut license counts) is not allowed.[^licensing-faq]

**Eligibility.** The overview only calls Microsoft E5 the best prerequisite and links the FAQ,[^a365-overview] which this guide follows: a base license of Microsoft 365 E5, or Microsoft 365 E3 (or Office 365 E3 plus Enterprise Mobility + Security E3) with Defender Suite and Purview Suite, or a frontline, small-business or education variant. Others, such as Microsoft 365 E3 users with Copilot, are not eligible; signed contracts stay valid until renewal.[^licensing-faq]

**Core and premium.** The service description (2026-11-18) includes core capabilities with a Microsoft cloud subscription; the FAQ says premium ones need an Agent 365 license, and the two disagree on some rows, such as tool controls.[^a365-sd][^licensing-faq] The [status matrix](/guides/agent-365/status) gives each tier; Chapter 7 (planned) covers entitlement design.

**Bundle and prices.** Microsoft 365 E7 includes Microsoft 365 E5, Microsoft Copilot, Agent 365 and Microsoft Entra Suite.[^a365-agent-management] US list prices announced on 2026-03-09: $15 per user for Agent 365 and $99 per user for Microsoft 365 E7, per month in the licensing FAQ; check your agreement.[^blog-frontier-suite][^licensing-faq]

## 1.7 What Agent 365 does not do

- **Its Tools Gateway governs only what is registered with it**, Microsoft warns, and only a Global Administrator can connect Azure AI Gateway or LiteLLM.[^a365-tools-gateway]
- **Its tool policy holds only on the governed path**: calls through the Agent 365 Tooling Gateway from supported clients; Microsoft says not to assume it reaches other products or components (Learn, 2026-11-24).[^a365-tools-manage] A bring-your-own MCP server (Preview; Learn, 2026-11-05) must be publicly reachable, and Microsoft warns not to assume a block stops direct access to it.[^a365-byo-mcp]
- **Its Block does not reach everywhere.** It covers Copilot and host apps such as Outlook and Teams for Agent Builder and Copilot Studio agents, but only Copilot Chat for SharePoint and Foundry agents, and may not revoke connected-service permissions or credentials (Learn, 2026-09-23).[^a365-agent-actions] For Foundry, this guide follows a later page (Learn, 2026-10-09): **Block** disables agents created from 2026-10-23 16:00 UTC within up to 10 minutes, while older ones can keep running.[^foundry-entra-admin]
- **Author's analysis: it does not enforce most controls itself.** The overview gives access control to Entra, data protection to Purview and threat blocking to Defender,[^a365-overview] and template Entra policies may not hold at runtime for an agent that does not sign in with its Entra identity.[^a365-policy-templates] [Chapter 25](/guides/agent-365/two-door-mcp-test) proposes a test of one such boundary.
- **It is not yet a Core Online Service** under the Microsoft Product Terms, though it runs on services that are.[^a365-data-residency]
- **It does not support Advanced Data Residency.**[^a365-data-residency] Observability data is kept 30 days in the tenant's default geography, but in limited scenarios service-generated metrics and analytics data can be stored in the EU for EU-based tenants and the US for all others, so for some tenants, including some in Asia-Pacific, it can leave the home geography.[^a365-data-residency]

## How this chapter was made

This chapter was researched and drafted with AI assistance from Microsoft pages read on 2026-12-03 and 2026-12-04. Each product statement was checked against its cited page. The author reviews and approves each chapter before release.

## Sources

[^a365-overview]: Microsoft Learn, "Overview of Microsoft Agent 365" (last updated 2026-12-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/overview>

[^entra-agentid-whats-new]: Microsoft Learn, "What's new in Microsoft Entra Agent ID" (last updated 2026-12-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id>

[^a365-tools-gateway]: Microsoft Learn, "Manage Tools Gateway" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway>

[^a365-local-agents]: Microsoft Learn, "Local agents in Microsoft 365 admin center (Preview)" (last updated 2026-09-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local>

[^mcp-it-admins]: Microsoft Learn, "Overview of Microsoft MCP Server for IT Admins" (last updated 2026-11-17; accessed 2026-12-03). <https://learn.microsoft.com/en-us/graph/mcp-server/overview>

[^cs-agent-id]: Microsoft Learn, "Microsoft Entra Agent IDs for Copilot Studio agents" (last updated 2026-08-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities>

[^cs-whats-new]: Microsoft Learn, "What's new in Copilot Studio" (last updated 2026-11-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new>

[^a365-registry]: Microsoft Learn, "Manage agent registry in Microsoft 365 admin center" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview>

[^blog-g7]: Microsoft Cloud Blog, "Introducing Microsoft 365 G7: Intelligence + Trust for the mission ahead" (published 2026-09-15, last updated 2026-10-01; accessed 2026-12-03). <https://www.microsoft.com/en-us/microsoft-cloud/blog/us-government/2026/09/15/introducing-microsoft-365-g7-intelligence-trust-for-the-mission-ahead/>

[^m365-frontier-start]: Microsoft Learn, "Get started with the Microsoft Frontier Program" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier>

[^a365-frontier]: Microsoft Learn, "Preview Microsoft Agent 365 features through the Frontier program" (last updated 2026-11-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/frontier>

[^m365-res-agents]: Microsoft Learn, "Microsoft 365 Resources for Agents" (service description; last updated 2026-12-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents>

[^defender-transition]: Microsoft Learn, "Transition Microsoft Copilot Studio and Microsoft Foundry agent security capabilities to Microsoft Agent 365" (last updated 2026-06-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365>

[^foundry-a365-integration]: Microsoft Learn, "Microsoft Agent 365 integration with Foundry" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration>

[^a365-sd]: Microsoft Learn, "Microsoft Agent 365" (service description; last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>

[^a365-connected-platforms]: Microsoft Learn, "Connected platforms in Microsoft Agent 365" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms>

[^agent-map]: Microsoft Learn, "Use Agent Map in the Microsoft 365 admin center" (last updated 2026-10-15; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map>

[^a365-multitenant]: Microsoft Learn, "Manage agents across multiple tenants in the Microsoft 365 admin center (preview)" (last updated 2026-11-09; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-multi-tenant>

[^a365-agent-requests]: Microsoft Learn, "Manage agent requests in Microsoft 365 admin center" (last updated 2026-09-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-requests>

[^a365-agent-actions]: Microsoft Learn, "Governance and lifecycle actions for agents available in Microsoft 365 admin center" (last updated 2026-09-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions>

[^a365-agent-management]: Microsoft Learn, "Agent management in Microsoft 365 admin center" (last updated 2026-12-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview>

[^book-of-news-2026]: Microsoft, "Microsoft Ignite 2026 Book of News" (published 2026-11-19; accessed 2026-12-03). <https://news.microsoft.com/events/ignite/2026/book-of-news/>

[^a365-tools-manage]: Microsoft Learn, "Manage plugins, skills, and MCP servers" (last updated 2026-11-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers>

[^a365-tools-overview]: Microsoft Learn, "Overview of the Tools page in Microsoft 365 admin center" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-tools-overview>

[^a365-policy-templates]: Microsoft Learn, "Policy templates" (last updated 2026-07-08; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template>

[^purview-a365]: Microsoft Learn, "Use Microsoft Purview to manage data security & compliance for Microsoft Agent 365" (last updated 2026-05-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/ai-agent-365>

[^entra-ca-agents]: Microsoft Learn, "Conditional Access for agents" (last updated 2026-07-31; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id>

[^entra-idp-agents]: Microsoft Learn, "Risky agents (preview)" (last updated 2026-12-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents>

[^entra-manage-agents]: Microsoft Learn, "Manage agent identities in your organization" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin>

[^entra-agent-access-packages]: Microsoft Learn, "Access packages for Agent identities" (last updated 2026-05-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/agent-access-packages>

[^xdr-agent-detect]: Microsoft Learn, "Detect and investigate threats to AI agents using Microsoft Defender (Preview)" (last updated 2026-08-07; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection>

[^defender-rtp]: Microsoft Learn, "Protect AI agents in real time using Microsoft Defender" (last updated 2026-07-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection>

[^defender-ai-get-started]: Microsoft Learn, "Enable security for AI agents using Microsoft Defender" (last updated 2026-10-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai>

[^defender-ai-inventory]: Microsoft Learn, "Discover AI agents and assess security posture using Microsoft Defender" (last updated 2026-12-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory>

[^mde-runtime]: Microsoft Learn, "Set up AI agent runtime protection with Microsoft Defender for Endpoint (Preview)" (last updated 2026-11-20; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection>

[^cs-sec-gov]: Microsoft Learn, "Key concepts - Copilot Studio security and governance" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-and-governance>

[^tc-a365-ignite-2026]: Microsoft Tech Community, Microsoft Agent 365 Blog, "What's new in Microsoft Agent 365: Ignite 2026" (published 2026-11-17; last updated 2026-12-02; accessed 2026-12-04). <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>

[^blog-a365-ga]: Microsoft Security Blog, "Microsoft Agent 365, now generally available, expands capabilities and integrations" (published 2026-05-01; accessed 2026-12-04). <https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/>

[^licensing-faq]: Microsoft Licensing, "Microsoft Licensing FAQs: Microsoft Agent 365" (no last-updated date; accessed 2026-12-03). <https://www.microsoft.com/licensing/faqs/122>

[^copilot-credits-billing]: Microsoft Learn, "Understand usage-based billing and cost management for Copilot Credits" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits>

[^copilot-credits-manage]: Microsoft Learn, "Managing AI experiences enabled by usage-based billing" (last updated 2026-10-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/copilot/implement/usage-based-billing-manage-copilot-credits>

[^a365-business-analytics]: Microsoft Learn, "Introduction to Agent 365 Business Analytics (Frontier)" (last updated 2026-11-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/a365-business-analytics/introduction>

[^a365-partner-agents]: Microsoft Learn, "Ecosystem partner agents available in Agent 365" (last updated 2026-10-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/third-party-agents>

[^blog-ignite-2025]: Microsoft 365 Blog, "Microsoft Agent 365: The control plane for AI agents" (published 2025-11-18; accessed 2026-12-03). <https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/18/microsoft-agent-365-the-control-plane-for-ai-agents/>

[^defender-behaviorinfo]: Microsoft Learn, "BehaviorInfo (Preview)" (last updated 2026-01-12; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table>

[^foundry-entra-admin]: Microsoft Learn, "Manage Microsoft Foundry agent availability as an administrator" (last updated 2026-10-09; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin>

[^defender-whats-new]: Microsoft Learn, "What's new in Microsoft Defender XDR" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/whats-new>

[^a365-total-agents]: Microsoft Learn, "Understand the total agent count in Microsoft Agent 365" (last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count>

[^cs-harnesses]: Microsoft Learn, "Harnesses in Copilot Studio" (last updated 2026-11-13; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview>

[^cs-identities]: Microsoft Learn, "Agent identities and authentication for Copilot Studio" (last updated 2026-08-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview>

[^fdy-autopilot]: Microsoft Learn, "Quickstart: Build your first autopilot" (last updated 2026-12-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/agent-365>

[^foundry-autopilot]: Microsoft Learn, "What is an autopilot in Microsoft Foundry?" (last updated 2026-08-25; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/autopilot-overview>

[^a365-sdk]: Microsoft Learn, "Microsoft Agent 365 SDK overview" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-sdk>

[^mde-discover-local-agents]: Microsoft Learn, "Discover local AI agents with Microsoft Defender for Endpoint" (last updated 2026-11-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents>

[^a365-shadow-ai]: Microsoft Learn, "Shadow AI in Microsoft 365 admin center (Preview)" (last updated 2026-08-25; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai>

[^a365-manage-agents-mac]: Microsoft Learn, "Manage agents in the Microsoft 365 admin center" (last updated 2026-07-09; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-copilot-agents-integrated-apps>

[^intune-openclaw]: Microsoft Learn, "Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune" (last updated 2026-05-29; accessed 2026-12-03). <https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings>

[^mde-support-matrix]: Microsoft Learn, "Microsoft Defender for Endpoint AI agent support matrix" (last updated 2026-11-12; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix>

[^w365a-intro]: Microsoft Learn, "What is Windows 365 for Agents?" (last updated 2026-07-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/windows-365/agents/introduction-windows-365-for-agents>

[^w365a-whatsnew]: Microsoft Learn, "What's new in Windows 365 for Agents" (last updated 2026-11-17; accessed 2026-12-03). <https://learn.microsoft.com/en-us/windows-365/agents/whats-new>

[^w365a-pricing]: Microsoft Learn, "Pricing for Windows 365 for Agents" (last updated 2026-05-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/windows-365/agents/pricing-paygo-always-available>

[^perception-overview]: Microsoft Learn, "What is Microsoft Perception?" (last updated 2026-12-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/security/agentic-security/agentic-security-overview>

[^mcp-it-admins-start]: Microsoft Learn, "Get started with Microsoft MCP Server for IT Admins" (last updated 2026-11-17; accessed 2026-12-04). <https://learn.microsoft.com/en-us/graph/mcp-server/get-started>

[^foundry-governance]: Microsoft Learn, "Foundry governance" (last updated 2026-11-10; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview>

[^foundry-migrate-custom]: Microsoft Learn, "Migrate custom agents to external agents" (last updated 2026-10-27; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/migrate-custom-to-external-agent>

[^foundry-external]: Microsoft Learn, "Register external agents for observability and evaluation" (last updated 2026-11-11; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/register-external-agent>

[^a365-otel-distro]: Microsoft Learn, "Microsoft OpenTelemetry Distro" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/microsoft-opentelemetry>

[^defender-agentsinfo]: Microsoft Learn, "AgentsInfo" (last updated 2026-06-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table>

[^blog-frontier-suite]: Official Microsoft Blog, "Introducing the First Frontier Suite built on Intelligence + Trust" (published 2026-03-09; accessed 2026-12-03). <https://blogs.microsoft.com/blog/2026/03/09/introducing-the-first-frontier-suite-built-on-intelligence-trust/>

[^aigw-migrate]: Microsoft Learn, "Migrate from the AI Gateway tier in API Management" (last updated 2026-10-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource>

[^a365-byo-mcp]: Microsoft Learn, "Bring your own (BYO) MCP server" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server>

[^a365-data-residency]: Microsoft Learn, "Data handling, data residency, and compliance in Agent 365 observability" (last updated 2026-10-20; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance>
