# Publication plan: hosting, publishing and academic reuse of the Agent 365 deployment guide

- **Status:** plan, for the author's decisions. Not legal advice: licence, trademark, employer and copyright points summarise published terms and should be checked by the author's own counsel or employer before release.
- **Prepared:** 2026-12-03 (Microsoft Ignite 2026 ran 17-20 November 2026).
- **Basis:** the publishing sweep [75] and the adjacent-guides sweep [76], both compiled 2026-12-03, plus pages re-read for this plan on 2026-12-03 (Google Search Central, schema.org V30.1 of 2026-09-16, IndexNow, Next.js docs dated 2026-12-01, OpenAI and Anthropic crawler pages, the IFIP SEC 2027 call, the Agent 365 Frontier page). Hosting facts about the site come from the brief and from a read-only look at the site repository's `src/app` and `src/lib` folders.
- **Labels:** "search only" means the claim came from a search summary and the page itself was not opened; treat as a lead. "(unclear)" marks an open question, collected in section 9. "Community" marks third-party sources.
- **Working title used in this file:** "the guide". Section 3.4 explains why the cover title should not start with "Microsoft".

---

## 0. Decisions the author needs to make first

| # | Decision | Recommendation in this plan | Where argued |
|---|---|---|---|
| D1 | Cover title | Do not lead with a Microsoft mark. Example pattern: "Deploying and Governing Enterprise AI Agents with Microsoft Agent 365: A Practitioner Guide", plus Microsoft's independence disclaimer | 3.4 |
| D2 | Licence for the guide's own text | Start with CC BY-NC-ND 4.0 for prose and figures, MIT for code; loosen to CC BY 4.0 later if wanted (a CC licence can be widened later but never withdrawn) | 3.3 |
| D3 | DOI route | Zenodo, one version DOI per release plus the concept DOI | 3.1 |
| D4 | Tech Community route | E-mail `techcommunity@microsoft.com` to pitch a guest summary to a named blog; in parallel, original discussion posts | 2 |
| D5 | First paper | Practitioner experience report to IEEE Security & Privacy (rolling). Research paper on agent observability to the TDSC special issue due 2027-09-30 | 5 |
| D6 | Employer approval | Get written approval for the guide, the white paper and each paper before public release or submission | 7.4 |
| D7 | Screenshot policy | Default to written UI paths and author-drawn diagrams; screenshots only of GA screens, uncropped, with no tenant identifiers | 3.5 |

---

## 1. Hosting on the author's site

### 1.1 What exists today and what has to be added

| Already in the site | Reuse for the guide | New work |
|---|---|---|
| Next.js 16 App Router app, standalone Node server on Azure Container Apps | Static generation of chapter pages at build time with `generateStaticParams` | A `/guides/agent-365/` route group |
| Blog posts rendered from Cosmos DB documents sent by the separate writing app | Nothing: the guide should not go through Cosmos DB. Markdown in the site repo keeps the guide versioned in git and reviewable as diffs | A content folder (for example `content/guides/agent-365/`) with one Markdown file per chapter |
| `rehype-parse`, `rehype-sanitize`, `rehype-stringify` (site `package.json`) and a sanitiser profile (`src/lib/sanitize.ts`, `sanitizer-profile.json`), plus `slugifyHeading` | Run guide HTML through the same sanitiser schema; reuse `slugifyHeading` for stable heading anchors | Markdown-to-HTML step: the site has no remark packages today, so add a Markdown parser with GFM tables (for example `remark-parse`, `remark-gfm`, `remark-rehype`) ahead of the existing rehype chain |
| JSON-LD helpers in `src/lib/structuredData.ts`: `getArticleSchema`, `getBreadcrumbSchema`, `getCollectionPageSchema`, `getCreativeWorkSchema`, `serializeJsonLd`, `personId` | Breadcrumbs, author identity (`personId`), safe serialisation | A `Book` node for the landing page and `TechArticle` nodes for chapters (1.6) |
| `src/lib/seo.ts` `pageMetadata` | Titles, descriptions, Open Graph | Canonical per chapter through `alternates.canonical` with `metadataBase` [18] |
| `sitemap.ts` that dates entries only when the date is true | Same rule for chapters | Guide entries (1.7) |
| `/indexnow/[key]` route and `src/lib/indexnow.ts` | Same key | A post-deploy submission of changed guide URLs (1.7) |
| RSS feeds | Same feed helpers | A guide change feed (1.9) |
| `gone.ts` (410 handling) | Retired chapter URLs | — |
| AI crawlers allowed in `robots.ts` | Keep as is (1.10) | — |

Operational note: chapter updates now need a site build and deploy, unlike blog posts. Batch chapter changes into releases (1.9) so the guide does not trigger a deploy per edit; the project memory records that site deploys also restart the shared writing app.

### 1.2 URL structure

Rules: lower case, hyphens, no trailing slash (matching `/blog/[slug]`), and chapter slugs that describe the topic rather than carry a number, so chapters can be reordered without breaking links. Chapter numbers appear only in the page and the table of contents.

| URL | Page | Indexed | Structured data |
|---|---|---|---|
| `/guides` | Index of guides (one entry at first) | Yes, once it has an entry | `CollectionPage` via `getCollectionPageSchema`, `BreadcrumbList` |
| `/guides/agent-365` | Landing page: what the guide covers, who it is for, current version, DOI, licence, download, full table of contents | Yes | `Book` with `hasPart`, `BreadcrumbList` |
| `/guides/agent-365/<chapter-slug>` | One page per chapter, for example `/guides/agent-365/deployment-sequence`, `/guides/agent-365/entra-agent-id-baseline`, `/guides/agent-365/local-agents`, `/guides/agent-365/secops-hunting` (illustrative; final slugs come from the outline, which is not written yet) | Yes | `TechArticle` with `isPartOf`, `BreadcrumbList` |
| `/guides/agent-365/status` | Feature status and licence matrix: every feature, its status, licence, source URL, source date and last verification | Yes | `TechArticle` (or `Dataset` if published as a table download, unclear) |
| `/guides/agent-365/changelog` | Dated release notes and status changes | Yes | `WebPage` |
| `/guides/agent-365/sources` | Numbered bibliography of every Microsoft page cited, with Microsoft's last-updated date | Yes | `WebPage` |
| `/guides/agent-365/cite` | How to cite: version DOI, concept DOI, APA and BibTeX, licence | Yes | `WebPage` |
| `/guides/agent-365/white-paper` | White paper landing and PDF (section 4) | Yes | `Report` or `TechArticle` (unclear which works better; both are schema.org CreativeWork types) |
| `/guides/agent-365/changes.xml` | RSS of releases and chapter changes | Not a page | — |
| `/guides/agent-365/<slug>.pdf` or a `/downloads/` path | Versioned PDF, for example `...-v1.0.pdf` | Not separately: send an HTTP `Link` canonical header pointing to the landing page, which Google accepts for non-HTML files [10] | — |

Do not publish a second HTML copy per version (for example `/v1.0/<chapter>`): that creates duplicate pages competing with the canonical chapter. Frozen versions live as PDFs with their own DOIs on Zenodo (3.1); the HTML is always the latest version.

### 1.3 Source files and build

- One Markdown file per chapter, with front matter that the build validates. Suggested fields:

| Field | Purpose |
|---|---|
| `title`, `slug`, `part`, `order` | Page title, URL, sidebar grouping and order |
| `summary` | Meta description and landing-page blurb (one or two sentences, own words) |
| `published`, `updated` | `datePublished` and `dateModified`: `updated` changes only when the content changes |
| `last_verified` | Date the chapter was last checked against Microsoft Learn and, where applicable, the lab |
| `applies_to` | Licences and roles the chapter assumes |
| `features` | List of features with `status` (GA, Preview, Frontier preview, Retired, Unclear), `evidence` (lab, documented), `source` URL, `source_date` (Microsoft's ms_date) |
| `sources` | Numbered source list for the chapter |
| `since` | Guide version in which the chapter appeared |

- Build-time checks (fail the build, not just warn):
  - every feature has a status, an evidence type, a source URL and a source date;
  - `last_verified` is present and not in the future;
  - no internal links to unknown chapters; external links checked on a schedule rather than at every build;
  - confidentiality scan (7.5): GUID patterns, `onmicrosoft.com` and other tenant domains, e-mail addresses, IP addresses, and a deny-list of names, in text, code blocks, image alt text and file names;
  - status words in prose must match the front matter (for example, a chapter cannot say "now generally available" for a feature marked Preview).
- Rendering: Markdown → HTML → the site's existing sanitiser → stable heading IDs. Set `dynamicParams = false` on the chapter route so unknown slugs return 404 rather than rendering on demand.

### 1.4 Page anatomy

| Element | Behaviour |
|---|---|
| Breadcrumbs | Home › Guides › (guide short name) › Chapter, using the existing `Breadcrumbs` component and `getBreadcrumbSchema` |
| Sidebar table of contents | Parts and chapters, current chapter highlighted; sticky on wide screens; a collapsible "Contents" disclosure on narrow screens; keyboard reachable |
| "On this page" list | The chapter's H2 and H3 headings, linked to stable anchors |
| Chapter header block | Chapter number and title; "Last verified: YYYY-MM-DD"; "Applies to" (licences, roles); status summary (counts of GA, Preview, Frontier preview features in the chapter); link to the status matrix |
| Inline status badges | Next to each feature heading or table row (1.5) |
| "Cite this chapter" | Collapsible block with the chapter URL, guide version and version DOI, in APA and BibTeX |
| Previous and next links | At the foot of every chapter, by `order`; the first chapter links back to the landing page |
| Chapter change history | Last three changes to this chapter, linking to the full changelog |
| Report an error | A link to a contact route or a public issue tracker for errata (7.2) |
| Footer notices | Licence carve-out, independence disclaimer, trademark notice, "Used with permission from Microsoft." where Microsoft screenshots appear (3.5) |

### 1.5 Status and evidence badges

Two separate badges, because "what Microsoft says" and "what the author proved" are different claims and both matter for citation.

**Status badge** (record status exactly as Microsoft states it on the cited page):

| Badge | Use when | Note |
|---|---|---|
| GA | The cited Microsoft page states general availability | Show the source page's last-updated date on hover or in the status matrix |
| Preview | Public preview per the cited page | Previews can change or be withdrawn; never present a preview procedure as stable |
| Frontier preview | Available only through the Frontier early access program | The Agent 365 Frontier page (ms_date 2026-11-30) says Frontier needs at least one Microsoft E7 licence, carries no specific SLA, should not be used for product evaluations, and that Microsoft can remove Frontier feature support at any time; it also notes that Frontier and GA experiences differ [61]. Lab results on Frontier features must say so |
| Retired / Deprecated | Microsoft has announced retirement; show the date | Example to track: the legacy Copilot Studio onboarding path for Defender real-time protection retires 2026-12-23 [68] |
| Unclear | Sources conflict or say nothing | Link to the open-question list |

**Evidence badge:**

| Badge | Meaning | Required data |
|---|---|---|
| Lab-validated | The author ran the step in a lab and observed the stated result | Date of test, licence set used, and (where relevant) build or client version; no tenant identifiers |
| Documented by Microsoft | Paraphrased from Microsoft documentation, not tested | Source URL and its last-updated date |
| Lab-validated, differs from docs | The lab result disagrees with the documentation | Short description of the difference; also logged as an open question and, where the doc set accepts feedback, reported to Microsoft |
| Negative result | The author tested and the feature did not work or was not enforced as documented | Date, conditions; these are valuable for papers (section 5) and a gap no existing guide fills [76] |

Badges carry text, not colour alone, so they are readable by screen readers and in print.

### 1.6 Structured data

Facts that shape the choice:

- Google says generative AI search features do not need special schema.org markup or files such as llms.txt; a page has to be indexed and eligible for a snippet. Structured data is still recommended for general rich results [13].
- Google's Article rich result documentation lists `Article`, `NewsArticle` and `BlogPosting` and recommends `author` (with `url` or `sameAs`), `datePublished`, `dateModified` with a time zone, `headline` and `image` [12].
- schema.org defines `TechArticle` as a subtype of `Article` for how-to and procedural content, with its own `dependencies` and `proficiencyLevel` properties, and inherits `hasPart`, `isPartOf`, `version`, `license`, `citation` and `dateModified` from `CreativeWork` [14]. `Book` is a `CreativeWork` with `bookEdition`, `bookFormat`, `numberOfPages` and `isbn` [15]. `Chapter` exists (a `CreativeWork` with `pageStart`, `pageEnd`, `pagination`) [16].

Recommended graph:

| Page | Node | Key properties |
|---|---|---|
| Landing | `Book` with `@id` `<landing URL>#book` | `name`, `author` (reuse the site's `personId`), `publisher` (the same person, as the site does now), `bookFormat` `EBook`, `bookEdition` and `version` (for example `1.0`), `datePublished`, `dateModified`, `inLanguage`, `license` (URL of the chosen licence), `isAccessibleForFree`, `identifier` (a `PropertyValue` with `propertyID` `DOI` and the version DOI), `sameAs` (the Zenodo record URL), `hasPart` (an ordered list of chapter references by `@id`) |
| Chapter | `TechArticle` with `@id` `<chapter URL>#article` | `headline`, `description`, `author`, `datePublished`, `dateModified` (from `updated`, not `last_verified`), `isPartOf` → `#book`, `position` (chapter number), `proficiencyLevel` `Expert`, `dependencies` (prerequisites, short text), `about` (product names as `Thing` or `SoftwareApplication`), `citation` (the main Microsoft Learn URLs), `license` |
| Every guide page | `BreadcrumbList` | From the existing helper |

Testing: validate with Google's Rich Results Test and the schema.org validator before launch. (unclear) Whether Google treats `TechArticle` as eligible for Article rich results given that its documentation lists only three types [12]; if it matters, test both `TechArticle` and an array type that also names `Article`. Rich results are a minor goal here; correct authorship, dates and `isPartOf` matter more for citation.

Honest dates: `dateModified` and sitemap `lastmod` move only when the chapter text changes. Re-verification with no change updates "Last verified" on the page and adds a changelog line, but does not touch `dateModified`. This follows the site's existing sitemap rule of dating an entry only when the date can be vouched for.

### 1.7 Sitemap and IndexNow

- **Sitemap:** add the landing page, every chapter, the status matrix, changelog, sources, cite and white-paper pages, each with `lastModified` from front matter. Do not list the PDF (it canonicalises to the landing page) or any redirecting slug. Google treats sitemap inclusion as a weak canonical signal and warns against conflicts between the sitemap and `rel=canonical` [10].
- **IndexNow:** after each release deploy, POST only the URLs whose `updated` date changed since the previous release (compare against a release manifest committed with the content). One POST can carry up to 10,000 URLs; a 200 response confirms receipt, not indexing; participating engines share submissions with each other; the protocol asks for added, updated or deleted URLs only [17]. Include retired chapter URLs (now 410) in the submission.
- Brave does not take sitemaps or IndexNow (internal project note, not re-verified here); use its manual submit form for the landing page.

### 1.8 Canonical URLs and duplicates

- Every guide page sets a self-referencing absolute canonical through `alternates.canonical` with `metadataBase` in the root layout [18]. Google recommends a self-referencing canonical, absolute URLs, a canonical in the HTML head rather than changed by script, and internal links that point at the canonical URL [10].
- Renamed chapter slugs get a permanent redirect to the new slug (redirects are the strongest canonical signal [10]); removed chapters return 410 through the existing `gone.ts` pattern.
- A print or single-page view, if built, carries a canonical to the landing page or is not linked for crawling.
- Off-site copies: Tech Community pages carry their own self-canonical and authors cannot set noindex or an external canonical [75]. Google's guidance since May 2023 prefers noindex on syndicated copies over cross-domain canonicals (community report of the change) [11]. So nothing published elsewhere should be a verbatim copy of a chapter (section 2.4).

### 1.9 Change log and versioning

| Element | Rule |
|---|---|
| Version number | `MAJOR.MINOR.PATCH`. 0.x while chapters are incomplete; 1.0 at first full release; MINOR for new chapters or any status change; PATCH for corrections that do not change a procedure's outcome; MAJOR for restructuring or a Microsoft change that invalidates a whole part |
| Release cadence | Monthly, timed after Microsoft's monthly "What's new" posts for Agent 365 and Entra Agent ID; out-of-band releases for retirements and security-relevant corrections |
| Release artefacts | Git tag in the site repo, a changelog entry, a PDF, a Zenodo version DOI, an IndexNow submission, a change-feed item |
| Changelog entry format | Date, version, chapters changed, status changes (feature, old status → new status, source URL and date), corrections (with what was wrong), re-verifications with no change |
| Re-verification method | For each cited Microsoft Learn URL, re-fetch and compare Microsoft's last-updated date (ms_date) with the chapter's `last_verified`; any newer source date flags the chapter for review. The research cache already records ms_date per page, so this can be automated with the existing fetch tool |
| Stale warning | If `last_verified` is older than 90 days, show a visible "may be out of date" note on the chapter (threshold is a suggestion) |

### 1.10 How search engines and AI assistants will find and cite it

| Channel | What matters | Action |
|---|---|---|
| Google Search and AI features | Indexing and snippet eligibility; no special AI markup; unique, non-commodity, current content [13] | Server-rendered chapters, honest dates, lab results and negative results that exist nowhere else |
| Bing (and services built on Bing's index) | IndexNow submissions and sitemaps | 1.7; register the guide paths in Bing Webmaster Tools |
| ChatGPT search | Inclusion is controlled by `OAI-SearchBot`; `GPTBot` is training only and has no effect on search; `ChatGPT-User` fetches on a user's request [19] | Keep `OAI-SearchBot` and `ChatGPT-User` allowed (already the case) |
| Claude | `Claude-SearchBot` indexes for search answers; `Claude-User` fetches on a user's request; `ClaudeBot` is for training. Blocking the first two can reduce visibility [20] | Keep allowed (already the case) |
| Scholarly indexes | A DOI record with full metadata and a PDF | Zenodo record per release (3.1); `CITATION.cff` in a public companion repository [36] |

Known constraint: an internal check on 2026-12-01 found the site's existing articles were not yet returned by Claude's web search, while crawler access was fine. The limit is index presence and authority, not access. Inbound links from places with authority are therefore the main lever: the Zenodo record, a public companion repository (scripts, KQL, templates), conference talks, Tech Community posts where links are permitted (2.3), and citations from the papers.

Writing choices that help assistants quote the guide correctly: one claim per paragraph with its source; dated status tables; stable heading anchors; a short definition at the start of each concept section; explicit "as of" dates in text, not just in metadata; exact UI labels, role names and cmdlets in code formatting.

Measurement: the site's existing crawl report (`answer_fetches` for ChatGPT-User and Claude-User, and visits from AI answers) plus Search Console and Bing Webmaster Tools, reviewed monthly.

---

## 2. Microsoft Tech Community

### 2.1 Who can post where

| Space | Who can publish | Source |
|---|---|---|
| Product blogs (for example the Agent 365 Blog, board `agent-365-blog`, and the Microsoft Security Community Blog) | Run by Microsoft teams; authors are mainly Microsoft employees; a team may occasionally invite a guest such as an MVP or outside expert. There is no public guest-post submission process; staff advised e-mailing `techcommunity@microsoft.com` naming the target blog, with no promise of acceptance | [1] (2021), restated 2024 [2] |
| Agent 365 Blog specifically | RSS on 2026-12-03 showed posts from 2026-05-15 to 2026-12-02; no evidence of non-Microsoft authors. (unclear) Whether the Agent 365 team accepts guest posts at all | [7], [75] |
| Discussion spaces | Open to all members; no approval workflow; spam filter may hold posts; no third-party links | [2] |
| Link exemption | Staff described an exemption that lets **current** MVPs cross-link technical content to their own blogs when it helps solve a problem; it does not apply to former MVPs or non-MVPs | [5] (2022) |

### 2.2 Recommended path for this author

1. **Pitch, do not post a copy.** E-mail `techcommunity@microsoft.com` asking whether the Agent 365 Blog or the Microsoft Security Community Blog would take a guest article, with a one-paragraph pitch, the proposed article outline and a link to the published guide [1][2]. A Microsoft employee or MVP contact who can introduce the piece to the blog owners is the other documented route [1][8].
2. **Meanwhile, contribute in the open spaces.** Post original, self-contained discussion articles in the matching communities (Microsoft Security, Microsoft Entra, Microsoft Intune, Copilot Studio), and answer questions there and on Microsoft Q&A. Do not include links to the personal site unless the author is a current MVP or staff confirm it is allowed [3][4][5].
3. **Contribute to Microsoft Learn where repositories are public.** Entra, Azure (including API Management), Microsoft Graph, Power Platform and Microsoft 365 Copilot extensibility doc sets accept pull requests; the Agent 365 doc repository is not public, and the Defender and Intune repositories returned 404 on 2026-12-03 [75]. Learn contributions are credited on the article and count toward MVP consideration [9][74].
4. **MVP as a longer-term enabler.** MVP status cannot be self-applied: a current MVP or a full-time Microsoft employee must nominate, and contributions are judged over at least 12 months [8]. The guide, Learn pull requests, talks and Q&A answers are exactly the kind of record that is assessed. MVP status would unlock the link exemption [5].

### 2.3 What to publish there

A short series of self-contained articles, each useful without leaving Tech Community, each written fresh (not cut from a chapter), each ending with a plain-text reference to the guide by title and DOI (a DOI is not a link to the personal site; whether staff treat it as a third-party link is unclear, so ask in the e-mail).

| # | Working title (illustrative) | Content | Why it suits Tech Community |
|---|---|---|---|
| TC-1 | Sequencing an Agent 365 rollout across the admin center, Entra, Defender, Purview and Intune | The dependency order, as a checklist | The one cross-product view no Microsoft guide gives [76] |
| TC-2 | What evidence to expect when Conditional Access applies to agent identities | Sign-in and audit log fields to check, and how to test | Identity community interest; uses the Zero Trust Assessment AI pillar checks [69] |
| TC-3 | Local agents: discovery to containment | Discovery, registry, block or allow, compliance, runtime protection | Two Microsoft posts dated 2026-11-17 cover parts; no end-to-end lab exists [76] |
| TC-4 | Migration deadlines for agent security in December 2026 | The 2026-12-23 retirement of legacy Copilot Studio onboarding for Defender real-time protection [68], the 2026-07-01 licensing transition [67] | Time-sensitive and practical |
| TC-5 | Hunting agent activity in advanced hunting | Tested queries and the table renames | SecOps gap [76] |

Length: no Tech Community length or style guide was found [75]; aim for 1,200-2,000 words per article (a suggestion), and follow the owning team's limits if a guest post is agreed.

### 2.4 Cross-posting and canonical rules

| Rule | Consequence | Source |
|---|---|---|
| Tech Community pages are self-canonical and indexed; authors cannot add noindex or an external canonical | A verbatim copy can outrank the guide | [75] (page source checked 2026-12-03) |
| Google prefers noindex on syndicated copies; cross-domain canonical is no longer its recommended fix | Since the copy cannot be noindexed, publish different text, not a copy | [11] (community report) |
| Posting on a Microsoft site grants Microsoft a broad licence to copy, edit, translate, reformat and sublicense the submission | Do not post text you may later need to license exclusively (for example to a book publisher or a journal) | [6] |
| AI-generated content must be disclosed in the post | Add an AI-assistance note if AI tools helped draft | [3] (Code of Conduct updated 2026-02-04) |
| Only post content you have the right to post; attachments are public and indexed | No Microsoft screenshots outside Microsoft's permission terms (3.5); no PDFs of the guide as attachments | [3] |
| IEEE asks authors to remove preprints from third-party sites not on its list after publication, "if possible" | Keep paper text off Tech Community; posts there should summarise the practice, not the paper | [37] |

---

## 3. Citable versions, DOIs and licence

### 3.1 DOI options

| Option | Fit | Key rules | Recommendation |
|---|---|---|---|
| **Zenodo** | Best for the full guide, the white paper, and a dataset of test cases | Free DOI; one DOI per version plus a concept DOI that resolves to the latest; a DOI can be reserved before publishing so it can be printed in the PDF; a licence must be chosen for public files and metadata is CC0; files can be changed only within 30 days of publication, after which a new version is needed; content found out of scope can be removed with a tombstone left [28][29][30] | **Use.** Reserve the DOI, print it on the PDF title page, deposit at each MINOR or MAJOR release |
| **arXiv** (cs.CR) | Derived research papers only | Non-research books and textbooks are not typically accepted [31]; since 2025-10-31 the CS category declines review and position papers that have not passed peer review [32]; since 2026-01-21 new authors need an endorser, or an institutional e-mail plus a prior accepted paper in the field [33]; the licence chosen per version cannot be changed [34] | Not for the guide; possible for papers, subject to the publisher rules in 5.4 |
| **TechRxiv** (IEEE) | Possible for the white paper | Moderated, no peer review, unpublished work only, author keeps copyright, licence choices CC BY, CC BY-SA, CC BY-NC-SA or CC0 (no CC BY-NC-ND), free DOI. Its guidelines hint at a platform change [35] (search only) | Optional; (unclear) current platform and whether guide-length documents are accepted |
| **SSRN** | Weak | Social-science focus; books usually declined [75] | Skip |

Also: an ORCID iD for the author (IEEE Access requires one [47]) linked to every Zenodo record; a public companion repository with `CITATION.cff` so GitHub shows "Cite this repository" in APA and BibTeX, with a `doi` field and a `preferred-citation` pointing to the guide [36].

### 3.2 What a citation should look like

Cite the version DOI for a specific claim and the concept DOI for "the guide in general". Each chapter's "Cite this chapter" block gives: author, guide title, chapter title, version, year, URL of the chapter, version DOI, and access date. The PDF's title page carries the version, release date, version DOI, licence and disclaimers.

### 3.3 Licence recommendation

Facts: CC licences cannot be revoked once granted; they cover only rights the licensor holds, so third-party material must be marked as excluded; trademarks are not licensed; CC licences are non-exclusive, so other licences can be granted in parallel [27]. Springer proceedings preprints and accepted manuscripts must not carry a CC licence [53]; IEEE's test is whether copyright in the new paper can still be transferred [60] (search only).

| Option | Pros | Cons |
|---|---|---|
| CC BY 4.0 | Widest reuse and citation; fits Zenodo, TechRxiv, community training | Permanent; allows commercial republication of the whole guide; weakens a later commercial book deal |
| **CC BY-NC-ND 4.0 (recommended to start)** | Free sharing and quotation with credit; blocks commercial resale and modified copies; can later be widened to CC BY | Blocks translations and adaptations without permission; not on TechRxiv's licence list [35] (use CC BY-NC-SA there if TechRxiv is chosen) |
| All rights reserved | Keeps every option open | Discourages reuse; works against being cited and quoted |

Recommendation:
- Guide prose, tables and author-drawn figures: **CC BY-NC-ND 4.0** at v1.0, because a licence can be loosened later but never withdrawn [27]. Revisit at v2.0.
- Code (KQL, PowerShell, Graph requests, JSON or YAML templates): **MIT**, in the companion repository and marked in the guide.
- Licence notice on the site, PDF and Zenodo record must state that Microsoft text, screenshots, icons, logos and trademarks are not covered by the guide's licence [27].
- Papers (section 5) are new text and are licensed by the publisher's terms; they cite the guide by DOI rather than re-license it.

### 3.4 Title and trademark rules

- Microsoft's publication guidelines allow a Microsoft word mark in a title only when it relates to the covered product, when the publisher's own name is more prominent, and when a non-sponsorship disclaimer is shown; the mark must not be the first word or the most prominent element, Microsoft logos are not allowed, and a trademark footnote is required; Microsoft can revoke the guidelines [25]. General trademark guidance adds: no implied endorsement, marks not used as nouns or verbs, and a trademark notice [26].
- So the working name "Microsoft Agent 365 Deployment Guide" should not be the cover title. A compliant pattern: "Deploying and Governing Enterprise AI Agents with Microsoft Agent 365: A Practitioner Guide".
- Use Microsoft's published disclaimer wording from [25] on the landing page, PDF cover and white paper. (unclear) Whether the URL slug `agent-365` raises any trademark issue; it is descriptive use, but the guidelines do not address URLs.

### 3.5 Microsoft documentation quotes and screenshots

| Material | Rule | Source | Practice for the guide |
|---|---|---|---|
| Microsoft Learn text in general | Learn's terms limit use to personal, non-commercial purposes and forbid copying, modifying or republishing without consent, unless explicit licence terms on the documentation say otherwise | [21] (ms_date 2025-05-12) | Paraphrase; cite every page with its last-updated date; keep only exact identifiers verbatim |
| Doc sets with public repositories | `azure-docs` (including API Management AI gateway), `power-platform`, `m365copilot-docs` and `microsoft-graph-docs-contrib` license documentation under CC BY 4.0 and code under MIT; no trademark rights | [22] | Adaptation is possible with attribution, a licence link and a note of changes; still prefer own words |
| Entra docs | README says CC BY 4.0 for docs but the `LICENSE` file holds MIT text | [23] | (unclear) Treat as paraphrase-only until confirmed |
| Agent 365, Defender, Sentinel, Purview, Intune, Windows 365, Copilot Studio, Microsoft 365 admin and Copilot pages | No public repository or open licence found; Learn terms govern | [75] | Paraphrase only. Short verbatim quotations rely on national quotation or fair-use exceptions (unclear; legal review) |
| Screenshots | Allowed in documentation, tutorial books and websites only if unaltered except for resizing, not cropped, free of third-party content and identifiable people, using full product names, not disparaging, and carrying "Used with permission from Microsoft." | [24] | Capture full windows in a clean lab tenant; add the statement next to each screenshot and in the front matter |
| Screenshots of pre-release products | Not permitted for beta releases or products not commercially released | [24] | (unclear) whether a Preview or Frontier feature inside a GA product counts. Cautious default: no screenshots of Preview or Frontier screens; use written UI paths ("**Agents** > **Overview** > **Try now**") and author-drawn diagrams |
| Product icons | Only in documentation about the product, unaltered, representing their function; logos only under the trademark guidelines | [24] | Avoid icons in architecture diagrams, or use them only unaltered and for their function; never logos |
| Microsoft's own diagrams and screenshots on Learn | Not covered by the screenshot permission (which concerns product screens) | [21][24] | Redraw in own style with own content; do not trace |

Practical consequence of combining the no-cropping rule [24] with the confidentiality rule (7.5): a screenshot that shows a tenant name, domain, user or tenant ID cannot be fixed by cropping or blurring. Plan screenshots only for screens where nothing identifying appears in the full window, or describe the screen in text.

---

## 4. White paper

### 4.1 Purpose and audience

A standalone, citable distillation (anchored on Microsoft's own description of Agent 365 [62]) for CISOs, identity and platform architects and IT leaders: what Agent 365 governs, how it correlates with Entra, Defender, Purview, Intune, Sentinel and the AI gateway, in which order to deploy, what is GA versus preview as of a stated date, and what the lab showed. It is also the bridge to the papers: the place where the reference model and the control crosswalk are first stated.

### 4.2 Format and length

| Item | Recommendation | Benchmark |
|---|---|---|
| Length | 25-35 pages, about 9,000-12,000 words including tables | Microsoft's "Administering and Governing Agents" whitepaper v3.2 is 46 pages, about 11,300 words [65]; Microsoft's Agent 365 get-started guide is 17 pages, about 2,000 words [64] |
| Format | A4 and US Letter PDF from the same source as the guide (Markdown, then a typesetter such as Pandoc with LaTeX or Typst; tool choice open), plus an HTML version on the site | — |
| Front matter | Title (3.4), version, date, version DOI, licence and carve-out, independence disclaimer, trademark notice, AI-assistance statement, "as of" date for all statuses | [24][25][27] |
| Figures | Author-drawn architecture and sequence diagrams; no Preview-screen screenshots | [24] |
| References | Numbered, with each Microsoft page's last-updated date and access date | — |

### 4.3 Structure

1. Executive summary (one page): the problem, the approach, five findings, what to do first.
2. The problem: agents as a new class of identity and workload; sprawl, ownership, local and shadow agents.
3. The control model: how Agent 365 (registry, agent map, policies, tools) correlates with Entra Agent ID, Conditional Access, ID Protection, ID Governance and Global Secure Access; Defender XDR, Endpoint, Cloud Apps and Cloud; Purview; Intune and Windows 365 for Agents; Sentinel and Security Copilot; Foundry and the API Management AI gateway; Copilot Studio and Power Platform.
4. Deployment sequence: phases and dependencies, as one diagram and one table.
5. Status and licence matrix, dated, with the re-check method.
6. Validation approach and findings, including negative results and limits (for example, Agent 365 observability not supporting Advanced Data Residency, per Learn [73]).
7. Operating model: roles and a RACI across identity, endpoint, data, SecOps, platform and business sponsors.
8. Framework crosswalk: Five Eyes "Careful Adoption of Agentic AI Services" [70] (search only), the NIST NCCoE agent identity concept paper [71], and other frameworks the research identified [76].
9. Limitations and threats to validity: single lab, preview churn, licence-dependent behaviour.
10. References; appendix with the full guide's table of contents and DOI.

### 4.4 Where to publish

| Channel | Role |
|---|---|
| Site: `/guides/agent-365/white-paper` (HTML and PDF) | Canonical home |
| Zenodo (resource type report) with its own DOI, related to the guide's concept DOI | Citable version |
| TechRxiv | Optional second preprint location that IEEE explicitly accepts [37]; licence must be one TechRxiv offers [35] |
| Tech Community | A summary article (2.3), not the PDF |
| Not arXiv | Not accepted as a non-research document [31][32] |

Positioning against what exists: Microsoft's own material is split by product and mostly conceptual; the closest artefact is Microsoft's GitHub walk-through for one Copilot Studio agent [66]; Microsoft's Agent 365 guidance hub is conceptual [63]; existing whitepapers predate GA changes (v3.2 still describes Defender protections as preview arriving in May) [65], and a 2026 Apress pocket guide on Copilot and Copilot Studio governance treats Agent 365 as preview (search only) [72][76]. The white paper's distinct value is the cross-product sequence, dated status, and lab evidence.

---

## 5. Academic papers

### 5.1 Principle

Papers must be new contributions (a model, a method, an evaluation, a taxonomy), not repackaged chapters. Each cites the guide's DOI as related prior work, discloses it at submission, and marks any reused text or figures. IEEE requires disclosure of prior and related publications and marking of recycled material [39] (search only); Springer does not accept self-plagiarism or duplicate publication and expects about 30% new material for journal extensions of proceedings papers [75]. A single-vendor study risks reading as product documentation, so each paper should frame Microsoft Agent 365 as one instantiation of a general model and compare it with vendor-neutral frameworks.

### 5.2 Candidate papers

| # | Paper (working title) | Contribution | Primary venue | Alternates |
|---|---|---|---|---|
| P1 | Lessons from a lab-validated deployment of enterprise AI agent governance | Experience report: deployment sequence, what was enforced, what was not, operating model, lessons | **IEEE Security & Privacy** magazine (rolling). Wants practical, broadly readable articles and says it is not a research journal; 4,900-7,200 words including references and bios, each figure or table counts 250 words, at most 15 references, abstract at most 50 words, single-anonymous review; hybrid, OA charge US$2,995 [40][42] | **IT Professional** (features up to 4,200 words, tables and figures count 300 each, up to 20 references) [44]; **IEEE Software** (up to 4,200 words, 15 references, three actionable insights) [43]; **ICSE 2028 SEIP** (not double-anonymous; ICSE 2027 SEIP closed 2026-10-23; 2028 call not posted) [50][51] |
| P2 | Observable agents: telemetry-based detection of agent misuse across identity, endpoint and data controls | Detection method and evaluation using the lab's agent telemetry (advanced hunting tables, audit, sign-in logs), with a released test set | **IEEE TDSC special issue "Observability for Dependable and Secure Agent Systems"**, submission 2027-09-30, final notification 2028-03-31; TDSC does not take surveys or case studies; hybrid, OA charge US$2,800 [46][42] | **International Journal of Information Security** (Springer, now fully open access, APC US$3,690; licences CC BY or CC BY-NC-ND) [56]; **IEEE Access** (APC US$2,160, under 20 pages recommended, AI-generated text disclosed in acknowledgements, ORCID required) [47] |
| P3 | A control-plane model for enterprise AI agent identity and authorization, with a crosswalk to government and industry frameworks | Formal model of agent identity, delegation and tool governance; mapping to Five Eyes guidance, NIST NCCoE questions and OWASP agentic risks; evaluation of coverage gaps | **IEEE TDSC special issue "Trust, Privacy, and Security in Intelligent and Agentic Systems"**, submission 2027-01-15 (topics include agent identity, delegated access, tool least privilege, MCP security, governance) [45] | **ACM SecDev 2027** research track, deadline 2027-01-29 (now an ACM venue, co-located with FSE 2027, Shenzhen, 12-13 July 2027; in-person attendance; the 2026 edition also had a two-page practitioner track, whose 2027 dates are not posted) [48][49]; **IFIP SEC 2027** (below) |

Deadlines too close to plan for unless a draft already exists:

| Venue | Deadline | Note |
|---|---|---|
| IEEE S&P special issue "Real-World Security: Impact Beyond the Publications" | 2026-12-05 | Two days from today [41] |
| **IFIP SEC 2027** (Springer IFIP AICT), Linköping, 14-16 June 2027 | **2026-12-15 AoE**; notification 2027-02-18; camera-ready 2027-03-15 | Agentic AI security is a listed topic; at most 14 pages including references and appendices; submissions are not anonymised; in-person presentation; Springer AI guidance applies; papers must be original and not under review elsewhere; the call says nothing about preprints (re-read 2026-12-03) [52]. Only realistic for P3 if a full draft exists now |

Other options noted for later: IEEE TDSC special issue on LLM safety (due 2027-02-28, weaker fit); ACNS 2027 cycle 2 (2027-01-21, Springer LNCS, crypto-heavy; LNCS charges no publication fee by default) and its workshops [58][57]; IEEE CSR, IEEE TPS (industry track) and IEEE CNS, whose 2027 calls were not posted on 2026-12-03 [75]; *Computer* special issue "AI and Future of Work" due 2027-02-01 [77].

### 5.3 What each paper needs that the guide does not have

- Research questions and a method section (lab design, licence set, test cases, how results were observed).
- Threats to validity: one lab, preview features, licence-dependent behaviour, time-bound results.
- A data and artefact statement: test cases and queries in the companion repository with a Zenodo DOI, free of tenant identifiers.
- Related work beyond Microsoft: the vendor-neutral frameworks in [76] and academic work on agent security.
- An AI-use statement per publisher rules: IEEE Access requires disclosure in the acknowledgements [47]; IFIP SEC requires compliance with Springer's AI guidance [52].
- **An ethics and responsible-disclosure statement**, written for every paper even where the venue does not ask for one. Security venues treat it as a review criterion: the IEEE S&P 2027 call (the symposium, used here as the norm for the field; not one of the target venues) makes every submission fill in an "Ethics Considerations" field, adds the section to accepted papers outside the page limit, allows desk rejection when the committee thinks an ethics issue was left out, has a research ethics committee that can recommend rejection, expects vulnerabilities to be disclosed to vendors no later than the rebuttal deadline (or the paper must explain why not and give a disclosure plan), asks papers that touch systems the authors do not own to say whether permission was obtained and how harm was kept down, and asks that anonymised submissions leave out full CVE identifiers [88]. Springer Nature's dual-use policy lets editors seek expert review of material that could be misapplied and expects authors to take steps to limit misuse [89] (search only). Whether IEEE S&P magazine, IEEE Software, IT Professional, TDSC, IEEE Access, IJIS and IFIP SEC require a separate ethics section was not checked (unclear; check each call before submission). The statement should cover: (1) all tests ran in the author's own lab tenant with synthetic data and benign lab servers, within Microsoft's Security Testing Rules of Engagement (own tenant only, no other customers' data, no denial of service, nothing beyond an initial proof of concept) [80]; (2) the triage class of each negative result (section 8) and, for any undocumented bypass, the date reported to MSRC and its status, without case numbers or CVE IDs in anonymised versions; (3) the terms basis for publishing the results (section 9, item 14); (4) how released scripts were limited to reduce misuse (7.6); (5) that no personal data was processed.

### 5.4 Prior-publication and preprint rules

| Publisher or venue | Rule | Source | Consequence |
|---|---|---|---|
| IEEE (magazines and conferences) | Preprints may be posted before or during submission on arXiv, TechRxiv, approved not-for-profit servers, the employer's site or repository, or the author's personal website; not treated as prior publication. The preprint must show IEEE's submission notice, then the citation and DOI after acceptance | [37][38] | The guide on the personal site is fine. Zenodo is not named in IEEE's list (unclear; ask the editor and disclose) |
| IEEE | After acceptance, accepted versions may go on the personal site, employer site, institutional repository, arXiv or TechRxiv; copies on other third-party servers should be removed if possible | [37] | Keep paper text off Tech Community |
| IEEE | Considers previously posted work if the author can still transfer copyright | [60] (search only) | Employer IP ownership matters (7.4) |
| TDSC | Extensions of conference papers need about 30% new material, with the earlier version attached | [45] | Plan P2 and P3 as distinct |
| Springer journals (for example IJIS) | Preprints are not prior publication; any licence may be used for the preprint; update the preprint with the DOI after publication. Accepted manuscripts of subscription articles go on a personal site immediately but never under a CC licence | [54][55] (search only) | Fine |
| Springer books and proceedings (LNCS, IFIP AICT) | The author's preprint may be posted on a personal site or a non-commercial preprint server at any time, but **not under a Creative Commons licence**; accepted manuscript on a personal site immediately and in repositories after 12 months; never on ResearchGate-style networks | [53] | If a paper goes to IFIP SEC or an LNCS venue, post its arXiv preprint under arXiv's non-exclusive licence, not CC |
| IFIP SEC 2027 | Original, unpublished, not under review elsewhere; preprint policy not stated | [52] | Ask the chairs whether the CC-licensed guide on Zenodo affects a paper built on it |
| Apress (Springer Nature imprint) | Possible commercial home for a book version; Apress books are outside Springer Nature's book self-archiving policy | [59] (search only), [53] | A reason to start with CC BY-NC-ND rather than CC BY (3.3) |

---

## 6. Phased timeline

Dates are targets for planning; the author sets the final ones.

| Phase | Window | Outputs | Gate to the next phase |
|---|---|---|---|
| 0. Decisions and approvals | 2026-12-03 to 2026-12-12 | D1-D7 decided; employer approval request sent; ORCID iD; Zenodo account and reserved DOI for v0.9; e-mail to `techcommunity@microsoft.com`; decide yes or no on IFIP SEC (2026-12-15) | Written employer approval for the guide |
| 1. Site scaffolding | 2026-12-08 to 2026-12-19 (parallel) | `/guides/agent-365` route, Markdown pipeline, badges, sidebar, prev and next, JSON-LD, sitemap and IndexNow additions, build-time checks including the confidentiality scan | Rich Results Test and schema validator pass; confidentiality scan passes on sample content |
| 2. Early chapters (v0.9) | by 2026-12-19 | Landing page, status matrix, deployment sequence, and a dated runbook for the 2026-12-23 Defender real-time protection retirement [68], published only if it passes the Wave 0 verification gate below; TC-4 pitched or posted as a discussion article | Each chapter has sources, badges, last-verified date; Wave 0 gate passed; terms item (section 9, item 14) answered for any negative result in v0.9 |
| 3. Full guide (v1.0) | January to March 2027 | All chapters; sources and changelog pages; PDF; Zenodo v1.0 DOI; companion repository with `CITATION.cff`; TC-1 to TC-3 | Technical review by at least two reviewers; legal check of notices |
| 4. White paper | April to May 2027 | White paper HTML and PDF; Zenodo DOI; optional TechRxiv; TC summary | Employer approval for the white paper |
| 5. Practitioner paper (P1) | Draft April to June 2027; submit by end of June 2027 | IEEE S&P submission (or IT Professional) | Approval; disclosure of the guide and white paper |
| 6. Research papers | P3: only if lab results exist by mid-January 2027 (TDSC 2027-01-15, SecDev 2027-01-29); otherwise hold for a 2027 venue. P2: experiments mid-2027, submit by 2027-09-30 (TDSC observability) | Submissions with artefacts on Zenodo | Approval; preprint licence chosen per 5.4; ethics and disclosure statement per 5.3; no finding still under MSRC hold (section 8) |
| 7. Maintenance | Monthly from v1.0 | Re-verification, minor releases, new DOIs at MINOR releases, changelog, IndexNow | Stale-chapter warnings kept at zero |
| 8. Optional | Late 2027 | ICSE 2028 SEIP experience report (deadline expected around October 2027, unclear) [51]; book proposal (for example Apress) [59] | — |

**Wave 0 verification gate (Phase 2 runbook).** The 2026-12-23 runbook is the first content to go public, and it rests on Defender catalog claims that the research review found had no verification log (research-gaps, section 4.2; a log now exists, see item 3). It may be published only when all of these hold; if they do not by 2026-12-19, publish a short dated notice that points to Microsoft's page instead of a runbook.

1. **Re-read the sources on the publishing day.** Fetch [68] and [67] again and confirm each runbook statement against the page text, not the catalog. On the copy fetched 2026-12-03, [68] states: action is required by 2026-12-23; blocking settings from the existing Copilot Studio onboarding do not migrate; disable the onboarding at **Settings > Security for AI > Get started > Copilot Studio**, then re-create and enable Block rules before that date; automatic tenant-level onboarding of supported Copilot Studio agents starts rolling out in public preview on 2026-11-22 for tenants with Security for AI agents enabled; after retirement, agents without an enabled Block rule run in audit mode (alerts, no blocking) [68]. The page's ms_date (2026-07-01) is older than the dates in its body, so the runbook must cite the fetch date as well as the ms_date.
2. **Name the conflict.** The Defender catalog records that the transition page [67] describes Copilot Studio real-time protection through Defender for Cloud Apps as unchanged, while [68] says it retires; the runbook follows [68] and says so in a visible note. It also keeps two changes apart: the 2026-07-01 change, when existing Agent 365 real-time protection rules set to Block stopped enforcing and had to be redefined under **Settings > Security for AI > Policies & rules > Real-time protection**, applies only to Agent 365 real-time protection and not to Copilot Studio protection through Defender for Cloud Apps [67]; the 2026-12-23 retirement concerns the legacy Copilot Studio onboarding [68].
3. **Verification log entries exist.** Every claim the runbook uses has a row in the Defender catalog's verification log (first added to `defender.part2.md` on 2026-12-03 for fix list task 1 in research-gaps, section 9; since the 2026-12-03 merge it lives in `~/.bw-tools/agent365/guide/research/catalog/defender.md`, "Verification log") with the page, ms_date and fetch date, or is a critical claim judged supported in that catalog's second verification pass of 2026-12-03 (supported claims sit under "Critical claims", not as log rows). The retirement claim is there as "Supported" (old ID DEF2-C5, merged ID defender-C9), and the 2026-07-01 Block-rule change is critical claim defender-C4, judged supported; any Block-rule claim the runbook adds that the log does not cover must be verified and logged first.
4. **Badges are honest.** Every step not run in the lab carries the "Documented by Microsoft" evidence badge (1.5) and the page says in its first lines that the runbook has not been lab-tested. Automatic onboarding carries the Preview status badge.
5. **No screenshots of preview screens** (3.5) and no tenant identifiers (7.5).
6. **Follow-up is scheduled.** On or after 2026-12-24, re-fetch [68], move the legacy path to the Retired badge, and log the change in the changelog (1.9), including anything Microsoft changed about the date.

---

## 7. Risks and mitigations

### 7.1 Preview churn

| Risk | Evidence | Mitigation |
|---|---|---|
| Features change status, move or retire between releases | Frontier features carry no specific SLA, may be withdrawn at any time, and differ from the GA experience [61]; the Defender agent-protection capabilities moved to Agent 365 licensing on 2026-07-01 [67]; the legacy Copilot Studio onboarding retires 2026-12-23 [68]; existing Microsoft material already lags (whitepaper v3.2 still calls Defender protections a May preview; some resource-hub links redirect) [65][76] | Status badge per feature with source date; monthly ms_date-based re-verification (1.9); stale warnings; status changes always logged; dated "as of" wording in every paper |
| Lab results on Frontier features not reproducible elsewhere | Frontier needs at least one E7 licence and Microsoft advises against using it for evaluations [61] | Label Frontier results as such; never generalise them in papers without saying so |

### 7.2 Accuracy

| Risk | Mitigation |
|---|---|
| A procedure is wrong or incomplete | Evidence badge (lab versus documented); two technical reviewers before v1.0; an errata route on every page; corrections logged in the changelog with what was wrong |
| Overclaiming coverage or enforcement | Negative-result badges; "not tested" stated explicitly; status words checked against front matter at build time |
| Source drift after publication | Version DOIs freeze what was said when; the HTML always shows the latest with its verification date |
| AI-assisted drafting introduces errors | Every fact traceable to a dated source; reviewers check sources, not just prose; AI assistance disclosed where venues require it [3][47][52] |

### 7.3 Intellectual property and Microsoft content

| Risk | Mitigation |
|---|---|
| Copying Learn text beyond what its terms allow [21] | Own words throughout; exact strings only for identifiers; a pre-release similarity check of each chapter against its cited pages |
| Screenshot terms broken (cropping, preview screens, missing statement) [24] | Policy in 3.5; screenshot register listing file, screen, GA status, capture date, and confirmation of no identifiers |
| Trademark misuse in title, logo or implied endorsement [25][26] | Compliant title, disclaimer, trademark footnote, no logos |
| Licence choice blocks later options | Start with CC BY-NC-ND (can widen later) [27]; keep paper text separate from the guide |
| Tech Community submission licence to Microsoft [6] | Post only summaries written for Tech Community |

### 7.4 Employer approval for external publications

- Check the employment agreement and policies for: ownership of work done on personal time about technology the employer uses or sells; approval needed for outside publications, talks and affiliations on papers; conflict-of-interest rules; and use of employer-paid licences, lab tenants or equipment (Frontier access alone needs an E7 licence [61], so the lab's licensing source matters).
- IEEE copyright transfer and Springer licence-to-publish forms assume the author holds the rights [60]; if the employer owns the work, the employer may need to sign or the affiliation line may change.
- Get written approval before v1.0, before the white paper, and before each paper submission; keep the approvals with the release records. Do not name the employer in the guide unless the approval says to.

### 7.5 Confidentiality

| Rule | Mechanism |
|---|---|
| No client or employer names, internal project names, or details that identify them | Deny-list scan at build time; reviewer checklist |
| No tenant identifiers: tenant IDs, `onmicrosoft.com` or custom domains, object IDs, user principal names, IP addresses, subscription IDs | Regex scan (GUIDs, domains, e-mails, IPs) across Markdown, code blocks, alt text, file names and PDF text; neutral placeholders such as `<tenant-id>`, `lab-tenant-a`, `agent-user-01` (avoid Microsoft's fictitious company names, whose reuse terms were not checked) |
| No identifying data in logs, query output or screenshots | Prefer text excerpts with placeholders; screenshots only where nothing identifying is in the full window, since cropping and blurring are not permitted [24] |
| No identifying metadata | Strip author, producer and path metadata from PDFs and images; check git history of the content folder before the repository or companion repository is made public |
| No production evidence | Lab-only evidence; never data from a client or employer environment |

### 7.6 Other risks

| Risk | Mitigation |
|---|---|
| A Tech Community copy outranks the guide [75][11] | Different text on Tech Community, guide referenced by title and DOI |
| Preprint licence conflicts with Springer proceedings [53] | Choose the preprint licence per venue (5.4) |
| Tight deadlines tempt rushed submissions (S&P 2026-12-05, IFIP SEC 2026-12-15) | Skip unless a complete, approved draft exists |
| Reviewer perception of vendor marketing | Neutral framing, negative results, vendor-neutral crosswalks, no affiliation implied with Microsoft |
| Deploy side effects on the shared writing app | Batch releases; deploy at quiet times |
| Publishing an undisclosed vulnerability, or results the terms restrict | Findings triage and MSRC report-and-hold before every release (section 8, step 0); terms research before v0.9 (section 9, item 14) |
| Misuse of the MIT-licensed companion repository (dual use): scripts for bypass legs (direct server calls, app-only tokens, ungoverned mail or Graph paths) could be pointed at systems the user does not own | **Dual-use review** before the repository is made public and at every tag, by the author and one technical reviewer, recorded in the release record. (1) Classify each file: configuration or read-only; detection (KQL); test harness; bypass-leg harness. (2) Bypass-leg harnesses only call the benign lab MCP servers and lab endpoints the repository itself ships, take every target from a config file filled with placeholders, and contain no credential harvesting, token theft or replay against other identities, scanning, flooding, persistence or generic exploit code. (3) They only show behaviour already classed as a documented limitation or customer-side design gap; anything in triage class C (section 8) stays out until MSRC's hold ends, and then only as high-level, non-reproducing material for the first 30 days after the fix [81]. (4) README states the intended use (testing one's own tenant), says users may only run it against tenants and resources they own or are authorised to test, in line with Microsoft's Rules of Engagement [80], and identifies the bypass-leg files; add a `SECURITY.md` with a contact route. GitHub allows dual-use security research but forbids using the platform to support unlawful attacks or as attack infrastructure, and recommends (does not require) a README disclaimer and `SECURITY.md` [90]. (5) Keep test cases in a form a reader can understand without running them, so the paper's artefact statement (5.3) does not depend on live attack code. (6) Whether the MIT licence's no-warranty text is enough for scripts that alter security settings is a counsel question (section 9, item 14) |

---

## 8. Checklist per release

0. Findings triaged (rule below); no class C finding, or any detail that would let a reader reproduce one, is in the release, the companion repository, Tech Community posts, talks or paper submissions unless MSRC's hold has ended; dual-use review of the repository done (7.6).
1. Content frozen; build checks pass (sources, badges, dates, confidentiality scan).
2. Changelog entry written; version bumped.
3. PDF built with version, date, reserved DOI, licence, disclaimers; PDF metadata stripped.
4. Zenodo version published (files can be fixed only within 30 days [30]).
5. Deploy; check canonical, JSON-LD and sitemap on the live pages.
6. IndexNow POST of changed URLs; change feed updated.
7. Companion repository tagged; `CITATION.cff` updated with version and DOI.
8. Tech Community or social posts, if any, written fresh for that channel.

**Triage rule for every negative result, "Gap recorded" result and bypass leg that succeeds.** Decide the class before the finding is written up; when in doubt, treat it as class C (Microsoft's bounty terms likewise say "If in doubt, ask us first" [81]).

| Class | Test | Examples from the outline | What to publish |
|---|---|---|---|
| A. Documented limitation | A dated Microsoft source states the behaviour or the exclusion | Tool threat protection does not support app-only callers and returns `ToolEvaluationIdentityRequired`; `initialize` and `tools/list` are not evaluated (Ch 24.6, AT-24.2, AT-24.3) | Negative result badge, the source and its ms_date; no MSRC report |
| B. Customer-side design gap | The control works as documented, but the customer's own design leaves another route open (for example an MCP server that accepts calls that do not come through the gateway, or a mail path the customer never governed) | AT-26.1 bypass leg (ungoverned direct mail API); gateway bypass by direct call (B1) when the server is the customer's own | Negative result badge, the mitigation, and documentation feedback where the docs are silent; no MSRC report |
| C. Undocumented bypass | A control that Microsoft documents as enforcing is defeated by a route its documentation does not exclude; or the finding crosses a tenant, identity or privilege boundary, exposes another user's data, or lets an attacker act with another user's privileges. Use the MSRC AI severity classification to judge AI cases: prompt injection or input perturbation that exfiltrates another user's data or acts with their privileges is rated Critical with zero clicks and Important with user interaction; extracting a system prompt is not treated as a vulnerability, and output-only content issues are handled as content, not security, issues [84] | None known today; a lab result that contradicts a dated source on enforcement is the usual trigger (evidence badge "Lab-validated, differs from docs", 1.5) | Nothing until the MSRC hold ends (below) |

**MSRC report-and-hold step (class C).**

1. **Stop at a proof of concept.** Microsoft's Rules of Engagement limit testing to the tester's own tenant, forbid denial of service, pivoting and other post-exploitation steps, and ask that a vulnerability be reported at once through the MSRC Researcher Portal, with anything beyond an initial proof of concept prohibited. If any data outside the lab is touched: stop, do not share it, delete it, and say so in the report [80].
2. **Report privately** at the MSRC portal [79], following Microsoft's Coordinated Vulnerability Disclosure policy, which asks finders to report to the vendor and to hold detailed vulnerability or exploit information until a tested fix or mitigation is available, with earlier coordinated disclosure only if attacks are already happening [78]. Record the date, the product chosen and the case number in a private findings register, never in the public repository. Bounty routes, for information: since 2025-12-11 MSRC says critical vulnerabilities with direct impact on any Microsoft online service are eligible by default [82] (search only), and Copilot Studio sits in the Dynamics 365 and Power Platform bounty [83] (search only); whether Agent 365 itself is named in any bounty scope is (unclear). Accepting a bounty may need employer approval (7.4).
3. **Hold.** Remove the finding and anything that reproduces it from the guide, the repository, Tech Community drafts, talks and preprints until MSRC confirms a fix. CVD sets no fixed timeline [78]; do not set a deadline for Microsoft, since a finder who imposes a fix deadline forfeits bounty eligibility [81]. Bounty terms (last updated 2026-11-20) also require submissions to stay confidential, naming paper reviews and conference submissions, until public disclosure under CVD [81]; so a paper that describes an unfixed class C finding needs MSRC's agreement before submission, which can conflict with venues that expect disclosure before review (5.3) [88]. Plan paper timelines around this.
4. **Release in two stages.** After MSRC says the fix is out: tell MSRC before discussing it (the bounty FAQ asks finders to contact `bounty@microsoft.com`); publish a high-level description and non-reversible demonstrations; withhold detailed proof-of-concept code and attack-enabling detail for 30 days after the fix [81]. The bounty terms say the 30-day wait is required while the FAQ calls it a recommendation [81]; follow the stricter reading.
5. **If MSRC closes the case as not a vulnerability or by design,** reclassify the finding as A only if Microsoft documents the behaviour; otherwise publish it as class B with the wording "reported to Microsoft on <date>; assessed as not a security vulnerability", and send documentation feedback.
6. **Changelog** records "disclosed to MSRC on <date>; fixed or closed on <date>" without case numbers.

---

## 9. Open questions

1. (unclear) Does the Agent 365 Blog or the Microsoft Security Community Blog accept guest posts, and would staff allow a link or DOI reference to the guide? Ask `techcommunity@microsoft.com` [1][2].
2. (unclear) Whether a Preview or Frontier feature inside the GA Agent 365 product counts as "not commercially released" for Microsoft's screenshot permission [24].
3. (unclear) Entra docs licence: README says CC BY 4.0, `LICENSE` file is MIT [23].
4. (unclear) Whether `MicrosoftDocs/defender-docs` and `MicrosoftDocs/memdocs` are private, renamed or temporarily unavailable (404 on 2026-12-03) [75].
5. (unclear) Whether IEEE treats a Zenodo deposit as an acceptable preprint location (Zenodo is not on IEEE's list) [37].
6. (unclear) IFIP SEC 2027 position on a related, CC-licensed technical report already online [52].
7. (unclear) Whether Google treats `TechArticle` as eligible for Article rich results [12].
8. (unclear) TechRxiv's current platform and whether it accepts guide-length documents [35].
9. (unclear) 2027 dates for IEEE CSR, IEEE TPS, IEEE CNS, ESORICS, ACNS workshops and the ICSE 2028 SEIP call [75].
10. (unclear) Review times for IEEE S&P, IEEE Software and IT Professional (not published on the pages read) [75].
11. (unclear) IJIS article types and length limits (submission-guidelines page could not be opened) [56].
12. (resolved 2026-12-03) The deployed site repository is `portfolio-v3` (branch `portfolio-v3`, pushed to the remote's `master`); the site's latest releases, including the alt-text and ProfilePage date fixes, were built from it. The older `portfolio` checkout is not used.
13. (unclear) Whether the URL slug `agent-365` needs any trademark consideration [25].
14. **Research item, due before v0.9 and before P4 is designed: do Microsoft's terms restrict publishing test or benchmark results for Agent 365 and its preview and Frontier features?** Outline paper P4 proposes "a benchmark of gateway and server configurations (naive versus hardened), across vendors". Read on 2026-12-03 (a reading for planning, not legal advice; the author's counsel should confirm):
    - **Product Terms, Universal License Terms For Online Services** [85] (page shows no effective date). No general clause forbidding publication of test results was found. A **Competitive Benchmarking** clause applies only to a customer that offers a competing product: by using the service it waives restrictions on competitive use and benchmark testing, must give Microsoft on request what it needs to replicate a published benchmark, and must let Microsoft benchmark and disclose results for the customer's competing products; a customer unwilling to accept this may not use the service. (unclear) Whether the entity that holds the lab's licences "offers a competing product" in the sense of this clause; this depends on whose licences the lab uses (7.4).
    - **Same page, Previews.** Previews are provided as-is, usually outside the SLA, can change or end without notice, and some carry supplemental preview terms; feedback is optional, but any feedback given is licensed to Microsoft irrevocably and perpetually [85]. Sending lab findings as feedback does not stop the author publishing them (no such clause was found), but the author should know the grant exists.
    - **Same page, Acceptable Use Policy and Technical Limitations.** The customer may not try to gain unauthorised access to or disrupt any service, may not reverse engineer an Online Service, may not try to get around limits Microsoft sets on its APIs, and must comply with and not work around technical limitations of the service; generative AI services may not be used to discover underlying model components [85]. Bypass legs must therefore be designed as tests of the customer's own configuration in the customer's own tenant, not as attempts to defeat a Microsoft service limit. Microsoft's Rules of Engagement do encourage testing in one's own tenant, including attempts to break out of AI system boundaries [80], and the bounty safe harbor waives conflicting site-policy restrictions for good-faith research that follows the bounty terms [81]. (unclear) Whether that waiver covers the Product Terms AUP for a customer who is not submitting a bounty report; ask counsel, and MSRC if in doubt.
    - **Product Terms, Universal License Terms For all Software** [86]: a **Benchmark Testing** clause requires Microsoft's prior written approval before benchmark results for a Server Product or the Microsoft Desktop Optimization Pack are disclosed to third parties. (unclear) Whether any component in P4 (for example a self-hosted API Management gateway or a Windows Server host) is licensed as a Server Product under this clause; if so, either get approval or keep that component out of the published benchmark.
    - **Supplementary terms of service for enterprise apps and agents** (ms_date 2026-03-23), linked from Agent 365 preview pages: apps and agents marked Preview or Frontier fall under the preview terms in the Product Terms and the Data Protection Addendum and are provided as-is; no publication or benchmark clause [87].
    - **Agent 365 Frontier page** [61]: tenants accept the Agent 365 Terms of Service in the admin center, and the preview disclaimers in the customer agreement apply; the FAQ says Frontier should not be used for product evaluations. That is guidance rather than a stated ban, but it is a further reason for P4 to benchmark GA or public-preview features only, and to label any Frontier result.
    - **Agent 365 Terms of Service accepted at enrolment.** (unclear) The text was not found on Learn or by web search on 2026-12-03. When the lab tenant enrols, save the full dialog text with its date (no tenant identifiers) and read it for confidentiality, publicity, feedback and benchmark clauses. Also read any terms on the Frontier program page linked from [61] and any agreement attached to the lab's licence source (trial, employer or partner benefit).
    - **Outcome to record:** for each source, "no restriction found", "restriction applies (how handled)" or "counsel review pending", plus the date read. Until this item is closed, publish negative results only with dated sources and no cross-vendor rankings.
15. (unclear) Whether IEEE S&P magazine, IEEE Software, IT Professional, IEEE TDSC, IEEE Access, IJIS and IFIP SEC 2027 require a separate ethics or responsible-disclosure section, and in what form (5.3).

---

## Sources

All accessed 2026-12-03 unless noted. [MS] Microsoft; [TC] Microsoft Tech Community; [IEEE], [SN] Springer Nature, [ACM], [IFIP] publishers or conferences; [3P] third party; "community" marks non-official commentary; "search only" means the page was not opened.

**Microsoft Tech Community and Microsoft programmes**
1. [TC] Writing a blog post (staff answer, 2021-06-07). https://techcommunity.microsoft.com/discussions/communityquestions/writing-a-blog-post/2269971
2. [TC] Assistance needed for posting a blog (staff answers, 2024-10-07 and 2024-10-09). https://techcommunity.microsoft.com/discussions/communityquestions/assistance-needed-for-posting-a-blog-on-microsoft-tech-community-portal/4263697
3. [TC] Microsoft Tech Community Code of Conduct, version 15.0, updated 2026-02-04. https://techcommunity.microsoft.com/kb/guidelines/microsoft-tech-community-code-of-conduct/1235728
4. [TC] Microsoft Tech Community guidelines, version 7.0, updated 2024-02-16. https://techcommunity.microsoft.com/kb/gettingstarted/microsoft-tech-community-guidelines/3512930
5. [TC] Rules of conduct, staff reply on the MVP link exemption (2022-03-21). https://techcommunity.microsoft.com/discussions/communityquestions/rules-of-conduct/3262123/replies/3262153
6. [MS] Microsoft Terms of Use, last updated 2022-02-07. https://www.microsoft.com/en-us/legal/terms-of-use
7. [TC] Agent 365 Blog RSS (board `agent-365-blog`). https://techcommunity.microsoft.com/t5/s/gxcuf89792/rss/board?board.id=agent-365-blog
8. [TC] So you want to become an MVP (Microsoft MVP Program Blog, 2025-09-29). https://techcommunity.microsoft.com/blog/mvp-blog/so-you-want-to-become-an-mvp-a-practical-guide-for-aspiring-tech-leaders/4457930
9. [MS] Microsoft Learn contributor guide (ms_date 2023-08-30). https://learn.microsoft.com/en-us/contribute/content/

**Search engines, web standards and site framework**
10. [3P] Google Search Central: How to specify a canonical URL (consolidate duplicate URLs). https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
11. [3P, community] Search Engine Land: Google no longer recommends canonical tags for syndicated content (2023-05-03). https://searchengineland.com/google-no-longer-recommends-canonical-tags-for-syndicated-content-406491
12. [3P] Google Search Central: Article structured data. https://developers.google.com/search/docs/appearance/structured-data/article
13. [3P] Google Search Central: AI features and your website. https://developers.google.com/search/docs/appearance/ai-features
14. [3P] schema.org: TechArticle (V30.1, 2026-09-16). https://schema.org/TechArticle
15. [3P] schema.org: Book (V30.1, 2026-09-16). https://schema.org/Book
16. [3P] schema.org: Chapter (V30.1, 2026-09-16). https://schema.org/Chapter
17. [3P] IndexNow protocol documentation. https://www.indexnow.org/documentation
18. [3P] Next.js: generateMetadata (docs last updated 2026-12-01). https://nextjs.org/docs/app/api-reference/functions/generate-metadata
19. [3P] OpenAI: Overview of OpenAI crawlers. https://developers.openai.com/api/docs/bots
20. [3P] Anthropic: Does Anthropic crawl data from the web, and how can site owners block the crawler? https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler

**Microsoft legal and documentation licences**
21. [MS] Microsoft Learn Terms of Use (ms_date 2025-05-12). https://learn.microsoft.com/en-us/legal/termsofuse
22. [MS, GitHub] Public documentation repositories with CC BY 4.0 (docs) and MIT (code): https://github.com/MicrosoftDocs/azure-docs; https://github.com/MicrosoftDocs/power-platform; https://github.com/MicrosoftDocs/m365copilot-docs; https://github.com/microsoftgraph/microsoft-graph-docs-contrib
23. [MS, GitHub] MicrosoftDocs/entra-docs (README and LICENSE). https://github.com/MicrosoftDocs/entra-docs
24. [MS] Microsoft intellectual property permissions (screenshots, icons), undated. https://www.microsoft.com/en-us/legal/intellectualproperty/permissions/default.aspx
25. [MS] Microsoft trademark use in publications, undated. https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks/usage/publications.aspx
26. [MS] Microsoft trademark and brand guidelines, undated. https://www.microsoft.com/en-us/legal/intellectualproperty/trademarks
27. [3P] Creative Commons FAQ. https://creativecommons.org/faq/

**DOIs, preprint servers, citation files**
28. [3P] Zenodo policies. https://about.zenodo.org/policies/
29. [3P] Zenodo versioning. https://zenodo.org/help/versioning
30. [3P] Zenodo: manage files. https://help.zenodo.org/docs/deposit/manage-files/
31. [3P] arXiv content types. https://info.arxiv.org/help/policies/content-types.html
32. [3P] arXiv blog: updated practice for review articles and position papers in the CS category (2025-10-31). https://blog.arxiv.org/2025/10/31/attention-authors-updated-practice-for-review-articles-and-position-papers-in-arxiv-cs-category/
33. [3P] arXiv blog: updated endorsement policy (2026-01-21). https://blog.arxiv.org/2026/01/21/attention-authors-updated-endorsement-policy/
34. [3P] arXiv licence options. https://info.arxiv.org/help/license/index.html
35. [IEEE] TechRxiv submission guidelines (search only). https://www.techrxiv.org/f/submission-guidelines
36. [3P] GitHub Docs: About CITATION files. https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files

**IEEE**
37. [IEEE] Magazines Author Center: post-publication policies. https://magazines.ieeeauthorcenter.ieee.org/get-started-with-ieee-magazines/publishing-ethics/guidelines-policies/post-publication-policies/
38. [IEEE] Conferences Author Center: post your paper. https://conferences.ieeeauthorcenter.ieee.org/get-published/post-your-paper/
39. [IEEE] Magazines: submission and peer review policies (search only). https://magazines.ieeeauthorcenter.ieee.org/get-started-with-ieee-magazines/publishing-ethics/guidelines-policies/submission-and-peer-review-policies/
40. [IEEE] IEEE Security & Privacy: call for papers and author guidelines. https://www.computer.org/digital-library/magazines/sp/cfp-ieee-security-and-privacy
41. [IEEE] IEEE Security & Privacy special issue "Real-World Security: Impact Beyond the Publications". https://www.computer.org/digital-library/magazines/sp/cfp-real-world-security-impact
42. [IEEE] IEEE Article Processing Charges list (updated 2026-06-11). https://journals.ieeeauthorcenter.ieee.org/wp-content/uploads/sites/7/IEEE-Article-Processing-Charges-List.pdf
43. [IEEE] IEEE Software: call for papers. https://www.computer.org/digital-library/magazines/so/cfp-ieee-software
44. [IEEE] IT Professional: call for papers. https://www.computer.org/digital-library/magazines/it/cfp-it-professional
45. [IEEE] TDSC special issue "Trust, Privacy, and Security in Intelligent and Agentic Systems" (as recorded in [75]; page returned 403 to a re-check on 2026-12-03). https://www.computer.org/digital-library/journals/tq/cfp-trust-privacy-security-agentic-systems
46. [IEEE] TDSC special issue "Observability for Dependable and Secure Agent Systems". https://www.computer.org/digital-library/journals/tq/cfp-observability-dependable-secure-agent
47. [IEEE] IEEE Access: article processing charges and submission guidelines. https://ieeeaccess.ieee.org/about/article-processing-charges/; https://ieeeaccess.ieee.org/authors/submission-guidelines/
48. [ACM] SecDev 2027. https://conf.researchr.org/home/secdev-2027
49. [ACM] SecDev 2026 practitioner track. https://conf.researchr.org/track/secdev-2026/secdev-2026-practitioner-papers
50. [IEEE/ACM] ICSE 2027 SEIP track. https://conf.researchr.org/track/icse-2027/icse-2027-seip
51. [IEEE/ACM] ICSE 2028. https://conf.researchr.org/home/icse-2028

**Springer Nature and IFIP**
52. [IFIP] IFIP SEC 2027 call for papers (re-read 2026-12-03). https://ifipsec.org/cfp.html
53. [SN] Springer Nature book and proceedings policies (preprints, accepted manuscripts). https://www.springernature.com/gp/open-science/policies/book-policies
54. [SN] Springer preprint sharing policy (search only). https://www.springer.com/gp/editorial-policies/preprint-sharing
55. [SN] Springer Nature self-archiving (search only). https://support.springernature.com/en/support/solutions/articles/6000257341-self-archiving
56. [SN] International Journal of Information Security: how to publish. https://link.springer.com/journal/10207/how-to-publish-with-us
57. [SN] LNCS information for authors and editors. https://link.springer.com/series/558/information-for-authors-and-editors
58. [conference] ACNS 2027. https://acns2027.isg.rhul.ac.uk/
59. [SN] Apress: submit a book idea (search only). https://link.springer.com/brands/apress/submit-book-idea
60. [IEEE] IEEE intellectual property FAQ for authors (PDF, undated; search only). https://www.ieee.org/content/dam/ieee-org/ieee/web/org/pubs/author_faq.pdf

**Agent 365 and adjacent guidance**
61. [MS] Preview Microsoft Agent 365 features through the Frontier program (ms_date 2026-11-30). https://learn.microsoft.com/en-us/microsoft-agent-365/frontier
62. [MS] Overview of Microsoft Agent 365 (ms_date 2026-11-11). https://learn.microsoft.com/en-us/microsoft-agent-365/overview
63. [MS] Agent 365 guidance index (ms_date 2026-10-08). https://learn.microsoft.com/en-us/microsoft-agent-365/guidance/
64. [MS] Get started with Microsoft Agent 365 in Microsoft 365 admin center (PDF created 2026-04-30). https://adoption.microsoft.com/files/agents/MicrosoftAgent365GetStartedGuideMAC.pdf
65. [MS] Administering and Governing Agents whitepaper v3.2 (PDF created 2026-04-23) and its announcement (2026-05-11). https://adoption.microsoft.com/files/copilot-studio/Agent-governance-whitepaper.pdf; https://techcommunity.microsoft.com/blog/copilot-studio-blog/new-updates-administering-and-governing-agents-whitepaper-v3-2/4517044
66. [MS, GitHub] Microsoft Agent 365 Guide for Agent Security (created 2026-09-21, last push 2026-11-15, MIT). https://github.com/microsoft/agent-365-guide
67. [MS] Transition agent security to Agent 365 (ms_date 2026-06-02). https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365
68. [MS] Real-time protection for AI agents (ms_date 2026-07-01). https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection
69. [MS] Zero Trust Assessment AI pillar (ms_date 2026-06-04). https://learn.microsoft.com/en-us/security/zero-trust/assessment/ai-pillar
70. [Government] CISA, NSA and partners: Careful Adoption of Agentic AI Services (dated 2026-04-30; search only, PDF blocked automated fetch). https://media.defense.gov/2026/Apr/30/2003922823/-1/-1/0/CAREFUL%20ADOPTION%20OF%20AGENTIC%20AI%20SERVICES_FINAL.PDF
71. [Government] NIST NCCoE: Accelerating the Adoption of Software and AI Agent Identity and Authorization, concept paper (February 2026). https://www.nccoe.nist.gov/sites/default/files/2026-02/accelerating-the-adoption-of-software-and-ai-agent-identity-and-authorization-concept-paper.pdf
72. [SN] Apress: Governance in Microsoft 365 Copilot & Copilot Studio (2026; search only). https://link.springer.com/book/10.1007/979-8-8688-2344-2
73. [MS] Agent 365 data residency, protection and compliance (ms_date 2026-10-20). https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance
74. [MS] Microsoft Learn: how to write overview, which doc sets accept edits (ms_date 2024-02-01). https://learn.microsoft.com/en-us/contribute/content/how-to-write-overview

**Internal research files (this project)**
75. Publishing research, compiled 2026-12-03. `/Users/jaycrapple/.bw-tools/agent365/guide/research/external/publishing.md`
76. Adjacent guides research, compiled 2026-12-03. `/Users/jaycrapple/.bw-tools/agent365/guide/research/external/adjacent-guides.md`

**Other**
77. [IEEE] IEEE Computer Society calls for papers listing. https://www.computer.org/publications/author-resources/calls-for-papers

**Responsible disclosure, terms for publishing results, and research ethics** (all accessed 2026-12-03)
78. [MS] Microsoft Security Response Center: Coordinated Vulnerability Disclosure (undated). https://www.microsoft.com/en-us/msrc/cvd
79. [MS] MSRC Researcher Portal: report a security vulnerability. https://msrc.microsoft.com/report/vulnerability/new
80. [MS] Microsoft Security Testing Rules of Engagement (undated). https://www.microsoft.com/en-us/msrc/pentest-rules-of-engagement
81. [MS] Microsoft Bounty Terms and Conditions, including Safe Harbor, disclosure rules and FAQ (Terms last updated 2026-11-20). https://www.microsoft.com/en-us/msrc/bounty-guidelines
82. [MS] MSRC blog: Evolving our approach to coordinated security research: In scope by default (2025-12-11; search only). https://www.microsoft.com/en-us/msrc/blog/2025/12/in-scope-by-default
83. [MS] Microsoft Dynamics 365 and Power Platform Bounty Program, covering Copilot Studio (search only). https://www.microsoft.com/en-us/msrc/bounty-dynamics
84. [MS] MSRC: Microsoft Vulnerability Severity Classification for AI Systems (undated). https://www.microsoft.com/en-us/msrc/aibugbar
85. [MS] Microsoft Product Terms: Universal License Terms, For Online Services (Competitive Benchmarking, Previews, Acceptable Use Policy, Technical Limitations; no effective date shown). https://www.microsoft.com/licensing/terms/product/ForOnlineServices/all
86. [MS] Microsoft Product Terms: Universal License Terms, For all Software (Benchmark Testing). https://www.microsoft.com/licensing/terms/product/ForallSoftware/all
87. [MS] Supplementary terms of service for enterprise apps and agents (ms_date 2026-03-23). https://learn.microsoft.com/en-us/legal/microsoft-365/supplemental-terms
88. [IEEE] IEEE Symposium on Security and Privacy 2027: call for papers, "Research Ethics Considerations". https://sp2027.ieee-security.org/cfpapers.html
89. [SN] Springer Nature editorial policies: dual use research of concern (search only). https://www.springernature.com/gp/policies/editorial-policies
90. [3P] GitHub Acceptable Use Policies: Active malware or exploits (undated). https://docs.github.com/en/site-policy/acceptable-use-policies/github-active-malware-or-exploits
