#!/usr/bin/env python3
"""Lint the KQL evidence pack against the cited Microsoft schema pages.

A query that names a column no schema page lists is the failure mode this catches. It looks
correct, it parses, and in a tenant it returns an error at the worst possible moment -- usually
while someone is trying to establish whether a control refused something. The linter checks every
identifier in a query against a column inventory generated from Microsoft's own table-reference
pages, so a typo or a column that quietly disappeared from a page fails here instead of there.

It also enforces the pack's own rules: every query names the chapter and the acceptance test it
serves, declares the tables it reads, and carries no tenant identifiers.

Nothing here contacts Azure or Microsoft 365, and nothing is executed. The inventory is a committed
file; rebuild it with build_schema_columns.py when a schema page's date moves.

Usage:
    python3 kql_lint.py --offline queries/kql

Exit code 0 when every query passes, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

INVENTORY = Path(__file__).parent / "schema-columns.json"

REQUIRED_HEADERS = ("Title", "Purpose", "Chapter", "Test", "Tables", "NotRun")

# KQL keywords, operators, aggregation and scalar functions that may appear as bare identifiers.
KEYWORDS = {
    # tabular operators
    "where", "project", "project-away", "project-rename", "project-keep", "project-reorder",
    "extend", "summarize", "order", "sort", "top", "take", "limit", "count", "distinct",
    "union", "join", "lookup", "mv-expand", "mv-apply", "parse", "parse-where", "render",
    "evaluate", "invoke", "range", "sample", "serialize", "let", "datatable", "print",
    "search", "find", "getschema", "as", "on", "kind", "by", "asc", "desc", "nulls",
    "first", "last", "hint", "with", "step", "from", "to", "in", "has", "contains",
    "startswith", "endswith", "matches", "regex", "between", "and", "or", "not", "has_any",
    "has_all", "hasprefix", "hassuffix", "notcontains",
    # join kinds
    "inner", "innerunique", "leftouter", "rightouter", "fullouter", "leftanti", "rightanti",
    "leftsemi", "rightsemi", "anti", "semi", "left", "right",
    # scalar and aggregation functions
    "ago", "now", "datetime", "timespan", "bin", "floor", "todatetime", "totimespan",
    "tostring", "toint", "tolong", "toreal", "todouble", "tobool", "toguid", "todynamic",
    "parse_json", "parse_xml", "parse_url", "parse_urlquery", "extract", "extract_all",
    "split", "strcat", "strcat_delim", "strlen", "substring", "replace", "replace_string",
    "replace_regex", "trim", "trim_start", "trim_end", "tolower", "toupper", "indexof",
    "isempty", "isnotempty", "isnull", "isnotnull", "isfinite", "isnan", "coalesce", "iff",
    "iif", "case", "min_of", "max_of", "array_length", "array_index_of", "array_slice",
    "array_sort_asc", "array_sort_desc", "bag_keys", "bag_merge", "pack", "pack_array",
    "pack_dictionary", "set_union", "set_intersect", "set_difference", "set_has_element",
    "countif", "dcount", "dcountif", "sum", "sumif", "avg", "avgif", "min", "max",
    "make_list", "make_list_if", "make_set", "make_set_if", "make_bag", "percentile",
    "percentiles", "stdev", "variance", "any", "anyif", "arg_min", "arg_max", "take_any",
    "startofday", "endofday", "startofweek", "endofweek", "startofmonth", "endofmonth",
    "startofyear", "endofyear", "dayofweek", "dayofmonth", "dayofyear", "hourofday",
    "monthofyear", "getyear", "getmonth", "format_datetime", "format_timespan", "datetime_diff",
    "datetime_add", "datetime_part", "unixtime_seconds_todatetime", "row_number", "prev", "next",
    "materialize", "toscalar", "column_ifexists", "ingestion_time", "has_ipv4", "ipv4_is_private",
    "ipv4_is_in_range", "geo_info_from_ip_address", "hash_sha256", "tohex", "base64_decode_tostring",
    "series_fill_const", "make-series", "default", "dynamic", "bool", "int", "long", "real",
    "string", "guid", "set", "true", "false", "null", "all", "others", "typeof", "externaldata",
}

GUID_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
LAB_CLAIM_RE = re.compile(
    r"validated in (the )?lab|lab-validated|we (ran|tested|observed)|in our lab", re.IGNORECASE
)
IDENT_RE = re.compile(r"\b([A-Za-z_][A-Za-z0-9_]*)\b")
# Names a query creates for itself: summarize/extend/project-rename targets and let bindings.
ASSIGN_RE = re.compile(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*=(?!=)")
LET_RE = re.compile(r"\blet\s+([A-Za-z_][A-Za-z0-9_]*)\s*=")
STRING_RE = re.compile(r"'[^']*'|\"[^\"]*\"")
PLACEHOLDER_RE = re.compile(r"<[a-z][a-z0-9-]*>")


def split_header(text: str) -> tuple[dict, list[str], str]:
    """Return (headers, header_comment_lines, query_body)."""
    headers: dict[str, str] = {}
    comments: list[str] = []
    body_lines: list[str] = []
    in_header = True
    for line in text.splitlines():
        stripped = line.strip()
        if in_header and stripped.startswith("//"):
            comments.append(stripped)
            inner = stripped[2:].strip()
            if ":" in inner:
                k, _, v = inner.partition(":")
                k = k.strip()
                if k and k[0].isupper() and " " not in k:
                    headers.setdefault(k, v.strip())
            continue
        if in_header and not stripped:
            continue
        in_header = False
        body_lines.append(line)
    return headers, comments, "\n".join(body_lines)


def lint_file(path: Path, inventory: dict) -> list[str]:
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    headers, _comments, body = split_header(text)

    for key in REQUIRED_HEADERS:
        if not headers.get(key):
            errors.append(f"missing required header '// {key}:'")

    if not body.strip():
        errors.append("no query body")
        return errors

    # Tables must be declared, and each must exist in the inventory.
    declared = [t.strip() for t in headers.get("Tables", "").split(",") if t.strip()]
    known_cols: set[str] = set()
    for table in declared:
        entry = inventory.get(table)
        if entry is None:
            errors.append(
                f"table '{table}' is not in the column inventory; "
                f"add its schema page and rebuild with build_schema_columns.py"
            )
            continue
        known_cols.update(entry["columns"])
        if not entry.get("source"):
            errors.append(f"table '{table}' has no cited source page in the inventory")

    # Every table named in the body must be declared, so the header cannot drift from the query.
    for table in inventory:
        if re.search(rf"(?<![A-Za-z0-9_]){re.escape(table)}(?![A-Za-z0-9_])", body):
            if table not in declared:
                errors.append(f"query reads '{table}' but the Tables header does not declare it")

    # Identifier check. Strip string literals first: a column name inside a filter value is data.
    stripped_body = STRING_RE.sub("''", body)
    locally_defined = set(ASSIGN_RE.findall(stripped_body)) | set(LET_RE.findall(stripped_body))
    allowed = {a.strip() for a in headers.get("Allow", "").split(",") if a.strip()}
    table_names = set(inventory)

    unknown: list[str] = []
    for ident in IDENT_RE.findall(stripped_body):
        if ident.lower() in KEYWORDS or ident in KEYWORDS:
            continue
        if ident in known_cols or ident in locally_defined or ident in allowed:
            continue
        if ident in table_names or ident in declared:
            continue
        if ident not in unknown:
            unknown.append(ident)
    for ident in unknown:
        errors.append(
            f"'{ident}' is not a column on any declared table; "
            f"fix the name, declare the table, or justify it with '// Allow: {ident}'"
        )

    # Anything in Allow that the query no longer uses is stale, and stale exemptions rot.
    for name in sorted(allowed):
        if not re.search(rf"(?<![A-Za-z0-9_]){re.escape(name)}(?![A-Za-z0-9_])", stripped_body):
            errors.append(f"'// Allow: {name}' is stale; the query no longer uses it")

    # Hygiene.
    if GUID_RE.search(text):
        errors.append("a GUID is present; use a placeholder such as <agent-app-id>")
    if "onmicrosoft.com" in text:
        errors.append("a tenant domain is present; use contoso.com or example.com")
    if LAB_CLAIM_RE.search(text):
        errors.append("a lab-result claim is present; nothing in this repository has been run")
    if headers.get("NotRun", "").strip().lower() in ("", "false", "no"):
        errors.append("the NotRun header must state that this query has not been run in a tenant")

    for literal in STRING_RE.findall(text):
        inner = literal[1:-1]
        if inner.startswith("<") and inner.endswith(">") and not PLACEHOLDER_RE.fullmatch(inner):
            errors.append(f"placeholder {literal} should be lower-case-hyphenated, e.g. <agent-id>")

    return errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("paths", nargs="+", type=Path, help=".kql files or directories")
    ap.add_argument(
        "--offline",
        action="store_true",
        help="lint against the committed column inventory without fetching anything",
    )
    args = ap.parse_args(argv)

    if not args.offline:
        print(
            "ERROR\tonly --offline linting is implemented. The inventory is a committed file; "
            "rebuild it with build_schema_columns.py against fetched pages."
        )
        return 1

    if not INVENTORY.exists():
        print(f"ERROR\tno column inventory at {INVENTORY}; run build_schema_columns.py")
        return 1
    inventory = json.loads(INVENTORY.read_text(encoding="utf-8"))["tables"]

    files: list[Path] = []
    for p in args.paths:
        files.extend(sorted(p.rglob("*.kql")) if p.is_dir() else [p])
    if not files:
        print("ERROR\tno .kql files found")
        return 1

    total = 0
    for path in files:
        errs = lint_file(path, inventory)
        for e in errs:
            print(f"ERROR\t{path.name}\t{e}")
        total += len(errs)
        if not errs:
            print(f"{path.name}: ok")

    print(f"\n{len(files)} quer{'y' if len(files) == 1 else 'ies'}, {total} error(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
