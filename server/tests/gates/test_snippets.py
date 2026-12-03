"""Gate 2's snippet check: names in code that no technical fact, source text or owner material
supports, and the verbatim budget's view of composed code (stored quotes and re-fetched pages)."""

from __future__ import annotations

import pytest

from blogwriter.domain.articles import GateName, GateVerdict
from blogwriter.domain.base import sha256_hex
from blogwriter.domain.common import MAX_QUOTE_CHARS, Citation, Quote
from blogwriter.domain.research import Brief, BriefClaim, BriefTechnicalFact
from blogwriter.domain.settings import Blocklist
from blogwriter.domain.stories import PovEntry
from blogwriter.domain.testing import SAMPLE_NOW, sample_document
from blogwriter.gates import SlopDetectors, run_gates
from blogwriter.gates.deterministic import deterministic_checks
from blogwriter.gates.factcheck import (
    PASSAGE_RUN_CHARS,
    _shared_chars,  # pyright: ignore[reportPrivateUsage]
)
from blogwriter.gates.inputs import load_inputs
from blogwriter.gates.originality import verbatim_counts, verbatim_findings
from blogwriter.gates.results import finalize
from blogwriter.gates.snippets import (
    CODE,
    SnippetToken,
    owner_texts,
    snippet_findings,
    snippet_tokens,
    unsupported_snippet_tokens,
)
from blogwriter.gates.testing import (
    BLOCKED_TERM,
    SAMPLE_BODY,
    gate_world,
    sample_brief,
    saved_blocklist,
    stored_article,
)
from blogwriter.jobs.testing import FakeClock

SOURCE = "src-mcp-safety"


def fact(kind: str, identifier: str, purpose: str = "What it is for.") -> BriefTechnicalFact:
    return BriefTechnicalFact.model_validate(
        {
            "id": f"tf-{sha256_hex(identifier)[:8]}",  # stable across runs (hash() is salted)
            "kind": kind,
            "identifier": identifier,
            "purpose": purpose,
            "citationId": SOURCE,
        }
    )


def technical_brief(**overrides: object) -> Brief:
    fields: dict[str, object] = {
        "citations": [
            Citation(
                id=SOURCE,
                url="https://techcommunity.microsoft.com/blog/security/mcp-safety/4543969",
                title="MCP safety evaluation with the Agent 365 CLI",
                domain="techcommunity.microsoft.com",
                allowlisted=True,
            )
        ],
        "technical_facts": [
            fact("command", "a365 develop-mcp evaluate", "Scores one MCP server."),
            fact("flag", "--server-url"),
            fact("flag", "--output-dir"),
            fact("flag", "--eval-engine"),
            fact("command", "Get-MgServicePrincipal"),
            fact("flag", "-Filter"),
            fact("table", "CloudAppEvents"),
            fact("value", "McpToolInvoked"),
            fact("api", "GET /servicePrincipals/{id}/appRoleAssignments"),
        ],
        "claims": [
            BriefClaim(
                id="cl-1",
                text="The --auth-token value stays in memory and goes only in the HTTP header.",
                citation_id=SOURCE,
                status="verified",
            )
        ],
    }
    fields.update(overrides)
    return sample_document(Brief, **fields)


GROUNDED = """Score the server before you connect an agent to it.

```powershell
$env:A365_MCP_AUTH_TOKEN = "<bearer-token>"
a365 develop-mcp evaluate --server-url https://mcp.contoso.com/mcp --output-dir "./eval"
a365 develop-mcp evaluate --server-url https://mcp.contoso.com/mcp --auth-token "<token>"
Get-MgServicePrincipal -Filter "displayName eq 'contoso-agent'" | Select-Object -Property Id
```

The evaluation writes an HTML and a JSON report.[^src-mcp-safety]

```kql
CloudAppEvents
| where ActionType == "McpToolInvoked"
| summarize calls = count() by AccountObjectId
```

```http
GET https://graph.microsoft.com/v1.0/servicePrincipals/<sp-id>/appRoleAssignments
```

```mermaid
flowchart TD
  Scan --> Review
```
"""


def kinds(tokens: list[SnippetToken]) -> list[tuple[str, str]]:
    return [(token.kind, token.text) for token in tokens]


# --------------------------------------------------------------------------------------------
# Reading code
# --------------------------------------------------------------------------------------------


def test_tokens_come_from_code_blocks_only() -> None:
    body = (
        "In prose, `--made-up` and Get-MgUser are not checked.\n\n"
        "```bash\naz ad sp list --display-name contoso-agent -o tsv\n```\n\n"
        "```mermaid\nflowchart TD\n  A --> B\n```\n"
    )
    assert kinds(snippet_tokens(body)) == [
        ("subcommand", "az ad sp list"),
        ("flag", "--display-name"),
    ]


def test_shell_and_powershell_tokens() -> None:
    body = """```powershell
$sp = Get-MgServicePrincipal -Filter "displayName eq 'x'" -All -ErrorAction Stop
$sp | ForEach-Object { Remove-MgServicePrincipal -ServicePrincipalId $_.Id -Confirm:$false }
Invoke-RestMethod -Uri "https://graph.microsoft.com/v1.0/me" -Headers $headers
```

```text
a365 develop-mcp evaluate --server-url <server-url> [--auth-token <auth-token>] [options]
```

```bash
# a comment with --not-a-flag
agt scan --policy policy.yaml \\
  --strict
curl -X POST "https://x.example/api?--quoted" --silent | jq --raw-output .id
gh extension install owner/repo --help
az group create contoso-rg --location westus
```
"""
    assert kinds(snippet_tokens(body)) == [
        ("cmdlet", "Get-MgServicePrincipal"),
        ("parameter", "-Filter"),
        ("parameter", "-All"),
        ("cmdlet", "Remove-MgServicePrincipal"),
        ("parameter", "-ServicePrincipalId"),
        ("graph-path", "/v1.0/me"),
        ("subcommand", "a365 develop-mcp evaluate"),
        ("flag", "--server-url"),
        ("flag", "--auth-token"),
        ("flag", "--policy"),
        ("flag", "--strict"),
        ("subcommand", "gh extension install"),
        ("subcommand", "az group create"),
        ("flag", "--location"),
    ]


def test_kql_tables_and_action_types() -> None:
    body = """```kql
// tool calls by agent
let window = 7d;
let McpCalls = CloudAppEvents
| where Timestamp > ago(window)
| where ActionType in ("McpToolInvoked", 'McpServerAdded');
McpCalls
| join kind=inner (IdentityLogonEvents | where ActionType == "LogonSuccess") on AccountObjectId
| union DeviceEvents, AlertEvidence
```
"""
    assert kinds(snippet_tokens(body)) == [
        ("action-type", "McpToolInvoked"),
        ("action-type", "McpServerAdded"),
        ("action-type", "LogonSuccess"),
        ("table", "CloudAppEvents"),
        ("table", "IdentityLogonEvents"),
        ("table", "DeviceEvents"),
        ("table", "AlertEvidence"),
    ]


def test_graph_paths_in_any_block() -> None:
    body = """```http
GET https://graph.microsoft.com/beta/servicePrincipals(appId='{app-id}')/owners
```

```json
{"uri": "/v1.0/users/<user-id>/memberOf?$top=5"}
```
"""
    assert kinds(snippet_tokens(body)) == [
        ("graph-path", "/beta/servicePrincipals(appId='{app-id}')/owners"),
        ("graph-path", "/v1.0/users/<user-id>/memberOf"),
    ]


def test_a_versioned_path_on_another_host_is_not_a_graph_path() -> None:
    body = """```http
POST https://manage.office.com/api/v1.0/<tenant-id>/activity/feed/subscriptions/start
GET https://mcp.contoso.com/beta/tools/list
GET https://graph.microsoft.us/v1.0/me
GET graph.microsoft.com/beta/me/memberOf
```
"""
    assert kinds(snippet_tokens(body)) == [
        ("graph-path", "/v1.0/me"),
        ("graph-path", "/beta/me/memberOf"),
    ]
    # Another host's path is not checked, so nothing has to support it.
    unrelated = "```bash\ncurl https://mcp.contoso.com/beta/tools/list\n```\n"
    assert unsupported_snippet_tokens(unrelated, brief=technical_brief()) == []


def test_token_spans_point_into_the_body() -> None:
    for token in snippet_tokens(GROUNDED):
        assert " ".join(GROUNDED[token.start : token.end].split()) == token.text


def test_only_a_command_is_a_cmdlet_and_prose_in_a_text_block_is_not() -> None:
    body = """```text
Read-Only access. Get-Started guide. Step-Up auth. Write-Back. Use-Case.
Get-MgUser -UserId <user-id>
```

```powershell
<# Read-Only for now.
   Use-Case notes. #>
Set-Mailbox -Identity <mailbox> -AccessRights Read-Only
Get-Command Get-MgUserMemberOf
```
"""
    assert kinds(snippet_tokens(body)) == [
        ("cmdlet", "Get-MgUser"),
        ("parameter", "-UserId"),
        ("cmdlet", "Set-Mailbox"),
        ("parameter", "-Identity"),
        ("parameter", "-AccessRights"),
    ]


def test_commands_behind_wrappers_keywords_and_launchers_are_read() -> None:
    body = """```bash
sudo -E a365 develop-mcp report --server-url x
env A365_LOG=debug a365 policy apply
cat servers.txt | xargs -I{} a365 develop-mcp evaluate --server-url {} --fail-on-warning
timeout 30 a365 develop-mcp evaluate --dry
for u in $(cat s.txt); do a365 develop-mcp report; done
if true; then gh secret set; fi
npx -y @azure/mcp@latest server start --enable-risk-scoring
uvx --from agent-governance-toolkit agt scan --fail-on-high
pipx run agt scan --strict
python -m agt scan --fail-on-high
python -m pip install --upgrade agt
docker run --rm -e KEY=1 mcr.microsoft.com/agt:latest scan --fail-on-high
SP_ID="$(az ad sp list --display-name x --show-risk -o tsv)"
```

```powershell
$grants=Get-MgAgentGrant -AgentId <agent-id>
[array]$owners = Get-MgServicePrincipalOwner -ServicePrincipalId $sp.Id
foreach ($sp in Get-MgServicePrincipal -All) { Evaluate-McpServer -FailOnWarning }
```
"""
    assert kinds(snippet_tokens(body)) == [
        ("subcommand", "a365 develop-mcp report"),
        ("flag", "--server-url"),
        ("subcommand", "a365 policy apply"),
        ("subcommand", "a365 develop-mcp evaluate"),
        ("flag", "--server-url"),
        ("flag", "--fail-on-warning"),
        ("subcommand", "a365 develop-mcp evaluate"),
        ("flag", "--dry"),
        ("subcommand", "a365 develop-mcp report"),
        ("subcommand", "gh secret set"),
        ("flag", "--enable-risk-scoring"),
        ("flag", "--fail-on-high"),
        ("flag", "--strict"),
        ("flag", "--fail-on-high"),
        ("flag", "--fail-on-high"),
        ("subcommand", "az ad sp list"),
        ("flag", "--display-name"),
        ("flag", "--show-risk"),
        ("cmdlet", "Get-MgAgentGrant"),
        ("parameter", "-AgentId"),
        ("cmdlet", "Get-MgServicePrincipalOwner"),
        ("parameter", "-ServicePrincipalId"),
        ("cmdlet", "Get-MgServicePrincipal"),
        ("parameter", "-All"),
        # Any Verb-Noun a PowerShell block runs is a cmdlet, approved verb or not.
        ("cmdlet", "Evaluate-McpServer"),
        ("parameter", "-FailOnWarning"),
    ]


@pytest.mark.parametrize(
    "block",
    [
        "```\na365 develop-mcp evaluate --fail-on-warning\n```",
        "```console\na365 develop-mcp evaluate --fail-on-warning\n```",
        "```azurecli-interactive\na365 develop-mcp evaluate --fail-on-warning\n```",
        "    a365 develop-mcp evaluate --fail-on-warning",
    ],
)
def test_untagged_indented_and_text_blocks_are_read_as_commands(block: str) -> None:
    body = f"Intro.\n\n{block}\n\nAfter.\n"
    assert kinds(unsupported_snippet_tokens(body, brief=technical_brief())) == [
        ("flag", "--fail-on-warning")
    ]


def test_data_inside_code_is_not_read_as_commands() -> None:
    body = """```bash
cat > policy.yaml <<'EOF'
rules:
  - match: --exec
    run: Get-MgMadeUp
EOF
echo "a << b" && a365 develop-mcp evaluate --server-url x
deploy() { agt scan --made-up; }
deploy --env prod
```

```powershell
$body = @"
{ "note": "Read-Only --not-a-flag" }
"@
function Get-AgentGrant {
    param([string]$Id)
    Get-MgServicePrincipal -Filter "id eq '$Id'"
}
Get-AgentGrant -Id '<sp-id>'
```
"""
    assert kinds(snippet_tokens(body)) == [
        ("subcommand", "a365 develop-mcp evaluate"),
        ("flag", "--server-url"),
        ("flag", "--made-up"),
        ("cmdlet", "Get-MgServicePrincipal"),
        ("parameter", "-Filter"),
    ]


def test_kql_reads_every_operator_and_table_position() -> None:
    body = """```kql
let calls = materialize(AgentToolEvents | where Timestamp > ago(1d));
let total = toscalar(McpAuditEvents | count);
(SignInRiskEvents | take 5);
CloudAppEvents
| where RawEventData has "https://mcp.contoso.com/x" and ActionType == "McpToolCalled"
| where ActionType !has "A" or ActionType has_cs "B" or ActionType contains_cs "C"
| where ActionType !contains "D" and ActionType !startswith "E" and ActionType endswith_cs 'F'
| where ActionType matches regex "Mcp(Tool|Server)"
```
"""
    found = [(token.kind, token.text, token.partial) for token in snippet_tokens(body)]
    assert found == [
        ("action-type", "McpToolCalled", False),
        ("action-type", "A", False),
        ("action-type", "B", False),
        # Substring operators compare a part of a name.
        ("action-type", "C", True),
        ("action-type", "D", True),
        ("action-type", "E", True),
        ("action-type", "F", True),
        # A regex is a pattern, not a name: not read.
        ("table", "AgentToolEvents", False),
        ("table", "McpAuditEvents", False),
        ("table", "SignInRiskEvents", False),
        ("table", "CloudAppEvents", False),
    ]


# --------------------------------------------------------------------------------------------
# What supports a name
# --------------------------------------------------------------------------------------------


def test_names_from_the_brief_and_its_sources_pass() -> None:
    # Facts, a claim (--auth-token), placeholders in the Graph path: all supported.
    assert unsupported_snippet_tokens(GROUNDED, brief=technical_brief()) == []


def test_invented_names_are_flagged_once_each() -> None:
    body = """```bash
a365 develop-mcp evaluate --server-url https://mcp.contoso.com/mcp --eval-mode strict
a365 develop-mcp evaluate --server-url https://mcp.contoso.com/mcp --eval-mode fast
a365 develop-mcp report --server-url https://mcp.contoso.com/mcp
a365 policy apply --file policy.yaml
```

```powershell
Get-MgServicePrincipalOwner -ServicePrincipalId "<sp-id>" -Filter "x"
Get-MgServicePrincipal -Top 5
```

```kql
CloudAppEvent
| where ActionType == "McpToolCalled"
```

```http
GET https://graph.microsoft.com/beta/servicePrincipals/{id}/appRoleAssignments
POST https://graph.microsoft.com/v1.0/servicePrincipals/{id}/owners
```
"""
    assert kinds(unsupported_snippet_tokens(body, brief=technical_brief())) == [
        ("flag", "--eval-mode"),
        ("subcommand", "a365 develop-mcp report"),
        ("subcommand", "a365 policy"),
        ("flag", "--file"),
        ("cmdlet", "Get-MgServicePrincipalOwner"),
        ("parameter", "-ServicePrincipalId"),
        ("parameter", "-Top"),
        ("action-type", "McpToolCalled"),
        ("table", "CloudAppEvent"),
        # A fact without a version supports the path on beta and v1.0; owners has no fact.
        ("graph-path", "/v1.0/servicePrincipals/{id}/owners"),
    ]


def test_a_graph_path_keeps_the_version_its_fact_names() -> None:
    brief = technical_brief(
        technical_facts=[fact("api", "GET /v1.0/servicePrincipals/{id}/owners")], claims=[]
    )
    body = """```http
GET https://graph.microsoft.com/v1.0/servicePrincipals/<sp-id>/owners
GET https://graph.microsoft.com/beta/servicePrincipals/{id}/owners
```
"""
    assert kinds(unsupported_snippet_tokens(body, brief=brief)) == [
        ("graph-path", "/beta/servicePrincipals/{id}/owners")
    ]


def test_names_match_whole_and_case_insensitively() -> None:
    brief = technical_brief(technical_facts=[fact("flag", "--server-url")], claims=[])
    whole = "```bash\nagt scan --server --SERVER-URL x\n```\n"
    assert kinds(unsupported_snippet_tokens(whole, brief=brief)) == [("flag", "--server")]


def test_the_owner_material_supports_names_too() -> None:
    body = "```bash\nagt scan --baseline last-week\n```\n"
    brief = technical_brief()
    assert kinds(unsupported_snippet_tokens(body, brief=brief)) == [("flag", "--baseline")]
    pov = sample_document(
        PovEntry, statement="Run agt scan with --baseline before every release.", pillar="agents"
    )
    owner = owner_texts(povs=[pov])
    assert unsupported_snippet_tokens(body, brief=brief, owner=owner) == []


def test_the_text_stored_for_citations_supports_names() -> None:
    body = "```powershell\nConnect-MgGraph -Scopes Application.Read.All\n```\n"
    bare = technical_brief(technical_facts=[], claims=[])
    assert kinds(unsupported_snippet_tokens(body, brief=bare)) == [
        ("cmdlet", "Connect-MgGraph"),
        ("parameter", "-Scopes"),
    ]
    quoted = bare.model_copy(
        update={
            "quotes": [
                Quote(id="q1", citation_id=SOURCE, text="Run Connect-MgGraph with -Scopes first.")
            ]
        }
    )
    assert unsupported_snippet_tokens(body, brief=quoted) == []


def test_a_facts_purpose_supports_no_name() -> None:
    # A purpose is the model's own line: a flag only a purpose names is still unsupported.
    brief = technical_brief(
        technical_facts=[
            fact(
                "command",
                "a365 develop-mcp evaluate",
                "Scores one server; add --made-up-flag to fail the build.",
            )
        ],
        claims=[],
    )
    body = "```bash\na365 develop-mcp evaluate --made-up-flag\n```\n"
    assert kinds(unsupported_snippet_tokens(body, brief=brief)) == [("flag", "--made-up-flag")]


def test_the_words_after_a_command_fact_are_its_arguments() -> None:
    brief = technical_brief(
        technical_facts=[
            fact("command", "gh secret set"),
            fact("command", "a365 develop-mcp evaluate"),
        ],
        claims=[BriefClaim(id="cl-1", text="Run az ad sp list first.", citation_id=SOURCE)],
    )
    body = """```bash
gh secret set mysecret
a365 develop-mcp evaluate staging
a365 develop-mcp report
az ad sp list everything
```
"""
    # Only a command fact ends a path: "az ad sp list" is in a claim, not a command fact.
    assert kinds(unsupported_snippet_tokens(body, brief=brief)) == [
        ("subcommand", "a365 develop-mcp report"),
        ("subcommand", "az ad sp list everything"),
    ]


def test_kql_tables_and_action_types_need_their_exact_spelling() -> None:
    claim = BriefClaim(
        id="cl-1",
        text="Agents that call unscored servers log McpToolCalled events.",
        citation_id=SOURCE,
    )
    body = """```kql
Agents
| where ActionType == "McpToolCalled"
```

```kql
CloudAppevents
| where ActionType startswith "McpTool" or ActionType contains "Invoked"
| where ActionType has "Mcp"
```
"""
    brief = technical_brief(claims=[claim])
    # Prose (a claim) never supports a bare KQL word, and the case must match a fact.
    assert kinds(unsupported_snippet_tokens(body, brief=brief)) == [
        ("action-type", "McpToolCalled"),
        ("table", "Agents"),
        ("action-type", "Mcp"),
        ("table", "CloudAppevents"),
    ]
    quoted = brief.model_copy(
        update={
            "quotes": [
                Quote(id="q1", citation_id=SOURCE, text="Each call logs McpToolCalled in Agents.")
            ]
        }
    )
    assert kinds(unsupported_snippet_tokens(body, brief=quoted)) == [
        ("action-type", "Mcp"),
        ("table", "CloudAppevents"),
    ]


def test_ordinary_cli_and_powershell_usage_passes() -> None:
    brief = technical_brief(
        technical_facts=[
            fact("command", "az ad sp list"),
            fact("command", "gh pr list"),
            fact("command", "Get-MgServicePrincipal"),
        ],
        claims=[],
    )
    body = """```bash
az login --tenant <tenant-id> --use-device-code
az account set --subscription <subscription-id>
az ad sp list --query "[].appId" --output tsv --only-show-errors
azd auth login
gh auth login --with-token < token.txt
gh pr list --repo contoso/agents --json number --jq '.[].number'
```

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
Install-Module Microsoft.Graph -Scope CurrentUser
Start-Transcript -Path ./audit.log
$id = New-Guid
Invoke-Command -ScriptBlock { Get-MgServicePrincipal }
Stop-Transcript
```
"""
    assert unsupported_snippet_tokens(body, brief=brief) == []


def test_a_powershell_subexpression_in_a_graph_path_is_a_placeholder() -> None:
    brief = technical_brief(
        technical_facts=[fact("api", "GET /users/{id}/memberOf"), fact("command", "Get-MgUser")],
        claims=[],
    )
    body = """```powershell
$user = Get-MgUser -UserId <user-id>
Invoke-RestMethod -Uri "https://graph.microsoft.com/v1.0/users/$($user.Id)/memberOf"
```
"""
    assert kinds(unsupported_snippet_tokens(body, brief=brief)) == [("parameter", "-UserId")]


def test_a_graph_fact_without_its_leading_slash_supports_the_path() -> None:
    brief = technical_brief(
        technical_facts=[fact("api", "servicePrincipals/{id}/appRoleAssignments")], claims=[]
    )
    body = (
        "```http\nGET https://graph.microsoft.com/v1.0/servicePrincipals/<sp-id>/"
        "appRoleAssignments\nGET https://graph.microsoft.com/v1.0/servicePrincipals/<sp-id>/"
        "owners\n```\n"
    )
    assert kinds(unsupported_snippet_tokens(body, brief=brief)) == [
        ("graph-path", "/v1.0/servicePrincipals/<sp-id>/owners")
    ]


def test_an_article_without_a_brief_is_not_checked() -> None:
    body = "```bash\nagt scan --anything\n```\n"
    assert unsupported_snippet_tokens(body, brief=None) == []
    assert snippet_findings(body, brief=None) == []


def test_findings_name_the_token_and_block_overridably() -> None:
    body = "Intro.\n\n```bash\na365 develop-mcp evaluate --eval-mode strict\n```\n"
    (finding,) = snippet_findings(body, brief=technical_brief())
    assert finding.code == CODE == "unsupported-snippet-token"
    assert finding.severity == "block"
    assert finding.overridable
    assert finding.quote == "--eval-mode"
    assert "`--eval-mode`" in finding.message
    assert finding.start is not None
    assert body[finding.start : finding.end] == "--eval-mode"


# --------------------------------------------------------------------------------------------
# In the gate
# --------------------------------------------------------------------------------------------


async def test_gate_2_fails_overridably_on_an_unsupported_name() -> None:
    w = await gate_world()
    inputs = await load_inputs(w.services.store, w.article, now=SAMPLE_NOW, site=True)
    invented = stored_article(
        brief_id=w.brief.id,
        owner_signals=w.article.owner_signals,
        markdown=SAMPLE_BODY.replace(
            "## What I would change",
            "```powershell\nGet-MgUserMemberOf -UserId <user-id> -Recursive\n```\n\n"
            "## What I would change",
        ),
    )
    checks = deterministic_checks(
        invented,
        inputs,
        slop=SlopDetectors(),
        site_host=None,
        content_sha256=invented.compute_sha256(),
        now=FakeClock().now(),
    )
    draft = checks.drafts[GateName.FACT_CHECK]
    assert [(f.code, f.quote) for f in draft.findings] == [
        ("unsupported-snippet-token", "Get-MgUserMemberOf"),
        ("unsupported-snippet-token", "-UserId"),
        ("unsupported-snippet-token", "-Recursive"),
    ]
    result = finalize(draft, ran_at=SAMPLE_NOW)
    assert result.verdict is GateVerdict.FAIL
    assert result.overridable  # the owner may publish by hand, never auto-publish
    clean = deterministic_checks(
        w.article,
        inputs,
        slop=SlopDetectors(),
        site_host=None,
        content_sha256=w.article.compute_sha256(),
        now=FakeClock().now(),
    )
    assert clean.drafts[GateName.FACT_CHECK].findings == []


def test_findings_never_carry_a_blocklisted_name() -> None:
    body = (
        "Intro.\n\n```bash\na365 develop-mcp evaluate --contoso-tenant x --eval-mode strict\n```\n"
    )
    brief = technical_brief()
    findings = snippet_findings(body, brief=brief, blocklist=saved_blocklist())
    assert [(finding.code, finding.quote, finding.overridable) for finding in findings] == [
        (CODE, None, True),
        (CODE, "--eval-mode", True),
    ]
    hidden = findings[0]
    assert BLOCKED_TERM.casefold() not in hidden.model_dump_json().casefold()
    assert body[hidden.start or 0 : hidden.end] == "--contoso-tenant"  # the span still points
    assert "`--eval-mode`" in findings[1].message
    # Until the owner saves a blocklist, no name can be cleared, so none is shown.
    unset = snippet_findings(body, brief=brief, blocklist=Blocklist.default(SAMPLE_NOW))
    assert [finding.quote for finding in unset] == [None, None]
    # Without a blocklist to check against (the revise loop's own use), names are shown.
    assert [finding.quote for finding in snippet_findings(body, brief=brief)] == [
        "--contoso-tenant",
        "--eval-mode",
    ]


async def test_a_blocklist_hit_in_code_never_reaches_the_report() -> None:
    w = await gate_world()
    body = w.article.markdown.replace(
        "## What I would change",
        f"```bash\nagt scan --{BLOCKED_TERM.lower()}-tenant x\n```\n\n## What I would change",
    )
    report = await run_gates(
        w.article.model_copy(update={"markdown": body}), services=w.services, origin="owner"
    )
    gate2 = report.result(GateName.FACT_CHECK)
    assert gate2 is not None
    # The run stops after the deterministic step; gate 2 keeps the snippet finding, nameless.
    snippets = [finding for finding in gate2.findings if finding.code == CODE]
    assert [(finding.quote, finding.overridable) for finding in snippets] == [(None, True)]
    assert BLOCKED_TERM.casefold() not in report.model_dump_json().casefold()


# --------------------------------------------------------------------------------------------
# The verbatim budget and composed code
# --------------------------------------------------------------------------------------------


@pytest.mark.parametrize("repeats", [1, 12])
def test_code_composed_from_facts_does_not_count_against_the_verbatim_budget(
    repeats: int,
) -> None:
    long_name = "Get-MgServicePrincipalAppRoleAssignment"
    brief = sample_brief(
        technical_facts=[
            BriefTechnicalFact(
                id="tf-1",
                kind="command",
                identifier=long_name,
                purpose="Lists the app roles granted to a service principal.",
                citation_id="src-entra",
            ),
            BriefTechnicalFact(
                id="tf-2",
                kind="flag",
                identifier="-ServicePrincipalId",
                purpose="The service principal to read.",
                citation_id="src-entra",
            ),
        ]
    )
    lines = "\n".join(f'{long_name} -ServicePrincipalId "<sp-id-{n}>"' for n in range(repeats))
    body = f"Read the grants.[^src-entra]\n\n```powershell\n{lines}\n```\n"
    if repeats > 1:  # far more than 200 characters of the source's names
        assert len(long_name) * repeats > MAX_QUOTE_CHARS
    assert verbatim_findings(body, brief) == []
    assert unsupported_snippet_tokens(body, brief=brief) == []


def test_code_that_repeats_a_stored_quote_still_counts() -> None:
    quote = "Plan the attribute mapping before you migrate applications."
    brief = sample_brief()  # its quote is that sentence
    lines = "\n".join(f"# {quote}" for _ in range(4))
    body = f"Plan it.[^src-entra]\n\n```bash\n{lines}\n```\n"
    findings = verbatim_findings(body, brief)
    assert [finding.code for finding in findings] == ["verbatim-budget"]


GRAPH_CMDLETS = (
    "Get-MgServicePrincipalAppRoleAssignment",
    "New-MgServicePrincipalAppRoleAssignment",
    "Remove-MgServicePrincipalAppRoleAssignment",
    "Get-MgServicePrincipalAppRoleAssignedTo",
)


def graph_brief(**overrides: object) -> Brief:
    facts = [
        BriefTechnicalFact(
            id=f"tf-{index + 1}",
            kind="command",
            identifier=name,
            purpose="Works with the app roles granted to a service principal.",
            citation_id="src-entra",
        )
        for index, name in enumerate(GRAPH_CMDLETS)
    ]
    facts.append(
        BriefTechnicalFact(
            id="tf-9",
            kind="flag",
            identifier="-ServicePrincipalId",
            purpose="The service principal to read.",
            citation_id="src-entra",
        )
    )
    return sample_brief(technical_facts=facts, quotes=[], **overrides)


def test_a_quote_that_names_a_fact_does_not_charge_every_use_of_it() -> None:
    name = GRAPH_CMDLETS[0]
    quote = f"Use {name} to list the app roles an agent holds."
    brief = graph_brief().model_copy(
        update={"quotes": [Quote(id="q1", citation_id="src-entra", text=quote)]}
    )
    lines = "\n".join(f'{name} -ServicePrincipalId "<sp-id-{n}>"' for n in range(6))
    body = f"Read the grants.[^src-entra]\n\n```powershell\n{lines}\n```\n\n{name} lists them.\n"
    assert len(name) * 7 > MAX_QUOTE_CHARS
    assert verbatim_counts(body, brief) == {}
    assert verbatim_findings(body, brief) == []
    # A copied quote still counts in full, its names included.
    copied = f"{body}\nThe docs: {quote}\nAgain: {quote}\nOnce more: {quote}\n"
    chars, _ = verbatim_counts(copied, brief)["src-entra"]
    assert chars >= 3 * len(quote) - 3
    assert [finding.code for finding in verbatim_findings(copied, brief)] == ["verbatim-budget"]


def test_code_built_from_fact_names_is_not_a_copy_of_the_refetched_page() -> None:
    names = graph_brief().name_mask()
    page = " ".join(f"{cmdlet} -ServicePrincipalId $servicePrincipalId" for cmdlet in GRAPH_CMDLETS)
    code = "\n".join(f"{cmdlet} -ServicePrincipalId $sp.Id" for cmdlet in GRAPH_CMDLETS)
    body = f"```powershell\n{code}\n```\n"
    assert _shared_chars(body, page) > MAX_QUOTE_CHARS  # names alone, counted as text
    assert _shared_chars(body, page, names) == 0
    # Copying the page's own example still counts, names and all.
    assert _shared_chars(f"As shown: {page}.", page, names) == len(page)


def test_a_page_run_counts_once_however_often_the_body_repeats_it() -> None:
    page = (
        "To score a server, run: a365 develop-mcp evaluate --server-url <server-url> "
        "--output-dir ./reports and read the HTML report."
    )
    line = "a365 develop-mcp evaluate --server-url <server-url> --output-dir ./reports"
    assert len(line) >= PASSAGE_RUN_CHARS
    body = "```bash\n" + "\n".join(line for _ in range(5)) + "\n```\n"
    assert len(line) <= _shared_chars(body, page) <= len(line) + 3
