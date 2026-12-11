# Agent 365 deployment guide: research package

Research cut-off 2026-12-03. Working name: *Microsoft Agent 365 Deployment Guide*. Recommended cover title: *Deploying and Governing Enterprise AI Agents with Microsoft Agent 365* (decision D1).

Not committed. Nothing here is published yet.

## Files

| File | What it is | Size |
|---|---|---|
| [correlation-map.md](correlation-map.md) | How the Microsoft features fit together around Agent 365. It covers seven planes, ten control objectives across every service, join keys, signal flow, deployment order, licensing, coverage by agent type, a 35-item gap register, key dates and 41 open questions. | ~18K words |
| [book-outline.md](book-outline.md) | The book: 12 parts, 55 chapters, appendices A–L, about 431 pages. Includes conventions, a coverage index, the lab plan, writing waves, the maintenance plan and the white paper and paper plan. | ~37K words |
| [publication-plan.md](publication-plan.md) | Site hosting design, Tech Community route, DOIs and licence, white paper, IEEE/Springer venues, timeline, risks. Decisions D1–D7 are in section 0. | ~12.5K words |
| [feature-catalog.md](feature-catalog.md) | Every catalogued feature in 13 domains (Agent 365, Entra, Defender, Sentinel, Purview, Intune/endpoint, Foundry, Copilot Studio, Microsoft 365 Copilot), with status, licence, prerequisites and sources. | ~193K words |
| [research-gaps.md](research-gaps.md) | Completeness critic findings and how each was resolved. | ~6.5K words |
| [sources.md](sources.md) | The 1,177 Microsoft Learn pages read, by domain, with Microsoft's last-updated date. | ~13K words |
| [chapters/](chapters/RELEASE-CHECKLIST.md) | Wave 0 draft pages (v0.9): the landing page, Chapters 1, 5 and 25, the 2026-12-23 runbook (26.2), the deadline register (46.2) and the status matrix (Appendix B). Every page is marked `draft: true`. Drafted and reviewed 2026-12-04; the author's review is next. Read `RELEASE-CHECKLIST.md` before publishing anything. | ~26K words of body text |

## Research corpus (outside the repo)

Location: `~/.bw-tools/agent365/guide/`.

| Folder | Contents |
|---|---|
| `cache/` | Microsoft Learn pages as Markdown |
| `tools/` | `learn_fetch.py`, `toc_discover.py`, `build_clusters.py`, `merge_catalogs.py` |
| `research/notes`, `research/catalog` | Per-cluster notes and per-domain catalogs |
| `research/verify` | Claim checks: 192 supported, 134 partly (corrected in place), 1 contradicted (fixed) |
| `research/external` | Web sweeps: announcements, community, code assets, licensing, frameworks, publishing, adjacent guides |
| `research/correlation`, `research/outline` | Lens drafts and the three competing outlines |

To refresh a page, run `learn_fetch.py --force <url>`. Re-check sources before drafting each chapter.

## Rules for writing

- No employer, client or tenant identifiers.
- Label every Preview and Frontier feature.
- Keep "lab-validated" separate from "documented by Microsoft".
- Paraphrase Microsoft Learn. Exact identifiers only (UI labels, roles, cmdlets, tables, error codes).
- Report bypass findings to MSRC before publishing them.
