#Requires -Version 7.0
<#
.SYNOPSIS
    Check device, network and Azure foundations for agent workloads. SCAFFOLD -- not implemented.

.DESCRIPTION
    Chapter 13's foundations decide whether later controls can apply at all. A Conditional Access
    policy with a device condition cannot evaluate an agent that has no device; an endpoint that
    is not onboarded produces no telemetry for a control to be proven against. This script is
    meant to establish which of those foundations are in place before anyone writes a policy that
    assumes them.

    Running it prints what it will read and what blocks each check.

    Planned checks:
      1. Cloud PC for Agents provisioning state and Intune enrolment, per agent user.
      2. Endpoints onboarded to Defender, and which agent workloads run on an endpoint at all --
         the distinction that makes the execution-environment condition exclude cloud agents
         rather than block them.
      3. Required network egress reachable, read from the published endpoint list. Report what
         the list says and what the host can reach; do not report a firewall's configuration,
         which this script cannot see.
      4. Azure foundations for the observability path: workspace present, retention above thirty
         days, and the role assignment the trace exporter needs.
      5. Private networking in use, noting that guidance here has reversed before and should be
         re-read rather than remembered.

.ROLE
    Read-only. Intune and Defender reader roles for checks 1 and 2; Reader on the workspace and
    its resource group for check 4.

.ACCESS
    Read. This script will never enrol a device, onboard an endpoint or change a network rule.

.CHAPTER
    13 (Device, network and Azure foundations). Supports AT-21.5 and AT-11.4.

.NOTRUN
    Nothing in this repository has been run against a Microsoft 365 tenant, and this script is
    not implemented at all. It prints its plan and exits.

.LINK
    https://jatinmadan.com/guides/agent-365/device-network-azure-foundations
#>
[CmdletBinding()]
param()

Set-StrictMode -Version Latest

$plan = @(
    [pscustomobject]@{
        Check   = 'Cloud PC for Agents provisioning and Intune enrolment'
        Reads   = 'Intune managed devices; the Cloud PC provisioning surface'
        Status  = 'Partially ready'
        Blocker = 'Managed devices are readable. Which of them is a Cloud PC for Agents, as opposed to an ordinary Cloud PC, is not published as a property.'
        Test    = 'AT-21.5'
    }
    [pscustomobject]@{
        Check   = 'Endpoints onboarded, and which agents run on one'
        Reads   = 'Defender device inventory; the agent registry'
        Status  = 'Partially ready'
        Blocker = 'Both sides are readable; the join is not. An agent with no endpoint is the normal case, not an error, and a report that treats it as one will be ignored.'
        Test    = 'AT-21.5'
    }
    [pscustomobject]@{
        Check   = 'Required network egress reachable'
        Reads   = "The published endpoint list; this host's own connectivity"
        Status  = 'Ready to implement'
        Blocker = 'None, with one caveat worth stating in the output: a reachability test from the machine running the script says nothing about reachability from where the agent runs.'
        Test    = ''
    }
    [pscustomobject]@{
        Check   = 'Workspace present, retention above thirty days, exporter role assigned'
        Reads   = 'The Log Analytics workspace; role assignments on it'
        Status  = 'Ready to implement'
        Blocker = 'None. Note the ordering trap: retention must be raised BEFORE the traced run, and cannot be applied retroactively. A workspace at ninety days today proves nothing about a run from last month.'
        Test    = 'AT-11.4'
    }
    [pscustomobject]@{
        Check   = 'Private networking in use'
        Reads   = 'Private endpoint and firewall resources on the relevant services'
        Status  = 'Ready to implement'
        Blocker = 'None, but re-read the current guidance rather than relying on this check alone: the published recommendation on firewall configuration for the observability path has reversed at least once.'
        Test    = ''
    }
)

Write-Warning 'Not implemented. This is a scaffold; it reads nothing and returns no result.'

$plan

# Exit 2 means "did not run", which is different from 0 (ran, found nothing) and from 1 (ran,
# found a problem). A scaffold that exited 0 would read as a clean assessment.
exit 2
