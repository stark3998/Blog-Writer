# report/

Turns acceptance-test records into something a reader cannot misread.

```bash
python3 report/build_report.py --cards acceptance/cards --out out/status.md
```

## What it does differently

Most assessment reports lead with a pass count, which is the one number that flatters the
assessment and tells the reader least. This one leads with what is unproven, and orders every
table worst-first. Against the records shipped here, its first line is:

> **Nothing is proven.** 5 tests recorded, none passed.

That is accurate. No lab has run any test in this guide.

Three choices are worth knowing about, because they are the ones that make the report honest
rather than merely tidy:

- **Every non-pass carries its reason in the same row.** A result the reader has to look up
  elsewhere is a result they will read as a pass.
- **`Invalid run` is described as a finding about the run, not the control.** A failed baseline
  or a window that was not waited out says nothing about whether the control works, and a report
  that files it under failures invents a defect.
- **The residue section is collected across every record and holds regardless of results.** What
  no Microsoft layer does for you is true whether the tests passed or not, so it survives a clean
  run. It is usually the section most worth acting on.

Output goes to `out/`, which is ignored by git: a generated report describes a real tenant, and
agent names and resource names are tenant data even when they look harmless.
