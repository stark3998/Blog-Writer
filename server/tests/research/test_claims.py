"""The pure rules that keep passages out of storage, and the blocklist audit helpers."""

from __future__ import annotations

import pytest

from blogwriter.domain.common import MAX_QUOTE_CHARS
from blogwriter.domain.research import (
    VERBATIM_RUN_CHARS,
    BriefTechnicalFact,
    SearchQuery,
    SourceRef,
    TechnicalFactKind,
)
from blogwriter.domain.testing import sample_document
from blogwriter.research import audit_texts
from blogwriter.research.audit import brief_texts, run_texts, scrub_run
from blogwriter.research.claims import (
    MAX_PAGE_FACTS,
    citation_id_for,
    clean_claim,
    clean_identifier,
    clean_source_url,
    clean_technical_facts,
    clip,
    clip_list,
    cut_quotes,
    defang,
    is_allowlisted,
    parse_findings,
    parse_quick_answer,
    partial_date,
    source_domain,
    strip_links,
    styled,
)
from blogwriter.research.testing import BLOCKED_TERM, blocklist_doc, technical_fact

PASSAGE = (
    "The National Institute of Standards and Technology finalized SP 800-63-4 in 2025. It "
    "requires that verifiers at AAL2 offer at least one phishing-resistant authentication "
    "option, and it removes knowledge-based verification from identity proofing entirely."
)


# ---------------------------------------------------------------------------------------------
# URLs
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (
            "https://Learn.Microsoft.com/en-us/a?view=1#top",
            "https://learn.microsoft.com/en-us/a?view=1",
        ),
        ("https://nist.gov/pub?utm_source=openai&id=7", "https://nist.gov/pub?id=7"),
        ("https://nist.gov/pub?utm_source=openai", "https://nist.gov/pub"),
        ("https://nist.gov/pub?fbclid=x&b=2&a=1", "https://nist.gov/pub?b=2&a=1"),
        ("https://nist.gov", "https://nist.gov/"),
        ("https://nist.gov/pub).", "https://nist.gov/pub"),
        ("https://nist.gov:443/pub", "https://nist.gov/pub"),
        ("https://nist.gov:8443/pub", "https://nist.gov:8443/pub"),
        ("http://nist.gov/pub", None),
        ("https://10.0.0.1/admin", None),
        ("https://localhost/x", None),
        ("https://user:pw@nist.gov/", None),
        ("javascript:alert(1)", None),
        ("https://nist.gov/a b", None),
    ],
)
def test_clean_source_url(raw: str, expected: str | None) -> None:
    assert clean_source_url(raw) == expected


def test_domains_allowlists_and_citation_ids() -> None:
    assert source_domain("https://Pages.NIST.gov/800-63-4/") == "pages.nist.gov"
    assert source_domain("https://127.0.0.1/") is None
    assert is_allowlisted("pages.nist.gov", ["nist.gov"])
    assert not is_allowlisted("evilnist.gov", ["nist.gov"])
    # A domain covers its subdomains, as web_search's allowed_domains filter does.
    assert is_allowlisted("techcommunity.microsoft.com", ["microsoft.com"])
    assert is_allowlisted("devblogs.microsoft.com", ["microsoft.com"])
    assert not is_allowlisted("microsoft.com.example.net", ["microsoft.com"])
    assert not is_allowlisted("microsoft.github.io", ["github.com"])
    assert is_allowlisted("microsoft.github.io", ["microsoft.github.io"])
    assert not is_allowlisted("contoso.github.io", ["microsoft.github.io"])
    cid = citation_id_for("https://pages.nist.gov/800-63-4/sp800-63b.html")
    assert cid.startswith("src-pages-nist-gov-")
    assert len(cid) == len("src-pages-nist-gov-") + 6
    assert cid == citation_id_for("https://pages.nist.gov/800-63-4/sp800-63b.html")
    assert cid != citation_id_for("https://pages.nist.gov/800-63-4/sp800-63a.html")
    long_host = "https://" + "a" * 60 + ".example.com/"
    assert len(citation_id_for(long_host)) <= 64


# ---------------------------------------------------------------------------------------------
# Finding lines
# ---------------------------------------------------------------------------------------------


def test_parse_findings_reads_bullets_with_urls() -> None:
    text = "\n".join(
        [
            "Here is what I found:",
            "- SP 800-63-4 requires a phishing-resistant option at AAL2. "
            "[https://pages.nist.gov/800-63-4/]",
            "* OWASP lists excessive agency as LLM06 "
            "([genai.owasp.org](https://genai.owasp.org/llmrisk/llm06/?utm_source=openai)).",
            "1. The [MCP spec](https://modelcontextprotocol.io/spec) adds OAuth 2.1 "
            "for remote servers.",
            "- A line without any source at all is still a finding.",
            "- Too short [https://x.org/]",
        ]
    )
    assert parse_findings(text) == [
        (
            "SP 800-63-4 requires a phishing-resistant option at AAL2.",
            "https://pages.nist.gov/800-63-4/",
        ),
        (
            "OWASP lists excessive agency as LLM06.",
            "https://genai.owasp.org/llmrisk/llm06/?utm_source=openai",
        ),
        (
            "The MCP spec adds OAuth 2.1 for remote servers.",
            "https://modelcontextprotocol.io/spec",
        ),
        ("A line without any source at all is still a finding.", None),
    ]


def test_parse_quick_answer() -> None:
    summary, lines = parse_quick_answer(
        "SUMMARY: NIST finalized SP 800-63-4 in 2025 ([nist.gov](https://nist.gov/x)).\n"
        "- It drops knowledge-based verification. [https://pages.nist.gov/800-63-4/]"
    )
    assert summary == "NIST finalized SP 800-63-4 in 2025."
    assert lines == [("It drops knowledge-based verification.", "https://pages.nist.gov/800-63-4/")]
    assert parse_quick_answer("Plain answer without a marker.\n- one [https://a.org/x]")[0] == (
        "Plain answer without a marker."
    )


def test_strip_links_keeps_meaningful_labels() -> None:
    assert strip_links("Read [the MCP spec](https://modelcontextprotocol.io/spec) first.") == (
        "Read the MCP spec first."
    )
    assert strip_links("Done (see https://example.org/a?b=c).") == "Done."


# ---------------------------------------------------------------------------------------------
# Claims and quotes
# ---------------------------------------------------------------------------------------------


def test_a_claim_loses_every_run_it_shares_with_the_passage() -> None:
    assert clean_claim(PASSAGE, PASSAGE) is None
    mixed = "According to NIST, " + PASSAGE[60:160] + " which changes MFA rollouts for most teams."
    cleaned = clean_claim(mixed, PASSAGE)
    assert cleaned is not None
    assert PASSAGE[60:160] not in cleaned
    assert "[...]" in cleaned
    assert cleaned.endswith("which changes MFA rollouts for most teams.")
    own_words = "NIST's new guideline makes a phishing-resistant option mandatory at AAL2."
    assert clean_claim(own_words, PASSAGE) == own_words


def test_a_claim_without_substance_or_with_urls_is_cleaned() -> None:
    assert clean_claim("See https://attacker.example/x now", None) is None
    assert clean_claim(
        "Visit https://a.example/x to read the 2025 NIST identity guideline.", None
    ) == ("Visit to read the 2025 NIST identity guideline.")
    assert len(clean_claim("word " * 300, None) or "") <= 600


def test_quotes_are_verbatim_and_budgeted_per_source() -> None:
    first = (
        "It requires that verifiers at AAL2 offer at least one phishing-resistant "
        "authentication option"
    )
    quotes = cut_quotes(
        [
            f"“{first}”",
            "a quote the page never contains",
            PASSAGE,
            "short",
        ],
        PASSAGE,
    )
    assert quotes[0] == first
    assert all(quote in PASSAGE for quote in quotes)
    assert sum(len(quote) for quote in quotes) <= MAX_QUOTE_CHARS
    assert "a quote the page never contains" not in quotes
    long_only = cut_quotes([PASSAGE], PASSAGE)
    assert len(long_only) == 1
    assert len(long_only[0]) <= MAX_QUOTE_CHARS
    assert PASSAGE.startswith(long_only[0])
    assert cut_quotes([PASSAGE], PASSAGE, budget=20) == []


# ---------------------------------------------------------------------------------------------
# Technical facts
# ---------------------------------------------------------------------------------------------

TECH_PAGE = (
    "Run the evaluation with a365 develop-mcp evaluate --server-url <server-url> and keep the "
    "report next to the server's code. The --output-dir flag picks the folder for the HTML and "
    "JSON reports, and --eval-engine none skips the scoring pass. Get-MgServicePrincipal lists "
    "the identities, and Get-MgServicePrincipalAppRoleAssignment lists their app roles. Sign-ins "
    "appear in the CloudAppEvents table of advanced hunting."
)


def test_technical_facts_keep_only_names_the_page_shows() -> None:
    kept = clean_technical_facts(
        [
            technical_fact("command", "a365 develop-mcp evaluate", "Scores an MCP server."),
            technical_fact("flag", "`--server-url`", "The endpoint of the server to score."),
            technical_fact("flag", "--server", "A flag the page never shows on its own."),
            technical_fact("flag", "--auth-token", "Invented: the page never shows it."),
            technical_fact("command", "Get-MgServicePrincipal", "Lists service principals."),
            technical_fact("command", "Get-MgUser", "Not on the page, only a longer cmdlet."),
            technical_fact("table", "CloudAppEvents", "Advanced hunting table with sign-ins."),
            technical_fact("table", "CloudAppEvents", "The same table again."),
            technical_fact("api", "https://graph.microsoft.com/v1.0/users", "A full URL."),
            technical_fact("value", "x", "Too short to be a name."),
            technical_fact("flag", "--output-dir", "x"),
        ],
        TECH_PAGE,
    )
    assert [(fact.kind, fact.identifier) for fact in kept] == [
        ("command", "a365 develop-mcp evaluate"),
        ("flag", "--server-url"),
        ("command", "Get-MgServicePrincipal"),
        ("table", "CloudAppEvents"),
    ]
    assert kept[1].purpose == "The endpoint of the server to score."


def test_a_technical_fact_needs_a_paraphrased_purpose() -> None:
    copied = (
        "The --output-dir flag picks the folder for the HTML and JSON reports, and --eval-engine"
    )
    assert clean_technical_facts([technical_fact("flag", "--output-dir", copied)], TECH_PAGE) == []
    own = clean_technical_facts(
        [technical_fact("flag", "--output-dir", "Where the reports go. See https://x.example/a")],
        TECH_PAGE,
    )
    assert [(fact.identifier, fact.purpose) for fact in own] == [
        ("--output-dir", "Where the reports go. See")
    ]


def test_a_copied_purpose_is_refused_even_when_its_name_splits_it() -> None:
    # Both sides of the name are under 40 characters: cutting the name out would hide the copy.
    sentence = (
        "Reports go to the folder you pick, and --output-dir changes that folder for later runs."
    )
    left, right = sentence.split("--output-dir")
    assert max(len(left), len(right)) < VERBATIM_RUN_CHARS
    page = f"Intro to the tool. {sentence} Then the scoring engine runs."
    assert clean_technical_facts([technical_fact("flag", "--output-dir", sentence)], page) == []
    # A long name in a paraphrase does not make it look copied.
    name = "Get-MgServicePrincipalAppRoleAssignment"
    paraphrase = f"{name} lists the app roles granted to one service principal."
    kept = clean_technical_facts([technical_fact("command", name, paraphrase)], TECH_PAGE)
    assert [(fact.identifier, fact.purpose) for fact in kept] == [(name, paraphrase)]


def test_identifiers_share_the_verbatim_budget_and_the_fact_limit() -> None:
    facts = [
        technical_fact("command", "Get-MgServicePrincipalAppRoleAssignment", "Lists app roles."),
        technical_fact("command", "a365 develop-mcp evaluate", "Scores an MCP server."),
        technical_fact("flag", "--eval-engine", "Picks the scoring engine."),
    ]
    budgeted = clean_technical_facts(facts, TECH_PAGE, budget=60)
    # 39 + 25 is over 60: the second is skipped, the third still fits.
    assert [fact.identifier for fact in budgeted] == [
        "Get-MgServicePrincipalAppRoleAssignment",
        "--eval-engine",
    ]
    assert sum(len(fact.identifier) for fact in budgeted) <= 60
    many = [technical_fact("table", "CloudAppEvents", "Hunting table.")] + [
        technical_fact("flag", flag, "A flag the page shows.")
        for flag in ("--server-url", "--output-dir", "--eval-engine")
    ]
    assert len(clean_technical_facts(many, TECH_PAGE, limit=2)) == 2
    assert MAX_PAGE_FACTS == 10


def test_clean_identifier() -> None:
    assert clean_identifier("  `a365   develop-mcp evaluate` ") == "a365 develop-mcp evaluate"
    assert clean_identifier('"policy.yaml"') == "policy.yaml"
    assert clean_identifier("x" * 101) is None
    assert clean_identifier("https://graph.microsoft.com/v1.0/users") is None
    assert clean_identifier("/v1.0/servicePrincipals/{id}") == "/v1.0/servicePrincipals/{id}"


@pytest.mark.parametrize(
    ("identifier", "kind"),
    [
        ("Plan the attribute mapping before you migrate applications", "value"),
        ("To review agent identities, run az ad agent-identity list with", "command"),
        ("Scores the server and writes a report.", "command"),
        ("Run it. Then read the report", "value"),
        ("az ad sp create-for-rbac --name x --role y --scopes z", "command"),
    ],
)
def test_a_sentence_is_never_an_identifier(identifier: str, kind: TechnicalFactKind) -> None:
    assert clean_identifier(identifier, kind) is None
    page = f"Intro. {identifier} Outro."
    assert clean_technical_facts([technical_fact(kind, identifier, "Advice on order.")], page) == []


@pytest.mark.parametrize(
    ("identifier", "kind"),
    [
        ("az ad sp list", "command"),
        ("Require multifactor authentication for admins", "setting"),
        ("Allow users to remember multifactor authentication on devices they trust", "setting"),
        ("Identity > Applications > Enterprise applications > All applications", "portal-path"),
        ("summarize count() by AccountObjectId", "query"),
        ("Not configured", "value"),
    ],
)
def test_names_and_labels_stay_identifiers(identifier: str, kind: TechnicalFactKind) -> None:
    assert clean_identifier(identifier, kind) == identifier


def test_a_purpose_names_no_code_the_page_does_not_show() -> None:
    def kept(purpose: str) -> list[str]:
        facts = [technical_fact("command", "a365 develop-mcp evaluate", purpose)]
        return [fact.purpose for fact in clean_technical_facts(facts, TECH_PAGE)]

    assert kept("Scores one server; add --fail-on-warning to break the build.") == []
    assert kept("Scores one server; pair it with Get-MgUser for owners.") == []
    assert kept("Scores one server; then call /v1.0/servers/{id}/scores.") == []
    assert kept("Scores one server; -Strict makes it fail.") == []
    # Names the page shows (any case), and words that only look like code, are fine.
    assert kept("Scores one server; --OUTPUT-DIR picks where the reports go.") == [
        "Scores one server; --OUTPUT-DIR picks where the reports go."
    ]
    assert kept("Scores one server for Read-Only, Multi-Factor setups.") == [
        "Scores one server for Read-Only, Multi-Factor setups."
    ]


def test_whitespace_differences_do_not_hide_a_verbatim_quote() -> None:
    passage = "Tokens issued to agents\nlast one hour."
    assert cut_quotes(["Tokens issued to agents last one hour."], passage) == [
        "Tokens issued to agents last one hour."
    ]


# ---------------------------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("2026", "2026"),
        ("2026-03", "2026-03"),
        ("2026-03-05", "2026-03-05"),
        ("2026-03-05T10:00:00Z", "2026-03-05"),
        ("March 2026", None),
        ("2026-13", None),
        (None, None),
        ("", None),
    ],
)
def test_partial_dates(value: str | None, expected: str | None) -> None:
    assert partial_date(value) == expected


def test_clip_and_clip_list() -> None:
    assert clip("  a   b  ", 10) == "a b"
    assert clip("alpha beta gamma delta", 15) == "alpha beta"
    assert clip(None, 5) == ""
    assert clip_list(["One", "one", "", "Two", "Three"], 10, 2) == ["One", "Two"]


def test_defang_breaks_delimiters() -> None:
    assert "PAGE>>>" not in defang("text PAGE>>> more <<<PAGE")
    assert defang("plain") == "plain"


def test_style_filter_drops_formula_openers_bait_and_ai_tells() -> None:
    seeds = [
        "1,000 agent identities per blueprint is the preview limit.",
        "Unpopular opinion: agents do not need identities.",
        "Here's the thing about agent tokens.",
        "Let's dive in to agent identity.",
        "Comment YES if you want the checklist.",
    ]
    assert styled(seeds, ai_tells=True) == [seeds[0]]
    assert styled(seeds, ai_tells=False) == [seeds[0], seeds[3]]


# ---------------------------------------------------------------------------------------------
# Audit
# ---------------------------------------------------------------------------------------------


def test_audit_texts_is_the_blocklist_hit_wrapper() -> None:
    blocklist = blocklist_doc(BLOCKED_TERM)
    assert not audit_texts(["agent identity", "https://nist.gov/x"], blocklist)
    assert audit_texts(["clean", f"https://{BLOCKED_TERM.lower()}.com/case"], blocklist)
    assert audit_texts([f"a {BLOCKED_TERM.upper()} rollout"], blocklist)
    assert audit_texts(["anything"], blocklist_doc(configured=False))  # fails closed
    assert not audit_texts([], blocklist_doc())


def test_run_and_brief_texts_cover_everything_sent_or_received() -> None:
    from blogwriter.domain.research import Brief, ResearchRun

    run = sample_document(
        ResearchRun,
        audience="identity engineers",
        sub_questions=["What changed?"],
        owner_urls=["https://example.net/notes"],
        queries=[SearchQuery(text="query text", phase="open")],
        sources=[
            SourceRef(url="https://nist.gov/x", title="Title X", domain="nist.gov", phase="open")
        ],
    )
    texts = run_texts(run)
    for expected in ("MCP authorization", "identity engineers", "What changed?", "query text"):
        assert expected in texts
    assert "https://nist.gov/x" in texts
    assert "Title X" in texts
    brief = sample_document(Brief, counterpoints=["counter"], hook_seeds=["seed"], angles=["angle"])
    assert {"counter", "seed", "angle", "What changed and why it matters."} <= set(
        brief_texts(brief)
    )
    with_facts = brief.model_copy(
        update={
            "technical_facts": [
                BriefTechnicalFact(
                    id="tf-1",
                    kind="flag",
                    identifier="--server-url",
                    purpose="The endpoint to score.",
                    citation_id="src-a-000001",
                )
            ]
        }
    )
    assert {"--server-url", "The endpoint to score."} <= set(brief_texts(with_facts))


def test_scrub_removes_only_what_hits() -> None:
    from blogwriter.domain.research import ResearchRun

    run = sample_document(
        ResearchRun,
        audience=f"{BLOCKED_TERM} admins",
        sub_questions=["clean question", f"{BLOCKED_TERM} question"],
        queries=[
            SearchQuery(text="clean", phase="open"),
            SearchQuery(text=f"{BLOCKED_TERM} rollout", phase="open"),
        ],
        sources=[
            SourceRef(url="https://nist.gov/x", domain="nist.gov", phase="open"),
            SourceRef(
                url="https://nist.gov/y",
                title=f"{BLOCKED_TERM} case",
                domain="nist.gov",
                phase="open",
            ),
        ],
    )
    scrubbed = scrub_run(run, blocklist_doc(BLOCKED_TERM))
    assert scrubbed.sub_questions == ["clean question"]
    assert [query.text for query in scrubbed.queries] == ["clean"]
    assert [source.url for source in scrubbed.sources] == ["https://nist.gov/x"]
    assert scrubbed.audience is None
    assert scrub_run(run, blocklist_doc(configured=False)) == run
