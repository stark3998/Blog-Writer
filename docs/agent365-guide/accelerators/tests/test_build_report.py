"""The report must not be able to flatter the assessment.

These tests check the headline, the ordering and the one line that is easiest to get wrong: an
invalid run is a finding about the run, not about the control.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "report"))

from build_report import render  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
CARDS = REPO / "acceptance" / "cards"


def record(test_id, result, **extra):
    base = {
        "testId": test_id,
        "title": f"fixture {test_id}",
        "chapter": "24",
        "labStatus": "run",
        "result": result,
        "resultReason": "because",
    }
    base.update(extra)
    return base


def test_an_all_unrun_set_says_nothing_is_proven():
    out = render([record("AT-1.1", "not-run"), record("AT-1.2", "not-run")])
    assert "Nothing is proven" in out
    assert "2 tests recorded, none passed" in out


def test_a_mixed_set_leads_with_the_unproven_count():
    out = render([record("AT-1.1", "pass"), record("AT-1.2", "fail")])
    assert "1 of 2 tests are unproven" in out
    assert "Nothing is proven" not in out


def test_failures_come_before_passes():
    out = render([record("AT-1.1", "pass"), record("AT-9.9", "fail")])
    detail = out.split("## Every test")[1]
    assert detail.index("AT-9.9") < detail.index("AT-1.1")


def test_an_invalid_run_is_described_as_a_finding_about_the_run():
    out = render([record("AT-1.1", "invalid-run")])
    assert "finding about the run, not the control" in out


def test_a_gap_carries_its_compensating_control_into_the_row():
    rec = record(
        "AT-24.1",
        "gap-recorded",
        legs={"bypass": {"compensatingControl": "network-level block"}},
    )
    out = render([rec])
    assert "network-level block" in out.split("## Every test")[1]


def test_residue_survives_an_all_pass_run():
    """What no Microsoft layer does for you is true whether or not the tests passed."""
    rec = record("AT-1.1", "pass", deployerOwnedResidue=["argument-level checks"])
    out = render([rec])
    assert "What no Microsoft layer does for you" in out
    assert "argument-level checks" in out


def test_a_pipe_in_a_reason_does_not_break_the_table():
    rec = record("AT-1.1", "fail", resultReason="a | b | c")
    out = render([rec])
    row = [l for l in out.splitlines() if "AT-1.1" in l][0]
    # Six columns means seven cell delimiters. Escaped pipes stay in the cell, so count only
    # the pipes markdown will act on.
    delimiters = len(re.findall(r"(?<!\\)\|", row))
    assert delimiters == 7, row
    assert r"a \| b \| c" in row


def test_the_shipped_cards_render_without_claiming_a_pass():
    records = [json.loads(p.read_text()) for p in sorted(CARDS.glob("*.json"))]
    out = render(records)
    assert "Nothing is proven" in out
    assert "| Pass |" not in out
