# Contributing

## The one rule

**Nothing in this repository has been run against a Microsoft 365 tenant, and nothing may claim
otherwise.** Not in a comment, not in a docstring, not in a README, not in a commit message. The
CI gate greps for the obvious phrasings, but the gate is a backstop for slips, not a permission
boundary: if you have run something in a tenant, that is a finding to contribute to the guide,
with its date and its product versions, not a line of prose here.

If you have run a tool and want to say so, the place is an acceptance-test record: set
`labStatus: "run"`, give it a `runDate`, and let `validate_record.py` decide whether your result
is one the legs support.

## What a tool here has to do

1. **Read, unless it cannot.** Anything that writes lives in `write/`, which is empty at v0.9 and
   has its own rules in [`write/README.md`](write/README.md).
2. **Never report a failed read as an absence.** This is the mistake that matters. A permissions
   error, an unreachable endpoint and a first page of results all look exactly like "there is
   nothing there". Stop, or report `NoAccess`, but do not report zero.
3. **Name the role it needs**, narrowest that works, in the header.
4. **Name the chapter and the acceptance test it serves.** A tool that serves neither is a tool
   nobody can check.
5. **Carry no tenant data.** No GUIDs, no `onmicrosoft.com` domains, no real e-mail addresses, no
   IP addresses, no organisation names. Placeholders are `<tenant-id>`, `<agent-app-id>`,
   `<correlation-id>`, `<gateway-app-id>`; use `contoso.com` for Microsoft-style examples and
   `example.com` for test domains.
6. **Record service principals and service plans by name, never by identifier** — even where a
   Microsoft page prints the identifier.

## PowerShell

Every `.ps1` needs `.ROLE`, `.ACCESS`, `.CHAPTER` and `.NOTRUN` in its comment-based help; CI
fails without them. Scripts must parse under `pwsh` 7. Mutating Graph cmdlets outside `write/`
fail the build.

Exit codes mean something here:

| Code | Meaning |
|---|---|
| 0 | Ran, found nothing to report |
| 1 | Ran, found a problem |
| 2 | Did not run — a scaffold, or a precondition that stopped it |

A scaffold that exited 0 would read as a clean assessment, which is why the scaffolds exit 2.
Note that a check which could not be read does **not** set a non-zero exit: a tool that fails the
build because it lacked permission teaches people to ignore its exit code.

## KQL

Add the query to `queries/kql/` with the full header block, then:

```bash
python3 queries/kql_lint.py --offline queries/kql
```

The linter refuses a column that no cited schema page lists. If it rejects a column you know is
real, the inventory is stale rather than wrong — re-fetch the schema page and rebuild:

```bash
python3 queries/build_schema_columns.py --cache <your-page-cache> --out queries/schema-columns.json
```

A column that has disappeared from a page is a breaking change to every query that used it. That
is the point of regenerating rather than hand-editing.

Use `// Allow: Name` only for something the linter genuinely cannot see, and expect it to be
challenged — a stale `Allow` fails the build, because an exemption nobody revisits is a claim
about a schema nobody checked.

## Acceptance-test records

Add the card to `acceptance/cards/` and run:

```bash
python3 acceptance/validate_record.py --cards acceptance/cards
```

The validator enforces the method rules that JSON Schema cannot express. It will refuse a `pass`
the legs do not support — a failed baseline, a skipped bypass, an early read against a documented
propagation window, unreadable evidence, a control never restored. Those refusals are the
product. If one gets in your way, the record is probably claiming more than the run established.

## Before opening a pull request

```bash
python -m pip install -r requirements.txt
python acceptance/validate_record.py --cards acceptance/cards
python queries/kql_lint.py --offline queries/kql
python -m pytest tests/ -q
```

And the PowerShell side, if you touched it:

```bash
pwsh -NoProfile -Command "Get-ChildItem -Recurse -Filter *.ps1 | ForEach-Object { \$e = \$null; [System.Management.Automation.Language.Parser]::ParseFile(\$_.FullName, [ref]\$null, [ref]\$e) | Out-Null; if (\$e) { Write-Host \$_.Name; \$e } }"
```

## Licence

MIT. By contributing you agree your contribution is licensed under it.
