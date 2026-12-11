#Requires -Version 7.0
<#
.SYNOPSIS
    Reconcile the agent registry against Entra, and name what each side cannot see.

.DESCRIPTION
    Two inventories that should agree: the agents the registry lists, and the agent identities
    Entra holds. Where they disagree, the difference is the finding.

      Matched       The registry entry carries an Entra identity that exists.
      RegistryOnly  An agent with no Entra identity. Conditional Access cannot reach it, an
                    access package cannot scope it, and an identity-based control narrative does
                    not cover it -- whatever that narrative claims.
      EntraOnly     An agent identity with no registry entry. Either the registry has not caught
                    up, or something created an identity outside the governed path.
      Dangling      A registry entry naming an Entra identity that is not there. Usually a
                    deleted identity whose registry entry survived it.

    The reconciliation runs locally on two inventories, so the part worth trusting can be checked
    without a tenant. Supply them as files, or let the script read them through Graph.

    THE RULE THIS SCRIPT IS BUILT AROUND: a read that failed looks exactly like an inventory that
    is empty. If either side cannot be read, the script stops rather than reporting every agent on
    the other side as an orphan. An assessment that turns a permissions problem into fifty
    findings is worse than one that returns nothing.

.ROLE
    Read-only. Directory.Read.All for the Entra side. The registry export is produced by whoever
    administers Agent 365.

.ACCESS
    Read. This script never writes to a tenant and calls no mutating Graph operation.

.CHAPTER
    18 (Entra Agent ID design). Serves AT-18.2 and the inventory step of P18.1.

.NOTRUN
    Nothing in this repository has been run against a Microsoft 365 tenant. The Graph path below
    is written from published reference pages and the property names should be treated as
    unconfirmed; the file path is the one to use until they are.

.PARAMETER RegistryPath
    JSON or CSV export of the agent registry. Needs at least AgentId, AgentName, Platform and
    EntraAgentId -- the shape the AgentsInfo table reference describes and the inventory KQL
    query emits.

.PARAMETER EntraPath
    JSON or CSV export of agent identities from Entra. Needs at least Id and DisplayName.

.PARAMETER FromGraph
    Read both sides through Graph instead of from files.

.PARAMETER AsJson
    Emit JSON instead of objects.

.EXAMPLE
    ./Get-A365AgentReconciliation.ps1 -RegistryPath agents.json -EntraPath identities.json

.EXAMPLE
    Connect-MgGraph -Scopes 'Directory.Read.All'
    ./Get-A365AgentReconciliation.ps1 -FromGraph

.LINK
    https://jatinmadan.com/guides/agent-365/entra-agent-id-design
#>
[CmdletBinding(DefaultParameterSetName = 'FromFile')]
param(
    [Parameter(ParameterSetName = 'FromFile', Mandatory)] [string] $RegistryPath,
    [Parameter(ParameterSetName = 'FromFile', Mandatory)] [string] $EntraPath,
    [Parameter(ParameterSetName = 'FromGraph', Mandatory)] [switch] $FromGraph,
    [switch] $AsJson
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Import-Inventory {
    <#
        Read one inventory from a file. Throws on an unreadable or unparsable source, which is
        deliberate: the caller must not be able to mistake a failed read for an empty inventory.
    #>
    param(
        [Parameter(Mandatory)] [string] $Path,
        [Parameter(Mandatory)] [string] $Label
    )

    if (-not (Test-Path -LiteralPath $Path)) {
        throw "$Label inventory not found at '$Path'. Stopping: an inventory that cannot be read is not an empty inventory."
    }

    $raw = Get-Content -LiteralPath $Path -Raw
    if ([string]::IsNullOrWhiteSpace($raw)) {
        throw "$Label inventory at '$Path' is empty. Stopping, for the same reason."
    }

    $extension = [System.IO.Path]::GetExtension($Path).ToLowerInvariant()
    switch ($extension) {
        '.json' {
            try { $items = $raw | ConvertFrom-Json -ErrorAction Stop }
            catch { throw "$Label inventory at '$Path' is not valid JSON: $($_.Exception.Message)" }
        }
        '.csv' {
            try { $items = $raw | ConvertFrom-Csv -ErrorAction Stop }
            catch { throw "$Label inventory at '$Path' is not valid CSV: $($_.Exception.Message)" }
        }
        default {
            throw "$Label inventory at '$Path' has extension '$extension'; use .json or .csv."
        }
    }

    # A single object is a one-item inventory, not a scalar.
    @($items)
}

function Get-RegistryFromGraph {
    if (-not (Get-Command -Name 'Invoke-MgGraphRequest' -ErrorAction SilentlyContinue)) {
        throw 'Microsoft.Graph.Authentication is not installed, so the registry cannot be read. Supply -RegistryPath instead.'
    }
    if (-not (Get-MgContext -ErrorAction SilentlyContinue)) {
        throw 'Not connected to Graph. Run Connect-MgGraph -Scopes Directory.Read.All, or supply -RegistryPath.'
    }
    # Read-only. The endpoint and property names are taken from published reference pages and are
    # unconfirmed against a tenant; a failure here should be read as "the shape moved", not as
    # "there are no agents".
    try {
        $response = Invoke-MgGraphRequest -Method GET -Uri 'v1.0/directory/agents' -ErrorAction Stop
    }
    catch {
        throw "Could not read the agent registry through Graph: $($_.Exception.Message). Export it and use -RegistryPath rather than treating this as an empty registry."
    }
    @($response.value)
}

function Get-EntraAgentsFromGraph {
    if (-not (Get-MgContext -ErrorAction SilentlyContinue)) {
        throw 'Not connected to Graph. Run Connect-MgGraph -Scopes Directory.Read.All, or supply -EntraPath.'
    }
    try {
        $response = Invoke-MgGraphRequest -Method GET -Uri 'v1.0/servicePrincipals?$filter=servicePrincipalType eq ''Agent''' -ErrorAction Stop
    }
    catch {
        throw "Could not read agent identities through Graph: $($_.Exception.Message). Export them and use -EntraPath."
    }
    @($response.value)
}

function Get-Field {
    <# Read a property that may be absent, without StrictMode turning that into an error. #>
    param($Object, [string[]] $Names)
    foreach ($name in $Names) {
        if ($null -eq $Object) { continue }
        if ($Object -is [System.Collections.IDictionary]) {
            if ($Object.Contains($name) -and $Object[$name]) { return [string]$Object[$name] }
            continue
        }
        $property = $Object.PSObject.Properties[$name]
        if ($property -and $property.Value) { return [string]$property.Value }
    }
    ''
}

# ---------------------------------------------------------------------------------------------

if ($PSCmdlet.ParameterSetName -eq 'FromGraph') {
    $registry = Get-RegistryFromGraph
    $entra = Get-EntraAgentsFromGraph
}
else {
    $registry = Import-Inventory -Path $RegistryPath -Label 'Registry'
    $entra = Import-Inventory -Path $EntraPath -Label 'Entra'
}

# Index the Entra side by identity, case-insensitively: identifiers from an export and from Graph
# will not always agree on case, and a case-sensitive join invents orphans on both sides.
$entraById = [System.Collections.Generic.Dictionary[string, object]]::new(
    [System.StringComparer]::OrdinalIgnoreCase)
foreach ($identity in $entra) {
    $id = Get-Field -Object $identity -Names @('Id', 'id', 'EntraAgentId', 'objectId')
    if ($id) { $entraById[$id] = $identity }
}

$results = [System.Collections.Generic.List[object]]::new()
$claimed = [System.Collections.Generic.HashSet[string]]::new(
    [System.StringComparer]::OrdinalIgnoreCase)

foreach ($agent in $registry) {
    $agentId = Get-Field -Object $agent -Names @('AgentId', 'agentId', 'id')
    $name = Get-Field -Object $agent -Names @('AgentName', 'agentName', 'displayName')
    $platform = Get-Field -Object $agent -Names @('Platform', 'platform')
    $lifecycle = Get-Field -Object $agent -Names @('LifecycleStatus', 'lifecycleStatus')
    $entraId = Get-Field -Object $agent -Names @('EntraAgentId', 'entraAgentId')
    $blueprint = Get-Field -Object $agent -Names @('EntraBlueprintId', 'entraBlueprintId')

    if (-not $entraId) {
        $status = 'RegistryOnly'
        $detail = 'The registry entry carries no Entra identity. Conditional Access cannot reach this agent and an access package cannot scope it.'
    }
    elseif ($entraById.ContainsKey($entraId)) {
        $status = 'Matched'
        $detail = ''
        [void]$claimed.Add($entraId)
    }
    else {
        $status = 'Dangling'
        $detail = 'The registry names an Entra identity that is not in the Entra inventory. Usually a deleted identity whose registry entry survived it; confirm before acting, because a partial Entra export looks identical.'
    }

    $results.Add([pscustomobject]@{
            Status          = $status
            AgentName       = $name
            AgentId         = $agentId
            Platform        = $platform
            LifecycleStatus = $lifecycle
            EntraAgentId    = $entraId
            EntraBlueprint  = $blueprint
            Detail          = $detail
        })
}

foreach ($identity in $entra) {
    $id = Get-Field -Object $identity -Names @('Id', 'id', 'EntraAgentId', 'objectId')
    if (-not $id -or $claimed.Contains($id)) { continue }
    $results.Add([pscustomobject]@{
            Status          = 'EntraOnly'
            AgentName       = Get-Field -Object $identity -Names @('DisplayName', 'displayName')
            AgentId         = ''
            Platform        = ''
            LifecycleStatus = ''
            EntraAgentId    = $id
            EntraBlueprint  = ''
            Detail          = 'An agent identity with no registry entry. Either the registry has not caught up, or something created an identity outside the governed path.'
        })
}

$summary = $results | Group-Object -Property Status |
    ForEach-Object { '{0}={1}' -f $_.Name, $_.Count }
Write-Verbose ("{0} registry entries, {1} Entra identities. {2}" -f
    $registry.Count, $entra.Count, ($summary -join ' '))

if ($AsJson) {
    $results | ConvertTo-Json -Depth 5
}
else {
    $results | Sort-Object Status, AgentName
}
