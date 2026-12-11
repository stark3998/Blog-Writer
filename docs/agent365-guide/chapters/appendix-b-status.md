---
title: "Appendix B. License and status matrix"
slug: "status"
part: "Appendices"
chapter: "B"
order: 1002
summary: "Status, license, service-description tier and GCC availability for each Agent 365 capability, with conflicts between dated Microsoft sources."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses: ["Microsoft Agent 365 or Microsoft 365 E7", "Microsoft 365 E5, or Microsoft 365 E3 with Defender Suite and Purview Suite", "Microsoft Entra ID P1 or P2, Entra Internet Access or Entra Suite", "Microsoft Defender for Endpoint Plan 2", "Microsoft 365 Copilot (Frontier program, Business Analytics)", "Pay-as-you-go and Copilot Credits (Purview, Windows 365 for Agents, Resources for Agents, Copilot Studio, Work IQ)"]
  roles: ["AI Administrator", "AI Reader", "Global Administrator", "Conditional Access Administrator", "Security Administrator", "Compliance Administrator", "Lifecycle Workflows Administrator", "Power Platform Administrator", "Office Apps Administrator", "Security Operator", "Security Reader", "Global Reader", "Reports Reader", "User Experience Success Manager", "Intune Administrator", "Global Secure Access Log Reader", "A365 MCP Gateway Policy Operator"]
control_objectives: ["CO1", "CO2", "CO3", "CO4", "CO5", "CO6", "CO7", "CO8", "CO9", "CO10"]
features:
  - name: "Agent 365 governance actions in the Microsoft 365 admin center"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions"
    source_date: 2026-09-23
  - name: "Conditions-based rules for agent lifecycle actions"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Agent 365 policy templates"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template"
    source_date: 2026-07-08
  - name: "AI-template scenarios and AI teammates in policy templates"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template"
    source_date: 2026-07-08
  - name: "Tenant-wide tool control (Agent and plugin access)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
  - name: "Plugins and skills governance"
    status: "GA"
    evidence: "documented"
    source: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
  - name: "Tools registry"
    status: "GA"
    evidence: "documented"
    source: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
  - name: "Tool requests"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
  - name: "Multi-tenant management"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-multi-tenant"
    source_date: 2026-11-09
  - name: "Agent 365 registry Graph API"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
  - name: "Agent Registry"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
  - name: "Dynamic agent risk in the agent registry"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
  - name: "Connected platforms (registry sync)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms"
    source_date: 2026-11-05
  - name: "Anthropic Claude connected-platform integration"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-anthropic-claude"
    source_date: 2026-09-28
  - name: "Agent Map"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map"
    source_date: 2026-10-15
  - name: "Local Agents page"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
  - name: "Shadow AI page"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai"
    source_date: 2026-08-25
  - name: "Defender AI agent inventory"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory"
    source_date: 2026-12-01
  - name: "Local AI agent discovery in Defender for Endpoint"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
  - name: "Microsoft Entra Agent ID"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
  - name: "Automatic Agent ID creation for Copilot Studio agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
  - name: "Conditional Access for agent identities"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
  - name: "Conditional Access for agent users"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities"
    source_date: 2026-07-31
  - name: "Agent risk condition in Conditional Access"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents"
    source_date: 2026-07-31
  - name: "ID Protection for agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin"
    source_date: 2026-11-06
  - name: "Access packages for agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview"
    source_date: 2026-11-16
  - name: "Lifecycle Workflows sponsor tasks"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-governance/agent-sponsor-tasks"
    source_date: 2025-10-25
  - name: "Agent ID lifecycle policies"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy"
    source_date: 2026-10-13
  - name: "Default inactivity policy for agent identities"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy"
    source_date: 2026-10-13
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
  - name: "Global Secure Access MCP firewall"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall"
    source_date: 2026-08-06
  - name: "Global Secure Access prompt injection protection"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-ai-prompt-injection-protection"
    source_date: 2026-08-28
  - name: "Agent 365 Tools Gateway for Azure AI Gateway and LiteLLM"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
  - name: "Agent 365 with Azure API Management"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
  - name: "Agent 365 with the AI Gateway resource"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365"
    source_date: 2026-09-24
  - name: "Tool threat protection in AI Gateway"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
  - name: "Bring-your-own MCP server"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
  - name: "Defender real-time protection for Agent 365 Tooling Servers"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Defender real-time protection for Foundry and Copilot Studio agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Legacy Copilot Studio onboarding for Defender real-time protection"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Runtime protection for local AI agents in Defender for Endpoint"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection"
    source_date: 2026-11-20
  - name: "Intune blocking of OpenClaw"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai"
    source_date: 2026-08-25
  - name: "Local AI Agent Baseline - OpenClaw"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings"
    source_date: 2026-05-29
  - name: "Device compliance in agents' Conditional Access"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-agent-user"
    source_date: 2026-07-31
  - name: "Automatic Intune enrollment of Windows 365 for Agents endpoints"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Windows 365 for Agents"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/windows-365/agents/whats-new"
    source_date: 2026-11-17
  - name: "Copilot Studio external threat detection"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider"
    source_date: 2026-12-01
  - name: "Power Platform advanced connector policies"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies"
    source_date: 2026-11-18
  - name: "Microsoft Purview for Agent 365"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/ai-agent-365"
    source_date: 2026-05-01
  - name: "Insider Risk Management Risky Agents policy"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/insider-risk-management-monitoring-agents"
    source_date: 2026-08-04
  - name: "Purview pay-as-you-go billing for AI interactions outside Microsoft 365"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/purview-billing-models"
    source_date: 2026-01-05
  - name: "Purview for Copilot Studio agents on non-Microsoft channels, Foundry and Entra-registered AI apps"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/ai-azure-foundry"
    source_date: 2026-05-01
  - name: "Agent 365 usage insights for first-party (1P) agents"
    status: "GA"
    evidence: "documented"
    source: "https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753"
    source_date: 2026-12-02
  - name: "Agent 365 usage insights for third-party (3P) agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Agent 365 SDK and direct OpenTelemetry ingestion"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Third-party agent observability"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability"
    source_date: 2026-12-07
  - name: "Observability for connected platforms"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms"
    source_date: 2026-11-05
  - name: "Agent activity sync to Azure Monitor"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
  - name: "Agent 365 observability logs in Defender, with investigation and hunting"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
  - name: "Agent 365 observability log collection in Defender (Microsoft 365 connector)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
  - name: "Defender threat detection for agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
  - name: "Dynamic agent risk in Microsoft Defender"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment"
    source_date: 2026-12-10
  - name: "AgentsInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
  - name: "BehaviorInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table"
    source_date: 2026-01-12
  - name: "ISOC in Microsoft Defender"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/isoc-overview"
    source_date: 2026-10-22
  - name: "AI agent discovery in Global Secure Access"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery"
    source_date: 2026-11-22
  - name: "Microsoft Sentinel data lake"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
  - name: "Microsoft Sentinel MCP server"
    status: "GA"
    evidence: "documented"
    source: "https://techcommunity.microsoft.com/blog/microsoft-security-blog/microsoft-sentinel-mcp-server---generally-available-with-exciting-new-capabiliti/4470125"
    source_date: 2025-11-18
  - name: "Microsoft Sentinel MCP entity analyzer"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
  - name: "Microsoft Sentinel MCP graph tool"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
  - name: "Microsoft Agent 365"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/overview"
    source_date: 2026-12-03
  - name: "Agent 365 Cost Management for first-party (1P) spend: dashboards, spending policies and alerts, chargeback"
    status: "Preview"
    evidence: "documented"
    source: "https://news.microsoft.com/events/ignite/2026/book-of-news/"
    source_date: 2026-11-19
  - name: "Agent 365 Cost Management for third-party (3P) spend"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Agent 365 action center"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Copilot cost management page"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits"
    source_date: 2026-12-10
  - name: "Use case classification in Cowork and Agent 365"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/business-use-case-for-agents"
    source_date: 2026-11-16
  - name: "Agent 365 Business Analytics"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/a365-business-analytics/introduction"
    source_date: 2026-11-23
  - name: "End-user views of costs, credits and task history"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "Windows 365 for Agents billing through Agent 365"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/windows-365/agents/whats-new"
    source_date: 2026-11-17
  - name: "Microsoft 365 Resources for Agents"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents"
    source_date: 2026-12-04
  - name: "Agent instances and AI teammates"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/onboard"
    source_date: 2026-11-30
  - name: "Partner AI teammate agents"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/third-party-agents"
    source_date: 2026-10-01
  - name: "Copilot Studio agent accounts"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account"
    source_date: 2026-10-15
  - name: "Foundry autopilots"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/agent-365"
    source_date: 2026-12-07
  - name: "Agent 365 MCP servers in Foundry"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/mcp-authentication"
    source_date: 2026-12-05
  - name: "Project Opal on Windows 365 for Agents"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/windows-365/agents/introduction-windows-365-for-agents"
    source_date: 2026-07-23
  - name: "Autopilot in Microsoft Copilot"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/autopilot/overview"
    source_date: 2026-11-10
  - name: "Agent 365 Frontier"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
  - name: "Agent 365 Cost Management for first-party (1P) spend: spend and impact, model families, delegation, credit requests and Graph APIs"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
  - name: "AI Gateway tier in Azure API Management (AIGateway SKU)"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
  - name: "Agent 365 data collection for Microsoft Foundry"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection"
    source_date: 2026-12-10
  - name: "Agent 365 data collection for third-party agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
  - name: "Microsoft Frontier program"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier"
    source_date: 2026-11-16
  - name: "Local agent blocking (Block agent)"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
  - name: "Block and delete for Foundry agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
  - name: "Work IQ"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/cli"
    source_date: 2026-09-25
  - name: "Work IQ MCP retrieve tool"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/overview"
    source_date: 2026-11-10
  - name: "Workload-specific Microsoft 365 MCP servers"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview"
    source_date: 2026-11-18
  - name: "Copilot Studio agent quarantine API"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-api-quarantine"
    source_date: 2026-07-14
  - name: "Approved tools policy for Foundry agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools"
    source_date: 2026-11-17
  - name: "Foundry agent guardrails"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview"
    source_date: 2026-11-02
  - name: "Foundry governance (formerly Foundry Control Plane) custom agents"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/register-custom-agent"
    source_date: 2026-10-28
  - name: "Copilot Studio agent billing (standard harness)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management"
    source_date: 2026-11-24
  - name: "Security Copilot inclusion for Microsoft 365 E5 and E7"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion"
    source_date: 2026-06-19
  - name: "Purview Audit (Standard) for Microsoft Copilot interactions"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description"
    source_date: 2026-11-18
  - name: "Agent 365 observability signals"
    status: "No label"
    evidence: "documented"
    source: "https://www.microsoft.com/licensing/faqs/122"
    source_date: null
sources:
  - key: "a365-overview"
    title: "Overview of Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/overview"
    source_date: 2026-12-03
    accessed: 2026-12-10
  - key: "a365-sd"
    title: "Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "licensing-faq"
    title: "Microsoft Licensing FAQs: Microsoft Agent 365"
    url: "https://www.microsoft.com/licensing/faqs/122"
    source_date: null
    accessed: 2026-12-03
  - key: "copilot-e3-e5-e7"
    title: "Compare Microsoft Copilot in Microsoft 365 E3, E5, and E7"
    url: "https://learn.microsoft.com/en-us/copilot/plan/compare-copilot-e3-e5-e7"
    source_date: 2026-10-28
    accessed: 2026-12-03
  - key: "idg-licensing-fundamentals"
    title: "Microsoft Entra ID Governance licensing fundamentals"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/licensing-fundamentals"
    source_date: 2026-07-29
    accessed: 2026-12-03
  - key: "blog-frontier-suite"
    title: "Introducing the First Frontier Suite built on Intelligence + Trust"
    url: "https://blogs.microsoft.com/blog/2026/03/09/introducing-the-first-frontier-suite-built-on-intelligence-trust/"
    source_date: 2026-03-09
    accessed: 2026-12-03
  - key: "entra-licensing"
    title: "Microsoft Entra licensing"
    url: "https://learn.microsoft.com/en-us/entra/fundamentals/licensing"
    source_date: 2026-10-07
    accessed: 2026-12-03
  - key: "mde-discover-local-agents"
    title: "Discover local AI agents with Microsoft Defender for Endpoint"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents"
    source_date: 2026-11-02
    accessed: 2026-12-03
  - key: "secopilot-inclusion"
    title: "Learn about Security Copilot for Microsoft 365 E5 and E7 included customers"
    url: "https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion"
    source_date: 2026-06-19
    accessed: 2026-12-03
  - key: "a365-frontier"
    title: "Preview Microsoft Agent 365 features through the Frontier program"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
    accessed: 2026-12-03
  - key: "a365-agent-management"
    title: "Agent management in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview"
    source_date: 2026-12-04
    accessed: 2026-12-10
  - key: "a365-data-residency"
    title: "Data handling, data residency, and compliance in Agent 365 observability"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
    accessed: 2026-12-03
  - key: "a365-otel-concepts"
    title: "Agent 365 observability concepts"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts"
    source_date: 2026-10-01
    accessed: 2026-12-03
  - key: "foundry-a365-data"
    title: "Configure Agent 365 data collection for Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "foundry-a365-integration"
    title: "Microsoft Agent 365 integration with Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "tc-e7-a365-ga"
    title: "Microsoft 365 E7 and Agent 365 are now generally available"
    url: "https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295"
    source_date: 2026-05-01
    accessed: 2026-12-03
  - key: "blog-a365-ga"
    title: "Microsoft Agent 365, now generally available, expands capabilities and integrations"
    url: "https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/"
    source_date: 2026-05-01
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
  - key: "a365-agent-actions"
    title: "Governance and lifecycle actions for agents available in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions"
    source_date: 2026-09-23
    accessed: 2026-12-03
  - key: "a365-policy-templates"
    title: "Policy templates"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template"
    source_date: 2026-07-08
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
    accessed: 2026-12-03
  - key: "book-of-news-2026"
    title: "Microsoft Ignite 2026 Book of News"
    url: "https://news.microsoft.com/events/ignite/2026/book-of-news/"
    source_date: 2026-11-19
    accessed: 2026-12-03
  - key: "a365-tools-overview"
    title: "Overview of the Tools page in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-tools-overview"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "a365-multitenant"
    title: "Manage agents across multiple tenants in the Microsoft 365 admin center (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-multi-tenant"
    source_date: 2026-11-09
    accessed: 2026-12-03
  - key: "a365-registry"
    title: "Manage agent registry in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "a365-graph-api"
    title: "Graph API for agent registry and agent details"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/graph-api"
    source_date: 2026-02-24
    accessed: 2026-12-03
  - key: "entra-registry-convergence"
    title: "Agent Registry convergence with Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence"
    source_date: 2026-04-05
    accessed: 2026-12-03
  - key: "a365-connected-platforms"
    title: "Connected platforms in Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "a365-cp-anthropic"
    title: "Connect Anthropic Claude managed agents to Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-anthropic-claude"
    source_date: 2026-09-28
    accessed: 2026-12-03
  - key: "agent-map"
    title: "Use Agent Map in the Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map"
    source_date: 2026-10-15
    accessed: 2026-12-03
  - key: "a365-local-agents"
    title: "Local agents in Microsoft 365 admin center (Preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
    accessed: 2026-12-03
  - key: "a365-shadow-ai"
    title: "Shadow AI in Microsoft 365 admin center (Preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai"
    source_date: 2026-08-25
    accessed: 2026-12-03
  - key: "defender-ai-inventory"
    title: "Discover AI agents and assess security posture using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory"
    source_date: 2026-12-01
    accessed: 2026-12-10
  - key: "defender-ai-get-started"
    title: "Enable security for AI agents using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
    accessed: 2026-12-03
  - key: "mde-support-matrix"
    title: "Microsoft Defender for Endpoint AI agent support matrix"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
    accessed: 2026-12-03
  - key: "entra-agentid-whats-new"
    title: "What's new in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
    accessed: 2026-12-10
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
  - key: "entra-ca-agents"
    title: "Conditional Access for agents"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
    accessed: 2026-12-03
  - key: "entra-ca-autonomous"
    title: "Secure autonomous agents with Conditional Access"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents"
    source_date: 2026-07-31
    accessed: 2026-12-03
  - key: "entra-ca-target"
    title: "Target agent identities in Microsoft Entra Conditional Access policies"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities"
    source_date: 2026-07-31
    accessed: 2026-12-03
  - key: "entra-ca-agent-user"
    title: "Secure agents that act as users with Conditional Access"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-agent-user"
    source_date: 2026-07-31
    accessed: 2026-12-03
  - key: "entra-manage-agents"
    title: "Manage agent identities in your organization"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "entra-idp-agents"
    title: "Risky agents (preview)"
    url: "https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents"
    source_date: 2026-12-09
    accessed: 2026-12-10
  - key: "idg-agent-overview"
    title: "Governing Agent identities and access"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "idg-sponsor-tasks"
    title: "Agent identity sponsor tasks in Lifecycle Workflows"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/agent-sponsor-tasks"
    source_date: 2025-10-25
    accessed: 2026-12-03
  - key: "idg-default-inactivity"
    title: "Microsoft Entra Agent ID default inactivity policy (preview)"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy"
    source_date: 2026-10-13
    accessed: 2026-12-03
  - key: "idg-lifecycle-policies"
    title: "Entra Agent ID lifecycle policies"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/agent-lifecycle-policies"
    source_date: 2026-10-06
    accessed: 2026-12-03
  - key: "cs-sec-gov"
    title: "Key concepts - Copilot Studio security and governance"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-and-governance"
    source_date: 2026-09-24
    accessed: 2026-12-03
  - key: "gsa-cs-agents"
    title: "Learn about Secure Web And AI Gateway for Microsoft Copilot Studio agents"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-secure-web-ai-gateway-agents"
    source_date: 2025-11-03
    accessed: 2026-12-03
  - key: "gsa-overview"
    title: "What is Global Secure Access?"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/overview-what-is-global-secure-access"
    source_date: 2026-04-15
    accessed: 2026-12-03
  - key: "gsa-mcp-firewall"
    title: "Configure Global Secure Access MCP firewall to secure MCP traffic (preview)"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall"
    source_date: 2026-08-06
    accessed: 2026-12-03
  - key: "gsa-prompt-injection"
    title: "Protect enterprise generative AI applications with prompt injection protection"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-ai-prompt-injection-protection"
    source_date: 2026-08-28
    accessed: 2026-12-03
  - key: "a365-tools-gateway"
    title: "Manage Tools Gateway"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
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
  - key: "aigw-tool-threat"
    title: "Protect tool calls with tool threat protection in AI Gateway"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/policy-tool-threat"
    source_date: 2026-09-24
    accessed: 2026-12-03
  - key: "a365-byo-mcp"
    title: "Bring your own (BYO) MCP server"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "defender-rtp"
    title: "Protect AI agents in real time using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
    accessed: 2026-12-03
  - key: "mde-runtime"
    title: "Set up AI agent runtime protection with Microsoft Defender for Endpoint (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection"
    source_date: 2026-11-20
    accessed: 2026-12-03
  - key: "intune-openclaw"
    title: "Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune"
    url: "https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings"
    source_date: 2026-05-29
    accessed: 2026-12-03
  - key: "w365a-provisioning"
    title: "Create a provisioning policy (agents)"
    url: "https://learn.microsoft.com/en-us/windows-365/agents/create-provisioning-policy-agents"
    source_date: 2026-11-10
    accessed: 2026-12-03
  - key: "cs-external-threat-detection"
    title: "Enable external threat detection and protection for Copilot Studio custom agents (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider"
    source_date: 2026-12-01
    accessed: 2026-12-03
  - key: "pp-acp"
    title: "Advanced connector policies"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "purview-a365"
    title: "Use Microsoft Purview to manage data security & compliance for Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/purview/ai-agent-365"
    source_date: 2026-05-01
    accessed: 2026-12-03
  - key: "pv-cm-assessments"
    title: "Build and manage assessments in Compliance Manager"
    url: "https://learn.microsoft.com/en-us/purview/compliance-manager-assessments"
    source_date: 2026-07-01
    accessed: 2026-12-03
  - key: "pv-irm-agents"
    title: "Monitoring agents in Insider Risk Management"
    url: "https://learn.microsoft.com/en-us/purview/insider-risk-management-monitoring-agents"
    source_date: 2026-08-04
    accessed: 2026-12-03
  - key: "pv-billing"
    title: "Learn about Microsoft Purview billing models"
    url: "https://learn.microsoft.com/en-us/purview/purview-billing-models"
    source_date: 2026-01-05
    accessed: 2026-12-03
  - key: "pv-sd"
    title: "Microsoft Purview service description"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "a365-3p-observability"
    title: "Monitor third-party agent activity in Microsoft Agent 365 (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability"
    source_date: 2026-12-07
    accessed: 2026-12-10
  - key: "a365-activity-sync"
    title: "Agent activity sync to Azure Monitor overview (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
    accessed: 2026-12-03
  - key: "xdr-agent-detect"
    title: "Detect and investigate threats to AI agents using Microsoft Defender (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
    accessed: 2026-12-03
  - key: "def-posture"
    title: "Understand AI agent risk in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "defender-whats-new"
    title: "What's new in Microsoft Defender XDR"
    url: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "defender-agentsinfo"
    title: "AgentsInfo"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table"
    source_date: 2026-06-03
    accessed: 2026-12-03
  - key: "xdr-isoc-retention"
    title: "Data ingestion, retention, and billing for ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention"
    source_date: 2026-11-24
    accessed: 2026-12-03
  - key: "defender-behaviorinfo"
    title: "BehaviorInfo (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table"
    source_date: 2026-01-12
    accessed: 2026-12-03
  - key: "xdr-isoc-overview"
    title: "ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/isoc-overview"
    source_date: 2026-10-22
    accessed: 2026-12-03
  - key: "gsa-agent-discovery"
    title: "AI agent discovery in Global Secure Access (preview)"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery"
    source_date: 2026-11-22
    accessed: 2026-12-03
  - key: "sentinel-whats-new"
    title: "What's new in Microsoft Sentinel"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "sentinel-mcp-ga-blog"
    title: "Microsoft Sentinel MCP server - Generally Available With Exciting New Capabilities"
    url: "https://techcommunity.microsoft.com/blog/microsoft-security-blog/microsoft-sentinel-mcp-server---generally-available-with-exciting-new-capabiliti/4470125"
    source_date: 2025-11-18
    accessed: 2026-12-03
  - key: "sentinel-mcp-billing"
    title: "Understand Microsoft Sentinel MCP server pricing, limits, and availability"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-billing"
    source_date: 2026-05-04
    accessed: 2026-12-03
  - key: "copilot-credits-billing"
    title: "Understand usage-based billing and cost management for Copilot Credits"
    url: "https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "a365-use-cases"
    title: "Understand use case classification in Microsoft Cowork and Agent 365 (Frontier)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/business-use-case-for-agents"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "a365-business-analytics"
    title: "Introduction to Agent 365 Business Analytics (Frontier)"
    url: "https://learn.microsoft.com/en-us/a365-business-analytics/introduction"
    source_date: 2026-11-23
    accessed: 2026-12-03
  - key: "w365a-billing"
    title: "Set up billing for Windows 365 for Agents"
    url: "https://learn.microsoft.com/en-us/windows-365/agents/billing-w365a"
    source_date: 2026-07-31
    accessed: 2026-12-03
  - key: "a365-onboard"
    title: "Discover, create, and onboard agents with their own identity (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/onboard"
    source_date: 2026-11-30
    accessed: 2026-12-03
  - key: "a365-sdk"
    title: "Microsoft Agent 365 SDK overview"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-sdk"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "a365-partner-agents"
    title: "Ecosystem partner agents available in Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/third-party-agents"
    source_date: 2026-10-01
    accessed: 2026-12-03
  - key: "cs-agent-account"
    title: "Give your agent an account (Microsoft Copilot) (Frontier)"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account"
    source_date: 2026-10-15
    accessed: 2026-12-03
  - key: "fdy-autopilot"
    title: "Quickstart: Build your first autopilot"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/agent-365"
    source_date: 2026-12-07
    accessed: 2026-12-10
  - key: "fdy-mcp-auth"
    title: "Set up authentication for Model Context Protocol (MCP) tools"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/mcp-authentication"
    source_date: 2026-12-05
    accessed: 2026-12-10
  - key: "w365a-intro"
    title: "What is Windows 365 for Agents?"
    url: "https://learn.microsoft.com/en-us/windows-365/agents/introduction-windows-365-for-agents"
    source_date: 2026-07-23
    accessed: 2026-12-03
  - key: "m365-autopilot"
    title: "Autopilot (Frontier) overview"
    url: "https://learn.microsoft.com/en-us/copilot/autopilot/overview"
    source_date: 2026-11-10
    accessed: 2026-12-03
  - key: "m365-frontier-start"
    title: "Get started with the Microsoft Frontier Program"
    url: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier"
    source_date: 2026-11-16
    accessed: 2026-12-03
  - key: "mde-whatsnew"
    title: "New features in Microsoft Defender for Endpoint"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint"
    source_date: 2026-12-04
    accessed: 2026-12-10
  - key: "a365-otel-distro"
    title: "Microsoft OpenTelemetry Distro"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/microsoft-opentelemetry"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "sentinel-mcp-overview"
    title: "What is Microsoft Sentinel\u2019s support for Model Context Protocol (MCP)?"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-overview"
    source_date: 2026-05-07
    accessed: 2026-12-03
  - key: "blog-g7"
    title: "Introducing Microsoft 365 G7: Intelligence + Trust for the mission ahead"
    url: "https://www.microsoft.com/en-us/microsoft-cloud/blog/us-government/2026/09/15/introducing-microsoft-365-g7-intelligence-trust-for-the-mission-ahead/"
    source_date: 2026-10-01
    accessed: 2026-12-03
  - key: "gsa-limitations"
    title: "Known limitations for Global Secure Access"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/reference-current-known-limitations"
    source_date: 2026-11-30
    accessed: 2026-12-03
  - key: "cs-gcc"
    title: "Copilot Studio for US Government customers"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-gcc"
    source_date: 2026-07-20
    accessed: 2026-12-03
  - key: "pp-inventory"
    title: "Power Platform inventory"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/power-platform-inventory"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "a365-cloud-endpoints"
    title: "Configure the Agent 365 CLI for US Government clouds"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/configure-cloud-endpoints"
    source_date: 2026-10-20
    accessed: 2026-12-03
  - key: "aigw-migrate"
    title: "Migrate from the AI Gateway tier in API Management"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
    accessed: 2026-12-03
  - key: "mda-o365"
    title: "How Defender for Cloud Apps helps protect your Microsoft 365 environment"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/protect-office-365"
    source_date: 2026-07-03
    accessed: 2026-12-10
  - key: "a365-product"
    title: "Microsoft Agent 365"
    url: "https://www.microsoft.com/en-us/microsoft-agent-365"
    source_date: null
    accessed: 2026-12-03
  - key: "foundry-entra-admin"
    title: "Manage Microsoft Foundry agent availability as an administrator"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
    accessed: 2026-12-03
  - key: "cs-identities"
    title: "Agent identities and authentication for Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview"
    source_date: 2026-08-21
    accessed: 2026-12-03
  - key: "aigw-regions"
    title: "Region availability and scalability"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/region-availability"
    source_date: 2026-11-17
    accessed: 2026-12-03
  - key: "workiq-overview"
    title: "Work IQ overview"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq"
    source_date: 2026-11-19
    accessed: 2026-12-03
  - key: "workiq-cli"
    title: "Microsoft Work IQ CLI"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/cli"
    source_date: 2026-09-25
    accessed: 2026-12-03
  - key: "workiq-mcp"
    title: "Work IQ MCP overview"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/overview"
    source_date: 2026-11-10
    accessed: 2026-12-03
  - key: "workiq-policy"
    title: "Policy governance for Work IQ MCP"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp"
    source_date: 2026-06-16
    accessed: 2026-12-03
  - key: "a365-tooling-servers"
    title: "Understand MCP server options in Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "cs-quarantine"
    title: "Quarantine noncompliant agents with the Power Platform API"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-api-quarantine"
    source_date: 2026-07-14
    accessed: 2026-12-03
  - key: "fdy-govern-tools"
    title: "Govern tools in Microsoft Foundry (preview)"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools"
    source_date: 2026-11-17
    accessed: 2026-12-03
  - key: "foundry-guardrails"
    title: "Guardrails and controls overview in Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview"
    source_date: 2026-11-02
    accessed: 2026-12-03
  - key: "foundry-intervention"
    title: "Intervention points"
    url: "https://learn.microsoft.com/en-us/azure/foundry/guardrails/intervention-points"
    source_date: 2026-03-02
    accessed: 2026-12-03
  - key: "foundry-governance"
    title: "Foundry governance"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview"
    source_date: 2026-11-10
    accessed: 2026-12-03
  - key: "foundry-custom"
    title: "Register and manage custom agents"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/register-custom-agent"
    source_date: 2026-10-28
    accessed: 2026-12-03
  - key: "foundry-migrate-custom"
    title: "Migrate custom agents to external agents"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/migrate-custom-to-external-agent"
    source_date: 2026-10-27
    accessed: 2026-12-03
  - key: "pv-copilot-studio"
    title: "Use Microsoft Purview to manage data security & compliance for Microsoft Copilot Studio"
    url: "https://learn.microsoft.com/en-us/purview/ai-copilot-studio"
    source_date: 2026-05-01
    accessed: 2026-12-03
  - key: "pv-foundry"
    title: "Use Microsoft Purview to manage data security & compliance for Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/purview/ai-azure-foundry"
    source_date: 2026-05-01
    accessed: 2026-12-03
  - key: "pv-entra-apps"
    title: "Use Microsoft Purview to manage data security & compliance for Entra-registered AI apps"
    url: "https://learn.microsoft.com/en-us/purview/ai-entra-registered"
    source_date: 2026-05-01
    accessed: 2026-12-03
  - key: "sentinel-regions"
    title: "Geographical availability and data residency in Microsoft Sentinel"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/geographical-availability-data-residency"
    source_date: 2026-11-23
    accessed: 2026-12-03
  - key: "cs-billing"
    title: "Billing rates and management"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management"
    source_date: 2026-11-24
    accessed: 2026-12-03
  - key: "apim-ignite-blog"
    title: "What's new in Azure API Management at Microsoft Ignite 2026"
    url: "https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194"
    source_date: 2026-11-17
    accessed: 2026-12-03
  - key: "copilot-licensing"
    title: "License options for Microsoft Copilot"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-licensing"
    source_date: 2026-10-19
    accessed: 2026-12-03
---

This first cut maps Microsoft Agent 365 (GA for the Commercial segment; Learn, 2026-12-03) and related products by capability.[^a365-overview]

> **Evidence status:** every product statement is documented on the cited Microsoft page, dated where given; no community sources are used. Nothing here has been run in the book's lab. Where a page is silent, the cell says (unclear); readings no page states are marked *Author's inference*, with a way to check them.

## B.1 How to read this matrix

Each B.3 row gives the cited page's status and license, its Agent 365 service description (SD) tier, and GCC availability. C-numbers point to B.5.

| Status | Meaning here |
|---|---|
| GA | The page says generally available |
| Preview | The page says preview |
| Frontier preview | A Frontier preview banner, or Frontier tenants only |
| Deprecated | Deprecated, or an end is announced |
| Retired | Removed by Microsoft |
| Unclear | The wording, or a B.5 conflict, leaves the status open |
| No label | No GA or preview banner; possibly still preview (B.5) |
| GA per blog, Preview per blog | No Learn label; a dated Microsoft blog or the Book of News states it |

**Dates.** A status's date is the cited page's last update (blogs and the Book of News: publication or latest update; What's new: a month; the licensing FAQ: none).

**Core and Premium.** The SD's capability table has Core (included with a Microsoft cloud subscription), Premium and GCC columns.[^a365-sd] In B.3, Core means Yes under Core; Premium, Yes under Premium only; Core¹, SD footnote 1 (E5 or E7 required); None, not in the SD.

*Author's inference:* where a feature page and an SD row word one capability differently, the matrix pairs them; test a pairing against the page's license note.

**Check your own agreement.** The SD defers to the Product Terms,[^a365-sd] the FAQ to your agreement.[^licensing-faq] Microsoft says terms can change.[^copilot-e3-e5-e7] Confirm eligibility before you buy or assign licenses.

## B.2 Eligibility and base licenses

Agent 365 is sold in E7, or standalone for use with an eligible Microsoft 365 plan.[^a365-sd]

### Eligible base licenses

The licensing FAQ gives each segment's base license.[^licensing-faq]

| Segment | Base license |
|---|---|
| Enterprise | Microsoft 365 E5; or E3 (or Office 365 E3 with Enterprise Mobility + Security (EMS) E3) plus Defender and Purview Suites |
| Frontline | Microsoft 365 F1 or F3, or Office 365 F3 with EMS E3 (K), plus Defender and Purview Suite for frontline workers (FLW) |
| Small and medium business | Microsoft 365 Business Premium; the SMB Defender and Purview suites give full function but aren't prerequisites |
| Education | Microsoft 365 A5 for Faculty; or A3 (or Office 365 A3 with EMS A3) for Faculty plus Defender and Purview Suites for Education |
| Mixed tenant | Information workers need E5, frontline workers the FLW suite; E3 users with Copilot aren't eligible |

The FAQ says E5 is becoming a prerequisite, with signed contracts unaffected until renewal, so whether E3 plus both suites still qualifies is (unclear) (C22).[^licensing-faq] The tenant needs a product with the `AAD_PREMIUM` service plan, such as Entra ID P1 or Microsoft 365 E3.[^idg-licensing-fundamentals]

Without E5, the FAQ lists these gaps:[^licensing-faq]

- Purview: advanced classification and auto-labeling of grounding data.
- Defender: local agent detection, posture and runtime protection; cloud agent hunting and investigation.
- Intune: local agent controls on Windows; OpenClaw blocking.
- Entra: Identity Protection and network controls for local agents (Entra Suite or standalone Entra adds the network controls); without E3 or Entra ID P1, network controls for cloud agents (C31).

### Microsoft 365 E7

E7 bundles Microsoft 365 E5 with Microsoft Copilot, the Entra Suite and Agent 365 (not in E3 or E5),[^copilot-e3-e5-e7] with or without Teams.[^blog-frontier-suite] It covers Entra Internet Access and, via the Entra Suite, all of Conditional Access and, with Agent 365, all of ID Governance.[^entra-licensing] E5 and E7 include Microsoft Defender for Endpoint Plan 2.[^mde-discover-local-agents]

Eligible E5 and E7 customers get Security Copilot (No label; Learn, 2026-06-19): 400 Security Compute Units (SCUs) a month per 1,000 paid user licenses, up to 10,000, without rollover, rolling out since 2025-11-18. Overage will later be throttled; extra SCUs then cost USD 6 each, after 30 days' notice.[^secopilot-inclusion]

### Per-user licensing

| Rule | Source |
|---|---|
| Per user; agents need no Agent 365 license; for agent accounts (Frontier preview; Learn, 2026-11-30), see B.4 | [^a365-overview][^licensing-faq][^a365-frontier][^m365-res-agents] |
| Must be licensed: users who delegate access to agents, and each agent's owner, sponsor or manager when it acts with its own access | [^licensing-faq] |
| The FAQ also requires a license only for users who interact with, manage or sponsor agents that use premium capabilities; how the two rules combine is (unclear) | [^licensing-faq] |
| No pooling or multiplexing; an agent tied to an unlicensed user is out of compliance, without Agent 365 protections | [^licensing-faq] |
| Enabling Agent 365 needs one user with a qualifying Agent 365 license (C30) | [^a365-overview] |

### What starts telemetry

| Signal | What starts it | Source |
|---|---|---|
| Agent 365 data collection (No label; Learn, 2026-12-04) | Third-party agents: license activation, or a trial or purchase plus accepted Terms of Use. In Austria, Chile, Denmark, Indonesia, Israel, Malaysia, Mexico, Qatar, Spain and Taiwan, no data is stored before then; the page doesn't limit this to third-party agents | [^a365-agent-management][^a365-data-residency] |
| Direct OpenTelemetry ingestion (No label; Learn, 2026-10-01) | An E7 or Agent 365 license assigned to a user; otherwise the export returns `200 OK` but rejects each span as `tenant_not_licensed` (C15) | [^a365-otel-concepts] |
| Agent 365 observability signals (No label; FAQ, undated) | The first Agent 365 license assigned | [^licensing-faq] |
| Foundry agent data in Agent 365 (No label; Learn, 2026-12-10) | An active Agent 365 license and tenant-level consent; on by default per Foundry resource, with no per-project or per-agent override, but hosted agents' explicit Agent 365 SDK configurations override an opt-out | [^foundry-a365-data] |
| Defender agent logs (No label; Learn, 2026-10-30), investigation, hunting and alerts (Preview; Learn, 2026-08-07) | The Defender for Cloud Apps Microsoft 365 connector, which needs a Microsoft 365 license and Purview auditing; without it, Copilot Studio alerts don't appear | [^defender-ai-get-started][^xdr-agent-detect][^mda-o365] |
| Purview audit logs of Copilot interactions (No label; Learn, 2026-11-18) | Microsoft Copilot licensed and in use | [^pv-sd] |

### List prices

| Offer | List price | Source |
|---|---|---|
| Agent 365, standalone | USD 15 per user per month | [^blog-frontier-suite][^tc-e7-a365-ga][^blog-a365-ga][^licensing-faq] |
| Microsoft 365 E7 | USD 99 per user per month | [^blog-frontier-suite][^tc-e7-a365-ga][^licensing-faq] |
| Windows 365 for Agents (GA; Learn, 2026-11-17),[^w365a-whatsnew] US geography | USD 0.40 per hour, each hourly window rounded up, plus USD 5 a month per always-available Cloud PC; new customers through Agent 365 pay in Copilot Credits (C14) | [^w365a-pricing][^w365a-billing] |
| Microsoft 365 Resources for Agents (Frontier preview; Learn, 2026-12-04) | 100 Copilot Credits per agent per month for account, mailbox and persistent resource access, plus credits for all agent activity | [^m365-res-agents] |

The product page lists Agent 365 and E7 as annual commitments paid yearly.[^a365-product] The FAQ says Agent 365 has no consumption-based costs yet;[^licensing-faq] the last two offers bill by use. Admin-led trials cover 25 seats for 30 days.[^defender-transition]

## B.3 Capability matrix by plane

### Control plane: Microsoft 365 admin center

| Capability | Status | License | Core or Premium | GCC | Source |
|---|---|---|---|---|---|
| Governance actions: publish, deploy, block, delete, approve, assign, reassign owner, pin | No label (2026-09-23) | Cloud subscription; only `AI Administrator` or `Global Administrator` approves requests and assigns owners | Core | Yes | [^a365-sd][^a365-agent-actions][^a365-agent-management] |
| Block and delete for Foundry agents | No label (2026-10-09) | Enforced only on agents created from 2026-10-23 16:00 UTC; deletion leaves Foundry resources | Core (governance actions) | (unclear) | [^foundry-entra-admin][^a365-sd] |
| Conditions-based rules for lifecycle actions | No label (2026-11-18) | Agent 365 | Premium | Yes | [^a365-sd][^licensing-faq] |
| Policy templates: **Agents** > **Settings** > **Templates** | No label (2026-07-08); AI-template scenarios and AI teammates: Frontier preview | Agent 365 for Entra custom policies; Microsoft 365 Copilot for SharePoint Online parts; new activations only | Premium | Yes | [^a365-sd][^a365-policy-templates] |
| Tenant-wide tool control: **Agents** > **Settings** > **Agent and plugin access** | No label (2026-11-24); plugins and skills governance: GA per blog (2026-12-02) | Cloud subscription (C1) | Core | Yes | [^a365-sd][^a365-tools-manage][^tc-a365-ignite-2026] |
| Tools registry: **Agents** > **Tools** > **Registry** | GA per blog (2026-12-02) (C2) | Cloud subscription | Core | No | [^tc-a365-ignite-2026][^a365-tools-overview][^a365-sd] |
| Tool requests: **Agents** > **Tools** > **Requests (preview)** | Preview (2026-11-24) | (unclear) | None | (unclear) | [^a365-tools-manage] |
| Multi-tenant management | Preview (2026-11-09) | None extra; risk and activity data need Agent 365 assigned to end users | Core | No | [^a365-multitenant][^a365-sd] |
| Registry Graph API | Preview (2026-12-10) (C3) | Agent 365; `AI Administrator` or `Global Administrator` | Premium | No | [^a365-registry][^a365-graph-api][^a365-sd] |

### System of record: the registry

| Capability | Status | License | Core or Premium | GCC | Source |
|---|---|---|---|---|---|
| Agent Registry: **Agents** > **All agents** > **Registry** | No label (2026-12-10) | Cloud subscription; a role such as `AI Reader` (least privilege) or `AI Administrator` | Core | Yes | [^a365-registry][^entra-registry-convergence][^a365-sd] |
| Agent risk in the registry: Dynamic agent risk, an assessment rather than a count of signals | Preview (2026-12-10) | E7 or Agent 365 in the tenant | (unclear) | (unclear) | [^a365-registry][^def-posture] |
| Connected platforms (registry sync): Amazon Bedrock, Google Vertex AI, Salesforce Agentforce, Databricks Genie, Anthropic Claude, Oracle Generative AI Agents, Snowflake Cortex | No label (2026-11-05) (C4); Anthropic Claude: Preview, on beta APIs (2026-09-28) | Cloud subscription (C1) | Core | Yes | [^a365-connected-platforms][^a365-cp-anthropic][^a365-sd] |
| Agent Map: **Agents** > **All Agents** > **Map** | No label (2026-10-15) | An "E7 (Agent 365)" license; `Global Administrator` or `AI Administrator` | Premium | Yes | [^agent-map][^a365-sd] |
| Local Agents: **All Agents** > **Local Agents (Frontier)** | Frontier preview (2026-09-04) (C32) | E3 to view; Frontier opt-in; `Security Administrator`, `AI Administrator`, `Global Reader`, `Security Reader`, `Security Operator`, `Reports Reader`, `User Experience Success Manager` or `Intune Administrator`; Intune-enrolled Windows devices; Global Secure Access with Entra Internet Access, Entra Suite or E7 adds metadata (C5) | None | (unclear) | [^a365-local-agents] |
| Shadow AI: **Agents** > **Shadow AI** | Frontier preview (2026-08-25) (C32) | E5 to view; Defender for Endpoint on devices; Intune enrollment (C5) | Core¹ (SD row: shadow AI sync) | No | [^a365-shadow-ai][^a365-sd] |
| Defender AI agent inventory | No label (2026-12-01) | Turned on by Agent 365 onboarding, plus the Microsoft 365 connector for cloud agents (B.2); since 2026-07-01 Foundry and Copilot Studio agents need Agent 365, though Defender CSPM still finds Foundry accounts and projects | (unclear) | Discovery only (B.6) | [^defender-ai-inventory][^defender-ai-get-started][^defender-transition] |
| Local AI agent discovery, Defender for Endpoint | GA on supported Windows and macOS devices; Windows Subsystem for Linux and macOS VS Code extensions: Preview (2026-11-12) (C6) | Defender for Endpoint Plan 2; risk levels and recommendations need E7, or Agent 365 with Plan 2 (C7) | (unclear) | No (B.6) | [^mde-support-matrix][^mde-discover-local-agents] |

### Identity anchor: Microsoft Entra

| Capability | Status | License | Core or Premium | GCC | Source |
|---|---|---|---|---|---|
| Microsoft Entra Agent ID | GA (2026-12-06) | All Microsoft Entra customers | Core | Yes | [^entra-agentid-whats-new][^entra-licensing][^a365-sd] |
| Automatic Agent ID for new Copilot Studio agents, with no opt-out | No label (2026-08-21); from May or July 2026 (C29) | (unclear); existing agents to be migrated later; Conditional Access on these identities applies only in Microsoft Teams | (unclear) | (unclear) | [^cs-agent-id][^cs-whats-new][^cs-identities] |
| Conditional Access for agent identities, and for agent users via **Users, agents (Preview) or workload identities** | No label (2026-07-31); agent users: Preview | E7, or Agent 365 with at least Entra ID P1 or Microsoft 365 E3 (C8); `Conditional Access Administrator`; all-users policies skip agent users, and groups can't include or exclude them | Premium | Yes | [^entra-ca-agents][^entra-ca-autonomous][^entra-ca-target][^entra-ca-agent-user][^a365-sd] |
| Agent risk condition | Preview (2026-07-31) | E7, or Agent 365 with Entra ID P2 or Microsoft 365 E5 | Premium | Yes | [^entra-ca-autonomous][^entra-ca-target][^a365-sd] |
| ID Protection for agents | Preview (2026-12-09) (C9) | E7, or Agent 365 with at least Entra ID P2 or Microsoft 365 E5 (C9); viewing: `Security Reader`, `Security Operator`, `Security Administrator`, `Compliance Administrator`, `AI Administrator`, `AI Reader`, `Global Reader` or `Global Administrator`; acting on risk: `Security Administrator` only | Premium | Yes | [^entra-manage-agents][^entra-idp-agents][^a365-sd] |
| Access packages for agents; Lifecycle Workflows sponsor tasks | No label (2026-11-16; 2025-10-25) | E7, or Agent 365 with at least Entra ID P1 or Microsoft 365 E3; sponsor tasks: at least `Lifecycle Workflows Administrator` | Premium | Yes | [^idg-agent-overview][^idg-sponsor-tasks][^entra-licensing][^a365-sd] |
| Agent ID lifecycle policies: **ID Governance** > **Lifecycle Workflows** > **Lifecycle Policies** > **Agent ID** | Preview (2026-10-13) (C10) | As for access packages; `Lifecycle Workflows Administrator` or `AI Administrator` | (unclear) | (unclear) | [^idg-default-inactivity][^idg-lifecycle-policies][^entra-licensing] |
| Default inactivity policy: notify at 60 days, disable at 90, delete at 455 | Preview (2026-10-13) | None; sponsors can't restore the identities it disables or deletes | None | (unclear) | [^idg-default-inactivity] |

### Enforcement plane

| Capability | Status | License | Core or Premium | GCC | Source |
|---|---|---|---|---|---|
| Network controls (SASE) for Copilot Studio and device agents | Copilot Studio agents: GA (2026-09-24); device agents: Preview per blog (2026-12-02) (C11) | Agent 365, plus Entra Internet Access or, per the FAQ, E3 or Entra ID P1 for cloud agents only (C31) | Premium | No | [^cs-sec-gov][^tc-a365-ignite-2026][^gsa-cs-agents][^gsa-overview][^licensing-faq][^a365-sd] |
| Global Secure Access MCP firewall; prompt injection protection | Preview (2026-08-06); No label (2026-08-28) | Entra Internet Access; TLS inspection | None | (unclear) | [^gsa-mcp-firewall][^gsa-prompt-injection] |
| Tools Gateway for Azure AI Gateway and LiteLLM: **Agents** > **Settings** > **Gateways** | Preview (2026-11-05) | Only `Global Administrator` connects either; LiteLLM is third-party, unsupported by Microsoft | None | (unclear) | [^a365-tools-gateway] |
| Agent 365 with Azure API Management or the AI Gateway resource | Preview (2026-09-24) (C28); API Management's recommended AI Gateway tier: Deprecated (2026-10-06), no new instances or features (B.7) | Both: an Agent 365 tenant; `A365 MCP Gateway Policy Operator` by one-time tenant-level consent. AI Gateway resource: no content safety policy | None | (unclear); AI Gateway resource: no Azure Government region (2026-11-17) | [^apim-agent365][^aigw-agent365][^aigw-migrate][^aigw-regions] |
| Tool threat protection in AI Gateway | Preview (2026-09-24) | Defender or Purview license; an AI Gateway resource, or an existing tier instance until 2027-01-15 (the Tools Gateway page requires the tier); a delegated user token, not app-only calls; mode set in Defender | (unclear) | (unclear) | [^apim-agent365][^aigw-tool-threat][^aigw-agent365][^aigw-migrate][^a365-tools-gateway] |
| Bring-your-own MCP server | Preview (2026-11-05) | (unclear); Agent 365 CLI 1.1.165-preview or later | None | (unclear) | [^a365-byo-mcp] |
| Work IQ (MCP server, A2A, REST API); legacy workload MCP servers | Work IQ: GA since 2026-06-16 (2026-09-25); `retrieve` tool: Preview (2026-11-10); workload servers: Preview (2026-11-18) | Work IQ: billed by use apart from Copilot licensing, even for Copilot users' custom agents; writes off by default (**Agents** > **Tools** > **Work IQ MCP** > **Policy**). Workload servers: not for production | None | (unclear) | [^workiq-overview][^workiq-cli][^workiq-mcp][^workiq-policy][^a365-tooling-servers] |
| Defender real-time protection for agents | Tooling Servers: GA; Foundry and Copilot Studio agents: Preview (2026-07-01) (C26); legacy Copilot Studio onboarding: Deprecated, retires 2026-12-23 (B.7; C12) | Agent 365 and the Microsoft 365 connector (B.2) | Premium | No | [^defender-rtp][^a365-agent-actions][^defender-transition][^a365-sd] |
| Runtime protection for local AI agents, Defender for Endpoint | Preview (2026-11-20); the Ignite blog's GA on Windows (2026-12-02): (unclear) (C13) | Defender for Endpoint Plan 2, Microsoft 365 E5, Agent 365 or E7 | (unclear) | (unclear) | [^mde-runtime][^tc-a365-ignite-2026] |
| Local agent blocking: OpenClaw and Gemini CLI via Intune (**Block agent**); six VS Code extensions via a deployed VS Code policy | Frontier preview (2026-08-25; 2026-09-04) (C32); OpenClaw baseline: Preview (2026-05-29) | OpenClaw: E5 or E7 (C5); others (unclear). Intune policy: all enrolled Windows devices in 15 minutes to 8 hours; Node.js agents block together; the baseline may miss paths or block other processes | OpenClaw: Core¹ | OpenClaw: No | [^a365-shadow-ai][^a365-local-agents][^intune-openclaw][^a365-sd] |
| Device compliance for agents in Conditional Access | Preview (2026-07-31), with the **Agent execution environments (Preview)** condition | As for Conditional Access; Intune enrollment, only on Windows 365 Cloud PCs for Agents; without that condition, cloud-hosted agents are blocked | Premium | Yes | [^entra-ca-agent-user][^entra-ca-agents][^a365-sd] |
| Automatic Intune enrollment of Windows 365 for Agents endpoints | No label (2026-11-18) | Agent 365 | Premium | No | [^a365-sd] |
| Windows 365 for Agents | GA (2026-11-17) | Sold separately; provisioning needs Agent 365 and Intune licenses in the tenant | None | (unclear) | [^w365a-whatsnew][^licensing-faq][^w365a-provisioning] |
| Copilot Studio external threat detection | Preview (2026-12-01) | (unclear); `Power Platform Administrator`; generative orchestration only; with no verdict in one second, calls proceed unless set to **Block the query** | None | (unclear) | [^cs-external-threat-detection] |
| Copilot Studio agent quarantine (Power Platform API) | No label (2026-07-14) | User token via an app registration with `CopilotStudio.AdminActions.Invoke`; `Global Administrator`, `AI Administrator` or `Power Platform Administrator`; no classic chatbots | None | (unclear) | [^cs-quarantine] |
| Power Platform advanced connector policies | No label (2026-11-18) | Certified connectors only; no extra cost in single environment mode; nonblockable connectors stay nonblockable outside managed environments | None | (unclear) | [^pp-acp] |
| Foundry approved tools (Azure Policy) and agent guardrails | Preview (2026-11-17; 2026-11-02); tool call and response checks need tools with moderation support (2026-03-02) | Azure Policy: `Audit` by default, `Deny` blocks noncompliant changes; no gateway needed | None | (unclear) | [^fdy-govern-tools][^foundry-guardrails][^foundry-intervention] |
| Foundry governance (formerly Foundry Control Plane) custom agents | Deprecated on 2027-05-07, no new ones (2026-10-28); what happens then (unclear) | Replaced by external agents, which don't proxy traffic or block at a gateway (2026-10-27) | None | (unclear) | [^foundry-governance][^foundry-custom][^foundry-migrate-custom] |

API Management v1 isn't supported; v2 gets only server inventory and block or unblock. Tool-level blocking, tool activity observability and tool threat protection need the AI Gateway tier; tool-level blocking also needs a static allowed-tools list.[^apim-agent365] Agent 365 doesn't automatically route agents through either gateway: developers must point each agent at the gateway's MCP endpoint; Microsoft advises making the gateway the server's only caller.[^apim-agent365][^aigw-agent365]

### Data-protection plane: Microsoft Purview

Purview's Agent 365 page (2026-05-01) lists the first five rows as supported, not encryption without sensitivity labels; new agent instances join audit and Compliance Manager's AI regulation assessments automatically.[^purview-a365]

| Capability | Status | License | Core or Premium | GCC | Source |
|---|---|---|---|---|---|
| Audit logs and eDiscovery content search for agent activity | No label (2026-05-01) | Cloud subscription (C1) | Core; Premium column No | No | [^a365-sd][^purview-a365] |
| Communication compliance and Compliance Manager | No label (2026-05-01) | Agent 365; AI regulation templates count toward purchased premium template licenses | Premium | No | [^a365-sd][^purview-a365][^pv-cm-assessments] |
| Data Security Posture Management (DSPM) with AI observability | No label (2026-05-01) | Agent 365 or E7 for agent insights; current DSPM only, though Purview's table also ticks DSPM for AI (classic) | Premium | No | [^a365-sd][^licensing-faq][^purview-a365] |
| Insider Risk Management | Risky Agents policy: Preview (2026-08-04) | Agent 365; covers Copilot Studio, Foundry and P4AI SDK agents | Premium | No | [^a365-sd][^pv-irm-agents] |
| Data lifecycle management, sensitivity labels honored by agents, and DLP | No label (2026-05-01) | Agent 365; agents reach only files shared with the instance; label encryption must grant it VIEW and EXTRACT; new agent content doesn't inherit source labels (C33) | Premium | No | [^a365-sd][^purview-a365] |
| Purview outside Microsoft 365: Copilot Studio agents on non-Microsoft channels, Foundry, Entra-registered and other AI apps | No label (2026-01-05; 2026-05-01); E7 and Agent 365 support for Foundry and Entra apps: future tense (Purview SD, 2026-11-18) | Pay-as-you-go via a linked Azure subscription; Foundry audit is in the Purview license; Foundry policies need a user-context token and Purview Data Security on | None | (unclear) | [^pv-billing][^pv-copilot-studio][^pv-foundry][^pv-entra-apps][^pv-sd] |

### Signal plane

| Capability | Status | License | Core or Premium | GCC | Source |
|---|---|---|---|---|---|
| Usage insights, basic and advanced | First-party (1P) agents: GA per blog (2026-12-02); third-party (3P): No label (2026-11-18) | 1P: cloud subscription; 3P: Agent 365 (C1) | 1P Core; 3P Premium | Yes | [^a365-sd][^tc-a365-ignite-2026] |
| Agent 365 SDK and direct OpenTelemetry ingestion | No label (2026-11-18; 2026-10-01) | SDK: cloud subscription; ingestion: an assigned E7 or Agent 365 license (B.2) | SDK: Core; ingestion: None | No | [^a365-sd][^a365-otel-concepts] |
| Observability for third-party agents and connected platforms | Preview (2026-12-07) (C35); connected platforms still says Frontier (2026-11-05); Oracle and Snowflake: coming soon | (unclear) | (unclear) | (unclear) | [^a365-3p-observability][^a365-connected-platforms] |
| Agent activity sync to Azure Monitor | Preview (2026-11-17) | 1P: all users; 3P: Agent 365 or E7 | None | (unclear) | [^a365-activity-sync] |
| Agent 365 observability logs in Defender; investigation, hunting and threat detection | Log collection: No label (2026-10-30); the rest: Preview (2026-08-07) | Agent 365 and the Microsoft 365 connector (B.2) | Premium | Logs, investigation, hunting: Yes; detection: No | [^defender-ai-get-started][^xdr-agent-detect][^defender-transition][^a365-sd] |
| Dynamic agent risk in Defender: exposure, blast radius and runtime risk in one level | Preview (2026-12-10) (C16) | Agent 365 | Premium | No | [^def-posture][^a365-sd] |
| `AgentsInfo` advanced hunting table, replacing `AIAgentsInfo` (until 2026-07-01; C34) | Preview: What's new, June 2026 (C17) | Local agents need Defender for Endpoint Plan 2; kept 30 days in Defender XDR (C18) | (unclear) | (unclear) | [^defender-whats-new][^defender-agentsinfo][^defender-transition][^mde-discover-local-agents][^xdr-isoc-retention] |
| `BehaviorInfo` advanced hunting table | Preview (2026-01-12) | (unclear) | (unclear) | No | [^defender-behaviorinfo] |
| Integrated Security Operations Center (ISOC) in Microsoft Defender | Preview (2026-10-22) | Defender Suite, Microsoft 365 E5 or E7 (C18) | None | (unclear) | [^xdr-isoc-overview][^defender-whats-new] |
| AI agent discovery, Global Secure Access | Preview (2026-11-22) | Global Secure Access license; `Global Secure Access Log Reader` | None | (unclear) | [^gsa-agent-discovery] |
| Microsoft Sentinel data lake and MCP server | Data lake: GA (September 2025); MCP server: GA per blog (2025-11-18) (C19); entity analyzer: GA (April 2026); graph tools: Preview (June 2026) | MCP free in the data lake tier; KQL queries billed; entity analyzer in SCUs; graph tools on the graph meter | None | (unclear); no Azure Government data lake region (2026-11-23) | [^sentinel-whats-new][^sentinel-mcp-ga-blog][^sentinel-mcp-billing][^sentinel-regions] |

### Commercial and lifecycle plane

| Capability | Status | License | Core or Premium | GCC | Source |
|---|---|---|---|---|---|
| Cost Management for 1P spend: dashboards, spending policies and alerts, chargeback | Preview per Book of News (2026-11-19) (C27) | Cloud subscription | Core | No | [^a365-sd][^book-of-news-2026] |
| Cost Management for 1P spend: spend and impact, model families, delegation, credit requests, Graph APIs | No label (2026-11-18); value insights and delegation due December (C27) | Cloud subscription | Core | No | [^a365-sd][^book-of-news-2026] |
| Action center: project spend and plan cost-saving measures | No label (2026-11-18) (C20) | Cloud subscription | Core | No | [^a365-sd] |
| Cost Management for 3P spend (four SD rows) | No label (2026-11-18); non-Microsoft value insights due December (C27) | Agent 365 | Premium | No | [^a365-sd][^book-of-news-2026] |
| Cost management page: **Copilot** > **Cost management** | No label (2026-12-10); Preview per Book of News (2026-11-19) (C27) | Copilot Credits: Pre-purchase Plan, pay-as-you-go or prepaid packs | None | (unclear) | [^copilot-credits-billing][^book-of-news-2026] |
| Copilot Studio agent billing (standard harness) | No label (2026-11-24) | Copilot Credits; included for employee-facing use by Microsoft 365 Copilot users under their own identity; without pay-as-you-go, agents stop at 125% of prepaid capacity | None | (unclear) | [^cs-billing] |
| Use case classification in Cowork and Agent 365 | Frontier preview (2026-11-16) (C32) | Frontier tenants with 50 or more Copilot licenses; on by default | 1P: Core; 3P: Premium | No | [^a365-use-cases][^a365-sd] |
| Business Analytics for Microsoft and non-Microsoft services (ten SD rows) | Frontier preview (2026-11-23) | Microsoft: 50 assigned Copilot licenses (Learn) or one (Book of News; blog) (C21); non-Microsoft: Agent 365 | Microsoft: Core; non-Microsoft: Premium | No | [^a365-business-analytics][^book-of-news-2026][^tc-a365-ignite-2026][^a365-sd] |
| End-user views of costs, credits and task history (three SD rows) | No label (2026-11-18) | Cloud subscription | Core | No | [^a365-sd] |
| Windows 365 for Agents billing through Agent 365 | No label (2026-11-17) | Copilot Credits for new customers; existing ones may switch a pool, irreversibly; checkout fails without a spending policy covering the agent (C14) | None | (unclear) | [^w365a-whatsnew][^w365a-billing] |

## B.4 Frontier-only capabilities and what Frontier requires [Frontier]

| Capability | Status | Requirements | Source |
|---|---|---|---|
| Agent instances (AI teammates) with their own user account and mailbox; SDK notifications | Frontier preview (2026-11-30) | Frontier tenants only; a Microsoft 365 Frontier for AI Teammates license per instance, before it is created (C24) | [^a365-onboard][^a365-sdk][^a365-frontier] |
| Partner AI teammate agents | Frontier preview (2026-10-01) | Frontier participants only | [^a365-partner-agents] |
| Microsoft 365 Resources for Agents (B.2) | Frontier preview (2026-12-04) | Tenant: Microsoft 365 Copilot or E7. Autopilot from 2026-11-30 (initially US only); Sales Development Agent, Service Agent and Copilot Studio from 2026-12-07. Accountable user: consumption billing, plus Copilot for Autopilot. All need Entra Agent ID (automatic), Microsoft Execution Containers, Microsoft 365 audit logs and Agent 365 cost management | [^m365-res-agents] |
| Copilot Studio agent accounts | Frontier preview (2026-10-15) | Per agent, a Frontier for AI Teammates license or, from 2026-12-07, Resources for Agents (C25) | [^cs-agent-account][^m365-res-agents][^a365-frontier] |
| Foundry autopilots | Frontier preview (2026-12-07) | Frontier enrollment and accepted Agent 365 terms; a Microsoft 365 Copilot or Agent 365 license, E7 included, though Agent 365 Frontier needs E7 (C23); a 25-seat preview subscription, one seat per autopilot instance | [^fdy-autopilot][^a365-frontier] |
| Agent 365 MCP servers in Foundry | Frontier preview (2026-12-05) | Frontier tenants only | [^fdy-mcp-auth] |
| Project Opal on Windows 365 for Agents; Autopilot in Microsoft Copilot | Frontier preview (2026-07-23; 2026-11-10) | Frontier; enrollment alone doesn't turn on every Frontier feature | [^w365a-intro][^m365-autopilot] |

### What Agent 365 Frontier requires [Frontier]

- At least one Microsoft E7 license in the tenant, Frontier preview program membership, and accepted Agent 365 terms of service (C23).[^a365-frontier]
- Only a `Global Administrator` can turn it on: **Agents** > **Overview**, then **Try now** and **I agree**. **Billing** > **Licenses** should then show 25 active Microsoft 365 Frontier for AI Teammates licenses.[^a365-frontier]
- No specific SLA applies, evaluations should use Agent 365 trials, and Microsoft can drop Frontier feature support at any time;[^a365-frontier] the customer agreement's preview terms apply.[^a365-agent-management]
- Blueprint experiences that reach public preview move from the Frontier license to Resources for Agents.[^a365-frontier]

### Turning on the Microsoft Frontier program [Frontier]

- Roles: `AI Administrator`, `Security Administrator` or `Office Apps Administrator`. Enrolling users needs no Copilot license; Copilot-related Frontier features need one.[^m365-frontier-start]
- New path, rolling out from mid-November 2026: **Settings** > **Org settings** > **Organization profile** > **Release preferences**, then **Turn on Frontier**. The older path stays: **Copilot** > **Settings** > **View all**, then **Copilot Frontier**; until the new view arrives, an admin opting in there needs a license that includes Copilot.[^m365-frontier-start]
- Since 2026-03-29, newly published Frontier agents reach only enrolled users.[^m365-frontier-start]

## B.5 Status and license conflicts between Microsoft sources

The book follows Learn unless a later dated Microsoft source supersedes it: a later source replaces a page with no label, but a blog doesn't override an explicit Learn label. The Ignite blog's 2026-12-02 update is unexplained,[^tc-a365-ignite-2026] so where it contradicts a Learn page dated after its 2026-11-17 publication (C21), the book records (unclear).

| # | Item | Source A | Source B | The book follows |
|---|---|---|---|---|
| C1 | License: tool control, registry sync, audit, eDiscovery, usage insights | Core; 3P usage insights Premium: SD (2026-11-18)[^a365-sd] | Licensed, except basic usage insights (included); audit and eDiscovery in both lists: FAQ[^licensing-faq] | SD; scope match (unclear) |
| C2 | Tools registry status | No label: Tools overview (2026-11-06), plugins page (2026-11-24)[^a365-tools-overview][^a365-tools-manage] | GA: Ignite blog (2026-12-02)[^tc-a365-ignite-2026] | GA, later source |
| C3 | Registry Graph API status | No label: Graph API page (2026-02-24)[^a365-graph-api] | Preview: registry page (2026-12-10)[^a365-registry] | Preview, later page |
| C4 | Registry sync status | Public preview: Security blog (2026-05-01)[^blog-a365-ga] | No label: connected platforms page (2026-11-05)[^a365-connected-platforms] | No label, later page |
| C5 | Local and shadow AI license | Blocking and Defender sync: E5 or E7, SD (2026-11-18)[^a365-sd]; viewing: E3 for Local Agents, E5 for Shadow AI (2026-09-04; 2026-08-25)[^a365-local-agents][^a365-shadow-ai] | Blocking and endpoint discovery included: FAQ[^licensing-faq] | SD and Learn pages |
| C6 | Local agent discovery status | Preview: XDR and Endpoint What's new, June 2026[^defender-whats-new][^mde-whatsnew] | GA except listed scenarios: support matrix (2026-11-12), Endpoint What's new, October 2026[^mde-support-matrix][^mde-whatsnew] | GA with those exceptions |
| C7 | Local agent risk license | E7, or Agent 365 with Defender for Endpoint Plan 2: license table | E7 or Agent 365: same page's note (2026-11-02)[^mde-discover-local-agents] | The license table |
| C8 | Conditional Access for agents license | E7, or Agent 365 with P1 or E3: CA pages (2026-07-31)[^entra-ca-agents] | Entra ID P1 only: manage agents table (2026-11-06)[^entra-manage-agents] | CA pages and SD |
| C9 | ID Protection for agents | Preview in the title; E7, or Agent 365 with at least P2 or E5: Risky agents (2026-12-09)[^entra-idp-agents] | P2 alone during preview: manage agents (2026-11-06); Preview: CA page (2026-07-31)[^entra-ca-autonomous][^entra-manage-agents] | Preview; the later page's license, so P2 alone is not enough |
| C10 | Agent ID lifecycle policies status | No banner: lifecycle policies page (2026-10-06)[^idg-lifecycle-policies] | Preview: Entra licensing (2026-10-07), inactivity page (2026-10-13)[^entra-licensing][^idg-default-inactivity] | Preview, later pages |
| C11 | Network controls status | GA, Copilot Studio and device agents: Security blog (2026-05-01)[^blog-a365-ga]; GA, Copilot Studio agents: Learn (2026-09-24)[^cs-sec-gov] | Preview, scope (unclear): Ignite blog (2026-12-02)[^tc-a365-ignite-2026] | Copilot Studio agents GA (Learn); device agents Preview |
| C12 | Copilot Studio real-time protection via Defender for Cloud Apps | Unchanged: transition page (2026-06-02)[^defender-transition] | Existing onboarding retires 2026-12-23: real-time protection page (2026-07-01), not naming Defender for Cloud Apps[^defender-rtp] | Source B, on the *Author's inference* that both mean one path (Section 26.2) |
| C13 | Local agent runtime protection status | Preview: setup page (2026-11-20), support matrix (2026-11-12), What's new (June, July 2026)[^mde-runtime][^mde-support-matrix][^mde-whatsnew] | GA on Windows: Ignite blog (2026-12-02)[^tc-a365-ignite-2026] | Preview (Learn); the blog's GA (unclear) |
| C14 | Windows 365 for Agents billing | Copilot Credits for new customers through Agent 365: billing page (2026-07-31), What's new (2026-11-17)[^w365a-billing][^w365a-whatsnew] | Billing plan as prerequisite: provisioning page (2026-11-10)[^w365a-provisioning]; hourly dollar billing: FAQ[^licensing-faq] | Source A |
| C15 | Telemetry export without a license | `200 OK`, spans rejected: observability concepts (2026-10-01)[^a365-otel-concepts] | HTTP 403, license list omitting standalone Agent 365: OpenTelemetry Distro (2026-12-08)[^a365-otel-distro] | Both; export routes may differ (unclear) |
| C16 | Dynamic agent risk status, was Defender agent posture | Preview: XDR What's new, July 2026[^defender-whats-new] | Preview: renamed risk page (2026-12-10)[^def-posture] | Preview; resolved, the sources now agree |
| C17 | `AgentsInfo` table | Preview: XDR What's new, June 2026[^defender-whats-new] | No label: schema page (2026-06-03)[^defender-agentsinfo] | Preview, the only stated status |
| C18 | Included Defender retention in ISOC | 30 days during preview: ISOC overview (2026-10-22)[^xdr-isoc-overview] | Up to 90 days from 2026-11-15, `AgentsInfo` 30: retention page (2026-11-24)[^xdr-isoc-retention] | The retention page |
| C19 | Sentinel MCP server | Preview: Sentinel What's new, September 2025[^sentinel-whats-new] | GA: Security blog (2025-11-18)[^sentinel-mcp-ga-blog]; No label: MCP overview (2026-05-07)[^sentinel-mcp-overview] | GA; the later Learn page dropped Preview |
| C20 | Action center | Spend projections and cost-saving measures, Core: SD (2026-11-18)[^a365-sd] | Governance of inactive and ownerless agents; preview due December: Book of News (2026-11-19, private)[^book-of-news-2026], Ignite blog (2026-12-02)[^tc-a365-ignite-2026] | SD; one feature or two (unclear) |
| C21 | Business Analytics license threshold | 50 assigned Copilot licenses: Learn (2026-11-23)[^a365-business-analytics] | One Microsoft 365 Copilot license: Book of News (2026-11-19), Ignite blog (2026-12-02)[^book-of-news-2026][^tc-a365-ignite-2026] | (unclear); check in the tenant |
| C22 | Enterprise prerequisite | E5, or E3 plus both suites: FAQ[^licensing-faq]; add-on to E5, A5, Business Premium or the suites: Entra licensing (2026-10-07)[^entra-licensing] | E5 becoming a prerequisite: FAQ[^licensing-faq]; works best with E5: overview (2026-12-03)[^a365-overview] | (unclear); check your agreement |
| C23 | Agent 365 Frontier eligibility | One E7 license: Frontier page body (2026-11-30)[^a365-frontier] | Copilot or E7: its FAQ; Resources for Agents (2026-12-04)[^m365-res-agents]; Copilot or Agent 365: autopilot quickstart (2026-12-07)[^fdy-autopilot] | E7 for Agent 365 Frontier; for the wider program, the Frontier program page (B.4) |
| C24 | License for agent instances | Default template assigns an unnamed license at activation: agent actions (2026-09-23)[^a365-agent-actions] | A Frontier license per instance; per user at GA: Frontier page (2026-11-30)[^a365-frontier] | Source B; template's license (unclear) |
| C25 | Copilot Studio agent accounts | Per-agent Frontier for AI Teammates license, early release environment, maker on E5 plus Agent 365 or E7: feature page (2026-10-15)[^cs-agent-account] | Preview: What's new, October 2026[^cs-whats-new]; Resources for Agents from 2026-12-07 (2026-12-04; 2026-11-30)[^m365-res-agents][^a365-frontier] | Frontier preview via Resources for Agents; maker terms (unclear) |
| C26 | Defender real-time protection status | Tooling Servers GA (also XDR What's new, July 2026), Foundry and Copilot Studio agents Preview: real-time protection page (2026-07-01)[^defender-rtp][^defender-whats-new] | Preview, scope not given: default template (2026-09-23)[^a365-agent-actions] | Source A |
| C27 | Cost Management status | No label: SD (2026-11-18)[^a365-sd], cost management page (2026-12-10)[^copilot-credits-billing] | Preview: spend views, spending policies, limits, alerts, Fabric chargeback; Frontier forecasts; value insights and delegation in December: Book of News (2026-11-19)[^book-of-news-2026] | Preview where Source B says preview; No label otherwise |
| C28 | Agent 365 with API Management and AI Gateway | Preview, recommending the AI Gateway tier: Learn (2026-09-24)[^apim-agent365][^aigw-agent365] | GA: API Management post (2026-11-17)[^apim-ignite-blog]; tier Deprecated: migration page (2026-10-06)[^aigw-migrate] | Preview (Learn); the tier Deprecated (later page) |
| C29 | Copilot Studio automatic Agent ID: start | May 2026: feature page (2026-08-21)[^cs-agent-id] | July 2026, no environment-level opt-out; May 2026 as Preview: What's new (2026-11-04)[^cs-whats-new] | Plan for May to July 2026 |
| C30 | License for Core capabilities | None beyond the cloud subscription: SD (2026-11-18), FAQ[^a365-sd][^licensing-faq] | One licensed user to enable Agent 365: overview (2026-12-03)[^a365-overview] | (unclear); license one user or start a trial first |
| C31 | Network controls license | Agent 365 plus Entra Internet Access: Global Secure Access overview (2026-04-15)[^gsa-overview] | Agent 365 with E3 or Entra ID P1 (cloud agents), Entra Suite or standalone Entra (local agents): FAQ[^licensing-faq] | (unclear); E7 includes Internet Access |
| C32 | Local Agents, Shadow AI, use case classification status | Frontier preview with opt-in: Learn (2026-09-04; 2026-08-25; 2026-11-16), the first two also saying public preview[^a365-local-agents][^a365-shadow-ai][^a365-use-cases] | Preview, no Frontier tag: Book of News (2026-11-19), Ignite blog (2026-12-02)[^book-of-news-2026][^tc-a365-ignite-2026] | Frontier preview (Learn); enroll in Frontier |
| C33 | Sensitivity label inheritance | Agents inherit and honor labels, Premium: SD (2026-11-18)[^a365-sd] | New agent content isn't labeled, encrypted or given source labels: Purview page (2026-05-01)[^purview-a365] | The Purview page, describing the behavior; test first |
| C34 | `AIAgentsInfo` end date | 2026-07-01: AgentsInfo page (2026-06-03)[^defender-agentsinfo] | Licensed tenants, until migrated: transition page (2026-06-02)[^defender-transition] | 2026-07-01, later page |
| C35 | Third-party agent observability status | Preview, no Frontier wording: observability page (2026-12-07)[^a365-3p-observability] | Frontier preview: connected platforms (2026-11-05)[^a365-connected-platforms] | Preview, later page |
| C36 | Foundry logging control identifier | `agent365Config`: integration page (2026-12-10)[^foundry-a365-integration] | `a365LoggingEnabled`, `a365Status`: data collection (2026-12-10)[^foundry-a365-data] | (unclear); same date, different names |

## B.6 Government clouds

As of 2026-10-01, Agent 365 met all FedRAMP High controls its assessor reviewed, pending final authorization.[^a365-sd] A Microsoft blog (2026-09-15) said GCC customers could buy Microsoft 365 G7 and Agent 365 from 2026-10-01; its 2026-10-01 update says G7 is available to eligible customers, with more purchasing options from 2026-11-01.[^blog-g7] Whether Agent 365 is sold alone in GCC is (unclear).

| Product or capability | GCC | GCC High | DoD | Source |
|---|---|---|---|---|
| Agent 365 capabilities | SD GCC column, updated as authorizations complete | (unclear) | (unclear) | [^a365-sd][^blog-g7] |
| Publishing agents to the organization | Yes (GCC Moderate) | Yes | (unclear) | [^a365-agent-actions] |
| Microsoft Copilot | Add-on | Add-on | Add-on | [^copilot-licensing] |
| Global Secure Access | Yes | No | No | [^gsa-limitations] |
| Defender security for AI agents | Inventory: Yes; risk assessment, recommendations, attack surface graph: No. Per the SD: detection, alerts, tool-invocation blocking: No; logs, investigation, hunting: Yes | (unclear) | (unclear) | [^defender-ai-inventory][^a365-sd] |
| Local AI agent discovery, Defender for Endpoint | No | No | No | [^mde-discover-local-agents] |
| Copilot Studio | Yes, FedRAMP High; no triggers or autonomous agents | Yes, aligned to DISA Impact Level 4; same limits | (unclear) | [^cs-gcc] |
| Power Platform inventory of Copilot Studio agents | Standard harness only | Standard harness only | No | [^pp-inventory] |

The Agent 365 CLI's `gcc`, `gcc-high` and `dod` settings don't make every feature available there.[^a365-cloud-endpoints]

## B.7 Dated changes

[Section 46.2. Deadline register](/guides/agent-365/deadline-register) tracks dated changes; three affect rows here:

- 2026-12-23: legacy Copilot Studio onboarding for real-time protection retires; its blocking settings don't migrate. Outside GCC, before then, disable it under **Settings** > **Security for AI** > **Get started** > **Copilot Studio**, then re-create and enable blocking rules, or agents fall back to alert-only audit mode.[^defender-rtp] In GCC (no tool-invocation blocking; B.6),[^a365-sd] don't disable it early (author's design). [Section 26.2](/guides/agent-365/copilot-studio-protection-retirement) is the runbook.
- 2027-01-15: deadline to migrate `AIGateway` SKU resources in API Management to `Microsoft.ApiManagement/aigateways`, with a new ID and runtime URL; old resources are then removed.[^aigw-migrate]
- 2027-05-07: Foundry governance deprecates custom agents; external agents replace them (B.3).[^foundry-governance][^foundry-custom]

## How this chapter was made

This appendix was researched and drafted with AI assistance from Microsoft pages read on 2026-12-03. Each product statement was checked against its cited page. The author reviews and approves each chapter before release.

## Sources

[^a365-overview]: Microsoft Learn, "Overview of Microsoft Agent 365" (last updated 2026-12-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/overview>

[^a365-sd]: Microsoft Learn, "Microsoft Agent 365" (last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>

[^licensing-faq]: Microsoft Licensing, "Microsoft Licensing FAQs: Microsoft Agent 365" (no last-updated date; accessed 2026-12-03). <https://www.microsoft.com/licensing/faqs/122>

[^copilot-e3-e5-e7]: Microsoft Learn, "Compare Microsoft Copilot in Microsoft 365 E3, E5, and E7" (last updated 2026-10-28; accessed 2026-12-03). <https://learn.microsoft.com/en-us/copilot/plan/compare-copilot-e3-e5-e7>

[^idg-licensing-fundamentals]: Microsoft Learn, "Microsoft Entra ID Governance licensing fundamentals" (last updated 2026-07-29; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/id-governance/licensing-fundamentals>

[^blog-frontier-suite]: Official Microsoft Blog, "Introducing the First Frontier Suite built on Intelligence + Trust" (published 2026-03-09; accessed 2026-12-03). <https://blogs.microsoft.com/blog/2026/03/09/introducing-the-first-frontier-suite-built-on-intelligence-trust/>

[^entra-licensing]: Microsoft Learn, "Microsoft Entra licensing" (last updated 2026-10-07; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/fundamentals/licensing>

[^mde-discover-local-agents]: Microsoft Learn, "Discover local AI agents with Microsoft Defender for Endpoint" (last updated 2026-11-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents>

[^secopilot-inclusion]: Microsoft Learn, "Learn about Security Copilot for Microsoft 365 E5 and E7 included customers" (last updated 2026-06-19; accessed 2026-12-03). <https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion>

[^a365-frontier]: Microsoft Learn, "Preview Microsoft Agent 365 features through the Frontier program" (last updated 2026-11-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/frontier>

[^a365-agent-management]: Microsoft Learn, "Agent management in Microsoft 365 admin center" (last updated 2026-12-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview>

[^a365-data-residency]: Microsoft Learn, "Data handling, data residency, and compliance in Agent 365 observability" (last updated 2026-10-20; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance>

[^a365-otel-concepts]: Microsoft Learn, "Agent 365 observability concepts" (last updated 2026-10-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts>

[^foundry-a365-data]: Microsoft Learn, "Configure Agent 365 data collection for Microsoft Foundry" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection>
[^foundry-a365-integration]: Microsoft Learn, "Microsoft Agent 365 integration with Foundry" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration>

[^tc-e7-a365-ga]: Microsoft Tech Community, Microsoft 365 Blog, "Microsoft 365 E7 and Agent 365 are now generally available" (published 2026-05-01; no last-updated date; accessed 2026-12-03). <https://techcommunity.microsoft.com/blog/microsoft_365blog/microsoft-365-e7-and-agent-365-are-now-generally-available/4516295>

[^blog-a365-ga]: Microsoft Security Blog, "Microsoft Agent 365, now generally available, expands capabilities and integrations" (published 2026-05-01; accessed 2026-12-03). <https://www.microsoft.com/en-us/security/blog/2026/05/01/microsoft-agent-365-now-generally-available-expands-capabilities-and-integrations/>

[^w365a-whatsnew]: Microsoft Learn, "What's new in Windows 365 for Agents" (last updated 2026-11-17; accessed 2026-12-03). <https://learn.microsoft.com/en-us/windows-365/agents/whats-new>

[^w365a-pricing]: Microsoft Learn, "Pricing for Windows 365 for Agents" (last updated 2026-05-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/windows-365/agents/pricing-paygo-always-available>

[^m365-res-agents]: Microsoft Learn, "Microsoft 365 Resources for Agents" (last updated 2026-12-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents>

[^defender-transition]: Microsoft Learn, "Transition Microsoft Copilot Studio and Microsoft Foundry agent security capabilities to Microsoft Agent 365" (last updated 2026-06-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365>

[^a365-agent-actions]: Microsoft Learn, "Governance and lifecycle actions for agents available in Microsoft 365 admin center" (last updated 2026-09-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions>

[^a365-policy-templates]: Microsoft Learn, "Policy templates" (last updated 2026-07-08; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template>

[^a365-tools-manage]: Microsoft Learn, "Manage plugins, skills, and MCP servers" (last updated 2026-11-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers>

[^tc-a365-ignite-2026]: Microsoft Tech Community, Microsoft Agent 365 Blog, "What's new in Microsoft Agent 365: Ignite 2026" (published 2026-11-17; last updated 2026-12-02; accessed 2026-12-03). <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>

[^book-of-news-2026]: Microsoft, "Microsoft Ignite 2026 Book of News" (published 2026-11-19; accessed 2026-12-03). <https://news.microsoft.com/events/ignite/2026/book-of-news/>

[^a365-tools-overview]: Microsoft Learn, "Overview of the Tools page in Microsoft 365 admin center" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-tools-overview>

[^a365-multitenant]: Microsoft Learn, "Manage agents across multiple tenants in the Microsoft 365 admin center (preview)" (last updated 2026-11-09; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-multi-tenant>

[^a365-registry]: Microsoft Learn, "Manage agent registry in Microsoft 365 admin center" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview>

[^a365-graph-api]: Microsoft Learn, "Graph API for agent registry and agent details" (last updated 2026-02-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/graph-api>

[^entra-registry-convergence]: Microsoft Learn, "Agent Registry convergence with Microsoft Agent 365" (last updated 2026-04-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence>

[^a365-connected-platforms]: Microsoft Learn, "Connected platforms in Microsoft Agent 365" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms>

[^a365-cp-anthropic]: Microsoft Learn, "Connect Anthropic Claude managed agents to Microsoft Agent 365" (last updated 2026-09-28; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/connected-platforms-anthropic-claude>

[^agent-map]: Microsoft Learn, "Use Agent Map in the Microsoft 365 admin center" (last updated 2026-10-15; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/admin/manage/agent-map>

[^a365-local-agents]: Microsoft Learn, "Local agents in Microsoft 365 admin center (Preview)" (last updated 2026-09-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local>

[^a365-shadow-ai]: Microsoft Learn, "Shadow AI in Microsoft 365 admin center (Preview)" (last updated 2026-08-25; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-shadow-ai>

[^defender-ai-inventory]: Microsoft Learn, "Discover AI agents and assess security posture using Microsoft Defender" (last updated 2026-12-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory>

[^defender-ai-get-started]: Microsoft Learn, "Enable security for AI agents using Microsoft Defender" (last updated 2026-10-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai>

[^mde-support-matrix]: Microsoft Learn, "Microsoft Defender for Endpoint AI agent support matrix" (last updated 2026-11-12; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix>

[^entra-agentid-whats-new]: Microsoft Learn, "What's new in Microsoft Entra Agent ID" (last updated 2026-12-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id>

[^cs-agent-id]: Microsoft Learn, "Microsoft Entra Agent IDs for Copilot Studio agents" (last updated 2026-08-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities>

[^cs-whats-new]: Microsoft Learn, "What's new in Copilot Studio" (last updated 2026-11-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new>

[^entra-ca-agents]: Microsoft Learn, "Conditional Access for agents" (last updated 2026-07-31; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id>

[^entra-ca-autonomous]: Microsoft Learn, "Secure autonomous agents with Conditional Access" (last updated 2026-07-31; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents>

[^entra-ca-target]: Microsoft Learn, "Target agent identities in Microsoft Entra Conditional Access policies" (last updated 2026-07-31; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities>

[^entra-ca-agent-user]: Microsoft Learn, "Secure agents that act as users with Conditional Access" (last updated 2026-07-31; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-agent-user>

[^entra-manage-agents]: Microsoft Learn, "Manage agent identities in your organization" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin>

[^entra-idp-agents]: Microsoft Learn, "Risky agents (preview)" (last updated 2026-12-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents>

[^idg-agent-overview]: Microsoft Learn, "Governing Agent identities and access" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview>

[^idg-sponsor-tasks]: Microsoft Learn, "Agent identity sponsor tasks in Lifecycle Workflows" (last updated 2025-10-25; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/id-governance/agent-sponsor-tasks>

[^idg-default-inactivity]: Microsoft Learn, "Microsoft Entra Agent ID default inactivity policy (preview)" (last updated 2026-10-13; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy>

[^idg-lifecycle-policies]: Microsoft Learn, "Entra Agent ID lifecycle policies" (last updated 2026-10-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/id-governance/agent-lifecycle-policies>

[^cs-sec-gov]: Microsoft Learn, "Key concepts - Copilot Studio security and governance" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/security-and-governance>

[^gsa-cs-agents]: Microsoft Learn, "Learn about Secure Web And AI Gateway for Microsoft Copilot Studio agents" (last updated 2025-11-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/global-secure-access/concept-secure-web-ai-gateway-agents>

[^gsa-overview]: Microsoft Learn, "What is Global Secure Access?" (last updated 2026-04-15; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/global-secure-access/overview-what-is-global-secure-access>

[^gsa-mcp-firewall]: Microsoft Learn, "Configure Global Secure Access MCP firewall to secure MCP traffic (preview)" (last updated 2026-08-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall>

[^gsa-prompt-injection]: Microsoft Learn, "Protect enterprise generative AI applications with prompt injection protection" (last updated 2026-08-28; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-ai-prompt-injection-protection>

[^a365-tools-gateway]: Microsoft Learn, "Manage Tools Gateway" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway>

[^apim-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and Azure API Management (preview)" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/agent-365>

[^aigw-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and AI Gateway" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365>

[^aigw-tool-threat]: Microsoft Learn, "Protect tool calls with tool threat protection in AI Gateway" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/policy-tool-threat>

[^a365-byo-mcp]: Microsoft Learn, "Bring your own (BYO) MCP server" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server>

[^defender-rtp]: Microsoft Learn, "Protect AI agents in real time using Microsoft Defender" (last updated 2026-07-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection>

[^mde-runtime]: Microsoft Learn, "Set up AI agent runtime protection with Microsoft Defender for Endpoint (Preview)" (last updated 2026-11-20; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection>

[^intune-openclaw]: Microsoft Learn, "Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune" (last updated 2026-05-29; accessed 2026-12-03). <https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings>

[^w365a-provisioning]: Microsoft Learn, "Create a provisioning policy (agents)" (last updated 2026-11-10; accessed 2026-12-03). <https://learn.microsoft.com/en-us/windows-365/agents/create-provisioning-policy-agents>

[^cs-external-threat-detection]: Microsoft Learn, "Enable external threat detection and protection for Copilot Studio custom agents (preview)" (last updated 2026-12-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider>

[^pp-acp]: Microsoft Learn, "Advanced connector policies" (last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/power-platform/admin/advanced-connector-policies>

[^purview-a365]: Microsoft Learn, "Use Microsoft Purview to manage data security & compliance for Microsoft Agent 365" (last updated 2026-05-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/ai-agent-365>

[^pv-cm-assessments]: Microsoft Learn, "Build and manage assessments in Compliance Manager" (last updated 2026-07-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/compliance-manager-assessments>

[^pv-irm-agents]: Microsoft Learn, "Monitoring agents in Insider Risk Management" (last updated 2026-08-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/insider-risk-management-monitoring-agents>

[^pv-billing]: Microsoft Learn, "Learn about Microsoft Purview billing models" (last updated 2026-01-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/purview-billing-models>

[^pv-sd]: Microsoft Learn, "Microsoft Purview service description" (last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description>

[^a365-3p-observability]: Microsoft Learn, "Monitor third-party agent activity in Microsoft Agent 365 (preview)" (last updated 2026-12-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability>

[^a365-activity-sync]: Microsoft Learn, "Agent activity sync to Azure Monitor overview (preview)" (last updated 2026-11-17; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor>

[^xdr-agent-detect]: Microsoft Learn, "Detect and investigate threats to AI agents using Microsoft Defender (Preview)" (last updated 2026-08-07; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection>

[^def-posture]: Microsoft Learn, "Understand AI agent risk in Microsoft Defender" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment>

[^defender-whats-new]: Microsoft Learn, "What's new in Microsoft Defender XDR" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/whats-new>

[^defender-agentsinfo]: Microsoft Learn, "AgentsInfo" (last updated 2026-06-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table>

[^xdr-isoc-retention]: Microsoft Learn, "Data ingestion, retention, and billing for ISOC in Microsoft Defender" (last updated 2026-11-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention>

[^defender-behaviorinfo]: Microsoft Learn, "BehaviorInfo (Preview)" (last updated 2026-01-12; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table>

[^xdr-isoc-overview]: Microsoft Learn, "ISOC in Microsoft Defender" (last updated 2026-10-22; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/isoc-overview>

[^gsa-agent-discovery]: Microsoft Learn, "AI agent discovery in Global Secure Access (preview)" (last updated 2026-11-22; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery>

[^sentinel-whats-new]: Microsoft Learn, "What's new in Microsoft Sentinel" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/sentinel/whats-new>

[^sentinel-mcp-ga-blog]: Microsoft Tech Community, Microsoft Security Blog, "Microsoft Sentinel MCP server - Generally Available With Exciting New Capabilities" (published 2025-11-18; accessed 2026-12-03). <https://techcommunity.microsoft.com/blog/microsoft-security-blog/microsoft-sentinel-mcp-server---generally-available-with-exciting-new-capabiliti/4470125>

[^sentinel-mcp-billing]: Microsoft Learn, "Understand Microsoft Sentinel MCP server pricing, limits, and availability" (last updated 2026-05-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-billing>

[^copilot-credits-billing]: Microsoft Learn, "Understand usage-based billing and cost management for Copilot Credits" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/copilot/plan/usage-based-billing-overview-copilot-credits>

[^a365-use-cases]: Microsoft Learn, "Understand use case classification in Microsoft Cowork and Agent 365 (Frontier)" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/business-use-case-for-agents>

[^a365-business-analytics]: Microsoft Learn, "Introduction to Agent 365 Business Analytics (Frontier)" (last updated 2026-11-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/a365-business-analytics/introduction>

[^w365a-billing]: Microsoft Learn, "Set up billing for Windows 365 for Agents" (last updated 2026-07-31; accessed 2026-12-03). <https://learn.microsoft.com/en-us/windows-365/agents/billing-w365a>

[^a365-onboard]: Microsoft Learn, "Discover, create, and onboard agents with their own identity (preview)" (last updated 2026-11-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/onboard>

[^a365-sdk]: Microsoft Learn, "Microsoft Agent 365 SDK overview" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/agent-365-sdk>

[^a365-partner-agents]: Microsoft Learn, "Ecosystem partner agents available in Agent 365" (last updated 2026-10-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/third-party-agents>

[^cs-agent-account]: Microsoft Learn, "Give your agent an account (Microsoft Copilot) (Frontier)" (last updated 2026-10-15; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/agents-experience/authoring-agent-account>

[^fdy-autopilot]: Microsoft Learn, "Quickstart: Build your first autopilot" (last updated 2026-12-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/agent-365>

[^fdy-mcp-auth]: Microsoft Learn, "Set up authentication for Model Context Protocol (MCP) tools" (last updated 2026-12-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/mcp-authentication>

[^w365a-intro]: Microsoft Learn, "What is Windows 365 for Agents?" (last updated 2026-07-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/windows-365/agents/introduction-windows-365-for-agents>

[^m365-autopilot]: Microsoft Learn, "Autopilot (Frontier) overview" (last updated 2026-11-10; accessed 2026-12-03). <https://learn.microsoft.com/en-us/copilot/autopilot/overview>

[^m365-frontier-start]: Microsoft Learn, "Get started with the Microsoft Frontier Program" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier>

[^mde-whatsnew]: Microsoft Learn, "New features in Microsoft Defender for Endpoint" (last updated 2026-12-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint>

[^a365-otel-distro]: Microsoft Learn, "Microsoft OpenTelemetry Distro" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/microsoft-opentelemetry>

[^sentinel-mcp-overview]: Microsoft Learn, "What is Microsoft Sentinel’s support for Model Context Protocol (MCP)?" (last updated 2026-05-07; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-mcp-overview>

[^blog-g7]: Microsoft Cloud Blog, "Introducing Microsoft 365 G7: Intelligence + Trust for the mission ahead" (published 2026-09-15; last updated 2026-10-01; accessed 2026-12-03). <https://www.microsoft.com/en-us/microsoft-cloud/blog/us-government/2026/09/15/introducing-microsoft-365-g7-intelligence-trust-for-the-mission-ahead/>

[^gsa-limitations]: Microsoft Learn, "Known limitations for Global Secure Access" (last updated 2026-11-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/global-secure-access/reference-current-known-limitations>

[^cs-gcc]: Microsoft Learn, "Copilot Studio for US Government customers" (last updated 2026-07-20; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-licensing-gcc>

[^pp-inventory]: Microsoft Learn, "Power Platform inventory" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/power-platform/admin/power-platform-inventory>

[^a365-cloud-endpoints]: Microsoft Learn, "Configure the Agent 365 CLI for US Government clouds" (last updated 2026-10-20; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/configure-cloud-endpoints>

[^aigw-migrate]: Microsoft Learn, "Migrate from the AI Gateway tier in API Management" (last updated 2026-10-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource>

[^mda-o365]: Microsoft Learn, "How Defender for Cloud Apps helps protect your Microsoft 365 environment" (last updated 2026-07-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-cloud-apps/protect-office-365>

[^a365-product]: Microsoft, "Microsoft Agent 365" product page (no last-updated date; accessed 2026-12-03). <https://www.microsoft.com/en-us/microsoft-agent-365>

[^foundry-entra-admin]: Microsoft Learn, "Manage Microsoft Foundry agent availability as an administrator" (last updated 2026-10-09; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin>

[^cs-identities]: Microsoft Learn, "Agent identities and authentication for Copilot Studio" (last updated 2026-08-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/govern-agents-identities-overview>

[^aigw-regions]: Microsoft Learn, "Region availability and scalability" (last updated 2026-11-17; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/region-availability>

[^workiq-overview]: Microsoft Learn, "Work IQ overview" (last updated 2026-11-19; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq>

[^workiq-cli]: Microsoft Learn, "Microsoft Work IQ CLI" (last updated 2026-09-25; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/cli>

[^workiq-mcp]: Microsoft Learn, "Work IQ MCP overview" (last updated 2026-11-10; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/overview>

[^workiq-policy]: Microsoft Learn, "Policy governance for Work IQ MCP" (last updated 2026-06-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp>

[^a365-tooling-servers]: Microsoft Learn, "Understand MCP server options in Agent 365" (last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/tooling-servers-overview>

[^cs-quarantine]: Microsoft Learn, "Quarantine noncompliant agents with the Power Platform API" (last updated 2026-07-14; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-api-quarantine>

[^fdy-govern-tools]: Microsoft Learn, "Govern tools in Microsoft Foundry (preview)" (last updated 2026-11-17; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-tools>

[^foundry-guardrails]: Microsoft Learn, "Guardrails and controls overview in Microsoft Foundry" (last updated 2026-11-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/guardrails/guardrails-overview>

[^foundry-intervention]: Microsoft Learn, "Intervention points" (last updated 2026-03-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/guardrails/intervention-points>

[^foundry-governance]: Microsoft Learn, "Foundry governance" (last updated 2026-11-10; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview>

[^foundry-custom]: Microsoft Learn, "Register and manage custom agents" (last updated 2026-10-28; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/register-custom-agent>

[^foundry-migrate-custom]: Microsoft Learn, "Migrate custom agents to external agents" (last updated 2026-10-27; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/migrate-custom-to-external-agent>

[^pv-copilot-studio]: Microsoft Learn, "Use Microsoft Purview to manage data security & compliance for Microsoft Copilot Studio" (last updated 2026-05-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/ai-copilot-studio>

[^pv-foundry]: Microsoft Learn, "Use Microsoft Purview to manage data security & compliance for Microsoft Foundry" (last updated 2026-05-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/ai-azure-foundry>

[^pv-entra-apps]: Microsoft Learn, "Use Microsoft Purview to manage data security & compliance for Entra-registered AI apps" (last updated 2026-05-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/ai-entra-registered>

[^sentinel-regions]: Microsoft Learn, "Geographical availability and data residency in Microsoft Sentinel" (last updated 2026-11-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/sentinel/geographical-availability-data-residency>

[^cs-billing]: Microsoft Learn, "Billing rates and management" (last updated 2026-11-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management>

[^apim-ignite-blog]: Microsoft Tech Community, Integrations on Azure Blog, "What's new in Azure API Management at Microsoft Ignite 2026" (published 2026-11-17; last updated 2026-11-17; accessed 2026-12-03). <https://techcommunity.microsoft.com/blog/integrationsonazureblog/whats-new-in-azure-api-management-at-microsoft-ignite-2026/4574194>

[^copilot-licensing]: Microsoft Learn, "License options for Microsoft Copilot" (last updated 2026-10-19; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/copilot/microsoft-365-copilot-licensing>
