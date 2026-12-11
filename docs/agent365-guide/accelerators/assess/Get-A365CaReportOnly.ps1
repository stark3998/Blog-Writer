#Requires -Version 7.0
<#
.SYNOPSIS
    Inventory Conditional Access policies by how they reach agents. SCAFFOLD -- not implemented.

.DESCRIPTION
    Chapter 21's most expensive assumption is that a policy targeting All users protects an agent
    user account. It does not. This script is meant to find every policy whose assignment implies
    agent coverage it does not have, and to list which policies are still at Report-only.

    It is a scaffold. The structure, the roles and the checks are settled; the Graph property
    names for agent-scoped assignments are not, and writing them from guesswork would produce an
    inventory that looks authoritative and is wrong. Running it prints what it will read.

    Planned checks:
      1. Every policy at Report-only, with how long it has been there. A policy parked at
         Report-only for months is a decision nobody made.
      2. Policies assigned to All users, flagged where a control narrative claims agent coverage.
      3. Policies using the agent-user assignment, which is the one that reaches agent users.
      4. Policies assigned to a blueprint, whose forward reach covers identities created later.
      5. Group-based exclusions on agent-user policies, which are inert: agent user accounts hold
         real group membership that Conditional Access does not honour.
      6. Policies with the execution-environment condition, which excludes cloud agents rather
         than blocking them.

.ROLE
    Read-only. Global Reader, or Security Reader, or Conditional Access Administrator.

.ACCESS
    Read. This script will never change a policy. Moving a policy out of Report-only is a
    deliberate human act and belongs in write/, which is empty at v0.9.

.CHAPTER
    21 (Conditional Access and kill switches). Serves AT-21.1, AT-21.3, AT-21.4 and AT-21.5.

.NOTRUN
    Nothing in this repository has been run against a Microsoft 365 tenant, and this script is
    not implemented at all. It prints its plan and exits.

.LINK
    https://jatinmadan.com/guides/agent-365/conditional-access-kill-switches
#>
[CmdletBinding()]
param()

Set-StrictMode -Version Latest

$plan = @(
    [pscustomobject]@{
        Check    = 'Policies at Report-only, with age'
        Reads    = 'identity/conditionalAccess/policies'
        Status   = 'Ready to implement'
        Blocker  = 'None. state and modifiedDateTime are documented.'
        Test     = 'AT-21.1'
    }
    [pscustomobject]@{
        Check    = 'Policies assigned to All users'
        Reads    = 'identity/conditionalAccess/policies'
        Status   = 'Ready to implement'
        Blocker  = 'None, but the finding is advisory: this script cannot read a control narrative and so cannot know which policies were believed to cover agents.'
        Test     = 'AT-21.3'
    }
    [pscustomobject]@{
        Check    = 'Policies using the agent-user assignment'
        Reads    = 'identity/conditionalAccess/policies'
        Status   = 'Blocked'
        Blocker  = 'The property that distinguishes an agent-user assignment from a user assignment is not published. Guessing it would produce a confident, wrong inventory.'
        Test     = 'AT-21.3'
    }
    [pscustomobject]@{
        Check    = 'Policies targeting a blueprint'
        Reads    = 'identity/conditionalAccess/policies'
        Status   = 'Blocked'
        Blocker  = 'Same gap. Blueprint targeting reaches identities that do not exist yet, so a wrong reading here understates future coverage as well as present coverage.'
        Test     = 'AT-21.3'
    }
    [pscustomobject]@{
        Check    = 'Group exclusions on agent-user policies'
        Reads    = 'identity/conditionalAccess/policies, groups'
        Status   = 'Blocked'
        Blocker  = 'Depends on check 3. The finding itself is settled: group membership is real in the directory and inert in Conditional Access.'
        Test     = 'AT-21.4'
    }
    [pscustomobject]@{
        Check    = 'Execution-environment condition in use'
        Reads    = 'identity/conditionalAccess/policies'
        Status   = 'Blocked'
        Blocker  = 'The condition name in the policy object is not published. Note that it excludes cloud agents rather than blocking them, so its absence is not a safe default.'
        Test     = 'AT-21.5'
    }
)

Write-Warning 'Not implemented. This is a scaffold; it reads nothing and returns no inventory.'

$plan

# Exit 2 means "did not run", which is different from 0 (ran, found nothing) and from 1 (ran,
# found a problem). A scaffold that exited 0 would read as a clean assessment.
exit 2
