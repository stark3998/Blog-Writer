---
title: "Device, network and Azure foundations"
slug: "device-network-azure-foundations"
part: "Part III. Phase 2: Foundation"
chapter: "13"
order: 13
summary: "What has to be true on an endpoint, on the network path and in Azure before Agent 365 can discover a local AI agent or constrain one later."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses:
    - "Microsoft Defender for Endpoint Plan 2 (local AI agent inventory and AgentsInfo hunting)"
    - "Microsoft 365 E7, or Microsoft Agent 365 with Microsoft Defender for Endpoint Plan 2 (agent risk level, risk indicators and recommendations)"
    - "Microsoft Intune (properties catalog, policy assignment)"
    - "Microsoft Defender for Cloud Apps (cloud discovery from endpoint signal)"
    - "Microsoft Entra Internet Access, Microsoft Entra Suite or Microsoft 365 E7 (Global Secure Access traffic forwarding, TLS inspection, agent discovery)"
    - "Azure subscription (Log Analytics, Application Insights, Key Vault, API Management v2 or AI Gateway, Microsoft Foundry)"
  roles:
    - "Security Administrator (Microsoft Defender settings)"
    - "Defender unified RBAC: Security data basics (Read), data source Security for AI"
    - "Policy and Profile Manager (Microsoft Intune)"
    - "Global Secure Access Administrator"
    - "Conditional Access Administrator (MCP firewall binding)"
    - "Global Administrator (Microsoft 365 admin center, agent activity sync)"
    - "Log Analytics Contributor (Azure)"
    - "Contributor or Owner on the Azure subscription or resource group"
control_objectives: ["CO1", "CO4", "CO8"]
features:
  - name: "Local AI agent discovery in Microsoft Defender for Endpoint (Windows and macOS)"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
  - name: "Local AI agent discovery on Windows Subsystem for Linux"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
  - name: "Local AI agent discovery of VS Code extensions on macOS"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
  - name: "AI agent runtime protection in Microsoft Defender for Endpoint"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection"
    source_date: 2026-11-20
  - name: "Prompt evidence collection for AI agent runtime protection"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection"
    source_date: 2026-11-20
  - name: "Microsoft Defender for Endpoint on Linux desktops"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint"
    source_date: 2026-12-04
  - name: "AgentsInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
  - name: "Defender for Endpoint integration with Defender for Cloud Apps"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-cloud-apps/mde-integration"
    source_date: 2026-07-03
  - name: "AI categories in the Defender for Cloud Apps cloud app catalog"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-cloud-apps/risk-score"
    source_date: 2026-07-03
  - name: "Intune properties catalog, Local AI Agent category"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/intune/device-configuration/collect-device-properties"
    source_date: 2026-07-01
  - name: "Local AI Agent Baseline - OpenClaw"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings"
    source_date: 2026-05-29
  - name: "Local agents page in the Microsoft 365 admin center"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
  - name: "Shadow AI page in the Microsoft 365 admin center"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai"
    source_date: 2026-08-25
  - name: "AI agent discovery in Global Secure Access"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery"
    source_date: 2026-11-22
  - name: "Agentic Acquire policy on the Internet Access traffic forwarding profile"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-manage-internet-access-profile"
    source_date: 2026-10-27
  - name: "Wildcard acquisition destinations in Custom Acquire"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-manage-internet-access-profile"
    source_date: 2026-10-27
  - name: "TLS inspection in Microsoft Entra Internet Access"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-transport-layer-security"
    source_date: 2026-08-28
  - name: "Cloud firewall for Global Secure Access clients"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-cloud-firewall-clients"
    source_date: 2026-10-27
  - name: "MCP firewall in Global Secure Access"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall"
    source_date: 2026-08-06
  - name: "Generative AI Insights in Global Secure Access"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-generative-ai-insights"
    source_date: 2026-06-04
  - name: "Secure Web and AI Gateway for Copilot Studio agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-secure-web-ai-gateway-agents"
    source_date: 2025-11-03
  - name: "Agent activity sync to Azure Monitor"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
  - name: "Direct OpenTelemetry integration for Agent 365 observability"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-integration"
    source_date: 2026-12-08
  - name: "Agent 365 tool governance with Azure API Management"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
  - name: "Azure AI Gateway resource (Microsoft.ApiManagement/aigateways)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/overview"
    source_date: 2026-10-23
  - name: "API Management AIGateway SKU"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
  - name: "Private endpoints for AI Gateway"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
  - name: "Foundry Agent Service network injection (bring your own virtual network)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/networking-options"
    source_date: 2026-10-28
  - name: "Foundry managed virtual network"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/how-to/managed-virtual-network"
    source_date: 2026-08-18
  - name: "Azure Key Vault connection for a Foundry resource"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/how-to/set-up-key-vault-connection"
    source_date: 2026-08-14
sources:
  - key: "mde-discover-local-agents"
    title: "Discover local AI agents with Microsoft Defender for Endpoint"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents"
    source_date: 2026-11-02
    accessed: 2026-12-10
  - key: "mde-discovery-overview"
    title: "Local AI agent discovery with Microsoft Defender for Endpoint"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/local-agent-discovery-overview"
    source_date: 2026-11-02
    accessed: 2026-12-10
  - key: "mde-support-matrix"
    title: "Microsoft Defender for Endpoint AI agent support matrix"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
    accessed: 2026-12-10
  - key: "mde-health"
    title: "Investigate agent health issues"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/health-status"
    source_date: 2024-11-04
    accessed: 2026-12-10
  - key: "mde-mac-health"
    title: "Troubleshoot agent health issues"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/mac-health-status"
    source_date: 2025-06-06
    accessed: 2026-12-10
  - key: "mde-av-compat"
    title: "Microsoft Defender Antivirus compatibility with other security products"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-compatibility"
    source_date: 2026-08-21
    accessed: 2026-12-10
  - key: "mde-av-windows"
    title: "Microsoft Defender Antivirus in Windows Overview"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows"
    source_date: 2026-10-05
    accessed: 2026-12-10
  - key: "mde-onboard-configure"
    title: "Configure Microsoft Defender for Endpoint capabilities"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/onboard-configure"
    source_date: 2024-09-30
    accessed: 2026-12-10
  - key: "mde-onboard-windows"
    title: "Onboard Windows client devices to Microsoft Defender for Endpoint"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/onboard-windows-client"
    source_date: 2025-11-17
    accessed: 2026-12-10
  - key: "mde-mac-intune"
    title: "Deploy Microsoft Defender for Endpoint on macOS with Microsoft Intune"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/mac-install-with-intune"
    source_date: 2026-09-17
    accessed: 2026-12-10
  - key: "mde-whatsnew"
    title: "New features in Microsoft Defender for Endpoint"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint"
    source_date: 2026-12-04
    accessed: 2026-12-10
  - key: "mda-mde-integration"
    title: "Integrate Microsoft Defender for Endpoint with Microsoft Defender for Cloud Apps"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/mde-integration"
    source_date: 2026-07-03
    accessed: 2026-12-10
  - key: "mda-risk-score"
    title: "Find your cloud app and calculate risk scores"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/risk-score"
    source_date: 2026-07-03
    accessed: 2026-12-10
  - key: "defender-whats-new"
    title: "What's new in Microsoft Defender XDR"
    url: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "gsa-agent-discovery"
    title: "AI agent discovery in Global Secure Access (preview)"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery"
    source_date: 2026-11-22
    accessed: 2026-12-10
  - key: "gsa-forwarding"
    title: "Tutorial: Enable Internet Access traffic forwarding"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/tutorial-internet-access-enable-traffic-forwarding"
    source_date: 2026-03-07
    accessed: 2026-12-10
  - key: "gsa-ia-profile"
    title: "How to manage the Internet Access traffic forwarding profile"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-manage-internet-access-profile"
    source_date: 2026-10-27
    accessed: 2026-12-10
  - key: "gsa-tls-howto"
    title: "Configure Transport Layer Security inspection policies"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-transport-layer-security"
    source_date: 2026-08-28
    accessed: 2026-12-10
  - key: "gsa-tls-concept"
    title: "What is Transport Layer Security inspection?"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-transport-layer-security"
    source_date: 2026-08-28
    accessed: 2026-12-10
  - key: "gsa-limitations"
    title: "Known limitations for Global Secure Access"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/reference-current-known-limitations"
    source_date: 2026-11-30
    accessed: 2026-12-10
  - key: "gsa-cloud-firewall"
    title: "Configure cloud firewall for Global Secure Access clients (preview)"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-cloud-firewall-clients"
    source_date: 2026-10-27
    accessed: 2026-12-10
  - key: "gsa-mcp-firewall"
    title: "Configure Global Secure Access MCP firewall to secure MCP traffic (preview)"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall"
    source_date: 2026-08-06
    accessed: 2026-12-10
  - key: "gsa-genai-insights"
    title: "Generative AI Insights in Global Secure Access (preview)"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-generative-ai-insights"
    source_date: 2026-06-04
    accessed: 2026-12-10
  - key: "gsa-client-windows"
    title: "Install the Global Secure Access client for Windows"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-install-windows-client"
    source_date: 2026-11-03
    accessed: 2026-12-10
  - key: "gsa-roles"
    title: "Microsoft Global Secure Access built-in roles"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/reference-role-based-permissions"
    source_date: 2026-03-13
    accessed: 2026-12-10
  - key: "gsa-cs-agents"
    title: "Learn about Secure Web And AI Gateway for Microsoft Copilot Studio agents"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-secure-web-ai-gateway-agents"
    source_date: 2025-11-03
    accessed: 2026-12-10
  - key: "gsa-prompt-injection"
    title: "Protect enterprise generative AI applications with prompt injection protection"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-ai-prompt-injection-protection"
    source_date: 2026-08-28
    accessed: 2026-12-10
  - key: "intune-assign"
    title: "Assign policies in Microsoft Intune"
    url: "https://learn.microsoft.com/en-us/intune/device-configuration/assign-device-profile"
    source_date: 2026-06-10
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
  - key: "a365-local-agents"
    title: "Local agents in Microsoft 365 admin center (Preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
    accessed: 2026-12-10
  - key: "a365-shadow-ai"
    title: "Shadow AI in Microsoft 365 admin center (Preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai"
    source_date: 2026-08-25
    accessed: 2026-12-10
  - key: "a365-total-agents"
    title: "Understand the total agent count in Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count"
    source_date: 2026-11-18
    accessed: 2026-12-10
  - key: "azmon-workspace"
    title: "Create a Log Analytics workspace"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/logs/quick-create-workspace"
    source_date: 2026-08-07
    accessed: 2026-12-10
  - key: "azmon-appi-workspace"
    title: "Create and configure Application Insights resources"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/app/create-workspace-resource"
    source_date: 2026-08-27
    accessed: 2026-12-10
  - key: "azmon-otel-overview"
    title: "Introduction to Application Insights - OpenTelemetry observability"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/app/opentelemetry-overview"
    source_date: 2025-11-14
    accessed: 2026-12-10
  - key: "a365-activity-sync"
    title: "Agent activity sync to Azure Monitor overview (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "a365-direct-otel"
    title: "Integrate agent observability using direct OTel"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-integration"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "apim-agent365"
    title: "Govern tools with Microsoft Agent 365 and Azure API Management (preview)"
    url: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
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
  - key: "aigw-regions"
    title: "Region availability and scalability"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/region-availability"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "aigw-quickstart"
    title: "Quickstart: Create an AI Gateway"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/quickstart-create-ai-gateway"
    source_date: 2026-10-22
    accessed: 2026-12-10
  - key: "fdy-net-options"
    title: "Networking options for Foundry Agent Service"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/networking-options"
    source_date: 2026-10-28
    accessed: 2026-12-10
  - key: "fdy-vnet"
    title: "Set up private networking for Foundry Agent Service"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/virtual-networks"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "fdy-private-link"
    title: "How to configure network isolation for Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/how-to/configure-private-link"
    source_date: 2026-12-07
    accessed: 2026-12-10
  - key: "fdy-keyvault"
    title: "Set up an Azure Key Vault connection in Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/how-to/set-up-key-vault-connection"
    source_date: 2026-08-14
    accessed: 2026-12-10
  - key: "fdy-managed-vnet"
    title: "Configure managed virtual network for Microsoft Foundry projects"
    url: "https://learn.microsoft.com/en-us/azure/foundry/how-to/managed-virtual-network"
    source_date: 2026-08-18
    accessed: 2026-12-10
  - key: "book-of-news-2026"
    title: "Microsoft Ignite 2026 Book of News"
    url: "https://news.microsoft.com/events/ignite/2026/book-of-news/"
    source_date: 2026-11-19
    accessed: 2026-12-10
  - key: "entra-ignite-blog"
    title: "AI is changing access: see how Microsoft Entra helps you stay ahead"
    url: "https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456"
    source_date: 2026-11-23
    accessed: 2026-12-10
---
[Chapters 10 to 12](/guides/agent-365/admin-roles-privileged-access) settled who may act, where evidence lands and how the tenant is licensed. Chapter 13 installs the sensors and the pipes: an endpoint that can see a local AI agent, a network path that can see its traffic, and the Azure resource group later chapters build on. Almost all of it undoes in minutes. Two decisions do not: **Enable OTLP support** is set when an Application Insights resource is created,[^a365-activity-sync] and the Foundry network model is fixed at account creation.[^fdy-net-options]

> **Evidence status:** every product statement is documented by Microsoft on the dated page cited, unless marked [community]. Nothing here has been run in the book's lab: each procedure is written to run, each test marked *Lab status: Not yet run*. Sources read 2026-12-10.

## What this chapter builds

- An endpoint meeting every prerequisite for local AI agent discovery, so Defender reports agents unprompted.
- An Intune properties catalog policy carrying the `Local AI Agent` category, plus the assignment pattern Chapters 29 and 30 (planned) reuse.
- One Defender setting joining Defender for Endpoint to Defender for Cloud Apps.
- An Internet Access forwarding profile enabled **and assigned**, with a TLS inspection policy linked and its root certificate trusted.
- An Azure resource group: Log Analytics, workspace-based Application Insights with OTLP support, a Key Vault, a gateway decision.

## Prerequisites

[Chapter 10](/guides/agent-365/admin-roles-privileged-access) for roles and PIM, [Chapter 11](/guides/agent-365/evidence-logging-audit-retention) for retention, [Chapter 12](/guides/agent-365/tenant-enablement-billing) for licensing. The tenant must be in the commercial cloud, with `Microsoft Defender for Endpoint Plan 2` as the license floor.[^mde-discover-local-agents] Windows devices must be Managed by Intune, Co-managed, Microsoft Entra joined or hybrid joined.[^intune-properties] Network work needs a Global Secure Access license[^gsa-agent-discovery] and an active, enabled certificate authority.[^gsa-tls-howto] The Local Agents page needs `Microsoft 365 E3` and the Frontier opt-in,[^a365-local-agents] and Azure a subscription and a region from the AI Gateway list.[^aigw-regions]

## Order of operations

**The order below is this guide's**, resting on one dependency Microsoft states: Global Secure Access analyzes only the traffic it acquires,[^gsa-agent-discovery] so network work is wasted until the profile is enabled and assigned.[^gsa-forwarding]

```mermaid
flowchart LR
  A["1. Onboard endpoint to Defender for Endpoint"] --> B["2. Antivirus active mode, platform floor"]
  B --> C["3. Defender RBAC for viewers"]
  C --> D["4. Intune properties catalog policy"]
  D --> E["5. Assignment pattern: groups and filters"]
  B --> F["6. Join Defender for Endpoint to Defender for Cloud Apps"]
  E --> G["7. Enable Internet Access forwarding profile"]
  G --> H["8. Assign profile to users and devices"]
  H --> I["9. Install Global Secure Access client"]
  I --> J["10. TLS inspection policy and root certificate"]
  J --> K["11. Agent inventory becomes usable"]
  K --> L["12. Resource group, Log Analytics, App Insights"]
  L --> M["13. Key Vault and gateway decision"]
  M --> N["14. Foundry network model - IRREVERSIBLE"]
```

Three reorderings cost time: a policy created before devices enroll has nothing to collect from,[^intune-properties] a client installed before assignment has nothing to forward,[^gsa-forwarding] and a Foundry account created before its network model is decided cannot be fixed.[^fdy-net-options] Steps 1 to 11 and 13 are reversible; step 12's **Enable OTLP support** choice and step 14 are not.

## 13.1 The endpoint sensor

No switch exists for agent discovery: Microsoft states it begins by itself once a device meets the prerequisites,[^mde-discover-local-agents] so all the work here is prerequisite work — commercial cloud, device onboarded,[^mde-onboard-configure] Defender Antivirus active with real-time protection, and the platform above the floor below.

Active mode is easy to overlook, because passive is a documented state, not a fault.[^mde-av-windows] `AMRunningMode` returns `Normal`, `Passive` or `EDR Block Mode`; passive needs an onboarded device, usually through `ForceDefenderPassiveMode`, and from platform `4.18.2208.0` tamper protection on an onboarded server allows a switch to active but not back.[^mde-av-compat]

| What | Minimum version |
|---|---|
| Defender Antivirus platform on Windows, for local agent discovery | `4.18.26090.9` (2609) or later[^mde-discover-local-agents] |
| Defender for Endpoint on macOS, for local agent discovery | `101.26072.0017` or later[^mde-discover-local-agents] |

One exception: for VS Code extensions marked by the matrix's first footnote, neither the extension running nor active mode is required,[^mde-support-matrix] though MCP server configuration discovery still needs both.[^mde-discover-local-agents] On macOS, `mdatp health` is the fast check: `healthy`, `licensed`, `real_time_protection_enabled`, `passive_mode_enabled`.[^mde-health][^mde-mac-health]

**The licensing seam.** Plan 2 buys the inventory and `AgentsInfo` hunting, itself preview.[^mde-discover-local-agents][^defender-whats-new] Risk level, risk indicators and recommendations need `Microsoft 365 E7`, or `Microsoft Agent 365` with Plan 2; on Plan 2 alone they are unavailable, which reads as a broken feature.[^mde-discover-local-agents]

**What discovery is not.** It does not prove active use or successful access to an AI service,[^mde-discover-local-agents] nor is it a complete software inventory: Defender counts an agent as user plus device plus agent type, so one agent in fifteen folders is one row.[^mde-discovery-overview]

**The December 2026 Linux trap.** Defender for Endpoint reached general availability on Linux desktops in December 2026, from version `101.26102.0001` (Learn, 2026-12-04),[^mde-whatsnew] but the support matrix, dated 2026-11-12, still lists only Windows, WSL in preview and macOS, and states that WSL support does not indicate support for native Linux.[^mde-support-matrix] A Linux desktop therefore gets no local agent discovery (Q-13.4).

### P13.1 Onboard an endpoint so Defender can discover local agents

| Field | Value |
|---|---|
| Owner role (least privilege) | Security Administrator for Defender settings and RBAC; Intune **Policy and Profile Manager** for the macOS package[^mde-mac-intune] |
| Day label | Day 0 |
| Prerequisites | Commercial cloud; `Microsoft Defender for Endpoint Plan 2`; devices onboarded[^mde-discover-local-agents] |
| Status of each feature used | Local agent discovery, Windows and macOS (GA; Learn, 2026-11-12); WSL (Preview; Learn, 2026-11-12); `AgentsInfo` (Preview; Learn, 2026-11-16) |
| Steps | **Microsoft publishes a prerequisite list, not a sequence; the order is this guide's.** 1. Confirm the commercial cloud. 2. Onboard the Windows client,[^mde-onboard-windows] or push the macOS package through Intune.[^mde-mac-intune] 3. Run `Get-MpComputerStatus \| Select-Object AMRunningMode`; require `Normal`.[^mde-av-compat] 4. Raise the platform to `4.18.26090.9`, or macOS to `101.26072.0017`. 5. Grant viewers **Security data basics (Read)**, data source **Security for AI**. 6. Stop: discovery starts by itself.[^mde-discover-local-agents] |
| Rollback | Passive mode or offboarding stops discovery; existing rows stay until lifecycle status changes[^mde-discover-local-agents] |
| Evidence produced and where it lands | **Assets** > **AI agents** > **Local agents**; `AgentsInfo` rows with `Platform == "LocalAgents"`[^mde-discover-local-agents] |
| Acceptance test | AT-13.1 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

## 13.2 Intune: the properties catalog and the assignment pattern

The properties catalog gives a second, independent view of local agents, the one the OpenClaw baseline later acts on.[^intune-openclaw] The assignment mechanics appear once here, because Chapters 29 and 30 (planned) reuse them.

The policy is Windows-only: Android and Apple devices collect properties automatically.[^intune-properties] No enrollment-methods page could be found on 2026-12-10, so nothing is claimed beyond the four states above (Q-13.6). The `Local AI Agent` category collects **Agent Name**, **Install Location** and **Install Scope** on its own; Microsoft recommends adding **Host process**, since the agent runs under different process names.[^intune-properties]

**The assignment vocabulary, stated once.** A policy carries included and excluded groups, or the all-users and all-devices virtual groups. Filters evaluate device properties at check-in without waiting on group membership processing, so they beat dynamic groups when timing matters. Policy sets group policies; scope tags limit who sees one.[^intune-assign] Device groups cannot exclude user groups, nor user groups device groups, static or dynamic: Intune does not evaluate user-to-device group relationships, so eight of sixteen combinations in Microsoft's matrix are unsupported, and dynamic device groups are advised against in exclusions.[^intune-assign]

### P13.2 Create the properties catalog policy and the assignment pattern

| Field | Value |
|---|---|
| Owner role (least privilege) | Intune **Policy and Profile Manager**, or a custom role with Organization/Read, Managed Devices/Read and Device configurations/Create, Read, Assign[^intune-properties] |
| Day label | Day 0 |
| Prerequisites | Windows devices in one of the four states above; P13.1 complete[^intune-properties] |
| Status of each feature used | Properties catalog, `Local AI Agent` (No label; Learn, 2026-07-01); Local AI Agent Baseline - OpenClaw (Preview; Learn, 2026-05-29) |
| Steps | 1. **Devices** > **Windows** > **Configuration** > **Create** > **New Policy**; Platform **Windows 10 and later**; Profile type **Properties catalog**. 2. **Add properties**, category **Local AI Agent**; add **Host process**.[^intune-properties] 3. Apply scope tags. 4. Assign with included groups and filters, never a user-group exclusion ring.[^intune-assign] 5. Read **Devices** > **Windows** > *device* > **Tools** > **Device Inventory**. Microsoft publishes this order. **Propagation: up to 24 hours for the first collection.**[^intune-properties] A check inside that window proves nothing |
| Rollback | Collection stops at category level only: remove every property in it. After deletion the last-collected data stays visible 28 days[^intune-properties] |
| Evidence produced and where it lands | Device Inventory rows; the policy and its assignment record |
| Acceptance test | AT-13.1, as the cross-check column |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

## 13.3 Joining Defender for Endpoint to Defender for Cloud Apps

The integration pushes endpoint signal into cloud discovery, where the catalog's AI categories make it useful: `AI – MCP Server`, `AI – Model Provider` and `Generative AI`.[^mda-risk-score] macOS needs network protection on, and since it audits only TCP connection close events, UDP is uncovered there.[^mda-mde-integration] The second caveat conflates easily: here Defender Antivirus is recommended, not mandatory,[^mda-mde-integration] where 13.1 makes active mode a prerequisite.[^mde-discover-local-agents]

### P13.3 Turn on the Defender for Endpoint to Defender for Cloud Apps integration

| Field | Value |
|---|---|
| Owner role (least privilege) | Security Administrator, this guide's proposal since Microsoft's page names no role (unclear), editing Defender **Settings** > **Endpoints** > **General** > **Advanced features**[^mda-mde-integration] |
| Day label | Day 0 |
| Prerequisites | A Defender for Cloud Apps license; devices onboarded to Defender for Endpoint; `Microsoft Defender for Endpoint Plan 2` or `Microsoft Defender for Business`; supported Windows builds, or macOS at `20.123072.25.0` with network protection on[^mda-mde-integration] |
| Status of each feature used | Defender for Endpoint to Defender for Cloud Apps integration, and the AI categories (both No label; Learn, 2026-07-03) |
| Steps | 1. **Settings** > **Endpoints** > **General** > **Advanced features**.[^mda-mde-integration] 2. Set **Microsoft Defender for Cloud Apps** to On; save preferences.[^mda-mde-integration] 3. Set alert severity at **Settings** > **Cloud Apps** > **Cloud Discovery** > **Microsoft Defender for Endpoint**. **Propagation: up to two hours before data appears.**[^mda-mde-integration] A check inside that window proves nothing |
| Rollback | Toggle off and save; nothing to undo on the device |
| Evidence produced and where it lands | Discovered apps in the catalog, carrying the three AI categories[^mda-risk-score] |
| Acceptance test | AT-M.8, in [Appendix M](/guides/agent-365/integration-matrix) |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

## 13.4 The network path: Global Secure Access [Preview]

The Internet Access forwarding profile decides what Global Secure Access acquires, and so what it can analyze,[^gsa-agent-discovery] through six policies read top to bottom, a bypass beating an acquisition.[^gsa-ia-profile]

| Policy | Editable | Effect |
|---|---|---|
| Custom Bypass | Yes | Destinations never acquired |
| Default Bypass | No | Predefined, such as private ranges |
| Microsoft Traffic Bypass | No | Microsoft endpoints, left to its own profile |
| Custom Acquire | Yes | Any IP, range, subnet or FQDN, any port |
| Default Acquire | No | TCP ports 80 and 443 only, lowest precedence |
| **Agentic Acquire** | No | All web traffic from local AI agents on the device[^gsa-ia-profile] |

**The trap. Microsoft's procedure for enabling Agentic Acquire says to disable the Custom Acquire and Default Acquire policies.**[^gsa-ia-profile] Read literally, a tenant that turns on agent acquisition stops acquiring ordinary user traffic on TCP 80 and 443, the basis of every other Internet Access control. Microsoft frames it as a side-by-side deployment with another secure web gateway,[^gsa-ia-profile] and never says whether Agentic Acquire alone meets the forwarding-profile prerequisite (**Q-13.1**).[^gsa-agent-discovery]

| Client and feature | Minimum version |
|---|---|
| Agentic Acquire | Windows `2.31.125`, macOS `1.1.26030604`[^gsa-ia-profile] |
| Local agent **type** discovery, Windows | client version `2.34.222.0` or later[^gsa-agent-discovery] |

Microsoft publishes no single floor (**Q-13.3**): a fleet between the two forwards agentic traffic and still shows no agent type.

**Status, printed rather than resolved.** The Ignite 2026 Book of News (2026-11-19) calls agentic traffic acquisition generally available.[^book-of-news-2026] The Microsoft Entra blog, updated 2026-11-23, heads it "(preview)".[^entra-ignite-blog] Learn documents the policy with no label (2026-10-27),[^gsa-ia-profile] so this book follows the later sources and labels it Preview. Agentic *acquisition* is the policy; AI agent *discovery* is the inventory on top, and Learn labels only that preview.[^gsa-agent-discovery]

**TLS inspection gates the rest.** It decrypts HTTPS at the service edge,[^gsa-tls-concept] and without it Global Secure Access cannot parse or enforce MCP policy, which travels in the encrypted payload.[^gsa-mcp-firewall] The **Default action** is **Inspect**; creating a policy auto-creates a system bypass for destinations that break under inspection, plus an editable one for four sensitive web categories.[^gsa-tls-howto] The root certificate must reach **Trusted Root Certification Authorities** on the device,[^gsa-tls-howto] and inspection gates prompt injection protection too.[^gsa-prompt-injection]

**QUIC, honestly.** The TLS setup page (2026-08-28) says to block QUIC from the device, QUIC being unsupported in Internet Access.[^gsa-tls-howto] Known limitations (2026-11-30) supersedes it, and this book follows the later page: keep QUIC enabled, acquire UDP 443 with **Custom Acquire**, block it with cloud firewall, since end-to-end forwarding is unsupported and Default Acquire on TCP 443 does not acquire UDP 443.[^gsa-limitations][^gsa-cloud-firewall] That collides with the Agentic Acquire trap, which disables Custom Acquire (**Q-13.2**).

**The least-privilege seam.** The Global Secure Access Administrator role cannot create Conditional Access policies or manage user and group assignments; Microsoft's table marks only Global Administrator and Application Administrator for those, and reading **Discovered agents** needs only Global Secure Access Log Reader.[^gsa-roles][^gsa-agent-discovery]

### P13.4 Stand up the network path

| Field | Value |
|---|---|
| Owner role (least privilege) | **Global Secure Access Administrator** for profile, acquisition and TLS policies; **Application Administrator**, or Global Administrator under PIM, for user and group assignment; **Global Secure Access Log Reader** to read **Discovered agents**;[^gsa-roles][^gsa-agent-discovery] **Conditional Access Administrator** only to scope TLS by security profile[^gsa-tls-howto] |
| Day label | Day 1 |
| Prerequisites | A Global Secure Access license;[^gsa-agent-discovery] an active, enabled certificate authority;[^gsa-tls-howto] devices Microsoft Entra joined or hybrid joined, never **registered**, which carries Private Access traffic only and so acquires nothing; local administrator rights, and the Arm64 installer on Arm devices;[^gsa-client-windows] no virtual-machine host, no Hyper-V external virtual switch[^gsa-limitations] |
| Status of each feature used | AI agent discovery (Preview; Learn, 2026-11-22); Agentic Acquire (Preview, this book's label; no banner on Learn, 2026-10-27); TLS inspection (No label; Learn, 2026-08-28); cloud firewall (Preview; Learn, 2026-10-27) |
| Steps | **Microsoft publishes a Global Secure Access sequence but none across the four services; this order is this guide's.**[^gsa-mcp-firewall] 1. **Global Secure Access** > **Connect** > **Traffic forwarding**; enable the Internet Access profile, and the Microsoft traffic profile beside it.[^gsa-ia-profile] 2. Assign it to users and devices; until then it does nothing. **Propagation: clients refresh the profile every five minutes,[^gsa-forwarding] a rule takes 10 to 20 minutes to appear (if not, disable and re-enable the profile),[^gsa-ia-profile] and Internet Access rules up to 15 minutes to reach clients.**[^gsa-mcp-firewall] A check inside those windows proves nothing. 3. Install the Windows client; disable DNS over HTTPS.[^gsa-client-windows] 4. At **Secure** > **TLS inspection policies** > **Create policy**, review the auto-created rules, link the policy to the **Baseline profile**, deploy the root certificate.[^gsa-tls-howto] 5. Keep QUIC enabled; acquire UDP 443 with **Custom Acquire**, block it with cloud firewall.[^gsa-limitations] 6. Only now read **Global Secure Access** > **Agents** > **Discovered agents**.[^gsa-agent-discovery] |
| Rollback | All reversible. Microsoft documents the teardown order: unlink the policy, delete it, remove the certificate.[^gsa-tls-howto] Disabling the profile stops acquisition at the next refresh[^gsa-forwarding] |
| Evidence produced and where it lands | Discovered-agent rows and the export;[^gsa-agent-discovery] `NetworkAccessGenerativeAIInsights` rows once Generative AI Insights and its Entra diagnostic setting are on, whose content field holds up to 65 KB per event[^gsa-genai-insights] |
| Acceptance test | AT-13.2 |
| Verified on | 2026-12-10 |
| Lab status | Not yet run |

## 13.5 The Azure landing zone

This section builds the resource group and stops: the gateway belongs to [Chapter 24](/guides/agent-365/tool-gateways), per-service connections to [Appendix M](/guides/agent-365/integration-matrix), the activity sync to [Chapter 11](/guides/agent-365/evidence-logging-audit-retention). Six steps, in this guide's order.

1. **Subscription, resource group, region.** Three constraints bind it: the AI Gateway's region list,[^aigw-regions] the Application Insights region, which stores synced activity and so carries the residency obligation,[^a365-activity-sync] and the rule that a Foundry resource shares its virtual network's region.[^fdy-net-options] Residency decides a conflict.
2. **Log Analytics workspace**, for later chapters' queries, not for the sync: step 3 brings its own.[^a365-activity-sync] One permission creates it: `Microsoft.OperationalInsights/workspaces/write` on the resource group, carried by Log Analytics Contributor.[^azmon-workspace]
3. **Application Insights, workspace-based**, since classic resources are retired.[^azmon-appi-workspace] Select **Enable OTLP support** at creation: it cannot be added afterward, and a resource built without it must be built again.[^a365-activity-sync] OpenTelemetry is the model throughout.[^azmon-otel-overview] The sync, its three roles and the `OTelSpans` query belong to Chapter 11's P11.6 and AT-11.4. On the direct route, `403` means a missing app role or tenant mismatch; `200` with `"reason": "tenant_not_licensed"` an unlicensed tenant (closes CM Q37; Appendix B records it as conflict C15).[^a365-direct-otel]
4. **Key Vault**, created with `Key Vault Secrets Officer` as the minimal role. Connect it at step 6, before any other connection: Microsoft requires a resource with no existing connections, allows one per resource and does not migrate secrets.[^fdy-keyvault] Without one, Foundry keeps connection details in a Microsoft-managed vault, and deleting the vault breaks the Foundry resource.[^fdy-keyvault]
5. **The gateway decision.** Record it now; build it in Chapter 24.

| Option | Agent 365 tool governance | The date that matters |
|---|---|---|
| API Management v1 tiers | Not supported[^apim-agent365] | — |
| API Management v2 tiers | Inventory, server block and unblock; no tool-level control[^apim-agent365] | — |
| API Management `AIGateway` SKU, the AI Gateway tier | The only tier documented for tool-level blocking, tool activity observability and tool threat protection, and only with a static list of allowed tools[^apim-agent365] | **Stops working 2027-01-15**[^aigw-migrate] |
| AI Gateway resource (`Microsoft.ApiManagement/aigateways`) | Whether Agent 365 treats it as the "AI Gateway tier" is undocumented (Q15);[^aigw-overview] networking read-only after creation[^aigw-quickstart] | New resource type from 2026-10-14[^aigw-migrate] |

That date belongs in [the deadline register](/guides/agent-365/deadline-register); Agent 365 never routes agents through a customer-hosted gateway on its own.[^apim-agent365]

6. **Foundry Standard setup — the irreversible network decision**, whose caller needs `Storage Blob Data Contributor` and `Cosmos DB Operator` beyond deployment rights.[^fdy-vnet] Check tool support first: Microsoft states some agent tools are unsupported behind a virtual network, and some reach the public internet anyway.[^fdy-net-options] Network injection is part of the create-resource flow and cannot be added later; moving means new projects. The subnet is delegated to `Microsoft.App/environments`, not shared with a second Foundry resource, at least `/27` with `/24` or larger for production, and cannot be resized.[^fdy-net-options] Its address space must be RFC 1918 or RFC 6598 private.[^fdy-vnet] Outbound settings cannot be updated: Foundry must be redeployed,[^fdy-private-link] and a managed virtual network is the alternative.[^fdy-managed-vnet]

## Acceptance tests

Both follow the method in [Chapter 5](/guides/agent-365/acceptance-test-method). Neither has been run.

### AT-13.1 The endpoint floor

AT-13.1 [C-DISC V6] · Day 0 · COs: CO1 · Lab status: Not yet run · Expected result: Pass when one qualifying device yields one **Local agents** row and exactly one `AgentId` after `summarize arg_max(Timestamp, Name, Version, LifecycleStatus, RawAgentInfo) by AgentId`; Gap on any leg whose documented outcome does not appear.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A Windows 11 device meeting P13.1 in full, with one cataloged local agent installed and used once[^mde-discover-local-agents] | None; this confirms the floor, not an enforcement | One row under **Local agents**; one current profile per `AgentId`, `Platform == "LocalAgents"`, `LifecycleStatus` outside `("Deleted", "Uninstalled")`. Raw rows exceed one: the table records every profile update[^mde-discover-local-agents] | Defender inventory; the `AgentsInfo` query; Device Inventory from P13.2, which cross-checks OpenClaw only[^intune-properties] | Four legs. 1. Antivirus passive: no MCP server configuration discovery.[^mde-discover-local-agents] 2. Unmanaged device: nothing. 3. WSL with Claude Code, Codex CLI or GitHub Copilot CLI: an agent row — preview — but no MCP data, all three carrying a dash in *Discovers MCP*; any other agent there is undocumented.[^mde-support-matrix] 4. Native Linux desktop: no Linux rows in the matrix, so nothing, despite the December 2026 release[^mde-whatsnew][^mde-support-matrix] | Uninstall. A reinstall can be reissued with a new `AgentId`,[^mde-discover-local-agents] so a row count is not a device count |

### AT-13.2 The network floor

AT-13.2 [C-DISC V9] · Day 1 · COs: CO1, CO4 · Lab status: Not yet run · Expected result: Pass when the outbound call yields a discovered-agent row with non-zero transactions; Gap recorded for every bypass leg that stays invisible.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| The AT-13.1 device, joined or hybrid joined, never registered; client `2.34.222.0` or later; profile enabled **and assigned**; TLS inspection linked; certificate trusted;[^gsa-agent-discovery][^gsa-tls-howto] `Microsoft 365 E3`, Frontier opt-in and Intune enrollment, or that pane is empty for licensing reasons[^a365-local-agents] | Run one cataloged local agent so it calls out | A row under **Discovered agents** with a client platform value and non-zero transactions, and network-sourced fields on the **Local Agents (Frontier)** page[^gsa-agent-discovery][^a365-local-agents] | That list and its export;[^gsa-agent-discovery] the Local Agents details pane;[^a365-local-agents] `NetworkAccessGenerativeAIInsights`, only where the Entra diagnostic setting exists — no step here creates it[^gsa-genai-insights] | Four legs. 1. Inspection off: a thinner row or none, since MCP messages sit in the encrypted payload.[^gsa-mcp-firewall] 2. QUIC with no UDP 443 handling: nothing.[^gsa-limitations] 3. A local MCP server over stdio: nothing on the network path. 4. WSL, never acquired by a host client, so a WSL-hosted agent is invisible whatever `.wslconfig` says; and WSL 2 connections may be blocked unless `dnsTunneling` is false, which sends all WSL traffic direct to the network.[^gsa-limitations] | Unlink, delete, remove the certificate.[^gsa-tls-howto] Export first |

## Rollback and blast radius

| Step | Reversible | Who feels it | How long |
|---|---|---|---|
| P13.1 active mode or offboarding | Yes | A product expecting passive; security operations | Immediate; rows persist |
| P13.2 catalog policy | Category level only | Nobody | Visible 28 days after deletion[^intune-properties] |
| P13.3 toggle | Yes | Cloud discovery | Off at once; on up to 2 hours[^mda-mde-integration] |
| P13.4 forwarding profile | Yes | Every assigned user | Refresh every 5 minutes[^gsa-forwarding] |
| P13.4 TLS inspection | Yes, in documented order | Inspected categories | Unlink, delete, remove certificate[^gsa-tls-howto] |
| 13.5 Log Analytics workspace | Yes | Nobody yet | 14-day soft delete; the name stays reserved[^azmon-workspace] |
| 13.5 Application Insights OTLP | **No** | The sync and everything downstream | Create the resource again, repoint the sync[^a365-activity-sync] |
| 13.5 Foundry network model | **No** | Every project on the account | Permanent; new projects needed[^fdy-net-options] |

Rows already written survive offboarding, and a tenant that disabled Custom Acquire and Default Acquire must re-enable them by hand.[^gsa-ia-profile] Every propagation window is printed beside its step; a test inside one proves nothing.

## What this chapter does not cover

- **stdio MCP traffic**, invisible to every control here (gap B21); that MCP firewall rules can silently never match is a lead only [community].
- **The Agent 365 Block action** (gap B19), owned by Chapters 29 and 30 (planned): blocking a Node.js agent blocks every agent of that run type on managed devices, 15 minutes to 8 hours after the Intune policy lands,[^a365-local-agents] and the OpenClaw baseline blocks outbound TCP from Node.js executables.[^intune-openclaw]
- **Gateway configuration** and **MCP firewall rules**, [Chapter 24](/guides/agent-365/tool-gateways); **Conditional Access**, [Chapter 21](/guides/agent-365/conditional-access-kill-switches).
- **Local agents in `Total agents`** — counted by design, but tenant-wide inclusion is not available yet (gap B12)[^a365-total-agents] — and the Shadow AI page's scope,[^a365-shadow-ai] Chapter 16 (planned); **cloud-agent traffic from Power Platform**, forwarded by another route.[^gsa-cs-agents]
- **Runtime protection limits** (gap B20): Windows only, certificate-pinned and HTTP/3 agents uncovered.[^mde-support-matrix] Which role may press Block (Q23), and what a macOS fleet sees (Q40), stay open.

## How this chapter was made

This chapter was researched and drafted with AI assistance from Microsoft pages read on 2026-12-10, each re-fetched and compared against the dates recorded a week earlier. Every product statement was checked against its cited page, and every sequence Microsoft does not publish is labeled as this guide's recommendation. The author reviews and approves each chapter before release.

## Sources
[^mde-discover-local-agents]: Microsoft Learn, "Discover local AI agents with Microsoft Defender for Endpoint" (last updated 2026-11-02; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents>
[^mde-discovery-overview]: Microsoft Learn, "Local AI agent discovery with Microsoft Defender for Endpoint" (last updated 2026-11-02; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/local-agent-discovery-overview>
[^mde-support-matrix]: Microsoft Learn, "Microsoft Defender for Endpoint AI agent support matrix" (last updated 2026-11-12; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix>
[^mde-health]: Microsoft Learn, "Investigate agent health issues" (last updated 2024-11-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/health-status>
[^mde-mac-health]: Microsoft Learn, "Troubleshoot agent health issues" (last updated 2025-06-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/mac-health-status>
[^mde-av-compat]: Microsoft Learn, "Microsoft Defender Antivirus compatibility with other security products" (last updated 2026-08-21; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-compatibility>
[^mde-av-windows]: Microsoft Learn, "Microsoft Defender Antivirus in Windows Overview" (last updated 2026-10-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-antivirus-windows>
[^mde-onboard-configure]: Microsoft Learn, "Configure Microsoft Defender for Endpoint capabilities" (last updated 2024-09-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/onboard-configure>
[^mde-onboard-windows]: Microsoft Learn, "Onboard Windows client devices to Microsoft Defender for Endpoint" (last updated 2025-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/onboard-windows-client>
[^mde-mac-intune]: Microsoft Learn, "Deploy Microsoft Defender for Endpoint on macOS with Microsoft Intune" (last updated 2026-09-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/mac-install-with-intune>
[^mde-whatsnew]: Microsoft Learn, "New features in Microsoft Defender for Endpoint" (last updated 2026-12-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint>
[^mda-mde-integration]: Microsoft Learn, "Integrate Microsoft Defender for Endpoint with Microsoft Defender for Cloud Apps" (last updated 2026-07-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-cloud-apps/mde-integration>
[^mda-risk-score]: Microsoft Learn, "Find your cloud app and calculate risk scores" (last updated 2026-07-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-cloud-apps/risk-score>
[^defender-whats-new]: Microsoft Learn, "What's new in Microsoft Defender XDR" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/whats-new>
[^gsa-agent-discovery]: Microsoft Learn, "AI agent discovery in Global Secure Access (preview)" (last updated 2026-11-22; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery>
[^gsa-forwarding]: Microsoft Learn, "Tutorial: Enable Internet Access traffic forwarding" (last updated 2026-03-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/tutorial-internet-access-enable-traffic-forwarding>
[^gsa-ia-profile]: Microsoft Learn, "How to manage the Internet Access traffic forwarding profile" (last updated 2026-10-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-manage-internet-access-profile>
[^gsa-tls-howto]: Microsoft Learn, "Configure Transport Layer Security inspection policies" (last updated 2026-08-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-transport-layer-security>
[^gsa-tls-concept]: Microsoft Learn, "What is Transport Layer Security inspection?" (last updated 2026-08-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/concept-transport-layer-security>
[^gsa-limitations]: Microsoft Learn, "Known limitations for Global Secure Access" (last updated 2026-11-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/reference-current-known-limitations>
[^gsa-cloud-firewall]: Microsoft Learn, "Configure cloud firewall for Global Secure Access clients (preview)" (last updated 2026-10-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-cloud-firewall-clients>
[^gsa-mcp-firewall]: Microsoft Learn, "Configure Global Secure Access MCP firewall to secure MCP traffic (preview)" (last updated 2026-08-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall>
[^gsa-genai-insights]: Microsoft Learn, "Generative AI Insights in Global Secure Access (preview)" (last updated 2026-06-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/concept-generative-ai-insights>
[^gsa-client-windows]: Microsoft Learn, "Install the Global Secure Access client for Windows" (last updated 2026-11-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-install-windows-client>
[^gsa-roles]: Microsoft Learn, "Microsoft Global Secure Access built-in roles" (last updated 2026-03-13; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/reference-role-based-permissions>
[^gsa-cs-agents]: Microsoft Learn, "Learn about Secure Web And AI Gateway for Microsoft Copilot Studio agents" (last updated 2025-11-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/concept-secure-web-ai-gateway-agents>
[^gsa-prompt-injection]: Microsoft Learn, "Protect enterprise generative AI applications with prompt injection protection" (last updated 2026-08-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-ai-prompt-injection-protection>
[^intune-assign]: Microsoft Learn, "Assign policies in Microsoft Intune" (last updated 2026-06-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/intune/device-configuration/assign-device-profile>
[^intune-properties]: Microsoft Learn, "Use Intune properties catalog to collect device properties from Windows devices" (last updated 2026-07-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/intune/device-configuration/collect-device-properties>
[^intune-openclaw]: Microsoft Learn, "Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune" (last updated 2026-05-29; accessed 2026-12-10). <https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings>
[^a365-local-agents]: Microsoft Learn, "Local agents in Microsoft 365 admin center (Preview)" (last updated 2026-09-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local>
[^a365-shadow-ai]: Microsoft Learn, "Shadow AI in Microsoft 365 admin center (Preview)" (last updated 2026-08-25; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai>
[^a365-total-agents]: Microsoft Learn, "Understand the total agent count in Microsoft Agent 365" (last updated 2026-11-18; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count>
[^azmon-workspace]: Microsoft Learn, "Create a Log Analytics workspace" (last updated 2026-08-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/logs/quick-create-workspace>
[^azmon-appi-workspace]: Microsoft Learn, "Create and configure Application Insights resources" (last updated 2026-08-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/app/create-workspace-resource>
[^azmon-otel-overview]: Microsoft Learn, "Introduction to Application Insights - OpenTelemetry observability" (last updated 2025-11-14; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/azure-monitor/app/opentelemetry-overview>
[^a365-activity-sync]: Microsoft Learn, "Agent activity sync to Azure Monitor overview (preview)" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor>
[^a365-direct-otel]: Microsoft Learn, "Integrate agent observability using direct OTel" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-integration>
[^apim-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and Azure API Management (preview)" (last updated 2026-09-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/agent-365>
[^aigw-migrate]: Microsoft Learn, "Migrate from the AI Gateway tier in API Management" (last updated 2026-10-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource>
[^aigw-overview]: Microsoft Learn, "What is AI Gateway?" (last updated 2026-10-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/overview>
[^aigw-regions]: Microsoft Learn, "Region availability and scalability" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/region-availability>
[^aigw-quickstart]: Microsoft Learn, "Quickstart: Create an AI Gateway" (last updated 2026-10-22; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/quickstart-create-ai-gateway>
[^fdy-net-options]: Microsoft Learn, "Networking options for Foundry Agent Service" (last updated 2026-10-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/networking-options>
[^fdy-vnet]: Microsoft Learn, "Set up private networking for Foundry Agent Service" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/virtual-networks>
[^fdy-private-link]: Microsoft Learn, "How to configure network isolation for Microsoft Foundry" (last updated 2026-12-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/how-to/configure-private-link>
[^fdy-keyvault]: Microsoft Learn, "Set up an Azure Key Vault connection in Microsoft Foundry" (last updated 2026-08-14; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/how-to/set-up-key-vault-connection>
[^fdy-managed-vnet]: Microsoft Learn, "Configure managed virtual network for Microsoft Foundry projects" (last updated 2026-08-18; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/how-to/managed-virtual-network>
[^book-of-news-2026]: Microsoft, "Microsoft Ignite 2026 Book of News" (last updated 2026-11-19; accessed 2026-12-10). <https://news.microsoft.com/events/ignite/2026/book-of-news/>
[^entra-ignite-blog]: Microsoft Entra Blog, "AI is changing access: see how Microsoft Entra helps you stay ahead" (last updated 2026-11-23; accessed 2026-12-10). <https://techcommunity.microsoft.com/blog/microsoft-entra-blog/ai-is-changing-access-see-how-microsoft-entra-helps-you-stay-ahead-/4556456>
