#Requires -Version 7.0
<#
.SYNOPSIS
    Inventory what agents are permitted to reach, and how they got it. SCAFFOLD -- not implemented.

.DESCRIPTION
    Chapter 19's distinction is between a permission an agent was granted and a permission an
    agent can exercise. They diverge in both directions: a consented scope the agent never uses
    is standing risk, and a resource the agent reaches through a tool it was given is access the
    permission inventory does not show.

    Running it prints what it will read and what blocks each check.

    Planned checks:
      1. Delegated and application permissions consented for each agent identity, with the
         consent type and who granted it. Tenant-wide admin consent and per-user consent are
         different findings.
      2. Permissions granted and never exercised in the window, which is the list worth
         shortening first.
      3. Access packages that include agent identities, their approval requirements and their
         expiry. A package with no expiry is a permanent grant with a review attached.
      4. Tool-reachable resources per agent, which is access by another route: a gateway-approved
         tool reaches whatever its backend reaches, under whatever identity the gateway presents.
      5. Permissions that changed since the last run, which is the only check here worth running
         on a schedule rather than once.

.ROLE
    Read-only. Directory.Read.All and a consent-reading role; Identity Governance reader for
    check 3.

.ACCESS
    Read. This script will never grant, revoke or modify a consent, and will never alter an
    access package. Revocation is a deliberate human act with a blast radius and belongs in
    write/, which is empty at v0.9.

.CHAPTER
    19 (Permissions, consent and access packages). Supports AT-19.1 and AT-24.5.

.NOTRUN
    Nothing in this repository has been run against a Microsoft 365 tenant, and this script is
    not implemented at all. It prints its plan and exits.

.LINK
    https://jatinmadan.com/guides/agent-365/permissions-consent-access-packages
#>
[CmdletBinding()]
param()

Set-StrictMode -Version Latest

$plan = @(
    [pscustomobject]@{
        Check   = 'Consented permissions per agent identity, with consent type'
        Reads   = 'oauth2PermissionGrants; appRoleAssignments'
        Status  = 'Ready to implement'
        Blocker = 'None. Both are documented reads. Keep tenant-wide admin consent separate from per-user consent in the output: they have different blast radii and different owners.'
        Test    = 'AT-19.1'
    }
    [pscustomobject]@{
        Check   = 'Granted but never exercised in the window'
        Reads   = 'The grants above, joined to sign-in events by resource'
        Status  = 'Partially ready'
        Blocker = 'The join is sound but the window is short: the sign-in evidence expires on its own schedule, so "never exercised" means "not exercised in the window that is still readable". Say which window, every time.'
        Test    = 'AT-19.1'
    }
    [pscustomobject]@{
        Check   = 'Access packages including agent identities'
        Reads   = 'Entitlement management access packages and their policies'
        Status  = 'Partially ready'
        Blocker = 'Access packages are readable. Whether an agent identity can be a subject of one, and how it appears if so, is not settled in the published material.'
        Test    = ''
    }
    [pscustomobject]@{
        Check   = 'Tool-reachable resources per agent'
        Reads   = 'The agent registry; gateway tool resources'
        Status  = 'Blocked'
        Blocker = 'The identity a tooling gateway presents to a backend server is not published, which is gap Q14. Without it, nothing can say what a tool-mediated call is authorised as -- so this inventory cannot be completed from the permission side at all.'
        Test    = 'AT-24.5'
    }
    [pscustomobject]@{
        Check   = 'Permissions changed since the last run'
        Reads   = 'A stored prior run, compared to the current state'
        Status  = 'Ready to implement'
        Blocker = 'None, and this is the one here worth scheduling. It needs the prior run on disk; treat a missing baseline as "cannot compare", not as "nothing changed".'
        Test    = ''
    }
)

Write-Warning 'Not implemented. This is a scaffold; it reads nothing and returns no inventory.'

$plan

# Exit 2 means "did not run", which is different from 0 (ran, found nothing) and from 1 (ran,
# found a problem). A scaffold that exited 0 would read as a clean assessment.
exit 2
