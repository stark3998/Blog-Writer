#Requires -Version 7.0
<#
.SYNOPSIS
    Inventory MCP servers and the gateways in front of them. SCAFFOLD -- not implemented.

.DESCRIPTION
    Chapter 24's finding is that a gateway refuses what passes through it and nothing else. The
    inventory that matters is therefore not "which servers are registered" but "which servers can
    also be reached directly", and the second half of that question cannot be answered from the
    gateway's own configuration.

    This script is meant to list registered MCP servers, their approval state, the gateway in
    front of each, and whether the managed block policy is still first in the policy document --
    the thing a pipeline run can silently remove.

    Planned checks:
      1. Registered MCP servers with approval state and the gateway bound to each.
      2. Whether the managed block policy is present and first in each gateway's inbound policy.
         A pipeline that redeploys the policy document from source control may remove it while
         the registry still shows the server as Blocked.
      3. Tool resources per server, which can be added or renamed without recreating the server
         and are not re-evaluated after approval.
      4. Backend URLs reachable without traversing the gateway. This is the one that matters and
         the one no API answers: it is a network question, not a configuration question.
      5. Standing grants held by the gateway's own identity, and recent policy writes attributed
         to it rather than to the administrator who chose Block.

.ROLE
    Read-only. Reader on each API Management resource, plus whatever role reads the agent
    registry. Check 5 additionally needs read access to the Azure Activity Log at a scope that
    covers every in-scope gateway.

.ACCESS
    Read. This script will never block, unblock or alter a policy document.

.CHAPTER
    24 (Tool gateways). Serves AT-24.1, AT-24.4 and AT-24.5.

.NOTRUN
    Nothing in this repository has been run against a Microsoft 365 tenant, and this script is
    not implemented at all. It prints its plan and exits.

.LINK
    https://jatinmadan.com/guides/agent-365/tool-gateways
#>
[CmdletBinding()]
param()

Set-StrictMode -Version Latest

$plan = @(
    [pscustomobject]@{
        Check   = 'Registered MCP servers and approval state'
        Reads   = 'The agent registry; API Management MCP server resources'
        Status  = 'Partially ready'
        Blocker = 'The API Management side is documented. Whether the registry exposes approval state programmatically is not.'
        Test    = 'AT-24.1'
    }
    [pscustomobject]@{
        Check   = 'Managed block policy present and first'
        Reads   = 'The policy document on each API Management MCP server'
        Status  = 'Ready to implement'
        Blocker = 'None. The document is readable. The check is positional: present but not first is a different finding from absent, and both differ from a registry that still shows Blocked.'
        Test    = 'AT-24.4'
    }
    [pscustomobject]@{
        Check   = 'Tool resources per server'
        Reads   = 'API Management MCP tool sub-resources'
        Status  = 'Ready to implement'
        Blocker = 'None. Worth running on a schedule: tools can change after approval and tools/list is not re-evaluated.'
        Test    = 'AT-24.1'
    }
    [pscustomobject]@{
        Check   = 'Backends reachable without the gateway'
        Reads   = 'Nothing. This is a network reachability question.'
        Status  = 'Out of scope for any read-only inventory'
        Blocker = 'No API answers it. A gateway cannot refuse a request it never receives, so this has to be established from the network side -- which is gap B1, and is why AT-24.1 carries a bypass leg expected to succeed.'
        Test    = 'AT-24.1'
    }
    [pscustomobject]@{
        Check   = 'Standing grants and attributed policy writes'
        Reads   = 'Azure Activity Log at management group or tenant root'
        Status  = 'Ready to implement'
        Blocker = 'None, but note what it will show: a block is attributed to the platform app-only identity, not to the administrator who chose Block. That is the finding, not a defect in the query.'
        Test    = 'AT-24.5'
    }
)

Write-Warning 'Not implemented. This is a scaffold; it reads nothing and returns no inventory.'

$plan

# Exit 2 means "did not run", which is different from 0 (ran, found nothing) and from 1 (ran,
# found a problem). A scaffold that exited 0 would read as a clean assessment.
exit 2
