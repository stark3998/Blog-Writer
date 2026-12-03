"""Gate 2's snippet check: names in code that nothing in the material supports.

The drafter composes code and configuration from the brief's technical facts
(``Brief.technicalFacts``), with placeholder values. This check is deterministic (no model, no
network): it reads the article's code blocks (fenced, untagged or indented; Mermaid diagrams
aside), picks out the identifiers below and flags every one that appears in none of

- the brief's technical facts (their identifiers; a fact's purpose is the model's own line and
  supports no name),
- the text stored for the brief's citations (claims, quotes, findings, statistics, titles),
- the owner's material (stories, POVs, interview answers).

A KQL table or an ActionType is one bare word that prose can hold by accident ("Agents that
call..."), so it needs its exact spelling, case included, in a fact's identifier, a quote or
the owner's material.

Each distinct token is one ``unsupported-snippet-token`` finding: it blocks, overridably, so the
article goes to review and never auto-publishes, and the owner may override it with a reason
once they checked the name against the source. The token is in the message and in ``quote``,
unless it matches the blocklist (or the blocklist is not set up): then neither names it, and
only the span points at it. An article without a brief is not checked (its code is the owner's
own).

=================  ======================================================================
token              where
=================  ======================================================================
``flag``           a ``--long-flag`` of a product CLI, a product cmdlet or an unknown tool
                   (not one of a generic tool such as ``curl``, ``jq`` or ``git``, nor a
                   CLI's global flag such as ``az``'s ``--query`` or ``gh``'s ``--json``)
``parameter``      a ``-PascalCase`` parameter of a product cmdlet (common parameters such
                   as ``-ErrorAction`` aside)
``cmdlet``         a ``Verb-Noun`` command (generic built-ins such as ``Select-Object`` or
                   ``Invoke-RestMethod``, and functions the block defines, aside)
``subcommand``     ``a365``, ``az``, ``azd``, ``gh``, ``mgc`` or ``m365`` with its subcommand
                   words (``az ad sp list``); sign-in, account and set-up commands
                   (``az login``, ``az account set``, ``gh auth login``) aside
``table``          the table a KQL query reads (also after ``union``, ``join``, ``lookup``,
                   ``materialize(``, ``toscalar(`` and an opening parenthesis)
``action-type``    a string a KQL query compares with ``ActionType`` (after ``contains``,
                   ``startswith``, ``endswith``, ``hasprefix`` or ``hassuffix``, a part of a
                   supported name passes); a ``matches regex`` pattern is not a name
``graph-path``     a Microsoft Graph path (``/v1.0/...`` or ``/beta/...``) after a Graph host
                   or with no host (another host's ``/v1.0/...`` is not Graph); a
                   placeholder segment (``{id}``, ``<id>``, a GUID, ``$var``, ``$(...)``)
                   matches any placeholder
=================  ======================================================================

**Commands.** A command is the first word of a simple command (a line, or the part of one after
``|``, ``;``, ``&``, ``(`` or ``)``, and in PowerShell also ``{`` or ``}``), after assignments
(``X=1``, ``$x =``, ``$x=``), keywords (``if``, ``do``, ``then``, ``return``, ``in``...) and
wrappers that run the command after their options (``sudo -E``, ``env``, ``xargs -I{}``,
``timeout 30``, ``nohup``). A launcher (``npx``, ``uvx``, ``bunx``, ``pipx run``, ``uv run``,
``python -m``) runs the package after its options: a product CLI's subcommands are checked, any
other package's flags like an unknown tool's (an everyday tool's, ``python -m pip``, are not);
``docker run`` (or ``podman run``) runs the command after its image.
Only a command is a cmdlet: a ``Verb-Noun`` argument (``-AccessRights Read-Only``) is not. In a
PowerShell block any ``Verb-Noun`` command is one; elsewhere it needs an approved verb and must
read as a call (nothing after it, or a parameter, variable, string or placeholder), so
"Read-Only access" in a text block is prose. Comments (``#``, ``<# ... #>``, ``//`` in KQL
outside strings), quoted strings (except the ``$(...)`` commands inside double quotes),
here-documents and PowerShell here-strings are data, not commands.

**Blocks.** Shell and PowerShell blocks, and blocks with no language (an untagged fence, an
indented block) or a text one (``text``, ``console``, ``output``...), are read for commands;
Microsoft Learn's ``-interactive`` tags (``azurecli-interactive``) read as their base language;
KQL blocks for tables and ActionTypes; every block for Graph paths.

Names match case-insensitively (KQL tables and ActionTypes: case-sensitively) and whole:
``--server`` is not supported by ``--server-url``, nor ``Get-MgUser`` by ``Get-MgUserMemberOf``.
A subcommand path is supported as a whole (``a365 develop-mcp evaluate``), or up to a
``command`` fact, after which the words are its arguments (``gh secret set <name>`` with the
fact ``gh secret set``). The finding names the path's shortest unsupported prefix. A Graph fact
written without its leading slash (``servicePrincipals/{id}/owners``) supports the path too.

The verbatim budget (gate 4) is not this check's business: a technical fact's identifier counts
as one character there (:class:`blogwriter.domain.research.NameMask`), so code composed from
facts counts against a source's 200 characters only where it repeats that source's stored
quotes (or, after the fact check re-fetched it, 60 characters or more of the page itself).
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass
from typing import Final, Literal, NamedTuple

from blogwriter.domain.common import Finding
from blogwriter.domain.confidentiality import blocklist_findings
from blogwriter.domain.research import Brief
from blogwriter.domain.settings import Blocklist
from blogwriter.domain.stories import Interview, PovEntry, StoryEntry
from blogwriter.gates.markdown import CodeBlock, code_blocks

__all__ = [
    "CODE",
    "PRODUCT_CLIS",
    "SnippetSupport",
    "SnippetToken",
    "SnippetTokenKind",
    "owner_texts",
    "snippet_findings",
    "snippet_tokens",
    "support_texts",
    "unsupported_snippet_tokens",
]

CODE: Final = "unsupported-snippet-token"

type SnippetTokenKind = Literal[
    "flag", "parameter", "cmdlet", "subcommand", "table", "action-type", "graph-path"
]


def _folded_names(text: str) -> frozenset[str]:
    """The whitespace-separated names of ``text``, case-folded."""
    return frozenset(name.casefold() for name in text.split())


POWERSHELL_LANGUAGES: Final = frozenset(
    {"azurepowershell", "powershell", "ps", "ps1", "psm1", "pwsh"}
)
COMMAND_LANGUAGES: Final = frozenset(
    {
        *POWERSHELL_LANGUAGES,
        "",
        "azurecli",
        "bash",
        "bat",
        "cmd",
        "console",
        "dotnetcli",
        "output",
        "plaintext",
        "sh",
        "shell",
        "terminal",
        "text",
        "txt",
        "zsh",
    }
)
"""Blocks read for commands, flags, cmdlets and parameters (``""``: no language)."""
KQL_LANGUAGES: Final = frozenset({"kql", "kusto"})
_INTERACTIVE: Final = "-interactive"
"""Microsoft Learn's ``azurecli-interactive`` and ``azurepowershell-interactive`` tags."""
PRODUCT_CLIS: Final = frozenset({"a365", "az", "azd", "gh", "m365", "mgc"})
"""CLIs whose subcommand words are checked (``az ad sp list``)."""
GENERIC_SUBCOMMANDS: Final = frozenset(
    {
        "az account",
        "az config",
        "az extension",
        "az login",
        "az logout",
        "az upgrade",
        "az version",
        "azd auth",
        "azd config",
        "azd version",
        "gh api",
        "gh auth",
        "gh config",
        "m365 login",
        "m365 logout",
        "m365 status",
        "m365 version",
        "mgc login",
        "mgc logout",
    }
)
"""Sign-in, account and set-up commands of the product CLIs (and their subcommands:
``az account set``): not product facts, and their flags are not checked either."""
GENERIC_COMMANDS: Final = frozenset(
    {
        "awk",
        "base64",
        "cat",
        "cd",
        "chmod",
        "chown",
        "cp",
        "curl",
        "cut",
        "date",
        "docker",
        "echo",
        "export",
        "find",
        "git",
        "grep",
        "head",
        "jq",
        "ls",
        "mkdir",
        "mv",
        "node",
        "npm",
        "openssl",
        "pip",
        "pip3",
        "pipx",
        "printf",
        "python",
        "python3",
        "read",
        "rm",
        "scp",
        "sed",
        "set",
        "sleep",
        "sort",
        "source",
        "ssh",
        "tail",
        "tar",
        "tee",
        "test",
        "touch",
        "tr",
        "uniq",
        "unzip",
        "uv",
        "venv",
        "wc",
        "wget",
        "yq",
        "zip",
    }
)
"""Everyday tools (and Python modules a launcher runs): their flags are not product facts and are
not checked."""
GENERIC_FLAGS: Final = frozenset({"--help", "--version"})
CLI_GLOBAL_FLAGS: Final[Mapping[str, frozenset[str]]] = {
    "az": frozenset(
        {"--debug", "--only-show-errors", "--output", "--query", "--subscription", "--verbose"}
    ),
    "azd": frozenset({"--cwd", "--debug", "--environment", "--no-prompt", "--output"}),
    "gh": frozenset({"--jq", "--json", "--repo", "--template"}),
    "m365": frozenset({"--debug", "--output", "--query", "--verbose"}),
    "mgc": frozenset({"--debug", "--output", "--query"}),
}
"""Flags a product CLI takes on (nearly) every command: output, query, scope and diagnostics, not
product facts."""
_SHELL_KEYWORDS: Final = frozenset(
    {"!", ".", "{", "do", "elif", "else", "if", "then", "until", "while"}
)
_POWERSHELL_KEYWORDS: Final = frozenset(
    {".", "do", "else", "elseif", "finally", "if", "in", "return", "try", "until", "while"}
)
"""Words before a command (``if a365 ...; then``, ``{ a365 ...; }``, ``return Get-...``,
``foreach ($sp in Get-MgServicePrincipal)``)."""
_WRAPPERS: Final[Mapping[str, frozenset[str]]] = {
    "builtin": frozenset(),
    "command": frozenset(),
    "doas": frozenset({"-C", "-u"}),
    "env": frozenset({"-C", "-S", "-u", "--chdir", "--split-string", "--unset"}),
    "exec": frozenset({"-a"}),
    "nice": frozenset({"-n", "--adjustment"}),
    "nohup": frozenset(),
    "sudo": frozenset(
        {"-C", "-D", "-g", "-h", "-p", "-R", "-r", "-T", "-t", "-U", "-u", "--chdir", "--group"}
        | {"--host", "--prompt", "--role", "--type", "--user", "--other-user"}
    ),
    "time": frozenset({"-f", "-o", "--format", "--output"}),
    "timeout": frozenset({"-k", "-s", "--kill-after", "--signal"}),
    "watch": frozenset({"-n", "--interval"}),
    "xargs": frozenset(
        {"-a", "-d", "-E", "-I", "-L", "-n", "-P", "-s", "--arg-file", "--delimiter"}
        | {"--max-args", "--max-chars", "--max-lines", "--max-procs"}
    ),
}
"""Commands that run the command after their options (the options that take a value)."""
_DURATION_RE: Final = re.compile(r"^\d+(?:\.\d+)?[smhd]?$")
_PACKAGE_RUNNERS: Final[Mapping[str, frozenset[str]]] = {
    "bunx": frozenset({"-p", "--package"}),
    "npx": frozenset({"-c", "-p", "--call", "--package"}),
    "pipx": frozenset({"--index-url", "--pip-args", "--python", "--spec"}),
    "pnpx": frozenset({"-p", "--package"}),
    "uv": frozenset({"-p", "--from", "--index", "--project", "--python", "--with"}),
    "uvx": frozenset({"-p", "--from", "--index", "--python", "--with", "--with-requirements"}),
}
"""Launchers that run a package, with their options taking a value: ``pipx`` as ``pipx run``,
``uv`` as ``uv run`` or ``uv tool run`` (their other subcommands are everyday tools)."""
_RUN_SUBCOMMANDS: Final[Mapping[str, tuple[tuple[str, ...], ...]]] = {
    "pipx": (("run",),),
    "uv": (("tool", "run"), ("run",)),
}
_PYTHONS: Final = frozenset({"py", "python", "python3"})
_CONTAINER_RUNNERS: Final = frozenset({"docker", "podman"})
_CONTAINER_RUN_OPTIONS: Final = frozenset(
    {"-a", "-e", "-h", "-l", "-m", "-p", "-u", "-v", "-w", "--add-host", "--cpus", "--entrypoint"}
    | {"--env", "--env-file", "--hostname", "--label", "--memory", "--mount", "--name"}
    | {"--network", "--platform", "--publish", "--pull", "--user", "--volume", "--workdir"}
)
APPROVED_VERBS: Final = _folded_names(
    "Add Approve Assert Backup Block Build Checkpoint Clear Close Compare Complete Compress "
    "Confirm Connect Convert ConvertFrom ConvertTo Copy Debug Deny Deploy Disable Disconnect "
    "Dismount Edit Enable Enter Exit Expand Export Find Format Get Grant Group Hide Import "
    "Initialize Install Invoke Join Limit Lock Measure Merge Mount Move New Open Optimize Out "
    "Ping Pop Protect Publish Push Read Receive Redo Register Remove Rename Repair Request "
    "Reset Resize Resolve Restart Restore Resume Revoke Save Search Select Send Set Show Skip "
    "Split Start Step Stop Submit Suspend Switch Sync Test Trace Unblock Undo Uninstall "
    "Unlock Unprotect Unpublish Unregister Update Use Wait Watch Write ForEach Where Sort Tee"
)
"""``Get-Verb`` plus the verbs of the pipeline built-ins (``ForEach-Object``...)."""
GENERIC_CMDLETS: Final = _folded_names(
    # Microsoft.PowerShell.Core
    "Clear-History Connect-PSSession Disconnect-PSSession Enter-PSSession Exit-PSSession "
    "Export-ModuleMember ForEach-Object Get-Command Get-Help Get-History Get-Job Get-Module "
    "Get-PSSession Import-Module Invoke-Command Invoke-History New-Module New-ModuleManifest "
    "New-PSSession New-PSSessionOption Receive-Job Remove-Job Remove-Module Remove-PSSession "
    "Save-Help Set-PSDebug Set-StrictMode Start-Job Stop-Job Test-ModuleManifest Update-Help "
    "Wait-Job Where-Object "
    # Microsoft.PowerShell.Management
    "Add-Content Clear-Content Clear-Item Clear-ItemProperty Convert-Path Copy-Item "
    "Copy-ItemProperty Get-ChildItem Get-Clipboard Get-ComputerInfo Get-Content Get-Item "
    "Get-ItemProperty Get-ItemPropertyValue Get-Location Get-Process Get-PSDrive Get-PSProvider "
    "Get-Service Get-TimeZone Invoke-Item Join-Path Move-Item Move-ItemProperty New-Item "
    "New-ItemProperty New-PSDrive New-Service Pop-Location Push-Location Remove-Item "
    "Remove-ItemProperty Remove-PSDrive Rename-Computer Rename-Item Rename-ItemProperty "
    "Resolve-Path Restart-Computer Restart-Service Set-Clipboard Set-Content Set-Item "
    "Set-ItemProperty Set-Location Set-Service Split-Path Start-Process Start-Service "
    "Stop-Computer Stop-Process Stop-Service Test-Connection Test-Path Wait-Process "
    # Microsoft.PowerShell.Utility and Host
    "Add-Member Add-Type Clear-Host Clear-Variable Compare-Object ConvertFrom-Csv "
    "ConvertFrom-Json ConvertFrom-Markdown ConvertFrom-StringData ConvertTo-Csv ConvertTo-Html "
    "ConvertTo-Json ConvertTo-Xml Export-Alias Export-Clixml Export-Csv Format-Custom "
    "Format-Hex Format-List Format-Table Format-Wide Get-Alias Get-Culture Get-Date Get-Error "
    "Get-Event Get-FileHash Get-Host Get-Member Get-PSCallStack Get-Random Get-UICulture "
    "Get-Unique Get-Uptime Get-Variable Get-Verb Group-Object Import-Alias Import-Clixml "
    "Import-Csv Import-LocalizedData Import-PowerShellDataFile Invoke-Expression "
    "Invoke-RestMethod Invoke-WebRequest Join-String Measure-Command Measure-Object New-Alias "
    "New-Event New-Guid New-Object New-TemporaryFile New-TimeSpan New-Variable Out-File "
    "Out-GridView Out-Host Out-Null Out-Printer Out-String Read-Host Register-EngineEvent "
    "Register-ObjectEvent Remove-Event Remove-Variable Select-Object Select-String Select-Xml "
    "Send-MailMessage Set-Alias Set-Date Set-Variable Sort-Object Start-Sleep Start-Transcript "
    "Stop-Transcript Tee-Object Test-Json Trace-Command Unblock-File Unregister-Event "
    "Update-FormatData Update-TypeData Wait-Event Write-Debug Write-Error Write-Host "
    "Write-Information Write-Output Write-Progress Write-Verbose Write-Warning "
    # Microsoft.PowerShell.Security, PKI and CIM
    "ConvertFrom-SecureString ConvertTo-SecureString Export-Certificate Export-PfxCertificate "
    "Get-Acl Get-AuthenticodeSignature Get-CimInstance Get-Credential Get-ExecutionPolicy "
    "Get-PfxCertificate Import-Certificate Import-PfxCertificate Invoke-CimMethod "
    "New-SelfSignedCertificate Set-Acl Set-AuthenticodeSignature Set-ExecutionPolicy "
    # Modules, archives, jobs, networking and secrets
    "Compress-Archive Expand-Archive Find-Module Find-PSResource Find-Script Get-InstalledModule "
    "Get-InstalledPSResource Get-PSRepository Get-PSResourceRepository Get-Secret Get-SecretInfo "
    "Install-Module Install-PSResource Install-Script Publish-Module Register-PSRepository "
    "Register-PSResourceRepository Register-SecretVault Resolve-DnsName Save-Module "
    "Save-PSResource Set-PSRepository Set-PSResourceRepository Set-Secret Start-ThreadJob "
    "Test-NetConnection Uninstall-Module Uninstall-PSResource Update-Module Update-PSResource"
)
"""PowerShell built-ins and Microsoft's generic modules: not product facts, and their parameters
are not checked."""
COMMON_PARAMETERS: Final = _folded_names(
    "-Confirm -Debug -ErrorAction -ErrorVariable -InformationAction -InformationVariable "
    "-OutBuffer -OutVariable -PipelineVariable -ProgressAction -Verbose -WarningAction "
    "-WarningVariable -WhatIf"
)
_PLACEHOLDER_WORDS: Final = ("contoso", "fabrikam", "example", "sample", "my-", "your-")
_MAX_SUBCOMMAND_WORDS: Final = 4
_MAX_MESSAGE_TOKEN: Final = 120

_KQL_KEYWORDS: Final = frozenset(
    {
        "alias",
        "and",
        "as",
        "by",
        "datatable",
        "declare",
        "distinct",
        "evaluate",
        "externaldata",
        "find",
        "join",
        "kind",
        "let",
        "lookup",
        "materialize",
        "not",
        "on",
        "or",
        "pattern",
        "print",
        "project",
        "range",
        "restrict",
        "search",
        "set",
        "summarize",
        "union",
        "view",
        "where",
        "with",
        "withsource",
    }
)
_ODATA_SEGMENTS: Final = frozenset({"$count", "$value", "$ref", "$batch", "$metadata"})

_QUOTED_RE: Final = re.compile(r"\"[^\"\n]*\"|'[^'\n]*'")
_SUBSTITUTION_RE: Final = re.compile(r"\$\([^()\n]*\)")
_COMMENT_RE: Final = re.compile(r"(?:^|(?<=\s))#.*$")
_BLOCK_COMMENT_RE: Final = re.compile(r"<#[\s\S]*?#>")
_HEREDOC_RE: Final = re.compile(r"(?<!<)<<-?(?!<)\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1")
_HERE_STRING_OPENERS: Final = ('@"', "@'")
_POWERSHELL_FUNCTION_RE: Final = re.compile(
    r"(?im)^\s*(?:function|filter|workflow)\s+"
    r"(?:(?:global|script|local|private):)?([A-Za-z_][\w-]*)"
)
_SHELL_FUNCTION_RE: Final = re.compile(r"(?m)^\s*([A-Za-z_][\w-]*)\s*\(\s*\)")
_SEGMENT_SPLIT_RE: Final = re.compile(r"[|;&()]")
_POWERSHELL_SEGMENT_SPLIT_RE: Final = re.compile(r"[|;&(){}]")
_ASSIGNMENT_RE: Final = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
_ASSIGNMENT_OPERATORS: Final = frozenset({"=", "+=", "-=", "*=", "/="})
_VARIABLE_ASSIGNMENT_RE: Final = re.compile(r"^(\$[A-Za-z_][\w:.]*)([-+*/]?=)(?!=)(.*)$")
"""``$x=Get-Foo`` written without spaces: the variable, the operator and the command."""
_TYPE_CAST_RE: Final = re.compile(r"^(?:\[[A-Za-z_][\w.]*(?:\[\])?\])+")
"""A PowerShell cast or type before a variable (``[string[]]$ids``)."""
_LONG_FLAG_RE: Final = re.compile(r"^--[A-Za-z0-9][A-Za-z0-9-]*")
_PARAMETER_RE: Final = re.compile(r"^-[A-Z][A-Za-z0-9]+")
_CMDLET_RE: Final = re.compile(r"([A-Z][A-Za-z]+)-([A-Z][A-Za-z0-9]+)")
_SUBCOMMAND_WORD_RE: Final = re.compile(r"^[a-z][a-z0-9-]*$")
_IDENTIFIER_RE: Final = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_PARTIAL_OPERATORS: Final = ("contains", "startswith", "endswith", "hasprefix", "hassuffix")
_ACTION_TYPE_RE: Final = re.compile(
    r"\bActionType\s*(?P<op>==|=~|!=|!~|!in~|!in\b|in~|in\b"
    r"|!?(?:has_any|has_all|has_cs|has|contains_cs|contains|startswith_cs|startswith"
    r"|endswith_cs|endswith|hasprefix_cs|hasprefix|hassuffix_cs|hassuffix)\b)"
    r"\s*(?P<value>\([^)]*\)|@?\"[^\"\n]*\"|@?'[^'\n]*')",
    re.IGNORECASE,
)
_STRING_RE: Final = re.compile(r"\"([^\"\n]*)\"|'([^'\n]*)'")
_GRAPH_CHARS: Final = r"[A-Za-z0-9_.$@{}<>()':=%~+\-]"
_VERSIONED_PATH: Final = rf"(/(?:v1\.0|beta)(?:/{_GRAPH_CHARS}+)+)"
_GRAPH_HOST: Final = (
    r"(?:https://)?(?:graph\.microsoft\.com|graph\.microsoft\.us|dod-graph\.microsoft\.us"
    r"|microsoftgraph\.chinacloudapi\.cn)"
)
_GRAPH_PATH_RE: Final = re.compile(
    rf"(?:{_GRAPH_HOST}|(?<![\w.:/-])){_VERSIONED_PATH}", re.IGNORECASE
)
"""A Graph path in code: after a Microsoft Graph host, or with no host at all (``GET /v1.0/me``,
``-Uri "/beta/users"``). ``/v1.0/...`` after another host (``manage.office.com/api/v1.0/...``,
``mcp.contoso.com/beta/...``) is not a Graph path."""
_VERSIONED_PATH_RE: Final = re.compile(_VERSIONED_PATH, re.IGNORECASE)
"""Any versioned path in the material (what supports a name is read generously)."""
_ANY_PATH_RE: Final = re.compile(rf"(?<![\w.])(/[A-Za-z]{_GRAPH_CHARS}*(?:/{_GRAPH_CHARS}+)*)")
_BARE_PATH_RE: Final = re.compile(
    rf"(?<![\w./:{{<$-])([A-Za-z]{_GRAPH_CHARS}*(?:/{_GRAPH_CHARS}+)+)"
)
"""A path a technical fact writes without its leading slash (``servicePrincipals/{id}/owners``)."""
_GUID_RE: Final = re.compile(r"^[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}$")
_VERSIONS: Final = frozenset({"v1.0", "beta"})


@dataclass(frozen=True, slots=True)
class SnippetToken:
    """An identifier in a code block, with its span in the body. ``partial``: an ActionType
    part (``ActionType startswith "Mcp"``), supported by any name that contains it."""

    kind: SnippetTokenKind
    text: str
    start: int
    end: int
    partial: bool = False


class _Found(NamedTuple):
    kind: SnippetTokenKind
    text: str
    partial: bool = False


type _Context = Literal["product-cli", "generic", "cmdlet", "generic-cmdlet", "tool"]


# --------------------------------------------------------------------------------------------
# Tokens in shell and PowerShell code
# --------------------------------------------------------------------------------------------


def _blank(match: re.Match[str]) -> str:
    quoted = match.group(0)
    return quoted[0] + " " * (len(quoted) - 2) + quoted[-1]


def _blank_quotes(text: str) -> str:
    """``text`` with the inside of every quoted string blanked (same length)."""
    return _QUOTED_RE.sub(_blank, text)


def _blank_argument(match: re.Match[str]) -> str:
    """A quoted string as one word of the same length (its text hidden), except the commands
    (``$(...)``) inside a double-quoted one, which run."""
    quoted = match.group(0)
    inner = quoted[1:-1]
    if quoted[0] != '"':
        return quoted[0] + "_" * len(inner) + quoted[-1]
    parts: list[str] = []
    cursor = 0
    for command in _SUBSTITUTION_RE.finditer(inner):
        parts.extend(("_" * (command.start() - cursor), command.group(0)))
        cursor = command.end()
    parts.append("_" * (len(inner) - cursor))
    return quoted[0] + "".join(parts) + quoted[-1]


def _block_comment_lines(match: re.Match[str]) -> str:
    """A ``<# ... #>`` comment as the line breaks it held (the lines around it stay apart)."""
    return " " + "\n" * match.group(0).count("\n")


def _command_lines(source: str, *, powershell: bool) -> Iterator[str]:
    """The block's logical lines (shell ``\\`` and PowerShell ````` continuations joined), without
    the bodies of here-documents (``<<EOF``) and PowerShell here-strings (``@"`` ... ``"@``)."""
    terminator: str | None = None
    current = ""
    for raw in source.split("\n"):
        if terminator is not None:
            done = raw.lstrip().startswith(terminator) if powershell else raw.strip() == terminator
            if done:
                terminator = None
            continue
        line = raw.rstrip()
        if powershell and _blank_quotes(line).endswith(_HERE_STRING_OPENERS):
            terminator = line[-1] + "@"
            line = line[:-2]
        elif not powershell:
            terminator = _heredoc_terminator(line)
        if line.endswith(("\\", "`")):
            current += line[:-1] + " "
            continue
        yield current + line
        current = ""
    if current.strip():
        yield current


def _heredoc_terminator(line: str) -> str | None:
    """The word that ends a here-document this line opens (``cat <<'EOF'``), not one inside a
    quoted string."""
    blanked = _blank_quotes(line)
    for match in _HEREDOC_RE.finditer(line):
        if blanked.startswith("<<", match.start()):
            return match.group(2)
    return None


def _defined_names(source: str) -> frozenset[str]:
    """Functions the block defines (``function Get-AgentGrant``, ``deploy() {``), case-folded:
    the snippet's own, not product facts."""
    names = {match.group(1) for match in _POWERSHELL_FUNCTION_RE.finditer(source)}
    names.update(match.group(1) for match in _SHELL_FUNCTION_RE.finditer(source))
    return frozenset(name.casefold() for name in names)


def _segment_words(segment: str) -> list[str]:
    """The words of one simple command: a cast before a variable dropped (``[string]$id``), the
    brackets of a syntax line's optional part dropped (``[--auth-token <token>]``), and
    ``$x=Get-Foo`` split at its operator."""
    words: list[str] = []
    for raw in segment.split():
        word = _TYPE_CAST_RE.sub("", raw).strip("[]")
        assignment = _VARIABLE_ASSIGNMENT_RE.match(word)
        if assignment is not None:
            words.extend(part for part in assignment.groups() if part)
        elif word:
            words.append(word)
    return words


def _shell_tokens(source: str, *, powershell: bool) -> Iterator[_Found]:
    if powershell:
        source = _BLOCK_COMMENT_RE.sub(_block_comment_lines, source)
    defined = _defined_names(source)
    split = _POWERSHELL_SEGMENT_SPLIT_RE if powershell else _SEGMENT_SPLIT_RE
    for line in _command_lines(source, powershell=powershell):
        cleaned = _COMMENT_RE.sub("", _QUOTED_RE.sub(_blank_argument, line))
        for segment in split.split(cleaned):
            words = _segment_words(segment)
            if words:
                yield from _segment_tokens(words, powershell=powershell, defined=defined)


def _command_name(word: str) -> str:
    """``./a365``, ``a365.exe`` and ``A365`` all name ``a365``."""
    name = word.rsplit("/", 1)[-1].rsplit("\\", 1)[-1].casefold()
    return name.removesuffix(".exe")


def _package_name(word: str) -> str:
    """The bare name of a package a launcher runs: ``@scope/name@1.2``, ``name==1.2`` and
    ``registry/image:tag`` name ``name`` and ``image``."""
    name = word.casefold().rsplit("/", 1)[-1]
    for separator in ("@", "==", ":"):
        name = name.split(separator, 1)[0]
    return name.removesuffix(".exe")


def _skip_options(words: Sequence[str], index: int, with_value: frozenset[str]) -> int:
    """The index after the options at ``index`` (and the values of those in ``with_value``)."""
    while index < len(words) and words[index].startswith("-") and words[index] != "-":
        option = words[index]
        index += 1
        if option == "--":
            break
        if option in with_value and index < len(words):
            index += 1
    return index


def _launched_package(words: Sequence[str], index: int) -> int | None:
    """When ``words[index]`` launches a package (``npx``, ``uvx``, ``pipx run``, ``uv run``,
    ``python -m``), the index of the package or module it runs."""
    name = _command_name(words[index])
    position = index + 1
    if name in _PYTHONS:
        if position + 1 < len(words) and words[position] == "-m":
            return position + 1
        return None
    with_value = _PACKAGE_RUNNERS.get(name)
    if with_value is None:
        return None
    runs = _RUN_SUBCOMMANDS.get(name)
    if runs is not None:
        run = next(
            (run for run in runs if tuple(words[position : position + len(run)]) == run), None
        )
        if run is None:
            return None
        position += len(run)
    position = _skip_options(words, position, with_value)
    return position if position < len(words) else None


def _command_start(words: Sequence[str], *, powershell: bool) -> tuple[int, bool]:
    """The index of the word that names the command, after assignments, keywords, wrappers and
    a container's image, and whether a launcher runs it as a package (``npx <package>``)."""
    keywords = _POWERSHELL_KEYWORDS if powershell else _SHELL_KEYWORDS
    index = 0
    while index < len(words):
        word = words[index]
        name = _command_name(word)
        if _ASSIGNMENT_RE.match(word) or word.casefold() in keywords:
            index += 1
        elif word.startswith("$"):
            # A PowerShell variable: ``$x = Get-...`` assigns, ``$x.Prop`` is an argument.
            follows = words[index + 1] if index + 1 < len(words) else ""
            index += 2 if follows in _ASSIGNMENT_OPERATORS else 1
        elif name in _WRAPPERS:
            index = _skip_options(words, index + 1, _WRAPPERS[name])
            if name == "timeout" and index < len(words) and _DURATION_RE.match(words[index]):
                index += 1
        elif name in _CONTAINER_RUNNERS and index + 1 < len(words) and words[index + 1] == "run":
            # The command after the image runs in the container; without one, nothing to read.
            index = _skip_options(words, index + 2, _CONTAINER_RUN_OPTIONS) + 1
        else:
            package = _launched_package(words, index)
            if package is not None:
                return package, True
            break
    return index, False


def _cmdlet_call(words: Sequence[str], index: int, *, powershell: bool) -> str | None:
    """``words[index]``, a command, when it is a cmdlet: any ``Verb-Noun`` in a PowerShell
    block; elsewhere one with an approved verb that reads as a call (nothing after it, or a
    parameter, variable, string or placeholder: "Read-Only access" is prose)."""
    word = words[index]
    match = _CMDLET_RE.fullmatch(word)
    if match is None:
        return None
    if powershell:
        return word
    if match.group(1).casefold() not in APPROVED_VERBS:
        return None
    follows = words[index + 1] if index + 1 < len(words) else ""
    return None if follows[:1].isalpha() else word


def _placeholder_word(word: str) -> bool:
    folded = word.casefold()
    return any(marker in folded for marker in _PLACEHOLDER_WORDS)


def _subcommand_path(cli: str, rest: Sequence[str]) -> list[str]:
    path = [cli]
    for word in rest:
        if len(path) > _MAX_SUBCOMMAND_WORDS or not _SUBCOMMAND_WORD_RE.match(word):
            break
        if _placeholder_word(word):
            break
        path.append(word)
    return path


def _generic_subcommand(path: Sequence[str]) -> bool:
    return any(" ".join(path[:size]) in GENERIC_SUBCOMMANDS for size in range(2, len(path) + 1))


def _segment_tokens(
    words: Sequence[str], *, powershell: bool, defined: frozenset[str]
) -> Iterator[_Found]:
    """The tokens of one simple command (no pipes, no separators)."""
    index, launched = _command_start(words, powershell=powershell)
    if index >= len(words):
        return
    first = words[index]
    name = _package_name(first) if launched else _command_name(first)
    cli: str | None = None
    context: _Context
    cmdlet = None if launched else _cmdlet_call(words, index, powershell=powershell)
    if first.casefold() in defined or name in defined:
        context = "generic"  # a function the snippet defines itself
    elif cmdlet is not None:
        if cmdlet.casefold() in GENERIC_CMDLETS:
            context = "generic-cmdlet"
        else:
            context = "cmdlet"
            yield _Found("cmdlet", cmdlet)
    elif name in PRODUCT_CLIS:
        path = _subcommand_path(name, words[index + 1 :])
        if _generic_subcommand(path):
            context = "generic"
        else:
            context, cli = "product-cli", name
            if len(path) > 1:
                yield _Found("subcommand", " ".join(path))
    elif name in GENERIC_COMMANDS:
        context = "generic"
    else:
        context = "tool"
    # A container's arguments can start with a flag: the command word itself is then one.
    start = index if first.startswith("-") else index + 1
    for word in words[start:]:
        flag = _LONG_FLAG_RE.match(word)
        if flag is not None:
            text = flag.group(0)
            if _flag_checked(text, context, cli):
                yield _Found("flag", text)
            continue
        parameter = _PARAMETER_RE.match(word)
        if (
            parameter is not None
            and context == "cmdlet"
            and parameter.group(0).casefold() not in COMMON_PARAMETERS
        ):
            yield _Found("parameter", parameter.group(0))


def _flag_checked(flag: str, context: _Context, cli: str | None) -> bool:
    if context not in {"product-cli", "tool", "cmdlet"}:
        return False
    folded = flag.casefold()
    if folded in GENERIC_FLAGS:
        return False
    return cli is None or folded not in CLI_GLOBAL_FLAGS.get(cli, frozenset())


# --------------------------------------------------------------------------------------------
# Tokens in KQL and Graph paths
# --------------------------------------------------------------------------------------------


def _strip_kql_comments(source: str) -> str:
    """``source`` without ``//`` comments; a ``//`` inside a string (a URL) is not one."""
    lines: list[str] = []
    for line in source.split("\n"):
        cut = _blank_quotes(line).find("//")
        lines.append(line if cut == -1 else line[:cut])
    return "\n".join(lines)


def _kql_tokens(source: str) -> Iterator[_Found]:
    text = _strip_kql_comments(source)
    for match in _ACTION_TYPE_RE.finditer(text):
        operator = match.group("op").casefold().lstrip("!").removesuffix("_cs")
        partial = operator in _PARTIAL_OPERATORS
        for literal in _STRING_RE.finditer(match.group("value")):
            value = literal.group(1) if literal.group(1) is not None else literal.group(2)
            if value and value.strip():
                yield _Found("action-type", value.strip(), partial)
    blanked = _blank_quotes(text)
    let_names = {
        match.group(1) for match in re.finditer(r"\blet\s+([A-Za-z_][A-Za-z0-9_]*)\s*=", blanked)
    }
    tables: list[str] = []
    for statement in blanked.split(";"):
        body = statement.strip()
        let = re.match(r"let\s+[A-Za-z_][A-Za-z0-9_]*\s*=\s*", body)
        if let is not None:
            body = body[let.end() :]
        tables.extend(_leading_table(body.lstrip("( \t\n")))
        for keyword in re.finditer(r"\b(union|join|lookup)\b", body):
            tables.extend(_tables_after(body[keyword.end() :]))
        for call in re.finditer(r"\b(?:materialize|toscalar)\s*\(", body):
            tables.extend(_leading_table(body[call.end() :].lstrip("( \t\n")))
    for table in dict.fromkeys(tables):
        if table not in let_names and table.casefold() not in _KQL_KEYWORDS:
            yield _Found("table", table)


def _leading_table(expression: str) -> list[str]:
    """The table an expression starts from: its first identifier, unless it is a function call,
    a keyword or a lowercase name (a variable)."""
    match = _IDENTIFIER_RE.match(expression)
    if match is None:
        return []
    name = match.group(0)
    rest = expression[match.end() :].lstrip()
    if rest.startswith(("(", "=", ".")) or not name[0].isupper():
        return []
    return [name]


def _tables_after(text: str) -> list[str]:
    """Tables named right after ``union``/``join``/``lookup`` (options and an opening
    parenthesis skipped; ``union`` takes a comma-separated list)."""
    rest = text.lstrip()
    while True:
        option = re.match(r"(?:kind|withsource|isfuzzy|hint\.[a-z_]+)\s*=\s*\S+\s*", rest)
        if option is None:
            break
        rest = rest[option.end() :]
    rest = rest.lstrip("( \t\n")
    names: list[str] = []
    for part in rest.split(","):
        found = _leading_table(part.strip().lstrip("( \t\n"))
        if not found:
            break
        names.extend(found)
        if "|" in part or ")" in part:
            break
    return names


def _graph_tokens(source: str) -> Iterator[_Found]:
    for match in _GRAPH_PATH_RE.finditer(source):
        path = _trim_path(match.group(1))
        if path.count("/") >= 2:
            yield _Found("graph-path", path)


def _trim_path(path: str) -> str:
    """A path without trailing punctuation or an unbalanced closing parenthesis."""
    text = path.rstrip(".,'")
    while text.endswith(")") and text.count(")") > text.count("("):
        text = text[:-1].rstrip(".,'")
    return text


def _block_tokens(block: CodeBlock) -> Iterator[_Found]:
    language = block.language.removesuffix(_INTERACTIVE)
    if language in KQL_LANGUAGES:
        yield from _kql_tokens(block.source)
    elif language in COMMAND_LANGUAGES:
        yield from _shell_tokens(block.source, powershell=language in POWERSHELL_LANGUAGES)
    yield from _graph_tokens(block.source)


def _locate(body: str, block: CodeBlock, text: str, cursor: int) -> tuple[int, int]:
    """Where ``text`` is in the block (as a whole name, any whitespace between its words),
    else the whole block."""
    pattern = r"\s+".join(re.escape(part) for part in text.split())
    if text[0].isalnum() or text[0] == "-":
        pattern = r"(?<![\w-])" + pattern
    if text[-1].isalnum():
        pattern += r"(?![\w-])"
    compiled = re.compile(pattern)
    found = compiled.search(body, cursor, block.end) or compiled.search(
        body, block.start, block.end
    )
    if found is None:
        return block.start, block.end
    return found.start(), found.end()


def snippet_tokens(body: str) -> list[SnippetToken]:
    """Every checked identifier in the body's code blocks, in order (repeats included).
    CPU-bound: call it in a thread for long bodies."""
    tokens: list[SnippetToken] = []
    for block in code_blocks(body):
        cursor = block.start
        for kind, text, partial in _block_tokens(block):
            start, end = _locate(body, block, text, cursor)
            cursor = end if end < block.end else cursor
            tokens.append(SnippetToken(kind, text, start, end, partial))
    return tokens


# --------------------------------------------------------------------------------------------
# What supports them
# --------------------------------------------------------------------------------------------


def support_texts(brief: Brief | None) -> list[str]:
    """The brief's texts that can support a name in code: its technical facts' identifiers
    (never their purposes, the model's own lines), and the text stored for its citations
    (claims, quotes, findings, statistics, titles)."""
    if brief is None:
        return []
    texts = [fact.identifier for fact in brief.technical_facts]
    texts.extend(claim.text for claim in brief.claims)
    texts.extend(quote.text for quote in brief.quotes)
    texts.extend(finding.text for finding in brief.findings)
    for stat in brief.stats:
        texts.extend((stat.value, stat.label))
    texts.extend(citation.title for citation in brief.citations)
    return texts


def owner_texts(
    stories: Iterable[StoryEntry] = (),
    povs: Iterable[PovEntry] = (),
    interviews: Iterable[Interview] = (),
) -> list[str]:
    """The owner's material that can support a name in code."""
    texts: list[str] = []
    for story in stories:
        texts.extend((story.title, story.problem, story.actions, story.decisions, story.lessons))
        for metric in story.metrics:
            texts.extend((metric.label, metric.value))
    for pov in povs:
        texts.append(pov.statement)
        if pov.context:
            texts.append(pov.context)
    for interview in interviews:
        texts.extend(answer.text for answer in interview.answers)
    return texts


def _path_key(path: str) -> tuple[str, ...]:
    """A Graph path's segments for matching: lowercase, placeholders as ``{}``, a function or
    alternate key as ``name()`` / ``name({})``."""
    segments: list[str] = []
    for raw in path.split("/"):
        if not raw:
            continue
        folded = raw.casefold()
        if folded in _ODATA_SEGMENTS:
            segments.append(folded)
        elif raw.startswith(("{", "<", "$", ":")):
            segments.append("{}")  # ``{id}``, ``<id>``, ``$id``, PowerShell's ``$($sp.Id)``
        elif "(" in raw:
            name, _, inner = raw.partition("(")
            inside = inner.rstrip(")")
            segments.append(f"{name.casefold()}({'{}' if inside else ''})")
        elif "@" in raw or "'" in raw or raw.isdigit() or _GUID_RE.match(raw) is not None:
            segments.append("{}")
        else:
            segments.append(folded)
    return tuple(segments)


def _kept(texts: Iterable[str]) -> list[str]:
    return [" ".join(text.split()) for text in texts if text and text.strip()]


class SnippetSupport:
    """The material a snippet's names must come from, folded once for matching.

    ``texts`` support any name, case-insensitively; ``exact`` (default: ``texts``) supports a
    KQL table or ActionType, case-sensitively; ``paths`` may also write a Graph path without its
    leading slash; ``commands`` are command facts, after which a subcommand path's words are
    arguments."""

    def __init__(
        self,
        texts: Iterable[str],
        *,
        exact: Iterable[str] | None = None,
        paths: Iterable[str] = (),
        commands: Iterable[str] = (),
    ) -> None:
        kept = _kept(texts)
        self._folded = "\n".join(kept).casefold()
        self._exact = "\n".join(_kept(exact)) if exact is not None else "\n".join(kept)
        self._commands = frozenset(" ".join(command.split()).casefold() for command in commands)
        self._cache: dict[tuple[str, bool, bool], bool] = {}
        self._versioned: set[tuple[str, ...]] = set()
        self._unversioned: set[tuple[str, ...]] = set()
        for text in kept:
            for match in _VERSIONED_PATH_RE.finditer(text):
                self._versioned.add(_path_key(_trim_path(match.group(1))))
            for match in _ANY_PATH_RE.finditer(text):
                self._add_path(match.group(1))
        for text in _kept(paths):
            for match in _BARE_PATH_RE.finditer(text):
                self._add_path(match.group(1))

    @classmethod
    def of(cls, brief: Brief, owner: Iterable[str] = ()) -> SnippetSupport:
        """What supports the names in an article's code: the brief and the owner's material."""
        owned = list(owner)
        identifiers = [fact.identifier for fact in brief.technical_facts]
        return cls(
            [*support_texts(brief), *owned],
            exact=[*identifiers, *(quote.text for quote in brief.quotes), *owned],
            paths=identifiers,
            commands=[fact.identifier for fact in brief.technical_facts if fact.kind == "command"],
        )

    def _add_path(self, path: str) -> None:
        key = _path_key(_trim_path(path))
        if not key:
            return
        if key[0] in _VERSIONS:
            self._versioned.add(key)
        else:
            self._unversioned.add(key)

    def supports(self, token: SnippetToken) -> bool:
        if token.kind == "graph-path":
            key = _path_key(token.text)
            return key in self._versioned or key[1:] in self._unversioned
        exact = token.kind in {"table", "action-type"}
        return self._contains(token.text, exact=exact, whole=not token.partial)

    def _contains(self, text: str, *, exact: bool = False, whole: bool = True) -> bool:
        key = (text, exact, whole)
        cached = self._cache.get(key)
        if cached is None:
            name = " ".join(text.split())
            if not exact:
                name = name.casefold()
            pattern = rf"(?<![\w-]){re.escape(name)}(?![\w-])" if whole else re.escape(name)
            cached = re.search(pattern, self._exact if exact else self._folded) is not None
            self._cache[key] = cached
        return cached

    def unsupported_prefix(self, path: str) -> str | None:
        """The shortest prefix of a subcommand path (``a365 develop-mcp evaluate``) that the
        material does not have, or ``None`` when it has the whole path, or the words the
        material does not have follow a command fact (they are its arguments)."""
        words = path.split()
        for size in range(2, len(words) + 1):
            prefix = " ".join(words[:size])
            if not self._contains(prefix):
                supported = " ".join(words[: size - 1]).casefold()
                return None if supported in self._commands else prefix
        return None


# --------------------------------------------------------------------------------------------
# The check
# --------------------------------------------------------------------------------------------


def unsupported_snippet_tokens(
    body: str, *, brief: Brief | None, owner: Iterable[str] = ()
) -> list[SnippetToken]:
    """The distinct names in the body's code that neither the brief nor the owner's material
    supports (first occurrence of each). Empty without a brief. CPU-bound."""
    if brief is None:
        return []
    tokens = snippet_tokens(body)
    if not tokens:
        return []
    support = SnippetSupport.of(brief, owner)
    found: list[SnippetToken] = []
    seen: set[tuple[str, str]] = set()
    for token in tokens:
        flagged: SnippetToken | None = None
        if token.kind == "subcommand":
            prefix = support.unsupported_prefix(token.text)
            if prefix is not None:
                flagged = SnippetToken(token.kind, prefix, token.start, token.end)
        elif not support.supports(token):
            flagged = token
        if flagged is None:
            continue
        key = (flagged.kind, " ".join(flagged.text.split()).casefold())
        if key not in seen:
            seen.add(key)
            found.append(flagged)
    return found


_LABELS: Final[dict[SnippetTokenKind, str]] = {
    "flag": "The flag",
    "parameter": "The parameter",
    "cmdlet": "The cmdlet",
    "subcommand": "The command",
    "table": "The KQL table",
    "action-type": "The ActionType",
    "graph-path": "The Graph path",
}
_HIDDEN_MESSAGE: Final = (
    "A name in this code is not in the brief's technical facts, its sources or your material. "
    "It is not shown here because it matches your blocklist (or the blocklist is not set up "
    "yet). Fix or remove it."
)


def _message(token: SnippetToken) -> str:
    text = token.text
    if len(text) > _MAX_MESSAGE_TOKEN:
        text = text[: _MAX_MESSAGE_TOKEN - 3] + "..."
    return (
        f"{_LABELS[token.kind]} `{text}` in this code is not in the brief's technical facts, "
        "its sources or your material. Check it against the source, then fix or remove it."
    )


def snippet_findings(
    body: str,
    *,
    brief: Brief | None,
    owner: Iterable[str] = (),
    blocklist: Blocklist | None = None,
) -> list[Finding]:
    """One ``unsupported-snippet-token`` finding per unsupported name (blocks, overridable).
    A name that matches ``blocklist``, or any name while the blocklist is not set up, is in
    neither the message nor ``quote`` (gate reports never carry a confidential match); its span
    still points at it."""
    findings: list[Finding] = []
    for token in unsupported_snippet_tokens(body, brief=brief, owner=owner):
        hidden = blocklist is not None and bool(blocklist_findings(token.text, blocklist))
        findings.append(
            Finding(
                code=CODE,
                severity="block",
                message=_HIDDEN_MESSAGE if hidden else _message(token),
                start=token.start,
                end=token.end,
                overridable=True,
                quote=None if hidden else token.text[:400],
            )
        )
    return findings
