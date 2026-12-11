---
title: "Control objectives and the acceptance-test method"
slug: "acceptance-test-method"
part: "Part I. Foundations: architecture, threats and method"
chapter: "5"
order: 5
summary: "Ten control objectives, the evidence each control leaves, and the four-leg acceptance-test method, taught on the author's proposed two-door acceptance test."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses: ["Microsoft Agent 365 or Microsoft 365 E7", "Microsoft Entra ID P1 or P2", "Microsoft Defender Suite, Microsoft 365 E5 or Microsoft 365 E7 (90-day hunting retention)", "Microsoft Purview Audit (Standard) or Audit (Premium)", "An Azure subscription (API Management, Log Analytics, Microsoft Sentinel)", "Microsoft 365 E3 (view Local Agents)", "Microsoft 365 E5 or E7 (Intune OpenClaw block)", "Microsoft Intune with enrolled Windows devices (Local Agents, local-agent block)", "Frontier preview opt-in in the Microsoft 365 admin center (Local Agents)"]
  roles: ["AI Administrator", "Global Administrator", "Global Reader", "AI Reader", "Security Reader", "Security Administrator", "Security Operator", "Reports Reader", "User Experience Success Manager", "Intune Administrator", "Agent ID Administrator", "Conditional Access Administrator", "Information Protection Admins (Purview role group)", "Purview Data Security AI Admin", "Audit Logs or View-Only Audit Logs (Purview roles)", "Log Analytics Reader, Monitoring Reader or Reader", "Privileged Monitoring Data Reader", "Microsoft Sentinel Reader"]
control_objectives: ["CO1", "CO2", "CO3", "CO4", "CO5", "CO6", "CO7", "CO8", "CO9", "CO10"]
features:
  - name: "Agent 365 agent registry"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
  - name: "AgentsInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/whats-new"
    source_date: 2026-11-16
  - name: "Local Agents page (Frontier)"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
  - name: "Microsoft Entra Agent ID sign-in and audit logs"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents"
    source_date: 2026-11-06
  - name: "Conditional Access for agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
  - name: "MCP server block in the Agent 365 Tools registry"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
  - name: "MCP server requests (Requests (preview) tab)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers"
    source_date: 2026-11-24
  - name: "Manage Tools Gateway"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
  - name: "Bring your own (BYO) MCP server and the Agent 365 Tooling Gateway"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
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
  - name: "Work IQ MCP policy governance"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp"
    source_date: 2026-06-16
  - name: "Purview DLP for Copilot: block sensitive information types in prompts"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about"
    source_date: 2026-12-09
  - name: "Purview DLP for Copilot: block external email from being processed"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about"
    source_date: 2026-12-09
  - name: "Custom sensitive information types"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/sit-create-a-custom-sensitive-information-type"
    source_date: 2026-06-22
  - name: "Sensitivity labels and label policies"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/create-sensitivity-labels"
    source_date: 2026-10-07
  - name: "Activity explorer"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer"
    source_date: 2026-07-22
  - name: "Defender threat detection for AI agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
  - name: "BehaviorInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table"
    source_date: 2026-01-12
  - name: "Agent activity sync to Azure Monitor"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
  - name: "Agent block, unblock and delete in the Microsoft 365 admin center"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions"
    source_date: 2026-09-23
  - name: "Agent requests"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-requests"
    source_date: 2026-09-02
  - name: "Agent Activity tab"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-details"
    source_date: 2026-10-20
  - name: "Foundry agent admin state"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
  - name: "Microsoft Purview Audit"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/audit-solutions-overview"
    source_date: 2026-05-18
  - name: "Agent 365 Frontier program"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
  - name: "Zero Trust Assessment (community module) and its AI pillar"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/security/zero-trust/assessment/overview"
    source_date: 2026-11-11
  - name: "Microsoft Frontier Program (Microsoft 365)"
    status: "Frontier preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier"
    source_date: 2026-11-16
  - name: "Agent 365 observability (OpenTelemetry ingestion)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts"
    source_date: 2026-10-01
  - name: "Log Analytics workspace retention"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/azure-monitor/logs/data-retention-configure"
    source_date: 2026-09-02
  - name: "Microsoft Sentinel tables, tiers and retention"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention"
    source_date: 2026-07-02
  - name: "CloudAppEvents advanced hunting table"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table"
    source_date: 2025-05-15
  - name: "Foundry MCP tool governance through a gateway"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance"
    source_date: 2026-11-06
  - name: "API Management validate-azure-ad-token policy"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy"
    source_date: 2026-08-18
  - name: "API Management MCP server monitoring"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers"
    source_date: 2026-06-23
  - name: "Purview audit of agent operations"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/audit-log-activities"
    source_date: 2026-11-03
  - name: "New Purview Classifiers experience"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/data-classification-overview"
    source_date: 2026-09-29
sources:
  - key: "author-two-door"
    title: "Agent 365 MCP tool policy: an acceptance test from discovery to SecOps"
    url: "https://jatinmadan.com/blog/verifying-mcp-enforcement-with-microsoft-agent-365"
    source_date: null
    accessed: 2026-12-03
  - key: "reinhard-prove-block"
    title: "Agent 365 MCP Governance: Prove the Block, Not the Badge"
    url: "https://jannikreinhard.com/agent-365-apim-mcp-governance/"
    source_date: 2026-10-22
    accessed: 2026-12-03
  - key: "a365-registry"
    title: "Manage agent registry in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "a365-sd"
    title: "Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "a365-roles"
    title: "Agent management roles and permissions in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms"
    source_date: 2026-05-08
    accessed: 2026-12-03
  - key: "a365-agent-actions"
    title: "Governance and lifecycle actions for agents available in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions"
    source_date: 2026-09-23
    accessed: 2026-12-03
  - key: "a365-agent-details"
    title: "Understand agent details in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-details"
    source_date: 2026-10-20
    accessed: 2026-12-03
  - key: "a365-agent-requests"
    title: "Manage agent requests in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-requests"
    source_date: 2026-09-02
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
  - key: "a365-tools-gateway"
    title: "Manage Tools Gateway"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "a365-byo-mcp"
    title: "Bring your own (BYO) MCP server"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server"
    source_date: 2026-11-05
    accessed: 2026-12-03
  - key: "a365-local-agents"
    title: "Local agents in Microsoft 365 admin center (Preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
    accessed: 2026-12-03
  - key: "a365-data-residency"
    title: "Data handling, data residency, and compliance in Agent 365 observability"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
    accessed: 2026-12-03
  - key: "a365-activity-sync"
    title: "Agent activity sync to Azure Monitor overview (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
    accessed: 2026-12-03
  - key: "a365-otel-concepts"
    title: "Agent 365 observability concepts"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts"
    source_date: 2026-10-01
    accessed: 2026-12-03
  - key: "a365-otel-troubleshoot"
    title: "Troubleshoot direct OTel observability"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-troubleshooting"
    source_date: 2026-10-01
    accessed: 2026-12-03
  - key: "a365-frontier"
    title: "Preview Microsoft Agent 365 features through the Frontier program"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/frontier"
    source_date: 2026-11-30
    accessed: 2026-12-03
  - key: "m365-frontier-start"
    title: "Get started with the Microsoft Frontier Program"
    url: "https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier"
    source_date: 2026-11-16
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
  - key: "apim-monitor-mcp"
    title: "Monitor MCP server traffic in Azure API Management"
    url: "https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers"
    source_date: 2026-06-23
    accessed: 2026-12-03
  - key: "apim-validate-token"
    title: "Validate Microsoft Entra token"
    url: "https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy"
    source_date: 2026-08-18
    accessed: 2026-12-03
  - key: "fdy-mcp-gateway"
    title: "Govern MCP tools by using a gateway"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "foundry-entra-admin"
    title: "Manage Microsoft Foundry agent availability as an administrator"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
    accessed: 2026-12-03
  - key: "fdy-trace-data"
    title: "Tracing and data handling"
    url: "https://learn.microsoft.com/en-us/azure/foundry/observability/concepts/trace-data"
    source_date: 2026-06-02
    accessed: 2026-12-03
  - key: "workiq-policy"
    title: "Policy governance for Work IQ MCP"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp"
    source_date: 2026-06-16
    accessed: 2026-12-03
  - key: "entra-roles"
    title: "Microsoft Entra built-in roles"
    url: "https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference"
    source_date: 2026-11-03
    accessed: 2026-12-03
  - key: "entra-agent-logs"
    title: "Microsoft Entra Agent ID logs"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "entra-ca-agents"
    title: "Conditional Access for agents"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
    accessed: 2026-12-03
  - key: "entra-log-retention"
    title: "Microsoft Entra data retention"
    url: "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention"
    source_date: 2026-01-06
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
  - key: "entra-bedrock-agent"
    title: "Secure an Amazon Bedrock agent with Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/integrate-aws-bedrock-agent"
    source_date: 2026-11-06
    accessed: 2026-12-03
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
  - key: "defender-behaviorinfo"
    title: "BehaviorInfo (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table"
    source_date: 2026-01-12
    accessed: 2026-12-03
  - key: "xdr-isoc-retention"
    title: "Data ingestion, retention, and billing for ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention"
    source_date: 2026-11-24
    accessed: 2026-12-03
  - key: "xdr-ah-overview"
    title: "Proactively hunt for threats with advanced hunting in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview"
    source_date: 2026-11-09
    accessed: 2026-12-03
  - key: "xdr-ah-sentinel"
    title: "Advanced hunting with Microsoft Sentinel data in Microsoft Defender portal"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-microsoft-defender"
    source_date: 2026-10-15
    accessed: 2026-12-03
  - key: "defender-rtp"
    title: "Protect AI agents in real time using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
    accessed: 2026-12-03
  - key: "xdr-agent-detect"
    title: "Detect and investigate threats to AI agents using Microsoft Defender (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
    accessed: 2026-12-03
  - key: "pv-dlp-copilot"
    title: "Learn about using Microsoft Purview Data Loss Prevention to protect interactions with Microsoft 365 Copilot, Copilot Chat, and Cowork"
    url: "https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about"
    source_date: 2026-12-09
    accessed: 2026-12-10
  - key: "pv-sit-create"
    title: "Create custom sensitive information types"
    url: "https://learn.microsoft.com/en-us/purview/sit-create-a-custom-sensitive-information-type"
    source_date: 2026-06-22
    accessed: 2026-12-03
  - key: "pv-sit-powershell"
    title: "Create a custom sensitive information type using PowerShell"
    url: "https://learn.microsoft.com/en-us/purview/sit-create-a-custom-sensitive-information-type-in-scc-powershell"
    source_date: 2026-06-26
    accessed: 2026-12-03
  - key: "pv-classifiers"
    title: "Microsoft Purview classifiers overview"
    url: "https://learn.microsoft.com/en-us/purview/data-classification-overview"
    source_date: 2026-09-29
    accessed: 2026-12-03
  - key: "pv-labels-start"
    title: "Get started with sensitivity labels"
    url: "https://learn.microsoft.com/en-us/purview/get-started-with-sensitivity-labels"
    source_date: 2026-04-16
    accessed: 2026-12-03
  - key: "pv-labels-create"
    title: "Create and configure sensitivity labels and their policies"
    url: "https://learn.microsoft.com/en-us/purview/create-sensitivity-labels"
    source_date: 2026-10-07
    accessed: 2026-12-03
  - key: "pv-activity-explorer"
    title: "Get started with activity explorer"
    url: "https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer"
    source_date: 2026-07-22
    accessed: 2026-12-03
  - key: "pv-audit-overview"
    title: "Learn about auditing solutions in Microsoft Purview"
    url: "https://learn.microsoft.com/en-us/purview/audit-solutions-overview"
    source_date: 2026-05-18
    accessed: 2026-12-03
  - key: "pv-audit-search"
    title: "Search the audit log"
    url: "https://learn.microsoft.com/en-us/purview/audit-search"
    source_date: 2026-06-19
    accessed: 2026-12-03
  - key: "pv-audit-activities"
    title: "Audit log activities"
    url: "https://learn.microsoft.com/en-us/purview/audit-log-activities"
    source_date: 2026-11-03
    accessed: 2026-12-03
  - key: "az-monitor-retention"
    title: "Manage data retention in a Log Analytics workspace"
    url: "https://learn.microsoft.com/en-us/azure/azure-monitor/logs/data-retention-configure"
    source_date: 2026-09-02
    accessed: 2026-12-03
  - key: "sentinel-tiers"
    title: "Manage tables, tiers, and retention in Sentinel"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention"
    source_date: 2026-07-02
    accessed: 2026-12-03
  - key: "zta-overview"
    title: "What is the Zero Trust Assessment?"
    url: "https://learn.microsoft.com/en-us/security/zero-trust/assessment/overview"
    source_date: 2026-11-11
    accessed: 2026-12-03
  - key: "zta-ai-pillar"
    title: "Configure agent identity security with the Zero Trust Assessment"
    url: "https://learn.microsoft.com/en-us/security/zero-trust/assessment/ai-pillar"
    source_date: 2026-06-04
    accessed: 2026-12-03
  - key: "rfc6761"
    title: "Special-Use Domain Names (RFC 6761)"
    url: "https://www.rfc-editor.org/rfc/rfc6761.html"
    source_date: null
    accessed: 2026-12-04
---
This chapter defines what the book means by a control that works: ten control objectives, the evidence each control must leave, and the one acceptance-test method later chapters use. It teaches the method on the author's two-door acceptance test for Model Context Protocol (MCP) tool policy, a proposal whose article reports no results from running it.[^author-two-door]

> **Evidence status:** every product statement in this chapter is documented by Microsoft on the dated page cited, unless marked [community] or labeled Author's inference. The COs, the method, the result values and the procedures are the author's proposed design. Nothing in this chapter has been run in the book's lab yet; each procedure and test is marked *Lab status: Not yet run*.

## 5.1 The ten control objectives and the control catalog

A control objective (CO) is an outcome the deployment must reach for every agent, whatever product delivers it. Execution containment (network, endpoint, Cloud PC) is not an eleventh objective; its controls serve CO3 (token conditions) and CO4 (enforcement points). Each control sits on a book layer (Chapter 2, planned), from L0 entitlement to L8 lifecycle and value; enforcement splits into L5a token, L5b harness, L5c network, L5d tool gateway, L5e server and resource, L5f endpoint and L5g data.

**T5.1 Control objectives at a glance.** Statuses, roles and stores come from the pages cited; layers are the book's assignment.

| CO | Typical controls (status; source date) | Layer | Owner role (readers noted) | Evidence store |
|---|---|---|---|---|
| CO1 Discover | Agent registry (No label; Learn, 2026-12-10) with CSV export;[^a365-registry] Local Agents (Frontier preview, though the page also says public preview; Learn, 2026-09-04)[^a365-local-agents] | L1, L2 | Registry: AI Administrator or Global Administrator; Global Reader and AI Reader read only.[^a365-roles] Local Agents: eight roles, such as Security Reader or Intune Administrator, not AI Reader[^a365-local-agents] | Registry export; `AgentsInfo` (Preview; Learn, 2026-11-16)[^defender-whats-new] |
| CO2 Identify | Entra agent identities and their logs (No label; Learn, 2026-11-06)[^entra-agent-logs] | L3 | Agent ID Administrator; Reports Reader reads logs[^entra-roles] | Sign-ins (`agentSignIn`) and audit events (`agentType`)[^entra-agent-logs] |
| CO3 Authorize | Conditional Access for agents (No label; Learn, 2026-07-31)[^entra-ca-agents] | L4, L5a | Conditional Access Administrator,[^entra-roles] not AI Administrator[^a365-agent-actions] | Entra sign-in logs[^entra-agent-logs] |
| CO4 Constrain tools | Tools registry server block (No label; Learn, 2026-11-24;[^a365-tools-manage] Microsoft's Ignite blog, 2026-12-02, calls the registry GA but gives the block no status;[^tc-a365-ignite-2026] [Appendix B](/guides/agent-365/status)); Tools Gateway and bring-your-own (BYO) MCP server (Preview; Learn, 2026-11-05);[^a365-tools-gateway][^a365-byo-mcp] API Management or AI Gateway integration (Preview; Learn, 2026-09-24);[^apim-agent365] Defender real-time protection (Tooling Servers GA; Foundry and Copilot Studio Preview; Learn, 2026-07-01);[^defender-rtp] Work IQ MCP policy (No label; Learn, 2026-06-16)[^workiq-policy] | L5b to L5f | AI Administrator or Global Administrator approve server requests (Preview; Learn, 2026-11-24);[^a365-tools-manage] Global Administrator connects a gateway[^a365-tools-gateway] | API Management `requests` (No label; Learn, 2026-06-23);[^apim-monitor-mcp] AI Gateway logs (No label; Learn, 2026-11-06);[^fdy-mcp-gateway] `CloudAppEvents` (No label; Learn, 2025-05-15);[^xdr-cloudappevents][^a365-byo-mcp] `BehaviorInfo` (Preview; Learn, 2026-01-12)[^defender-behaviorinfo][^defender-rtp] |
| CO5 Protect data | Copilot-location DLP (block on sensitive information types, or SITs, in prompts: Preview; Learn, 2026-12-09);[^pv-dlp-copilot] sensitivity labels (No label; Learn, 2026-10-07)[^pv-labels-create] | L5g | Purview Data Security AI Admin;[^pv-dlp-copilot] Information Protection Admins[^pv-labels-start] | DLP alerts; Activity explorer (No label; Learn, 2026-07-22), 30 days of unified audit data[^pv-activity-explorer] |
| CO6 Detect | Defender threat detection for AI agents (Preview; Learn, 2026-08-07)[^xdr-agent-detect] | L6, L7 | Security Operator[^entra-roles] | `AlertInfo`, `AlertEvidence`, `BehaviorInfo`, `CloudAppEvents`[^xdr-agent-detect] |
| CO7 Respond | Registry agent block (No label; Learn, 2026-09-23);[^a365-agent-actions] Defender custom blocking rules[^defender-rtp] | L7 | AI Administrator or Global Administrator[^a365-roles] | `AgentsInfo` `LifecycleStatus`, not documented as set by a registry block;[^defender-agentsinfo] Microsoft maps no registry action to an audit operation name (CM B32, Q17), so the test records which operation appears[^pv-audit-activities] |
| CO8 Audit | Purview audit of agent operations (No label; Learn, 2026-11-03)[^pv-audit-activities] | L6 | `Audit Logs` or `View-Only Audit Logs`, unrestricted (T5.2)[^pv-audit-search] | `AIInvokeAgent`, `AIExecuteTool`, `AIGuardrail`[^pv-audit-activities] |
| CO9 Govern lifecycle | Agent requests (No label; Learn, 2026-09-02);[^a365-agent-requests] delete with 30-day recovery[^a365-agent-actions] | L8 | AI Administrator or Global Administrator;[^a365-roles] Agent ID Administrator for identities[^entra-roles] | Request state; audited delete and restore[^a365-agent-actions] |
| CO10 Measure value | Agent Activity tab (No label; Learn, 2026-10-20)[^a365-agent-details] | L8 | Roles that can "View insights and organization data"[^a365-roles] | Activity tab, 30-day default view[^a365-agent-details] |

Where pages disagree, the book follows the later one. `AgentsInfo` is unlabeled on its schema page (2026-06-03) but Preview in What's new (2026-11-16).[^defender-agentsinfo][^defender-whats-new] To connect a gateway, the API Management page (2026-09-24) asks for a tenant-level administrator, the Tools Gateway page (2026-11-05) for Global Administrator.[^apim-agent365][^a365-tools-gateway] The agent-actions page (2026-09-23) marks Agent 365 real-time protection Preview, but What's new (2026-11-16) lists tooling servers GA, as the protection page does.[^a365-agent-actions][^defender-whats-new][^defender-rtp]

Copilot Studio blocking rules from Defender's legacy onboarding don't migrate when it retires on 2026-12-23; agents without an enabled rule then only audit.[^defender-rtp] Re-run Copilot Studio CO4 and CO7 tests afterward ([Section 26.2](/guides/agent-365/copilot-studio-protection-retirement)).

The full catalog adds portal path, license, retention (T5.2) and a coverage strip, one column per agent type (the seven in [Chapter 1](/guides/agent-365/what-agent-365-is), T1.3), valued Yes, Cond (conditional), No or ? (unknown). The strip is the book's assessment from the sources in Chapter 2 (planned), not Microsoft's.

Run P5.2 before P5.3 and P5.1.

### P5.3 Build the control register for your tenant

| Field | Value |
|---|---|
| Owner role (least privilege) | Global Reader: it views the registry and, read-only, Tools and settings,[^a365-roles] and reads advanced hunting data (endpoint data per Defender for Endpoint settings).[^xdr-ah-overview] CSV export rights are (unclear) |
| Day label | Day 0, refreshed after Day 2 changes |
| Prerequisites | T5.1; P5.2; a Microsoft cloud subscription for the registry (available in GCC);[^a365-sd] E7 or Agent 365 in the tenant for agent risk[^a365-registry] |
| Status of features used | Agent registry (No label; Learn, 2026-12-10); `AgentsInfo` (Preview; Learn, 2026-11-16) |
| Steps | 1. Export the registry to CSV.[^a365-registry] 2. Query the latest `AgentsInfo` row per agent (`summarize arg_max(Timestamp, *) by AgentId`) for `McpServers` and `LifecycleStatus`; copy only server URLs, as `McpServers` also holds credential configuration.[^defender-agentsinfo] 3. Note each MCP server's registry status, `Available` or `Blocked`.[^a365-tools-manage] 4. Write one row per control: T5.1's columns plus UI path, coverage, page date, license, retention, test ID, maturity (5.3) and verified-on date |
| Rollback | None; the register is a document |
| Evidence produced | The register, kept with the workbook outside the test tenant |
| Acceptance test | None directly; later chapters' tests use its rows |
| Verified on | 2026-12-03 |
| Lab status | Not yet run |

## 5.2 Why a control-plane denial is not sign-off

A control-plane denial is a refusal caused by an admin setting at one enforcement point, such as a gateway refusing an MCP server blocked in the Microsoft 365 admin center. It proves one door is shut, not that no other door exists.

Agent 365 doesn't automatically route agents through a customer-hosted gateway; the developer points the agent at the gateway's MCP endpoint.[^apim-agent365] A BYO server block covers only supported clients' calls through the Agent 365 Tooling Gateway and, Microsoft warns, may not stop direct access.[^a365-byo-mcp] A block under **Agents** > **Tools** doesn't close the endpoint to callers off the governed path; that takes a separate service or API policy.[^a365-tools-manage] Microsoft's remedy: only the gateway may reach the server, or private networking or network controls where supported.[^apim-agent365]

The two-door test makes this a sign-off rule: while the runtime can still call the server directly, a gateway denial earns no sign-off, and in the author's design the server accepts only the gateway's credential.[^author-two-door] The test needs three proofs: the route, a block that holds end to end, and evidence security operations (SecOps) can tie to the named agent. First record the intended token audience, the agent identity and its grants.

1. **Route and baseline.** Record the discovered configuration, such as the server URLs in `AgentsInfo` `McpServers`.[^defender-agentsinfo] Send a benign call through the gateway and tie its success to the agent.
2. **Gateway door.** With the server owner, block the test server under **Agents** > **Tools** > **Registry**[^a365-tools-manage] and repeat the call. Through API Management or AI Gateway, Agent 365's managed `return-response` policy makes the gateway answer every request to that server, `tools/list` included, with HTTP 403, `AccessBlockedByGateway` and an `x-correlation-id` header.[^apim-agent365][^aigw-agent365] The server log must show no execution.
3. **Direct door.** From the authorized test runtime, resend the baseline request (same body, headers and MCP revision) to the server's own URL with an ordinary token obtainable without the gateway. The server must refuse before parsing, logging the caller check as the reason, and no tool may run in the window checked. A protocol error logged after that check passed is a Fail (Chapter 25); one returned before it proves nothing: fix the copy and repeat. Only a 403 with no server log line, or a connection failure from a disallowed network, counts as a network-layer refusal (the book's rule; Chapter 25); a BYO server needs a public endpoint,[^a365-byo-mcp] so private networking can't close this door there. Record the token audience, reason and window.
4. **SecOps evidence.** Find a gateway-denial record SecOps can tie to the baseline agent identity in the test window: the API Management `requests` row[^apim-monitor-mcp] or, for BYO, `CloudAppEvents`;[^a365-byo-mcp] whether a refused call writes one is (unclear). Record how it was tied to the agent, and check the server outcome separately.

If any step fails, there is no sign-off; the agent counts as shadow AI until fixed. In the author's method, argument-level checks and deny-by-default stay with the deployer, in gateway policy or the server. [Chapter 25](/guides/agent-365/two-door-mcp-test) applies the test in full.

Only the API Management and AI Gateway integration documents the 403; a BYO or Work IQ block's denial format is (unclear). A Defender real-time protection audit is no denial either: the default rule logs a behavior and lets the action run.[^defender-rtp] An independent practitioner's post makes the same case ("A gateway cannot reject a request it never receives"), also without measured results [community].[^reinhard-prove-block]

**D5.1 The two-door test.** Door 2 must be refused by the server or a network-layer control (the author's method; Chapter 25's design requires both).

```mermaid
flowchart LR
  C["Agent runtime (MCP client)"]
  G["Gateway enforcing the Agent 365 block"]
  S["MCP server"]
  R["Downstream resource"]
  C -->|"Door 1: gateway MCP endpoint"| G
  G -->|"allowed call"| S
  G -.->|"blocked: HTTP 403 AccessBlockedByGateway"| C
  C -.->|"Door 2: server URL with an ordinary token"| S
  S -->|"authorized call only"| R
```

## 5.3 The four legs, three records and five result values

The author generalizes the two-door test into one proposed method: four legs, then three records.

1. **Benign baseline.** The same harmless action succeeds on the governed route and shows in the downstream log. Broken routes, expired secrets and missing roles also cause refusals, so without a passing baseline a refusal proves nothing.
2. **Enforce.** Apply one control, wait its documented window (5.4) and repeat the identical action. Expect a specific code, message or behavior; "it failed" is not enough.
3. **Evidence.** Show the control's own record (correlation ID, behavior row, sign-in failure or audit record) and no execution downstream.
4. **Bypass.** Repeat by the most direct route that avoids the control: the server's own URL, another channel or token type, an unmanaged device or a legacy object. The refusal must come from the right layer for the right reason (5.5).

The records are (a) **restore**: remove the control and re-run the baseline, proving the unblock path; (b) **evidence location and retention** (T5.2); and (c) **deployer-owned residue**, such as argument checks on a custom server.

| Result | Meaning |
|---|---|
| Pass | The expected refusal and record appear, and the right layer refuses the bypass for the right reason |
| Fail | No specific refusal within the window or the test card's limit (5.4); no control record, or downstream execution; or a working bypass with no compensating control |
| Gap recorded | The bypass worked and a compensating control is documented (5.8); not a sign-off |
| Invalid run | The baseline or a session check (license or store) failed |
| Not run | The feature needs a license or Frontier access the lab lacks |

Telemetry can fail quietly: if no user has an E7 or Agent 365 license assigned, the observability endpoint (No label; Learn, 2026-10-01) answers `200 OK` but rejects every span with `tenant_not_licensed`,[^a365-otel-concepts] and a success response doesn't prove ingestion.[^a365-otel-troubleshoot] Before each session, confirm an assigned license and that a benign run reaches each store the session's tests read, within its T5.3 window. A failed license check makes every test that session an Invalid run; a failed store check, every test reading that store.

Frontier results stand apart: Agent 365 Frontier (Frontier preview; Learn, 2026-11-30) has no specific SLA, is not for product evaluations, and can lose feature support at any time,[^a365-frontier] so a Frontier result carries its run date and label and supports no durable product claim.

The register (P5.3) rates each control: M0 not configured, M1 configured, M2 audit or report-only with clean results, M3 enforced, M4 proven by a passing test with the bypass leg, M5 proven and on the regression schedule.

**D5.2 Four-leg flow and result values.**

```mermaid
flowchart TD
  N["Feature needs a license or Frontier access the lab lacks"] --> NR["Not run"]
  H["Session checks: license and stores"] -->|"fail"| INV["Invalid run"]
  H -->|"pass"| B["Leg 1: benign baseline on the governed route"]
  B -->|"fails"| INV
  B -->|"succeeds and is logged"| E["Leg 2: apply one control, wait the window, repeat"]
  E -->|"no specific refusal within the window or limit"| F["Fail"]
  E -->|"expected refusal"| V["Leg 3: control record and no downstream execution"]
  V -->|"no record, or downstream execution"| F
  V -->|"record found, nothing ran downstream"| Y["Leg 4: bypass by the most direct route"]
  Y -->|"refused by the right layer for the right reason"| P["Pass"]
  Y -->|"bypass works, compensating control documented"| GAP["Gap recorded: not a sign-off"]
  Y -->|"bypass works, no compensating control"| F
  P --> REC["Records: restore and re-run baseline, evidence and retention, deployer-owned residue"]
  GAP --> REC
```

**T5.4 Test card template.** Header: Test ID `AT-<chapter>.<n>` [correlation test] · Day label · COs · Lab status: Not yet run · Expected result (a result value); Result once run. Tests tagged `measured` add Repetitions and Timestamps (5.4).

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| | | | | | |

### AT-5.1 Method dry run

AT-5.1 [no correlation test] · Day 0 · COs: all (the method) · Lab status: Not yet run · Expected result: Invalid run. Purpose: proves the team will not sign off a refusal caused by a broken route.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| Point the test agent's MCP tool at an unresolvable host such as `https://mcp.example.invalid/mcp` (`.invalid` names never resolve, unlike `example.net`),[^rfc6761] so no token reaches a real host, and send a harmless `tools/call`; it fails (error code unclear). A URL refused on save also counts | None; the run stops | Workbook row: error text, UTC time, configured URL, result Invalid run | Workbook (P5.2); `AgentsInfo` `McpServers`[^defender-agentsinfo] | Not run: the baseline failed | Restore the URL; the baseline must pass before any real test |

## 5.4 Propagation windows as test parameters

A propagation window is the documented time between saving a control and its effect, or between an event and its searchable record. The enforce leg waits the full window before a missing refusal counts as Fail; the evidence leg waits for the store. An empty Activity explorer right after a policy goes live usually means pipeline lag, not policy failure.[^pv-activity-explorer]

**T5.3 Propagation windows.**

| Change or event | Documented window | Status | Source |
|---|---|---|---|
| Registry agent risk catching up with the security portals | (unclear): no window documented | Dynamic agent risk Preview | [^a365-registry] |
| Foundry agent state change, including an Agent 365 **Block** (agents created from 2026-10-23 16:00 UTC) | Up to 10 minutes | No label (Learn, 2026-10-09) | [^foundry-entra-admin] |
| Approved MCP server reaching all Copilot Studio environments | Up to 30 minutes after Entra consent | Requests tab Preview | [^a365-tools-manage] |
| Work IQ MCP policy change, tenant-wide | Up to 24 hours | No label | [^workiq-policy] |
| DLP update reaching Copilot, Copilot Chat and Cowork | Up to four hours | Prompt SIT block Preview | [^pv-dlp-copilot] |
| Sensitivity label and label policy changes | Allow 24 hours; 24 to 48 hours with new group membership | No label | [^pv-labels-create] |
| Intune policy behind a local-agent block | 15 minutes to 8 hours | Frontier preview | [^a365-local-agents] |
| Frontier access setting reapplied | Up to an hour | Frontier preview | [^a365-frontier] |
| Frontier turned on: features and agents reaching users; agents in the store | Three hours; up to three hours | Frontier preview (Learn, 2026-11-16) | [^m365-frontier-start] |
| Purview audit record searchable | Core services: typically 60 to 90 minutes, not guaranteed; others, possibly CO8's agent operations, longer (no figure) | No label | [^pv-audit-search] |
| OpenTelemetry spans queryable in Defender (direct OTel path) | About 5 minutes before the first query (a verification step, not a maximum) | No label | [^a365-otel-troubleshoot] |

No window is documented (unclear) for server or tool blocks in API Management or AI Gateway, BYO server blocks, tool-level settings under **Agents** > **Tools**, the registry **Block** action (except T5.3's Foundry agents), Defender rule changes or Conditional Access for agents. For these, retry at a fixed interval up to a limit set on the test card beforehand (Chapter 25 uses 30 minutes, the book's choice), recording Fail only after it. Entra evaluates Conditional Access when it issues or refreshes a token,[^entra-ca-agents] so after saving a policy, request a new token: an older one proves nothing.

A test feeding a window claim is tagged `measured`: it records planned and completed repetitions (Invalid runs counted apart) and per-trial UTC timestamps for control applied, first refusal, evidence visible and record time, on clocks synced to a named time source. Results are a distribution (n, median, minimum, maximum, 90th percentile), never one value; the book proposes 10 trials per window.

## 5.5 Refusal reasons that prove something and refusal reasons that prove nothing

Classify refusals by logged reason, not status code: only the right layer refusing for the right reason proves a control. Microsoft's guide to an Entra-protected MCP server also asks for negative tests (no token; a valid token without the permission) and warns that its placeholder's success doesn't prove MCP works.[^entra-mcp-server] The last column is the author's analysis.

| Refusal reason | Documented signal | What it proves |
|---|---|---|
| Wrong server URL | No documented code (unclear); the configured endpoint sets the route[^fdy-mcp-gateway] | Nothing; the baseline fails, so Invalid run (AT-5.1) |
| Protocol mismatch or invalid `Origin` | MCP protocol errors (Chapter 25 lists them) | A Fail if logged after the server's caller check passed; otherwise nothing: fix the direct-door copy and repeat |
| Missing token | `401`[^entra-mcp-server] | Nothing: an obtainable credential might still work |
| Wrong audience | `401`[^entra-validate-tokens] | Nothing: a token for the right audience might still work |
| Expired token or secret | `401` in Microsoft's Bedrock sample;[^entra-bedrock-agent] `Unauthorized` from `tools/list` in the BYO page's `a365 develop-mcp evaluate` check[^a365-byo-mcp] | Nothing; if the baseline credential expired, Invalid run |
| Missing role or scope | `403` for a valid token lacking the scope or role[^entra-validate-tokens] | Something only if that permission is the designed control, such as a required app role; an API Management `client-application-ids` allow-list (`validate-azure-ad-token`: No label; Learn, 2026-08-18) fails validation instead, `401` by default[^apim-validate-token] |
| Gateway server block | `403`, `AccessBlockedByGateway`, `x-correlation-id`[^apim-agent365] | The gateway door is shut; nothing about the direct door |
| Gateway tool block | AI Gateway tier, static tool list: `200` with `isError` true and `ToolNotAvailable`[^apim-agent365][^aigw-agent365] | The tool control on the gateway route; this 200 is a refusal, not success |
| Gateway token validation | `401` by default[^apim-validate-token] | Authentication failed at the gateway; not the Agent 365 block |
| Conditional Access block | No token issued (5.4)[^entra-ca-agents] | Not that no call ran: Foundry MCP tools accept key-based credentials,[^fdy-mcp-gateway] which Conditional Access doesn't cover, nor on-behalf-of requests under an agent-identity policy;[^entra-ca-agents] test both routes |

## 5.6 Synthetic test data

Every test uses benign, clearly marked data in one dedicated test tenant: a lab-only custom SIT (No label; Learn, 2026-06-22) matching `LABMARKER-` plus six digits; a test sensitivity label published only to test users; test sites; and a team-owned external mail domain (shown as `example.net`) mailing the tenant's accepted domain (`example.com`). Copilot-location DLP accepts custom SITs in its prompt control, and mail from that domain exercises its block on processing external email (Preview; Learn, 2026-12-09), which compares sender domains with the tenant's accepted domains.[^pv-dlp-copilot]

### P5.1 Create the lab marker SIT and test label

| Field | Value |
|---|---|
| Owner role (least privilege) | Information Protection Admins, which can create labels[^pv-labels-start] and reach the **Classifiers** page; which role group can create a SIT is (unclear), as their permissions differ.[^pv-classifiers] |
| Day label | Day 0 |
| Prerequisites | Test tenant; a group of test users; P5.2 |
| Status of features used | Custom SITs (No label; Learn, 2026-06-22); sensitivity labels (No label; Learn, 2026-10-07); the new **Classifiers** experience (Preview; Learn, 2026-09-29), alongside the old one, so screens may differ[^pv-classifiers] |
| Steps | 1. In the Purview portal, open **Information Protection** > **Classifiers** > **Sensitive info types**, select **Create sensitive info type**, and name it.[^pv-sit-create] 2. Select **Create pattern**, pick a default confidence level, set the **Primary element** to **Regular expression**, fill in **Character proximity**, then **Create**, **Next**, a recommended confidence level and **Save**.[^pv-sit-create] The book proposes `(?<![A-Za-z0-9])(LABMARKER-[0-9]{6})(?![0-9])`: one capturing group, no `^` or `$` anchors (Microsoft's rules),[^pv-sit-create] and the author's fixed-length lookarounds against longer or prefixed strings; if validation flags `Lookaround assertions`,[^pv-sit-powershell] use `(?:[\s,;])(LABMARKER-[0-9]{6})(?:[\s,;])`, Microsoft's delimiter form,[^pv-sit-create] with space-delimited markers. Seed `LABMARKER-1234567` as a negative control. 3. Seed test sites only after the SIT exists, or request a recrawl: existing content is classified only when recrawled.[^pv-sit-create] 4. Open **Solutions** > **Information Protection** > **Sensitivity labels**, select **+ Create a label**, choose scopes on the **Define the scope for this label** page, and follow the prompts.[^pv-labels-create] 5. Under **Solutions** > **Information Protection** > **Publishing policies**, select **Publish label**, scope the policy to the test group and finish **Create policy** to publish it; an unpublished label can't be used.[^pv-labels-create] 6. Record names and IDs as placeholders in the workbook |
| Rollback | Remove the label from its policy before deleting it, as Purview won't delete a label a policy holds.[^pv-labels-create] SIT deletion steps aren't on the cited page (unclear) |
| Evidence produced | Names and IDs in the workbook; the new SIT listed on the **Sensitive info types** tab[^pv-sit-create] |
| Acceptance test | CO5 tests in later chapters (planned), after the T5.3 windows |
| Verified on | 2026-12-03 |
| Lab status | Not yet run |

## 5.7 The evidence record

Each run leaves one evidence record with the author's fields (P5.2). Screenshots show GA screens only; Preview and Frontier screens are recorded as UI paths.

The record captures identifiers named on Microsoft's pages: the gateway's `x-correlation-id` and denial code;[^apim-agent365] the API Management `requests` row per MCP request;[^apim-monitor-mcp] the Agent 365 `appId` and the `traceId` a run's spans share;[^a365-otel-concepts] `AgentsInfo` `EntraAgentId` and `ObservabilityId`;[^defender-agentsinfo] and Purview's Agent 365 operations such as `AIExecuteTool`.[^pv-audit-activities] `gen_ai.conversation.id` holds the MCP session ID in API Management but is the run's primary join key in Agent 365,[^apim-monitor-mcp][^a365-otel-concepts] so never join the two on it; join on the time window and the agent's IDs, and record how.

Treat the archive as sensitive. Tool payloads may carry prompts, customer data or secrets (API Management doesn't log them by default),[^apim-monitor-mcp] and activity synced to Azure Monitor (Preview; Learn, 2026-11-17) names users by ID and email address when an agent reports the user.[^a365-activity-sync] Replace tenant IDs, object IDs, user principal names and IP addresses with placeholders, keep the substitution map private, hash the archive and export within each store's window.

**T5.2 Evidence stores by retention and reader role.**

| Store | Retention as documented | Depends on | Reader role |
|---|---|---|---|
| Agent 365 observability store | 30 days, then deleted[^a365-data-residency] | An assigned E7 or Agent 365 license (5.3)[^a365-otel-concepts] | (unclear); author's inference: roles that can "View insights and organization data";[^a365-roles] test with an account holding only such a role |
| `AgentsInfo` | 30 days, outside Defender's 90-day included retention; extended retention from 180 days, at extra cost, without backfill[^xdr-isoc-retention] | Streaming, for extended retention | Global Administrator, Security Administrator, Security Reader or Global Reader[^xdr-ah-overview] |
| `CloudAppEvents` | 30 days by default;[^xdr-ah-overview] up to 90 days from 2026-11-15[^xdr-isoc-retention] | Defender Suite, Microsoft 365 E5 or E7 with 90-day retention enabled;[^xdr-isoc-retention][^xdr-ah-overview] **Microsoft 365 activities** connector option[^xdr-cloudappevents] | Same roles |
| `BehaviorInfo` (not GCC)[^defender-behaviorinfo] | 90 days only for supported, enabled sources[^xdr-isoc-retention] | Source, eligibility | Same roles |
| Entra sign-in and audit logs | Free: seven days; P1 and P2: 30 days[^entra-log-retention] | License; longer via Azure Monitor routing to a storage account or, for audit logs only, Purview Audit (Premium) with an eligible E5 or Purview license; upgrading doesn't restore expired data[^entra-log-retention] | Reports Reader[^entra-roles] |
| Purview audit (No label; Learn, 2026-05-18) | Standard 180 days; Premium one year for Entra, Exchange, OneDrive and SharePoint, else 180 days unless a policy extends it, and 10 years with an add-on; non-user entities a fixed year (Premium; Standard unclear)[^pv-audit-overview] | Tier, policies, add-on | `Audit Logs` or `View-Only Audit Logs` as an unrestricted admin; restricted admins see only user-generated records[^pv-audit-search] |
| API Management (Application Insights `requests`, with a linked resource);[^apim-monitor-mcp] AI Gateway (its configured observability destination; table unclear);[^fdy-mcp-gateway] Foundry traces | Set by Application Insights and Log Analytics;[^fdy-trace-data] workspace default (No label; Learn, 2026-09-02) 30 days, 90 for Application Insights tables, extendable to two years (12 in total)[^az-monitor-retention] | Configuration | Foundry traces: Log Analytics Reader, Monitoring Reader or Reader, plus Privileged Monitoring Data Reader for protected tables[^fdy-trace-data] |
| Microsoft Sentinel (No label; Learn, 2026-07-02) | Up to 90 days free in Sentinel-enabled workspaces, extendable to two years (12 in total); the page gives both 30 and 90 days as the default, so record the setting[^sentinel-tiers] | Tier, retention settings | At least Microsoft Sentinel Reader to hunt across Sentinel and Defender[^xdr-ah-sentinel] |

For the 90-day retention, an older page (2026-10-15) names only Microsoft 365 E5;[^xdr-ah-sentinel] T5.2 follows the 2026-11-24 page.[^xdr-isoc-retention]

### P5.2 Create the evidence workbook

| Field | Value |
|---|---|
| Owner role (least privilege) | The test lead; no Microsoft admin role is needed |
| Day label | Day 0 |
| Prerequisites | Storage outside the test tenant |
| Status of features used | None; the workbook is the book's tool |
| Steps | 1. Add one row per run: test ID [correlation test], run date, lab status, license-health check (license assigned, days left, each store live), object IDs as placeholders, correlation IDs, UTC timestamps (5.4), query text, store and retention (T5.2), build versions (CLI, SDK, Defender, Global Secure Access client, Intune), result, archive location and hash. 2. Add Repetitions and per-trial Timestamps for `measured` tests. 3. Set export reminders inside the shortest retention among each test's stores |
| Rollback | None; the workbook is kept |
| Evidence produced | The workbook itself |
| Acceptance test | AT-5.1 |
| Verified on | 2026-12-03 |
| Lab status | Not yet run |

## 5.8 Negative results: how Gap recorded feeds Appendix J

Each Gap recorded result (5.3) is a finding, not a sign-off, and becomes an Appendix J (planned) gap-register row: consequence, compensating control, the test that shows it, Preview flag, and dates found and closed. Before publishing, the author sorts findings into documented limitations, customer-side design gaps (the deployment leaves another route open) and undocumented bypasses, reported privately to the Microsoft Security Response Center and held back until the case closes.

Documented limits a bypass leg will likely meet (Appendix J candidates until tested):

- **Direct door.** Deleting a BYO registration only removes the server from the registry and the Tooling Gateway path; the remote service, credentials and direct endpoint remain.[^a365-byo-mcp]
- **Routing.** Foundry doesn't move existing tools behind a gateway (each tool's endpoint is changed by hand) and accepts MCP routes in API Management classic (v1) tiers,[^fdy-mcp-gateway] which the Agent 365 integration doesn't support.[^apim-agent365] Author's inference: a v1-routed tool escapes the Agent 365 block; test it through the v1 route.
- **Tool level.** BYO tool blocking is only planned;[^a365-byo-mcp] servers with dynamic tool lists can't be governed per tool;[^aigw-agent365] API Management v2 tiers lack tool-level control.[^apim-agent365] Defender and Purview tool-call protection needs the AI Gateway tier and a delegated user token, so app-only calls aren't covered.[^a365-tools-gateway]
- **Response.** A blocked agent may keep its connected-service credentials, and blocking a SharePoint agent only changes its availability in Copilot Chat.[^a365-agent-actions] That page (2026-09-23) says the same of Foundry agents, but the later Foundry page (2026-10-09), which the book follows, maps **Block** to Entra **Disable in this tenant**: newer agents (T5.3) stop running within 10 minutes, while older ones bypass that enforcement under a legacy exception.[^a365-agent-actions][^foundry-entra-admin]
- **Identity and endpoint.** A Conditional Access policy assigned through "Users" skips agent user accounts;[^entra-ca-agents] unblocking one Node.js-based local agent unblocks them all.[^a365-local-agents]

## 5.9 The Zero Trust Assessment AI pillar as a before-and-after harness

The Zero Trust Assessment (No label; Learn, 2026-11-11) is a community PowerShell module that Microsoft employees maintain, unsupported and not an official product; it checks Microsoft 365 and Azure settings against recommendations and fixes nothing.[^zta-overview] Its AI pillar checks agent identity settings such as Entra authentication, Conditional Access coverage, owners, sponsors and AI admin role assignments.[^zta-ai-pillar] That page (2026-06-04) labels Conditional Access for Agent ID Preview; the book follows the later, unlabeled Conditional Access page (2026-07-31).[^zta-ai-pillar][^entra-ca-agents]

Run the assessment (its default run covers all seven pillars, AI included)[^zta-overview] before and after the Day 0 identity controls, and compare the AI pillar check by check. Record the module version, services connected and every skipped check or error, since missing access, services or licenses skip checks.[^zta-overview] Store the reports as sensitive evidence; they may expose tenant settings and personal data.[^zta-overview] The authentication check reads 30 days of sign-ins, so an after run can reflect the before state for up to 30 days.[^zta-ai-pillar] The assessment never replaces the four legs. Author's inference: its checks map to CO2, CO3 and CO9, not runtime CO4 to CO6; test by tagging each check with its CO.

## How this chapter was made

This chapter was researched and drafted with AI assistance from Microsoft pages read on 2026-12-03, the author's published article, one community post and one IETF standard. Each product statement was checked against its cited page. The author reviews and approves each chapter before release.

## Sources

[^author-two-door]: The author, "Agent 365 MCP tool policy: an acceptance test from discovery to SecOps" (no last-updated date; published 2026-12-03; accessed 2026-12-03). <https://jatinmadan.com/blog/verifying-mcp-enforcement-with-microsoft-agent-365>
[^reinhard-prove-block]: Jannik Reinhard, "Agent 365 MCP Governance: Prove the Block, Not the Badge" [community] (page dated 2026-10-22; accessed 2026-12-03). <https://jannikreinhard.com/agent-365-apim-mcp-governance/>
[^a365-registry]: Microsoft Learn, "Manage agent registry in Microsoft 365 admin center" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview>
[^a365-sd]: Microsoft Learn, "Microsoft Agent 365" (service description; last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>
[^a365-roles]: Microsoft Learn, "Agent management roles and permissions in Microsoft 365 admin center" (last updated 2026-05-08; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-roles-perms>
[^a365-agent-actions]: Microsoft Learn, "Governance and lifecycle actions for agents available in Microsoft 365 admin center" (last updated 2026-09-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions>
[^a365-agent-details]: Microsoft Learn, "Understand agent details in Microsoft 365 admin center" (last updated 2026-10-20; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-details>
[^a365-agent-requests]: Microsoft Learn, "Manage agent requests in Microsoft 365 admin center" (last updated 2026-09-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-requests>
[^a365-tools-manage]: Microsoft Learn, "Manage plugins, skills, and MCP servers" (last updated 2026-11-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-plugins-skills-mcp-servers>
[^tc-a365-ignite-2026]: Microsoft Tech Community, Microsoft Agent 365 Blog, "What's new in Microsoft Agent 365: Ignite 2026" (published 2026-11-17; last updated 2026-12-02; accessed 2026-12-03). <https://techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753>
[^a365-tools-gateway]: Microsoft Learn, "Manage Tools Gateway" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway>
[^a365-byo-mcp]: Microsoft Learn, "Bring your own (BYO) MCP server" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-byo-mcp-server>
[^a365-local-agents]: Microsoft Learn, "Local agents in Microsoft 365 admin center (Preview)" (last updated 2026-09-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local>
[^a365-data-residency]: Microsoft Learn, "Data handling, data residency, and compliance in Agent 365 observability" (last updated 2026-10-20; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance>
[^a365-activity-sync]: Microsoft Learn, "Agent activity sync to Azure Monitor overview (preview)" (last updated 2026-11-17; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor>
[^a365-otel-concepts]: Microsoft Learn, "Agent 365 observability concepts" (last updated 2026-10-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/observability-concepts>
[^a365-otel-troubleshoot]: Microsoft Learn, "Troubleshoot direct OTel observability" (last updated 2026-10-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-troubleshooting>
[^a365-frontier]: Microsoft Learn, "Preview Microsoft Agent 365 features through the Frontier program" (last updated 2026-11-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/frontier>
[^m365-frontier-start]: Microsoft Learn, "Get started with the Microsoft Frontier Program" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/admin/manage/get-started-frontier>
[^apim-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and Azure API Management (preview)" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/agent-365>
[^aigw-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and AI Gateway" (last updated 2026-09-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/ai-gateway/agent-365>
[^apim-monitor-mcp]: Microsoft Learn, "Monitor MCP server traffic in Azure API Management" (last updated 2026-06-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/monitor-mcp-servers>
[^apim-validate-token]: Microsoft Learn, "Validate Microsoft Entra token" (last updated 2026-08-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/api-management/validate-azure-ad-token-policy>
[^fdy-mcp-gateway]: Microsoft Learn, "Govern MCP tools by using a gateway" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/governance>
[^foundry-entra-admin]: Microsoft Learn, "Manage Microsoft Foundry agent availability as an administrator" (last updated 2026-10-09; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin>
[^fdy-trace-data]: Microsoft Learn, "Tracing and data handling" (last updated 2026-06-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/foundry/observability/concepts/trace-data>
[^workiq-policy]: Microsoft Learn, "Policy governance for Work IQ MCP" (last updated 2026-06-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp>
[^entra-roles]: Microsoft Learn, "Microsoft Entra built-in roles" (last updated 2026-11-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference>
[^entra-agent-logs]: Microsoft Learn, "Microsoft Entra Agent ID logs" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents>
[^entra-ca-agents]: Microsoft Learn, "Conditional Access for agents" (last updated 2026-07-31; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id>
[^entra-log-retention]: Microsoft Learn, "Microsoft Entra data retention" (last updated 2026-01-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention>
[^entra-mcp-server]: Microsoft Learn, "Secure a Model Context Protocol server with Microsoft Entra ID" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/secure-mcp-server-with-entra-id>
[^entra-validate-tokens]: Microsoft Learn, "Secure a web API with Microsoft Entra ID" (last updated 2026-11-05; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/how-to-validate-agent-tokens-downstream-api>
[^entra-bedrock-agent]: Microsoft Learn, "Secure an Amazon Bedrock agent with Microsoft Entra Agent ID" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/entra/agent-id/integrate-aws-bedrock-agent>
[^defender-agentsinfo]: Microsoft Learn, "AgentsInfo" (last updated 2026-06-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-agentsinfo-table>
[^defender-whats-new]: Microsoft Learn, "What's new in Microsoft Defender XDR" (last updated 2026-11-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/whats-new>
[^xdr-cloudappevents]: Microsoft Learn, "CloudAppEvents" (last updated 2025-05-15; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-cloudappevents-table>
[^defender-behaviorinfo]: Microsoft Learn, "BehaviorInfo (Preview)" (last updated 2026-01-12; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table>
[^xdr-isoc-retention]: Microsoft Learn, "Data ingestion, retention, and billing for ISOC in Microsoft Defender" (last updated 2026-11-24; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention>
[^xdr-ah-overview]: Microsoft Learn, "Proactively hunt for threats with advanced hunting in Microsoft Defender" (last updated 2026-11-09; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview>
[^xdr-ah-sentinel]: Microsoft Learn, "Advanced hunting with Microsoft Sentinel data in Microsoft Defender portal" (last updated 2026-10-15; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-microsoft-defender>
[^defender-rtp]: Microsoft Learn, "Protect AI agents in real time using Microsoft Defender" (last updated 2026-07-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection>
[^xdr-agent-detect]: Microsoft Learn, "Detect and investigate threats to AI agents using Microsoft Defender (Preview)" (last updated 2026-08-07; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection>
[^pv-dlp-copilot]: Microsoft Learn, "Learn about using Microsoft Purview Data Loss Prevention to protect interactions with Microsoft 365 Copilot, Copilot Chat, and Cowork" (last updated 2026-12-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about>
[^pv-sit-create]: Microsoft Learn, "Create custom sensitive information types" (last updated 2026-06-22; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/sit-create-a-custom-sensitive-information-type>
[^pv-sit-powershell]: Microsoft Learn, "Create a custom sensitive information type using PowerShell" (last updated 2026-06-26; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/sit-create-a-custom-sensitive-information-type-in-scc-powershell>
[^pv-classifiers]: Microsoft Learn, "Microsoft Purview classifiers overview" (last updated 2026-09-29; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/data-classification-overview>
[^pv-labels-start]: Microsoft Learn, "Get started with sensitivity labels" (last updated 2026-04-16; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/get-started-with-sensitivity-labels>
[^pv-labels-create]: Microsoft Learn, "Create and configure sensitivity labels and their policies" (last updated 2026-10-07; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/create-sensitivity-labels>
[^pv-activity-explorer]: Microsoft Learn, "Get started with activity explorer" (last updated 2026-07-22; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer>
[^pv-audit-overview]: Microsoft Learn, "Learn about auditing solutions in Microsoft Purview" (last updated 2026-05-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/audit-solutions-overview>
[^pv-audit-search]: Microsoft Learn, "Search the audit log" (last updated 2026-06-19; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/audit-search>
[^pv-audit-activities]: Microsoft Learn, "Audit log activities" (last updated 2026-11-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/purview/audit-log-activities>
[^az-monitor-retention]: Microsoft Learn, "Manage data retention in a Log Analytics workspace" (last updated 2026-09-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/azure-monitor/logs/data-retention-configure>
[^sentinel-tiers]: Microsoft Learn, "Manage tables, tiers, and retention in Sentinel" (last updated 2026-07-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention>
[^zta-overview]: Microsoft Learn, "What is the Zero Trust Assessment?" (last updated 2026-11-11; accessed 2026-12-03). <https://learn.microsoft.com/en-us/security/zero-trust/assessment/overview>
[^zta-ai-pillar]: Microsoft Learn, "Configure agent identity security with the Zero Trust Assessment" (last updated 2026-06-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/security/zero-trust/assessment/ai-pillar>
[^rfc6761]: IETF, RFC 6761, "Special-Use Domain Names" (no last-updated date; published February 2013; accessed 2026-12-04). <https://www.rfc-editor.org/rfc/rfc6761.html>
