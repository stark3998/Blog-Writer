"""A hygiene check nobody has tested is a hygiene check that passes everything.

These feed it the things it is supposed to catch, and the lookalikes it must not.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_hygiene import EXCLUDED, REPO, main, scan  # noqa: E402


def check(tmp_path, text, name="sample.md"):
    path = tmp_path / name
    path.write_text(text, encoding="utf-8")
    return scan(path)


def test_a_guid_is_caught(tmp_path):
    out = check(tmp_path, "AgentId: 3f2a1b4c-5d6e-7f80-9a1b-2c3d4e5f6071\n")
    assert any("GUID" in p for p in out)


def test_a_tenant_domain_is_caught(tmp_path):
    out = check(tmp_path, "Sign in as admin@fabrikam.onmicrosoft.com\n")
    assert any("tenant domain" in p for p in out)


def test_the_bare_suffix_in_prose_is_not_caught(tmp_path):
    """Stating the rule is not breaking it, and a check that cannot tell gets switched off."""
    out = check(tmp_path, "Carry no tenant data: no `onmicrosoft.com` domains.\n")
    assert out == []


def test_a_lab_result_claim_is_caught(tmp_path):
    out = check(tmp_path, "This procedure was validated in the lab against a live tenant.\n")
    assert any("lab-result claim" in p for p in out)


def test_a_real_ip_address_is_caught(tmp_path):
    out = check(tmp_path, "Allow egress from 40.126.31.7\n")
    assert any("IP address" in p for p in out)


def test_documentation_ranges_are_allowed(tmp_path):
    out = check(tmp_path, "Allow egress from 192.0.2.44 and 203.0.113.9\n")
    assert out == []


def test_loopback_is_allowed(tmp_path):
    out = check(tmp_path, "The endpoint listens on 127.0.0.1\n")
    assert out == []


def test_a_four_part_version_is_flagged_and_that_is_deliberate(tmp_path):
    """A four-part version is indistinguishable from an address, so the check errs toward noise.

    A false positive costs a reword; a false negative puts a tenant's egress address in a public
    repository. Pin two-part versions, or name the file in EXCLUDED with a reason.
    """
    out = check(tmp_path, "Requires module version 7.4.1.0\n")
    assert any("IP address" in p for p in out)


def test_a_real_email_is_caught(tmp_path):
    out = check(tmp_path, "Contact jane.doe@fabrikam.co.uk for access.\n")
    assert any("e-mail address" in p for p in out)


def test_example_domains_are_allowed(tmp_path):
    out = check(tmp_path, "Use agent-operator@contoso.com and tester@example.com.\n")
    assert out == []


def test_a_clean_file_passes(tmp_path):
    out = check(tmp_path, "Use the placeholder <agent-app-id> and the domain contoso.com.\n")
    assert out == []


def test_every_exclusion_exists_and_has_a_reason():
    """A stale exclusion is a hole nobody is watching."""
    for rel, reason in EXCLUDED.items():
        assert (REPO / rel).exists(), f"stale exclusion: {rel}"
        assert reason.strip(), f"{rel} has no reason"


def test_the_repository_is_clean():
    assert main() == 0
