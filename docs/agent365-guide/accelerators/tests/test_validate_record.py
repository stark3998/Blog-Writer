"""The method rules are the product. These tests are what keeps them honest.

Each test takes a record that would pass and breaks exactly one thing, then asserts the validator
rejects it. A test that merely asserted the good record passes would not catch a validator that
accepted everything, which is the failure mode that matters here: a check nobody notices has
stopped checking.
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "acceptance"))

from validate_record import check_method_rules  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
CARDS = REPO / "acceptance" / "cards"

# A record that passes every method rule. Nothing in this repository has been run, so this is a
# fixture describing what an honest pass would look like, not a result.
GOOD = {
    "testId": "AT-24.1",
    "title": "fixture",
    "chapter": "24",
    "labStatus": "run",
    "runDate": "2027-01-15",
    "legs": {
        "baseline": {
            "outcome": "pass",
            "visibleDownstream": True,
            "evidence": [{"where": "backend log", "found": "yes"}],
        },
        "enforce": {
            "outcome": "refused",
            "observedRefusal": {"httpStatus": 403, "code": "AccessBlockedByGateway"},
            "documentedWindowMinutes": 15,
            "waitedMinutes": 20,
        },
        "evidence": {
            "refusalRecorded": "yes",
            "whereLooked": [{"where": "requests", "found": "yes"}],
            "downstreamExecutionAbsent": True,
        },
        "bypass": {
            "outcome": "refused",
            "route": "direct to backend",
            "refusedByCorrectLayer": True,
        },
    },
    "restore": {"performed": True, "baselineRepassed": True},
    "deployerOwnedResidue": ["argument-level checks"],
    "result": "pass",
    "sources": [{"key": "k", "url": "https://learn.microsoft.com/"}],
}


def broken(**changes):
    """Deep-copy GOOD and apply dotted-path changes, e.g. legs__baseline__outcome='fail'."""
    rec = copy.deepcopy(GOOD)
    for path, value in changes.items():
        parts = path.split("__")
        node = rec
        for p in parts[:-1]:
            node = node[p]
        node[parts[-1]] = value
    return rec


def errors_for(record):
    return check_method_rules(record)


def test_the_good_record_passes():
    assert errors_for(GOOD) == []


def test_pass_requires_a_passing_baseline():
    # The cardinal rule. A refusal with a failed baseline could be caused by anything.
    errs = errors_for(broken(legs__baseline__outcome="fail", result="pass"))
    assert any("baseline" in e and "invalid-run" in e for e in errs)


def test_pass_requires_the_baseline_to_be_visible_downstream():
    # Absence of an error is not evidence of success.
    errs = errors_for(broken(legs__baseline__visibleDownstream=None))
    assert any("downstream" in e for e in errs)


def test_pass_requires_a_specific_refusal_not_just_a_failure():
    rec = broken()
    rec["legs"]["enforce"]["observedRefusal"] = {"httpStatus": None, "code": None, "message": None}
    errs = errors_for(rec)
    assert any("specific refusal" in e for e in errs)


def test_an_early_read_is_an_invalid_run_not_a_pass():
    # Testing before the documented propagation window closes proves nothing.
    errs = errors_for(broken(legs__enforce__waitedMinutes=5))
    assert any("invalid-run" in e and "window" in e for e in errs)


def test_an_early_read_is_also_rejected_when_recorded_as_a_failure():
    # A 'fail' recorded too early is as misleading as a 'pass' recorded too early.
    errs = errors_for(
        broken(legs__enforce__waitedMinutes=5, result="fail", resultReason="did not refuse")
    )
    assert any("invalid-run" in e for e in errs)


def test_a_succeeded_bypass_is_a_gap_never_a_pass():
    rec = broken()
    rec["legs"]["bypass"] = {"outcome": "succeeded", "route": "direct", "compensatingControl": "x"}
    errs = errors_for(rec)
    assert any("gap-recorded" in e for e in errs)


def test_a_succeeded_bypass_must_name_a_compensating_control():
    rec = broken(result="gap-recorded", resultReason="the direct route works")
    rec["legs"]["bypass"] = {"outcome": "succeeded", "route": "direct", "compensatingControl": "  "}
    errs = errors_for(rec)
    assert any("compensating control" in e for e in errs)
    # ...and with one supplied, the record is accepted.
    rec["legs"]["bypass"]["compensatingControl"] = "network-level block on the backend"
    assert errors_for(rec) == []


def test_an_unrun_bypass_is_not_a_pass():
    rec = broken()
    rec["legs"]["bypass"] = {"outcome": "not-run"}
    errs = errors_for(rec)
    assert any("bypass leg was not run" in e for e in errs)


def test_a_bypass_refused_by_the_wrong_layer_is_not_a_pass():
    # A refusal for a missing token or a wrong audience proves nothing about the control.
    errs = errors_for(broken(legs__bypass__refusedByCorrectLayer=False))
    assert any("not by the control under test" in e for e in errs)


def test_unreadable_evidence_is_not_a_pass():
    # 'no' and 'no-access' are different answers; an empty result is not a pass.
    rec = broken()
    rec["legs"]["evidence"]["whereLooked"] = [{"where": "CloudAppEvents", "found": "no-access"}]
    errs = errors_for(rec)
    assert any("unreadable" in e for e in errs)


def test_pass_requires_the_control_to_be_restored():
    errs = errors_for(broken(restore__performed=False))
    assert any("not restored" in e for e in errs)


def test_pass_requires_the_baseline_to_pass_again_after_restore():
    errs = errors_for(broken(restore__baselineRepassed=False))
    assert any("unblock path is unproven" in e for e in errs)


def test_an_unrun_test_cannot_carry_a_result():
    errs = errors_for(broken(labStatus="not-run", runDate=None))
    assert any("unrun test has no result" in e for e in errs)


def test_a_run_test_must_say_when_it_ran():
    errs = errors_for(broken(runDate=None))
    assert any("no runDate" in e for e in errs)


def test_every_non_pass_must_say_why():
    errs = errors_for(broken(result="fail", resultReason=""))
    assert any("no resultReason" in e for e in errs)


def test_not_run_on_a_lab_that_ran_must_name_the_structural_reason():
    rec = broken(result="not-run", resultReason="blocked")
    rec.pop("notLabTestableReason", None)
    errs = errors_for(rec)
    assert any("structural reason" in e for e in errs)


def test_shipped_cards_are_all_valid_and_all_unrun():
    """Guards the repository's own claim: nothing here has been run against a tenant."""
    cards = sorted(CARDS.glob("*.json"))
    assert cards, "no cards found"
    for path in cards:
        record = json.loads(path.read_text(encoding="utf-8"))
        assert record["labStatus"] == "not-run", f"{path.name} claims a lab run"
        assert record["result"] == "not-run", f"{path.name} claims a result"
        assert errors_for(record) == [], f"{path.name}: {errors_for(record)}"


def test_the_cli_exits_non_zero_on_a_bad_record(tmp_path):
    """The CI gate depends on the exit code, not on the printed text."""
    bad = tmp_path / "AT-9.9.json"
    bad.write_text(json.dumps(broken(legs__baseline__outcome="fail")), encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, str(REPO / "acceptance" / "validate_record.py"), str(bad)],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    assert "baseline" in proc.stdout


def test_the_cli_exits_zero_on_the_shipped_cards():
    proc = subprocess.run(
        [
            sys.executable,
            str(REPO / "acceptance" / "validate_record.py"),
            "--cards",
            str(CARDS),
        ],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout
