#Requires -Version 7.0
<#
.SYNOPSIS
    Find every route by which an agent can come into existence. SCAFFOLD -- not implemented.

.DESCRIPTION
    Governance applied to one creation channel is governance applied to one creation channel.
    Chapter 10's question is not "who is an administrator" but "how many ways can an agent appear
    in this tenant, and which of them pass through a review". A channel nobody listed is a channel
    nobody governs.

    Running it prints what it will read and what blocks each check.

    Planned checks:
      1. Who holds the roles that can create or publish an agent, and which of those roles are
         assigned permanently rather than activated on request.
      2. Whether makers outside those roles can create agents through the authoring surfaces,
         and what the tenant-level setting for that currently is.
      3. Agents created in the last ninety days grouped by platform, which reveals channels the
         role inventory does not: an agent that arrived from a connected platform was not created
         by anyone holding a role in this tenant.
      4. Blueprints that can mint identities, and who can use them. A blueprint is a creation
         channel with forward reach, since a policy targeting it also covers identities created
         later.
      5. Self-service and trial paths that bypass the above entirely.

.ROLE
    Read-only. Global Reader plus a Privileged Role Administrator read, or Privileged Identity
    Management reader for the eligibility half of check 1.

.ACCESS
    Read. This script will never change a role assignment or a tenant setting.

.CHAPTER
    10 (Admin roles and privileged access), with Chapter 19 for what a created agent can then
    reach.

.NOTRUN
    Nothing in this repository has been run against a Microsoft 365 tenant, and this script is
    not implemented at all. It prints its plan and exits.

.LINK
    https://jatinmadan.com/guides/agent-365/admin-roles-privileged-access
#>
[CmdletBinding()]
param()

Set-StrictMode -Version Latest

$plan = @(
    [pscustomobject]@{
        Check   = 'Role holders, permanent versus eligible'
        Reads   = 'Directory role assignments; Privileged Identity Management eligibility'
        Status  = 'Ready to implement'
        Blocker = 'None. Report the two separately: a permanent assignment and an activatable one are different risks, and collapsing them hides the finding.'
        Test    = 'AT-10.1'
    }
    [pscustomobject]@{
        Check   = 'Maker creation allowed outside those roles'
        Reads   = 'The tenant-level authoring setting'
        Status  = 'Blocked'
        Blocker = 'No published programmatic read for the setting that governs this.'
        Test    = 'AT-10.2'
    }
    [pscustomobject]@{
        Check   = 'Agents created in the last ninety days by platform'
        Reads   = 'The agent registry'
        Status  = 'Partially ready'
        Blocker = 'The registry exposes a creation timestamp. It is held thirty days in the hunting table, so a ninety-day window needs an exported history -- which most tenants will not have on the first run. Report the window actually covered rather than the window requested.'
        Test    = 'AT-10.2'
    }
    [pscustomobject]@{
        Check   = 'Blueprints and who can use them'
        Reads   = 'The blueprint objects; their own permissions'
        Status  = 'Blocked'
        Blocker = 'The permission model for using a blueprint is not published in a form a script can read. The forward-reach property is the reason to care: a blueprint is a standing grant to create identities.'
        Test    = ''
    }
    [pscustomobject]@{
        Check   = 'Self-service and trial paths'
        Reads   = 'Self-service purchase and trial settings'
        Status  = 'Partially ready'
        Blocker = 'Self-service purchase settings are readable through the commerce surface. Whether a trial can introduce an agent-creating capability is a product question that changes with the product.'
        Test    = ''
    }
)

Write-Warning 'Not implemented. This is a scaffold; it reads nothing and returns no inventory.'

$plan

# Exit 2 means "did not run", which is different from 0 (ran, found nothing) and from 1 (ran,
# found a problem). A scaffold that exited 0 would read as a clean assessment.
exit 2
