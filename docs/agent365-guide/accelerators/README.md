# Agent 365 deployment accelerators

Companion tooling for *Deploying and Governing Enterprise AI Agents with Microsoft Agent 365*.

**Nothing in this repository has been run against a Microsoft 365 tenant.** These are procedures
and checks written from Microsoft's published documentation, dated and cited. They are offered for
a reader to run in their own lab or tenant, not as a report of results. Where a script's header
says what it expects to see, that expectation comes from a Microsoft page, not from an observation.

Version 0.9, dated 2026-12-10. Draft: not yet released.

## What this is for

The guide's method is that a control is not proven until its refusal is visible in a downstream
log, and that an acceptance test has four legs: a benign baseline that passes, an enforced control
that refuses in a specific documented way, evidence of where the refusal happened, and a bypass leg
by the most direct route the runtime can take without the control.

This repository exists to make that method repeatable:

- **`assess/`** — read-only checks that answer "is this actually on, and is it actually working?"
- **`acceptance/`** — the acceptance-test record format, a validator, and the book's test cards as
  machine-readable data
- **`queries/`** — the KQL evidence pack, and a linter that holds every query to the book's rule
  that table and column names must appear on a cited Microsoft schema page
- **`report/`** — reporting to a steering group
- **`write/`** — anything that changes a tenant. Empty at v0.9, and deliberately so.
- **`catalog/`** — the design record: what to build, what not to build, and why

Start at [`catalog/CATALOG.md`](catalog/CATALOG.md).

## Rules

1. **Read-only by default.** Anything that changes a tenant lives in `write/`, is off by default,
   prints what it would do first, and names the role it needs.
2. **An empty result is never a pass.** Every tool distinguishes "no findings" from "no access".
   Two controls documented in the guide return zero rows rather than an error when permissions are
   missing, so silence is not success.
3. **Least privilege is stated.** Every script header names the least-privileged role that can run
   it, and says where only `Global Administrator` works.
4. **No secrets, no tenant identifiers, no real output.** Sample output is synthetic and labeled.
5. **Nothing claims to have been run.**
6. **Every tool names the chapter and the acceptance test it serves, and what it does not do.**
7. **Cite and version-pin external assets; never vendor them.** A copied Microsoft sample goes
   stale silently.

## What this repository deliberately does not build

The Agent 365 CLI and SDK already handle agent build and registration. The Zero Trust Assessment,
Maester and EntraFalcon already handle Entra identity posture. Microsoft's AI-Gateway labs already
teach gateway patterns. Those are cited, not rebuilt. See the catalog for the reasoning.

**Licensing hazard:** the Maester *tests* repository declares no license, so default copyright
applies. No test from it may be copied or adapted — reference by identifier and link only.

## Requirements

| Part | Needs |
|---|---|
| `assess/*.ps1` | PowerShell 7.4+, Microsoft Graph PowerShell SDK, an account with the roles named in each header |
| `acceptance/`, `queries/kql_lint.py` | Python 3.11+, `jsonschema` |

```bash
python3 -m pip install -r requirements.txt
```

## What is built at v0.9

Two things here are finished and verified on a machine with no tenant access; the rest is
scaffolding that states its own plan and exits 2 rather than pretending to assess anything.

| Part | State | Verified how |
|---|---|---|
| `acceptance/` — schema, validator, five cards | Implemented | 61 unit tests, including one per method rule |
| `queries/` — KQL pack, linter, column inventory | Implemented | Linter rejects invented columns, undeclared tables and stale exemptions, under test |
| `report/build_report.py` | Implemented | Renders the five cards; leads with what is unproven |
| `assess/Test-A365EvidencePipeline.ps1` | Implemented, unexercised | Parses under `pwsh`; the Graph reads have not met a tenant |
| `assess/Get-A365AgentReconciliation.ps1` | Implemented, exercised offline | Run against sample inventories, including the case-mismatch and unreadable-source paths |
| `assess/` — six other scripts | Scaffold | Print their planned checks and what blocks each, then exit 2 |
| `write/` | Empty, deliberately | See [`write/README.md`](write/README.md) |

The column inventory in `queries/schema-columns.json` is generated, not typed: 17 tables and 667
columns pulled from Microsoft's own table-reference pages, each recorded with its source URL, the
page's date and the date it was fetched.

## Running the checks

The three gates CI runs, in order:

```bash
python3 acceptance/validate_record.py --cards acceptance/cards
```

```bash
python3 queries/kql_lint.py --offline queries/kql
```

```bash
python3 -m pytest tests/ -q
```

Plus the hygiene scan, which fails the build on tenant data or any claim that something here has
been run:

```bash
python3 tests/check_hygiene.py
```

To render the status report:

```bash
python3 report/build_report.py --cards acceptance/cards --out out/status.md
```

## License

Code in this repository is MIT (see [LICENSE](LICENSE)). The guide's prose, tables and figures are
separately licensed and are not included here.

The license is the plan of record from the publication plan; decision D2 confirms it before
release, along with D3, the Zenodo DOI recorded in [CITATION.cff](CITATION.cff).

## Citing

See [CITATION.cff](CITATION.cff). The DOI is reserved at release; until then, cite by URL.

---

*Microsoft, Microsoft 365, Microsoft Entra, Microsoft Purview, Microsoft Defender, Microsoft
Sentinel, Microsoft Intune, Microsoft Copilot, Microsoft Foundry and Azure are trademarks of the
Microsoft group of companies. This is an independent work and is not affiliated with, authorized,
sponsored or endorsed by Microsoft Corporation.*
