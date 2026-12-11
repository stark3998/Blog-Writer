# Release checklist, Waves 0 and 1 (v0.9)

This file is not a page. Every page in this folder has `draft: true`. None of them is
published until each item below is done. Target release: 2026-12-19.

## Scope: sixteen pages

**Wave 0, seven pages.** `00-landing.md`, `01-what-agent-365-is.md`,
`05-acceptance-test-method.md`, `25-two-door-mcp-test.md`,
`26-2-copilot-studio-protection-retirement.md`, `46-2-deadline-register.md`,
`appendix-b-status.md`. Drafted 2026-12-03, reviewed 2026-12-04, re-verified against sources
re-fetched 2026-12-10.

**Wave 1, nine pages.** `10-admin-roles-privileged-access.md`,
`11-evidence-logging-audit-retention.md`, `12-tenant-enablement-billing.md`,
`13-device-network-azure-foundations.md`, `18-entra-agent-id-design.md`,
`19-permissions-consent-access-packages.md`, `21-conditional-access-kill-switches.md`,
`24-tool-gateways.md`, `appendix-m-integration.md`. Drafted 2026-12-10 against sources read
that day, then put through the cross-page gate recorded in item 9.

**Wave 1 release depends on the same author and employer approvals as Wave 0.** Items 1 to 6
below are not per-wave: until each is done, no page of either wave is published. Item 6 in
particular covers all sixteen "How this chapter was made" statements, not seven.

## Before any page goes public

| # | Item | Owner | Status |
|---|---|---|---|
| 1 | Written employer approval for the guide (decision D6, publication plan 7.4) | Author | Open |
| 2 | Cover title decided (D1). The landing page uses the recommended working title | Author | Open |
| 3 | License decided (D2). The landing page shows the proposed CC BY-NC-ND 4.0 (text) and MIT (code) as pending | Author | Open |
| 4 | Zenodo DOI reserved for v0.9 (D3). Until then, pages cite by URL | Author | Open |
| 5 | Error-report route chosen (an alias or a public issue tracker). The landing page has a placeholder | Author | Open |
| 6 | Author has read every page and confirmed the "How this chapter was made" statement is true. Sixteen pages, not seven | Author | Open |
| 7 | Site section built in `portfolio-v3` (publication plan 1 and phase 1). It needs: the `/guides/agent-365` route, a Markdown pipeline (remark-parse, remark-gfm with footnotes, remark-rehype) feeding the existing sanitizer, front matter validation, status and evidence badges, sidebar and previous/next links, Mermaid rendering, JSON-LD (`Book`, `TechArticle`, `BreadcrumbList`), sitemap and IndexNow entries, the confidentiality scan, and drafts excluded from the build | Site work | Not started |
| 8 | Rich Results Test and the schema validator pass on the landing page and one chapter | Site work | Not started |
| 9 | Both checkers pass on every page (commands below) | Editor | Passing on 2026-12-10 over all sixteen pages: 0 errors, and `not_found=0` on all eighteen ledgers (4,349 rows). Nine word-count warnings left standing, with reasons in the changelog. See the cross-page gate below. Re-run on release day |

## Wave 0 gate for the 2026-12-23 runbook (publication plan, section 6)

Do these on the publishing day. If they are not all done by 2026-12-19, publish the fallback
notice below instead of the runbook.

| # | Item | Owner | Status |
|---|---|---|---|
| 1 | Re-fetch both sources with `learn_fetch.py --force` and confirm every runbook statement against the page text, not the catalog. Record the fetch date. URLs: `https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection` and `https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365` | Editor | Open (do on publishing day) |
| 2 | The note that names the conflict between those two pages is present | Editor | Open |
| 3 | Every runbook claim has a row in the Defender catalog's verification log (claims defender-C4 and defender-C9, plus any rows added during drafting) | Editor | Open: four claim groups in the 26.2 fact sheet (section 15: block-rule wizard, rule management, detection types and intervention points, the training module's description of the old setup) are checked in the page's ledger but have no rows in `research/catalog/defender.md` yet |
| 4 | Badges are honest. The first lines say the runbook has not been lab-tested, and automatic onboarding is labeled Preview | Editor | Open |
| 5 | No screenshots and no tenant identifiers | Editor | Open |
| 6 | A follow-up is scheduled for 2026-12-24 or later. It re-fetches the real-time protection page, moves the legacy path to Retired on pages 26-2, 46-2, 01, appendix B and the landing page, and logs the change in the changelog | Author | Scheduled: task `agent365-runbook-retirement-followup`, 2026-12-24 09:00 PT |

### Fallback notice

Publish at `/guides/agent-365/copilot-studio-protection-retirement` only if the gate fails.
Re-check every sentence against the re-fetched page first.

> **Notice, dated <publishing date>.** On 2026-12-23 Microsoft retires the legacy onboarding that
> connected Copilot Studio agents to Defender real-time protection, and blocking settings made
> through it do not migrate.[^defender-rtp] Follow Microsoft's page to turn off the old onboarding
> and re-create your blocking rules before that date. This guide's runbook follows once it has been
> re-verified.
>
> [^defender-rtp]: Reuse the footnote from 26-2, with the ms_date of the re-fetched page.

## Checks

```bash
/usr/bin/python3 -I ~/.bw-tools/agent365/guide/tools/check_ledger.py \
  ~/.bw-tools/agent365/guide/wave0/ledger/*.json ~/.bw-tools/agent365/guide/wave1/ledger/*.json
```

The page check names all sixteen files (Wave 0 `common.md` section 1, Wave 1 `common.md`
section 1) instead of using a glob, so a missing page fails it: `check_chapter.py` prints
`ERROR <file>:0 file not found` for that file and goes on to the next one. A glob would also
pick up this file and the changelog, which have no front matter.

```bash
C=/Users/jaycrapple/Documents/GitHub/Blog-Writer/docs/agent365-guide/chapters
/Users/jaycrapple/Documents/GitHub/Blog-Writer/server/.venv/bin/python -I ~/.bw-tools/agent365/guide/tools/check_chapter.py \
  "$C/00-landing.md" "$C/01-what-agent-365-is.md" "$C/05-acceptance-test-method.md" \
  "$C/10-admin-roles-privileged-access.md" "$C/11-evidence-logging-audit-retention.md" \
  "$C/12-tenant-enablement-billing.md" "$C/13-device-network-azure-foundations.md" \
  "$C/18-entra-agent-id-design.md" "$C/19-permissions-consent-access-packages.md" \
  "$C/21-conditional-access-kill-switches.md" "$C/24-tool-gateways.md" \
  "$C/25-two-door-mcp-test.md" "$C/26-2-copilot-studio-protection-retirement.md" \
  "$C/46-2-deadline-register.md" "$C/appendix-b-status.md" "$C/appendix-m-integration.md"
```

## Review record (2026-12-10, Wave 1 and the cross-page gate)

The nine Wave 1 pages were drafted in parallel, one agent per page, from sources read
2026-12-10, then put through a single gate over all sixteen pages. The changelog section
"2026-12-10 — Wave 1 drafting and cross-page review" holds the detail.

1. Both checkers over all sixteen pages and all eighteen ledgers: 0 errors, `not_found=0` on
   4,349 ledger rows.
2. The source apparatus compared mechanically: 434 distinct cited URLs against 434 distinct
   source keys, one to one; no URL carrying two dates; no key carrying two titles; 459 distinct
   feature names across 561 rows, none carrying two statuses. Parallel drafting had produced 541
   keys for those 434 URLs, and 107 duplicate keys were retired onto the Wave 0 key where one
   existed. Wave 0's own apparatus still measures 237 URLs against 237 keys and was not touched.
3. The six cross-chapter constraints in Wave 1 `common.md` sections 2 and 4: no lab claim on any
   page, *Lab status: Not yet run* on every test card, a dated Evidence status note on every
   page, propagation windows printed with their citation, the least-privileged role named on
   every procedure, and every step order Microsoft does not publish labeled as the guide's.
4. Dates printed in prose: 248 inline "Learn, <date>" stamps, each matching a source the page
   carries at that last-updated date. Chapter 12, Section 46.2 and Appendix M agree on the
   2026-12-15 Power Platform deadline.
5. Procedure ownership: 39 procedure cards, each defined on exactly one page, no test card
   defined twice, and Appendix M pointing to chapters rather than repeating their procedures.

Open for the author, carried from that pass: Chapter 12's procedure cards have no Day label and
no "Verified on" line; Chapter 12 and Chapter 21 write cards as prose where the others use a
table; three features carry one status but two legitimate source dates; nine word-count warnings
stand, one of them new on Chapter 25 because the word counter reads URL paths as words.

## Review record (2026-12-04)

Every Wave 0 page went through these rounds. The logs are in
`~/.bw-tools/agent365/guide/wave0/reviews/`.

1. Four or five independent review lenses: source fidelity, adversarial refutation, technical soundness,
   editorial standards, plus coverage checks for Chapter 1 (the Agent 365 overview, Frontier and local
   agents), 26.2 (the gate) and Appendix B (products and licenses).
2. A revision that checked each finding against the cached Microsoft page before applying or rejecting it.
3. A two-part final gate: changed text, and the 25 highest-risk claims, re-checked against the sources.
4. A cross-page consistency check and fixes. On 2026-12-04, 237 cited URLs had one key and one date
   across pages, and 279 features had one status across pages.

Chapter 25 keeps the published name "two-door acceptance test". The second-API check is bypass run 3
(3a and 3b) of that test, not a third door. Run 3b records a gap that the gateway-side controls close.
Nothing has been run in a lab.

Quotes from three pages that the fetcher cached as empty stubs (the Ignite 2026 Tech Community post, the
Microsoft 365 G7 post and the Agent 365 GA post) were re-checked live with WebFetch on 2026-12-04. Re-check
them when those pages are re-verified (`reviews/stub-quotes-webfetch-2026-12-04.md`).

## After release

- Submit the new URLs through IndexNow and check that they appear in the sitemap.
- Optional for v0.9: pitch a Tech Community summary by e-mail (decision D4, publication plan 2).
- Before 2026-12-23, re-read the deadline register's next re-check dates.
- By 2027-01-02 (30 days after `last_verified` 2026-12-03; conventions 4.3), run
  `learn_fetch.py --force` on every Learn page cited in the [Frontier] and [Preview] sections of
  01, 05, 26-2 and Appendix B. Compare each ms_date with its footnote, update `last_verified`, and
  log the re-verification in the changelog (`dateModified` moves only when the text changes).
  Scheduled: task `agent365-preview-reverify`, 2027-01-02 09:00 PT.
- By 2027-01-09 (30 days after the Wave 1 `last_verified` 2026-12-10), do the same for the nine
  Wave 1 pages. They lean harder on preview surfaces than Wave 0 does: Agent ID blueprints and
  instance modes, Conditional Access for agents, Dynamic agent risk, the Tools gateway, agent
  activity sync and the Sentinel data lake. Re-run the cross-page gate afterward, not only the two
  checkers: a re-verification pass that touches several pages can reopen the one-key-one-date
  invariant, which is what happened on 2026-12-10.
- Chapter 12 carries the 2026-12-15 Power Platform managed-environments deadline and Section 46.2
  repeats it. If release slips past that date, re-read both before publishing: the deadline will
  have passed and the register's row needs its outcome, not its warning.
