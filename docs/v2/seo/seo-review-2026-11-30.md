# SEO review: jatinmadan.com

30 November 2026.

**Sources:**
- a crawl of all 34 sitemap URLs
- the portfolio and Blog Writer code
- about 90 live web searches
- lab performance tests
- primary sources from Google, Bing, OpenAI, Anthropic, Perplexity and Microsoft, dated up to 24 Nov 2026

**How it was checked:**
- Seven auditors produced 96 findings.
- Two independent verifiers re-checked every one: 64 confirmed, 32 partly confirmed and corrected, none refuted. They also added 5 findings of their own.
- A completeness review added 36 more (accessibility, inbound links, images and video, product renames, other gaps; 29 confirmed, 7 corrected). It also checked all 48 Ignite tracker rows against Microsoft's current pages.
- Search positions come from a web-search tool whose index isn't Google's. Treat them as indicative until Search Console is set up.

## Status (1 Dec): week 1 shipped

**Code:**
- Portfolio `7fd37c5` and Blog Writer `c971966` are live; CI, deploys and Blog Writer's health check passed.
- Blog Writer: search titles and descriptions, honest modified dates with a "Minor fix" option, a limit of 2 new articles per rolling 7 days (owner override), the pre-publish overlap check through the reservation ledger, wider IndexNow pings, internal links, and forbidden-topic checks on search text.
- Portfolio: no duplicate References section, new hub intros, the Defender tracker row corrected, and every row "Checked Nov 30, 2026".

**Live data:**
- **Cloud HSM post:** retired (410, out of the sitemap and hubs).
- **The 21 articles:** each now has its reviewed search title and description. The four credit-only corrections no longer move "Updated", `dateModified` or the sitemap `lastmod`. The three substantive ones carry their real change time.
- **IndexNow:** accepted all 403 URLs (33 live, 350 retired, 15 redirected, 5 removed pages).

**Image and diagram batch (1 Dec, later):** portfolio `1fe6a53` and Blog Writer `94de1f2` are live, and all 21 articles were re-rendered in place (no new versions, dates or correction notes):
- **Diagrams:** fonts subset (about 336 KB → 38 KB on average), wide flowcharts redrawn top-down (3:1 or wider: 17 → 0), and alt text from the diagram's own labels.
- **Heroes:** quality 78, about 77 KB → 28 KB on average, with 640/960/1200 px variants and `srcset` on the hero, cards and inline images.
- **Google:** 16:9, 4:3 and 1:1 crops are listed first in `BlogPosting.image`; the title card stays as og:image.
- **AI disclosure:** every illustration carries the `trainedAlgorithmicMedia` metadata.
- **Hero alt text:** rewritten on all 21 articles.
- **Not done:** inline-image alt text waits for each article's next real edit.

**Crawl logging and article markup (1 Dec, evening):** portfolio `92670f9` and Blog Writer `2527893` are live.
- **Crawl log:** every site request logs a `site_request` line (path, status, bot label, `bot_verified` against published IP ranges, no IPs). `scripts/crawl-report.sh` runs the hits, first-fetch, errors and feeds queries. Verification starts after the first range refresh, 04:20 Eastern.
- **Articles:** all 21 now have 0 unlabelled checkboxes (105 decorative boxes), 0 "[n:m]" markers (1,331 labelled "Reference n") and 46 tables named from their headings.
- **Retired posts:** the 410 page links the topics, the latest writing and the Ignite 2026 tracker.

**ChatGPT and Claude (1 Dec, night):** Blog Writer `045ed0d` is live (CI, deploy and health passed).
- **Access is fine.** robots.txt allows every AI crawler, and nothing in front of the site blocks them. OAI-SearchBot, ChatGPT-User, GPTBot, ClaudeBot, Claude-SearchBot, Claude-User and PerplexityBot all get the full server-rendered article.
- **Claude's search doesn't have the articles yet.** The articles are 3–4 days old. Neither the exact titles nor a quoted sentence from an article returned the site; Microsoft Learn and independent blogs came back instead. Claude Code's web search uses the same backend as Claude's API, which matches Brave Search's results. Claude.ai's default search may now use a separate index.
- **ChatGPT can't be tested from here.** OpenAI's docs say to allow OAI-SearchBot and its IP ranges, which the site does. ChatGPT search mixes OpenAI's own index with outside providers (Bing, Google results, Web IQ). There's no submission tool.
- **Code (live):**
  - Claude's crawlers and Perplexity-User are now verified against the operators' published IP lists. Perplexity's list moved to perplexity.ai.
  - Each request logs `ai_referrer`: the assistant a visitor came from, taken from the referer or `utm_source`. ChatGPT tags every link it cites with `utm_source=chatgpt.com`.
  - `scripts/crawl-report.sh ai` shows, per assistant and page: search crawls, fetches made while answering someone, training crawls, and visits from answers.
  - Verified live: a ChatGPT-tagged and a Claude-referred test visit were each logged under their assistant, and none of the hour's 792 log lines contains a query string. Every row the `ai` report shows from before 02:00 UTC on 2 Dec is my own test traffic, not real AI use.
- **What gets you cited:**
  - being in Bing, Google and Brave
  - links from pages those engines already crawl
  - first-hand, specific pages

  llms.txt and AI markup remain no-lift items.

**Still yours:**
- the week-1 owner steps (Search Console, Bing Webmaster Tools, a cookieless measurement choice)
- Brave Search: submit the home page, /blog, /ignite-2026 and your best articles at search.brave.com/submit-url (Claude's main search source; Brave has no sitemap or IndexNow)
- the decision on the FTD-derived story, and review of the 12 proposed stories
- your profile and repo fixes

This report stays out of the public repo.

## The short answer

**Ranking first for "Ignite" or "AI" isn't achievable, and it isn't the prize.** Microsoft and news outlets own the head terms. Results for "Microsoft Ignite 2026", "Ignite 2026 announcements" and "Microsoft AI agents" are 80–100% microsoft.com and news sites.

What one practitioner can own is the layer underneath, for Microsoft identity and AI-agent security:
- comparisons and limits
- "what changed" and GA-versus-preview pages
- tested how-tos
- migration field guides

Independent sites hold #1 for many of those searches today. AI answer engines cite the same kind of page: dated, specific facts that reconcile conflicting sources.

**Positioning:** *the tested, status-accurate independent source for Microsoft identity and AI-agent security.* Widen into adjacent Microsoft AI topics only as authority builds. Google's 2026 guidance says it judges expertise topic by topic, which rewards a tight focus.

**Today the site is invisible in search**, for three reasons:

1. **Search engines haven't picked up the new site.**
   - The index we tested holds a pre-September copy: the old home title, the old résumé, and 12 retired posts that now return 410.
   - None of the 22 current articles, /ignite-2026 or the topic hubs appears in 40 topic searches.
   - Search Console and Bing Webmaster Tools aren't verified, and analytics are off: the GA4 and Clarity IDs are built into the live bundle as empty strings.
2. **The content pattern is a risk.**
   - 21 AI-drafted articles (about 4,100 words each) went live in 21 hours, on a domain whose earlier posts were AI rewrites of other people's articles.
   - 20 of the 21 open with the same anecdote, none reports a test you ran, and several say they are documentation-based plans.
   - 9 more Ignite articles are already wired into the tracker.

   This matches what Google's scaled-content and helpful-content guidance warns about. It isn't a clear violation, but it is the likeliest reason the new articles would be quietly devalued.
3. **There's no off-site authority yet:** no talks, three linked profiles, and no newsletter mentions.

**The technical base is sound, and it isn't what's holding the site back:**
- Every page is crawlable, self-canonical and server-rendered.
- Structured data validates with 0 errors.
- Core Web Vitals pass in lab tests: mobile LCP 1.65–1.72 s on Slow 4G, CLS 0.
- The feeds are valid full-content RSS.
- Removed pages return 410.
- Every search and AI crawler gets in.

## Decide first: the anecdote in 20 articles comes from the FTD stories

The opening that 20 of 21 articles share ("the agent registry recorded approved scopes but didn't enforce them…", "revocation in under ten minutes") comes from the approved story *Agent runtime controls and reversible containment design*. That story was seeded from the Frontier Threat Defense programme:
- It sits next to the archived seeds *Frontier Threat Defense programme strategy* and *Executive security metrics and maturity baseline*, and the latter describes the same registry.
- The 27 Nov run notes record "4 FTD stories approved".
- The other approved story, *Autonomous agent intrusion case study*, likely comes from the same programme.

The voice guide is also built only from the FTD pages; rebuilding it from your hand-written LinkedIn posts is still on your list. The story is anonymized, but it is client-programme material, repeated across 20 live pages.

**Your call:** keep it approved, or retire it.
- Either way, don't expand it. (An auditor suggested telling it "once and in full"; the verifier vetoed that.)
- If it stays, limit it to one brief mention in one article, and describe your role the same way each time. It currently varies between "I reviewed", "I worked on" and "I drafted".
- The 20 openings need rewriting regardless, for search reasons.

**Also review the 12 stories still marked *proposed* in Blog Writer** (Library → Stories), seeded from your About page: Okta-to-Entra migration and the accelerator, the External ID rollout, hybrid identity, the agent security framework, the SecOps fleet and others. They're the first-hand material the articles are missing, and the pipeline can only use approved stories. Check *Defense strategy for autonomous AI intrusions* for FTD origin before approving it.

## Plan, sequenced for about 3 hours a week

### Week 1

**You (1–2 h):**
1. **Google Search Console.**
   - Add a *Domain* property via a DNS TXT record in Cloudflare (no deploy needed) and submit `/sitemap.xml`.
   - In Settings, confirm the site is *included in Search generative AI features*. Google's 24 Nov 2026 docs make this a condition for AI Overview and AI Mode citations; the default appears to be "included".
   - URL-inspect and request indexing for `/`, `/ignite-2026`, `/blog`, the `/topics/*` pages and your 5 best articles.
2. **Bing Webmaster Tools.** Import the site from Search Console and submit the sitemap, then watch *AI Performance* (Copilot citations and grounding queries).
3. **Stories.** Decide on the FTD story, and review the 12 proposed stories.
4. **Analytics: start cookieless.**
   - **Don't just set the GA4 and Clarity IDs.** The site has no privacy page and no consent handling. GA4's terms require a privacy policy, and EEA/UK/Swiss visitors need consent (Clarity has enforced it since 31 Oct 2025).
   - Measure with Search Console, Bing Webmaster Tools and the gateway's bot log (backlog #15).
   - Optionally add Cloudflare Web Analytics, which is cookieless and needs no banner.
   - Turn on GA4/Clarity only after a /privacy page and consent mode exist.

**Me (code; nothing ships until you say deploy):**

| Fix | Where |
|---|---|
| Write the `seo{}` block the portfolio already reads: `metaTitle` ≤ 60 chars with the product name first, `metaDescription` 120–155 chars. Backfill the 22 posts. Today 21 of 22 titles exceed 60 chars (the longest is 108), and descriptions run 230–295. | Blog Writer |
| Publish-rate guard (at most 2–3 new articles per rolling 7 days, owner override) and a pre-publish overlap check against live articles. | Blog Writer |
| Give the draft and revise steps the site's own articles as allowed link targets. Today only 10 in-body links exist between 22 articles, because the prompt forbids links outside the brief. | Blog Writer |
| One-time IndexNow submission of the whole site (34 live + 349 retired + 15 redirected URLs). Also widen the pings: publish adds the home page and every hub; unpublish adds the hubs and sitemap; renames add the old slugs. | one-off + Blog Writer |
| Remove the duplicate "References" section (20 of 22 articles have two, with the same `id`). | portfolio |
| Fix the /topics/agents intro, which says most posts are "short AI-drafted summaries". | portfolio |
| Tracker: Defender runtime protection for local agents is marked GA, but Learn and your own article say Preview. Add a "last verified" date per row. | portfolio |
| Retire the October Cloud HSM post: an unsourced AI summary that reuses Microsoft's title. Unpublish it in Blog Writer; the tombstone returns 410. | Blog Writer |
| Corrections that only add credit links shouldn't move "Updated" or `dateModified`. Google says to change dates only for substantial changes. | Blog Writer |

### Weeks 2–8 (about 3 h a week)

- **About 2 h: one flagship a week, built from your own experience.**
  1. First: **"Okta to Entra migration: rollback, cohorts and app waves from a 2,000-app programme"**. It's your most distinctive asset and needs no lab. Consultancies hold those searches, and Microsoft's guides don't appear to cover rollback. Check employer policy first. Grow the thin migration-dashboard page into its companion.
  2. Then add **one feasible lab test** to an existing article: pass/fail, error codes, sign-in-log fields, timings, screenshots, and scripts in a public repo. Pick tests that don't need Microsoft 365 E7 or limited-preview access, such as Foundry egress deny rules or Conditional Access for agent identities. Keep "Prove…/Test…" titles for articles with results.
- **Release the 9 queued Ignite drafts at 1–2 a week, inside the same budget.** Give each a non-template opening and a manual fact-check. Start with the gap-fillers (PIM, passkeys, guest lifecycle, resource policy), and check the Foundry agent-controls draft against the two live Foundry articles first.
- **About 1 h: distribution.**
  - **LinkedIn link experiment.** Blog Writer's LinkedIn posts are link-free by rule, so nothing sends readers to the site today. For each flagship, publish one derivative post with a logged link exception: put the link with `utm_source=linkedin&utm_campaign=<slug>` in the post or the first comment. Keep the others link-free, and compare clicks after 6–8 posts.
  - Point your LinkedIn Featured section and website field at /ignite-2026 and your best article.
  - One community action: a Microsoft Q&A answer, or your best piece of the month offered to Entra.News (no submission form; the curator picks from what they see).
- **Retitle query-first with official names as you touch articles.** Only 1 of 13 Ignite-tagged titles says "Ignite". For example:
  - "MXC" should be "Microsoft Execution Containers"
  - the red-team article needs "CI/CD" and "AI Red Teaming Agent"
  - "secretless azd releases" is searched as "GitHub Actions OIDC"
- **Separate three real overlaps.** Differentiate now; merge only if Search Console shows the pairs competing.

  | Overlap | Fix |
  |---|---|
  | Defender Audit-to-Block in both local-agent articles | One owns Defender runtime protection; the other becomes Intune Execution Containers containment. |
  | The two `foundry-hosted-agent-egress-*` articles | One owns egress controls; the other is VNet isolation. |
  | Agent ID per-tool scope and cutoff in two articles | Split per-tool access and token cutoff cleanly, and cross-link. |

### Month 3 onwards

- **One pillar page: "Microsoft Entra Agent ID explained".** Assemble it with the pipeline from the five Agent ID articles plus your edits: what it is, GA/preview status with a "last verified" date, a start-here path, and FAQ-style questions. Make the five a `series`. Add Topics to the main nav. Decide on more pillars once Search Console data shows where impressions are.
- **Comparison and status pages** where searches are less contested (several still have only vendor or forum answers):

  | Page | Who ranks now |
  |---|---|
  | Agent 365 vs Entra Agent ID vs agent users | top 5 are vendors |
  | Foundry hosted agents after Ignite: limits | the AI answer couldn't find them |
  | Foundry agent data residency | no page covers it |
  | Azure Agent Grid vs AKS agent sandbox | one practitioner post |

- **Events.** Build the next Build and Ignite trackers in advance from the session catalogs. Publish the GA/preview table within 24 h of the Book of News, then 1–3 substantive hands-on posts within 72 h, not a post per feature. This time your articles went out 10–12 days after the keynote; the ranking independent posts went out in 2–3 days.
- **Talks.** One conference abstract or podcast pitch a quarter.
  - **Identiverse 2027** (28 Jun–1 Jul, Las Vegas): the call is open now (no deadline shown), and its topics have included non-human and agentic AI identity. Do this first.
  - A **January** Ignite-recap talk at the Seattle Global AI chapter.
  - Calendar the Experts Live windows: UK Sep–Nov, Denmark Jun–Aug.
- **Microsoft MVP.** You can't apply: a current MVP or a full-time Microsoft employee nominates you, after at least 12 months of sustained contributions. Treat it as a by-product, and keep a contribution ledger from today (date, area, URL, metric).
- **Syndication.** While articles are new, post summaries, not full copies. Republish full text only after the original is indexed, and with a canonical link (dev.to `canonical_url`, Medium's import).
- **Profiles.** Add each new profile (Sessionize, Microsoft Learn, Credly) to `Person.sameAs`. Use one name, headline, photo and bio everywhere.
- **Revisit this plan** after 6–8 weeks of Search Console data.

## Technical backlog (code changes I can make)

All verified. None blocks indexing; ordered by value.

| # | Fix | Where | Effort |
|---|---|---|---|
| 1 | **Diagrams.** Each SVG embeds two complete Inter fonts (~231 KB; the largest file on every article). Wide flowcharts render at a median 16% scale on phones. All 21 have `alt="Diagram"`. Subset the fonts, lay out top-down, generate real alt text and captions, and keep key facts in text. | Blog Writer render, portfolio CSS | M |
| 2 | **Article images.** List 16:9, 4:3 and 1:1 hero crops (≥ 1200 px wide) first in `BlogPosting.image`, for Discover and Article thumbnails. Keep the title card as `og:image` for LinkedIn. | Blog Writer + portfolio | M |
| 3 | **Cache HTML at the edge.** 30 of 34 pages are `force-dynamic` (`private, no-store`, no ETag), so one 0.25-vCPU container renders every request; 10 parallel requests took about 2 s. Cache in the gateway or at Cloudflare (the zone is already there, with the proxy off) and purge on publish. Don't move listings to ISR: the build can't reach Cosmos and would cache empty lists. Proxying through Cloudflare needs an origin-certificate change first. | gateway / infra | M |
| 4 | **Images.** Re-encode WebP at q≈78 and serve `srcset` width variants. Heroes average 79 KB (max 168 KB), and every device gets the 1536 px file. | Blog Writer + portfolio | M |
| 5 | **Real modified dates.** Add `contentModifiedAt`, so substantive revisions update "Updated", `dateModified` and `lastmod`. | both | M |
| 6 | **Ignite hub.** Point `about` at the Microsoft Ignite series entity (Wikidata Q7692116), or use an `Event` with `superEvent`. Add a breadcrumb, its own OG card, a descriptive H2 and an RSS feed. Optionally move the tracker rows to Cosmos, so updating a status doesn't need a deploy (which also restarts Blog Writer). | portfolio | S–M |
| 7 | **Author entity.** Use a real headshot for `Person.image`: today it's the placeholder card, which Google's ProfilePage guidance says not to use. Add Agent ID, MCP, Agent 365 and Global Secure Access to `knowsAbout`. | portfolio | S |
| 8 | **Brotli** in the gateway or at the CDN: article transfers drop from 68.7 KB to about 35 KB. | gateway | S |
| 9 | **Pagination or `/blog/archive`** before the 50-post cap drops older articles from every listing. | portfolio | M |
| 10 | **`/ai`:** 308 it to `/topics/agents`, or fill it. Low impact. | portfolio | S |
| 11 | **Blog cache:** serve stale data while refreshing (the first request after an idle minute waits 0.1–0.5 s). | portfolio | S |
| 12 | **"Common questions" sections** (3–5 cited answers) where real questions exist. Bing lists FAQ sections and tables as citation helpers. No FAQPage markup. | Blog Writer outline | S |
| 13 | **Small items:** the two-hop `http://www` redirect; the obsolete `interest-cohort` Permissions-Policy; `access.jatinmadan.com` answering 200 for every path; `noindex` for `resume.pdf` (your call: it carries contact details, and the indexed copy is stale while the live one is current). | various | S |
| 14 | **Optional:** a "preferred source on Google" link next to RSS, and a Google Search profile. Both are 2026 Google features; whether a personal site is eligible is unverified. | portfolio | S |
| 15 | **Crawl visibility.** The gateway's access log drops the path and user agent for site requests, so you can't see when Googlebot, Bingbot or AI crawlers fetch a page. Log path (no query), status and a bot label (no IPs), plus a saved Log Analytics query. | Blog Writer gateway | S |
| 16 | **Article markup.** 105 checklist checkboxes have no label (15 articles; the only failure in Lighthouse's agent-readability check). 78% of citation markers render as "[2:1]", which matches nothing in the list. 46 tables have no caption. Fix in the Blog Writer parser, or transform at render time in the portfolio, so no republish is needed. | Blog Writer + portfolio | M |
| 17 | **Rename map.** Blog Writer's product-rename map flags names Microsoft never renamed (Azure AD B2C, Azure AD Graph, ADAL), and forbids the "(formerly X)" aliases Microsoft itself uses. Add "keep" entries, allow one "formerly X" per article, and add the missing renames. | Blog Writer settings, lint | S |
| 18 | **Event tracker.** Generalize the Ignite module by event id, so Build 2027 reuses it. Optionally move rows to Cosmos, so a status change needs no deploy. Use the existing 900–1,500-word news-analysis format for launch week. | portfolio | M |

**Batch every image change into one republish, before Google indexes the articles.** Asset file names are content hashes, so each re-encode 404s the old image URLs. Do these together:
- re-encode (#4)
- font subsetting (#1)
- hero crops (#2)
- real alt text and captions; illustration alts currently describe abstract shapes, because the prompt says to
- AI-image metadata: Blog Writer drops the Content Credentials Microsoft signs illustrations with, and writes no IPTC Digital Source Type

Optional experiment: inlining CSS saved one round trip in the lab. Next.js says not to use it in production, and LCP is already about 1.7 s.

## Your profiles and repos (10–20 minutes, no code)

No third-party site links to jatinmadan.com yet. The only links are your own GitHub pages, and neither the Wayback Machine nor Common Crawl has captured the site. Make your own properties consistent:
- **GitHub profile.** "Company" says University of California, Irvine, while your bio and the site say Deloitte. The bio and README say "11x Microsoft Certified", while /about says 8 of the 11 have expired.
- **GitHub repos.** None of your 57 public repos sets a website or topics. Set Website on the 10 repos /work showcases (portfolio → the home page, Blog-Writer → /editorial, others → /work), add a description and topics, and add one link near the top of each README.
- **Retired posts in the public portfolio repo.** `content/blog/` still holds 5 retired v1 posts that 404 on the site. GitHub search ranks the repo for your domain. Deleting the folder is your call.
- **LinkedIn and X.** Set the website field, and on LinkedIn the Featured section.

## Don't

- Chase "Ignite" or "AI" head terms.
- Publish in batches, or change "Updated" dates without a substantive change.
- Merge the new articles. Each covers its own product.
- Add `llms.txt`, AI markup or FAQPage schema expecting a lift. Google says they don't help, and no other major engine documents using them.
- Add `nosnippet` or `max-snippet`. Snippet limits can take you out of AI answers.
- Block Googlebot or Bingbot. Opting out of training (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended, CCBot) is a separate choice that doesn't affect citations.
- Buy links, use keyword-anchor guest posts, or seed mentions or hidden prompts for AI answers. Google's spam policies cover AI answers since May 2026.

## Measure it

- Track about 30 practitioner searches (the tables above) in Search Console: impressions and position, weekly.
- Watch Bing *AI Performance* and Google's *Generative AI performance* report.
- Check citations by hand in ChatGPT search, Claude (web search on), Perplexity and Copilot once a month.
- Run `scripts/crawl-report.sh ai` weekly. `answer_fetches` (ChatGPT-User, Claude-User) means a page was opened to answer someone. `visits_from_answers` means a reader clicked through from an answer.
- Expect 6–12 months to own the practitioner searches.

## Appendix: verification

| Area | Findings | Confirmed | Corrected | Refuted |
|---|---|---|---|---|
| Technical, indexing | 13 | 10 | 3 | 0 |
| On-page, structured data | 15 | 13 | 2 | 0 |
| Performance | 12 | 10 | 2 | 0 |
| Content, E-E-A-T | 18 | 12 | 6 | 0 |
| Live search results | 13 | 7 | 6 | 0 |
| Search and AI-engine guidance | 12 | 8 | 4 | 0 |
| Off-site authority | 13 | 4 | 9 | 0 |
| Verifier additions | 5 | n/a | n/a | n/a |

**Main corrections the verifiers made:**
- The FTD source of the anecdote (now confirmed in the story bank). Their veto of expanding the story.
- The time budget: the original recommendations needed several times 3 h/week, hence the sequencing above. Off-site work starts at about 1 h/week.
- Pillars: build one first, assembled from existing articles, not three owner-written ones.
- Cannibalization: only three real overlaps; the "write gate" theme spans different products.
- Caching: the gateway or CDN, not ISR.
- Inline CSS is an experiment, not a fix.
- Ignite timing: 10–12 days after the keynote, not 8.

**Completeness review (run 30 Nov after the first one failed):** 36 findings, 29 confirmed, 7 corrected, none refuted. They are folded in above.
- **Accessibility:** strong. Five of six pages score Lighthouse Accessibility 100; every text pair is at least 5.69:1; focus is always visible. The remaining issues are in generated article markup (#16).
- **Inbound links:** zero third-party referring domains today. That's the baseline to grow from (section 5).
- **Images and video:** batch all image changes (above). An image sitemap would add nothing. Video embedded in articles wouldn't get Google's video results.
- **Product renames:** keep current slugs. 9 of 22 carry preview or recent product names, but changing them costs more than it gains; change the slug rule for new posts instead. Fix the rename map (#17).
- **Ignite tracker:** all 48 rows were checked against Microsoft's current pages (Learn, the Book of News, product blogs). One was wrong: Defender runtime protection, now noted as "Learn docs still say preview". Row 25 gains its Microsoft 365 roadmap source.
- **Other gaps:** analytics consent (week 1), crawl logging (#15), the LinkedIn loop (weeks 2–8), the event tracker (#18), a dead-end 410 page, and mixed UK/US spelling under `lang="en-US"`.

**Not changed: your decision.** Two reviewers flagged the two expired Azure Expert badges in the home hero. You chose to show them without dates; they stay.

**Not covered:** searches for your name, for privacy. Check your name in Google yourself once the site is indexed.
