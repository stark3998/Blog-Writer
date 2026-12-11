#!/usr/bin/env python3
"""Validate Agent 365 acceptance-test records.

Two passes. The first is structural, against test-record.schema.json. The second enforces the
method rules the guide's acceptance-test house style sets out, which JSON Schema cannot express --
and which are the whole point, because they are the rules that stop a test from lying.

The rule that motivates all the others: a refusal without a passing benign baseline proves
nothing. A broken route, an expired secret or a missing role all produce refusals too. A run whose
baseline failed is recorded as an INVALID RUN, never as a pass.

Nothing here contacts a tenant. It reads JSON files.

Usage:
    python3 validate_record.py record.json [record2.json ...]
    python3 validate_record.py --cards acceptance/cards

Exit code 0 when every record is valid, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCHEMA_PATH = Path(__file__).parent / "schema" / "test-record.schema.json"

# Results that mean "this run did not establish anything", as distinct from "the control failed".
NON_RESULTS = {"invalid-run", "not-run"}


def _leg(record: dict, name: str) -> dict:
    return (record.get("legs") or {}).get(name) or {}


def _evidence_entries(record: dict) -> list[dict]:
    out: list[dict] = []
    for leg_name in ("baseline", "enforce", "bypass"):
        out.extend(_leg(record, leg_name).get("evidence") or [])
    out.extend(_leg(record, "evidence").get("whereLooked") or [])
    return out


def _refusal_is_specific(refusal: dict | None) -> bool:
    """A specific refusal names a code, a message, a status or an isError body.

    HTTP status alone is deliberately accepted, because some refusals are documented only by
    status -- but a record with no field at all set is 'it failed', which the method rejects.
    """
    if not refusal:
        return False
    return any(
        refusal.get(k) not in (None, "")
        for k in ("code", "message", "httpStatus", "isError")
    )


def check_method_rules(record: dict) -> list[str]:
    """Return a list of method violations. Empty means the record is internally honest."""
    errors: list[str] = []
    result = record.get("result")
    baseline = _leg(record, "baseline")
    enforce = _leg(record, "enforce")
    evidence = _leg(record, "evidence")
    bypass = _leg(record, "bypass")
    restore = record.get("restore") or {}

    # R1 -- nothing in this guide has been run, so an unrun test cannot carry a result.
    if record.get("labStatus") == "not-run" and result != "not-run":
        errors.append(
            f"labStatus is 'not-run' but result is {result!r}; an unrun test has no result"
        )
    if record.get("labStatus") == "run" and not record.get("runDate"):
        errors.append("labStatus is 'run' but no runDate is recorded")

    # R2 -- the propagation window. Testing before it closes proves nothing, so the run is
    # invalid rather than failed. This is checked for every result, not only passes, because
    # a 'fail' recorded too early is just as misleading.
    window = enforce.get("documentedWindowMinutes")
    waited = enforce.get("waitedMinutes")
    if window is not None and waited is not None and waited < window:
        if result != "invalid-run":
            errors.append(
                f"waited {waited} minutes against a documented window of {window}; "
                f"result must be 'invalid-run', not {result!r}"
            )

    # R3 -- an empty result is never a pass. Two controls in this guide return zero rows rather
    # than an error when permissions are missing, so 'no-access' and 'no' are different answers.
    no_access = [e for e in _evidence_entries(record) if e.get("found") == "no-access"]
    if no_access and result == "pass":
        where = "; ".join(e.get("where", "?") for e in no_access)
        errors.append(
            f"result is 'pass' but evidence was unreadable ({where}); "
            "an empty result is not a pass"
        )

    # R4 -- the bypass leg decides between pass and gap-recorded.
    if bypass.get("outcome") == "succeeded":
        if result != "gap-recorded":
            errors.append(
                f"the bypass succeeded, so result must be 'gap-recorded', not {result!r}"
            )
        if not (bypass.get("compensatingControl") or "").strip():
            errors.append(
                "the bypass succeeded but no compensating control is recorded; "
                "state what closes the gap, or say explicitly that nothing does"
            )

    # R5 -- everything a pass requires. Each of these is a leg that, if skipped, lets a test
    # claim more than it established.
    if result == "pass":
        if baseline.get("outcome") != "pass":
            errors.append(
                f"result is 'pass' but the benign baseline is {baseline.get('outcome')!r}; "
                "a refusal without a passing baseline proves nothing -- record 'invalid-run'"
            )
        if baseline.get("visibleDownstream") is not True:
            errors.append(
                "result is 'pass' but the baseline's success was not confirmed downstream; "
                "absence of an error is not evidence of success"
            )
        if enforce.get("outcome") != "refused":
            errors.append(
                f"result is 'pass' but the enforced leg is {enforce.get('outcome')!r}"
            )
        if not _refusal_is_specific(enforce.get("observedRefusal")):
            errors.append(
                "result is 'pass' but no specific refusal was observed; record the code, "
                "message, status or isError body, not just that it failed"
            )
        if evidence.get("refusalRecorded") != "yes":
            errors.append(
                f"result is 'pass' but the refusal evidence is "
                f"{evidence.get('refusalRecorded')!r}"
            )
        if bypass.get("outcome") == "not-run":
            errors.append(
                "result is 'pass' but the bypass leg was not run; an untested bypass is an "
                "unknown, not a pass"
            )
        if bypass.get("outcome") == "refused" and bypass.get("refusedByCorrectLayer") is not True:
            errors.append(
                "the bypass was refused but not by the control under test; a refusal for a "
                "missing token or a wrong audience proves nothing"
            )
        if not restore.get("performed"):
            errors.append(
                "result is 'pass' but the control was not restored; the unblock path is "
                "unproven and the lab is left dirty"
            )
        elif restore.get("baselineRepassed") is not True:
            errors.append(
                "the control was restored but the baseline did not pass again; the unblock "
                "path is unproven"
            )

    # R6 -- every non-pass must say why, so a reader never has to guess.
    if result != "pass" and not (record.get("resultReason") or "").strip():
        errors.append(f"result is {result!r} but no resultReason is given")

    # R7 -- 'not-run' because no lab exists is fine; 'not-run' for a structural reason should
    # name it, so Appendix H can list what this lab can never cover.
    if result == "not-run" and record.get("labStatus") == "run":
        if not (record.get("notLabTestableReason") or "").strip():
            errors.append(
                "result is 'not-run' on a lab that ran; name the structural reason "
                "(license, Frontier enrolment, historical state, a second tenant)"
            )

    return errors


def validate_file(path: Path, validator) -> tuple[int, int]:
    """Validate one record. Returns (errors, warnings)."""
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR\t{path.name}\tcould not be read: {exc}")
        return 1, 0

    errors = 0
    for err in sorted(validator.iter_errors(record), key=lambda e: list(e.path)):
        loc = "/".join(str(p) for p in err.path) or "(root)"
        print(f"ERROR\t{path.name}\tschema at {loc}: {err.message}")
        errors += 1

    for msg in check_method_rules(record):
        print(f"ERROR\t{path.name}\tmethod: {msg}")
        errors += 1

    warnings = 0
    if not record.get("sources"):
        print(f"WARN\t{path.name}\tno sources recorded; the expectations are unattributed")
        warnings += 1
    if not record.get("deployerOwnedResidue"):
        print(
            f"WARN\t{path.name}\tno deployer-owned residue recorded; state what no Microsoft "
            f"layer does for you, or an empty list with a note"
        )
        warnings += 1

    status = "ok" if errors == 0 else "FAILED"
    print(
        f"{path.name}: {status} ({errors} errors, {warnings} warnings, "
        f"result={record.get('result')!r}, labStatus={record.get('labStatus')!r})"
    )
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("files", nargs="*", type=Path, help="record files to validate")
    parser.add_argument("--cards", type=Path, help="directory of records to validate")
    args = parser.parse_args(argv)

    try:
        import jsonschema
    except ImportError:
        print("ERROR\tjsonschema is not installed; pip install -r requirements.txt")
        return 1

    paths = list(args.files)
    if args.cards:
        if not args.cards.is_dir():
            print(f"ERROR\t{args.cards} is not a directory")
            return 1
        paths.extend(sorted(args.cards.glob("*.json")))
    if not paths:
        print("ERROR\tno records given; pass files or --cards <dir>")
        return 1

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)

    total_errors = 0
    for path in paths:
        errors, _ = validate_file(path, validator)
        total_errors += errors

    print(f"\n{len(paths)} record(s), {total_errors} error(s)")
    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main())
