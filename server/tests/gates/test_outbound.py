"""Gate 7: the outbound allowlist, links to the site's live articles, tracking parameters, raw
HTML, clearance per version."""

from __future__ import annotations

from collections.abc import Collection, Sequence

import pytest

from blogwriter.domain.articles import Article, Clearance, OwnerSignalRef
from blogwriter.domain.common import Citation, Finding
from blogwriter.domain.settings import EmployerPolicy, PillarSettings
from blogwriter.domain.testing import SAMPLE_NOW, sample_document
from blogwriter.gates.document import prepare_text
from blogwriter.gates.outbound import (
    SHARED_HOSTS,
    allowed_domains,
    allowed_repositories,
    clearance_findings,
    clearance_required,
    host_allowed,
    link_findings,
    policy_findings,
    repository_of,
)
from blogwriter.gates.testing import SAMPLE_META, sample_brief, usable_story

PILLARS = PillarSettings.default(SAMPLE_NOW)
SITE = "owner-site.example"


def check(
    body: str,
    *,
    site_host: str | None = SITE,
    allowlisted: bool = True,
    live_slugs: Collection[str] | None = None,
) -> list[Finding]:
    brief = sample_brief(
        citations=[
            Citation(
                id="src-vendor",
                url="https://vendor.example.org/report",
                title="A vendor report",
                domain="vendor.example.org",
                allowlisted=allowlisted,
            )
        ],
        quotes=[],
    )
    text = prepare_text(SAMPLE_META, body)
    return link_findings(
        text, pillars=PILLARS, brief=brief, site_host=site_host, live_slugs=live_slugs
    )


def codes(findings: Sequence[Finding]) -> list[str]:
    return [finding.code for finding in findings]


@pytest.mark.parametrize(
    "body",
    [
        "See [the guide](https://learn.microsoft.com/entra/identity/) for details.",
        "See [the docs](https://docs.learn.microsoft.com/x) (a subdomain of the allowlist).",
        "Read [the report](https://vendor.example.org/report) from the brief.",
        "My [earlier post](https://owner-site.example/blog/agents) and [a section](#setup).",
        "A [site-relative link](/blog/agents) and an image:\n\n![Diagram](/blog-media/x/a.png)",
        "Write to [me](mailto:me@owner-site.example) if you disagree.",
        "Plain text with no links at all, and `<iframe>` inside code is fine.",
    ],
)
def test_allowed_links_pass(body: str) -> None:
    assert check(body) == []


@pytest.mark.parametrize(
    ("body", "code"),
    [
        ("See [this](https://random-blog.example.net/post).", "outbound-domain"),
        ("See [this](https://notlearn.microsoft.com.evil.example/x).", "outbound-domain"),
        ("An image ![x](https://images.example.net/a.png) inline.", "outbound-domain"),
        ("See [this](http://learn.microsoft.com/x).", "outbound-scheme"),
        ("See [this](javascript:alert(1)).", "outbound-scheme"),
        ("See [this](//learn.microsoft.com/x).", "outbound-scheme"),
        ("Mail [someone](mailto:someone@other.example).", "outbound-mailto"),
        (
            "See [the guide](https://learn.microsoft.com/x?utm_source=linkedin).",
            "tracking-parameter",
        ),
        ("See [the guide](https://learn.microsoft.com/x?fbclid=abc&a=1).", "tracking-parameter"),
        ("<div>raw html</div>", "outbound-html"),
        ('<iframe src="https://evil.example"></iframe>', "outbound-iframe"),
        ('<form action="/x"><input name="q"></form>', "outbound-form"),
        ("Text with an inline <script>x</script> tag.", "outbound-html"),
    ],
)
def test_refused_links_and_html_are_hard(body: str, code: str) -> None:
    findings = check(body)
    assert code in codes(findings)
    for finding in findings:
        assert finding.severity == "block"
        assert not finding.overridable
        assert finding.start is not None


def test_citation_domains_need_the_allowlist() -> None:
    body = "Read [the report](https://vendor.example.org/report) from the brief."
    assert codes(check(body, allowlisted=False)) == ["outbound-domain"]


def test_without_a_site_origin_the_site_is_like_any_domain() -> None:
    body = "My [earlier post](https://owner-site.example/blog/agents)."
    assert codes(check(body, site_host=None)) == ["outbound-domain"]
    assert codes(check("Write to [me](mailto:me@owner-site.example).", site_host=None)) == [
        "outbound-mailto"
    ]


def test_links_to_the_sites_articles_must_name_a_live_one() -> None:
    body = (
        f"Read [how I scoped tokens](https://{SITE}/blog/scoped-tokens), [the same post]"
        f"(/blog/scoped-tokens/), [the agents hub](https://{SITE}/topics/agents), [the Ignite "
        f"hub](https://{SITE}/ignite-2026) and [every post](/blog).\n\n"
        f"Not [a draft](https://{SITE}/blog/not-published) or [an old slug](/blog/old-slug).\n\n"
        "![A diagram](/blog/not-an-article.png)\n"
    )
    findings = check(body, live_slugs={"scoped-tokens"})
    assert codes(findings) == ["outbound-not-live", "outbound-not-live"]
    assert [finding.ref for finding in findings] == [
        f"https://{SITE}/blog/not-published",
        "/blog/old-slug",
    ]
    for finding in findings:
        assert (finding.severity, finding.overridable) == ("block", False)
        assert finding.start is not None
        assert body[finding.start : finding.end] == finding.ref
    assert check(body) == []  # without the live articles, nothing judges them


def test_without_a_site_origin_only_site_relative_article_links_are_judged() -> None:
    absolute = f"My [earlier post](https://{SITE}/blog/agents)."
    assert codes(check(absolute, site_host=None, live_slugs=set())) == ["outbound-domain"]
    relative = "My [earlier post](/blog/agents)."
    assert codes(check(relative, site_host=None, live_slugs=set())) == ["outbound-not-live"]
    assert check(relative, site_host=None, live_slugs={"agents"}) == []


def test_domains_cover_subdomains_only_on_label_boundaries() -> None:
    domains = allowed_domains(pillar="identity", pillars=PILLARS, brief=None, site_host=None)
    assert "learn.microsoft.com" in domains
    assert host_allowed("LEARN.microsoft.com.", domains)
    assert host_allowed("sub.learn.microsoft.com", domains)
    assert not host_allowed("evilopenid.net", domains)
    assert not host_allowed("evilmicrosoft.com", domains)
    assert not host_allowed("learn.microsoft.com.example.net", domains)
    # The identity allowlist names microsoft.com, which covers every Microsoft subdomain.
    assert host_allowed("devblogs.microsoft.com", domains)
    assert not host_allowed("microsoft.github.io.example.net", domains)
    assert allowed_domains(pillar=None, pillars=PILLARS, brief=None, site_host=None) == frozenset()


def github_check(body: str, *, citations: Sequence[Citation] = ()) -> list[Finding]:
    """Gate 7 for the identity pillar, whose default allowlist names github.com."""
    brief = sample_brief(citations=list(citations), quotes=[])
    return link_findings(
        prepare_text(SAMPLE_META, body), pillars=PILLARS, brief=brief, site_host=SITE
    )


REPO = "https://github.com/microsoft/agent-governance-toolkit"


def test_a_shared_code_host_is_never_a_whole_allowed_domain() -> None:
    identity = PILLARS.get(SAMPLE_META.pillar or "")
    assert identity is not None
    assert "github.com" in identity.research_domains  # GitHub sources are trusted for research
    cited = Citation(
        id="src-github-agt",
        url=f"{REPO}/blob/main/README.md",
        title="Agent governance toolkit",
        domain="github.com",
        allowlisted=True,
    )
    allowed = (
        f"See [the toolkit]({REPO}), [its policy file]({REPO}/blob/main/policy.yaml), "
        "[the same repo](https://GitHub.com/Microsoft/Agent-Governance-Toolkit.git) and "
        "[GitHub's docs](https://docs.github.com/en/actions)."
    )
    assert github_check(allowed, citations=[cited]) == []
    refused = [
        "Install [this fork](https://github.com/micros0ft/agent-governance-toolkit).",
        "Use [a lookalike](https://github.com/microsoft/agent-governance-tool).",
        "Read [a gist](https://gist.github.com/someone/0123456789abcdef).",
        "See [GitHub](https://github.com/).",
    ]
    for body in refused:
        findings = github_check(body, citations=[cited])
        assert codes(findings) == ["outbound-domain"], body
        assert not findings[0].overridable
    # Without a cited repository, no repository on the shared host may be linked, even though
    # the allowlist names github.com and a citation's domain is github.com.
    assert codes(github_check(f"See [the toolkit]({REPO}).")) == ["outbound-domain"]
    uncited = cited.model_copy(update={"allowlisted": False})
    assert codes(github_check(f"See [the toolkit]({REPO}).", citations=[uncited])) == [
        "outbound-domain"
    ]


def test_shared_hosts_scope_links_to_cited_repositories() -> None:
    assert {"github.com", "gist.github.com"} <= SHARED_HOSTS
    assert repository_of(f"{REPO}/tree/main/docs?x=1#top") == (
        "github.com/microsoft/agent-governance-toolkit"
    )
    assert repository_of("https://github.com/Microsoft/Repo.git") == "github.com/microsoft/repo"
    assert repository_of("https://github.com/") is None
    assert repository_of("https://learn.microsoft.com/a/b") is None
    owner_page = Citation(
        id="src-github-microsoft",
        url="https://github.com/microsoft",
        title="Microsoft on GitHub",
        domain="github.com",
        allowlisted=True,
    )
    brief = sample_brief(citations=[owner_page], quotes=[])
    # A cited owner page allows that owner's repositories.
    assert allowed_repositories(brief) == frozenset({"github.com/microsoft"})
    assert github_check(f"See [it]({REPO}).", citations=[owner_page]) == []
    assert allowed_repositories(None) == frozenset()


def article(**fields: object) -> Article:
    values: dict[str, object] = {"meta": SAMPLE_META, "markdown": "Body."}
    values.update(fields)
    return sample_document(Article, **values)


def test_clearance_is_bound_to_this_exact_version() -> None:
    sha = "a" * 64
    case_study = article(meta=SAMPLE_META.model_copy(update={"format": "case-study"}))
    assert clearance_required(case_study, stories=[])
    assert codes(clearance_findings(case_study, stories=[], content_sha256=sha)) == [
        "clearance-required"
    ]
    attested = case_study.model_copy(
        update={"clearance": Clearance(required=True, content_sha256=sha, attested_at=SAMPLE_NOW)}
    )
    assert clearance_findings(attested, stories=[], content_sha256=sha) == []
    edited = clearance_findings(attested, stories=[], content_sha256="b" * 64)
    assert codes(edited) == ["clearance-required"]
    assert not edited[0].overridable


def test_anonymized_stories_require_clearance_even_without_the_flag() -> None:
    story = usable_story(confidentiality="anonymized")
    uses_story = article(owner_signals=[OwnerSignalRef(kind="story", id=story.id)])
    assert not uses_story.clearance.required
    assert clearance_required(uses_story, stories=[story])
    assert not clearance_required(article(), stories=[story])  # not referenced
    public = usable_story(confidentiality="public")
    assert not clearance_required(
        article(owner_signals=[OwnerSignalRef(kind="story", id=public.id)]), stories=[public]
    )


def test_an_unsaved_policy_warns() -> None:
    unsaved = EmployerPolicy.default(SAMPLE_NOW)
    findings = policy_findings(unsaved)
    assert [(f.code, f.severity) for f in findings] == [("policy-not-configured", "warn")]
    assert policy_findings(unsaved.model_copy(update={"configured": True})) == []
