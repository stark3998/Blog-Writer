# Accelerator catalog

Companion tooling for *Deploying and Governing Enterprise AI Agents with Microsoft Agent 365*.

This catalog is the design record: what to build, why, what it serves, and what already exists so
the repository does not rebuild it. Dated 2026-12-10.

---

## How the catalog was ranked

Every candidate was scored against a survey of what Microsoft and the community already ship
(`~/.bw-tools/agent365/guide/wave1/accel/landscape.md`, 2026-12-10). The survey classified twelve
repeatable deployment jobs. Five came back **unserved and highest value**; three came back
**already served**, and those are deliberately not built here.

Ranking rule, in order:

1. **Is the job unserved?** A tool that duplicates the Agent 365 CLI, the Zero Trust Assessment or
   EntraFalcon is a liability, not an accelerator — it goes stale while the original improves.
2. **Does it serve a chapter and an acceptance test?** Every tool names both. A tool serving no
   test is a toy.
3. **Can it be read-only?** Read-only tooling can be run on day one by someone who has not yet
   been granted write access, which is exactly when a readiness check is needed.
4. **Does it fail safe?** Two controls documented in this guide fail by returning zero results
   rather than an error. Any tool that reads them must distinguish "no findings" from "no access".

---

## What this repository will NOT build

Building these would be duplication. Cite, pin a version, and link.

| Job | Who already serves it | What the guide does instead |
|---|---|---|
| Agent build, registration, blueprint creation | Agent 365 CLI and SDK, Microsoft's bulk scripts and samples (MIT) | Cite the CLI reference per chapter; never wrap it |
| Entra identity posture checks | Zero Trust Assessment (MIT), Maester (MIT), EntraFalcon (MIT) | Cite and recommend; add only agent-specific checks none of them make |
| Gateway and MCP teaching patterns | Microsoft's AI-Gateway labs (MIT) | Build the *tests* that prove a pattern enforces, not the pattern |

**Licensing hazard, recorded:** the Maester **tests** repository declares no license. Default
copyright applies, so no test from it may be copied, vendored or adapted — reference by test
identifier and link only. Re-check before release.

**Reference, do not vendor.** Every Microsoft sample repository found is MIT, so copying is legally
permitted and still wrong: a vendored copy goes stale silently. The Sentinel agent content has not
moved since July 2026 while the product has.

---

## The catalog

Status: **Implemented** ships working code in this repository. **Scaffolded** has a stub with its
contract defined. **Planned** is designed but unwritten.

### Tier 1 — the five unserved, highest-value jobs

| ID | Tool | Serves | Read/write | Status |
|---|---|---|---|---|
| A1 | `Test-A365EvidencePipeline.ps1` — verify every evidence source is on and flowing *before* the first control | Ch 11; AT-11.1 to AT-11.4 | read-only | **Implemented** |
| A2 | `Get-A365AgentReconciliation.ps1` — reconcile the agent registry against Entra, and refuse to report an unreadable source as an empty one | Ch 18; AT-18.2 | read-only | **Implemented**, two sources |
| A3 | `acceptance/` — the acceptance-test record schema, validator, and the book's test cards as machine-readable data | Ch 5 method; every AT in the book | data + validator | **Implemented**, 5 cards of 37 |
| A4 | `Get-A365CaReportOnly.ps1` — read Conditional Access report-only results for agent identities and agent users, and show what *would* have been blocked | Ch 21; AT-21.1, AT-21.5 | read-only | Scaffolded |
| A5 | `Get-A365GatewayInventory.ps1` — inventory registered MCP servers, gateway bindings and which tools are exposed | Ch 24; AT-24.1 to AT-24.3 | read-only | Scaffolded |

**Why A1 is first.** The guide's whole method is that a control is not proven until its refusal is
visible in a downstream log. If the evidence pipeline is not verified first, every later test is
unfalsifiable. Microsoft ships nothing that checks this end to end, and the two most common
failures are silent: a Defender connector that reads **Connected** while missing components added
in January 2026, and an Azure Monitor sync whose `Monitoring Metrics Publisher` assignment is
absent, so nothing arrives and no error is raised.

**Why A3 is not a test runner.** No lab has run any test in this book. A3 ships the *record format*
and the *validator*, so that when a lab exists its results land in a shape the book can cite, and
so that a reader's own run is self-describing. It encodes the four-leg method (benign baseline,
enforce, evidence, bypass) and refuses a record that reports a pass without a passing baseline —
the single most common way an acceptance test lies.

### Tier 2 — unserved, high value

| ID | Tool | Serves | Read/write | Status |
|---|---|---|---|---|
| B1 | `Test-A365Readiness.ps1` — tenant readiness before anything is enabled: licenses, roles, versions, prerequisites | Ch 7-9, 12, 13 | read-only | Scaffolded |
| B2 | `Test-A365EndpointReadiness.ps1` — per-device preflight: AV mode, platform versions, GSA client version, against the documented floors | Ch 13; AT-13.1 | read-only | Scaffolded |
| B3 | `Get-A365CreationChannels.ps1` — report who can create agents, including the documented bypasses | Ch 10; AT-10.2 | read-only | Scaffolded |
| B4 | `Get-A365PermissionInventory.ps1` — grants per agent identity including inheritable permissions, which appear only in tokens | Ch 19; AT-19.1 to AT-19.3 | read-only | Scaffolded |
| B5 | `Get-A365RetentionAndCost.ps1` — join evidence retention against ingestion cost per store | Ch 11, 45 | read-only | Planned |
| B6 | `New-A365SteeringReport.ps1` — the steering-group report: coverage, maturity, open gaps | Ch 47-48 | read-only | Planned |

**B3 exists because the obvious control does not work.** Setting `Users can create agent
blueprints` to No does not close the door: `Application Developer` registers apps and self-consents
regardless, blueprint owners can create agent identities with no Agent ID role, and blueprint
principals with `AgentIdentity.CreateAsManager` can mint up to a documented 250. A report that lists
only the toggle states would tell a reader they are safe when they are not, so B3 enumerates the
bypass holders too.

**B4 extends rather than rebuilds.** Two community tools already inventory Entra permissions well.
B4 adds only what they do not: inheritable permissions, which Microsoft documents as visible in the
token and not in the portal.

### Tier 3 — the query and template packs

| ID | Asset | Serves | Status |
|---|---|---|---|
| C1 | `queries/kql/` — the KQL evidence pack, one query per acceptance test, each citing its schema page | Ch 11, 36-41 | **Implemented** (starter set) |
| C2 | `queries/kql_lint.py` — validates every table and column in a query against the cached Microsoft schema page | the book's own KQL rule | **Implemented** |
| C3 | `queries/graph/` — the read-only Graph calls this repository uses, split by whether the shape is confirmed, and how to read each failure | Ch 10, 18, 19 | **Implemented** as a reference list, not a request collection |
| C4 | `templates/ca/` — Conditional Access policy templates for agents, report-only by default | Ch 21 | Planned |
| C5 | `templates/bicep/` — landing-zone modules: Log Analytics, App Insights with OTLP, APIM/AI Gateway | Ch 13 | Planned |

**C2 enforces a rule the book already has.** Chapters may print only table and column names that
appear on a cited Microsoft schema page. That rule was previously checked by hand. C2 checks it
against the local page cache, and it also catches the `AgentsInfo` column-name discrepancy between
Microsoft's table reference and Microsoft's own published queries.

### Tier 4 — authoring tools (for maintaining the book, not deploying Agent 365)

| ID | Tool | Why | Status |
|---|---|---|---|
| D1 | `authoring/verify_sources.py` — re-fetch every cited page, diff `ms_date`, and re-check every ledger quote still appears | see below | Planned |
| D2 | `authoring/drift_report.py` — turn a D1 run into a changelog-ready delta per chapter | maintenance cadence, Ch 13 of the outline | Planned |

**D1 is not optional, and 2026-12-10 proved it.** Seven days after Wave 0's sources were read,
Microsoft had changed 18 cited pages: all seven chapters went from clean to 68 checker errors and
43 ledger quotes that no longer existed. One page changed its wording while still reporting its old
last-updated date, so **`ms_date` is not a reliable change signal and the ledger is the better
detector**. A maintenance plan keyed on 30- and 90-day date windows would have missed it.

---

## Rules every tool in this repository follows

1. **Read-only by default.** Anything that changes a tenant lives in `write/`, is off by default,
   prints what it would do first, and names the role it needs. `write/` is empty at v0.9.
2. **An empty result is never a pass.** Every tool distinguishes "no findings" from "no access" and
   says which. Two controls documented in this guide return zero rows rather than an error when
   permissions are missing.
3. **Least privilege is stated.** Every script's header names the least-privileged role that can
   run it, and says where only `Global Administrator` works.
4. **No secrets, no tenant identifiers, no real output.** Sample output is synthetic and labeled.
   No GUIDs, no `onmicrosoft.com` domains, no IP addresses, no employer or client names.
5. **Nothing claims to have been run.** No lab has executed any of this against a tenant. Script
   headers say so. The repository README repeats it.
6. **Every tool names its chapter and its acceptance test**, and states what it does *not* do.
7. **Cite, pin, do not vendor.** External assets are referenced by version, never copied.
8. **Code is MIT.** Guide prose is CC BY-NC-ND 4.0. A license can be loosened later, never
   withdrawn.

---

## Open questions that gate parts of this catalog

These came out of the landscape survey and are unresolved as of 2026-12-10. Each blocks a specific
build.

| # | Question | Blocks |
|---|---|---|
| 1 | The `AgentsInfo` column-name discrepancy between Microsoft's table reference and its own published queries | every printed KQL query (C1, C2) |
| 2 | Whether Package Management read access has widened to reader roles and application-only access | whether a scheduled inventory job is possible at all (B4) |
| 3 | Which policy templates sit in the Conditional Access **AI Agents** category — the category is named, no templates are listed | C4 |
| 4 | Whether the Agent 365 Sentinel connector is formally public preview; the announcement says preview, the connector definition carries no flag | C1 |
| 5 | Whether a blueprint principal created before the November 2026 change keeps an implicit, non-revocable creation grant | B3, B4 need a dated exception column |
| 6 | Whether the Agent 365 **Gateways** setting is gated by license, rollout or gateway tier when it does not appear | A5 |
| 7 | Whether the Graph PowerShell SDK has gained agent-identity cmdlets, or whether generic request invocation remains the documented path | A1, A2, B3, B4 implementation style |
| 8 | The Maester tests repository license | whether any Maester test may be referenced beyond a link |

---

## What ships at v0.9

`acceptance/` (schema, validator, five cards), `assess/Test-A365EvidencePipeline.ps1`,
`assess/Get-A365AgentReconciliation.ps1`, `queries/kql/` starter set with `queries/kql_lint.py`
and its generated column inventory, `queries/graph/graph-reads.md`, `report/build_report.py`,
and `tests/check_hygiene.py` — plus scaffolds carrying the contract for the rest of Tier 1 and
Tier 2, each of which prints its planned checks and exits 2 rather than returning an empty
assessment.

Three gates run in CI and all pass locally: the record validator, the KQL linter, and 61 unit
tests. The PowerShell side parses, declares its roles and contains no mutating call outside
`write/`, which is empty.

Two things were found by building this rather than by planning it, and both changed the design:

- **The schema allowed `false` where it needed `null`.** An unrun test has no value for
  "was the baseline visible downstream", and `null` is not `false`. The validator caught it on
  the first card.
- **A hygiene scanner written inline matches itself.** The grep flagged the linter, the linter's
  tests, and the documentation stating the rule — the kind of failure that gets a check switched
  off rather than fixed. It is now a script with a named exclusion list, three entries, each with
  a reason, and a stale entry fails the build.

Nothing here has been run against a Microsoft 365 tenant.
