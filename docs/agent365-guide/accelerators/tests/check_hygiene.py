#!/usr/bin/env python3
"""Fail the build if tenant data or a lab-result claim reaches the repository.

The awkward part of a check like this is that the checker has to contain the patterns it looks
for, and so does the test proving the checker works. A naive grep flags all three and gets
switched off, which is the worst outcome available.

So the exclusions here are a short, explicit, named list with a reason attached to each, and the
list is verified: a path that no longer exists fails the build rather than quietly widening the
hole. No wildcards, no directory-level exemptions.

Usage:
    python3 tests/check_hygiene.py          # from the repository root
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]

SCANNED_SUFFIXES = {".ps1", ".py", ".kql", ".md", ".json", ".yml", ".yaml", ".cff"}

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "venv", "out"}

# Files that must contain these patterns to do their job. Each needs a reason, and each must
# exist -- a stale exclusion is a hole nobody is watching.
EXCLUDED = {
    "queries/kql_lint.py": "the linter holds the patterns it searches for",
    "tests/test_kql_lint.py": "the fixtures that prove the linter catches them",
    "tests/check_hygiene.py": "this file",
    "tests/test_check_hygiene.py": "the fixtures that prove this file catches them",
}

# A real tenant domain has a label in front of it. A bare mention of the suffix in prose, as in
# the contributing rules, is the rule being stated rather than broken.
TENANT_DOMAIN = re.compile(r"\b[a-z0-9][a-z0-9-]*\.onmicrosoft\.com", re.IGNORECASE)

GUID = re.compile(
    r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b"
)

LAB_CLAIM = re.compile(
    r"validated in (the )?lab|lab-validated|we (ran|tested|observed)|in our lab", re.IGNORECASE
)

# Dotted quads that are not in the documentation ranges reserved for examples.
IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
DOC_IP_PREFIXES = ("192.0.2.", "198.51.100.", "203.0.113.", "0.0.0.0", "127.0.0.1", "255.255.255.")

EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
ALLOWED_EMAIL_DOMAINS = ("contoso.com", "example.com", "example.net", "example.org")

CHECKS = [
    ("a GUID", GUID, "use a placeholder such as <agent-app-id>"),
    ("a tenant domain", TENANT_DOMAIN, "use contoso.com or example.com"),
    ("a lab-result claim", LAB_CLAIM, "nothing in this repository has been run"),
]


def files_to_scan() -> list[Path]:
    out = []
    for path in sorted(REPO.rglob("*")):
        if not path.is_file() or path.suffix not in SCANNED_SUFFIXES:
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(REPO).parts):
            continue
        if path.relative_to(REPO).as_posix() in EXCLUDED:
            continue
        out.append(path)
    return out


def scan(path: Path, rel: str | None = None) -> list[str]:
    problems = []
    if rel is None:
        try:
            rel = path.relative_to(REPO).as_posix()
        except ValueError:
            rel = path.name
    for lineno, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for label, pattern, fix in CHECKS:
            m = pattern.search(line)
            if m:
                problems.append(f"{rel}:{lineno}: {label} ({m.group(0)!r}); {fix}")
        for m in IPV4.finditer(line):
            value = m.group(0)
            if not value.startswith(DOC_IP_PREFIXES):
                # A version number such as 7.0.1.2 is not an address; require four plausible octets.
                parts = value.split(".")
                if all(p.isdigit() and int(p) < 256 for p in parts) and int(parts[0]) > 0:
                    problems.append(
                        f"{rel}:{lineno}: an IP address ({value}); use a 192.0.2.0/24 example"
                    )
        for m in EMAIL.finditer(line):
            domain = m.group(0).rsplit("@", 1)[1].lower()
            if not domain.endswith(ALLOWED_EMAIL_DOMAINS):
                problems.append(
                    f"{rel}:{lineno}: an e-mail address ({m.group(0)}); "
                    f"use contoso.com or example.com"
                )
    return problems


def main() -> int:
    stale = [p for p in EXCLUDED if not (REPO / p).exists()]
    if stale:
        for p in stale:
            print(f"ERROR\tstale exclusion: {p} no longer exists; remove it from EXCLUDED")
        return 1

    problems: list[str] = []
    files = files_to_scan()
    for path in files:
        problems.extend(scan(path))

    for problem in problems:
        print(f"ERROR\t{problem}")

    print(
        f"\n{len(files)} file(s) scanned, {len(EXCLUDED)} excluded by name, "
        f"{len(problems)} problem(s)"
    )
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
