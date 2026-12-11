# Read-only Graph calls used by this repository

Every call listed here is a read. Nothing in this repository calls a mutating Graph operation,
and the CI gate fails the build if one appears outside `write/`.

Two columns matter more than the rest. **Status** says whether the shape is confirmed from a
published reference page or taken on trust; **If it fails** says how to read a failure, because
the most common mistake with an inventory script is to treat a failed read as an empty result.

## Confirmed against published reference pages

| Call | Scope needed | Used by | If it fails |
|---|---|---|---|
| `GET /subscribedSkus` | `Organization.Read.All` | `Test-A365EvidencePipeline.ps1` | No access to licensing. Not evidence that the SKU is absent. |
| `GET /users/{id}/licenseDetails` | `User.Read.All` | `Test-A365EvidencePipeline.ps1` | No access to that user. Not evidence that the licence is unassigned — which is the specific failure the script exists to catch, so the distinction matters here more than anywhere. |
| `GET /servicePrincipals` | `Directory.Read.All` | `Get-A365AgentReconciliation.ps1` | Stop. Every registry entry would otherwise be reported as an orphan. |
| `GET /oauth2PermissionGrants` | `Directory.Read.All` | `Get-A365PermissionInventory.ps1` (planned) | Stop. A partial grant list understates reach. |
| `GET /servicePrincipals/{id}/appRoleAssignments` | `Directory.Read.All` | `Get-A365PermissionInventory.ps1` (planned) | As above. |
| `GET /identity/conditionalAccess/policies` | `Policy.Read.All` | `Get-A365CaReportOnly.ps1` (planned) | Stop. A missing policy reads as "no coverage", which is the wrong finding in the wrong direction. |
| `GET /directoryRoles` and `/directoryRoles/{id}/members` | `RoleManagement.Read.Directory` | `Get-A365CreationChannels.ps1` (planned) | Stop. |
| `GET /identityGovernance/entitlementManagement/accessPackages` | `EntitlementManagement.Read.All` | `Get-A365PermissionInventory.ps1` (planned) | Stop. |

## Taken on trust, not confirmed

These are the agent-specific reads. They are written from published reference material but have
not been exercised against a tenant, and the property names should be treated as a first guess.
Where a script uses one, it also accepts a file export so the useful work does not depend on it.

| Call | Scope needed | Used by | Note |
|---|---|---|---|
| `GET /directory/agents` | `Directory.Read.All` | `Get-A365AgentReconciliation.ps1 -FromGraph` | The registry read. Prefer `-RegistryPath` with an export until this is confirmed. |
| `GET /servicePrincipals?$filter=servicePrincipalType eq 'Agent'` | `Directory.Read.All` | `Get-A365AgentReconciliation.ps1 -FromGraph` | Whether agent identities are distinguished by this property, and under this value, is the part to verify first. |

## Not readable at all

Recorded here so nobody spends an afternoon looking. Each of these has to be checked in a portal
and written down by hand on the relevant acceptance card.

| What | Why it is not here |
|---|---|
| The Defender app connector's state and its three components | No published programmatic read. |
| Purview unified audit ingestion | Readable through Exchange Online, not Graph. |
| The Agent 365 enablement switch | No published programmatic read; the audit record naming the change is also unmapped (B32). |
| Which Conditional Access assignment is agent-scoped | The distinguishing property is not published. |
| The identity a tooling gateway presents to a backend | Gap Q14. This one blocks a whole inventory, not just a field. |

## Rules for adding a call

1. Read-only, and in `v1.0` where a `v1.0` form exists. A beta endpoint belongs in the second
   table, not the first.
2. Name the narrowest scope that works, not the one that happened to be in the session.
3. Say how a failure should be read. "Stop" is the right answer more often than it looks.
4. Paginate. A read that silently returns the first page is a read that silently understates.
