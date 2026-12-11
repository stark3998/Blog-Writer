#!/usr/bin/env python3
"""Render acceptance-test records into a markdown status report.

The report's job is to be impossible to misread. A reader skimming it should not be able to come
away thinking a control was proven when it was not, so the summary leads with what is unproven
rather than with a pass count, and every non-pass carries its reason in the same row.

Nothing here contacts a tenant. It reads the JSON records produced by the acceptance cards.

Usage:
    python3 build_report.py --cards acceptance/cards --out out/status.md
    python3 build_report.py --cards acceptance/cards            # to stdout
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

# Ordered worst-first: a report that leads with passes buries the part that needs attention.
RESULT_ORDER = ["fail", "gap-recorded", "invalid-run", "not-run", "pass"]

RESULT_LABEL = {
    "pass": "Pass",
    "fail": "Fail",
    "gap-recorded": "Gap recorded",
    "invalid-run": "Invalid run",
    "not-run": "Not run",
}

RESULT_MEANING = {
    "pass": "All four legs behaved, the control was restored, and the baseline passed again.",
    "fail": "The control did not refuse. This is a finding about the control.",
    "gap-recorded": "The bypass leg succeeded. The control works on its own route and does not "
    "close the other one; the compensating control is named in the record.",
    "invalid-run": "The run established nothing -- the baseline failed, or it did not wait out "
    "the documented propagation window. This is a finding about the run, not the control.",
    "not-run": "No lab has run this test, or it is blocked by licence, enrolment or a second "
    "tenant the lab does not have.",
}


def load(cards_dir: Path) -> list[dict]:
    records = []
    for path in sorted(cards_dir.glob("*.json")):
        try:
            records.append(json.loads(path.read_text(encoding="utf-8")))
        except json.JSONDecodeError as exc:
            print(f"skipping {path.name}: {exc}", file=sys.stderr)
    return records


def sort_key(record: dict):
    result = record.get("result", "not-run")
    order = RESULT_ORDER.index(result) if result in RESULT_ORDER else len(RESULT_ORDER)
    return (order, record.get("chapter", ""), record.get("testId", ""))


def escape(text: str) -> str:
    """Keep a pipe in a reason from breaking the table it is in."""
    return (text or "").replace("|", "\\|").replace("\n", " ").strip()


def render(records: list[dict]) -> str:
    counts = {}
    for r in records:
        counts[r.get("result", "not-run")] = counts.get(r.get("result", "not-run"), 0) + 1

    proven = counts.get("pass", 0)
    total = len(records)
    unproven = total - proven

    lines: list[str] = []
    lines.append("# Acceptance-test status")
    lines.append("")

    if proven == 0:
        lines.append(
            f"**Nothing is proven.** {total} test"
            f"{'' if total == 1 else 's'} recorded, none passed."
        )
    else:
        lines.append(
            f"**{unproven} of {total} tests are unproven.** {proven} passed; the rest failed, "
            f"recorded a gap, were invalidated, or have not been run."
        )
    lines.append("")

    # Summary, worst first.
    lines.append("| Result | Count | What it means |")
    lines.append("|---|---:|---|")
    for key in RESULT_ORDER:
        if key in counts:
            lines.append(f"| {RESULT_LABEL[key]} | {counts[key]} | {RESULT_MEANING[key]} |")
    lines.append("")

    # Detail, worst first.
    lines.append("## Every test")
    lines.append("")
    lines.append("| Test | Ch | Title | Result | Lab | Why |")
    lines.append("|---|---|---|---|---|---|")
    for r in sorted(records, key=sort_key):
        result = r.get("result", "not-run")
        reason = r.get("resultReason") or r.get("notLabTestableReason") or ""
        if result == "gap-recorded":
            compensating = (r.get("legs", {}).get("bypass") or {}).get("compensatingControl", "")
            if compensating:
                reason = f"{reason} Compensating control: {compensating}"
        lines.append(
            "| `{id}` | {ch} | {title} | {result} | {lab} | {why} |".format(
                id=escape(r.get("testId", "?")),
                ch=escape(r.get("chapter", "")),
                title=escape(r.get("title", "")),
                result=RESULT_LABEL.get(result, result),
                lab="Run" if r.get("labStatus") == "run" else "Not run",
                why=escape(reason),
            )
        )
    lines.append("")

    # What the deployer still owns, collected across every record. This is the section most
    # likely to be acted on, because it is the only one that is true regardless of test results.
    residue: dict[str, list[str]] = {}
    for r in records:
        for item in r.get("deployerOwnedResidue") or []:
            residue.setdefault(item, []).append(r.get("testId", "?"))
    if residue:
        lines.append("## What no Microsoft layer does for you")
        lines.append("")
        lines.append(
            "Collected from every record. These hold whether or not the tests above passed."
        )
        lines.append("")
        for item, tests in sorted(residue.items()):
            lines.append(f"- {item} ({', '.join(sorted(set(tests)))})")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append(
        "Generated by `report/build_report.py` from the records in `acceptance/cards`. "
        "Nothing in this repository has been run against a Microsoft 365 tenant."
    )
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cards", type=Path, required=True, help="directory of records")
    ap.add_argument("--out", type=Path, help="write here instead of stdout")
    args = ap.parse_args(argv)

    if not args.cards.is_dir():
        print(f"ERROR\t{args.cards} is not a directory")
        return 1

    records = load(args.cards)
    if not records:
        print(f"ERROR\tno records in {args.cards}")
        return 1

    text = render(records)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
        print(f"{len(records)} record(s) -> {args.out}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
