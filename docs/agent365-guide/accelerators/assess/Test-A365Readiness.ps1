#Requires -Version 7.0
<#
.SYNOPSIS
    Check tenant enablement and billing prerequisites before Day 0. SCAFFOLD -- not implemented.

.DESCRIPTION
    Chapter 12's prerequisites fail quietly. A capacity that is provisioned but not assigned, a
    subscription in the wrong region, a billing owner nobody named: each of these produces a
    tenant that looks enabled and stops working at the first real load. This script is meant to
    read them before Day 0 rather than during it.

    Running it prints what it will read and what blocks each check.

    Planned checks:
      1. Agent service plans present in a subscribed SKU, and assigned to at least one user.
         Present is not assigned; the distinction is the subject of AT-11.1's leg zero.
      2. The enablement switch's state, and who last changed it.
      3. Capacity provisioned, its region, and whether its region matches the tenant's data
         residency commitment. A mismatch here is expensive to undo later.
      4. A named billing owner and a spending alert. Agent workloads bill on consumption, so an
         unowned subscription is a financial control gap, not a tidiness problem.
      5. Preview enrolments in force, with their dates, since a preview that lapses removes
         capability from a tenant that was depending on it.

.ROLE
    Read-only. Global Reader for the licensing checks; Billing Reader on the relevant
    subscription for checks 3 and 4.

.ACCESS
    Read. This script will never enable a tenant, assign a licence or change a capacity.
    Enablement is a deliberate human act with a cost attached and belongs in write/, which is
    empty at v0.9.

.CHAPTER
    12 (Tenant enablement and billing).

.NOTRUN
    Nothing in this repository has been run against a Microsoft 365 tenant, and this script is
    not implemented at all. It prints its plan and exits.

.LINK
    https://jatinmadan.com/guides/agent-365/tenant-enablement-billing
#>
[CmdletBinding()]
param()

Set-StrictMode -Version Latest

$plan = @(
    [pscustomobject]@{
        Check   = 'Agent service plans present and assigned'
        Reads   = 'subscribedSkus; users/{id}/licenseDetails'
        Status  = 'Implemented elsewhere'
        Blocker = 'None. Test-A365EvidencePipeline.ps1 already performs this check; it is listed here because Chapter 12 needs it before Chapter 11 does.'
        Test    = 'AT-11.1 leg zero'
    }
    [pscustomobject]@{
        Check   = 'Enablement switch state and last change'
        Reads   = 'The admin-centre enablement surface'
        Status  = 'Blocked'
        Blocker = 'No published programmatic read for the switch. The audit record naming the change is also unmapped: Microsoft maps no registry action to the admin-management activity names, which is gap B32.'
        Test    = ''
    }
    [pscustomobject]@{
        Check   = 'Capacity provisioned, region, residency match'
        Reads   = 'The capacity resource and the tenant data residency setting'
        Status  = 'Partially ready'
        Blocker = 'The capacity resource is readable. Whether a region satisfies a given residency commitment is a judgement this script should report, not decide.'
        Test    = ''
    }
    [pscustomobject]@{
        Check   = 'Named billing owner and spending alert'
        Reads   = 'Subscription role assignments; cost-management alert rules'
        Status  = 'Ready to implement'
        Blocker = 'None. Consumption billing makes an unowned subscription a control gap rather than an untidiness.'
        Test    = ''
    }
    [pscustomobject]@{
        Check   = 'Preview enrolments and their dates'
        Reads   = 'Not established'
        Status  = 'Blocked'
        Blocker = 'No published read. Track these by hand in the deadline register until one exists; a lapsed preview removes capability from a tenant that was depending on it.'
        Test    = ''
    }
)

Write-Warning 'Not implemented. This is a scaffold; it reads nothing and returns no result.'

$plan

# Exit 2 means "did not run", which is different from 0 (ran, found nothing) and from 1 (ran,
# found a problem). A scaffold that exited 0 would read as a clean assessment.
exit 2
