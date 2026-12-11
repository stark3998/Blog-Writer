---
title: "Appendix M. Microsoft stack integration matrix and connection runbooks"
slug: "integration-matrix"
part: "Appendices"
chapter: "M"
order: 1013
summary: "Twenty-two connections between Agent 365 and the Microsoft stack: direction, wiring, evidence, propagation, and what each one does not give you."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses: ["Microsoft 365 E7 (includes Microsoft Agent 365 and Microsoft Entra Suite)", "Microsoft Agent 365 with at least Microsoft Entra P1 or Microsoft 365 E3", "Microsoft Agent 365 with at least Microsoft Entra ID P2 or Microsoft 365 E5", "Microsoft Entra ID Governance", "Microsoft Entra Internet Access", "Microsoft Defender for Endpoint Plan 2", "Microsoft 365 E3 (view Local Agents)", "SharePoint Advanced Management (full agent access insights)", "Microsoft Azure subscription (Foundry, API Management, Key Vault, Azure Monitor)"]
  roles: ["AI Administrator", "Global Administrator", "Agent ID Administrator", "Agent ID Developer", "Conditional Access Administrator", "Security Administrator", "Identity Governance Administrator", "Global Secure Access Administrator", "Global Secure Access Log Reader", "Power Platform Administrator", "System Administrator (Power Platform environment)", "SharePoint administrator", "Teams Administrator", "Intune Administrator", "Foundry Owner (previously Azure AI Owner)", "Contributor or Owner (Azure subscription or resource group)", "Owner, User Access Administrator or Role Based Access Control Administrator (data collection rule)", "Monitoring Metrics Publisher", "Key Vault Data Access Administrator", "Key Vault Secrets User", "A365 MCP Gateway Policy Operator"]
control_objectives: ["CO2", "CO3", "CO4", "CO6", "CO8", "CO9"]
features:
  - name: "Microsoft Entra Agent ID"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
    accessed: 2026-12-10
  - name: "Agent identity blueprint instance modes"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
    accessed: 2026-12-10
  - name: "Conditional Access for agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
    accessed: 2026-12-10
  - name: "Conditional Access agent user targeting"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities"
    source_date: 2026-07-31
    accessed: 2026-12-10
  - name: "Entra ID Protection risky agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents"
    source_date: 2026-12-09
    accessed: 2026-12-10
  - name: "Global Secure Access AI agent discovery"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery"
    source_date: 2026-11-22
    accessed: 2026-12-10
  - name: "Global Secure Access MCP firewall"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall"
    source_date: 2026-08-06
    accessed: 2026-12-10
  - name: "Global Secure Access generative AI insights"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-generative-ai-insights"
    source_date: 2026-06-04
    accessed: 2026-12-10
  - name: "Global Secure Access for Agents"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-secure-web-ai-gateway-agents"
    source_date: 2025-11-03
    accessed: 2026-12-10
  - name: "Microsoft Entra Dynamic permissions"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-governance/dynamic-permissions-overview"
    source_date: 2026-11-19
    accessed: 2026-12-10
  - name: "Agent identity inactivity lifecycle policy"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy"
    source_date: 2026-10-13
    accessed: 2026-12-10
  - name: "Microsoft Entra Permissions Management"
    status: "Retired"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/permissions-management/overview"
    source_date: 2025-04-01
    accessed: 2026-12-10
  - name: "Microsoft Defender security for AI"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/defender-security-for-ai"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - name: "Defender AI agent real-time protection"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
    accessed: 2026-12-10
  - name: "Defender for Cloud Apps app governance"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-cloud-apps/app-governance-manage-app-governance"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - name: "Defender for Endpoint local AI agent discovery"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
    accessed: 2026-12-10
  - name: "Defender for Endpoint AI agent runtime protection"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-runtime-protection-overview"
    source_date: 2026-11-20
    accessed: 2026-12-10
  - name: "Microsoft Purview for Agent 365"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/ai-agent-365"
    source_date: 2026-05-01
    accessed: 2026-12-10
  - name: "Purview Risky Agents insider risk policy"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/purview/insider-risk-management-monitoring-agents"
    source_date: 2026-08-04
    accessed: 2026-12-10
  - name: "Microsoft Sentinel in the Defender portal"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - name: "Intune local AI agent properties catalog"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/intune/intune-service/configuration/properties-catalog"
    source_date: 2026-07-01
    accessed: 2026-12-10
  - name: "Intune local AI agent baseline for OpenClaw"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings"
    source_date: 2026-05-29
    accessed: 2026-12-10
  - name: "Security Copilot Dynamic Threat Detection Agent"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/dynamic-threat-detection-agent"
    source_date: 2025-12-22
    accessed: 2026-12-10
  - name: "Agent 365 agent registry"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - name: "Agent 365 dynamic agent risk"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - name: "Work IQ MCP policy control"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp"
    source_date: 2026-06-16
    accessed: 2026-12-10
  - name: "Copilot Studio Entra agent identities"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
    accessed: 2026-12-10
  - name: "Power Platform Managed Environments"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-overview"
    source_date: 2026-10-08
    accessed: 2026-12-10
  - name: "Foundry Agent 365 integration"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - name: "Agent 365 Tools gateway connection"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - name: "Azure AI Gateway resource type"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
    accessed: 2026-12-10
  - name: "AIGateway SKU on Microsoft.ApiManagement/service"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
    accessed: 2026-12-10
  - name: "Dataverse storage advisor"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/dataverse-governance-policies"
    source_date: 2026-09-29
    accessed: 2026-12-10
  - name: "Agent activity sync to Azure Monitor"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - name: "Third-party agent observability"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability"
    source_date: 2026-12-07
    accessed: 2026-12-10
  - name: "Windows 365 for Agents"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/windows-365/agents/whats-new"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - name: "Unified agent and app management"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoftteams/uam-tac-mac"
    source_date: 2026-12-03
    accessed: 2026-12-10
  - name: "SharePoint agent access insights"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/sharepoint/insights-on-agent-access"
    source_date: 2026-05-13
    accessed: 2026-12-10
sources:
  - key: "a365-3p-observability"
    title: "Monitor third-party agent activity in Microsoft Agent 365 (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability"
    source_date: 2026-12-07
    accessed: 2026-12-10
  - key: "a365-agent-actions"
    title: "Governance and lifecycle actions for agents available in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions"
    source_date: 2026-09-23
    accessed: 2026-12-10
  - key: "a365-agent-management"
    title: "Agent management in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview"
    source_date: 2026-12-04
    accessed: 2026-12-10
  - key: "a365-capabilities-entra"
    title: "Agent 365 capabilities in Microsoft Entra"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/capabilities-entra"
    source_date: 2026-05-12
    accessed: 2026-12-10
  - key: "a365-data-residency"
    title: "Data handling, data residency, and compliance in Agent 365 observability"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance"
    source_date: 2026-10-20
    accessed: 2026-12-10
  - key: "a365-agent-details"
    title: "Understand agent details in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-details"
    source_date: 2026-10-20
    accessed: 2026-12-10
  - key: "a365-exchange"
    title: "Microsoft Agent 365 and Exchange Online integration"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/exchange-online-integration"
    source_date: 2025-11-11
    accessed: 2026-12-10
  - key: "a365-tools-gateway"
    title: "Manage Tools Gateway"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "a365-ignite"
    title: "Microsoft Agent 365 (Microsoft 365 Copilot Blog, Tech Community)"
    url: "https://techcommunity.microsoft.com/blog/microsoft365copilotblog/microsoft-agent-365/4571753"
    source_date: 2026-12-02
    accessed: 2026-12-10
  - key: "a365-instances"
    title: "Create agentic user instances"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/create-agentic-user-instances"
    source_date: 2026-09-23
    accessed: 2026-12-10
  - key: "a365-local-agents"
    title: "Local agents in Microsoft 365 admin center (Preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local"
    source_date: 2026-09-04
    accessed: 2026-12-10
  - key: "a365-direct-otel"
    title: "Integrate agent observability using direct OTel"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-integration"
    source_date: 2026-12-08
    accessed: 2026-12-10
  - key: "a365-policy-templates"
    title: "Policy templates"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template"
    source_date: 2026-07-08
    accessed: 2026-12-10
  - key: "a365-registry"
    title: "Manage agent registry in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "a365-security-overview"
    title: "Agent 365 security"
    url: "https://learn.microsoft.com/en-us/security/security-for-ai/agent-365-security"
    source_date: 2026-11-10
    accessed: 2026-12-10
  - key: "a365-settings"
    title: "Agent settings in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings"
    source_date: 2026-09-03
    accessed: 2026-12-10
  - key: "a365-spo"
    title: "Microsoft Agent 365 integration with SharePoint Online and OneDrive"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sharepoint-integration"
    source_date: 2025-11-10
    accessed: 2026-12-10
  - key: "a365-activity-sync"
    title: "Agent activity sync to Azure Monitor overview (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "a365-total-agents"
    title: "Understand the total agent count in Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count"
    source_date: 2026-11-18
    accessed: 2026-12-10
  - key: "aigw-migrate"
    title: "Migrate from the AI Gateway tier in API Management"
    url: "https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource"
    source_date: 2026-10-06
    accessed: 2026-12-10
  - key: "apim-agent365"
    title: "Govern tools with Microsoft Agent 365 and Azure API Management (preview)"
    url: "https://learn.microsoft.com/en-us/azure/api-management/agent-365"
    source_date: 2026-09-24
    accessed: 2026-12-10
  - key: "entra-ca-agents"
    title: "Conditional Access for agents"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id"
    source_date: 2026-07-31
    accessed: 2026-12-10
  - key: "entra-ca-autonomous"
    title: "Secure autonomous agents with Conditional Access"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents"
    source_date: 2026-07-31
    accessed: 2026-12-10
  - key: "ca-cae"
    title: "Continuous access evaluation"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-continuous-access-evaluation"
    source_date: 2026-04-08
    accessed: 2026-12-10
  - key: "entra-ca-target"
    title: "Target agent identities in Microsoft Entra Conditional Access policies"
    url: "https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities"
    source_date: 2026-07-31
    accessed: 2026-12-10
  - key: "copilot-store"
    title: "Copilot agent store"
    url: "https://learn.microsoft.com/en-us/copilot/manage/copilot-agent-store"
    source_date: 2026-12-01
    accessed: 2026-12-10
  - key: "cs-agent-id"
    title: "Microsoft Entra Agent IDs for Copilot Studio agents"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
    accessed: 2026-12-10
  - key: "xdr-agent-detect"
    title: "Detect and investigate threats to AI agents using Microsoft Defender (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
    accessed: 2026-12-10
  - key: "def-secai-overview"
    title: "Microsoft Defender security for AI"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/defender-security-for-ai"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "defender-ai-get-started"
    title: "Enable security for AI agents using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
    accessed: 2026-12-10
  - key: "dv-governance"
    title: "Dataverse governance policies"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/dataverse-governance-policies"
    source_date: 2026-09-29
    accessed: 2026-12-10
  - key: "entra-agent-access-packages"
    title: "Access packages for Agent identities"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-access-packages"
    source_date: 2026-05-01
    accessed: 2026-12-10
  - key: "entra-agent-users"
    title: "The agent's user account in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-users"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-assign-apps"
    title: "Assign apps to agent identities"
    url: "https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/assign-agent-identities-to-applications"
    source_date: 2025-11-19
    accessed: 2026-12-10
  - key: "entra-authorization"
    title: "Authorization in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/authorization-agent-id"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "entra-azure-services"
    title: "Call Azure services from your agent using .NET Azure SDK"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/call-api-azure-services"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "entra-create-blueprint"
    title: "Create an agent identity blueprint"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/create-blueprint"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "disable-agents"
    title: "Disable agent identities in your tenant"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "entra-error-codes"
    title: "Microsoft agent identity platform error codes"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/error-codes"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "entra-fleet-provision"
    title: "Provision an agent fleet"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-fleet-provision-agent-identities"
    source_date: 2026-11-05
    accessed: 2026-12-10
  - key: "entra-inherit-concept"
    title: "Inheritable permissions and required resource access in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/concept-inheritable-permissions"
    source_date: 2026-04-30
    accessed: 2026-12-10
  - key: "entra-agent-logs"
    title: "Microsoft Entra Agent ID logs"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-manage-agents"
    title: "Manage agent identities in your organization"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin"
    source_date: 2026-11-06
    accessed: 2026-12-10
  - key: "entra-pm-overview"
    title: "Entra Permissions Management"
    url: "https://learn.microsoft.com/en-us/entra/permissions-management/overview"
    source_date: 2025-04-01
    accessed: 2026-12-10
  - key: "entra-postgresql"
    title: "Access package assignment"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/govern-agent-access-azure-postgresql"
    source_date: 2026-10-28
    accessed: 2026-12-10
  - key: "entra-registry-convergence"
    title: "Agent Registry convergence with Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence"
    source_date: 2026-04-05
    accessed: 2026-12-10
  - key: "entra-log-retention"
    title: "Microsoft Entra data retention"
    url: "https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention"
    source_date: 2026-01-06
    accessed: 2026-12-10
  - key: "entra-agentid-whats-new"
    title: "What's new in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
    accessed: 2026-12-10
  - key: "foundry-a365-integration"
    title: "Microsoft Agent 365 integration with Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "foundry-a365-data"
    title: "Configure Agent 365 data collection for Microsoft Foundry"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "foundry-entra-admin"
    title: "Manage Microsoft Foundry agent availability as an administrator"
    url: "https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin"
    source_date: 2026-10-09
    accessed: 2026-12-10
  - key: "fdy-net-options"
    title: "Networking options for Foundry Agent Service"
    url: "https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/networking-options"
    source_date: 2026-10-28
    accessed: 2026-12-10
  - key: "gsa-agent-discovery"
    title: "AI agent discovery in Global Secure Access (preview)"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery"
    source_date: 2026-11-22
    accessed: 2026-12-10
  - key: "gsa-csa-howto"
    title: "Global Secure Access for Agents"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-secure-web-ai-gateway-agents"
    source_date: 2025-11-03
    accessed: 2026-12-10
  - key: "gsa-genai-insights"
    title: "Generative AI Insights in Global Secure Access (preview)"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/concept-generative-ai-insights"
    source_date: 2026-06-04
    accessed: 2026-12-10
  - key: "gsa-mcp-firewall"
    title: "Configure Global Secure Access MCP firewall to secure MCP traffic (preview)"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall"
    source_date: 2026-08-06
    accessed: 2026-12-10
  - key: "gsa-roles"
    title: "Microsoft Global Secure Access built-in roles"
    url: "https://learn.microsoft.com/en-us/entra/global-secure-access/reference-role-based-permissions"
    source_date: 2026-03-13
    accessed: 2026-12-10
  - key: "idg-agent-overview"
    title: "Governing Agent identities and access"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "idg-dynamic-permissions"
    title: "Microsoft Entra Dynamic permissions overview"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/dynamic-permissions-overview"
    source_date: 2026-11-19
    accessed: 2026-12-10
  - key: "idg-default-inactivity"
    title: "Microsoft Entra Agent ID default inactivity policy (preview)"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy"
    source_date: 2026-10-13
    accessed: 2026-12-10
  - key: "idg-lifecycle-policies"
    title: "Entra Agent ID lifecycle policies"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/agent-lifecycle-policies"
    source_date: 2026-10-06
    accessed: 2026-12-10
  - key: "idg-sponsor-tasks"
    title: "Agent identity sponsor tasks in Lifecycle Workflows"
    url: "https://learn.microsoft.com/en-us/entra/id-governance/agent-sponsor-tasks"
    source_date: 2025-10-25
    accessed: 2026-12-10
  - key: "export-risk-data"
    title: "How To: Export risk data"
    url: "https://learn.microsoft.com/en-us/entra/id-protection/howto-export-risk-data"
    source_date: 2025-09-30
    accessed: 2026-12-10
  - key: "entra-idp-agents"
    title: "Risky agents (preview)"
    url: "https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents"
    source_date: 2026-12-09
    accessed: 2026-12-10
  - key: "intune-in-development"
    title: "In development for Microsoft Intune"
    url: "https://learn.microsoft.com/en-us/intune/whats-new/in-development"
    source_date: 2026-11-30
    accessed: 2026-12-10
  - key: "intune-openclaw"
    title: "Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune"
    url: "https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings"
    source_date: 2026-05-29
    accessed: 2026-12-10
  - key: "intune-properties-catalog"
    title: "Properties catalog"
    url: "https://learn.microsoft.com/en-us/intune/intune-service/configuration/properties-catalog"
    source_date: 2026-07-01
    accessed: 2026-12-10
  - key: "xdr-isoc-retention"
    title: "Data ingestion, retention, and billing for ISOC in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention"
    source_date: 2026-11-24
    accessed: 2026-12-10
  - key: "kv-rbac"
    title: "Key Vault Azure RBAC"
    url: "https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-guide"
    source_date: 2026-06-16
    accessed: 2026-12-10
  - key: "mda-appgov"
    title: "Manage app governance"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/app-governance-manage-app-governance"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "mda-appgov-start"
    title: "Get started with app governance"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/app-governance-get-started"
    source_date: 2026-12-04
    accessed: 2026-12-10
  - key: "mda-mde-integration"
    title: "Integrate Microsoft Defender for Endpoint with Microsoft Defender for Cloud Apps"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/mde-integration"
    source_date: 2026-07-03
    accessed: 2026-12-10
  - key: "mda-o365"
    title: "How Defender for Cloud Apps helps protect your Microsoft 365 environment"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/protect-office-365"
    source_date: 2026-07-03
    accessed: 2026-12-10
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
  - key: "mde-runtime"
    title: "Set up AI agent runtime protection with Microsoft Defender for Endpoint (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection"
    source_date: 2026-11-20
    accessed: 2026-12-10
  - key: "mde-runtime-overview"
    title: "AI agent runtime protection"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-runtime-protection-overview"
    source_date: 2026-11-20
    accessed: 2026-12-10
  - key: "mde-support-matrix"
    title: "Microsoft Defender for Endpoint AI agent support matrix"
    url: "https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix"
    source_date: 2026-11-12
    accessed: 2026-12-10
  - key: "mi-overview"
    title: "What is managed identities for Azure resources?"
    url: "https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview"
    source_date: 2025-08-19
    accessed: 2026-12-10
  - key: "pp-agent-users"
    title: "Agent users in Power Platform"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/agent-users"
    source_date: 2026-11-27
    accessed: 2026-12-10
  - key: "pp-managed-env"
    title: "Managed Environments overview"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-overview"
    source_date: 2026-10-08
    accessed: 2026-12-10
  - key: "pp-tenant-isolation"
    title: "Cross-tenant inbound and outbound restrictions"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/cross-tenant-restrictions"
    source_date: 2025-04-23
    accessed: 2026-12-10
  - key: "purview-a365"
    title: "Use Microsoft Purview to manage data security & compliance for Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/purview/ai-agent-365"
    source_date: 2026-05-01
    accessed: 2026-12-10
  - key: "pv-audit-activities"
    title: "Audit log activities"
    url: "https://learn.microsoft.com/en-us/purview/audit-log-activities"
    source_date: 2026-11-03
    accessed: 2026-12-10
  - key: "pv-audit-overview"
    title: "Learn about auditing solutions in Microsoft Purview"
    url: "https://learn.microsoft.com/en-us/purview/audit-solutions-overview"
    source_date: 2026-05-18
    accessed: 2026-12-10
  - key: "pv-dlp-copilot"
    title: "Learn about using Microsoft Purview Data Loss Prevention to protect interactions with Microsoft 365 Copilot, Copilot Chat, and Cowork"
    url: "https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about"
    source_date: 2026-12-09
    accessed: 2026-12-10
  - key: "pv-dspm"
    title: "Data security posture management for AI"
    url: "https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about"
    source_date: 2026-05-01
    accessed: 2026-12-10
  - key: "pv-irm-agents"
    title: "Monitoring agents in Insider Risk Management"
    url: "https://learn.microsoft.com/en-us/purview/insider-risk-management-monitoring-agents"
    source_date: 2026-08-04
    accessed: 2026-12-10
  - key: "pv-retention-copilot"
    title: "Retention for Copilot"
    url: "https://learn.microsoft.com/en-us/purview/retention-policies-copilot"
    source_date: 2025-09-23
    accessed: 2026-12-10
  - key: "sec-dash-ai"
    title: "Security dashboard for AI"
    url: "https://learn.microsoft.com/en-us/security/security-for-ai/security-dashboard-for-ai"
    source_date: 2026-04-28
    accessed: 2026-12-10
  - key: "seccop-alert-triage"
    title: "Security Alert Triage Agent"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-alert-triage-agent"
    source_date: 2026-11-18
    accessed: 2026-12-10
  - key: "seccop-defender-agents"
    title: "Security Copilot agents in Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-copilot-agents-defender"
    source_date: 2026-11-12
    accessed: 2026-12-10
  - key: "seccop-dtd-agent"
    title: "Dynamic Threat Detection Agent"
    url: "https://learn.microsoft.com/en-us/defender-xdr/dynamic-threat-detection-agent"
    source_date: 2025-12-22
    accessed: 2026-12-10
  - key: "sentinel-connect-xdr"
    title: "Stream data from Microsoft Defender XDR to Microsoft Sentinel in the Azure portal"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/connect-microsoft-365-defender"
    source_date: 2026-07-02
    accessed: 2026-12-10
  - key: "sentinel-lake-overview"
    title: "What is Microsoft Sentinel data lake?"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-overview"
    source_date: 2025-08-11
    accessed: 2026-12-10
  - key: "sentinel-lake-onboarding"
    title: "Onboard to Microsoft Sentinel data lake and Microsoft Sentinel graph"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-onboarding"
    source_date: 2026-07-01
    accessed: 2026-12-10
  - key: "sentinel-tiers"
    title: "Manage tables, tiers, and retention in Sentinel"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention"
    source_date: 2026-07-02
    accessed: 2026-12-10
  - key: "sentinel-whats-new"
    title: "What's new in Microsoft Sentinel"
    url: "https://learn.microsoft.com/en-us/azure/sentinel/whats-new"
    source_date: 2026-11-16
    accessed: 2026-12-10
  - key: "spo-agent-insights"
    title: "Insights on agent access"
    url: "https://learn.microsoft.com/en-us/sharepoint/insights-on-agent-access"
    source_date: 2026-05-13
    accessed: 2026-12-10
  - key: "teams-uam"
    title: "Unified agent and app management"
    url: "https://learn.microsoft.com/en-us/microsoftteams/uam-tac-mac"
    source_date: 2026-12-03
    accessed: 2026-12-10
  - key: "w365-identity"
    title: "Windows 365 agent identity and security"
    url: "https://learn.microsoft.com/en-us/windows-365/agents/identity-security"
    source_date: 2026-05-01
    accessed: 2026-12-10
  - key: "w365-intune"
    title: "Device management for Cloud PCs for Agents"
    url: "https://learn.microsoft.com/en-us/windows-365/agents/device-management-cloud-pcs-agents"
    source_date: 2026-07-23
    accessed: 2026-12-10
  - key: "w365-lifecycle"
    title: "Agent session lifecycle"
    url: "https://learn.microsoft.com/en-us/windows-365/agents/agent-session-lifecycle"
    source_date: 2026-05-01
    accessed: 2026-12-10
  - key: "w365a-whatsnew"
    title: "What's new in Windows 365 for Agents"
    url: "https://learn.microsoft.com/en-us/windows-365/agents/whats-new"
    source_date: 2026-11-17
    accessed: 2026-12-10
  - key: "workiq-enable"
    title: "Enable your tenant for Work IQ"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/enable-work-iq"
    source_date: 2026-06-16
    accessed: 2026-12-10
  - key: "workiq-mcp"
    title: "Work IQ MCP overview"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/overview"
    source_date: 2026-11-10
    accessed: 2026-12-10
  - key: "workiq-policy"
    title: "Policy governance for Work IQ MCP"
    url: "https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp"
    source_date: 2026-06-16
    accessed: 2026-12-10
  - key: "def-posture"
    title: "Understand AI agent risk in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment"
    source_date: 2026-12-10
    accessed: 2026-12-10
  - key: "defender-rtp"
    title: "Protect AI agents in real time using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
    accessed: 2026-12-10
---
Agent 365 is not one product with one switch. It is a thin control plane with long arms into Microsoft Entra, Defender, Purview, Intune, Sentinel, the Power Platform, Microsoft Foundry, Azure and the Microsoft 365 workloads. This appendix maps those arms: twenty-two connection records, a dependency order, an evidence table, and in every record the part that matters most — what the connection does **not** give you.

**Evidence status.** Nothing in this appendix has been run, tested, observed or measured. Every behavioral statement is one of three things, and the text says which: **documented by Microsoft**, with the page and the date it carried on 2026-12-10; **community-reported**, marked `[community]` and used only as a lead; or **this guide's proposed design**, said plainly. The acceptance tests are procedures for a reader to run in their own tenant, and each carries *Lab status: Not yet run.* Where a step order is not stated by Microsoft, the text calls it the order this guide recommends and says why. Microsoft revised five of the cited pages in the week before this pass and two on the day of it, so re-check anything you are about to build on.

## What this appendix is, and is not

It is a reference, not a tutorial. Where a connection needs steps, the record names the chapter that holds them; it does not restate [Appendix B](/guides/agent-365/status) or the [deadline register](/guides/agent-365/deadline-register) beyond the dates that decide an order. Each record gives **Direction**, **Wiring and path** (service principal by name, role, scope, connector or profile, portal path), **Status** with its page date, **Propagation**, a **Deadline** where one is dated, the **Procedure** chapter, and **Does not give you**; where a record splits into lettered parts or two routes, those fields sit inside each part. Service principals are named, never numbered: where a page prints an application ID as a GUID, copy it from that page. **T-M.1** holds what must exist first, **T-M.2** the evidence each service produces, and no record repeats them.

**One rule governs every test here.** Two controls are documented to fail by returning nothing: a Sentinel query against a table that does not ingest parses, runs and returns no rows with no error, and a Security Copilot Exposure Report missing its Defender roles returns zero findings rather than an error. **An empty result is never a pass.** Prove the pipe carries data before reading silence as safety.

## Prerequisites

Before any record applies: a tenant on Microsoft 365 E7 or Microsoft Agent 365, with the Agent 365 terms accepted and users or groups selected; **AI Administrator** or **Global Administrator** activated through PIM; an Azure subscription and resource group; and Purview unified audit logging on. Without the license, agent risk never appears in the registry.

**The two admin roles do not substitute for each other, and neither is enough.** **AI Administrator** is rejected for the gateway connection (M.19) and is not among the roles the agent activity sync names (M.20). It also cannot author Conditional Access,[^a365-agent-actions] which the policy-template page repeats, adding custom security attributes[^a365-policy-templates] — the role that governs agents cannot author the controls that stop them. On access packages the two pages disagree, and both go in print: `a365-actions` (2026-09-23) puts Microsoft Entra access package policies out of that role's reach,[^a365-agent-actions] while the policy-template page (2026-07-08) says the AI admin can create and apply access packages.[^a365-policy-templates] Unresolved; plan on the stricter reading.

**Azure RBAC is a separate grant.** An Entra Global Administrator holds no Azure permissions by default. M.6, M.18 and M.20 need **Contributor** or **Owner** on the subscription or resource group; the sync also needs **Owner**, **User Access Administrator** or **Role Based Access Control Administrator** on the data collection rule tied to the Application Insights resource.[^a365-activity-sync] Granting a Key Vault data-plane role needs the right to write role assignments, carried by **Key Vault Data Access Administrator**, **User Access Administrator** or **Owner**.[^kv-rbac]

## Order of operations

**T-M.1 is this guide's recommended order, not a Microsoft-published sequence.** Microsoft documents each connection separately and states no order across them. The order below is assembled from the prerequisites each page states; a step sits where it does because of the dependency in its row. Step *n* waits on every step in **Needs first**. **One-way** marks what cannot be undone, or not cheaply.

```mermaid
flowchart TD
  Z[1 License] --> A0[1a Inventory Foundry resources, opt out per resource]
  A0 --> A[2-3 Accept terms, PIM roles]
  A --> B[4 Azure subscription and resource group]
  A --> C[5-7 Entra blueprints, agent identities, agent users]
  B --> D[8 Foundry resource: network model fixed at creation]
  B --> E[9 App Insights: Enable OTLP at creation]
  B --> F[10-11 Power Platform environment, Managed Environments]
  F --> C
  C --> G[12-14 Conditional Access, ID Protection, access packages]
  F --> H[15-16 Copilot Studio billing, Work IQ principal]
  E --> I[17-18 Metrics Publisher, agent activity sync]
  B --> J[19-21 AI Gateway resource, static tool list, gateway connect]
  A --> K[22-25 Defender connector, Purview, Intune, Sentinel]
  D --> L[26 Re-read the logging flag, enforce by Azure Policy]
  G --> M[27-29 Cloud PC pool, agentic user instances, SharePoint]
  B --> M
  M --> P[30-32 Unified app management, policy template, third-party tracing]
  A --> P
  I --> N[33 Register agents, confirm registry sync]
  J --> N
  L --> N
  M --> N
  K --> N
  P --> N
  N --> O[34 Acceptance tests, each with its negative leg]
```

*Diagram D-M.1. The dependency graph behind T-M.1. Grouped steps are drawn as one node; where the two differ, the table governs.*

| # | Step | Needs first | One-way? |
|---|---|---|---|
| 1 | Acquire E7, the Copilot add-on, or Agent 365 | — | No |
| 1a | **Inventory `Microsoft.CognitiveServices/accounts`; opt out per Foundry resource** | 1 | **YES — the window shuts at step 2** |
| 2 | **Accept Agent 365 terms**; select users or groups | 1, 1a | **YES — no documented rollback** |
| 3 | Assign **AI Administrator** or **Global Administrator**, under PIM | 1 | No |
| 4 | Create the Azure subscription and resource group | 1 | No |
| 5 | Create Entra agent blueprints and blueprint principals | 3 | No |
| 6 | Create agent identities; put credentials on the blueprint only | 5 | No |
| 7 | **Blocked (2026-11-27):** creating Entra Agent Application Users from agent identities is not available yet,[^pp-agent-users] so Dataverse security roles cannot be assigned this way | 6, 11 | No |
| 8 | **Decide the Foundry network model, then create the resource** | 4 | **YES — permanent** |
| 9 | **Create Application Insights with Enable OTLP support** | 4 | **YES — recreate only** |
| 10 | Create the Power Platform environment and Dataverse database | 4 | No |
| 11 | **Enable Managed Environments** on every unmanaged developer environment, and wherever a retention policy must run | 10 | No, but **dated 2026-12-15** |
| 12 | Author Conditional Access for agent identities and agent users | 3, 6 | No |
| 13 | Turn on ID Protection risky agents; export the risk categories | 12 | No |
| 14 | Build access packages scoped to agent identities | 3, 6 | No |
| 15 | Configure the Copilot Studio usage-based billing plan | 4, 10 | No |
| 16 | Run Work IQ enablement once to create its service principal | 15 | No |
| 17 | Assign **Monitoring Metrics Publisher** to **Agent365Observability** | 9 | No |
| 18 | Create the agent activity sync; **Test connection** | 3, 9, 17 | No |
| 19 | New deployments: create a `Microsoft.ApiManagement/aigateways` resource.[^aigw-migrate] v1 tiers are unsupported, v2 tiers carry no tool-level control[^apim-agent365] | 4 | No |
| 20 | **Only where `Microsoft.ApiManagement/service` with the `AIGateway` SKU exists:** build the new gateway beside it and cut over — not an upgrade[^aigw-migrate] | 19 | **YES — removal 2027-01-15** |
| 21 | Set a **static list of allowed tools**, then connect the gateway | 19 | Consent is tenant-wide; revocation unstated |
| 22 | Enable Defender **Security for AI**; fix the Microsoft 365 app connector | 1 | No |
| 23 | Turn on Purview audit, DLP and label rights for agent instances | 1 | No |
| 24 | Opt in to the Frontier preview experience;[^a365-local-agents] deploy the Intune properties catalog, then the local-agent baseline | 3 | No |
| 25 | Connect Defender XDR to Sentinel; onboard the data lake | 22 | **Offboarding needs support** |
| 26 | Re-read `a365LoggingEnabled` per Foundry resource after enablement; enforce by Azure Policy | 1a, 2, 8 | No |
| 27 | Create the Cloud PC agent pool; filter on `CPCA-`; **Preview new device view** | 3, 4 | No |
| 28 | Create agentic user instances: owner named, free license confirmed | 1, 3 | No |
| 29 | Apply SharePoint controls; enable agent access data collection | 28 | No, but **expires** |
| 30 | Move to unified app management | 28 | **Treat as one-way** |
| 31 | Apply the policy template — a one-time bulk operation | 3, 29 | No |
| 32 | Turn on tracing on each connected third-party platform | 2 | No |
| 33 | Register the first agents; confirm registry sync | 8, 10, 26 | No |
| 34 | Run the acceptance tests, each with its negative leg | 33 | No |

**Five steps that must happen first and that most projects do last.** The Foundry opt-out (1a) has a closing window: enablement turns the logging flag on across the Azure tenant and no un-accept path is documented ([Ch 12](/guides/agent-365/tenant-enablement-billing)). The Foundry network model (8) is set at resource creation, usually by a developer, and can never be changed. **Enable OTLP support** (9) is a creation-time checkbox whose only remedy is a new resource. The agent activity sync (18) must exist before the first agent runs, because Agent 365 keeps thirty days. And Managed Environments (11) must be on for every unmanaged **developer** environment before **December 15, 2026**, or the environment is not kept;[^pp-managed-env] the [deadline register](/guides/agent-365/deadline-register) carries what suspension takes. The disabled-retention-policy rule is a separate, undated Dataverse constraint (M.17).

**Two dependencies that are not where they look.** Work IQ seems to hang off Copilot; it hangs off the Power Platform billing chain, steps 10 and 15. The gateway connection seems to depend on the agents; it depends on the static tool list reaching the MCP server first, or tool-level control never arrives.

## Evidence by service

**T-M.2**, one question per row: if this connection works, what record exists, where, for how long, and who can read it. **Not stated** means Microsoft publishes no figure — a finding, not an omission.

| Service | Record type | Store | Retention | Needed to read it |
|---|---|---|---|---|
| M.1 Agent ID | Identity objects; four sign-in log types[^entra-agent-logs] | Microsoft Entra | Per Entra tier | Entra reporting role |
| M.2 Conditional Access | Policy result on the sign-in | Entra sign-in logs | Per Entra tier | Entra reporting role |
| M.3 ID Protection | Risk level and risk events | `AADRiskyAgents`, `AADAgentRiskEvents` | **Not stated for agents** | E7, or Agent 365 with P2 or E5 |
| M.4 Global Secure Access | Discovered agents; MCP rule hits | `NetworkAccessGenerativeAIInsights` | Per the workspace | Global Secure Access Log Reader |
| M.5 ID Governance | Package assignments; inactivity actions | Entra audit log | Per Entra tier | Identity Governance Administrator |
| M.6 Key Vault | Data-plane access on the agent's object ID | Azure Monitor on the vault | Your workspace setting | Azure RBAC on the vault |
| M.7 Permissions Management | **None. Retired.** | — | — | — |
| M.8 Defender XDR | Six hunting tables, `AgentsInfo` among them | Defender advanced hunting | **30 days**; extended retention **never backfills** | Agent 365 or E7; Defender URBAC |
| M.9 Defender for Cloud Apps | App governance alerts; Cloud Discovery rows | Defender portal | Per the portal setting | `Cloud App Security Admin` cannot read app governance |
| M.10 Defender for Endpoint | Local agent inventory; prompt-injection alerts | **Assets** > **AI agents** | 30 days | MDE Plan 2; risk needs E7 or Agent 365 |
| M.11 Purview | All four interaction types; DLP and label events | Unified audit log; **AI activities** | 180 days Standard; **one year fixed** for non-user entities | Purview audit access |
| M.12 Sentinel | Whatever the Defender connector streams | Workspace, analytics tier, data lake | 30 days default; two years; twelve years | Azure RBAC; unified RBAC settled first |
| M.13 Intune | Agent as a device property | Device Inventory | **28 days after deletion** | Intune role. No identity to join on |
| M.14 Security Copilot | All decisions, reasoning and actions | Purview audit logs | Per Purview audit | Feedback is deleted on removal |
| M.15 Admin center | Registry row, 30+ fields; delete and restore events | Agents workload; unified audit log | Live inventory; **active users last 30 days**; restore 30 days | E7 or Agent 365 to see risk |
| M.16 Copilot and Work IQ | Agents usage report. **No denial log exists** | Admin center reports | Not stated | Copilot license; report reader |
| M.17 Copilot Studio, Dataverse | Entra audit; retention runs | Entra; capacity reports | Per the policy — **needs a Managed Environment** | System Administrator in the environment |
| M.18 Foundry | Registry row; agent activity traces | Agent 365 control plane | **30 days, then deleted automatically** | License **and** consent **and** `a365LoggingEnabled` |
| M.19 API Management | MCP servers and tools; gateway logs. **Who pressed Block is not recorded** | **Agents** > **Tools**; your own sink | Live; your Azure setting | Global Administrator to connect |
| M.20 Azure Monitor | `OTelSpans`, `OTelEvents`, `OTelResources` | **Your** workspace | **Your** retention, billed to you | Azure RBAC. Third-party reads **may incur source charges** |
| M.21 Windows 365 | `CPCA-` device records; in-session state; screenshots | Intune; the Cloud PC; conversation history | Per Intune; **none — reset on release**; **user-deletable** | **Preview new device view**, or records look empty |
| M.22 Teams, SharePoint | Availability state; agent access insights | Admin centers; unified audit logs | Live; **28 days**, collection **pauses after 3 months** | SharePoint administrator. **Exchange: nothing published** |

**Four evidence facts that change a plan.** SharePoint insights expire twice over — rolled off at 28 days, collection stopped after three months, no alert either time. The containment service produces the least durable evidence: the control that makes a Cloud PC safe destroys its disk. One stream is under the subject's control. And reading your own third-party evidence can cost money that is not Microsoft's.

## The connection records

### M.1 Microsoft Entra ID: Agent ID

*Identity anchor plane. L3; L5a token at issuance.*

**Direction.** Bidirectional, the halves pointing opposite ways. Entra keeps the identity foundation through Agent ID while Agent 365 becomes the unified registry and control plane;[^entra-registry-convergence] in return, an agent Agent 365 discovers can be given an Entra identity.[^a365-capabilities-entra]
**Wiring and path.** **Entra ID** > **Agents** > **Agent blueprints**.[^disable-agents] Blueprint, blueprint principal, agent identity, then optionally the agent's user account, which has no password.[^entra-agent-users] Object ID and client ID are the same value.[^entra-fleet-provision] Credentials belong on the blueprint; elsewhere they return `AgentIdentity_CredentialsNotSupported`.[^entra-error-codes]
**Status.** GA (2026-12-06).[^entra-agentid-whats-new] Blueprint instance modes, Client ID Metadata Document support, local agent authentication and the creation wizard: Preview, same page.
**Propagation.** Not stated, for creation or role assignment. **Procedure.** [Ch 18](/guides/agent-365/entra-agent-id-design), [Ch 10](/guides/agent-365/admin-roles-privileged-access). **Test:** AT-M.1.

**Does not give you.**

- An inventory. Entra lists agents holding an Agent ID; the ones that matter most hold none (CM B11, B12).
- Visible permissions. Inherited permissions are not visible in the admin center or through Microsoft Graph, only in the token contents at runtime,[^entra-inherit-concept] so a review run on a portal export reviews the wrong object (CM B26).
- Downstream provisioning: outbound SCIM does not provision service principals and agent identities assigned to app roles directly or through groups,[^entra-assign-apps] so a group-plus-SCIM design reaches nothing (gap M-G2).

### M.2 Microsoft Entra Conditional Access

*Control plane for authoring, enforcement plane for the decision. L4; L5a token.*

**Direction.** One way. Conditional Access enforces on agent identities and agents' user accounts when Entra issues or refreshes a token. Agent 365 reads the policy list only so a template can select one.[^a365-policy-templates]
**Wiring and path.** **Entra ID** > **Conditional Access** > **Policies** > **New policy** > **Assignments** > **Users, agents (Preview) or workload identities** > **Agents**. The target resource must have an enterprise application (service principal) in the tenant, and a blueprint target covers every agent identity derived from it, including future ones.[^entra-ca-target]
**Status.** No availability label (2026-07-31); agent user targeting, Agent risk and Agent execution environments are Preview.[^entra-ca-target] **Two licensing floors:** E7 or Agent 365 with at least Microsoft Entra P1 or Microsoft 365 E3[^entra-ca-agents] buys the policies; P2 or Microsoft 365 E5 for agent risk-based Conditional Access[^entra-ca-autonomous] buys the only condition they have.
**Propagation.** None stated for agents. Entra decides at token issue and refresh, so a token already in an agent's hands outlives the policy: one hour by default, and a continuous access evaluation session runs long-lived, up to 28 hours.[^ca-cae] **Author's inference, matching [Ch 21](/guides/agent-365/conditional-access-kill-switches): plan a 28-hour worst case.** Test by requesting a new token after the save; an older one proves nothing (CM Q1, open). **Procedure.** Ch 21. **Test:** AT-M.2.

**Does not give you.**

- **Coverage of anything that does not use an Entra token.** Conditional Access only protects resources secured by Microsoft Entra ID,[^entra-ca-agents] and an agent reaching a resource with an API key bypasses that authentication and token issuance pipeline entirely.[^entra-ca-agents] The gate is on one door; the agent may have several (CM B7).
- Coverage from the policies already in the tenant: policies targeting all users don't include agent's user accounts,[^entra-ca-target] so the existing estate misses agents in silence (CM B6).
- **Reach into the agent's own user account.** Microsoft lists as unsupported both a policy targeting agent identities applying to the agent's user account and scoping such a policy by that account's group membership.[^entra-ca-agents] **Stopping an agent takes two policies**, one for the identity, one for the Agent User; an identity-scoped block alone leaves the account working.
- A choice of control: Block access is the only option for agent identities, because there's no interactive remediation possible,[^entra-ca-target] Agent risk is the only condition, and a cloud agent has no device, so a compliance requirement blocks it with no way out.

### M.3 Microsoft Entra ID Protection [Preview]

*Signal plane. L6, L7; feeds L5a through the Agent risk condition.*

**Direction.** One way, twice. ID Protection reads signals and writes a risk level; Conditional Access reads that level. ID Protection enforces nothing.
**Wiring and path.** No connector: licensing, a role, and a policy that reads the level. **ID Protection** > **Risky agents**; the Defender view is **Microsoft Defender** > **Assets** > **AI Agents**. Export through diagnostic-settings categories `RiskyAgents` and `AgentRiskEvents`; Security Administrator is the least privileged role for configuring tenant diagnostic settings.[^export-risk-data]
**Status.** **Preview**, in the page title on 2026-12-09 where Wave 0 found no label. Needs E7, or Agent 365 with at least Microsoft Entra ID P2 or Microsoft 365 E5; Dynamic agent risk requires Microsoft 365 E7.[^entra-idp-agents] It names eight detections against six offline risk types[^entra-manage-agents] dated 2026-11-06; this guide follows the later page and prints both (CM Q33).
**Propagation.** Configuration and access changes are picked up a few times a day,[^entra-idp-agents] returning activity raises the level within minutes, and exported data takes around 15 minutes.[^export-risk-data] **Procedure.** [Ch 21](/guides/agent-365/conditional-access-kill-switches). **Test:** AT-M.3.

**Does not give you.**

- Coverage of every agent type. On-behalf-of and non-Windows local agents get exposure and blast radius only, and cloud agents running outside of the Microsoft cloud[^entra-idp-agents] are unsupported, so a risk-based block has nothing to fire on.
- Escalation on posture alone: high overall risk requires medium or high runtime risk, or an administrator's confirmation of compromise,[^entra-idp-agents] so a quiet but over-permissioned agent stays at medium.
- A published retention figure. The Entra reports data-retention page gives rows for risky users and risky sign-ins and never mentions agents,[^entra-log-retention] so an evidence plan cannot say how long agent risk state survives unless exported (gap M-G4).

### M.4 Microsoft Entra Global Secure Access

*Signal plane for discovery and insights (L1, L6); MCP-firewall enforcement (L5c, overlapping L5d).*

Four connections share one product name: discovery is a sensor, the MCP firewall enforcement, generative AI insights a log, and the Copilot Studio gateway a different admin center with its own profile model.

**M.4a AI agent discovery.** One-way read. Needs Global Secure Access client version 2.34.222.0 or later,[^gsa-agent-discovery] the Internet Access forwarding profile and TLS inspection; **Global Secure Access** > **Agents** > **Discovered agents**; Preview. **Does not give you:** analysis of traffic it never acquires,[^gsa-agent-discovery] so a device with no client reads as clean rather than unseen; local agent type discovery beyond Windows; or enforcement without the Agent 365 entitlement that network controls for agents require[^gsa-agent-discovery] — an unentitled tenant stays an observer.

**M.4b MCP firewall.** One-way enforcement on egress to remote MCP servers, through a security profile bound to a Conditional Access session control — two roles, because a Global Secure Access administrator cannot manage Conditional Access policies.[^gsa-roles] **Global Secure Access** > **Secure** > **MCP policies (Preview)**. Three prerequisites underneath are easy to miss: the Internet Access forwarding profile, a TLS inspection policy that decrypts MCP traffic, and a Global Secure Access client on an Entra joined or Entra hybrid joined device.[^gsa-mcp-firewall] **Propagation.** The published 15 minutes belongs to the forwarding profile reaching clients at initial setup, not to an MCP policy change;[^gsa-mcp-firewall] for the policy itself **no window is published (unclear)**, so re-run on a schedule. Procedure: [Ch 13](/guides/agent-365/device-network-azure-foundations), test shape in [Ch 25](/guides/agent-365/two-door-mcp-test); test AT-M.4. **Does not give you:** anything beyond streamable HTTP and Server-Sent Events, so a local stdio server is untouched; inspection of JSON-RPC batches (CM B21); or a readable rule in the portal, because configured tools, resources and prompts are not re-rendered on retrieval,[^gsa-mcp-firewall] so verification runs through Microsoft Graph.

**M.4c Generative AI insights.** One-way read into logs; the diagnostic category and the table share the name `NetworkAccessGenerativeAIInsights`;[^gsa-genai-insights] Preview. **Does not give you:** the content field stores up to 65 KB per event,[^gsa-genai-insights] so a long prompt truncates in evidence, and local MCP traffic has no network footprint to inspect.

**M.4d Global Secure Access for Agents.** Copilot Studio egress, from a different admin center: **Security** > **Identity & access** > **Global Secure Access for Agents**; no availability label (2025-11-03). **Does not give you:** the M.4b design, because security profiles linked to Conditional Access policies are unsupported for Copilot Studio agents;[^gsa-csa-howto] Bing, Dataverse and Azure SQL knowledge, prompts, agent flows, Computer Use and child agents sit outside it (CM B22); and an existing Copilot Studio custom connector routes through Global Secure Access only once someone opens and re-saves it,[^gsa-csa-howto] so a connector left alone keeps bypassing the gateway silently.

### M.5 Microsoft Entra ID Governance

*Control and lifecycle planes. L4; L8.*

**Direction.** Governance writes access onto agent identities through access packages, writes lifecycle state through policies, and reads token issuance to compute inactivity.
**Wiring and path.** **ID Governance** > **Entitlement management** > **Access packages** > **New access package**, scoped **For users, service principals, and agent identities in your directory**[^idg-agent-overview] then **All agents**, with a second policy scoped **All Service principals** for classic service-principal agents. Identity Governance Administrator builds the package; adding OAuth API permissions or directory roles as resource roles raises the bar to Global Administrator,[^entra-agent-access-packages] under PIM. Lifecycle policies live at **ID Governance** > **Lifecycle Workflows** > **Lifecycle Policies** > **Agent ID (Preview)**,[^idg-default-inactivity] where inactivity is counted from the last token issued for the identity.[^idg-lifecycle-policies]
**Status.** Conflicting, and both go in print: the lifecycle-policies page (2026-10-06) carries no label while the default inactivity policy page (2026-10-13) calls it preview; this guide follows the later page. The **Default Agent Identity Inactivity Lifecycle Policy** notifies at 60 days, disables at 90, deletes at 455, and needs no license.[^idg-default-inactivity]
**Propagation.** After the assignment request is processed, usually within a few minutes,[^entra-postgresql] the identity joins the security group. **Procedure.** Access packages: [Ch 19](/guides/agent-365/permissions-consent-access-packages) P19.2. Inactivity and lifecycle policies: no chapter in either wave holds them — the lifecycle chapter (planned) does. **Test:** AT-M.5.

**Does not give you.**

- Reuse of an existing package: application roles, SAP roles, or SharePoint Online site roles[^entra-agent-access-packages] cannot carry agents, so a package built for people is rebuilt rather than re-scoped.
- Sponsor self-service: sponsors are not authorized to reenable or restore agent identities,[^idg-default-inactivity] so every inactivity disable becomes an administrator ticket. Sponsor transfer tasks exist only under mover or leaver templates.[^idg-sponsor-tasks]
- A tunable default. 60 / 90 / 455 is fixed, and the default inactivity policy is always the last policy applied,[^idg-default-inactivity] so a custom policy covering the same agent wins.

### M.6 Azure Key Vault and managed identity

*Identity anchor for the credential (L3); enforcement for the vault (L5e).*

**Direction.** One way, and backwards from the usual reading. The agent depends on a managed identity for its blueprint credential and separately reaches Key Vault as a resource. Key Vault knows nothing about Agent 365.
**Wiring and path.** A federated identity credential on the blueprint, subject the managed identity principal ID, audience `api://AzureADTokenExchange`. Agent ID Developer can configure it; adding a secret or certificate credential takes Agent ID Administrator[^entra-create-blueprint] — the less privileged role gets the more secure path. For vault access, assign the data-plane role to the **agent identity's object ID** at vault scope: `Key Vault Secrets User` reads secret values, `Key Vault Reader` metadata only.[^entra-authorization] Making that assignment is itself a privilege, held by **Key Vault Data Access Administrator**, **User Access Administrator** or **Owner**.[^kv-rbac] The cited page prints a role definition ID beside each name.
**Status.** Managed identities, workload identity federation and the Key Vault Azure RBAC model are each GA with no agent-specific label; the roles work only on vaults using the 'Azure role-based access control' permission model.[^kv-rbac] **No agent-specific Key Vault page exists** (gap M-G3).
**Propagation.** Allow several minutes for Azure role assignments to refresh. **Procedure.** [Ch 13](/guides/agent-365/device-network-azure-foundations). **Test:** AT-M.6.

**Does not give you.**

- A secretless deployment off Azure. A managed identity needs the code to run on an Azure service,[^entra-create-blueprint] so anywhere else falls back to a secret — and Microsoft tells blueprint owners not to use client secrets as production credentials, on security grounds.[^entra-azure-services] The guidance and the only available option disagree; the design has to settle it.
- Unlimited federation: an Entra ID app accepts at most 20 federated identity credentials backed by managed identities,[^mi-overview] so per-agent federation stops at twenty.
- A usable grant from the metadata role. `Key Vault Reader` is a data-plane role that reads metadata and no secret value, so every read fails and the vault looks broken; the control-plane role `Key Vault Contributor` manages vaults and reaches no secret either.[^kv-rbac]

### M.7 Microsoft Entra Permissions Management [Retired]

*No plane, no layer. The row exists so a reader who built a practice on this product finds the answer.*

**Direction.** None; no agent connection was ever documented. **Status: Retired.** Microsoft stopped selling Microsoft Entra Permissions Management on April 1, 2025, and retired the product and its support on November 1, 2025.[^entra-pm-overview] **Successor:** Dynamic permissions (Preview; 2026-11-19), whose preview covers Snowflake alone.[^idg-dynamic-permissions]

**What this does not give you.** No permission creep index for Entra or Azure agent identities, and no Microsoft-resource coverage in the successor's preview. **Between Permissions Management's retirement and Dynamic permissions' general availability there is no Microsoft-supplied right-sizing control for agent permissions on Microsoft resources** (gap M-G1). Build one from the audit and access-review data in [Ch 11](/guides/agent-365/evidence-logging-audit-retention). No acceptance test: nothing to test.

### M.8 Microsoft Defender XDR and the Microsoft 365 app connector

*Signal plane (L1, L6, L7); enforcement for real-time protection (L5b).*

**Direction.** Bidirectional, asymmetric. Defender reads Agent 365 observability data — an enabled Agent 365 license brings Defender in to secure every managed agent[^def-secai-overview] — writes a dynamic agent risk signal back, and enforces through real-time protection. Microsoft 365 audit activity arrives over the Microsoft 365 app connector.
**Wiring and path.** **Settings** > **Security for AI** > **Get started**; switching the **Enable** toggle off stops collecting data for AI agents.[^defender-ai-get-started] Connector components: keep **Microsoft Entra Users and groups**, add **Microsoft Entra ID Management events** and **Microsoft 365 activities**. Where the application was configured before January 2026, re-open the connector, select every default option and choose **Connect** again.[^mda-o365] Microsoft does not say whether an under-selected connector still reports **Connected**; AT-M.7 records it. And telemetry has to be emitted at all, which outside Copilot Studio, Foundry and Copilot Agent Builder means the Agent 365 SDK (CM B34).
**Status.** Security for AI: no label (2026-11-16). Dynamic agent risk and threat detection: Preview (2026-12-10). Real-time protection: GA for Agent 365 Tooling Servers, Preview for Foundry and Copilot Studio agents (2026-07-01).
**Retention.** Advanced hunting holds `AgentsInfo` for 30 days, or 180 with extended retention — which covers data arriving after it is turned on and never backfills.[^xdr-isoc-retention] That ceiling argues for building the sync at step 18, not after the pilot.
**Propagation.** Risk configuration is picked up a few times a day,[^def-posture] returning activity raises the level within minutes. **Procedure.** [Ch 11](/guides/agent-365/evidence-logging-audit-retention). **Deadline.** Your blocking settings won't migrate when that experience retires on December 23, 2026; afterwards, agents without an enabled blocking rule operate in audit mode.[^defender-rtp] See [Section 26.2](/guides/agent-365/copilot-studio-protection-retirement). **Test:** AT-M.7.

**Does not give you.**

- Alerts without the connector. **For Copilot Studio agents**, Microsoft states that when the Microsoft 365 connector is not connected, alerts and incidents from these actions do not reach the Defender portal.[^defender-ai-get-started] The condition is Microsoft's; do not read it as covering every agent type. The separate limit on which Entra sign-ins reach this pipeline is in M.9.
- Real-time coverage of every agent: Foundry agents, Copilot Studio agents and Agent 365 Tooling Servers only,[^defender-rtp] unpublished Foundry agents excluded.[^xdr-agent-detect] Only agents with a Microsoft Entra agent ID appear in the list, so an **All** rule catches the rest with no scope-out (CM B11).
- A safe reading of an empty cell. `N/A` means the assessment is not applicable; do not read it as an absence of risk, and not every alert associated with an agent contributes to dynamic agent risk.[^def-posture] A dashboard that coalesces `N/A` to zero is wrong by Microsoft's own wording.

### M.9 Microsoft Defender for Cloud Apps

*Signal plane with an enforcement tail. L1, L6; L5f for the block.*

**Direction.** Two unrelated connections. App governance reads OAuth-enabled apps registered on Microsoft Entra ID, Google, and Salesforce[^mda-appgov] and writes policy against them. The Defender for Endpoint integration reads Windows network-transaction logs into Cloud Discovery and uses network protection to stop a device reaching a cloud app[^mda-mde-integration] — not discovery-only, as readers assume.
**Wiring and path.** App governance at **Settings** > **Cloud Apps** > **App governance** > **Use app governance**, behind three quiet gates: a billing address outside eight named regions, or a waitlist; up to 10 hours before the product is visible and usable; and no alerts until both portals have been opened at least once.[^mda-appgov-start] Alerts carry **Detection source** *App Governance*.[^mda-appgov] Defender for Endpoint at **Settings** > **Endpoints** > **General** > **Advanced features**; Cloud Discovery rows land under `AI – MCP Server`, `AI – Model Provider` and `Generative AI`.
**Status.** App governance: no label (2026-11-16), get-started page 2026-12-04, no documented off switch. MDE integration: no label (2026-07-03).
**Propagation.** Data reaches Defender for Cloud Apps up to two hours after the integration is enabled.[^mda-mde-integration] **Procedure.** [Ch 13](/guides/agent-365/device-network-azure-foundations). **Deadline.** File policies retire for SharePoint and OneDrive workloads on January 6, 2027, and for non-Microsoft workloads on April 30, 2027.[^mda-o365] Migration moves the policy, not the coverage (CM B14, B15). **Test:** AT-M.8.

**Does not give you.**

- **Any documented agent coverage.** Neither app governance page contains the word "agent"; it governs OAuth-enabled apps. The Security Dashboard for AI still lists **Enable app governance** under AI risk, so treat it as consent-phishing hygiene around agents (CM B25), not an agent control (gap M-G6).
- Visibility of its own state to the obvious owner: Security Administrator sees everything *Except* **Enable app governance** and *Except* **Enable Microsoft Purview audit**[^sec-dash-ai] (question M-Q4). `Cloud App Security Admin` can turn it on and still cannot view or manage what it turned on.[^mda-appgov-start]
- Full macOS coverage: network protection audits only TCP connection-close events, leaving UDP uncovered on macOS,[^mda-mde-integration] so an agent on QUIC is invisible there.
- **A sign-in feed a SOC can watch.** For Entra sign-in activity Defender for Cloud Apps surfaces interactive and legacy-protocol sign-ins such as ActiveSync; non-interactive sign-ins are read in the Microsoft Entra audit log instead.[^mda-o365] **Agents sign in non-interactively**, so the record sits in Entra, not here, and a detection built on this feed will not see it.

### M.10 Microsoft Defender for Endpoint

*Signal plane for discovery (L1, L6); runtime-protection enforcement (L5f, with L5b behavior).*

**Direction.** Three flows: the device sensor reads agent processes and VS Code extension data; runtime protection enforces on the agent loop; local agents surface in the same `AgentsInfo` table as cloud agents. Agent 365 pushes nothing here, and the local-agent *block* readers expect is an Intune policy (M.13).
**M.10a Discovery.** Commercial cloud only — sovereign and national clouds aren't supported; MDE Plan 2; Microsoft Defender Antivirus in active mode with real-time protection enabled. Discovery starts on its own once a device meets every prerequisite[^mde-discover-local-agents] — a dependency, not a procedure. GA on supported Windows and macOS except the preview scenarios the matrix marks (2026-11-12).[^mde-support-matrix] **Assets** > **AI agents** > **Local agents**.
**M.10b Runtime protection [Preview].** Needs a license from one short list — Defender for Endpoint Plan 2, Microsoft 365 E5, Microsoft Agent 365 or Microsoft 365 E7[^mde-runtime] — and active-mode antivirus with **no** exception, unlike discovery. Settings `AiAgentProtection` and `AiAgentNetworkInspection` take `Disabled`, `Audit` or `Block`; alerts carry the title **Suspicious AI prompt injection**. **Preview** in the page title (2026-11-20);[^mde-runtime-overview] the Agent 365 Ignite post, last revised 2026-12-02 and so newer than Learn, says Defender now inspects the agent loop and blocks on Windows generally.[^a365-ignite] **This guide follows Learn and prints Preview**; re-check both. **Procedure.** [Ch 13](/guides/agent-365/device-network-azure-foundations). **Tests:** AT-M.9 and AT-M.10.

**Does not give you.**

- A complete inventory on passive antivirus. VS Code extension *inventory* collection does not need active mode, but **MCP server configuration discovery still requires antivirus active mode and real-time protection**.[^mde-discovery-overview] A third-party-antivirus fleet shows some extension agents and no MCP data — half-populated, looking complete.
- A trustworthy alert title in audit mode: in **Audit** mode an alert can still read **Suspicious AI prompt injection blocked** when nothing was blocked,[^mde-runtime-overview] so an audit pilot reads as an enforcing control.
- A guarantee that block mode blocks. Post-tool-response inspection runs after the tool has acted and cannot undo it[^mde-runtime-overview] — a blocking limitation, not an alert-reporting issue. It also misses agents using certificate pinning or HTTP/3, and runtime protection support doesn't mean protection is enabled on a device.[^mde-support-matrix]

### M.11 Microsoft Purview

*Control plane (L4); enforcement for DLP and label rights (L5g, L5e); audit signal (L6); analytics (L7).*

**Direction.** Bidirectional by capability: Purview enforces through DLP and label encryption, reads prompts and responses into audit, and feeds one of the three signals behind dynamic agent risk. One page carries nearly all of Agent 365's Purview coverage; the feature pages it links to mostly never mention agents.
**The governing sentence.** A new agent instance is enabled automatically for audit, data classification and the AI regulation assessments; for everything else Microsoft says to put the instance in policies "as you would a user".[^purview-a365] That is where the phrase breaks. Audit covers all four interaction types; DLP, communication compliance, eDiscovery and data lifecycle management cover agent-to-human and human-to-agent only. **You can prove an agent called a tool and cannot stop it with Purview** (CM B14); enforcement is [Ch 24](/guides/agent-365/tool-gateways) and M.4b.
**Three label rules that break.** Files must be shared with the agent instance explicitly; an encrypting label must grant that instance VIEW and EXTRACT rights, so labels built with *Add all users and groups in your organization* need revisiting; and content Agent 365 creates inherits no sensitivity label from its source,[^purview-a365] leaving agent output neither labeled nor encrypted. That resolves CM B16 against a summary page saying agents inherit and honor data sensitivity labels;[^a365-security-overview] this guide follows the feature page (2026-05-01) over the summary (2026-11-10).
**The DSPM trap.** **DSPM** > **AI observability** is the Agent 365 surface. **DSPM** > **Discover** > **Apps and agents** is not, and the page says so.[^pv-dspm] Two inventories a page apart, and the one named "Apps and agents" is the wrong one.
**Status.** Dynamic agent risk (Preview; 2026-12-10), Risky Agents (Preview; 2026-08-04) and administrative-unit scoping for the Copilot DLP location (Preview; 2026-12-09).
**Retention.** Purview keeps non-user-entity audit records — service principals, system events, application activity — for a fixed year no policy can change, against 180 days for user records on the Standard plan.[^pv-audit-overview] Whether agent records count as non-user-entity is open; Chapter 11 registers it as CM Q39.
**Propagation.** Up to four hours for a DLP policy change in the Microsoft Copilot, Copilot Chat, and Copilot Cowork experiences;[^pv-dlp-copilot] the retention timer job typically takes 1-7 days to run.[^pv-retention-copilot] **Procedure.** [Ch 11](/guides/agent-365/evidence-logging-audit-retention). **Test:** AT-M.11.

**Does not give you.**

- A refusal the agent can see. An agent instance never learns a block happened, so its owner has to watch any DLP policy configured this way.[^purview-a365] A blocked agent retries, improvises or reports success — the shape of silent gateway denials (CM B2).
- A control for an autonomous agent in the Copilot location. Scoping there follows whoever submits the prompt, not whoever owns the file or mail the experience reaches,[^pv-dlp-copilot] so it scopes by human; that page carries zero occurrences of "agent" at its 2026-12-09 revision, and selecting the location disables every other location in the policy.[^pv-dlp-copilot]
- Risky Agents coverage of the local estate: support runs to Copilot Studio, Foundry and P4AI SDK agents only;[^pv-irm-agents] local, Agent Builder and SharePoint agents are absent. Retention, eDiscovery and communication compliance are marked supported, yet each capability's own page carries zero occurrences of "agent" (gap M-G7).

### M.12 Microsoft Sentinel and the Sentinel data lake

*Signal plane (L6), analytics (L7). Sentinel authors nothing about agents and enforces nothing.*

> **Microsoft documents no Agent 365 connection to Sentinel.** The page on how Agent 365 secures agents names Defender, Entra and Purview as the three products with purpose-built agent controls[^a365-security-overview] and carries zero occurrences of "Sentinel" (2026-11-10). The Sentinel what's-new page (2026-11-16) carries zero of "Agent 365" and of `AgentsInfo`.

**Direction.** One-way read: Defender XDR incidents, alerts and hunting events, plus Entra diagnostic categories. The reverse arrow is not governance — Sentinel's MCP tools make it a resource an agent reaches, governed by M.19. The row exists because every native store here is short (T-M.2) while the analytics tier reaches two years and the lake twelve (CM B23).
**The undocumented middle.** The connector is described as streaming every Defender XDR incident, alert and advanced hunting event into Sentinel,[^sentinel-connect-xdr] then gives a ten-table `Device*` inclusion list and a twelve-table vulnerability-management exclusion list that disagree with it. `AgentsInfo`, `CloudAppEvents`, `BehaviorInfo`, `BehaviorEntities`, `AlertInfo` and `AlertEvidence` appear on neither. Microsoft documents neither that agent evidence reaches Sentinel nor that it does not; Chapter 11 carries the question open, with no map ID yet.
**The precedent that makes it testable.** For the excluded tables the same page says the query editor accepts a vulnerability-management query and returns no results[^sentinel-connect-xdr] — a documented instance of the worst failure shape an evidence pipeline has. **Never read an empty result as a pass until the table is proved to ingest.**
**Wiring and path.** The Defender XDR connector with **Connect events**; lake onboarding creates a managed identity prefixed `msg-resources-` holding **Azure Reader** over the onboarded subscriptions, which must not be deleted,[^sentinel-lake-onboarding] and unified RBAC has to be settled first or Azure-portal permission changes cause sync errors. Lake and graph activity audits into Purview automatically, including `SentinelAIToolRunStarted` and `SentinelAIToolRunCompleted`.[^pv-audit-activities]
**Status.** Sentinel is GA in the Defender portal (2026-11-16). The Agent 365 Sentinel solution is **public preview on GitHub and a blog, not on Learn as of 2026-12-10**.
**Retention.** The analytics tier holds Defender XDR data 30 days by default and extends to two years at a long-term retention charge; total retention in the lake extends to twelve.[^sentinel-tiers][^sentinel-lake-overview]
**Propagation.** 90 to 120 minutes for data to appear when ingestion is first enabled or a table changes tier.[^sentinel-lake-onboarding] **Procedure.** [Ch 11](/guides/agent-365/evidence-logging-audit-retention) — the least reversible there: workspaces cannot be chosen, and offboarding one needs a Microsoft support request. **Deadline.** Azure-portal support for Sentinel ends March 31, 2027, leaving the Defender portal as the only place to run it.[^sentinel-whats-new] **Test:** AT-M.12.

**Does not give you.**

- Enforcement. Sentinel cannot block an agent, revoke a token or disable an identity; every response action here lives in Entra, Defender, Intune or Agent 365.
- Agent awareness in retention. The table-tier and lake-onboarding pages carry zero occurrences of "agent", so retention is set by table name, and nothing warns when a table does not ingest.
- A closure of the short-retention problem (CM B23). Two retention models share this pipeline and must not be generalized: Defender extended retention covers new data only and never backfills,[^xdr-isoc-retention] while Sentinel tier changes apply to data already ingested.[^sentinel-tiers]

### M.13 Microsoft Intune

*Enforcement plane (L5f), with a foot in L1: the properties catalog collects before it controls. No agent policy at L4, no agent identity at L3.*

**Direction — two unrelated routes that readers conflate.**

| | Route A: device compliance | Route B: local-agent block |
|---|---|---|
| Enforces against | the **human** user's device | the **device**, by blocking a runtime path |
| Reaches an agent | not directly: an on-behalf-of agent inherits the human's token outcome | directly, by firewall rule and VS Code extension policy |
| Which agents | cloud agents acting on behalf of a user | local agents only |
| CM reference | B6 | B19 |

Route A is a token-time control on the human. No device-compliance evaluation of an agent identity is documented, because an agent identity has no device: a baseline reading "agents must come from a compliant device" is a control on people and should say so. The documented future is a prohibited-agent list in a Windows compliance policy:[^intune-in-development] **In development**, undated (2026-11-30), and a different feature from the shipped preview; [Ch 21](/guides/agent-365/conditional-access-kill-switches) tracks both.

**Route B, discovery.** Windows only, Intune-managed or Entra joined. Seeing **Local Agents** at all needs a Microsoft 365 E3 license, one of eight roles on Microsoft's list — **Security Administrator** and **Global Reader** among them, **Global Administrator** not — Intune enrollment, and a tenant opted in to the Frontier preview experience.[^a365-local-agents] The Intune profile needs an Intune role, or a custom role carrying device-configuration create, read and assign rights.[^intune-properties-catalog] **Devices** > **Windows** > **Configuration** > **Create** > **New Policy**, profile type **Properties catalog**, category **Local AI Agent**. Required: **Agent Name**, **Install Location**, **Install Scope**. Microsoft also advises collecting **Host process**, because OpenClaw runs under varying process names such as `node.exe` or `wsl.exe`. **Treat that as required**: the block keys on the runtime path. Initial inventory collection takes up to 24 hours.[^intune-properties-catalog] **Procedure.** [Ch 13](/guides/agent-365/device-network-azure-foundations).
**Route B, blocking.** The Microsoft 365 admin center **Local Agents (Frontier)** experience creates an Intune policy named **A365 - Block OpenClaw**; the Intune side ships **Local AI Agent Baseline - OpenClaw (Preview), Version 1**. No page says the two are one object (question M-Q6). Version 1 holds two firewall rules blocking outbound TCP from a Node.js executable at two literal file paths, plus two Windows Subsystem for Linux settings defaulting to *Enabled*.[^intune-openclaw] The license required to *block* is never stated (CM Q40). The policy takes 15 minutes to 8 hours to apply,[^a365-local-agents] so with the discovery window ahead of it roughly 32 hours can pass between decision and enforced block. **Test:** AT-M.13.

**Does not give you.**

- **A block for most of what it finds.** The support table lists 23 local agents and marks 7 blockable: Gemini CLI and six VS Code extensions.[^a365-local-agents] **A product's VS Code extension can be blocked while the product cannot** — blocking the Claude Code extension does not block Claude Code. A baseline reading "we block unapproved coding agents" is false for sixteen of twenty-three.
- Per-agent precision. Node.js–based agents share a single run type, so blocking one blocks them all, and lifting a block on any one lifts it for the rest.[^a365-local-agents] **Unblocking one agent silently unblocks the others** (CM B19). Microsoft names four agents in that run type — OpenClaw, QClaw, Claw/Nanobot and Gemini CLI[^a365-local-agents] — and only Gemini CLI reaches the support table, so the other three have no documented detection or blocking state.
- Reach beyond managed Windows: shadow AI detection and blocking reach only Intune-enrolled managed Windows devices,[^a365-local-agents] and the **Local AI Agent** category is not offered on Android or Apple devices (question M-Q7).

### M.14 Microsoft Security Copilot

*Analytics (L7) consuming agent evidence and — uniquely here — L3 and L8 **producing** agents.*

**Direction, inverted.** Every other record asks how a product governs agents; this one asks who governs the agents the product installs. Security Copilot reads the estate through plugins over Defender XDR, Threat Intelligence, Sentinel and the lake, and writes agents that assign, classify and resolve incidents. **An agent that resolves alerts has write access to your evidence of record.**

> **Across all nine Security Copilot sources read for this appendix, "Agent 365" and `AgentsInfo` each appear zero times.** It holds from the other side: the Agent 365 Ignite post, last revised 2026-12-02, names Copilot Cowork, Microsoft 365 Copilot, Copilot Studio and GitHub Copilot among the agents in scope, never Security Copilot.[^a365-ignite] **The agents that defend the agent estate are not documented as being inside it** (gap M-G9).

| Agent | Status | Identity model | Off switch |
|---|---|---|---|
| Security Alert Triage Agent | Preview, preview customers only | new Entra Agent ID, **or an existing user account** | Pause or Remove |
| Threat Intelligence Briefing Agent | GA | user account, **or** a hand-registered service principal | Remove |
| Threat Hunting Assistant | GA | in-session assistant | not applicable |
| Security Analyst Agent | prerelease | **tied to your user identity**, per user | not applicable |
| Dynamic Threat Detection Agent | public preview | **none documented** | **none documented** |

**Three of the five do not run on an agent identity.** The triage agent offers an existing user account instead, which brings that account's access with it;[^seccop-alert-triage] the Security Analyst Agent is tied to the user's own identity and configured per user,[^seccop-defender-agents] with no agent-identity option. On that route every identity control in this appendix stops applying — no registry object, no agent-scoped Conditional Access, no sign-in record separating agent from human — and the chosen user identity works with neither PIM nor a Temporary Access Pass, because neither supports long-running background work.[^seccop-alert-triage] **A long-lived, non-PIM-eligible user account holding Defender write permissions is what this guide's identity chapters tell a reader not to create.** Take the Agent ID route; make the other a documented exception with an owner and a review date.

**Wiring and path.** Acquire at **Content management** > **Security Store**, then **Security Copilot** > **Agents** > **Ready for setup** > **Set up**; Security Administrator carries **Manage agent settings**. The Threat Intelligence Briefing Agent needs a hand-built service principal from the agent's application ID, printed on the cited page, plus Defender for Endpoint roles granted separately. A reused user account needs its permissions in place before setup; the wizard cannot grant them. Every decision, its reasoning and the resulting action land in Purview audit logs.[^seccop-alert-triage]
**Status.** Per the table: two GA, two preview or prerelease, one public preview (2025-12-22). The triage agent is open to preview customers only.
**Propagation.** Permission changes need time to reach every Defender service before the agent runs[^seccop-defender-agents] — no number given. **Procedure.** None in Wave 0 or Wave 1: setup belongs to a planned SecOps chapter, the audit side to [Ch 11](/guides/agent-365/evidence-logging-audit-retention). **Test:** AT-M.14.

**Does not give you.**

- An error when permissions are missing. Without the Defender for Endpoint roles, the Exposure Report can read **not available**, or return zero CVEs while vulnerabilities are present.[^seccop-defender-agents] **A silent zero reads like good news.**
- A working agent after a tuning-rule conflict. One page gives two answers: in one place the reader disables the tuning rules that resolve the alerts the agent should triage, in another setup disables the built-in tuning rules for supported alert types itself.[^seccop-alert-triage] The symptom is identical and silent either way — an installed, healthy agent triaging nothing (question M-Q8).
- An off switch for the always-on one. The Dynamic Threat Detection Agent always runs, in the Defender backend, with no setup or onboarding, and begins consuming Security Compute Units at general availability[^seccop-dtd-agent] — a dateless cost deadline with no documented way to stop it (gap M-G10).

### M.15 Microsoft 365 admin center, Agents workload

*Control plane and system of record. L2 registry, L4 settings, L6 activity, L8 ownership.*

**Direction.** Inbound from every agent source, outbound as settings, templates and block or delete actions. Microsoft describes the Agents workload as the grounding control plane for the organization's managed agents.[^a365-agent-management] It is the only record here that is primarily a control plane.
**Wiring and path.** **Agents** > **All agents** > **Registry**; settings at **Agents** > **Settings**; deleted agents at **Agents** > **All agents** > **Deleted**, where an agent can be restored only while soft deleted and inside its 30-day retention period[^a365-agent-actions] (closes CM Q41). The tenant needs an E7 or Agent 365 license[^a365-registry] before agent risk appears at all. Governance actions such as approving agent requests or assigning ownership are limited to **AI Administrator** and **Global Administrator**,[^a365-agent-management] under PIM.
**Status.** Registry, settings and actions carry no status label (2026-12-10). Dynamic agent risk and the Graph APIs for Agent Registry and Agent Details: **Preview**. The Agent 365 Admin MCP server and Copilot in the admin center: **Announced**, not available yet on the cited page (2026-11-16).
**Propagation.** A pinned agent can take up to six hours to appear pinned for end users.[^a365-registry] **Procedure.** [Ch 10](/guides/agent-365/admin-roles-privileged-access), [Ch 12](/guides/agent-365/tenant-enablement-billing). **Test:** AT-M.15.

**Does not give you.**

- A template rule that reaches every agent. The rule reaches registry agents holding an agent identity, not blueprints or AI teammates,[^a365-settings] and whether SharePoint agents receive an Agent ID is unstated (CM B11). **Apply template** also runs once, as a bulk operation rather than on a schedule,[^a365-settings] so agents onboarded afterward are uncovered.
- A count that matches the list. The agent identities metric counts identities, and one agent may hold several,[^a365-total-agents] draft agents from Agent Builder are counted while only Copilot Studio drafts can be viewed[^a365-agent-management] (question M-Q9), and duplicate-looking rows are expected and by design.[^a365-registry]
- A block that reaches the platform. Blocking an agent built in SharePoint or Microsoft Foundry changes only its availability in Microsoft Copilot Chat, and approving or blocking an agent does not necessarily grant or revoke connected services' permissions and credentials[^a365-agent-actions] (CM B10).

### M.16 Microsoft Copilot and Work IQ

*Enforcement as a channel (L5b, L4 availability); Work IQ MCP at L5e, on an L0 entitlement.*

**Direction.** Copilot is a distribution channel: it decides which agents an audience sees, not what an agent may do. Work IQ is the opposite — a tenant-level MCP policy layer, written in Rego over Open Policy Agent, that answers each `ask`, `retrieve` or mutation request.
**Wiring and path.** Audience at **Agents** > **All agents** > select the agent > **Users** > **Available to**; usage at **Reports** > **Usage** > **Microsoft 365 Copilot** > **Agents**; policy at **Agents** > **Tools** > **Work IQ MCP** > **Policy**. Work IQ needs the Copilot Studio usage-based billing plan first, then a one-time setup only a Global Administrator can run[^workiq-enable] that creates the **Work IQ** service principal — until then the principal may not exist and policy configuration can fail.[^workiq-mcp] Mutations are denied by default; an administrator turns on supported mutation scenarios through tenant policy.[^workiq-policy]
**Status.** Work IQ MCP policy control: initial release, tenant level, no status label (2026-06-16); the `retrieve` tool is public preview (2026-11-10). The Copilot agent store is reached from the Microsoft 365 admin center with Global Admin or Teams Admin permissions; the same page tells administrators to prefer the fewest permissions and keep Global Administrator for emergencies,[^copilot-store] so **Teams Admin** is the role to assign. Agents-workload governance actions sit with **AI Administrator** or **Global Administrator** (M.15).
**Propagation.** A policy change takes up to 24 hours to apply across the tenant,[^workiq-policy] so a same-day test proves nothing. **Procedure.** [Ch 19](/guides/agent-365/permissions-consent-access-packages) for scopes, consent and the MCP policy; [Ch 12](/guides/agent-365/tenant-enablement-billing) for the billing prerequisite. **Test:** AT-M.16.

**Does not give you.**

- **Any tenant-side record that a policy denied anything.** A denied request surfaces to the calling application, which developers are told to display. A policy with no denial log cannot be audited, tuned or shown to a regulator, and with a 24-hour window a tenant can only confirm it took effect by trying it (gap M-G14).
- Granularity: the initial control surface carries no per-user, per-app, per-agent or scenario-specific policy template.[^workiq-policy]
- Portability of a tested result. An operation allowed in one tenant is not thereby allowed in another,[^workiq-policy] so a pilot-tenant result is not proof for production.

### M.17 Copilot Studio, Power Platform and Dataverse

*Control plane for data policies and Managed Environments (L4), inventory (L2); enforcement at the connector runtime (L5e) and IP firewall (L5c); Dataverse L5e, L6.*

**Direction.** Copilot Studio mints agent identities as children of a blueprint and pushes them into Entra; Power Platform authors the policy the connector runtime enforces; Dataverse holds the state and the retention surfaces.
**Wiring and path.** Identity at **Settings** > **Advanced** > **Metadata** > **Entra Agent ID** on the agent, with the **Microsoft Copilot Studio agent identity blueprint** enabled for sign-in in **Entra ID** > **Enterprise apps**. All agent identities are children of the Copilot Studio global blueprint.[^cs-agent-id] Policy at **Security** > **Data and privacy** > **Data policy**. The identity chain is strict: agent identity, then an Entra agent user, then Dataverse security roles — the agent user must exist and be tied to the agent identity before any role is assigned.[^pp-agent-users]
**Status.** Copilot Studio Entra Agent ID integration: no preview label (2026-08-21). Managed Environments: no availability label (2026-10-08). Dataverse storage advisor: Preview (2026-09-29). Creating Entra Agent Application Users from agent identities is not available yet[^pp-agent-users] (2026-11-27).
**Propagation.** About one hour for tenant isolation; 72 to 96 hours for a Dataverse long-term retention run. **Deadline.** To keep an existing developer environment, enable Managed Environments before December 15, 2026[^pp-managed-env] (CM Q26). **Procedure.** [Ch 18](/guides/agent-365/entra-agent-id-design), [Ch 19](/guides/agent-365/permissions-consent-access-packages). **Test:** AT-M.17.

**Does not give you.**

- **The identity chain it describes, today.** T-M.1 step 7 cannot be completed: creating Entra Agent Application Users from agent identities is not available yet,[^pp-agent-users] so the Dataverse half of the chain has no supported route; plan nothing downstream on it.
- **A cross-tenant boundary for agents.** The Power Platform tenant isolation page (2025-04-23) contains zero occurrences of "agent" or "copilot". It covers canvas apps and flows, and reaches only connectors authenticating through Microsoft Entra ID, such as Office 365 Outlook or SharePoint.[^pp-tenant-isolation] Practitioners assume it contains agent-to-agent and cross-tenant traffic; nothing on the page supports that (gap M-G12).
- Scope enforcement outside one component: the Power Platform connector runtime is the only component that honors these scopes.[^cs-agent-id]
- A retention policy that runs where you made it. A retention policy can be created in an unmanaged environment and stays disabled there,[^dv-governance] and retained data cannot be returned to the active application state.[^dv-governance]

### M.18 Microsoft Foundry

*Agent source, system of record, governance control plane, telemetry signal plane. L1, L2, L4, L5b, L5c, L5e, L6.*

**Direction.** Bidirectional and the deepest here: Foundry syncs published agents into the registry, accepts **Stop** and **Start** from the admin center under **Foundry Owner** — renamed from Azure AI Owner, role IDs unchanged, and both names may appear while the rename rolls out[^foundry-entra-admin] — and emits activity traces into Agent 365.
**Wiring and path.** Create the Foundry resource (`Microsoft.CognitiveServices/accounts`) with the network model decided **at creation**; set `a365LoggingEnabled` to `true`, or enforce it with Azure Policy; both properties are read and written through Azure Resource Manager at API version `2026-03-15-preview`.[^foundry-a365-data] The resource ID is in the agent's **Platform details** in the Microsoft 365 admin center.[^foundry-entra-admin]
**Status.** Registry sync and autopilots: no preview label (2026-12-10). A Foundry prompt agent as an autopilot: **not supported**. Agent 365 analytics support Microsoft Foundry V2 agents only (2026-12-04).[^a365-agent-management]

> **A live licensing conflict, six days apart, both pages current.** The Foundry integration page (2026-12-10) says nothing is ingested without a valid Agent 365 license in the tenant and an administrator's acceptance of the terms.[^foundry-a365-integration] The Agent 365 overview (2026-12-04) limits that requirement to third-party agents and exempts first-party ones[^a365-agent-management] — and Foundry is first-party. CM Q28 stays open. This guide follows the Foundry page for Foundry resources — more specific, more recent — and prints both.

**Propagation.** An agent's effective state can take up to 10 minutes to reflect a change.[^foundry-entra-admin] **Procedure.** [Ch 13](/guides/agent-365/device-network-azure-foundations) for the network decision, [Ch 21](/guides/agent-365/conditional-access-kill-switches) for Stop and Start. **Test:** AT-M.18.

**Does not give you.**

- **A second chance at the network decision.** A Foundry resource is not private until a network option is chosen, the network injection cannot be changed afterward, and the subnet — at least a /27 — cannot be resized once assigned.[^fdy-net-options] 
- **Enforcement over agents that predate the cutoff.** Admin state is enforced only for agents created from October 23, 2026 at 16:00 UTC onward; earlier ones carry a legacy exception that neither developer configuration nor Entra state ends.[^foundry-entra-admin] No end date is stated, and the documented detection signal misses some agents with an exception (CM B8). A clean inventory is a floor, not a census. The exception covers Entra-state enforcement only: disabling the agent in Foundry still stops it.[^foundry-entra-admin]
- **The last word on logging.** An explicit Agent 365 SDK configuration in a hosted agent overrides a logging disablement set at resource level, and no per-project or per-agent override exists.[^foundry-a365-data] No signal for the override is documented (gap M-G13, question M-Q11). The real control is Azure Policy at subscription or management-group scope, not the admin center switch.

### M.19 Azure API Management and the Azure AI Gateway

*Enforcement plane, L5d tool gateway, with the authoring half at L4.*

**Direction.** Outbound discovery, inbound policy: Agent 365 discovers MCP servers and tools in **Agents** > **Tools** and writes a managed `return-response` policy at the head of an API's inbound policy to block a server or tool.
**Wiring and path.** Deploy the gateway as a `Microsoft.ApiManagement/aigateways` resource. Tool-level blocking and tool threat protection exist on the AI Gateway tier alone: v1 tiers are unsupported, v2 tiers carry neither.[^apim-agent365] Configure a **static list of allowed tools** on every MCP server first, or the tool list cannot be retrieved and tool-level blocking never arrives; then **Agents** > **Settings** > **Gateways**, accepting the **A365 MCP Gateway Policy Operator** role. Connecting takes **Global Administrator**; **AI Administrator** is rejected. Consent is given once per tenant, covers every MCP server in the connected gateway[^a365-tools-gateway] and reaches existing and future subscriptions.[^apim-agent365] That answers the reach half of CM Q16; Chapter 24 keeps the rest open: what the grant writes, what withdrawal undoes.
**Status.** Agent 365 Tools gateway connection: **Preview** (2026-11-05). The `AIGateway` SKU on `Microsoft.ApiManagement/service`, marketed as the AI Gateway tier: **Deprecated** (2026-10-06), closed to new resources.[^aigw-migrate] [Ch 24](/guides/agent-365/tool-gateways) and [Appendix B](/guides/agent-365/status) carry its conflict with the GA blog.
**Deadline.** Existing `AIGateway` SKU resources work until January 15, 2027 and are then removed permanently. The resource type sits inside the immutable Azure resource ID, so the move is a side-by-side rebuild, not an upgrade.[^aigw-migrate] Whether the Agent 365 connection survives is unstated (CM Q15; question M-Q10) — and a gateway that disappears takes every Agent 365 tool block with it.
**Propagation.** None published for a server or tool block, so a fast result proves nothing; set a retry limit on the test card beforehand ([Ch 5](/guides/agent-365/acceptance-test-method)).
**Procedure.** [Ch 24](/guides/agent-365/tool-gateways). **Test:** AT-M.19.

**Does not give you.**

- **Coverage of agent traffic.** The gateway should not be assumed to cover every MCP integration, or calls made around it.[^a365-tools-gateway] Agent 365 does not route agents through a customer-hosted gateway by itself: a developer points the agent at the gateway's MCP endpoint, and the documented remedy for direct access is to restrict MCP server connectivity to the gateway alone, or use private networking or network-level controls.[^apim-agent365] Without it, a passing block test proves only that the gateway enforces on what reaches it (CM B1).
- **Content inspection for an autonomous agent.** Defender and Purview tool threat protection here needs the AI Gateway tier and a delegated Entra user token; app-only service-to-service calls are unsupported.[^a365-tools-gateway] An autonomous agent calling tools app-only gets blocking and no inspection.
- An alert that fires on a blocked tool. A blocked **server** returns `403`; a blocked **tool** returns HTTP 200 with a JSON-RPC error.[^apim-agent365] A detection rule that alerts only on `403` misses every blocked tool call (CM B2, B3).
- Attribution for the person who blocked: governance operations run under Microsoft Agent 365's app-only identity,[^apim-agent365] so the Azure-side record shows the service, not the admin (CM B32).

### M.20 Azure Monitor, Application Insights and Log Analytics

*Signal plane, both directions. L6 evidence; L5e for the Azure resources.*

**Direction.** Outbound sync of agent traces into a workspace you own and pay for, and inbound OTLP ingestion from agents into Agent 365. This record fixes the 30-day ceiling in T-M.2.
**Wiring and path.** Steps in [Ch 13](/guides/agent-365/device-network-azure-foundations); the identifiers are here. The service principal is **Agent365Observability**, shown in some tenants as **maven-prod**, and it takes **Monitoring Metrics Publisher** on the data collection rule. The sync lives at **Agents** > **Settings** > **Agent activity sync**. Four roles, not one: Global Administrator in the Microsoft 365 admin center, **Contributor** or **Owner** on the subscription or resource group, and **Owner**, **User Access Administrator** or **Role Based Access Control Administrator** on the data collection rule. Traces land in `OTelSpans`, `OTelEvents` and `OTelResources`, and an organization may add at most 10 syncs.[^a365-activity-sync]
**Status.** Agent activity sync: **Preview** (2026-11-17). Third-party agent observability: **Preview**, rolling out gradually (2026-12-07). Agent 365 SDK 3.0 no longer publishes the Agent 365 Observability SDK packages, and Microsoft tells developers not to use them for new integrations; the direct OTel path is the exception, not the default.[^a365-direct-otel] Advanced Data Residency is not currently supported.[^a365-data-residency]
**Propagation.** Assign the role, wait about 10 minutes for it to take effect.[^a365-activity-sync] **Procedure.** [Ch 11](/guides/agent-365/evidence-logging-audit-retention) — build it **before the first agent runs**: within Agent 365, observability data is kept 30 days then deleted automatically.[^a365-activity-sync] **Test:** AT-M.20.

**Does not give you.**

- A resource you can fix later. **Enable OTLP support** cannot be added after creation: where **OTLP connection info** is missing from the resource's Overview page, create the resource again.[^a365-activity-sync]
- A loud failure. Without an eligible or licensed tenant, ingestion **can** return `200 OK` while the response's `results` show the spans rejected; without the required consent the token lacks the role or scope and the request returns `403`.[^a365-direct-otel] Two failure modes needing two alerts; Chapter 11 carries CM Q37 and CM B35 open pending that design. HTTP status alone is not enough: read `results[].sinks` for `sent`, and note that `rejectedSpans` can be `0` when the service rejects the whole request.[^a365-direct-otel]
- Telemetry for a connected platform. Agent 365 doesn't create telemetry[^a365-3p-observability] for third-party platforms — the source platform's administrator must turn tracing on. Where a platform doesn't send a signal a metric needs, the metric shows as unavailable; Agent 365 doesn't estimate or infer the missing data.[^a365-3p-observability]

### M.21 Windows 365 Cloud PCs for agents

*Enforcement plane. L5f, L5c through Entra Private Access, L5e pool.*

**Direction.** One-way containment: Agent 365 hands an agent a disposable machine that arrives Entra joined and Intune enrolled, so it starts with a managed identity and a device posture rather than acquiring them.[^w365-identity] It is the only record here that makes an agent satisfy a compliant-device grant.
**Wiring and path.** Create the Cloud PC agent pool; build an Intune dynamic device group or filter on the `CPCA-` device name prefix or the `Cloud PC for Agents` model; turn on **Preview new device view** at **Devices** > **All devices** — the default view shows no detail for these machines, and a reader who skips it concludes the integration is broken. Partner-created provisioning policies are read-only.[^w365-intune]
**Status.** Windows 365 for Agents: **GA** (2026-11-17),[^w365a-whatsnew] matching [Appendix B](/guides/agent-365/status). The identity and security page the rest of this record rests on is older (2026-05-01).
**Propagation.** A session that goes 30 minutes without MCP activity is automatically evicted, and there is no lease-renewal API[^w365-lifecycle] — a lightweight call such as `get_screen_size` is the documented heartbeat. **Procedure.** [Ch 13](/guides/agent-365/device-network-azure-foundations). **Test:** AT-M.21.

**Does not give you.**

- **A forensic record.** The Cloud PC is reset after every agent session, with no state carried forward,[^w365-identity] and in-session state does not survive an unexpected session loss.[^w365-lifecycle] Investigations have to be built on telemetry, not on disk (T-M.2).
- A device-bound identity: the agent user's identity is bound to the session, not the device,[^w365-identity] so a device-scoped control does not follow the agent.
- An evidence stream the subject cannot delete. Researcher Computer Use screenshots sit in the conversation history Chain of Thought, which the user can delete, taking the screenshots with it. Microsoft describes no records-management path for them (gap M-G15).

### M.22 Microsoft Teams, SharePoint and Exchange

*Teams enforces as a channel (L5b); SharePoint and Exchange are the data-protection plane (L5e, L6 insights).*

**Direction.** Mostly inbound: Agent 365 writes availability state into Teams and restricted-access and external-sharing controls into SharePoint, the sharing restriction defined at blueprint level.[^a365-spo] Agentic user instances land here — each carries its own Entra-backed agent identity, license, mailbox, OneDrive and Teams presence,[^a365-agent-details] and none can be provisioned without a valid, available license.[^a365-instances]
**Wiring and path.** **Teams apps** > **Manage apps** > **Move to unified app management**; SharePoint controls through the Agent 365 default policy template at activation; agent access insights built from Microsoft 365 unified audit logs.[^spo-agent-insights]
**Status.** Unified agent and app management: **GA** (2026-12-03). The Agent 365 SharePoint and Exchange integration pages carry no status label and are **thirteen months old** (2025-11-10, 2025-11-11).
**Propagation.** After availability unification, existing installations line up across the Teams and Microsoft 365 admin centers within 24 to 48 hours;[^teams-uam] the first SharePoint insights report takes 24 hours.[^spo-agent-insights] **Procedure.** None in Wave 0 or Wave 1: channels, agentic user instances and the move to unified app management belong to the agent-onboarding chapter (planned), which owns T-M.1 steps 28 and 30. Exchange has nothing published to write one from. **Test:** AT-M.22.

**Does not give you.**

- **An Exchange control design.** The Agent 365 Exchange Online integration page (2025-11-11) runs to under 1,200 characters of body text, naming three setting areas — **Mail flow controls**, **Global address list**, **Role and admin restrictions and delegation**[^a365-exchange] — and no role name, no UI path, no propagation window. Combined with `Mail.*` not being blocked for agents (CM B28), this is the thinnest connection here, and it covers mailboxes (gap M-G11). No acceptance test can confirm an Exchange control.
- A mailbox fact where a reader will look for it. The only statement that an agent instance gets a mailbox is on the agent details page, not the Exchange page (gap M-G17), so a reader planning mailbox governance never learns agents have mailboxes.
- An ethical wall inside an agent's knowledge. Information Barriers are not supported on embedded files, so anyone who can reach the agent sees answers grounded in that content[^a365-agent-details] (gap M-G18) — a compliance finding, not a feature note.

## Acceptance tests

Each test proves one connection and carries a **negative leg** — a second run designed to fail differently, so a pass says which component did the work. Respect the propagation window in the record each card names, not one figure for the page; reading too early is the commonest cause of a failed test. Most cards need two agents of the same type: the negative leg needs a control expected to keep working. M.7 has no test. Method: [Chapter 5](/guides/agent-365/acceptance-test-method).

**Restore and retention, for every card below.** Undo the control step, confirm the baseline answers again, and read the evidence before the T-M.2 retention expires: 30 days for Defender advanced hunting and Agent 365 observability, 28 for SharePoint insights, a fixed year for non-user Purview records.

| ID | Proves | Record | Benign baseline, control step, where to look | Negative or bypass leg | Lab status |
|---|---|---|---|---|---|
| AT-M.1 | An agent identity is a real directory object | M.1 | Create an agent from a blueprint; confirm a registry row and an agent identity under the blueprint principal | Count identities against agents — expect them to differ: one agent can hold several identities | Not yet run |
| AT-M.2 | Conditional Access reaches an agent identity | M.2 | Block one agent identity; wait out the token lifetime; have it request a **new** token for an Entra-protected resource. A second, unblocked identity must still get one | Call a **second**, API-key resource, not Entra-secured, shown answering before the block; expect it to still answer (CM B7). Then act through the agent's **user account** and expect success too | Not yet run |
| AT-M.3 | Agent risk feeds the block | M.3 | Confirm compromise on a test agent; wait a few hours; retry | A second agent at low risk keeps working | Not yet run |
| AT-M.4 | The MCP firewall enforces, not the client | M.4b | Confirm the forwarding profile has applied, deny one remote MCP server, call it from a managed device. An **allowed** server, same device, same window, must answer normally | Call the same server from an unmanaged device — expect it to answer. Without the baseline a refusal could equally be TLS inspection unconfigured, the profile unapplied or the server down | Not yet run |
| AT-M.5 | Inactivity disable is real and sponsors cannot undo it | M.5 | Confirm the default policy is enabled and no custom policy scopes the test identity, then leave it 90 days with no token issued — any token, including one from another card, resets the clock. A second identity still issuing tokens should survive day 90 | Have the sponsor try to re-enable it — expect to be refused | Not yet run |
| AT-M.6 | Vault access needs the data-plane role | M.6 | On an Azure RBAC permission model vault, grant `Key Vault Reader` only, wait the minutes M.6 states, then read a secret with the **agent identity's** token — expect failure | Grant `Key Vault Secrets User`, wait again, expect success. On an access-policy vault neither leg means anything | Not yet run |
| AT-M.7 | The Microsoft 365 app connector is fully selected | M.8 | **Before** fixing anything, record the `CloudAppEvents` row count over a fixed window; then at **Settings** > **Cloud Apps** > **App Connectors** confirm **Connected**, select every default option, choose **Connect** again, re-run the query | An unchanged count means the components were already complete, not a broken connector. `AgentsInfo` is a platform inventory, not a connector feed, so it cannot fail this card | Not yet run |
| AT-M.8 | Cloud app blocking runs through endpoint network protection | M.9 | Block a cloud app; confirm the block on a Windows device after two hours | Repeat over UDP on macOS — expect no block, because UDP is uncovered there | Not yet run |
| AT-M.9 | Local discovery depends on active-mode antivirus | M.10 | On an active-mode device, confirm an MCP server configuration appears | Repeat on a passive-mode device — expect extensions but no MCP data | Not yet run |
| AT-M.10 | Runtime protection in audit does not block | M.10b | Set `AiAgentProtection` to `Audit`; trigger a prompt-injection alert | Confirm the action still completed despite an alert saying blocked | Not yet run |
| AT-M.11 | Purview audits a tool call it cannot stop | M.11 | Have an agent call a tool; find the agent-to-tools record in **AI activities** | Write a DLP rule and confirm the tool call still happens (CM B14) | Not yet run |
| AT-M.12 | An agent table ingests into Sentinel | M.12 | Query `DeviceInfo`, on the connector's inclusion list, over the window and confirm rows; then query `AgentsInfo` after 120 minutes | Query a known-excluded vulnerability table — expect the same empty result. **Only a populated `DeviceInfo` makes an empty `AgentsInfo` mean anything**; without it the card is void | Not yet run |
| AT-M.13 | The local-agent block covers what you think | M.13 | Block Gemini CLI, the one Node.js–based agent the support table marks blockable; wait the 15-minute-to-8-hour Intune window, with the 24-hour discovery window ahead of it | Confirm a second Node.js–based agent is blocked too, then unblock the first and confirm the second unblocks with it (CM B19). With no second documented-blockable Node.js agent, this is untestable from the admin center; the baseline's firewall rules are the only evidence | Not yet run |
| AT-M.14 | A Security Copilot agent's identity is what you chose | M.14 | Grant the chosen identity its permissions **before** setup, then read it in **Edit agent** and confirm it is an Entra Agent ID | Show the sign-in log returning the agent's **own** records in the window, then none attributed to a human account. The empty half proves nothing without the populated half | Not yet run |
| AT-M.15 | The template rule misses identity-less agents | M.15 | Apply a template; confirm it covers agents that have an agent identity | Onboard an agent afterward; confirm it is uncovered, because applying a template is a one-time bulk operation | Not yet run |
| AT-M.16 | Work IQ policy applied, with no denial log | M.16 | Confirm a non-mutation tool (`ask` or `retrieve`) answers; deny it in policy; wait 24 hours; call it again and read the client-side refusal. Denying a mutation proves nothing — mutations are denied by default | Search the tenant for a denial record — expect to find none (gap M-G14) | Not yet run |
| AT-M.17 | A retention policy in an unmanaged environment is disabled | M.17 | Create one in an unmanaged environment; read its state | Enable Managed Environments; confirm the policy becomes active | Not yet run |
| AT-M.18 | Foundry enforces Entra state only after the cutoff | M.18 | Block the agent identity **in Entra** — not a Foundry disable, not an admin-center **Stop** — on an agent created after 2026-10-23 16:00 UTC; wait 10 minutes; call it | Repeat against an agent created before that minute — expect it to keep running (CM B8). A Foundry disable voids the leg; and a tenant starting now has no pre-cutoff agent, so the leg is unrunnable there | Not yet run |
| AT-M.19 | The gateway enforces on what reaches it | M.19 | On the AI Gateway tier, with a static allowed-tools list, call the tool through the gateway for a normal result; block it; call again, expecting HTTP 200 with `isError` true and a `_meta` denial of code `ToolNotAvailable`. A v2 tier tests server-level blocking (`403`) only | Call the same MCP server directly before and after the block. A refused direct call means the connectivity restriction is in place or the route is down — neither proves the gateway enforces (CM B1) | Not yet run |
| AT-M.20 | OTLP failures are distinguishable | M.20 | Post a span and read `results[].sinks` for `sent` | Post from an unconsented identity — expect `403`, not `200` with rejected spans | Not yet run |
| AT-M.21 | A Cloud PC keeps no state | M.21 | In the live session write a file, make an MCP call, read it back, record the `CPCA-` device name; release the Cloud PC; re-acquire, record the name again, look for the file | A different device name is inconclusive, not a pass: nothing documents re-acquiring the same machine. Whether the Intune device record survives is a separate assertion | Not yet run |
| AT-M.22 | SharePoint insights have a 28-day ceiling | M.22 | Run a 28-day agent access report, allowing 24 hours for the first before reading an empty report as failure | Request a 60-day window — expect it to be unavailable: 28 days is the longest on offer and older data has rolled off (gap M-G16) | Not yet run |

**Lab status for every test above: Not yet run.** These are procedures to run in your own tenant. Nothing here reports a result.

## Rollback and blast radius

Most connections here are reversible; the exceptions are worth naming before anyone starts. **Four are permanent:** Agent 365 terms acceptance, for which no rollback is documented ([Ch 12](/guides/agent-365/tenant-enablement-billing)); the Foundry network model (M.18); **Enable OTLP support** on Application Insights (M.20); and the AI Gateway's virtual network and subnet, fixed at creation.[^aigw-migrate] The tenant-level gateway consent is **not** on that list: it is tenant-wide, reaches future subscriptions, and whether it can be revoked is **(unclear)** — Microsoft documents no revocation path (M.19). **Two are expensive to reverse:** offboarding a Sentinel workspace needs a Microsoft support request (M.12), and moving to unified app management is effectively one-way (M.22).

**What the 2027-01-15 gateway rebuild breaks.** Role assignments scoped to the old resource ID do not reach the new one and must be re-created; applications and agents need the new runtime URL, a new runtime key or Entra identity, and the new MCP server endpoint; content safety policy is unsupported there.[^aigw-migrate] With the Agent 365 connection's survival unstated (M.19), the tool blocks may need re-making too.

**Two rollbacks do less than they appear to.** Unblocking a Node.js–based local agent unblocks every other Node.js–based agent on the device (M.13), so the rollback is wider than the change. And reversing a Foundry block does not end a legacy exception for an agent created before 2026-10-23 16:00 UTC (M.18): that agent was never under enforcement.

**Blast radius worth stating to a change board.** Foundry infrastructure actions affect every consumer of the resource, including users in other tenants.[^foundry-entra-admin] Selecting the Microsoft 365 Copilot DLP location disables every other location in that policy.[^pv-dlp-copilot] A baseline update replaces the previous version and leaves older profiles read-only.[^intune-openclaw]

## What this appendix does not cover

**Gaps found here that no Microsoft page states**, proposed for the correlation map. The IDs carry an `M-` prefix so they cannot be read as correlation-map numbers: the three source briefs proposed overlapping B- and Q- numbers with different meanings, and the map's own G, B and Q series are in use. Whoever maintains the map assigns the real IDs.

| Local ID | Gap |
|---|---|
| M-G1 | No Microsoft right-sizing control for agent permissions on Microsoft resources between Permissions Management's retirement and Dynamic permissions GA |
| M-G2 | Outbound SCIM does not provision agent identities, so group-plus-SCIM designs reach nothing |
| M-G3 | No agent-specific Key Vault documentation exists at all |
| M-G4 | No published retention figure for agent risk state |
| M-G5 | Dynamic agent risk changes the behavior of policies nobody edited |
| M-G6 | App governance documents no agent coverage, while the AI dashboard recommends enabling it |
| M-G7 | Retention, eDiscovery and communication compliance are marked supported with no agent-level documentation |
| M-G8 | The OpenClaw baseline ships WSL settings defaulted to *Enabled*, against its own stated purpose |
| M-G9 | Security Copilot's own agents are not documented as governed by Agent 365, from either side |
| M-G10 | The Dynamic Threat Detection Agent has no documented off switch and will consume SCUs at GA |
| M-G11 | The Exchange integration page names no role, path, identifier or propagation window |
| M-G12 | Power Platform tenant isolation does not mention agents at all |
| M-G13 | A developer's SDK configuration overrides an administrator's Foundry logging disablement |
| M-G14 | No tenant-side log of Work IQ policy denials |
| M-G15 | Researcher Computer Use screenshots are deletable by the subject |
| M-G16 | SharePoint agent access insights stop collecting after three months with no report |
| M-G17 | Mailbox provisioning for agent instances is documented only on the agent details page |
| M-G18 | Information Barriers are not supported on embedded files |

**Questions this appendix opens and cannot answer.** M-Q4, who can see **Enable app governance** status on the AI dashboard. M-Q5, where agent interaction data lives for retention when the agent has no mailbox. M-Q6, whether **A365 - Block OpenClaw** and the Intune baseline are one object. M-Q7, what covers a Mac fleet for local agents. M-Q8, who disables the conflicting Security Copilot tuning rule. M-Q9, whether Agent Builder drafts are counted but not viewable. M-Q10, whether the gateway connection survives the 2027-01-15 migration. M-Q11, what signal reveals an overridden Foundry logging disablement. Questions earlier drafts carried locally already have map numbers and are dropped: the agent-specific Conditional Access error code is CM Q2, token-lifetime-bounded propagation CM Q1.

**Open correlation-map items this appendix leaves open:** Q1, Q2, Q15, Q22, Q26, Q28, Q31, Q33, Q39, Q40, B6, B7, B9, B11, B14, B21, B22, B23, B24, B25, B26, B27, B30, B34. **Items it moves:** Q41 closes; Q16's reach half is answered, the rest open in Chapter 24; Q37 and B35 stay open in Chapter 11 pending the two-alert design; B8, B10, B19, B28 and B32 are confirmed.

**Deliberately out of scope.** Procedures, which belong to the chapters each record names; non-Microsoft gateways beyond the one supported connection; agent frameworks outside the Microsoft stack; and pricing. Ten cited pages predate 2025-12-10 — the oldest Permissions Management (2025-04-01) and Power Platform tenant isolation (2025-04-23), and the one that carries weight here the Agent 365 Exchange integration (2025-11-11); the front matter dates the rest. The Agent 365 SharePoint integration page (2025-11-10) is the same age and is not cited at all. Anything this appendix says about Exchange rests on documentation predating most of Agent 365 as it ships today.

## How this chapter was made

This appendix was researched and drafted with AI assistance from Microsoft pages read on 2026-12-10. Each product statement was checked against its cited page. The author reviews and approves each chapter before release.

## Sources

[^a365-3p-observability]: Microsoft Learn, "Monitor third-party agent activity in Microsoft Agent 365 (preview)" (last updated 2026-12-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/third-party-agent-observability>
[^a365-agent-actions]: Microsoft Learn, "Governance and lifecycle actions for agents available in Microsoft 365 admin center" (last updated 2026-09-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions>
[^a365-agent-management]: Microsoft Learn, "Agent management in Microsoft 365 admin center" (last updated 2026-12-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-365-overview>
[^a365-capabilities-entra]: Microsoft Learn, "Agent 365 capabilities in Microsoft Entra" (last updated 2026-05-12; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/capabilities-entra>
[^a365-data-residency]: Microsoft Learn, "Data handling, data residency, and compliance in Agent 365 observability" (last updated 2026-10-20; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance>
[^a365-agent-details]: Microsoft Learn, "Understand agent details in Microsoft 365 admin center" (last updated 2026-10-20; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-details>
[^a365-exchange]: Microsoft Learn, "Microsoft Agent 365 and Exchange Online integration" (last updated 2025-11-11; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/exchange-online-integration>
[^a365-tools-gateway]: Microsoft Learn, "Manage Tools Gateway" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/manage-tools-gateway>
[^a365-ignite]: Microsoft Tech Community, Microsoft 365 Copilot Blog, "Microsoft Agent 365 (Microsoft 365 Copilot Blog, Tech Community)" (posted 2026-11-17, last updated 2026-12-02; accessed 2026-12-10). <https://techcommunity.microsoft.com/blog/microsoft365copilotblog/microsoft-agent-365/4571753>
[^a365-instances]: Microsoft Learn, "Create agentic user instances" (last updated 2026-09-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/create-agentic-user-instances>
[^a365-local-agents]: Microsoft Learn, "Local agents in Microsoft 365 admin center (Preview)" (last updated 2026-09-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-local>
[^a365-direct-otel]: Microsoft Learn, "Integrate agent observability using direct OTel" (last updated 2026-12-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/developer/direct-open-telemetry-integration>
[^a365-policy-templates]: Microsoft Learn, "Policy templates" (last updated 2026-07-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/policy-template>
[^a365-registry]: Microsoft Learn, "Manage agent registry in Microsoft 365 admin center" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-registry-overview>
[^a365-security-overview]: Microsoft Learn, "Agent 365 security" (last updated 2026-11-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/security/security-for-ai/agent-365-security>
[^a365-settings]: Microsoft Learn, "Agent settings in Microsoft 365 admin center" (last updated 2026-09-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-settings>
[^a365-spo]: Microsoft, "Microsoft Agent 365 integration with SharePoint Online and OneDrive", Microsoft Learn, 2025-11-10. <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sharepoint-integration>
[^a365-activity-sync]: Microsoft Learn, "Agent activity sync to Azure Monitor overview (preview)" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/sync-agent-activity-azure-monitor>
[^a365-total-agents]: Microsoft Learn, "Understand the total agent count in Microsoft Agent 365" (last updated 2026-11-18; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/total-agent-count>
[^aigw-migrate]: Microsoft Learn, "Migrate from the AI Gateway tier in API Management" (last updated 2026-10-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/ai-gateway/ai-gateway-resource>
[^apim-agent365]: Microsoft Learn, "Govern tools with Microsoft Agent 365 and Azure API Management (preview)" (last updated 2026-09-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/api-management/agent-365>
[^entra-ca-agents]: Microsoft Learn, "Conditional Access for agents" (last updated 2026-07-31; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/agent-id>
[^entra-ca-autonomous]: Microsoft Learn, "Secure autonomous agents with Conditional Access" (last updated 2026-07-31; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-autonomous-agents>
[^ca-cae]: Microsoft Learn, "Continuous access evaluation" (last updated 2026-04-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/concept-continuous-access-evaluation>
[^entra-ca-target]: Microsoft Learn, "Target agent identities in Microsoft Entra Conditional Access policies" (last updated 2026-07-31; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/conditional-access/howto-target-agent-identities>
[^copilot-store]: Microsoft Learn, "Copilot agent store" (last updated 2026-12-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/copilot/manage/copilot-agent-store>
[^cs-agent-id]: Microsoft Learn, "Microsoft Entra Agent IDs for Copilot Studio agents" (last updated 2026-08-21; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities>
[^xdr-agent-detect]: Microsoft Learn, "Detect and investigate threats to AI agents using Microsoft Defender (Preview)" (last updated 2026-08-07; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection>
[^def-secai-overview]: Microsoft Learn, "Microsoft Defender security for AI" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/defender-security-for-ai>
[^defender-ai-get-started]: Microsoft Learn, "Enable security for AI agents using Microsoft Defender" (last updated 2026-10-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai>
[^dv-governance]: Microsoft Learn, "Dataverse governance policies" (last updated 2026-09-29; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/dataverse-governance-policies>
[^entra-agent-access-packages]: Microsoft Learn, "Access packages for Agent identities" (last updated 2026-05-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-access-packages>
[^entra-agent-users]: Microsoft Learn, "The agent's user account in Microsoft Entra Agent ID" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-users>
[^entra-assign-apps]: Microsoft Learn, "Assign apps to agent identities" (last updated 2025-11-19; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/assign-agent-identities-to-applications>
[^entra-authorization]: Microsoft Learn, "Authorization in Microsoft Entra Agent ID" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/authorization-agent-id>
[^entra-azure-services]: Microsoft Learn, "Call Azure services from your agent using .NET Azure SDK" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/call-api-azure-services>
[^entra-create-blueprint]: Microsoft Learn, "Create an agent identity blueprint" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/create-blueprint>
[^disable-agents]: Microsoft Learn, "Disable agent identities in your tenant" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/disable-agent-identities>
[^entra-error-codes]: Microsoft Learn, "Microsoft agent identity platform error codes" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/error-codes>
[^entra-fleet-provision]: Microsoft Learn, "Provision an agent fleet" (last updated 2026-11-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/aspnet-core-fleet-provision-agent-identities>
[^entra-inherit-concept]: Microsoft Learn, "Inheritable permissions and required resource access in Microsoft Entra Agent ID" (last updated 2026-04-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/concept-inheritable-permissions>
[^entra-agent-logs]: Microsoft, "Microsoft Entra Agent ID logs", Microsoft Learn, 2026-11-06. <https://learn.microsoft.com/en-us/entra/agent-id/sign-in-audit-logs-agents>
[^entra-manage-agents]: Microsoft Learn, "Manage agent identities in your organization" (last updated 2026-11-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/manage-agent-identities-admin>
[^entra-pm-overview]: Microsoft Learn, "Entra Permissions Management" (last updated 2025-04-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/permissions-management/overview>
[^entra-postgresql]: Microsoft Learn, "Access package assignment" (last updated 2026-10-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/govern-agent-access-azure-postgresql>
[^entra-registry-convergence]: Microsoft Learn, "Agent Registry convergence with Microsoft Agent 365" (last updated 2026-04-05; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/agent-registry-convergence>
[^entra-log-retention]: Microsoft Learn, "Microsoft Entra data retention" (last updated 2026-01-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/monitoring-health/reference-reports-data-retention>
[^entra-agentid-whats-new]: Microsoft Learn, "What's new in Microsoft Entra Agent ID" (last updated 2026-12-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id>
[^foundry-a365-integration]: Microsoft Learn, "Microsoft Agent 365 integration with Foundry" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/agent-365-integration>
[^foundry-a365-data]: Microsoft Learn, "Configure Agent 365 data collection for Microsoft Foundry" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-agent-365-data-collection>
[^foundry-entra-admin]: Microsoft Learn, "Manage Microsoft Foundry agent availability as an administrator" (last updated 2026-10-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin>
[^fdy-net-options]: Microsoft Learn, "Networking options for Foundry Agent Service" (last updated 2026-10-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/networking-options>
[^gsa-agent-discovery]: Microsoft Learn, "AI agent discovery in Global Secure Access (preview)" (last updated 2026-11-22; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/concept-ai-agent-discovery>
[^gsa-csa-howto]: Microsoft Learn, "Global Secure Access for Agents" (last updated 2025-11-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-secure-web-ai-gateway-agents>
[^gsa-genai-insights]: Microsoft Learn, "Generative AI Insights in Global Secure Access (preview)" (last updated 2026-06-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/concept-generative-ai-insights>
[^gsa-mcp-firewall]: Microsoft Learn, "Configure Global Secure Access MCP firewall to secure MCP traffic (preview)" (last updated 2026-08-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/how-to-configure-mcp-firewall>
[^gsa-roles]: Microsoft Learn, "Microsoft Global Secure Access built-in roles" (last updated 2026-03-13; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/global-secure-access/reference-role-based-permissions>
[^idg-agent-overview]: Microsoft Learn, "Governing Agent identities and access" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview>
[^idg-dynamic-permissions]: Microsoft Learn, "Microsoft Entra Dynamic permissions overview" (last updated 2026-11-19; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-governance/dynamic-permissions-overview>
[^idg-default-inactivity]: Microsoft Learn, "Microsoft Entra Agent ID default inactivity policy (preview)" (last updated 2026-10-13; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-governance/agent-default-inactivity-policy>
[^idg-lifecycle-policies]: Microsoft Learn, "Entra Agent ID lifecycle policies" (last updated 2026-10-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-governance/agent-lifecycle-policies>
[^idg-sponsor-tasks]: Microsoft Learn, "Agent identity sponsor tasks in Lifecycle Workflows" (last updated 2025-10-25; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-governance/agent-sponsor-tasks>
[^export-risk-data]: Microsoft Learn, "How To: Export risk data" (last updated 2025-09-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-protection/howto-export-risk-data>
[^entra-idp-agents]: Microsoft Learn, "Risky agents (preview)" (last updated 2026-12-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/id-protection/concept-risky-agents>
[^intune-in-development]: Microsoft Learn, "In development for Microsoft Intune" (last updated 2026-11-30; accessed 2026-12-10). <https://learn.microsoft.com/en-us/intune/whats-new/in-development>
[^intune-openclaw]: Microsoft Learn, "Local AI Agent Baseline - OpenClaw security baseline settings reference for Microsoft Intune" (last updated 2026-05-29; accessed 2026-12-10). <https://learn.microsoft.com/en-us/intune/device-security/security-baselines/ref-openclaw-settings>
[^intune-properties-catalog]: Microsoft Learn, "Properties catalog" (last updated 2026-07-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/intune/intune-service/configuration/properties-catalog>
[^xdr-isoc-retention]: Microsoft Learn, "Data ingestion, retention, and billing for ISOC in Microsoft Defender" (last updated 2026-11-24; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/integrated-security-operations-data-billing-retention>
[^kv-rbac]: Microsoft Learn, "Key Vault Azure RBAC" (last updated 2026-06-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-guide>
[^mda-appgov]: Microsoft Learn, "Manage app governance" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-cloud-apps/app-governance-manage-app-governance>
[^mda-appgov-start]: Microsoft Learn, "Get started with app governance" (last updated 2026-12-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-cloud-apps/app-governance-get-started>
[^mda-mde-integration]: Microsoft Learn, "Integrate Microsoft Defender for Endpoint with Microsoft Defender for Cloud Apps" (last updated 2026-07-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-cloud-apps/mde-integration>
[^mda-o365]: Microsoft Learn, "How Defender for Cloud Apps helps protect your Microsoft 365 environment" (last updated 2026-07-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-cloud-apps/protect-office-365>
[^mde-discover-local-agents]: Microsoft Learn, "Discover local AI agents with Microsoft Defender for Endpoint" (last updated 2026-11-02; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/discover-local-ai-agents>
[^mde-discovery-overview]: Microsoft Learn, "Local AI agent discovery with Microsoft Defender for Endpoint" (last updated 2026-11-02; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/local-agent-discovery-overview>
[^mde-runtime]: Microsoft Learn, "Set up AI agent runtime protection with Microsoft Defender for Endpoint (Preview)" (last updated 2026-11-20; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/configure-ai-agent-runtime-protection>
[^mde-runtime-overview]: Microsoft Learn, "AI agent runtime protection" (last updated 2026-11-20; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-runtime-protection-overview>
[^mde-support-matrix]: Microsoft Learn, "Microsoft Defender for Endpoint AI agent support matrix" (last updated 2026-11-12; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-endpoint/ai-agent-support-matrix>
[^mi-overview]: Microsoft Learn, "What is managed identities for Azure resources?" (last updated 2025-08-19; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview>
[^pp-agent-users]: Microsoft Learn, "Agent users in Power Platform" (last updated 2026-11-27; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/agent-users>
[^pp-managed-env]: Microsoft Learn, "Managed Environments overview" (last updated 2026-10-08; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/managed-environment-overview>
[^pp-tenant-isolation]: Microsoft Learn, "Cross-tenant inbound and outbound restrictions" (last updated 2025-04-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/power-platform/admin/cross-tenant-restrictions>
[^purview-a365]: Microsoft Learn, "Use Microsoft Purview to manage data security & compliance for Microsoft Agent 365" (last updated 2026-05-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/ai-agent-365>
[^pv-audit-activities]: Microsoft Learn, "Audit log activities" (last updated 2026-11-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/audit-log-activities>
[^pv-audit-overview]: Microsoft Learn, "Learn about auditing solutions in Microsoft Purview" (last updated 2026-05-18; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/audit-solutions-overview>
[^pv-dlp-copilot]: Microsoft Learn, "Learn about using Microsoft Purview Data Loss Prevention to protect interactions with Microsoft 365 Copilot, Copilot Chat, and Cowork" (last updated 2026-12-09; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about>
[^pv-dspm]: Microsoft Learn, "Data security posture management for AI" (last updated 2026-05-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about>
[^pv-irm-agents]: Microsoft Learn, "Monitoring agents in Insider Risk Management" (last updated 2026-08-04; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/insider-risk-management-monitoring-agents>
[^pv-retention-copilot]: Microsoft Learn, "Retention for Copilot" (last updated 2025-09-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/purview/retention-policies-copilot>
[^sec-dash-ai]: Microsoft Learn, "Security dashboard for AI" (last updated 2026-04-28; accessed 2026-12-10). <https://learn.microsoft.com/en-us/security/security-for-ai/security-dashboard-for-ai>
[^seccop-alert-triage]: Microsoft Learn, "Security Alert Triage Agent" (last updated 2026-11-18; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-alert-triage-agent>
[^seccop-defender-agents]: Microsoft Learn, "Security Copilot agents in Defender" (last updated 2026-11-12; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-copilot-agents-defender>
[^seccop-dtd-agent]: Microsoft Learn, "Dynamic Threat Detection Agent" (last updated 2025-12-22; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/dynamic-threat-detection-agent>
[^sentinel-connect-xdr]: Microsoft Learn, "Stream data from Microsoft Defender XDR to Microsoft Sentinel in the Azure portal" (last updated 2026-07-02; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/connect-microsoft-365-defender>
[^sentinel-lake-overview]: Microsoft Learn, "What is Microsoft Sentinel data lake?" (last updated 2025-08-11; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-overview>
[^sentinel-lake-onboarding]: Microsoft Learn, "Onboard to Microsoft Sentinel data lake and Microsoft Sentinel graph" (last updated 2026-07-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/datalake/sentinel-lake-onboarding>
[^sentinel-tiers]: Microsoft Learn, "Manage tables, tiers, and retention in Sentinel" (last updated 2026-07-02; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/manage-table-tiers-retention>
[^sentinel-whats-new]: Microsoft Learn, "What's new in Microsoft Sentinel" (last updated 2026-11-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/azure/sentinel/whats-new>
[^spo-agent-insights]: Microsoft Learn, "Insights on agent access" (last updated 2026-05-13; accessed 2026-12-10). <https://learn.microsoft.com/en-us/sharepoint/insights-on-agent-access>
[^teams-uam]: Microsoft Learn, "Unified agent and app management" (last updated 2026-12-03; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoftteams/uam-tac-mac>
[^w365-identity]: Microsoft Learn, "Windows 365 agent identity and security" (last updated 2026-05-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/windows-365/agents/identity-security>
[^w365-intune]: Microsoft Learn, "Device management for Cloud PCs for Agents" (last updated 2026-07-23; accessed 2026-12-10). <https://learn.microsoft.com/en-us/windows-365/agents/device-management-cloud-pcs-agents>
[^w365-lifecycle]: Microsoft Learn, "Agent session lifecycle" (last updated 2026-05-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/windows-365/agents/agent-session-lifecycle>
[^w365a-whatsnew]: Microsoft Learn, "What's new in Windows 365 for Agents" (last updated 2026-11-17; accessed 2026-12-10). <https://learn.microsoft.com/en-us/windows-365/agents/whats-new>
[^workiq-enable]: Microsoft Learn, "Enable your tenant for Work IQ" (last updated 2026-06-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/enable-work-iq>
[^workiq-mcp]: Microsoft Learn, "Work IQ MCP overview" (last updated 2026-11-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/overview>
[^workiq-policy]: Microsoft Learn, "Policy governance for Work IQ MCP" (last updated 2026-06-16; accessed 2026-12-10). <https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp>
[^def-posture]: Microsoft Learn, "Understand AI agent risk in Microsoft Defender" (last updated 2026-12-10; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-risk-assessment>
[^defender-rtp]: Microsoft Learn, "Protect AI agents in real time using Microsoft Defender" (last updated 2026-07-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection>
