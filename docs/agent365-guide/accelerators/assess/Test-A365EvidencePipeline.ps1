#Requires -Version 7.0
<#
.SYNOPSIS
    Check the preconditions that decide whether Agent 365 evidence can exist at all.

.DESCRIPTION
    Chapter 11 opens with a trap: the observability endpoint answers 200 OK while every span is
    rejected, because the licence is present as a SKU but not assigned to a user. A pipeline can
    look healthy end to end and still be writing nothing. This script checks the preconditions
    that produce that failure, and the others like it, before anyone runs an acceptance test
    against them.

    It reports four outcomes, and the difference between the last two is the point of the script:

      Pass      The precondition holds.
      Fail      The precondition does not hold. Fix it before running any Chapter 11 test.
      NoAccess  The check could not be read with the permissions this session has. NOT a Fail.
      Unknown   Microsoft does not document a way to read this, so no tool can check it.

    Conflating NoAccess with Fail is how an assessment invents findings; conflating it with Pass
    is how one misses them. Both are wrong, so both are named.

.ROLE
    Read-only. Global Reader, or Security Reader plus a licence-reading role, is sufficient for
    the Graph checks. No role is needed for the local checks.

.ACCESS
    Read. This script never writes to a tenant, never changes configuration, and calls no
    mutating Graph operation. It can be run against production.

.CHAPTER
    11 (Evidence, logging, audit and retention). Serves the leg-zero checks for AT-11.1, AT-11.2,
    AT-11.3 and AT-11.4.

.NOTRUN
    Nothing in this repository has been run against a Microsoft 365 tenant. The checks are
    written from Microsoft's published documentation. Expect to correct the Graph property names
    on first contact with a real tenant, and treat a surprising result as a bug here before
    treating it as a finding there.

.PARAMETER AgentUserPrincipalName
    A user who should hold an assigned Agent 365 or Microsoft 365 E7 licence. Without this the
    licence check reports Unknown rather than guessing which user to look at.

.PARAMETER AsJson
    Emit JSON instead of objects, for piping into a report.

.EXAMPLE
    Connect-MgGraph -Scopes 'Organization.Read.All','User.Read.All','Directory.Read.All'
    ./Test-A365EvidencePipeline.ps1 -AgentUserPrincipalName 'agent-operator@contoso.com'

.LINK
    https://jatinmadan.com/guides/agent-365/evidence-logging-audit-retention
#>
[CmdletBinding()]
param(
    [string] $AgentUserPrincipalName,
    [switch] $AsJson
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

# Service plan names that carry the agent observability entitlement, by name only. The guide
# records service principals and service plans by name and never by identifier, so that nothing
# here has to be redacted before it is shared.
$script:AgentServicePlanNames = @(
    'Microsoft_365_Copilot'
    'Agent_365'
    'MICROSOFT_365_E7'
)

function New-CheckResult {
    param(
        [Parameter(Mandatory)] [string] $Check,
        [Parameter(Mandatory)] [ValidateSet('Pass', 'Fail', 'NoAccess', 'Unknown', 'Skipped')]
        [string] $Result,
        [string] $Detail = '',
        [string] $Chapter = '11',
        [string] $Test = '',
        [string] $Source = ''
    )
    [pscustomobject]@{
        Check   = $Check
        Result  = $Result
        Detail  = $Detail
        Chapter = $Chapter
        Test    = $Test
        Source  = $Source
    }
}

function Test-GraphConnection {
    if (-not (Get-Command -Name 'Get-MgContext' -ErrorAction SilentlyContinue)) {
        return New-CheckResult -Check 'Graph module present' -Result 'Fail' `
            -Detail 'Microsoft.Graph.Authentication is not installed. Install-Module Microsoft.Graph.' `
            -Test 'leg zero'
    }
    $context = Get-MgContext -ErrorAction SilentlyContinue
    if (-not $context) {
        return New-CheckResult -Check 'Graph connection' -Result 'NoAccess' `
            -Detail 'Not connected. Run Connect-MgGraph with at least Organization.Read.All and User.Read.All, then re-run.' `
            -Test 'leg zero'
    }
    New-CheckResult -Check 'Graph connection' -Result 'Pass' `
        -Detail ("Connected as {0} with scopes: {1}" -f $context.Account, ($context.Scopes -join ', ')) `
        -Test 'leg zero'
}

function Test-LicenceAssigned {
    param([string] $UserPrincipalName)

    if (-not $UserPrincipalName) {
        return New-CheckResult -Check 'Agent licence assigned to a user' -Result 'Unknown' `
            -Detail 'No -AgentUserPrincipalName was given, so there is no user to check. This is the precondition whose failure produces 200 OK with every span rejected.' `
            -Test 'AT-11.1 leg zero' `
            -Source 'https://learn.microsoft.com/en-us/microsoft-365/agent-365/observability-concepts'
    }

    try {
        $licences = Get-MgUserLicenseDetail -UserId $UserPrincipalName -ErrorAction Stop
    }
    catch {
        return New-CheckResult -Check 'Agent licence assigned to a user' -Result 'NoAccess' `
            -Detail ("Could not read licence details for {0}: {1}. This is not evidence that the licence is missing." -f $UserPrincipalName, $_.Exception.Message) `
            -Test 'AT-11.1 leg zero'
    }

    $plans = @()
    foreach ($licence in $licences) {
        foreach ($plan in $licence.ServicePlans) {
            if ($plan.ProvisioningStatus -eq 'Success') { $plans += $plan.ServicePlanName }
        }
    }
    $matched = $plans | Where-Object { $script:AgentServicePlanNames -contains $_ }

    if ($matched) {
        return New-CheckResult -Check 'Agent licence assigned to a user' -Result 'Pass' `
            -Detail ("{0} has an assigned, provisioned plan: {1}" -f $UserPrincipalName, ($matched -join ', ')) `
            -Test 'AT-11.1 leg zero'
    }

    New-CheckResult -Check 'Agent licence assigned to a user' -Result 'Fail' `
        -Detail ("{0} holds no provisioned agent service plan. A SKU present in the tenant but not assigned to a user produces 200 OK from the observability endpoint with every span rejected as tenant_not_licensed, which is why this check runs before any Chapter 11 test." -f $UserPrincipalName) `
        -Test 'AT-11.1 leg zero' `
        -Source 'https://learn.microsoft.com/en-us/microsoft-365/agent-365/observability-concepts'
}

function Test-TenantHasAgentSku {
    try {
        $skus = Get-MgSubscribedSku -ErrorAction Stop
    }
    catch {
        return New-CheckResult -Check 'Agent SKU present in the tenant' -Result 'NoAccess' `
            -Detail ("Could not read subscribed SKUs: {0}" -f $_.Exception.Message)
    }

    $plans = @()
    foreach ($sku in $skus) {
        foreach ($plan in $sku.ServicePlans) { $plans += $plan.ServicePlanName }
    }
    $matched = $plans | Where-Object { $script:AgentServicePlanNames -contains $_ } | Select-Object -Unique

    if ($matched) {
        return New-CheckResult -Check 'Agent SKU present in the tenant' -Result 'Pass' `
            -Detail ("Present: {0}. Present is not assigned -- see the licence check." -f ($matched -join ', '))
    }
    New-CheckResult -Check 'Agent SKU present in the tenant' -Result 'Fail' `
        -Detail 'No agent service plan appears in any subscribed SKU.'
}

function Test-AuditLogIngestion {
    # Purview unified auditing is the source the Defender connector draws on. Microsoft documents
    # the administrative surface, not a Graph property that reports the switch, so a script cannot
    # read it without Exchange Online. Say so rather than guess.
    if (Get-Command -Name 'Get-AdminAuditLogConfig' -ErrorAction SilentlyContinue) {
        try {
            $config = Get-AdminAuditLogConfig -ErrorAction Stop
            $enabled = $config.UnifiedAuditLogIngestionEnabled
            if ($enabled) {
                return New-CheckResult -Check 'Purview unified audit ingestion' -Result 'Pass' `
                    -Detail 'UnifiedAuditLogIngestionEnabled is true.' -Test 'AT-11.1'
            }
            return New-CheckResult -Check 'Purview unified audit ingestion' -Result 'Fail' `
                -Detail 'UnifiedAuditLogIngestionEnabled is false. The Defender connector has no source, and turning it off later removes auditing data from audit search, the Management Activity API and Microsoft Sentinel at once.' `
                -Test 'AT-11.1' `
                -Source 'https://learn.microsoft.com/en-us/purview/audit-log-enable-disable'
        }
        catch {
            return New-CheckResult -Check 'Purview unified audit ingestion' -Result 'NoAccess' `
                -Detail ("Exchange Online cmdlet present but the read failed: {0}" -f $_.Exception.Message) `
                -Test 'AT-11.1'
        }
    }
    New-CheckResult -Check 'Purview unified audit ingestion' -Result 'NoAccess' `
        -Detail 'Exchange Online Management is not connected, and Microsoft documents no Graph property that reports this switch. Connect-ExchangeOnline and re-run, or check it in the portal.' `
        -Test 'AT-11.1'
}

function Test-DefenderConnectorStatus {
    # No published Graph or PowerShell surface reports the Defender app connector's state. This is
    # a real gap, and reporting Unknown is the only honest result: a tool that returned Pass here
    # would be guessing, and a tool that returned Fail would be inventing a finding.
    New-CheckResult -Check 'Defender app connector connected' -Result 'Unknown' `
        -Detail 'Microsoft publishes no programmatic read for the Microsoft 365 app connector state or its three components. Check it at Settings > Cloud apps > App Connectors and record the result by hand on the AT-11.1 card.' `
        -Test 'AT-11.1' `
        -Source 'https://learn.microsoft.com/en-us/defender-xdr/security-for-ai-get-started'
}

function Test-DiagnosticSettingsReachable {
    New-CheckResult -Check 'Entra diagnostic settings export the five categories' -Result 'Unknown' `
        -Detail 'Reading diagnostic settings needs an Azure Resource Manager session rather than Graph, and which workspace table receives agent sign-ins is undocumented (B31). AT-11.2 exists to discover the row shape; this script cannot anticipate it.' `
        -Test 'AT-11.2'
}

function Test-RetentionAwareness {
    New-CheckResult -Check 'Thirty-day stores identified' -Result 'Unknown' `
        -Detail 'AgentsInfo and CloudAppEvents are held 30 days, and AgentsInfo is excluded from the 90-day benefit. Whether AgentsInfo can be retained outside Defender XDR at all is AT-11.3 leg zero, and it is not readable from here. Export evidence before relying on it.' `
        -Test 'AT-11.3'
}

# ---------------------------------------------------------------------------------------------

$results = [System.Collections.Generic.List[object]]::new()

$connection = Test-GraphConnection
$results.Add($connection)

if ($connection.Result -eq 'Pass') {
    $results.Add((Test-TenantHasAgentSku))
    $results.Add((Test-LicenceAssigned -UserPrincipalName $AgentUserPrincipalName))
}
else {
    $results.Add((New-CheckResult -Check 'Agent SKU present in the tenant' -Result 'Skipped' `
                -Detail 'No Graph connection.'))
    $results.Add((New-CheckResult -Check 'Agent licence assigned to a user' -Result 'Skipped' `
                -Detail 'No Graph connection.'))
}

$results.Add((Test-AuditLogIngestion))
$results.Add((Test-DefenderConnectorStatus))
$results.Add((Test-DiagnosticSettingsReachable))
$results.Add((Test-RetentionAwareness))

$failed = @($results | Where-Object { $_.Result -eq 'Fail' }).Count
$unreadable = @($results | Where-Object { $_.Result -in @('NoAccess', 'Unknown', 'Skipped') }).Count

Write-Verbose ("{0} checks: {1} failed, {2} unreadable or undocumented." -f
    $results.Count, $failed, $unreadable)

if ($AsJson) {
    $results | ConvertTo-Json -Depth 5
}
else {
    $results
}

# A non-zero exit means a precondition failed outright. Unreadable checks do not set it: a tool
# that exits non-zero because it lacked permission trains people to ignore its exit code.
if ($failed -gt 0) { exit 1 }
