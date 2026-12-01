"""Internal link targets: the site's live articles ranked for one article, and its hubs."""

from __future__ import annotations

from collections.abc import Sequence

from blogwriter.domain.settings import Blocklist, BlocklistTerm
from blogwriter.domain.testing import SAMPLE_NOW
from blogwriter.pipeline.links import (
    EXCERPT_CHARS,
    MAX_LINK_TARGETS,
    LinkTarget,
    LinkTargets,
    link_targets,
)
from blogwriter.publish.links import LiveArticle

ORIGIN = "https://owner-site.example"
TITLE = "Scope agent tokens per tool call"


def live(
    slug: str,
    *,
    title: str | None = None,
    pillar: str | None = "governance",
    tags: Sequence[str] = (),
    published_at: str = "2026-11-20T09:00:00Z",
    excerpt: str = "",
) -> LiveArticle:
    return LiveArticle(
        slug=slug,
        title=title or slug.replace("-", " ").capitalize(),
        excerpt=excerpt or f"What {slug} means in practice.",
        pillar=pillar,
        tags=tuple(tags),
        published_at=published_at,
    )


def blocklist(*terms: str) -> Blocklist:
    return Blocklist(
        id=Blocklist.SINGLETON_ID,
        created_at=SAMPLE_NOW,
        updated_at=SAMPLE_NOW,
        configured=True,
        terms=[
            BlocklistTerm(id=f"t-{index}", term=term, category="client")
            for index, term in enumerate(terms, 1)
        ],
    )


def targets(
    articles: Sequence[LiveArticle],
    *,
    title: str = TITLE,
    tags: Sequence[str] = ("mcp", "entra-id"),
    origin: str | None = ORIGIN,
    exclude: Sequence[str] = (),
    blocked: Blocklist | None = None,
    limit: int = MAX_LINK_TARGETS,
) -> LinkTargets:
    """The targets of the article "Scope agent tokens per tool call" (pillar ``agents``)."""
    return link_targets(
        articles,
        title=title,
        slug="scope-agent-tokens",
        pillar="agents",
        tags=tags,
        blocklist=blocked or blocklist(),
        origin=origin,
        exclude=exclude,
        limit=limit,
    )


def slugs(found: LinkTargets) -> list[str]:
    return [target.url.rsplit("/", 1)[-1] for target in found.articles]


def test_shared_pillar_and_tags_rank_first_then_title_words_then_the_newest() -> None:
    articles = [
        live("governance-old", published_at="2026-10-01T09:00:00Z"),
        live("token-lifetimes", title="Token lifetimes for every tool call", pillar="identity"),
        live("mcp-gateway", title="An MCP gateway pattern", pillar="agents", tags=["mcp"]),
        live("agents-weekly", pillar="agents", published_at="2026-11-29T09:00:00Z"),
        live(
            "entra-agent-ids",
            title="Agent identities in Entra",
            pillar="identity",
            tags=["entra-id", "mcp"],
        ),
        live("governance-new", published_at="2026-11-28T09:00:00Z"),
    ]
    assert slugs(targets(articles)) == [
        "entra-agent-ids",  # two shared tags, one shared title word ("agent")
        "mcp-gateway",  # same pillar and one shared tag
        "agents-weekly",  # same pillar
        "token-lifetimes",  # unrelated topic, but "tool" and "call" in the title
        "governance-new",  # nothing shared: newest first
        "governance-old",
    ]


def test_the_article_itself_and_blocklisted_articles_are_never_offered() -> None:
    articles = [
        live("scope-agent-tokens", pillar="agents"),  # the article's own slug
        live("first-published-slug", pillar="agents"),
        live("fabrikam-rollout", pillar="agents"),
        live("vendor-story", title="What Fabrikam taught us", pillar="agents"),
        live("quiet-story", excerpt="A rollout at FABRIKAM.", pillar="agents"),
        live("tagged-story", tags=["fabrikam"], pillar="agents"),
        live("kept", pillar="agents"),
    ]
    found = targets(articles, exclude=["first-published-slug"], blocked=blocklist("Fabrikam"))
    assert slugs(found) == ["kept"]


def test_at_most_twenty_targets() -> None:
    articles = [live(f"post-{index:02d}") for index in range(25)]
    assert len(targets(articles).articles) == MAX_LINK_TARGETS == 20
    assert len(targets(articles, limit=3).articles) == 3


def test_targets_carry_what_the_prompt_shows() -> None:
    long_excerpt = "Scoping every token to one tool call limits the blast radius. " * 10
    (target,) = targets(
        [live("mcp-gateway", pillar="agents", tags=["mcp", "gateway"], excerpt=long_excerpt)]
    ).articles
    assert target == LinkTarget(
        url=f"{ORIGIN}/blog/mcp-gateway",
        title="Mcp gateway",
        excerpt=target.excerpt,
        pillar="agents",
        tags=("mcp", "gateway"),
    )
    assert len(target.excerpt) <= EXCERPT_CHARS
    assert long_excerpt.startswith(target.excerpt)


def test_urls_are_absolute_on_the_site_origin_or_site_relative_without_one() -> None:
    articles = [live("mcp-gateway")]
    absolute = targets(articles, origin=f"{ORIGIN}/")
    assert absolute.articles[0].url == f"{ORIGIN}/blog/mcp-gateway"
    assert absolute.topic_hub == f"{ORIGIN}/topics/agents"
    relative = targets(articles, origin=None)
    assert relative.articles[0].url == "/blog/mcp-gateway"
    assert relative.topic_hub == "/topics/agents"


def test_the_ignite_hub_only_for_ignite_2026_articles() -> None:
    articles = [live("mcp-gateway")]
    assert targets(articles).ignite_hub is None
    announced = targets(articles, title="What Microsoft announced for agents at Ignite 2026")
    assert announced.ignite_hub == f"{ORIGIN}/ignite-2026"
    assert targets(articles, tags=["ignite"]).ignite_hub == f"{ORIGIN}/ignite-2026"
    assert targets(articles, title="My Ignite 2025 recap", tags=["ignite"]).ignite_hub is None


def test_no_live_article_to_offer_means_no_links_at_all() -> None:
    assert targets([]) == LinkTargets()
    assert targets([live("scope-agent-tokens")]) == LinkTargets()
