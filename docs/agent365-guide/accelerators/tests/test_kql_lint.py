"""The linter's one job is to fail a query that names a column no schema page lists.

A linter that passes everything looks exactly like a linter that passes a clean pack, so most of
these tests feed it something broken and assert it complains.
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "queries"))

from kql_lint import lint_file, main  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
PACK = REPO / "queries" / "kql"

HEADER = """\
// Title: fixture
// Purpose: a test fixture
// Chapter: 11
// Test: AT-11.1
// Tables: AgentsInfo
// NotRun: This query has not been run in a tenant.
"""


def write(tmp_path, body, header=HEADER, name="fixture.kql"):
    path = tmp_path / name
    path.write_text(header + "\n" + body, encoding="utf-8")
    return path


def inventory():
    import json

    return json.loads((REPO / "queries" / "schema-columns.json").read_text())["tables"]


def test_a_clean_query_passes(tmp_path):
    path = write(tmp_path, "AgentsInfo\n| project AgentId, AgentName, Platform\n")
    assert lint_file(path, inventory()) == []


def test_an_invented_column_is_caught(tmp_path):
    # The failure this tool exists for: plausible, parses fine, errors in the tenant.
    path = write(tmp_path, "AgentsInfo\n| project AgentId, AgentOwnerEmail\n")
    errs = lint_file(path, inventory())
    assert any("AgentOwnerEmail" in e for e in errs)


def test_a_misspelled_column_is_caught(tmp_path):
    path = write(tmp_path, "AgentsInfo\n| where AgentNmae == 'x'\n")
    errs = lint_file(path, inventory())
    assert any("AgentNmae" in e for e in errs)


def test_a_column_from_another_table_is_caught(tmp_path):
    # RiskLevel is real -- on AADRiskyAgents, which this query does not declare.
    path = write(tmp_path, "AgentsInfo\n| where RiskLevel == 'high'\n")
    errs = lint_file(path, inventory())
    assert any("RiskLevel" in e for e in errs)


def test_declaring_the_other_table_makes_its_columns_available(tmp_path):
    header = HEADER.replace("// Tables: AgentsInfo", "// Tables: AgentsInfo, AADRiskyAgents")
    path = write(
        tmp_path,
        "AgentsInfo\n| join (AADRiskyAgents | where RiskLevel == 'high') on $left."
        "AgentId == $right.Id\n",
        header=header,
    )
    assert lint_file(path, inventory()) == []


def test_reading_an_undeclared_table_is_caught(tmp_path):
    path = write(tmp_path, "AgentsInfo\n| union AADRiskyAgents\n")
    errs = lint_file(path, inventory())
    assert any("does not declare it" in e and "AADRiskyAgents" in e for e in errs)


def test_an_unknown_table_is_caught(tmp_path):
    header = HEADER.replace("// Tables: AgentsInfo", "// Tables: AgentActivityLog")
    path = write(tmp_path, "AgentActivityLog\n| take 10\n", header=header)
    errs = lint_file(path, inventory())
    assert any("not in the column inventory" in e for e in errs)


def test_a_string_literal_is_not_mistaken_for_a_column(tmp_path):
    # 'NotAColumn' is a filter value, not an identifier.
    path = write(tmp_path, "AgentsInfo\n| where Platform == 'NotAColumn'\n")
    assert lint_file(path, inventory()) == []


def test_locally_defined_names_are_allowed(tmp_path):
    path = write(
        tmp_path,
        "let cutoff = ago(7d);\nAgentsInfo\n| where Timestamp > cutoff\n"
        "| summarize Total = count() by Platform\n| where Total > 0\n",
    )
    assert lint_file(path, inventory()) == []


def test_an_allow_entry_suppresses_one_identifier(tmp_path):
    header = HEADER + "// Allow: SomeNewColumn\n"
    path = write(tmp_path, "AgentsInfo\n| project SomeNewColumn\n", header=header)
    assert lint_file(path, inventory()) == []


def test_a_stale_allow_entry_is_reported(tmp_path):
    # Exemptions rot. One the query no longer uses is a stale claim about the schema.
    header = HEADER + "// Allow: GoneAway\n"
    path = write(tmp_path, "AgentsInfo\n| project AgentId\n", header=header)
    errs = lint_file(path, inventory())
    assert any("stale" in e for e in errs)


def test_a_missing_header_is_caught(tmp_path):
    header = "// Title: fixture\n"
    path = write(tmp_path, "AgentsInfo\n| take 1\n", header=header)
    errs = lint_file(path, inventory())
    assert any("Tables" in e for e in errs)
    assert any("NotRun" in e for e in errs)


def test_a_guid_is_caught(tmp_path):
    path = write(
        tmp_path,
        "AgentsInfo\n| where AgentId == '00000000-1111-2222-3333-444444444444'\n",
    )
    errs = lint_file(path, inventory())
    assert any("GUID" in e for e in errs)


def test_a_tenant_domain_is_caught(tmp_path):
    path = write(tmp_path, "AgentsInfo\n| where AgentName has 'fabrikam.onmicrosoft.com'\n")
    errs = lint_file(path, inventory())
    assert any("tenant domain" in e for e in errs)


def test_a_lab_result_claim_is_caught(tmp_path):
    header = HEADER.replace(
        "// Purpose: a test fixture", "// Purpose: validated in the lab on a live tenant"
    )
    path = write(tmp_path, "AgentsInfo\n| take 1\n", header=header)
    errs = lint_file(path, inventory())
    assert any("lab-result claim" in e for e in errs)


def test_a_malformed_placeholder_is_caught(tmp_path):
    path = write(tmp_path, "AgentsInfo\n| where AgentId == '<Agent Id>'\n")
    errs = lint_file(path, inventory())
    assert any("placeholder" in e for e in errs)


def test_the_shipped_pack_is_clean():
    files = sorted(PACK.glob("*.kql"))
    assert files, "no queries found"
    inv = inventory()
    for path in files:
        assert lint_file(path, inv) == [], f"{path.name}: {lint_file(path, inv)}"


def test_the_cli_refuses_to_run_without_offline():
    """Only offline linting exists. Accepting the command silently would imply a live check."""
    assert main([str(PACK)]) == 1


def test_the_cli_exits_zero_on_the_shipped_pack():
    proc = subprocess.run(
        [sys.executable, str(REPO / "queries" / "kql_lint.py"), "--offline", str(PACK)],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout


def test_every_inventory_table_cites_a_source():
    for name, entry in inventory().items():
        assert entry.get("source"), f"{name} has no source page"
        assert entry.get("fetched"), f"{name} has no fetched date"
        assert entry.get("columns"), f"{name} has no columns"
