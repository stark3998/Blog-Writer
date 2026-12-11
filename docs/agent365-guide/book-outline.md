# Book outline: the Microsoft Agent 365 Deployment Guide (final, v1.0 of the outline)

- **Prepared:** 2026-12-03, two weeks after Microsoft Ignite 2026 (17-20 November 2026).
- **What this is:** the final chapter plan for the guide. It merges three proposed outlines that the research team wrote on 2026-12-03: a lifecycle outline (nine deployment phases with gates), an architecture outline (reference architecture, threat model, control objectives, reference deployments by agent type) and a runbook outline (role-based runbooks with day 0, day 1 and day 2 labels). The scoring that chose the base is in section 15.
- **Base and grafts:** the lifecycle outline is the spine, because the book's first job is to get a reader to a working, proven deployment in dependency order. From the architecture outline it takes the threat model, the control-objective index, the "layer census" test, the split of tool governance from execution containment, a dedicated chapter for bypass-resistant MCP servers and a closing part of reference deployments by agent type. From the runbook outline it takes the procedure card and test card formats, the day 0/1/2 labels, the role map, the "invalid run" rule, the operating cadence, the cross-team containment drill, the maturity scale and the feature status and negative-results registers.
- **Alignment with published material:** the layer model, planes, ten control objectives, join spine, gap IDs (B1-B35) and open questions (Q1-Q26) are taken from the guide's already published chapter `docs/agent365-guide/correlation-map.md`, so the book does not introduce a second numbering. Title, licence, DOI and venue choices follow `docs/agent365-guide/publication-plan.md`.
- **Nothing here has been run against a tenant.** Every status below is as the research catalogs recorded it from dated Microsoft pages; each chapter author re-reads and re-dates the sources before drafting.

---

## 1. Title and subtitle options

The publication plan (decision D1) recommends that the cover title should not begin with a Microsoft trademark, and that the cover carries Microsoft's independence wording. "Microsoft Agent 365 Deployment Guide" stays the internal working name.

| # | Title | Subtitle | Notes |
|---|---|---|---|
| 1 (recommended) | Deploying and Governing Enterprise AI Agents with Microsoft Agent 365 | A lab-validated implementation guide across Entra, Defender, Purview, Intune, Sentinel, Foundry and Copilot Studio | Follows the D1 pattern; names the product second; "lab-validated" is earned only once the lab plan has run |
| 2 | Governing AI Agents at Enterprise Scale | A deployment guide for Microsoft Agent 365 and the services it connects | Shortest; strongest for search and citation |
| 3 | No Single Enforcement Point | Designing, deploying and proving agent governance with Microsoft Agent 365 | Echoes the book's central finding; also the white paper's working title |
| 4 | From Registry to Runtime | A practitioner's guide to Microsoft Agent 365, Entra Agent ID and the Microsoft security stack | Emphasises the control-plane-to-data-plane arc |
| 5 | Agent Governance in Practice | Microsoft Agent 365 deployment, validation and operations, edition 2026-12 | Edition date in the subtitle suits a fast-changing product |

Every edition carries the "verified on" date on the cover and title page.

---

## 2. Audience and reading paths

**Primary readers:** security architects, identity architects and platform architects who design and deploy Agent 365 together with Microsoft Entra (Agent ID, Conditional Access, ID Protection, ID Governance, Global Secure Access), Microsoft Defender (XDR, Endpoint, Cloud Apps, Cloud), Microsoft Sentinel, Security Copilot, Microsoft Purview, Microsoft Intune, Windows 365 for Agents, Microsoft Foundry, the Azure API Management AI gateway, Copilot Studio and Power Platform, the Microsoft 365 admin center, Microsoft 365 Copilot and Work IQ.

**Secondary readers:** SOC leads and detection engineers; compliance, privacy and records owners; endpoint and workplace administrators; AI centre of excellence leads and agent sponsors; FinOps; internal audit; researchers who will cite the method and results.

**Reading paths (printed as a one-page map in the front matter):**

| Path | Read | Skip or skim |
|---|---|---|
| Decision maker (CISO, CIO, programme sponsor) | Ch 1, 2, 4, 7, 9, 48; the part openers | Procedures |
| Architect (identity, security, platform) | Part I in full, then each part opener and exit check, then chapters for your plane | Reference deployments until needed |
| Deployer by phase | Parts II to XI in order; each part's phase gate and exit check | Nothing; this is the default path |
| Deployer by agent type | Part XII chapter for your agent type, which lists the procedures and tests to run in order | Chapters for agent types you do not run |
| Deployer by role (from the runbook outline) | The role map: Entra and network administrators Ch 10, 18-21, 29, 43; SOC Ch 11, 36-41; compliance and data Ch 8, 32-35; endpoint and workplace Ch 13, 16, 30-31; platform and developers Ch 15, 20, 23-28, 36; AI CoE and business Ch 9, 14, 22, 42, 44, 47 | Other roles' chapters, but read the dependency notes |
| Auditor and researcher | Ch 2-6, 48, Appendices E, G, H, J | Configuration detail |
| Core path (no Frontier enrolment) | Every chapter, skipping sections tagged [Frontier]; later phases do not depend on them | [Frontier] sections, Ch 22 |

---

## 3. Scope and non-goals

**In scope**
- Agent 365 as Microsoft documents it on 2026-12-03 (A/overview, ms_date 2026-11-11): the four pillars (management, governance, security, business value), the registry, Agent Map, Tools registry, policy templates, requests, instances, connected platforms, Local Agents and Shadow AI pages, observability, cost management and Business Analytics.
- The Microsoft services that enforce, record or extend Agent 365 decisions, listed in section 2.
- Seven agent types: Microsoft 365 Copilot agents (Agent Builder, SharePoint agents, template and Frontier agents), Copilot Studio agents, Foundry agents, custom agents on the Agent 365 SDK and CLI (including agent users), connected-platform agents (Amazon Bedrock, Google Vertex AI, Anthropic Claude Managed Agents, Databricks Genie, Salesforce Agentforce, Oracle Generative AI Agents, Snowflake Cortex), local agents on devices, and shadow AI.
- Commercial cloud in depth; GCC as documented; GCC High and DoD as open questions.
- Design, configuration, validation, operation, incident response, cost, value and assurance.

**Non-goals**
- Writing agent business logic, prompt engineering, model selection or fine-tuning.
- Re-documenting each product's full feature set: the book covers only what touches agents and links to Learn for the rest.
- Configuring the source platforms of connected agents beyond the least-privilege credentials Agent 365 needs.
- Legal advice on the EU AI Act or other regulation; the book maps controls to obligations and names the deployer's open duties.
- Benchmarking Microsoft against other vendors.
- Anything not stated by Microsoft or shown in the lab: speculation about roadmap items is confined to marked "announced, not documented" boxes.
- Screenshots of Preview or Frontier screens (publication plan D7); UI paths are written out instead.

---

## 4. Conventions

### 4.1 Status labels (as Microsoft states them)

| Label | Meaning in the book | Typical source |
|---|---|---|
| **GA** | Generally available on the dated Microsoft page | Learn page banner, service description, GA announcement |
| **Preview** | Public preview (or private preview where stated) | Learn banner "(preview)" |
| **Frontier preview** | Early-access program; at least one Microsoft 365 E7 licence and Global Administrator terms acceptance for Agent 365 Frontier; no SLA; Microsoft says to use trials, not Frontier, for product evaluation | A/frontier (ms_date 2026-11-30) |
| **Deprecated or retired** | Microsoft has announced an end date or removed it | Learn retirement notes, What's new |
| **Unclear** | Microsoft sources disagree, or say nothing; always listed in Appendix K | Status-conflict table (correlation map 9.3) |
| **No label** | The Learn page carries no GA or preview banner. Treated as unconfirmed unless another dated Microsoft source states a status | Correlation map conventions |

Rules: (1) the label sits next to the feature at first mention in every chapter, with the source's ms_date; (2) where two Microsoft sources disagree, both are given and the book follows the Learn page until it changes (correlation map 9.3 treatment); (3) "announced at Ignite 2026" is not a status; it is printed as "Announced, not on Learn as of <date>"; (4) section headings carry [Preview] or [Frontier] tags so core-path readers can skip them; (5) Core versus Premium refers to the Agent 365 service description columns (SD, ms_date 2026-11-18).

### 4.2 Evidence labels

Every factual claim about behaviour carries one of these badges, which the site renders (publication plan 1.5):

| Badge | Meaning | What must be recorded |
|---|---|---|
| **Validated in lab** | The book's lab ran the test and saw the stated result | Test ID, run date, product build versions (CLI, SDK, Defender platform and signature, GSA client), evidence location; Appendix H row |
| **Validated in lab, differs from docs** | The lab result contradicts the dated Microsoft page | Both the lab record and the Microsoft source; entry in Appendix J |
| **Documented by Microsoft** | Taken from a dated Microsoft source; not yet run in the lab | URL and ms_date |
| **Community-reported** | From a non-Microsoft source; used as a lead or to explain a lab result | URL, date, "[community]" |
| **Not lab-testable here** | Needs a licence, Frontier enrolment, historical state or a second tenant the lab does not have | Reason, linked to section 11.4 |

No chapter is published with the "lab-validated" subtitle until its acceptance tests have a lab record.

### 4.3 Verification dates

- **ms_date:** Microsoft's last-updated date of each Learn page, printed in the source list of every chapter.
- **Verified on:** the date the chapter author last re-read every source in that chapter; printed under each chapter title and in Appendix G. Target: no chapter older than 90 days; Preview and Frontier sections no older than 30 days (section 13).
- **Lab run date:** printed in each test card.
- **Edition date:** the cover date; every edition gets a Zenodo version DOI (publication plan D3).

### 4.4 Source keys used in this outline

- `A/` = `https://learn.microsoft.com/en-us/microsoft-agent-365/`; `L/` = `https://learn.microsoft.com/en-us/`; `SD` = Agent 365 service description `L/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365` (ms_date 2026-11-18).
- Catalog keys (research folder `research/catalog/`): CORE a365-core, DISC a365-discovery, TOOLS a365-tools, DEV a365-developer, IDD a365-identity-data, ENTRA entra, SECOPS secops, PV purview, EP endpoint, FDY foundry, CS copilot-studio, M365 m365-copilot, DEF1 and DEF2 the two Defender parts. `F<n>` is the catalog's feature number. On 2026-12-03 DEF1 and DEF2 were merged into one verified catalog, `research/catalog/defender.md` (features F1-F53, claims defender-C1 to C54); the DEF1/DEF2 feature numbers cited in this outline are the pre-merge numbers, so chapter authors look up the merged catalog's feature by name before citing it, and take Defender status, licensing and retention wording from its "Licensing and availability", "Telemetry, logs and APIs" and "Verification log" sections.
- Correlation keys (`research/correlation/`): C-ID, C-DISC, C-ENF, C-DATA, C-SEC, C-OPS; test IDs inside them (V, T), playbooks (R), hunts (H).
- External sweeps (`research/external/`): X-ANN announcements, X-COM community, X-CODE code assets, X-LIC licensing, X-FW frameworks, X-PUB publishing, X-ADJ adjacent guides.
- `CM` = the published correlation map (`docs/agent365-guide/correlation-map.md`), with its gap IDs B1-B35 and question IDs Q1-Q26.

### 4.5 The model the book uses everywhere

Taken unchanged from CM sections 1-2 so the book and the published chapter agree:
- **Seven planes:** control plane, system of record, identity anchor, enforcement plane, data-protection plane, signal plane, commercial and lifecycle plane.
- **Nine layers:** L0 entitlement, L1 sources and sensors, L2 system of record, L3 identity anchor, L4 policy authoring, L5 enforcement points (L5a token, L5b harness, L5c network, L5d tool gateway, L5e server and resource, L5f endpoint, L5g data), L6 signals and evidence, L7 detection and response, L8 lifecycle and value. (The three proposed outlines used an older L0-L7 enforcement numbering from the enforcement lens; chapter authors convert it.)
- **Ten control objectives (CO), one per CM section 3 matrix:** CO1 Discover, CO2 Identify, CO3 Authorize, CO4 Constrain tools, CO5 Protect data, CO6 Detect, CO7 Respond, CO8 Audit, CO9 Govern lifecycle, CO10 Measure value. Execution containment (network, endpoint, Cloud PC) is not a separate objective: its controls serve CO3 (device and network conditions on tokens) and CO4 (network and endpoint enforcement points). Each chapter header lists the COs it serves, and Appendix H can be sorted by CO.
- **Seven agent types** (section 3). Every chapter carries one **coverage strip**: a seven-column row per control with Yes / Cond / No / ? taken from CM 8.1 and updated by lab results. This replaces the per-chapter "patterns by agent type" prose of the architecture outline, which would have repeated the same text 30 times.

### 4.6 Identifier conventions

- Procedures: `P<chapter>.<n>`. Acceptance tests: `AT-<chapter>.<n>`, with the correlation test they generalise in brackets (for example [C-ENF V1]).
- Day labels from the runbook outline: **Day 0** build before agents go live; **Day 1** run and watch; **Day 2** change, respond, retire. Every procedure carries one.
- Exact identifiers (UI labels, role names, permission scopes, cmdlets, CLI commands, API paths, table and column names, error codes, SKU names) are printed in code format and checked against the cached Entra roles reference (ms_date 2026-11-03) and Graph permissions reference before print. Note for Appendix A: some scopes the outlines list, such as `Tools.ListInvoke.All`, `McpServers.*`, `SentinelPlatform.DelegatedAccess` and `CopilotStudio.AdminActions.Invoke`, are not in the Graph permissions reference; they belong to other resource applications and must be sourced from the Agent 365 CLI reference (`A/developer/reference/cli/setup`, `A/developer/reference/cli/develop-mcp`) and the respective product pages.

### 4.7 The procedure card (every procedure)

Owner role (least privilege) | Day label | Prerequisites (licence, role, earlier procedure) | Status of each feature used, with ms_date | Steps (UI path or command) | Rollback | Evidence produced and where it lands | Acceptance test that proves it | Verified on.

### 4.8 The acceptance-test house style (every test)

Generalised from the author's published acceptance test for MCP tool policy (a proposed standard: the article states that it reports no results from running the test), and from CM 9.5. A test has four legs and three records:

1. **Benign baseline.** The same action, with harmless content, succeeds on the governed route, and its success is visible in the downstream log. A broken route, an expired secret or a missing role also produces refusals, so a refusal without a passing baseline proves nothing. If the baseline fails, the run is recorded as **Invalid run**, not as a pass (runbook outline T5.1).
2. **Enforce.** Apply one control and repeat the identical action. Expect a specific refusal: a code, message or behaviour (for the MCP gateway, HTTP 403 with code `AccessBlockedByGateway` and an `x-correlation-id`, per `L/azure/api-management/agent-365`, ms_date 2026-09-24), not just "it failed". Wait the documented propagation window first (CM and correlation lenses: registry risk up to 1 hour, Foundry state up to 10 minutes, MCP approval up to 30 minutes, Work IQ MCP policy up to 24 hours, Copilot-location DLP up to 4 hours, Intune block 15 minutes to 8 hours, Frontier scoping about 3 hours).
3. **Evidence.** Show where the refusal happened: the control's own record (correlation ID, behaviour row, sign-in failure, audit record) and the absence of execution downstream (no server log line for that correlation ID).
4. **Bypass.** Repeat by the most direct route the runtime can use without the control: the server's own URL, another channel, another token type, an unmanaged device, a legacy object. The refusal must come from the right layer for the right reason. A refusal for a missing token or a wrong audience proves nothing.

Records: (a) **restore** the control and re-run the baseline, so the unblock path is proven and the lab is clean; (b) **evidence location and retention** (many agent stores keep 30 days); (c) **deployer-owned residue**: what no Microsoft layer does for you, such as argument-level checks and deny-by-default tool lists on custom servers.

Result values: Pass, Fail, Gap recorded (the bypass worked and is documented with its compensating control), Invalid run, Not run (licence or Frontier). Each test card in the book is a six-column table: benign baseline | control step | expected evidence | where to look | bypass or negative leg | restore and retention.

### 4.9 Maturity scale for every control (from the runbook outline, used in Ch 48)

M0 not configured; M1 configured; M2 report-only or audit mode with clean results; M3 enforced; M4 enforced and proven by a passing acceptance test including the bypass leg; M5 proven and on the regression schedule (Ch 46).

---

## 5. The book at a glance

About 431 printed pages: front matter 6, main text 363, appendices 62. Core path without Frontier sections: about 306 pages. (Updated 2026-12-03: Chapter 46A, resilience, recovery and decommissioning, adds 7 pages to Part X.)

| Part | Title | Phase gate and exit check | COs | Chapters | Pages |
|---|---|---|---|---|---|
| FM | Front matter | none | all | - | 6 |
| I | Foundations: architecture, threats and method | Exit: reader can draw the planes and layers, has a threat model and a lab plan | all | 1-6 | 48 |
| II | Phase 1. Assess and plan | Gate: sponsor and budget. Exit: licence plan, residency and privacy decisions, RACI, rings, Frontier decision signed | CO9, CO10 | 7-9 | 25 |
| III | Phase 2. Foundation | Exit: evidence pipeline proven; creation channels closed; billing active; devices, network and Azure landing zone ready | CO1, CO8 | 10-13 | 30 |
| IV | Phase 3. Discover | Exit: every agent class is registered or recorded as a known blind spot; counts reconcile | CO1 | 14-17 | 32 |
| V | Phase 4. Identify and authorize | Exit: governed agents have Agent IDs, sponsors and least-privilege grants; CA in report-only with clean results; kill switches proven in lab | CO2, CO3 | 18-22 | 46 |
| VI | Phase 5. Constrain tools and the agent runtime | Exit: the two-door test passes for every governed MCP server; harness rules in Block for the pilot ring; each bypass closed or recorded | CO4 | 23-28 | 50 |
| VII | Phase 6. Contain execution: network, endpoints and Cloud PCs | Exit: network and endpoint controls proven on the pilot devices; collateral impact reviewed | CO3, CO4 | 29-31 | 27 |
| VIII | Phase 7. Protect data and keep records | Exit: label, DLP and records tests pass per agent class; uncovered paths in the gap register | CO5, CO8 | 32-35 | 31 |
| IX | Phase 8. Detect and respond | Exit: joined telemetry for every agent class; detections fire on lab scenarios; containment drill completed | CO6, CO7, CO8 | 36-41 | 43 |
| X | Phase 9. Operate | Exit: lifecycle, recertification and cost runbooks run end to end; regression suite scheduled; restore drill and exit dry run recorded (Ch 46A) | CO7, CO8, CO9 | 42-46, 46A | 38 |
| XI | Phase 10. Measure value and assure | Exit: value report and control-effectiveness report delivered | CO10 | 47-48 | 15 |
| XII | Reference deployments by agent type | Exit: per-type sign-off test set passes | all | 49-54 | 22 |
| App | Appendices A-L | - | - | - | 62 |
| | **Total** | | | **55 chapters** | **about 431** |

Why this order: it follows the dependency orders of the six correlation lenses and CM section 6 (decide first, collect second, block last). Logging comes before any control (Part III) so later tests can be proven; inventory before identity; identity and report-only CA before tool enforcement; tool enforcement before data controls that depend on routing; detection after there is something to detect; lifecycle and value once production exists.

---

## 6. Detailed outline

Each chapter lists: COs served and path (Core or Frontier); purpose; reader; prerequisites; status note; sections; procedures; acceptance tests (baseline, control, expected evidence, where to look, bypass); diagrams and tables; sources. Page counts are targets.

### Front matter (6 pages)

- **FM.1 Preface, scope and independence notice** (1 p): who the book is for; products in scope; the independence and trademark wording (X-PUB section 5; publication plan 3.4); AI-assistance statement (required by IEEE and Springer guidance if text is reused, X-PUB 2.2, 3.2).
- **FM.2 How to use this book** (2 pp): the ten phases as a roadmap with gates; the reading-path table (section 2); the role map with each role's first three procedures; core path versus Frontier path.
- **FM.3 Conventions** (2 pp): status labels, evidence badges, verification dates, the procedure card, the test card and the four-legs-three-records house style; the maturity scale.
- **FM.4 How to cite and how to report errors** (1 p): Zenodo concept DOI and version DOI; change log (Appendix L); errata route.

---

### Part I. Foundations: architecture, threats and method (48 pages)

Phase gate: none. Exit check: the reader can draw the seven planes and the L5 enforcement points for their own estate, has a threat model for one agent, and has a lab plan.

#### Chapter 1. What Agent 365 is in December 2026 (8 pp)

- **COs / path:** all / Core.
- **Purpose:** define the product, its boundaries and the vocabulary of the book.
- **Reader:** everyone; decision makers read Ch 1, 2 and 4 only.
- **Prerequisites:** none.
- **Status note:** sets the tagging rule; explains Frontier (no SLA, not for product evaluation; A/frontier) versus Preview versus GA.
- **Sections:**
  - 1.1 From "control plane" to "observability platform for AI": the four pillars on A/overview (ms_date 2026-11-11) and why SD still says control plane; both are true at different layers (CM 1).
  - 1.2 Timeline: announcement at Ignite 2025 (2025-11-18), GA for the commercial segment 2026-05-01, Defender licensing cutover 2026-07-01, GCC purchase 2026-10-01, Ignite 2026 changes (X-ANN 2-3; CM 9.4).
  - 1.3 The seven agent types and their build surfaces (Copilot Studio harnesses, Foundry prompt, hosted and autopilot agents, Agent Builder, Agent 365 SDK, connected platforms, local agents) (CORE F13; FDY F81; CS F1).
  - 1.4 The services Agent 365 connects, one paragraph each, pointing to the part that deploys it.
  - 1.5 Renames and retirements a reader meets in older material (Project Perception to Microsoft Perception; MCP Server for Enterprise to MCP Server for IT Admins; Foundry Control Plane to Foundry governance; `AIAgentsInfo` to `AgentsInfo`) (X-ANN 5-6).
  - 1.6 Licensing in one paragraph: per user, at least one qualifying licence to enable, E5 described as the best prerequisite (A/overview); detail in Ch 7.
  - 1.7 What Agent 365 does not do: it does not route traffic through your gateway, it does not enforce most controls itself, it is not yet a Core Online Service, it has no Advanced Data Residency for the observability store (CM 1; X-LIC 8).
- **Procedures:** none.
- **Tests:** none.
- **Diagrams and tables:** D1.1 four pillars mapped to services; T1.1 status legend with examples; T1.2 dated timeline November 2025 to January 2027; T1.3 agent type by build surface, identity outcome and registry path; T1.4 renamed and retired items.
- **Sources:** A/overview; A/frontier; SD; CORE F1, F13, F40; M365 F20-F29; FDY F81; X-ANN; X-LIC 8; CM 1.

#### Chapter 2. The correlation model: planes, layers and enforcement points (11 pp)

- **COs / path:** all / Core.
- **Purpose:** give one model that correlates every service, which the rest of the book configures. This chapter is the book version of the published correlation map.
- **Reader:** identity, security and platform architects.
- **Prerequisites:** Ch 1.
- **Status note:** several enforcement points are Preview only (GSA MCP firewall, tool threat protection, Foundry tool-point guardrails, MDE runtime protection on Learn); the layer table marks each.
- **Sections:**
  - 2.1 Seven planes and the fact that matters most in each (CM 1).
  - 2.2 The nine layers and the enforcement points L5a-L5g (CM 2.2).
  - 2.3 Control plane versus data plane: configured is not enforced; changes are not transactional across products; token afterlife and Continuous Access Evaluation (CM 2.2; C-ID 1.2).
  - 2.4 The cross-plane writes Agent 365 performs: managed APIM policy under the Azure role `A365 MCP Gateway Policy Operator`; Intune policy from a local-agent `Block`; policy templates that push Entra, SharePoint, Purview and Defender settings at activation (L/azure/api-management/agent-365, ms_date 2026-09-24; A/admin/agent-local, ms_date 2026-09-04; A/admin/policy-template).
  - 2.5 Order of checks for one governed MCP tool call, with documented and unclear steps marked (C-ENF 1.4).
  - 2.6 The core finding: no single policy enforcement point; a block is only as wide as the point that reads it (CM design rules 1-2; A/admin/manage-byo-mcp-server, ms_date 2026-11-05).
  - 2.7 How each build surface gets registered and an identity (C-ID 1.4; CM 8.1).
  - 2.8 The master correlation matrix in summary: ten COs by service (full matrix in CM 3, reprinted as Appendix tables where needed).
  - 2.9 Mapping to Zero Trust (NIST SP 800-207 logical components) and Microsoft's Security Adoption Framework "Security for the AI era" (SECOPS F26; X-FW 12).
- **Procedures:** P2.1 (Day 0) Draw your tenant's instance of the model: which layers and enforcement points exist for each agent type you run (worksheet).
- **Tests:** AT-2.1 **Layer census** (from the architecture outline): baseline one benign call per test agent type | no control | expected: one record per layer on the path, in that layer's own store, or an explicit "not on path" | look: each store in CM 5.2 | negative leg: an uninstrumented custom agent shows no Agent 365 rows | restore: none. This becomes the baseline every later chapter compares against.
- **Diagrams and tables:** D2.1 reference architecture (CM 2.1, redrawn); D2.2 layer stack with owners and portals; D2.3 sequence diagram of one governed MCP call, documented versus unclear steps; D2.4 cross-plane writes; T2.1 layer by portal, owner role and evidence store; T2.2 enforcement point by status; T2.3 coverage strip for all seven agent types (CM 8.1).
- **Sources:** CM 1-3, 5, 8; C-ENF 1; C-ID 1, 3; C-DISC 1-3; C-DATA 1; C-SEC 1; C-OPS 1; SECOPS F26; X-FW 12, 17.

#### Chapter 3. The join spine: following one agent across every store (7 pp)

- **COs / path:** CO1, CO6, CO8 / Core.
- **Purpose:** show the identifiers that find the same agent in the admin center, Entra, Defender, Purview, Sentinel, Power Platform, Foundry and Intune, and how long each store keeps it (from the runbook outline's Chapter 2).
- **Reader:** all; SOC and compliance read closely.
- **Prerequisites:** Ch 2.
- **Status note:** `AgentsInfo` Preview; agent activity sync Preview.
- **Sections:**
  - 3.1 The identifiers: agent identity object ID equals its `appId` (CM 4); blueprint appId (`xms_par_app_azp`, `EntraBlueprintId`); `ObservabilityId`; Package API `agentIdentityId`; Power Platform `entraAgentId`; `CPCA-` device names; gateway `x-correlation-id`.
  - 3.2 Where each appears: registry, `AgentsInfo`, `CloudAppEvents`, Purview `AIInvokeAgent` and `AIExecuteTool`, Entra sign-ins (`agentSignIn`), `OTelSpans`.
  - 3.3 Known traps: no agent column in `EntraIdSpnSignInEvents`; usage report `Agent ID` is a Microsoft 365 app ID; reinstall creates a new ID; caller versus callee on `invoke_agent`; empty `ObservabilityId` for local agents; prefixes on `ObservabilityId` [community] (CM 4.3, B31; X-COM 15.5-15.7).
  - 3.4 Latency and retention per store: 30 days for the observability store and `AgentsInfo`; 7 or 30 days for Entra portal logs; 180 days for Purview Audit Standard; the ISOC 90-day benefit excludes `AgentsInfo` (CM B23).
  - 3.5 The day-0 retention decision: export, stream or accept loss. Agent 365 deletes observability data after 30 days. The only documented route out of that store is **agent activity sync to Azure Monitor [Preview]** (A/admin/sync-agent-activity-azure-monitor, ms_date 2026-11-17): a continuous copy of agent traces (OTLP/HTTP, one trace per agent run) into an Application Insights resource the customer owns, where retention follows the customer's Log Analytics settings. Free for first-party agents; third-party agents need an Agent 365 or Microsoft 365 E7 licence. Data that was never synced is gone after 30 days, so the sync must be on before the first pilot agent runs (set-up in Ch 11.7). `AgentsInfo` streaming (Ch 11.5) keeps inventory snapshots, not traces.
- **Procedures:** P3.1 (Day 0) Join-key worksheet for the lab's test agents.
- **Tests:** AT-3.1 **Cross-store join** [C-ID T16, C-SEC V0, C-OPS V18]: baseline one harmless conversation each with a Copilot Studio, a published Foundry and an SDK agent | none (observation) | expected: one GUID per agent joins the sign-in log, `CloudAppEvents` `InvokeAgent`, `AgentsInfo.EntraAgentId` and Purview `AIInvokeAgent` | look: advanced hunting, Purview Audit, Entra sign-ins | negative leg: uninstrumented custom agent gives no Agent 365 rows (CM B34) | retention: note each store's window. Re-run in Ch 36 as AT-36.3.
- **Diagrams and tables:** D3.1 join-spine diagram; T3.1 identifier by store; T3.2 retention and latency by store.
- **Sources:** CM 4; C-SEC 3; C-DISC 3; C-ID 3; C-OPS 3; X-CODE 13; A/admin/sync-agent-activity-azure-monitor (2026-11-17).

#### Chapter 4. Agent threat model and gap register (9 pp)

- **COs / path:** all / Core.
- **Purpose:** define assets, trust boundaries, adversaries and abuse cases, tie each threat to the layer and CO that answers it, and seed the gap register used in every later chapter (from the architecture outline).
- **Reader:** security architects, threat modellers, researchers.
- **Prerequisites:** Ch 2.
- **Status note:** many compensating controls are Preview; flagged in the register.
- **Sections:**
  - 4.1 Assets and boundaries: blueprints and credentials, grants, tools and MCP servers, data reach, execution environments, and telemetry that itself holds prompts (CM B24).
  - 4.2 Adversaries and entry points: direct and indirect prompt injection; malicious or changed tools after approval (CM B33); consent phishing through multitenant blueprints [community]; insider misuse; compromised developer devices; over-privileged admins.
  - 4.3 Identity attack research to model, all [community] or vendor research with dates: blueprint inheritance abuse, consent phishing, Agent ID Administrator scope issue reported as fixed 2026-04-09, shared local-agent identities (X-COM 3).
  - 4.4 Tool and data abuse cases: gateway bypass by direct call (B1); app-only callers outside tool threat protection (B3); silent HTTP 200 denials (B2); exfiltration through paths DLP does not cover (B14); weaker labels on agent output (B16).
  - 4.5 Threat catalogue mapped to OWASP Top 10 for Agentic Applications 2026 (`ASI01`-`ASI10`), MITRE ATLAS release `2026.11` and CSA MAESTRO layers (X-FW 5-9).
  - 4.6 Threat profile per agent type (which threats dominate, which layers exist).
  - 4.7 The gap register: CM B1-B35 as the starting set, each with compensating control, Preview flag and the test that demonstrates it (full register in Appendix J).
- **Procedures:** P4.1 (Day 0) Threat-modelling workshop for one agent with the book template (asset, boundary, threat, layer, control, residual gap, test ID).
- **Tests:** none (design chapter); every threat row points to the acceptance test that evidences its control.
- **Diagrams and tables:** D4.1 data-flow diagram with trust boundaries for a governed MCP call; D4.2 attack tree "reach data without passing the gateway"; T4.1 threat by ASI, ATLAS, layer and CO; T4.2 threat profile per agent type; T4.3 top 12 gaps.
- **Sources:** X-FW 5-9, 17-18; X-COM 3, 15; CM 9.1; DEF2 F10; every correlation lens section 5.

#### Chapter 5. Control objectives and the acceptance-test method (8 pp)

- **COs / path:** all / Core.
- **Purpose:** define CO1-CO10, the evidence each control must produce, and the one test method used in the book; teach it on the author's published MCP test.
- **Reader:** engineers who run tests; auditors who read the evidence.
- **Prerequisites:** Ch 2-4.
- **Status note:** none for the method.
- **Sections:**
  - 5.1 The ten control objectives (section 4.5), and the control catalogue under each: layer, owner role, portal, agent-type coverage, status, licence, evidence store, retention.
  - 5.2 Why a control-plane denial is not sign-off: the author's MCP acceptance test step by step. Baseline call succeeds through the gateway; block at the Agent 365 or AI gateway layer gives HTTP 403 `AccessBlockedByGateway` with a correlation ID and no execution in the server log; the same `tools/call` sent to the server's own URL with an ordinary token the runtime can get without the gateway must be refused by the server before it parses the request; argument-level checks and deny-by-default are the deployer's design work.
  - 5.3 The four legs and three records (section 4.8), the result values and the "invalid run" rule.
  - 5.4 Propagation windows as test parameters (C-SEC 1.3; CM 9.5).
  - 5.5 Refusal reasons that prove something and refusal reasons that prove nothing (wrong URL, missing token, wrong audience, expired secret, missing role).
  - 5.6 Synthetic test data: a lab-only sensitive information type matching `LABMARKER-` plus six digits; a test label, test sites, a test external mail domain you control (C-DATA 6).
  - 5.7 The evidence record: test ID, date, object IDs, correlation IDs, timestamps, query text, screenshots of GA screens only, build versions, result.
  - 5.8 Negative results: how a "Gap recorded" result feeds Appendix J (X-ADJ gap 10).
  - 5.9 Using the Zero Trust Assessment AI pillar as a before-and-after harness (X-ADJ 5.3).
- **Procedures:** P5.1 (Day 0) Create the lab marker SIT and test label; P5.2 Create the evidence workbook; P5.3 Build the control register for your tenant from the catalogue.
- **Tests:** AT-5.1 **Method dry run** (from the runbook outline): run the four legs against a deliberately broken route (wrong server URL) | expected: the baseline fails, so the run is recorded as Invalid run, not Pass | look: evidence workbook | purpose: proves the team will not sign off a refusal caused by a broken route.
- **Diagrams and tables:** D5.1 the two-door test (gateway door and direct door); D5.2 four-leg flow; T5.1 CO by control, layer and agent type; T5.2 evidence store by retention and reader role; T5.3 propagation windows; T5.4 test card template.
- **Sources:** author's published MCP acceptance test; L/azure/api-management/agent-365 (2026-09-24); A/admin/manage-byo-mcp-server (2026-11-05); C-ENF 6 (V1); C-ID 6.1; C-SEC 6.1; C-DATA 6; C-OPS 6; CM 9.5; X-COM 8.1 [community].

#### Chapter 6. Building the lab (5 pp)

- **COs / path:** all / Core (Frontier items marked).
- **Purpose:** specify the lab that can run every test, and say which tests need paid licences, Frontier or historical state (full lab plan in section 11 and Appendix I).
- **Reader:** whoever builds the lab, usually platform engineering with an identity admin.
- **Prerequisites:** Ch 5.
- **Sections:** 6.1 tenant and licences; 6.2 personas and PIM; 6.3 Azure resources; 6.4 devices and Cloud PCs; 6.5 test agents (one per class) and test MCP servers; 6.6 other clouds; 6.7 cost controls; 6.8 tests that cannot run and how they are marked.
- **Procedures:** P6.1 (Day 0) Provision the lab tenant; P6.2 Deploy the lab Azure landing zone with infrastructure as code; P6.3 Enrol lab devices; P6.4 Deploy the benign test MCP server with request logging, Entra token validation, an app-role check and a gateway-only caller check, plus a deliberately naive server that accepts any valid token.
- **Tests:** AT-6.1 **Lab readiness**: each persona signs in; each Azure resource answers; one benign agent run per class appears in its native log (`CloudAppEvents | take 10` returns rows).
- **Diagrams and tables:** D6.1 lab topology; T6.1 bill of materials; T6.2 test-to-licence dependency.
- **Sources:** X-LIC; TOOLS deployment order; EP; FDY; section 11 of this outline.

---

### Part II. Phase 1: Assess and plan (25 pages)

Phase gate: sponsor and budget agreed. Exit check: licence plan, residency and privacy decision record, RACI, rings and Frontier decision approved.

#### Chapter 7. Licensing and entitlement design (10 pp)

- **COs / path:** CO10 (cost), all / Core; 7.6 [Frontier].
- **Purpose:** map every capability in the book to the licence that unlocks it, its segment (commercial, GCC) and its status.
- **Reader:** licensing lead, architect, procurement.
- **Prerequisites:** Ch 1.
- **Status note:** list prices are as read on 2026-12-03; several Premium rows are Preview.
- **Sections:**
  - 7.1 Headline SKUs and list prices with dates: Agent 365 per user, Microsoft 365 E7, E5, E3, Copilot, Defender Suite, Purview Suite, Entra Suite, Entra P1 and P2 (X-LIC 1).
  - 7.2 Who must hold a licence: delegating users, owners, sponsors, managers; the FAQ conflict (X-LIC 2; CM 1 commercial plane).
  - 7.3 Core versus Premium in SD, with the GCC column (12 of 26 non-cost capabilities in GCC per SD) (X-LIC 3).
  - 7.4 Connected capabilities: CA for agents (E7, or Agent 365 plus Entra P1 or E3), agent risk (P2 during preview), Defender agent protection after 2026-07-01, Purview Premium and pay-as-you-go, Intune, MDE P2, GSA (Entra Internet Access or Suite), SharePoint Advanced Management through a Copilot licence (X-LIC 4; ENTRA F33-F34; DEF2 F11).
  - 7.5 Consumption meters: Copilot Credits, Security Compute Units (E5 and E7 inclusion of 400 SCU per 1,000 users per month, up to 10,000), Windows 365 for Agents, Resources for Agents, Azure AI Gateway (paid billing from 2027-01-01), Defender for AI Services tokens, Purview pay-as-you-go (X-LIC 5; SECOPS F16).
  - 7.6 [Frontier] requirements: at least one E7, Global Administrator terms, 25 "Microsoft 365 Frontier for AI Teammates" seats (CORE F32; IDD F5).
  - 7.7 Licence lapse stops telemetry quietly (`tenant_not_licensed`) (CM B35).
  - 7.8 Decision tree for three reference tenants: E5 plus Agent 365; E7; Business Premium plus add-ons.
  - 7.9 Conflicts the book records and does not resolve: Local Agents view on E3 versus detections on MDE P2; Business Analytics 50 versus 1 Copilot licence; connected platforms Core versus Premium (CM 9.3).
- **Procedures:** P7.1 (Day 0) Capability-to-licence register for your tenant; P7.2 Check prerequisites in `Billing` > `Licenses`; P7.3 Licence-compliance report (registry owners and sponsors versus assignments), monthly.
- **Tests:** AT-7.1 **Licence scope is contractual** [C-OPS V1]: baseline a licensed pilot owner sees `Agents` > `Overview` | control: an agent owned by an unlicensed test user | expected: it still runs; no technical block | look: registry owner export versus licence assignments | record: compliance needs a report, not a control. AT-7.2 **Licence-gated telemetry** [C-SEC G5]: with no Agent 365 or E7 licence assigned in a throwaway lab copy, direct OTel ingestion returns `tenant_not_licensed` | look: ingestion response | restore: assign and re-run AT-36.2.
- **Diagrams and tables:** T7.1 SKU table (dated); T7.2 capability by licence, status and GCC (feeds Appendix B); D7.1 decision tree.
- **Sources:** X-LIC (all); SD; A/overview; CORE F1, F32, F39; ENTRA licensing; DEF2 F11; M365 F1-F2; CM 7.

#### Chapter 8. Decisions before anyone accepts the terms (7 pp)

- **COs / path:** CO5, CO8, CO10 / Core.
- **Purpose:** capture the choices that are default-on, irreversible or hard to reverse once Agent 365 terms are accepted.
- **Reader:** privacy officer, works council liaison, CISO, data protection officer, Global Administrator.
- **Prerequisites:** Ch 7.
- **Status note:** use-case classification is Frontier preview and on by default.
- **Sections:**
  - 8.1 What starts automatically: Defender `Security for AI` collection after onboarding; cloud prompt evidence; Foundry `a365LoggingEnabled` true by default; use-case classification in Frontier tenants (CM rule 5; S0).
  - 8.2 Residency: tenant default geography; 30-day observability store; no Advanced Data Residency; Defender agent data stored in the EU (EU and UK tenants) or the US; terms gate for listed countries; data flows among "Agent 365 Integrated Services" in the Product Terms (CORE F26; X-LIC 8).
  - 8.3 Sensitive content in security telemetry: `AgentsInfo` instructions (system prompts), GSA prompt and MCP logs, MDE prompt evidence, spans with user IDs (CM B24).
  - 8.4 Lockbox and customer-managed key exclusions for some Agent 365 and Copilot Studio security data (CS F49).
  - 8.5 Regulatory scoping: EU AI Act deployer duties and dates (Articles 4 and 50 in force; Annex III high-risk duties from 2027-12-02 as amended by Regulation (EU) 2026/1744; Article 26(6) six-month log keeping against 30-day stores); NIST AI RMF and ISO/IEC 42001 as management frames (X-FW 2, 3, 11).
  - 8.6 Microsoft's phased AI-readiness model and the Security Adoption Framework scenarios (PV F47; SECOPS F26; DEF2 F34).
  - 8.7 Seed the risk register from the gap register (Ch 4).
- **Procedures:** P8.1 (Day 0) Data-handling position paper; P8.2 Opt Foundry resources out with `a365LoggingEnabled=false` where residency requires; P8.3 Record the prompt-evidence decision for cloud agents and for MDE `PromptEvidenceCollection`; P8.4 Estate baseline before Agent 365 is on (PPAC inventory, Azure Resource Graph `PowerPlatformResources`, Foundry Fleet, MDE device inventory).
- **Tests:** AT-8.1 **Foundry opt-out holds** [C-DATA V18, C-DISC V11]: baseline resource A (logging on) shows its prompt agent with activity in Agent 365 | control: resource B set to `a365LoggingEnabled=false` | expected: B shows `a365Status` `Disabled` and no new activity | look: `az resource show`, registry, `Activity` tab | negative leg: record whether B's agents still appear in the registry (unclear). AT-8.2 **Prompt-evidence settings** [C-DATA V20]: cloud evidence redacted; MDE setting matches the decision | look: Defender alert evidence; device policy.
- **Diagrams and tables:** T8.1 default-on settings register; T8.2 irreversible and hard-to-reverse decisions; D8.1 data-flow map of agent telemetry by store and geography; T8.3 regulatory scoping questionnaire.
- **Sources:** A/admin/data-residency-protection-compliance (ms_date 2026-10-20); CORE F26, F40; FDY F02, F54-F56; CS F49-F50; PV F47; X-FW 2, 3, 11; CM 6.2 step S0.

#### Chapter 9. Operating model: roles, RACI, cadence and rollout rings (8 pp)

- **COs / path:** CO9 / Core; 9.5 [Frontier].
- **Purpose:** decide who owns each plane and layer, how change flows, how often each review happens and how the rollout is staged.
- **Reader:** platform owner, security leadership, AI CoE lead, change manager.
- **Prerequisites:** Ch 7-8.
- **Sections:**
  - 9.1 One RACI from Microsoft's guidance: the Agent 365 guidance articles (accountability, authority, approval, data reach, scale governance; A/guidance), Copilot Studio governance zones, SAF roles and the observability playbook (X-ADJ 1, 3, 5; gap 9).
  - 9.2 Accountability model: owner, sponsor, manager (ENTRA F6; CORE F38).
  - 9.3 Cadence (from the runbook outline): daily triage; weekly registry and risk review; monthly reconciliation, access and cost review; quarterly containment drill, recertification and status re-verification.
  - 9.4 Rollout rings and waves by agent class.
  - 9.5 [Frontier] decision: no SLA, preview terms, auto-on features, scoping to a pilot group (X-LIC 6; CORE F31).
  - 9.6 Change intake: Message center routing (the runbook outline notes some admin roles cannot see Message center; verify per role), roadmap watch, the book's change-log discipline.
  - 9.7 Works council and privacy review triggers.
- **Procedures:** P9.1 (Day 0) Draft the RACI; P9.2 Stand up the agent governance board; P9.3 Define rings and phase gates; P9.4 Frontier decision record; P9.5 Message center subscriptions per role.
- **Tests:** AT-9.1 **Frontier scoping** [C-OPS V21]: baseline a pilot user sees a Frontier feature | control: Frontier scoped to the pilot group | expected: a non-pilot user does not see it after about 3 hours; if mis-scoped, the CLI returns "Forbidden - Access denied by Frontier access control" | look: user check; CLI output.
- **Diagrams and tables:** T9.1 RACI across identity, endpoint, data, SecOps, platform, CoE and business sponsor; D9.1 cadence calendar; D9.2 ring diagram; T9.2 phase-gate checklist for the whole book.
- **Sources:** A/guidance (21 articles); X-ADJ 1, 3, 5, 13; C-OPS 1.3, 2N; CORE F31, F38; ENTRA F6.

---

### Part III. Phase 2: Foundation (30 pages)

Phase gate: Part II decisions signed. Exit check: AT-11.1 to AT-11.3 pass (evidence pipeline proven); creation channels closed; billing active; devices, network and Azure landing zone onboarded.

#### Chapter 10. Admin roles, privileged access and creation controls (7 pp)

- **COs / path:** CO2, CO9 / Core.
- **Purpose:** assign least-privilege roles across seven portals and close uncontrolled agent creation and consent before onboarding.
- **Reader:** identity administrator.
- **Prerequisites:** Ch 9.
- **Sections:**
  - 10.1 Role map with exact names from the Entra roles reference (ms_date 2026-11-03): `AI Administrator`, `AI Reader`, `Agent ID Administrator`, `Agent ID Developer`, `Agent Registry Administrator` (its relation to the Agent 365 registry is unclear; verify), `Global Reader`, `Conditional Access Administrator`, `Lifecycle Workflows Administrator`, `Identity Governance Administrator`, `Privileged Role Administrator`, `Security Administrator`, `Security Operator`, `Security Reader`, `Compliance Administrator`, `Global Secure Access Administrator`, `Power Platform Administrator`, `Billing Administrator`, `Intune Administrator`, `Windows 365 Administrator`, `Teams Administrator`, `Exchange Administrator`, `SharePoint Administrator`, `Attribute Assignment Administrator`; plus Azure roles (`A365 MCP Gateway Policy Operator`, `Monitoring Metrics Publisher`, Foundry roles) and Defender unified RBAC.
  - 10.2 Steps that still need `Global Administrator`: Agent 365 Frontier terms, Tools Gateway connect, activity sync, CLI permission grants and some consent (TOOLS summary; CORE deployment order).
  - 10.3 PIM for every role; break-glass; approval records.
  - 10.4 Creation channels and consent: `Users can create agent blueprints` set to No; user consent restricted; admin consent workflow; multitenant blueprint consent phishing [community] (ENTRA F7; CM B25).
  - 10.5 Custom security attributes for agents (data class, owner team, environment) as later CA targeting keys (ENTRA F36).
  - 10.6 Legacy-object migration list: app registrations used by agents, Copilot Studio legacy agents, Foundry agents created before 2026-10-23 16:00 UTC, Agent Builder agents with no Agent ID.
- **Procedures:** P10.1 (Day 0) Assign roles through PIM; P10.2 Blueprint creation and consent settings; P10.3 Define custom security attributes; P10.4 Build the legacy-object list.
- **Tests:** AT-10.1 **Role separation** [C-OPS V2]: baseline `AI Administrator` blocks and unblocks a test agent | control: `AI Reader` tries the same; `AI Administrator` tries Graph application-permission consent | expected: reader is read-only; AI Administrator refused for the consent | look: UI; Purview audit `BlockedAgent` attributed to the AI Administrator; PIM activation log. AT-10.2 **Blueprint creation locked** [C-ID T8]: baseline an admin creates a blueprint | control: a non-admin tries with the toggle set to No | expected: refused | look: Entra audit failure event.
- **Diagrams and tables:** T10.1 role by portal by task (feeds Appendix A); T10.2 Global Administrator-only steps; T10.3 creation channels and who can use them.
- **Sources:** cached Entra permissions reference; CORE and IDD role sections (A/admin/agent-roles-perms); ENTRA F7, F36; C-ID 2.1; C-OPS 2N; X-CODE 6.3; X-COM 3.8 [community].

#### Chapter 11. Evidence before change: logging, audit and retention (8 pp)

- **COs / path:** CO6, CO8 / Core.
- **Purpose:** turn on every evidence source before the first control, so every later test can be proven.
- **Reader:** SecOps engineer, compliance administrator.
- **Prerequisites:** Ch 10.
- **Status note:** `AgentsInfo` Preview; Sentinel graph Preview; the Defender `Security for AI` toggle has no label; ISOC 90-day retention Preview.
- **Sections:**
  - 11.1 Purview unified audit on (`Get-AdminAuditLogConfig`); Agent 365 runtime operations `AIInvokeAgent`, `AIExecuteTool`, `AIInferenceCall`, `AIGuardrail` and admin operations (`BlockedAgent`, `UnblockedAgent`, `DeployedAgent`, `RemovedAgent`, `DeletedAgent`, `UpdatedAgent`, `UpdatedTenantSettings`) (PV F32-F34; L/purview/audit-log-activities).
  - 11.2 Entra sign-in and audit logs for agents; diagnostic settings to Log Analytics, because portal retention is short and `EntraIdSpnSignInEvents` has no agent column (ENTRA F21; CM B31).
  - 11.3 Defender XDR: unified RBAC; `Settings` > `Security for AI`; the Microsoft 365 app connector with at least `Microsoft 365 activities` and `Microsoft Entra ID Management events` selected, keeping `Microsoft Entra Users and groups` (selected by default and a prerequisite for all monitoring); without the connector, Copilot Studio agent alerts and incidents do not appear in Defender; tenants that connected before January 2026 reselect all default components and connect again (L/defender-xdr/security-for-ai/get-started-defender-security-for-ai, ms_date 2026-10-30; L/defender-cloud-apps/protect-office-365, ms_date 2026-07-03) (DEF2 F1-F2; DEF1 F22).
  - 11.4 Sentinel in the Defender portal and the data lake; the Azure portal experience ends 2027-03-31 (SECOPS F4-F5).
  - 11.5 Retention plan per store; streaming `AgentsInfo`; long-horizon Purview audit (DEF2 F15, F20; SECOPS F5).
  - 11.6 Evidence matrix: which store proves which control.
  - 11.7 [Preview] Agent activity sync to Azure Monitor (A/admin/sync-agent-activity-azure-monitor, ms_date 2026-11-17). Five steps: create an Application Insights resource with `Enable OTLP support` (this also creates the Log Analytics workspace, Azure Monitor workspace and data collection rule; the region chosen is where synced data lives); copy the `Traces Endpoint` from `OTLP connection info` (it ends in `/streams/Microsoft-OTLP-Traces/otlp/v1/traces`); assign `Monitoring Metrics Publisher` on the data collection rule to the `Agent365Observability` service principal (shown as `maven-prod` in some tenants), without which nothing arrives; in the Microsoft 365 admin center `Agents` > `Settings` > `Agent activity sync` > `Set up storage`, paste the endpoint and use `Test connection`; query `OTelSpans`, `OTelEvents` and `OTelResources`. Roles: Global Administrator in the admin center (no lesser role is documented; run it under PIM, Ch 10), `Contributor` or `Owner` on the resource group, and `Owner`, `User Access Administrator` or `Role Based Access Control Administrator` on the data collection rule. Limits: up to 10 syncs; optional conditions on `Agent name` and `Platform` (all conditions must match; no conditions means every agent); sync is continuous, usually within minutes; Azure Monitor ingestion and retention are billed to the customer's subscription; deleting a sync leaves already-synced data in place; fields such as user and token counts depend on the agent platform. The Agent 365 Ignite blog (techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753, updated 2026-12-02, re-read 2026-12-03) says admins can also choose whether prompts and responses are included; the Learn page does not describe that choice (unclear, question O21). Privacy of the synced user fields is handled in Ch 35.6.
- **Procedures:** P11.1 (Day 0) Enable and verify audit; P11.2 Entra diagnostic export; P11.3 Defender Security for AI checklist and the Microsoft 365 connector; P11.4 Connect Sentinel and enable the lake; P11.5 Retention decision per table; P11.6 (Day 0) Agent activity sync to the evidence workspace, with a named retention period and an access-control review of the Application Insights resource.
- **Tests:** AT-11.1 **Connector feeds Defender** [C-SEC V3]: baseline benign conversation with a test agent | query after about 5 minutes | expected: `CloudAppEvents` rows; connector `Connected` | look: advanced hunting; `Settings` > `Cloud apps` > `App connectors` | negative leg: in a lab copy with `Microsoft 365 activities` unticked, the table stays empty. AT-11.2 **Agent sign-ins reach the workspace** [C-SEC V19]: rows with agent type populated and parent app equal to the blueprint appId in Log Analytics | negative leg: the same query on `EntraIdSpnSignInEvents` shows no agent column (gap). AT-11.3 **Retention guard** [C-DISC V15]: a deleted test agent's `AgentsInfo` history is still queryable in Sentinel after 31 days and absent in XDR (time-bound; schedule at lab start). AT-11.4 **Traces outlive the 30-day store** [Preview]: baseline one benign run of a test agent produces a trace in `OTelSpans` within minutes of `Test connection` passing | control: none (observation) | expected: the same run is still queryable in Application Insights after 31 days | look: Application Insights `Search` and `Logs` | negative leg: remove the `Monitoring Metrics Publisher` assignment in a lab copy; no new activity arrives (Learn's troubleshooting table names this cause); record what the sync list `Status` column shows, since the failure value is unpublished | restore: re-assign the role, wait about 10 minutes, re-run the baseline.
- **Diagrams and tables:** D11.1 evidence pipeline (with the Azure Monitor sync path); T11.1 store by retention and licence (adds a row for synced traces: customer-set retention, Azure Monitor charges, region of the Application Insights resource); T11.2 control by evidence location.
- **Sources:** PV F32-F35; DEF1 F22; DEF2 F1-F2, F14-F21; ENTRA F21; SECOPS F4-F7; C-SEC 4.1-4.2, 5; CM 3.8, 5; CORE F27; A/admin/sync-agent-activity-azure-monitor (2026-11-17); Agent 365 Ignite 2026 blog (Microsoft, updated 2026-12-02).

#### Chapter 12. Tenant enablement, billing and Power Platform foundation (8 pp)

- **COs / path:** CO1, CO9, CO10 / Core; 12.2 [Frontier].
- **Purpose:** switch Agent 365 on in a controlled order, activate consumption billing and prepare the Power Platform estate.
- **Reader:** time-boxed Global Administrator, Power Platform Administrator, Billing Administrator.
- **Prerequisites:** Ch 10-11.
- **Status note:** usage-based billing GA; Frontier enrolment and AI Teammates seats Frontier preview.
- **Sections:**
  - 12.1 Accept terms; confirm `Security for AI` shows `Enable` On and `Agent 365` Done; what starts collecting at that moment (CORE F1; DEF2 F1).
  - 12.2 [Frontier] opt-in for a pilot group and Agent 365 Frontier enrolment ("Try now") (CORE F31-F32).
  - 12.3 Tenant agent settings baseline: `Agent and plugin access`, `User access`, `Sharing`, publisher categories, rules (CORE F19; TOOLS F5).
  - 12.4 Service principals: Agent 365 Tools (`ea9ffc3e-8a23-4a7d-836d-234d7c7565c1`), Work IQ, and keeping the Copilot Studio blueprint enterprise app enabled (DEV F19; M365 F30; CS F2).
  - 12.5 Usage-based billing: activation, default spending policy, `Auto-apply new services`, group-scoped policies as access gates, access-request settings (M365 F4-F9; C-OPS 2K).
  - 12.6 Power Platform foundation: tenant data policy, tenant isolation, maker restrictions, Managed Environments before unmanaged developer environments are suspended (2026-12-15 is a lead, CM Q26), environment groups and routing (CS F24, F33, F41-F44).
  - 12.7 Confirm automatic registration paths are live (Copilot Studio, Foundry, Agent Builder) before discovery starts.
- **Procedures:** P12.1 (Day 0) Terms acceptance runbook; P12.2 Frontier opt-in for a pilot group; P12.3 Provision service principals; P12.4 Activate billing and spending policies; P12.5 Power Platform baseline.
- **Tests:** AT-12.1 **Auto-registration** [C-DISC V1]: baseline a draft Copilot Studio agent and an Agent Builder agent | expected: the Copilot Studio agent appears as Draft with Platform Copilot Studio, the same GUID in Entra, PPAC `entraAgentId` within about 15 minutes and in `AgentsInfo`; the Agent Builder agent has no Agent ID | look: registry, Entra `Agent identities`, PPAC inventory. AT-12.2 **Tools service principal present** [DEV F19]: tenant script succeeds; `a365 setup permissions mcp` no longer fails on a missing service principal. AT-12.3 **Auto-apply** (runbook T35.2): with `Auto-apply new services` on, a newly enabled metered service is governed by the policy; with it off, it is not | look: Cost Management.
- **Diagrams and tables:** D12.1 day-0 dependency graph across teams (CM 6.1); T12.1 day-one settings with recommended values; T12.2 spending-policy design.
- **Sources:** CORE F1, F19, F31-F32; DEF2 F1; M365 F4-F11; CS F2, F24, F33, F41-F46, F53; DEV F19; CM 6.

#### Chapter 13. Device, network and Azure foundations (7 pp)

- **COs / path:** CO1, CO4 / Core.
- **Purpose:** onboard the endpoints, network path and Azure landing zone that discovery and enforcement depend on.
- **Reader:** endpoint engineer, network engineer, Azure platform engineer.
- **Prerequisites:** Ch 10.
- **Status note:** GSA agentic traffic acquisition status conflicts (GA in Ignite Book of News versus preview on the Entra blog, X-ANN 3.1).
- **Sections:**
  - 13.1 MDE onboarding for agent discovery: commercial cloud only; Defender Antivirus active mode with real-time protection; Windows platform 4.18.26090.9 or later, macOS 101.26072.0017 or later; sensor hygiene (DISC F17; DEF1 F15; DEF2 F32).
  - 13.2 Intune enrolment and assignment mechanics used later (EP 26).
  - 13.3 MDE to Defender for Cloud Apps integration (DEF1 F18).
  - 13.4 GSA: Internet Access forwarding profile, client 2.34.222.0 or later for agent discovery, TLS inspection, QUIC blocking (ENTRA F45-F46).
  - 13.5 Azure landing zone: subscription for pay-as-you-go, Log Analytics, Application Insights with OTLP, Key Vault, API Management v2 or the new Azure AI Gateway resource (not the APIM `AIGateway` SKU, which stops working 2027-01-15), Foundry Standard setup with its network model chosen at creation (TOOLS F17; FDY F48-F50).
- **Procedures:** P13.1 (Day 0) MDE onboarding check with `Get-MpComputerStatus` and `mdatp health`; P13.2 MDE-MDA integration; P13.3 GSA forwarding and TLS inspection; P13.4 Azure landing zone with infrastructure as code.
- **Tests:** AT-13.1 **GSA sees AI traffic** [C-DISC V9]: with TLS inspection on, a benign prompt to a test AI site appears in GSA traffic logs | negative leg: client off, it does not. AT-13.2 **Passive-mode negative control** [C-DISC V6]: the same local agent on a device with Defender Antivirus in passive mode is not discovered (completed in AT-16.1).
- **Diagrams and tables:** D13.1 traffic paths (managed device, Cloud PC, cloud runtime) and which GSA sees; T13.1 version prerequisites.
- **Sources:** DISC F16-F17; DEF1 F15, F18; DEF2 F32; ENTRA F45-F46; EP 26; TOOLS F17; FDY F48-F50; X-COM 15.17 [community].

---

### Part IV. Phase 3: Discover (32 pages)

Phase gate: evidence pipeline proven (AT-11.1 to AT-11.3). Exit check: every agent class is in the registry or recorded as a known blind spot, and cross-portal counts reconcile (AT-17.1).

#### Chapter 14. The registry, Overview and Agent Map (8 pp)

- **COs / path:** CO1 / Core; 14.4 Single Agent Map [Preview].
- **Purpose:** use the Microsoft 365 admin center `Agents` workload as the inventory of record and know what each view shows and misses.
- **Reader:** AI Administrator, AI Reader.
- **Prerequisites:** Ch 12.
- **Status note:** registry Core; risk signals "rolling out by region"; Agent Map Premium; Single Agent Map Preview; local agents and Entra-only identities "not available yet" in `Total agents` (CORE F3-F6; DISC F20).
- **Sections:**
  - 14.1 Overview dashboard: 30-day KPIs and action cards (CORE F2).
  - 14.2 Registry and `Total agents`, the count Entra, Defender and Purview are designed to match; filters; export (CORE F3, F21).
  - 14.3 Risk signals: `Risks` column and `Risk details`, aggregated from ID Protection, Defender and Purview IRM, lag up to 1 hour (CORE F4).
  - 14.4 Agent Map and Single Agent Map; the 4,000 limit conflict (CORE F5-F6; C-OPS open question 16).
  - 14.5 Agent details fly-out: `Security` and `Activity` tabs and their licence needs (CORE F7).
  - 14.6 Ownerless, risky and unmanaged views and why counts lag [community] (X-COM 2.7).
- **Procedures:** P14.1 (Day 1) Weekly registry review; P14.2 (Day 0) Export and baseline the registry.
- **Tests:** AT-14.1 **Risk roll-up** [C-SEC V12, partial]: baseline a test agent with no risk | control: `Confirm compromise` on its agent identity (lab) | expected: `Risks` shows the risk within about 1 hour with a deep link that honours portal roles | look: registry; ID Protection `Risky agents` | restore: `Confirm safe`.
- **Diagrams and tables:** T14.1 view by data source, latency and licence; D14.1 annotated registry map (drawn, no screenshots of Preview screens).
- **Sources:** A/admin/agent-registry-overview; L/microsoft-365/admin/manage/agent-map; CORE F2-F7, F13, F21; M365 F14; C-DISC 2.1, 3.2.

#### Chapter 15. Registration paths: built-in, pro-code and connected platforms (9 pp)

- **COs / path:** CO1, CO2 / Core; 15.6 and parts of 15.5 [Frontier].
- **Purpose:** bring each agent class into the registry by the right path and record what does not come in.
- **Reader:** AI Administrator, platform engineer, cloud owners for AWS, Google Cloud and SaaS platforms.
- **Prerequisites:** Ch 14; least-privilege credentials on source platforms.
- **Status note:** connected-platform sync status Unclear (unlabelled on Learn, "preview" on the Defender transition page; Core in SD versus Premium in the Licensing FAQ); third-party observability, Bedrock "Entire organization" and Vertex cross-project are Frontier preview; Anthropic connector Preview (DISC F1-F11; CM 9.3).
- **Sections:**
  - 15.1 Integration option decision: built-in, connected or SDK (DEV F4; X-COM 2.2 [community]).
  - 15.2 Built-in: Copilot Studio (shared Microsoft blueprint `25664c89-cea5-4ab6-b924-a54fd8a19ae0`; start date May versus July 2026 unclear, CM Q21), Foundry registry sync on publish, Agent Builder (registry entry, no Agent ID) (CORE F14; FDY F01; CS F2; M365 F20-F21).
  - 15.3 Migrating legacy Copilot Studio app-registration agents to Agent ID (CS F5; ENTRA F28).
  - 15.4 CLI, bulk and registration-only onboarding for agents that already have identities (`a365 setup all --agent-registration-only`; `A365-BulkOnboarding.ps1` with `-WhatIf`) (CORE F24; ENTRA F18; C-OPS 2C).
  - 15.5 Connected platforms: key-based read-only connections, outbound IP allow-list, manual `Sync agents`, deletions not reconciled (DISC F1; CM B13). Per-platform recipes: Amazon Bedrock (classic and AgentCore, `ec2:DescribeRegions`, cross-account role `MAC-CrossAccountAgentSync-Role` [Frontier]), Google Vertex AI (cross-project [Frontier]), Anthropic Claude Managed Agents [Preview], Databricks Genie, Salesforce Agentforce, Oracle Generative AI Agents, Snowflake Cortex (DISC F3-F11).
  - 15.6 [Frontier] third-party observability collection for five platforms (DISC F2).
  - 15.7 Foundry external agents and the 2027-05-07 deprecation of custom external agents (FDY F66).
  - 15.8 Announced at Ignite 2026, not on Learn: Entra Agent ID for 11 connected platforms, guided wizard, secretless authentication (X-ANN 3.2; CM Q5).
- **Procedures:** P15.1 (Day 0) CLI registration-only; P15.2 Bulk onboarding with `-WhatIf` and idempotent reruns; P15.3 Connect each platform (seven sub-procedures, trimming published policies to List/Get); P15.4 (Day 1) Scheduled sync and drift review; P15.5 Credential rotation for sync principals.
- **Tests:** AT-15.1 **Registration negative control** [C-DISC V3, C-ID T17]: a CLI-registered agent appears in the registry | negative leg: an identity created by Graph without an `AgentRegistration` row appears in Entra but not the registry; after `--agent-registration-only` it appears with the same IDs. AT-15.2 **Read-only proof and reconciliation** [C-DISC V4]: one trivial Bedrock agent syncs with a List/Get-only IAM user | expected: CloudTrail shows only read calls from the Agent 365 IP addresses | then delete at source, resync, and remove the connection; record what the registry keeps. AT-15.3 **Network allow-list** [C-DISC V5]: removing the Agent 365 IPs makes validation fail with the documented authentication-style message. AT-15.4 **Bulk idempotency** [C-OPS V5]: second run shows `Existing`, no duplicates | look: `A365BulkProvisioningRunReport`, Entra counts.
- **Diagrams and tables:** D15.1 registration paths into the registry; T15.1 agent class by path, identity and telemetry; T15.2 connector by auth, minimum permissions, activity data and status.
- **Sources:** A/admin/connected-platforms; A/admin/bulk-agent-365-onboarding; DISC F1-F11; CORE F14, F24; DEV F4-F7, F14; FDY F01, F66; CS F2, F5; ENTRA F18, F27-F28; M365 F20-F21; C-DISC 2.2-2.3; X-COM 2.5, 2.9 [community].

#### Chapter 16. Local agents, shadow AI and MCP discovery (9 pp)

- **COs / path:** CO1 / Core for MDE, MDA and Intune discovery; 16.3-16.4 [Frontier].
- **Purpose:** find developer agents, consumer AI apps and MCP servers that no registry knows about.
- **Reader:** endpoint and network security engineers, SOC.
- **Prerequisites:** Ch 13.
- **Status note:** MDE local AI agent discovery GA on supported Windows and macOS devices, with WSL discovery (no MCP discovery) and the macOS VS Code extension entries in Preview and native Linux not documented as supported (L/defender-endpoint/ai-agent-support-matrix, ms_date 2026-11-12); MDE P2 and the commercial cloud are required (L/defender-endpoint/discover-local-ai-agents, ms_date 2026-11-02); Local Agents and Shadow AI pages Frontier preview (A/admin/agent-local, ms_date 2026-09-04, body also says public preview); GSA AI agent discovery Preview; licence to view Local Agents conflicts (E3 page versus MDE P2 detections) (DISC F12-F17; ENTRA F46-F47).
- **Sections:**
  - 16.1 MDE local AI agent discovery: agents and their MCP servers, `AgentsInfo` rows where `Platform == "LocalAgents"`, exposure graph; discovery needs observed use (DEF1 F15; X-COM 15.18 [community]).
  - 16.2 Local agent risk and recommendations [Preview per Defender What's new, July 2026]: risk level, risk indicators and recommendations need E7, or Agent 365 plus MDE P2; MDE P2 alone gives discovery, inventory and advanced hunting only (L/defender-endpoint/discover-local-ai-agents, ms_date 2026-11-02).
  - 16.3 [Frontier] Agent 365 `Local Agents` page: developer agents, devices, traffic tiles (DISC F12; A/admin/agent-local).
  - 16.4 [Frontier] `Shadow AI` page (DISC F14; A/admin/agent-shadow-ai).
  - 16.5 GSA enrichment and GSA agent and shadow AI discovery (DISC F16; ENTRA F46-F47).
  - 16.6 Defender for Cloud Apps cloud discovery with the `Generative AI`, `AI – Model Provider` and `AI – MCP Server` categories; discovery policies; log collectors (DEF1 F17-F21).
  - 16.7 Intune properties catalog `Local AI Agent` for install-based inventory (EP 16; DISC F19).
  - 16.8 The MCP inventory diff: discovered MCP hosts (`AgentsInfo.McpServers`, local MCPs, GSA MCP logs, MDA `AI – MCP Server`) minus the Tools registry.
- **Procedures:** P16.1 (Day 0) Sensor health check; P16.2 MDA discovery policies; P16.3 Properties catalog profile; P16.4 (Day 1) MCP inventory diff query.
- **Tests:** AT-16.1 **Local discovery** [C-DISC V6]: baseline a supported CLI run once with a harmless prompt on an onboarded active-mode device | expected: `Local agents` entry and an `AgentsInfo` row with matching `aadDeviceId` | negative leg: passive-mode device, no entry; installed-but-unused agent, no entry (use the properties catalog). AT-16.2 **Shadow AI through cloud discovery** [C-DISC V8]: browsing a low-risk `Generative AI` app appears in the `Defender - managed endpoints` stream within 2 hours. AT-16.3 **GSA attribution** [C-DISC V9]: `Users` and `Devices` tabs show the test identity; client off, traffic fields blank. AT-16.4 **MCP diff** [C-DISC V14]: every MCP host in endpoint and network evidence is in the Tools registry or on the exceptions list.
- **Diagrams and tables:** D16.1 sensors feeding the Local Agents and Shadow AI pages; T16.1 sensor by OS, licence and status; T16.2 supported agents per source.
- **Sources:** A/admin/agent-local (2026-09-04); A/admin/agent-shadow-ai; L/defender-endpoint/discover-local-ai-agents; DISC F12, F14, F16-F17, F19; DEF1 F15, F17-F21; ENTRA F46-F47; EP 16; C-DISC 2.4; X-COM 7 [community].

#### Chapter 17. Reconciling inventories and posture views (6 pp)

- **COs / path:** CO1 / Core.
- **Purpose:** explain why one estate shows different counts in different portals, and build the reconciliation Microsoft does not provide.
- **Reader:** AI Administrator, SOC inventory owner, Power Platform Administrator.
- **Prerequisites:** Ch 14-16.
- **Status note:** Package API list and get v1.0, actions beta; Defender agent posture Preview (CORE F22; DEF2 F5).
- **Sections:**
  - 17.1 Platform-native inventories: PPAC inventory and Azure Resource Graph, Foundry Fleet, Entra agent views (registry blades retired 2026-05-01), Defender `Assets` > `AI agents`, Purview `AI observability`, SharePoint agent insights (CS F19-F21; FDY F59-F61, F64; ENTRA F17-F18; DEF2 F3; PV F2).
  - 17.2 Posture views: Defender agent posture, Defender for Cloud AI-SPM (agent level moved to Agent 365 on 2026-07-01), Security Dashboard for AI (registry-registered agents only) (DEF2 F5; DEF1 F7-F8; SECOPS F21).
  - 17.3 Graph Package Management API (`/copilot/admin/catalog/packages`, `CopilotPackages.Read.All`) (CORE F22; M365 F18). This is also what Microsoft calls the registry Graph API: the page "Graph API for agent registry and agent details" (A/admin/graph-api, ms_date 2026-02-24, no status banner) names only two calls, `List packages` (whole inventory) and `Get Copilot package details` (one agent), both in the Package Management API, and requires the `AI Administrator` or `Global Administrator` role. The service description row "Graph API provides access to agent registry, basic metadata and governance actions" is Premium only and not in GCC (SD, ms_date 2026-11-18). Whether "governance actions" means the Package API's beta actions or something not yet documented is (unclear); the book states this ambiguity rather than resolving it (verify a365-core-2 C16).
  - 17.4 Reasons counts differ: drafts, duplicates merged under a version selector, local and Entra-only identities, connected-platform drift (C-DISC 3; CM B12).
- **Procedures:** P17.1 (Day 1) Weekly reconciliation query set; P17.2 Package API paging script.
- **Tests:** AT-17.1 **Count reconciliation** [C-DISC V2]: record `Total agents`, Entra, Defender and Purview counts on day 0 and day 3; residual differences explained by category | look: screenshots of GA screens, KQL counts by `Platform`. AT-17.2 **Package API completeness** [C-DISC V10]: paged count equals registry; the test agent's `agentIdentityId` equals its Entra object ID and `AgentsInfo.EntraAgentId`. AT-17.3 **`AgentsInfo` completeness** [C-SEC V4]: latest snapshot counts per `Platform` match `Assets` > `AI agents`.
- **Diagrams and tables:** T17.1 inventory surface by scope, refresh and retention; T17.2 count-difference reasons.
- **Sources:** CORE F22; CS F19-F21; DEF1 F7-F8; DEF2 F3-F5; SECOPS F21; FDY F59-F61, F64; ENTRA F17-F18; PV F2; M365 F18; C-DISC 2.5-2.6, 3; A/admin/graph-api (2026-02-24); L/microsoft-365-copilot/extensibility/api/admin-settings/package/copilotpackages-list (2026-10-30); SD (2026-11-18).

---

### Part V. Phase 4: Identify and authorize (46 pages)

Phase gate: inventory reconciled. Exit check: every agent that must be token-governed has an Entra agent identity with a sponsor and least-privilege grants; CA runs in report-only with clean results; kill switches proven in the lab.

#### Chapter 18. Entra Agent ID design by build surface (10 pp)

- **COs / path:** CO2 / Core; 18.6-18.7 [Preview].
- **Purpose:** design blueprints, blueprint principals, agent identities and agent users so every agent authenticates as itself, with fleet-safe credentials.
- **Reader:** identity architect, Agent ID Administrator, developers.
- **Prerequisites:** Ch 10.
- **Status note:** Agent ID platform GA (April 2026); blueprint wizard, single-instance Agent ID, CIMD and local-agent authentication Preview (ENTRA F2-F3, F22, F26).
- **Sections:**
  - 18.1 Object model: blueprint (template and credential holder; disabling it stops every child), blueprint principal, agent identity (object ID equals `appId`, no own credentials), agent user (ENTRA F1-F5).
  - 18.2 One blueprint per trust boundary: blast radius and kill switch; single-instance versus multi-instance (ENTRA F3; CM B27).
  - 18.3 Credentials: federated identity credentials and managed identity as FIC; no secrets; third-party blueprint secrets are invisible [community] (ENTRA F8; DEV F24; X-COM 15.4).
  - 18.4 Protocols and claims: autonomous, OBO and agent-user flows; `xms_act_fct`, `xms_sub_fct` (11 agent identity, 13 agent user), `xms_par_app_azp`, `idtyp` (ENTRA F9-F10).
  - 18.5 How each build surface gets its identity: Copilot Studio shared blueprint; Foundry per-agent blueprint created with no permissions (from 2026-10-23 16:00 UTC); SDK and CLI blueprints; Security Copilot agents; third-party clouds with workload identity federation; agents with no Agent ID (Agent Builder; SharePoint agents not stated) (C-ID 1.4; CM 3.2, B11).
  - 18.6 [Preview] CIMD clients and securing MCP servers with Entra (protected resource metadata) (ENTRA F22-F23).
  - 18.7 [Preview] Local agents' identities (GitHub Copilot CLI and Claude Code first, per Ignite) (ENTRA F26; X-ANN 3.2).
  - 18.8 Architecture patterns and AI-guided setup (ENTRA F29-F30).
  - 18.9 The offensive view: inheritance abuse, consent phishing, hidden blueprints [community] (X-COM 3).
- **Procedures:** P18.1 (Day 0) Blueprint design record and naming and sponsorship standard; P18.2 Create blueprint (FIC only) and identities by Graph or Entra PowerShell; P18.3 Decode and record a reference token; P18.4 Register a CIMD client for a local agent (lab only).
- **Tests:** AT-18.1 **Token anatomy** [C-ID T1]: an autonomous token for a test agent identity carries `xms_act_fct`/`xms_sub_fct` value 11 and `xms_par_app_azp` equal to the blueprint appId; sign-in shows `agentSignIn` | look: decoded token; sign-in log.
- **Diagrams and tables:** D18.1 object model; D18.2 token flows; D18.3 credential chain for a hosted agent; T18.1 build surface by identity outcome and status; T18.2 claim reference; T18.3 auth mode by subject and CA target.
- **Sources:** L/entra/agent-id (overview pages); ENTRA F1-F10, F22-F30; DEV F8-F10, F24; CS F2; FDY F09; SECOPS F17; C-ID 1, 3; CM 3.2; X-COM 3 [community].

#### Chapter 19. Permissions, consent and access packages (8 pp)

- **COs / path:** CO3 / Core; inheritance and access-package API resources [Preview].
- **Purpose:** grant agents only what their task needs, make hidden grants visible and make access expire by default.
- **Reader:** identity governance, application owners, Foundry and Azure owners.
- **Prerequisites:** Ch 18.
- **Status note:** inheritable permissions beta; access-package API permission and role resources Preview; Foundry user delegation Preview (ENTRA F14, F40; FDY F11).
- **Sections:**
  - 19.1 Grant types: delegated (OBO), application, inheritable, inbound app roles (`Agent.User`, `appRoleAssignmentRequired`), Azure RBAC on the agent identity object ID (ENTRA F12-F16).
  - 19.2 Authorization guardrails: high-risk permissions blocked with HTTP 400 (list dated 2026-05-05); `Mail.*` application permissions not on the list (CM B28); community testing found more assignable than expected [community] (ENTRA F11; X-COM 15.3).
  - 19.3 Inherited permissions show only in tokens (CM B26).
  - 19.4 Work IQ scopes: `WorkIQAgent.Ask`, `WorkIQ.Read`, `WorkIQ.Act`; delegated only; audience `api://workiq.svc.cloud.microsoft` (M365 F30-F31, F37).
  - 19.5 Foundry user delegation and consent for tools [Preview] (FDY F11).
  - 19.6 Access packages for agents with sponsor approval and expiry (ENTRA F40).
  - 19.7 Third-party app SSO, provisioning and ID-JAG (ENTRA F31; X-FW gap G1).
- **Procedures:** P19.1 (Day 0) Least-privilege grant review script (Graph, including beta inheritance); P19.2 Access package for agent permissions; P19.3 Work IQ client registration and consent.
- **Tests:** AT-19.1 **Guardrail** [C-ID T6]: baseline a low-risk delegated scope is granted | control: grant `Files.Read.All` (application) | expected: HTTP 400, no grant | look: Graph response; no "Add app role assignment" in audit. AT-19.2 **Inheritance visibility** [C-ID T7]: an inheritable scope appears in the child token `scp` but not in the portal. AT-19.3 **Time-bound grant** [C-ID T9]: a 1-day assignment appears and is removed; sponsor notified | negative leg: a sponsorless agent gets no notice (gap). AT-19.4 **Inbound app-role gate**: a caller without the app role is refused by an agent with `appRoleAssignmentRequired` (refusal code unclear; record it).
- **Diagrams and tables:** D19.1 grant paths into a token; T19.1 grant type by visibility, who can grant, how to revoke; T19.2 high-risk permissions watch list (from the Graph permissions reference).
- **Sources:** ENTRA F11-F16, F31, F40; M365 F30-F31, F37; FDY F11; C-ID 2, 5; CM 3.3; X-COM 3, 15 [community].

#### Chapter 20. Pro-code agents with the Agent 365 CLI and SDK (10 pp)

- **COs / path:** CO1, CO2, CO6 / Core; 20.2 Agentic-User and 20.8 instance approval [Frontier].
- **Purpose:** take a custom agent from code to a registered, governed and observable Agent 365 agent.
- **Reader:** developer, DevOps engineer, ISV.
- **Prerequisites:** Ch 18-19; `Contributor` plus `Agent ID Developer` (DEV F5).
- **Status note:** CLI stable 2.0.x with `-preview` builds; SDK 2.0 Python packages Alpha on PyPI; Agentic-User mode, notifications, Copilot Studio bridge and instance approval Frontier; SDK not in GCC (X-CODE 1; DEV F9, F16, F34, F41).
- **Sections:**
  - 20.1 Tooling: `a365` CLI, the Microsoft-managed CLI app versus a tenant-owned client, Agent 365 Skills in coding assistants; commands removed in CLI 2.0.0 (DEV F5-F7; X-CODE 2).
  - 20.2 Blueprint setup and execution modes (`--authmode` S2S, OBO, both; Agentic-User [Frontier]) (DEV F8-F10).
  - 20.3 Blueprint permissions and `a365 query-entra inheritance`; legacy `McpServers.*` scopes versus per-server `Tools.ListInvoke.All` (`--remove-legacy-scopes` only after SDK 2.0 is live) (DEV F13, F18).
  - 20.4 Registration, messaging endpoint and hosting on Azure, AWS, Google Cloud or self-hosted (DEV F14-F15).
  - 20.5 SDK 2.0: packages, notifications, Teams handling, breaking changes and span-name changes (DEV F1-F2, F16-F17).
  - 20.6 Tooling module and `ToolingManifest.json`; `a365 develop add-mcp-servers` (DEV F18; TOOLS F11).
  - 20.7 Local testing: Agents Playground, Dev Tunnels, mock tooling server (DEV F31).
  - 20.8 Publish: `a365 publish`, `manifest.zip`, upload, instance approval [Frontier] (DEV F32-F34).
  - 20.9 Third-party identity providers, the Entra SDK sidecar and fleets (DEV F30; ENTRA F24-F25).
  - 20.10 Patterns: autonomous (no-chat) agent; Copilot Studio bridge [Frontier] (DEV F41, F43).
  - 20.11 Validation checklist and troubleshooting map (DEV F38; X-COM 15.22 [community]).
- **Procedures:** P20.1 (Day 0) Developer workstation setup; P20.2 `setup requirements`, then `setup all --dry-run`, real run, Global Administrator consent, `query-entra inheritance`; P20.3 Deploy and register the endpoint; P20.4 Publish and upload; P20.5 (Day 2) `a365 cleanup`.
- **Tests:** AT-20.1 **CLI onboarding** [C-OPS V4]: exit 0 with `Effective inheritance: OK` and a registry entry | negative leg: Graph-only identity has no registry entry. AT-20.2 **Publish with template** [C-OPS V6]: uploaded agent appears in 5-10 minutes; the template's report-only CA policy shows results on its sign-ins.
- **Diagrams and tables:** D20.1 CLI pipeline; T20.1 command reference summary (full in Appendix D); T20.2 SDK package and version table with dates.
- **Sources:** A/developer/agent-365-cli; A/developer/reference/cli/setup; DEV F1-F20, F24, F30-F35, F38, F41, F43; TOOLS F11; ENTRA F24-F25; X-CODE 2-5; X-COM 12 [community].

#### Chapter 21. Conditional Access, ID Protection and kill switches (10 pp)

- **COs / path:** CO3, CO7 / Core; agent targeting conditions [Preview].
- **Purpose:** make token issuance the main enforcement point for agents and agent users, report-only first, with tenant kill switches prepared.
- **Reader:** Conditional Access Administrator, identity security engineer.
- **Prerequisites:** Ch 18-19; licences per Ch 7 (E7, or Agent 365 plus P1 or E3; P2 for risk during preview).
- **Status note:** `Agent risk (Preview)`, `All agent users (Preview)` and `Agent execution environments (Preview)` conditions; ID Protection for agents Preview; custom security attributes GA; CA for Windows 365 for Agents called GA in an Entra blog (conflict) (ENTRA F33-F39; CM 3.3).
- **Sections:**
  - 21.1 What CA covers and what it does not: Entra token flows only; not API keys, classic service principals, blueprint token exchange or security defaults; OBO evaluated against the user; Copilot Studio enforces agent CA only in Teams (CM B5-B7).
  - 21.2 Targeting agents; "Users" policies do not cover agent users; group include and exclude behaviour (ENTRA F33; IDD F9; C-ID T3).
  - 21.3 Agent identity policies: block all with an allow-list by custom security attribute; agent-risk block (ENTRA F34, F36).
  - 21.4 Agent-user policies: risk, compliant network, compliant device with `Agent execution environments (Preview)` > `Agent user sessions initiated from endpoints` (ENTRA F35; EP 8). Box **"In development on Learn, announced as preview" (as of 2026-12-03):** Intune plans a Windows compliance setting that lists prohibited local AI agents (OpenClaw is the example); a device where one is found reports noncompliant, so Conditional Access policies that require a compliant device stop granting access from that device until the agent is removed and compliance returns (L/intune/whats-new/in-development, ms_date 2026-11-30, status "in development"). Earlier research notes say a Microsoft Intune Ignite blog calls it public preview (brief T2, T14; not re-read, so treat as unclear, question O23). This turns local-agent discovery (Ch 16, 30) into a token-time control for the human user, not for the agent identity.
  - 21.5 ID Protection for agents: offline detections (eight on one page, six on another, unclear), `riskyAgents`, `Confirm compromise`; Identity Risk Management Agent scope (ENTRA F38-F39).
  - 21.6 Conditional Access Optimization Agent for agent gaps (ENTRA F37).
  - 21.7 Kill switches: disable identity, disable blueprint, `Disable in all tenants`, the templates `Block agent identity authentication`, `Block agent's user account authentication`, `Block users signing into agents`; token afterlife and CAE (ENTRA F19; CM 3.7, B9, Q1).
  - 21.8 Troubleshooting Copilot Studio token acquisition under CA (CS F3-F4).
- **Procedures:** P21.1 (Day 0) Tag agents with custom security attributes; P21.2 Allow-list policy report-only then On; P21.3 Agent-risk policy; P21.4 Agent-user device and network policies; P21.5 Kill-switch templates prepared and off; P21.6 (Day 1) Risk triage runbook for risky agents.
- **Tests:** AT-21.1 **Allow-list** [C-ID T2, C-ENF V6]: baseline an identity with the attribute gets a token | control: an identity without it | expected: report-only "would block", then a CA failure when On (error code unclear, CM Q2) | look: sign-in CA tab | bypass leg: the same agent tries the resource with an API key or an OBO call; the OBO call passes on the user's CA result (CM B6), the API key must be refused by the server or recorded. AT-21.2 **"Users" policies skip agent users** [C-ID T3]: an MFA policy on "Users" shows "not applied" for an agent user. AT-21.3 **Risk to block** [C-ID T4, C-SEC V12]: `Confirm compromise` with the risk policy On refuses the next token | record how long an already-issued token works. AT-21.4 **Disable timing** [C-ID T5, C-SEC V10]: disable identity, then blueprint; measure time to refusal; re-enable restores the baseline. AT-21.5 **Tenant kill switch in report-only** [C-SEC V11]: "would block" for agent sign-ins, none for humans. AT-21.6 **Channel CA coverage** (runbook T26.3): agent CA block works in Teams; record whether it applies on the web channel (tests CM B5).
- **Diagrams and tables:** D21.1 token issuance decision flow for agent identity, agent user and OBO; T21.1 policy set (target, condition, control, state); T21.2 CA target by flow, in scope or not; T21.3 kill switch by scope, reversibility, latency and evidence.
- **Sources:** L/entra/identity/conditional-access/agent-id; ENTRA F19, F33-F39; IDD F9, F11; EP 8; CS F3-F4; C-ID 5-6; C-ENF V6-V7; C-SEC 6.3; CM 3.3, 3.7; L/intune/whats-new/in-development (2026-11-30).

#### Chapter 22. Agent users, AI teammates and Microsoft's agentic experiences (8 pp)

- **COs / path:** CO2, CO9 / almost entirely [Frontier]; Cowork is GA for work accounts.
- **Purpose:** deploy agents that hold their own Entra user account (mailbox, Teams presence, OneDrive), and govern Microsoft's own agentic experiences.
- **Reader:** AI Administrator, Teams and Exchange administrators, managers of agent users.
- **Prerequisites:** Ch 12, 18, 21, and the pre-staging in Ch 32; Frontier enrolment.
- **Status note:** own-identity agents, instances and Resources for Agents Frontier preview (Resources for Agents public preview for Frontier customers from 2026-11-30 or 2026-12-03 per the identity-data catalog; re-check); Foundry autopilot, Autopilot, Opal and Code Frontier (IDD summary; M365 F24-F29).
- **Sections:**
  - 22.1 What changes when an agent is a user: persistent, accumulating access (IDD F1; A/share).
  - 22.2 Templates, requests and admin-created instances (IDD F2-F3; CORE F16-F17).
  - 22.3 Licensing: Frontier for AI Teammates seats versus Resources for Agents (100 Copilot Credits per agent per month plus usage) (IDD F5-F6; CORE F35).
  - 22.4 Pre-staging: Teams policies, Exchange mail flow, GAL and RBAC, unified app management between Teams admin center and Microsoft 365 admin center (IDD F12-F14).
  - 22.4a The agent mailbox as an attack surface: inbound mail is an indirect prompt-injection route into an agent that reads its own inbox. The Microsoft 365 Resources for Agents service description (L/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents, ms_date 2026-11-25; public preview for Frontier customers) says Defender for Office 365 and Defender for Cloud Apps protect the agent's ongoing use of its Exchange and OneDrive workspaces, and that these protections are billed consumptively in Copilot Credits. It also lists the controls Microsoft requires for that preview: Entra Agent ID, Microsoft Execution Containers (MXC) as the isolated runtime, and Microsoft 365 audit logs with Agent 365 cost management. Which Defender for Office 365 policies (Safe Links, Safe Attachments, anti-phishing) apply to agent mailboxes, and whether they need a per-agent licence, is not documented (unclear, question O24). Deployer-owned residue: an Exchange mail-flow rule that limits who can mail the agent (internal senders, or an allow-list) until that is known. Detection side in Ch 37.9.
  - 22.5 Foundry autopilot, Copilot Studio agent accounts, Entra agent users for Dataverse (FDY F04-F05; CS F6).
  - 22.6 Partner and template agents (IDD F25).
  - 22.7 Microsoft agentic experiences governed as agents: Copilot Cowork (access through spending policy; Edge policies for browser tasks), Autopilot, Copilot Code, Opal, Researcher with Computer Use, Frontier Tuning (M365 F24-F29).
  - 22.8 Block, unblock, delete, 30-day purge; licences not released automatically (IDD F4).
- **Procedures:** P22.1 (Day 0) Pre-flight checklist; P22.2 Activate a template and create an instance; P22.3 Verify Entra object, manager, licence and spending coverage; P22.4 (Day 2) Retire an instance and reclaim the licence.
- **Tests:** AT-22.1 **Instance creation**: Entra user (`agentIDuser`) with manager, licence and a Teams chat from the agent | negative leg: missing spending-policy coverage gives a runtime failure. AT-22.2 **Instance block** [C-SEC R5]: the agent stops responding; record the audit operation name (unpublished, CM Q17) | negative leg: content the agent shared stays readable by others; record. AT-22.3 **Agent mailbox intake** [Frontier]: baseline a benign internal mail to the agent is received and acted on | control: mail-flow rule restricting senders to the allow-list | expected: an external test mail is rejected or quarantined with a message trace entry, and the agent never sees it | look: Exchange message trace; Defender `Email & collaboration` explorer (if the agent mailbox appears there; record) | bypass leg: a mail from an allowed internal sender carrying a benign, clearly marked injection string; record whether any Defender or Purview control flags it | restore: remove the rule and re-run the baseline.
- **Diagrams and tables:** D22.1 agent user resource map (Entra, Exchange, OneDrive, Teams, Purview); T22.1 own identity versus delegated versus app-only access; T22.2 experience by gate (licence, spending policy, Edge policy).
- **Sources:** A/admin/create-agentic-user-instances; A/admin/manage-agent-instances; IDD F1-F6, F12-F14, F25; CORE F16-F17, F35; FDY F04-F05; CS F6; M365 F24-F29; DEV F11; L/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents (2026-11-25).

---

### Part VI. Phase 5: Constrain tools and the agent runtime (50 pages)

Phase gate: identities and report-only CA in place (Part V exit). Exit check: the two-door test (AT-25.1) passes for every governed MCP server; harness rules are in Block for the pilot ring; every bypass route is closed or recorded with its compensating control.

#### Chapter 23. Tool inventory and approval at design time (7 pp)

- **COs / path:** CO4 / Core; `Requests (preview)` and MCP management server [Preview].
- **Purpose:** decide which tools, plugins, skills, MCP servers and connectors may exist at all, before any runtime control is tuned.
- **Reader:** AI Administrator, Power Platform Administrator, Foundry project manager.
- **Prerequisites:** Ch 12 (service principals); Ch 19 (consent).
- **Status note:** Tools registry GA per Microsoft blog, Learn page unlabelled; `Requests (preview)`; connector usage view Preview; Work IQ MCP policy Unclear ("initial release"); not in GCC (TOOLS summary; CM 3.4).
- **Sections:**
  - 23.1 Tools registry: plugins, skills, MCP servers, connector view; `Available` and `Blocked` (TOOLS F1, F6; M365 F17; CORE F29).
  - 23.2 MCP request approval then tenant-wide Entra consent; up to 30 minutes to reach Copilot Studio (TOOLS F2).
  - 23.3 Plugin and skill governance for Copilot and Cowork; publisher categories; user scoping (TOOLS F5; M365 F16, F22-F23).
  - 23.4 MCP server families available to Agent 365; Work IQ MCP tenant policy (Rego; writes and tenant-wide operations blocked by default; up to 24 hours; tenant-wide only) (TOOLS F7-F8; M365 F32-F33; CM B29).
  - 23.5 Work IQ beyond MCP: A2A, REST, CLI and local MCP, third-party clients, Listen, meeting transcripts, `retrieve` migration (M365 F34-F42).
  - 23.6 Evaluating servers before approval: `a365 develop-mcp evaluate`; certification; connector catalogue (TOOLS F10, F23; CS F66).
  - 23.7 Copilot Studio MCP tools, BYO registration and hosted Microsoft MCP servers; Work IQ in Copilot Studio; the MCP management server (CS F60-F65; TOOLS F12).
  - 23.8 Foundry tool catalogues: MCP tools, toolboxes, A2A, connector namespaces, private tool and skill catalogues in Azure API Center, custom MCP on Azure Functions (FDY F16-F22, F25).
  - 23.9 Microsoft 365 Copilot connectors as grounding tools (TOOLS F24).
  - 23.10 Tool poisoning and drift: re-approve on change (CM B33).
- **Procedures:** P23.1 (Day 0) Tool approval standard (evaluate, approve, consent, grant); P23.2 Set the Work IQ MCP policy; P23.3 Publisher categories and plugin scoping.
- **Tests:** AT-23.1 **Approval gate**: an unapproved MCP server is not selectable in Copilot Studio; after approval it appears within 30 minutes. AT-23.2 **Work IQ write denial** [C-ENF V5, C-ID T12]: a delegated read succeeds; a benign write is refused under the default policy | bypass leg: an app-only call is refused; a Graph application-permission path outside Work IQ is recorded. AT-23.3 **Plugin publisher category** (runbook T29.7): an allowed plugin installs; after blocking its publisher category, install is refused and the request-access flow appears.
- **Diagrams and tables:** D23.1 approval flow across admin center, Entra and Power Platform; T23.1 tool type by approval path and enforcement point; T23.2 what each block does not block.
- **Sources:** A/admin/manage-plugins-skills-mcp-servers; TOOLS F1-F8, F10, F12, F23-F24; M365 F16-F17, F22-F23, F30-F42; CS F60-F66; FDY F16-F22, F25; CORE F29; C-ENF 2.1; A/tooling-servers-overview (2026-11-18; calls the per-app Microsoft 365 MCP servers a legacy experience kept for testing and backward compatibility, not for production or new projects, and points to Work IQ MCP).
- **Sources to fetch (linked from cached Agent 365 pages, not cached on 2026-12-03; record a redirect or retirement if found, question in research-gaps section 10):** A/mcp-server-reference/calendar, A/mcp-server-reference/mail, A/mcp-server-reference/onedrive, A/mcp-server-reference/searchtools, A/mcp-server-reference/sharepoint, A/mcp-server-reference/teams, A/mcp-server-reference/word (exact tool names and scopes for 23.4 and tool-level blocks in AT-24.1); A/admin/monitor-agents (Ch 14, 36); A/admin/threat-protection (Ch 26, 37); A/developer/observability (Ch 36); A/leadership/entra-agent-365 (Ch 1, 18).

#### Chapter 24. Tool gateways: Agent 365 Tooling Gateway, API Management and Azure AI Gateway (9 pp)

- **COs / path:** CO4, CO6 / Core with [Preview] gateway features.
- **Purpose:** route tool traffic through governed gateways and know exactly what each gateway enforces, returns and logs.
- **Reader:** API Management owner, platform engineer.
- **Prerequisites:** Ch 13 (landing zone), 23; Global Administrator for Tools Gateway connect.
- **Status note:** BYO MCP, Tools Gateway (Azure and LiteLLM), tool threat protection and Agent 365 Guardrails Preview; tool-level control rolling out; Azure AI Gateway GA from 2026-11-17 per the licensing research with paid billing from 2027-01-01 (Learn conflict noted); APIM `AIGateway` SKU stops working 2027-01-15; Tooling Gateway denial format undocumented (TOOLS F9, F13-F17; CM 9.4, Q15).
- **Sections:**
  - 24.1 Agent 365 Tooling Gateway: Microsoft-hosted and BYO MCP servers; supported clients during preview; `CloudAppEvents` `ExecuteToolByGateway` (TOOLS F9; A/admin/manage-byo-mcp-server).
  - 24.2 Tools Gateway with Azure: `Agents` > `Settings` > `Gateways`; the standing `A365 MCP Gateway Policy Operator` grant (scope unclear, CM Q16); the managed `return-response` policy at the start of inbound; infrastructure-as-code that may overwrite managed policies (TOOLS F13).
  - 24.3 Denial shapes: server block HTTP 403 `AccessBlockedByGateway` with `x-correlation-id`; tool block HTTP 200 with `isError: true` and `ToolNotAvailable`; why monitoring keyed on HTTP status misses blocks (CM B2).
  - 24.4 Publishing MCP servers in API Management: REST-as-MCP and passthrough, static tool lists, products and versions, `validate-azure-ad-token` in the MCP server policy (TOOLS F18-F20).
  - 24.5 Azure AI Gateway resource versus the deprecated SKU; migration plan; model gateway policies (token limits, metrics, semantic cache, content safety, `ApiManagementGatewayLlmLog`); Foundry AI gateway and bring-your-own model (TOOLS F17, F22; FDY F23-F24).
  - 24.6 Tool threat protection: pre- and post-invocation stages; Defender and Purview evaluation through OBO; `ToolEvaluation*` codes; app-only callers not supported; fails closed on evaluator error (TOOLS F15; CM B3).
  - 24.7 LiteLLM gateway and Agent 365 Guardrails (TOOLS F14).
  - 24.8 Monitoring MCP traffic: `requests` with gen_ai dimensions; adding agent identity with a `trace` policy; payload logging trade-off (TOOLS F21).
- **Procedures:** P24.1 (Day 0) Build the AI Gateway and publish the test MCP server with a static tool list; P24.2 Connect the Tools Gateway under PIM and record the grant; P24.3 Register a BYO MCP server (`a365 develop-mcp register-external-mcp-server`, `EntraOAuth`); P24.4 Tool threat protection, pre-invocation first, Audit then Block; P24.5 Azure Activity Log alert on policy writes to APIs with managed policies; P24.6 (Day 2) Migration from the `AIGateway` SKU.
- **Tests:** AT-24.1 **Tool-level block and sibling regression** [C-ENF V2, C-SEC V6]: tools A and B succeed | disable A | expected: HTTP 200, `isError: true`, `ToolNotAvailable` with correlation ID; B still works | look: AI Gateway logs | negative leg: an alert keyed on status code misses it. AT-24.2 **Tool threat protection needs a user** [C-ENF V3, C-SEC V7]: delegated call succeeds | same call with an app-only token returns `ToolEvaluationIdentityRequired` | record: app-only agents get no inspection (gap). AT-24.3 **Tool threat protection block** [C-DATA V15]: Block mode with the lab marker in arguments gives 200, `isError`, a `ToolEvaluation*` code and no execution | negative leg: `initialize` and `tools/list` are not evaluated. AT-24.4 **Managed policy survives redeployment**: redeploy the API through infrastructure as code and re-run AT-25.1 (record the result). AT-24.5 **New AI Gateway resource parity**: re-run AT-25.1 and AT-24.1 on the new resource before migrating (CM Q15).
- **Diagrams and tables:** D24.1 gateway topologies (Tooling Gateway, APIM or AI Gateway, LiteLLM); D24.2 APIM inbound pipeline with the managed policy; T24.1 gateway by denial format, evidence and status; T24.2 client by supported gateway.
- **Sources:** L/azure/api-management/agent-365 (2026-09-24); L/azure/ai-gateway (tool threat policy page); A/admin/manage-tools-gateway; A/admin/manage-byo-mcp-server (2026-11-05); TOOLS F9, F13-F22; DEV F18-F20; FDY F23-F24; C-ENF G1-G3, G17-G18, G23; X-COM 8 [community].

#### Chapter 25. Bypass-resistant MCP servers and the two-door acceptance test (10 pp) — flagship chapter

- **COs / path:** CO4, CO8 / Core (BYO registration [Preview]).
- **Purpose:** turn the author's published acceptance test into a design and sign-off standard for every MCP server, gateway and tool door in the estate.
- **Reader:** MCP server developers, API owners, security testers, auditors.
- **Prerequisites:** Ch 24; the test servers from P6.4.
- **Status note:** Microsoft states that a block applies only on governed paths and that Agent 365 does not route agents through a customer gateway automatically; it advises restricting server connectivity so the gateway is the only caller, or using private networking (L/azure/api-management/agent-365, 2026-09-24; A/admin/manage-byo-mcp-server, 2026-11-05). The caller identity the Tooling Gateway presents to BYO servers is not documented (CM Q14).
- **Sections:**
  - 25.1 Why a gateway denial is not sign-off: direct calls skip the gateway; BYO servers need public endpoints; block and delete do not revoke credentials (CM B1, B10).
  - 25.2 Server-side caller validation: refuse before parsing unless the caller is the gateway (audience, `azp` or `appid`, app roles); network restriction to the gateway; credentials only the gateway can obtain; 401 for a bad token, 403 for a missing scope or role (CM 3.4, Entra-protected MCP).
  - 25.3 Deployer-owned design: argument-level checks (which mailbox, which site), deny-by-default tool lists, static tool lists against changed tools, schema validation; the MCP evaluation report.
  - 25.4 The two-door test step by step (table below), with the evidence sheet.
  - 25.5 Applying the same test to other doors: GSA MCP firewall, Work IQ policy, Foundry `toolControls`, Copilot Studio data policies and advanced connector policies, custom proxies, the endpoint (Ch 30).
  - 25.6 Building and publishing servers: Azure Functions custom servers, APIM-fronted servers, the MCP management server, Copilot Studio MCP certification (FDY F21; CS F66; TOOLS F12).
  - 25.7 Re-run triggers: every API deployment, gateway change, tool change, product update (feeds Ch 46).
- **Procedures:** P25.1 (Day 0) Reference MCP server design with caller validation (pseudo-code, no copied sample code); P25.2 Lock the backend (private endpoint or IP restriction plus gateway-only credential); P25.3 Two-door test runbook and evidence sheet; P25.4 (Day 2) Re-run schedule.
- **Tests:**

| Test | Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|---|
| AT-25.1 **Two-door MCP acceptance** [C-ENF V1, C-ID T13, C-SEC V5, C-OPS V15] | A benign `tools/call` through the gateway succeeds and the server log shows execution with the gateway's correlation ID | Block the test server in `Agents` > `Tools` > `Registry` (or at the AI gateway); repeat the identical call | HTTP 403, code `AccessBlockedByGateway`, an `x-correlation-id`, and no server log line for that ID; check the body too, because a community report saw HTTP 200 with `ToolNotAvailable` for a whole-server block [community] | APIM or AI Gateway logs and Application Insights `requests`; MCP server log; `CloudAppEvents` `ExecuteToolByGateway` | Send the same `tools/call` to the server's own URL with an ordinary token the runtime can get without the gateway, with the correct audience: the server must refuse before parsing because the caller is not the gateway or lacks the app role. A 401 for a missing token or a refusal for the wrong audience proves nothing. Repeat against the naive server to show what failure looks like | Unblock, re-run the baseline; record the 30-day retention of `CloudAppEvents` and your log retention |
| AT-25.2 **Argument refusal** (deployer-owned) | An allowed argument (the test user's own mailbox or site) succeeds | Same tool with a disallowed argument (another mailbox or site) | The server refuses with its own error and log line | Server log | Same call through the gateway: the gateway passes it, proving the check must live in the server | None |
| AT-25.3 **Evidence correlation** [C-ENF V18] | Run AT-25.1 | Join the gateway correlation ID to `requests`, the token `oid`, `AgentsInfo.EntraAgentId`, `CloudAppEvents` and the Entra sign-in | Every join succeeds | Advanced hunting; Log Analytics | Each failed join is a finding for Appendix J | Note each store's window |

- **Diagrams and tables:** D25.1 the two doors with refusal points; D25.2 server-side validation order; T25.1 refusal reasons that prove something versus nothing; T25.2 door by applicable acceptance test.
- **Sources:** author's published MCP acceptance test; L/azure/api-management/agent-365 (2026-09-24); A/admin/manage-byo-mcp-server (2026-11-05); ENTRA F23; TOOLS F9-F12, F18-F20; FDY F21; CS F66; C-ENF 1.1, G1, G2, G19, G24, V1, V18; C-ID 6.1; CM B1-B3, B33, Q14; X-COM 8 [community].
- **Sources to fetch (not cached on 2026-12-03):** A/mcp-server-reference/calendar, `mail`, `onedrive`, `searchtools`, `sharepoint`, `teams`, `word`. They hold the tool names and scopes that the argument checks in 25.3 and AT-25.2 must name (for example, which mailbox or site a tool may touch). Microsoft calls these servers a legacy experience kept for testing and backward compatibility (A/tooling-servers-overview, 2026-11-18), so readers with existing agents still meet them.

#### Chapter 26. Runtime protection inside the agent harness (8 pp)

- **COs / path:** CO4, CO7 / Core with [Preview] scopes.
- **Purpose:** inspect planned tool calls, tool responses and prompts inside the agent runtime, and know when each control fails open.
- **Reader:** Security Administrator, maker lead, Foundry account owner.
- **Prerequisites:** Ch 11 (signals), 18 (exclusions need an Entra agent ID); Agent 365 licence for Defender agent features.
- **Status note:** Defender real-time protection GA for Agent 365 Tooling Servers, Preview for Foundry and Copilot Studio (tool invocations, standard harness); legacy Copilot Studio onboarding retires 2026-12-23 and its block settings do not migrate; Copilot Studio external threat detection Preview, 1-second timeout, allows by default on error; Foundry agent guardrails and tool points Preview (DEF2 F7-F8; CS F39-F40; FDY F36-F45).
- **Sections:**
  - 26.1 Defender real-time protection: `Default` audit rule, custom Block rules on named agents, four detection types, exclusions, `BehaviorInfo` and `BehaviorEntities` (DEF2 F7; TOOLS F16).
  - 26.2 **Deadline runbook 2026-12-23:** re-create Copilot Studio block rules before legacy onboarding retires; rules from before 2026-07-01 stopped blocking (DEF2 F8; CM 9.4).
  - 26.3 Prompt evidence collection for cloud agents (DEF2 F9).
  - 26.4 Copilot Studio: automatic security scan, runtime protection status, built-in prompt-attack blocking, external threat detection provider contract, error behaviour `Block the query` (CS F15-F16, F37-F40; CM B4).
  - 26.5 Foundry guardrails: risks by intervention point (including tool call and tool response), Prompt Shields and Spotlighting, Task Adherence, DefaultV2, third-party guardrails, streaming filter; limits for MCP tools and bring-your-own models (FDY F36-F43, F45).
  - 26.6 Human in the loop: Foundry `require_approval`, hosted-agent approvals, `toolControls` (FDY F29, F32).
  - 26.7 What no runtime control can do: undo a side effect already executed; why protection can lower alert counts [community] (X-COM 15.9).
- **Procedures:** P26.1 (Day 0) Real-time protection audit for 1-2 weeks, tune, then Block per agent; P26.2 External threat detection provider with `Block the query`; P26.3 Foundry guardrail set with tool-call and tool-response points.
- **Tests:** AT-26.1 **Real-time protection block** [C-ENF V4, C-SEC V8, C-DATA V14]: in Audit, the agent sends a harmless mail to an untrusted test domain; a behaviour is recorded and mail is sent | control: Block rule `Unsafe email domain` on that agent | expected: the tool call fails; the block behaviour names agent, user, tool and reason | look: `BehaviorInfo`, Defender | bypass leg: the same send through an ungoverned direct mail API is not stopped; record. AT-26.2 **Fail-closed provider** [C-ENF V11]: provider healthy, benign call allowed | provider unreachable with `Block the query` | call blocked | negative leg: default setting allows after about 1 second (CM B4). AT-26.3 **Guardrail at the tool response** [C-ENF V13]: a benign injection test string in a returned document stops the run with `content_filter_results` | negative leg: the same via an MCP tool, to document the coverage gap. AT-26.4 **Legacy migration check**: no Copilot Studio block depends on legacy onboarding (run before 2026-12-23).
- **Diagrams and tables:** D26.1 inspection points in the agent loop; T26.1 control by what it inspects, agent type, status and fail mode; T26.2 Foundry risk by intervention point.
- **Sources:** L/defender-xdr/security-for-ai/ai-agent-real-time-protection; L/defender-xdr/security-for-ai/transition-agent-security-to-agent-365; L/microsoft-copilot-studio/external-security-provider; L/azure/foundry/guardrails/guardrails-overview; DEF2 F7-F9; TOOLS F16; CS F15-F16, F37-F40; FDY F29, F32, F36-F45; C-ENF 2.2, G4-G6.

#### Chapter 27. Copilot Studio and Power Platform guardrails (9 pp)

- **COs / path:** CO3, CO4, CO5 / Core with [Preview] items.
- **Purpose:** fence low-code agents, the largest population in most tenants, with Power Platform controls.
- **Reader:** Power Platform Administrator, environment administrators.
- **Prerequisites:** Ch 12 (environments).
- **Status note:** PPAC agent settings Preview; connector endpoint filtering Preview; IP firewall for Copilot Studio Preview; multitenant channels Preview; legacy migration Preview (CS summary).
- **Sections:**
  - 27.1 Harnesses (standard, Microsoft Copilot, customer conversation) and their effects on identity, billing and features (CS F1).
  - 27.2 Data policies: connector groups, virtual connectors, action control, endpoint filtering, custom connectors (custom host pattern `*` blocked) (CS F24-F28; C-ENF G15).
  - 27.3 Advanced connector policies: default-deny allow list including whole MCP servers, no per-tool control; the rule-based API; re-evaluation in 1 to 24 hours (CS F29-F30).
  - 27.4 PPAC agent settings: channels, authentication, skills, knowledge sources (CS F31; SECOPS F22).
  - 27.5 Authentication: maker versus user credentials, OBO custom connectors, Direct Line secrets, channels including SharePoint and external channels, multitenant agents (CS F7-F14).
  - 27.6 Sharing limits, maker credential block, tenant isolation (CS F33-F35).
  - 27.7 Transcripts, image and URL display, privacy link (CS F36-F38).
  - 27.8 Network and keys: IP firewall (audit first; enforcement can break admin-center actions, C-OPS G20), outbound VNet, CMK, Customer Lockbox exclusions (CS F47-F49).
  - 27.9 Residency, cross-region generative AI and external models (CS F50-F51).
  - 27.10 Autonomous triggers and author credentials; quotas and limits; Copilot Managed Runtime routing (CS F44, F53-F54, F74; CORE F36).
  - 27.11 Admin APIs: quarantine, delete, reassign (CS F22-F23); Agent ID migration through PPAC Advisor (CS F5).
- **Procedures:** P27.1 (Day 0) Tenant and environment data policies; P27.2 Advanced connector policies in mixed mode; P27.3 Agent settings rules; P27.4 Network and CMK; P27.5 Channel approval.
- **Tests:** AT-27.1 **Data policy and ACP for an MCP connector** [C-ENF V10]: baseline call works in an allowed environment | move the connector to `Blocked` or off the allow list | expected: maker-time error, publish failure, then `DlpViolationError` `BlockedConnector` at runtime within 1-24 hours | bypass leg: a custom connector with a dynamic URL; record (C-ENF G15). AT-27.2 **Tenant isolation**: a cross-tenant connection is refused. AT-27.3 **IP firewall side effect**: with enforcement on, record whether admin-center `Block` still works (C-OPS G20).
- **Diagrams and tables:** T27.1 control by scope (tenant, environment group, environment, agent) and latency; D27.1 environment zoning; T27.2 controls by governance zone (personal, team, enterprise).
- **Sources:** L/microsoft-copilot-studio/govern-agents-identities-overview; L/power-platform/admin (data policies, ACP, Managed Environments); CS F1, F5, F7-F18, F22-F38, F41-F51, F53-F54, F74; SECOPS F22; CORE F36; C-ENF G10, G15; C-OPS G20.

#### Chapter 28. Foundry platform guardrails (7 pp)

- **COs / path:** CO3, CO4 / Core with [Preview] policies.
- **Purpose:** secure the Azure side of code-first agents: access, policy, network, hosting and data.
- **Reader:** Azure platform engineer, Foundry account owner.
- **Prerequisites:** Ch 13 (landing zone), 8 (opt-out decision).
- **Status note:** endpoint authorization `AgentBlueprint` Preview; Azure Policy for tools, kinds and images Preview (models GA); egress policy Preview (runtime GA); several Manage views Preview; agents created before 2026-10-23 16:00 UTC ignore Entra and Agent 365 block (CM B8).
- **Sections:**
  - 28.1 Foundry RBAC and the role rename; keyless access with `disableLocalAuth`; disabling preview features with custom roles (FDY F12-F15).
  - 28.2 Agent endpoint authorization schemes (`AzureRbac`, `AgentBlueprint`) (FDY F08).
  - 28.3 Azure Policy: approved tools and `toolControls` (`defaultAction: Deny`), model deployment policies, agent kinds and container images, custom definitions (FDY F32-F35).
  - 28.4 Network isolation: private endpoints, VNet injection (agent subnet sizing), managed VNet, network security perimeter, Application Gateway for on-premises, private CA (FDY F48-F53).
  - 28.5 Egress controls and Azure Policy egress governance (FDY F44).
  - 28.6 Hosted agents: runtime, deployment, `OtelWrite` and the Agent 365 endpoint (FDY F46-F47, F03).
  - 28.7 Data: BYO storage and Key Vault, CMK, Foundry IQ private retrieval, agent memory, web grounding kill switches, Claude hosting options (FDY F26-F28, F30, F55, F57).
  - 28.8 Availability governance by creation date; block, SoftDelete, HardDelete (FDY F10).
  - 28.9 Resilience: no built-in DR (FDY F58).
- **Procedures:** P28.1 (Day 0) Resource creation checklist (choices fixed at creation); P28.2 Keyless and RBAC baseline; P28.3 Policy assignments Audit then Deny; P28.4 Egress allow-list for hosted agents.
- **Tests:** AT-28.1 **Approved tools** [C-ENF V12]: saving an agent version with an unapproved MCP endpoint fails under Deny (allow 30 minutes); `toolControls` deny-by-default stops the run | look: Azure Policy compliance; Foundry. AT-28.2 **Egress deny**: a hosted agent reaches an allowed host and is denied a non-allowed host | record the evidence store (unclear).
- **Diagrams and tables:** D28.1 Foundry network topologies; T28.1 policy definitions and effects; T28.2 creation date by Block and Delete behaviour.
- **Sources:** L/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin; L/azure/foundry/agents/how-to/configure-agent-365-data-collection; FDY F03, F08, F10, F12-F15, F26-F28, F30, F32-F35, F44, F46-F58; CM B8.

---

### Part VII. Phase 6: Contain execution: network, endpoints and Cloud PCs (27 pages)

Phase gate: Part VI tool controls in place. Exit check: every agent that can run code or drive a desktop has a network path through a governed edge, a device-level control, and a recorded bypass list.

#### Chapter 29. Global Secure Access for agents and MCP traffic (9 pp)

- **COs / path:** CO4, CO5, CO6 / Core; most agent features [Preview].
- **Purpose:** put a network-level enforcement point under agents and MCP traffic that is independent of the agent runtime.
- **Reader:** network security engineer, Global Secure Access Administrator.
- **Prerequisites:** Ch 13 (GSA client on test devices); Ch 21.
- **Status note:** GSA agent traffic policies, MCP firewall, prompt-injection protection and AI agent visibility Preview; Copilot Studio GSA integration Preview; licence for agent use of Internet Access (unclear; outline question O3 in section 10) (ENTRA F48-F51; CS F52).
- **Sections:**
  - 29.1 Traffic forwarding profiles for agents: Copilot Studio agent traffic through Internet Access; endpoint agents through the client (CS F52; ENTRA F49).
  - 29.2 TLS inspection prerequisites and the certificate story on managed and unmanaged devices.
  - 29.3 MCP firewall: rule per server and tool; blocked call evidence with rule ID (ENTRA F50).
  - 29.4 Prompt-injection protection on the network edge (ENTRA F51).
  - 29.5 Web content filtering and the `Generative AI` category for agents and users.
  - 29.6 What the network cannot see: `stdio` MCP servers on the same host, pinned certificates, traffic from unmanaged devices, JSON-RPC batches, Microsoft-hosted agent egress; MCP firewall rules that silently fail to match [community] (CM B21). For Copilot Studio, the gateway misses orchestration, Bing, Dataverse and SQL knowledge, computer use and child agents, and old custom connectors bypass it until re-saved (CM B22).
  - 29.7 Logs: traffic logs with agent attribution; streaming to Sentinel (ENTRA F48; SECOPS F23).
- **Procedures:** P29.1 (Day 0) Forwarding profile for agent traffic; P29.2 TLS inspection pilot group; P29.3 MCP firewall rules (log then block); P29.4 Prompt-injection policy.
- **Tests:** AT-29.1 **MCP firewall** [C-ENF V8]: baseline a remote HTTP MCP call from a GSA-enrolled device succeeds | control: rule blocks that server or tool | expected: refusal at the client, a traffic log entry with the rule ID and agent attribution, no server log line | bypass leg: the same server as a local `stdio` process, or the device with the client off; record. AT-29.2 **Prompt-injection protection** [C-ENF V9]: a benign, clearly marked injection test string in an HTTP response is blocked and logged | negative leg: the same string in a TLS-pinned or non-inspected flow passes; record. AT-29.3 **Copilot Studio traffic through GSA**: an agent's web call appears in GSA traffic logs with the agent's identity (field name unclear).
- **Diagrams and tables:** D29.1 agent traffic paths with and without GSA; T29.1 network control by traffic type, inspection need and bypass.
- **Sources:** L/entra/global-secure-access (agent pages); ENTRA F48-F51; CS F52; SECOPS F23; C-ENF G7-G8, V8-V9; CM B14.

#### Chapter 30. Local agents on managed devices: Intune and Defender for Endpoint (9 pp)

- **COs / path:** CO1, CO4, CO6 / MDE discovery GA; Local Agents page [Frontier]; several controls [Preview].
- **Purpose:** govern coding agents and desktop AI tools that run as the user on the user's device.
- **Reader:** endpoint engineer, Intune Administrator, Security Operator.
- **Prerequisites:** Ch 13, 16.
- **Status note:** A/admin/agent-local (ms_date 2026-09-04) marks Local Agents Frontier preview; MDE agent detections need MDE P2; MDE runtime protection for local agents GA or Preview is a status conflict (CM Q9); the block capability for named local agents is described on one page and not another (unclear); WSL Preview (DISC F13, F15, F18, F21; EP 17-23).
- **Sections:**
  - 30.1 Threat model for local agents: user context, file system, shell, credential stores, local MCP servers, prompt injection from repositories.
  - 30.2 Intune: app control (WDAC and App Control for Business), configuration for supported agents (settings catalog where offered), properties catalog inventory (EP 17-20). The **`Local AI Agent Baseline - OpenClaw (Preview)`, Version 1** security baseline (L/intune/device-security/security-baselines/ref-openclaw-settings, ms_date 2026-05-29) configures Windows Subsystem for Linux settings and adds two outbound TCP block firewall rules for Node.js, `block nodejs in LOCALAPPDATA folder` (`%LOCALAPPDATA%\Programs\node\node.exe`) and `block nodejs in ProgramFiles folder` (`%ProgramFiles%\nodejs\node.exe`). Microsoft warns that it may not block every execution path and may also block other Node.js processes; pilot it and run the properties catalog `Local AI Agent` inventory first to find affected devices. A Node.js installed elsewhere (another path, a portable copy, a version manager) is not covered by these two path rules; AT-30.1's bypass leg records this.
  - 30.3 MDE: detections and the alert set for agent behaviour, attack surface reduction rules that apply, network protection, indicators (EP 21-23; DEF1 F16).
  - 30.4 The Local Agents page actions [Frontier] and the block capability; which role can press Block is unpublished (CM Q23) (DISC F13, F15, F21). **Detect-only versus blockable (table T30.1):** the Local Agents page lists 23 agents it can detect, and only 7 show `Blocking: Available` (A/admin/agent-local, ms_date 2026-09-04, re-read 2026-12-03). Blockable: `Gemini CLI` and six VS Code extensions (`VSCode Claude Code Extension`, `VSCode Cline Extension`, `VSCode Codex Extension`, `VSCode Gemini Code Assist Extension`, `VSCode GitHub Copilot Extension`, `VSCode Roo Code Extension`). Detect-only (16): `Antigravity CLI`, `Antigravity Desktop`, `Antigravity IDE`, `Claude Code`, `Codex CLI`, `Codex Desktop`, `Cursor`, `Devin Desktop`, `GitHub Copilot App`, `GitHub Copilot CLI`, `Junie CLI`, `Kiro CLI`, `Kiro IDE`, `Microsoft Scout`, `Warp`, `Windsurf`. The two block mechanisms differ: VS Code extensions are blocked through a VS Code extension policy (the allowed-extensions list); `Gemini CLI` is blocked as a Node.js run type, which also blocks OpenClaw, QClaw and Claw/Nanobot, and unblocking any one unblocks all of them. Detection and blocking apply only to Intune-managed Windows devices; GSA fills the user and traffic fields. For a detect-only agent the reader's options are App Control (30.2), the OpenClaw baseline where the agent runs on Node.js, MDE indicators (30.3) or the announced controls in 30.8. A community post shows a `Block agent` action for Claude Code after Ignite (anoopcnair.com, [community], unverified); the book follows the Learn table until it changes.
  - 30.5 Identity for local agents: CIMD and Entra sign-in [Preview] (ENTRA F26).
  - 30.6 Developer experience trade-offs: allow-lists by agent, by version, by repository. The Frontier local-agent Block acts on `node.exe` at two paths shared by several agents, targets all Intune-enrolled Windows devices and takes 15 minutes to 8 hours (CM B19); MDE runtime protection is Windows only and misses certificate-pinned or HTTP/3 traffic (CM B20).
  - 30.7 macOS and Linux specifics; WSL.
  - 30.8 [Preview, status conflicting] Box **"Announced, not on Learn as of 2026-12-03": Microsoft Execution Containers (MXC) and Intune agent containment.** Learn mentions MXC only indirectly, as the required isolated runtime for the Microsoft 365 Resources for Agents preview (L/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents, 2026-11-25). The Agent 365 Ignite blog (updated 2026-12-02, re-read 2026-12-03) says Intune policies set the file and network boundaries that MXC enforces on Windows for approved agents, outside the agent's control, under "local and shadow agent governance", which it calls preview. Earlier research notes (brief S38-S40, not re-read here) record MXC itself as GA on 2026-10-07 (Windows Developer Blog), Intune agent containment as "Private Preview" in a 2026-11-17 Windows Developer Blog heading but "rolling out" or preview in Intune and Book of News material, initial coverage for GitHub Copilot CLI and Codex CLI, activity reports only from Windows process containers, and a MicroVM backend that is experimental. Containment applies only to agents that adopt MXC, and a consultancy post argues that process containment is weaker isolation than a VM (bighatgroup.com, 2026-11-25, [community]). The book treats it as pilot-only until a Learn page exists (question O25).
  - 30.9 Device compliance for prohibited agents (in development on Learn): see the box in Ch 21.4; it pairs the detect-only list in 30.4 with a Conditional Access consequence for the user's device.
- **Procedures:** P30.1 (Day 0) Local-agent policy decision record (allow, allow with controls, block), filled per agent from T30.1; P30.2 App Control policy for a named agent (lab first); P30.3 MDE detections validation; P30.4 Developer exceptions process; P30.5 OpenClaw baseline pilot (properties catalog inventory first, then a pilot ring, then collateral-impact review of other Node.js tools).
- **Tests:** AT-30.1 **Local agent block** [C-DISC V7, C-ENF V15]: lab-only; an allowed agent runs; a named blocked agent (for example a test instance of an open-source agent) is refused at launch | expected: block event on the device and in Defender | bypass leg: a renamed or portable copy; record whether the block holds (hash, publisher or path rule); for the Node.js block, a `node.exe` outside the two baseline paths | negative leg: pick one detect-only agent from T30.1 (for example `Claude Code`) and confirm the page offers no `Block agent` action; record the compensating control used instead. AT-30.2 **MDE benign detection test** [C-SEC V9]: run the documented benign test prompt (GUID `8693b6b4-faa2-48a4-8a63-cebea53b662b`, per the Defender test guidance; re-verify before use) | expected: the documented test alert within the stated window | look: Defender incidents; `AlertInfo`. AT-30.3 **Passive mode negative**: the same test on a passive-mode device creates no detection; record.
- **Diagrams and tables:** D30.1 local agent attack surface; T30.1 control by agent, OS, licence and status, with one row for each of the 23 agents on A/admin/agent-local and columns for detection, Local Agents block (7 `Available`, 16 `Not Available`), block mechanism (VS Code extension policy or Node.js run type), OpenClaw baseline coverage, App Control and MDE runtime protection; T30.2 decision matrix (allow, allow with controls, block).
- **Sources:** A/admin/agent-local (2026-09-04, re-read 2026-12-03); L/intune/device-security/security-baselines/ref-openclaw-settings (2026-05-29); L/intune/whats-new/in-development (2026-11-30); L/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents (2026-11-25); L/defender-endpoint (local AI agent pages); L/intune (app control and properties catalog); DISC F13, F15, F18, F21; EP 17-23; DEF1 F16, F18; ENTRA F26; Agent 365 Ignite 2026 blog (techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753, updated 2026-12-02); brief S38-S40 leads (Windows Developer Blog 2026-10-07 and 2026-11-17; Book of News); X-COM 7 [community]; anoopcnair.com/40-local-ai-agents-in-microsoft-365-admin [community]; bighatgroup.com/blog/govern-local-ai-agents-intune-defender-mxc-ignite-2026 [community].

#### Chapter 31. Windows 365 for Agents and computer use (9 pp)

- **COs / path:** CO2, CO4, CO8 / Windows 365 for Agents [Preview or Frontier per page]; computer use in Copilot Studio [Preview].
- **Purpose:** give agents that drive a desktop a governed, observable and isolated place to do it.
- **Reader:** Windows 365 administrator, endpoint engineer, maker lead.
- **Prerequisites:** Ch 18, 21; `CloudPC.ReadWrite.All` for automation.
- **Status note:** Windows 365 for Agents and Cloud PC pools for agents Preview; computer use in Copilot Studio Preview with hosted machines; CA for Windows 365 for Agents labelled GA in an Entra blog but Preview on Learn (conflict); billing gate on the pay-as-you-go plan (EP 1-15; CS F55-F59; DEV F42).
- **Sections:**
  - 31.1 Architecture: Cloud PC pools, agent sessions, identity of the session (EP 1-3).
  - 31.2 Licensing and billing: per-hour metering, billing policy gate, Copilot Credits for computer use (EP 4; CS F58; Ch 44).
  - 31.3 Images, apps and hardening of agent Cloud PCs (EP 5-7).
  - 31.4 Conditional Access for agent sessions; `Agent execution environments (Preview)` (EP 8; ENTRA F35).
  - 31.5 Session hygiene: reset between runs, credential vaulting, no persistent user profiles (EP 9-11).
  - 31.6 Observability: session recording options, `CUAOperation` audit, Defender on the Cloud PC (EP 12-15; CS F59).
  - 31.7 Computer use in Copilot Studio: hosted versus your own machines, allowed websites and apps, credentials, human supervision (CS F55-F59).
  - 31.8 Foundry computer use tool and browser automation (FDY F31; DEV F42).
- **Procedures:** P31.1 (Day 0) Pool creation with hardened image; P31.2 CA policy for agent sessions; P31.3 Computer-use allow-lists; P31.4 (Day 1) Session evidence review.
- **Tests:** AT-31.1 **Session identity** [C-ID T15]: a session sign-in shows the agent user and the execution environment condition | negative leg: CA policy without the condition does not apply; record. AT-31.2 **Billing gate** [C-OPS V17]: with no billing policy, provisioning is refused with the documented message; with one, it succeeds. AT-31.3 **Website allow-list**: computer use opens an allowed site and is refused on a non-allowed site; `CUAOperation` records both. AT-31.4 **Session reset**: a file written in run 1 is absent in run 2.
- **Diagrams and tables:** D31.1 Cloud PC agent session lifecycle; T31.1 computer-use options by isolation, identity and evidence.
- **Sources:** L/windows-365/agents (overview and admin pages); EP 1-15; CS F55-F59; FDY F31; DEV F42; ENTRA F35; C-ID T15; C-OPS V17.

---

### Part VIII. Phase 7: Protect data and keep records (31 pages)

Phase gate: identities and tools constrained. Exit check: agents are inside the same data protection as people, plus agent-specific controls, with known gaps recorded.

#### Chapter 32. Oversharing and access readiness (8 pp)

- **COs / path:** CO5 / Core for SharePoint Advanced Management with Copilot licences; agent insights [Preview].
- **Purpose:** reduce what any agent can reach before agents multiply.
- **Reader:** SharePoint Administrator, data owners, Purview administrator.
- **Prerequisites:** Ch 12.
- **Status note:** Restricted Access Control and Restricted Content Discovery GA; SharePoint agent insights Preview; data access governance reports GA (IDD F10, F15-F24; M365 F3).
- **Sections:**
  - 32.1 Agents see what their identity sees: delegated, own-identity and app-only cases (IDD F10).
  - 32.2 Data access governance reports and oversharing assessments (IDD F15-F17).
  - 32.3 Restricted Access Control and Restricted Content Discovery (IDD F18-F19).
  - 32.4 Site lifecycle, inactive sites, ownership attestation (IDD F20-F21).
  - 32.5 SharePoint agent insights and SharePoint agents (IDD F22-F24).
  - 32.6 Agent users and OneDrive: what a new agent user can reach on day 1 (IDD F12-F14).
  - 32.7 Foundry IQ and knowledge sources: index-level permissions (FDY F27).
  - 32.8 Copilot Studio knowledge sources and SharePoint permissions (CS F63-F64).
- **Procedures:** P32.1 (Day 0) Oversharing assessment and remediation backlog; P32.2 RAC for high-risk sites; P32.3 RCD for sites that must not ground agents.
- **Tests:** AT-32.1 **RAC** [C-DATA V7]: a user outside the RAC group cannot open the site and an agent acting for that user returns no content from it. AT-32.2 **RCD** [C-DATA V8]: content from an RCD site is not returned by Copilot or an agent grounding on tenant search, but remains reachable by direct link to members. AT-32.3 **Agent insights** [C-DATA V9]: a new SharePoint agent appears in the report within the stated window.
- **Diagrams and tables:** D32.1 identity-to-content reach; T32.1 control by what it hides and from whom.
- **Sources:** L/sharepoint (Advanced Management pages); IDD F10, F12-F24; M365 F3; FDY F27; CS F63-F64; C-DATA 2.

#### Chapter 33. Purview for agents: DSPM for AI, DLP, labels and Insider Risk (11 pp)

- **COs / path:** CO5, CO6 / mixed; agent-specific DLP and IRM indicators [Preview].
- **Purpose:** apply Purview to agent prompts, responses and actions, and know which agent types are covered.
- **Reader:** Purview administrator, Compliance Administrator, Insider Risk analyst.
- **Prerequisites:** Ch 11 (audit), 12; Ch 29 for network DLP (33.4a).
- **Status note:** DSPM for AI GA with agent views Preview; DLP for Microsoft 365 Copilot and agents GA for some locations, Preview for others; IRM risky AI usage and agent indicators Preview; labels honoured by Copilot GA; Purview SDK and Foundry integration Preview (PV F1, F9-F22, F36-F37; DEV F29).
- **Sections:**
  - 33.1 DSPM for AI: one-click policies, agent views, the `AI observability` page and its scope (PV F1-F2).
  - 33.2 Sensitivity labels and encryption: what agents honour, `EXTRACT` usage rights, label inheritance on generated content (PV F9-F12).
  - 33.3 DLP: the Microsoft 365 Copilot and agents location; prompts with sensitive information; label-based exclusion of files from grounding; agent tool-call DLP via tool threat protection (PV F13-F17; TOOLS F15).
  - 33.4 Endpoint DLP and browser DLP for consumer AI (PV F18-F19).
  - 33.4a Network DLP for AI traffic (Purview network data security; status mixed: the scenario page says some features are in preview, the Azure Firewall integration is Preview, and the GSA integration carries no label on these pages, so unclear) (L/purview/dlp-network-data-security-learn and L/purview/dlp-create-policy-ai-network-data-security, both ms_date 2026-11-23). Purview classifies traffic that a SASE, firewall or secure browser sends it, and can block four activities: `Text sent to or shared with cloud or AI app`, `File uploaded to or shared with cloud or AI app`, `Text received from cloud or AI app`, `File downloaded from cloud or AI app`. Policy path: `Data loss prevention` > `Policies` > `+ Create policy` > `Inline web traffic`, scoped with the adaptive app scope `All unmanaged AI apps`, enforced at `Network and non-Microsoft secure browsers`, action `Restrict browser and network activities`. Licence with GSA: Microsoft 365 E7, or Purview E5 plus Entra Internet Access; pay-as-you-go is needed only for non-Microsoft providers. Timing: up to 24 hours after integration for policies to reach the network service, then up to 30 minutes for a request to appear in audit and Activity explorer. B2B guest users are not covered. **Dependency on Ch 29:** with GSA this works only on traffic that GSA forwards and can read, so the network blind spots in 29.6 are also DLP blind spots; the GSA content-policy page it depends on ("Create a content policy to filter network content") is not cached and its TLS inspection prerequisite must be confirmed before drafting. Whether it inspects traffic from local coding agents and other agent processes, rather than browsers and AI apps used by people, is not stated (unclear, question O22); AT-33.7 tests it.
  - 33.5 Insider Risk Management: risky AI usage, agent indicators, agent as subject (PV F20-F22).
  - 33.6 Communication Compliance for AI interactions (PV F36-F37).
  - 33.7 Third-party and custom agents: the Purview SDK, Foundry Purview integration, `Microsoft.Purview` processing (DEV F29; FDY F54).
  - 33.8 Coverage matrix: which controls reach which agent type (CM 8.1 strip). Known gaps: DLP for agent instances documents only agent-to-human traffic, not agent-to-tool or agent-to-agent (CM B14, Q13); Purview for Foundry and SDK agents enforces only with user context, app-only is audit-only (CM B15); label inheritance for output described differently across pages (CM B16, Q11); Microsoft's own Responsible AI FAQ says files or chats shared with an agent can surface in its answers to any user regardless of permissions or sensitivity label, a stated limitation (A/admin/responsible-ai-faq, 2026-05-01; Ch 48.6).
- **Procedures:** P33.1 (Day 0) DSPM for AI one-click policies in audit; P33.2 DLP for Copilot and agents (simulation then enforce); P33.3 IRM agent indicators; P33.4 Purview SDK integration for a custom agent.
- **Tests:** AT-33.1 **DLP on prompts** [C-DATA V2]: a prompt with a test sensitive-information pattern is blocked or warned and recorded | look: DLP alerts, Activity explorer. AT-33.2 **Labelled file excluded** [C-DATA V3]: a file with the excluded label is not used for grounding | negative leg: an unlabelled copy is. AT-33.3 **Label inheritance** [C-DATA V4]. AT-33.4 **IRM indicator** [C-DATA V5]: a benign sequence of risky AI usage produces an indicator for the test user. AT-33.5 **Custom agent via SDK** [C-DATA V6, V16]: prompts from a custom agent appear in DSPM for AI and Activity explorer. AT-33.6 **Tool call DLP** [C-DATA V17, C-ENF V16]: tool threat protection with Purview blocks a test sensitive-information pattern in tool arguments (delegated only). AT-33.7 **Network DLP on AI traffic** [Preview items]: baseline a harmless prompt to an unsanctioned generative AI web app from a GSA-enrolled lab device succeeds and appears in Activity explorer | control: the `Inline web traffic` policy blocking `Text sent to or shared with cloud or AI app` for the lab group, after the 24-hour distribution window | expected: the prompt with the lab's test pattern is blocked, a DLP alert fires, and the event reaches audit within about 30 minutes | look: DLP alerts, Activity explorer, GSA traffic logs | bypass leg: the same text from a local CLI agent on the same device, and from the device with the GSA client off or TLS inspection bypassed; record which are seen | restore: policy to audit, re-run the baseline.
- **Diagrams and tables:** T33.1 Purview control by agent type (coverage strip, now with a network DLP row); D33.1 prompt, grounding, response and action inspection points (adds the network inspection point from Ch 29).
- **Sources:** L/purview/ai-microsoft-purview; L/purview/dlp-microsoft365-copilot-location-learn-about; L/purview/dlp-network-data-security-learn (2026-11-23); L/purview/dlp-create-policy-ai-network-data-security (2026-11-23); PV F1-F22, F36-F37; DEV F29; FDY F54; TOOLS F15; C-DATA 3.

#### Chapter 34. Audit, retention and eDiscovery for agent activity (6 pp)

- **COs / path:** CO8 / Core.
- **Purpose:** prove what agents did, keep it for the right time and find it in an investigation.
- **Reader:** Compliance Administrator, eDiscovery Manager, auditor.
- **Prerequisites:** Ch 11.
- **Status note:** audit for Copilot and AI applications GA; agent-specific record types partly undocumented; retention for AI interactions GA; eDiscovery of agent interactions GA with gaps for third-party agents (PV F2-F8, F23-F26, F43-F44, F46).
- **Sections:**
  - 34.1 Audit record types for Copilot, agents and AI apps (`CopilotInteraction`, `AIAppInteraction`, Agent 365 operations) and the gaps: many admin actions have no named audit operation (PV F3-F5; CM B32, Q17); retention decay, 30 days in observability stores versus 180 days in Audit Standard (CM B23).
  - 34.2 Audit retention by licence; pay-as-you-go audit for non-Microsoft AI (PV F6-F8).
  - 34.3 Retention policies for AI interactions (PV F23-F24).
  - 34.4 eDiscovery: collecting agent interactions; agent users' mailboxes (PV F25-F26, F43-F44).
  - 34.5 Legal hold and agent deletion: what happens to evidence when an agent user is purged (PV F46; IDD F4).
- **Procedures:** P34.1 Audit search recipes per agent type; P34.2 Retention policy for AI interactions; P34.3 eDiscovery case template for an agent incident.
- **Tests:** AT-34.1 **Audit completeness** [C-DATA V12]: a scripted set of agent actions produces audit records for each documented operation | record missing operations. AT-34.2 **Hold survives deletion** [C-DATA V13]: content of an agent user on hold remains searchable after the agent is deleted.
- **Diagrams and tables:** T34.1 evidence store by retention and licence (shared with Ch 11).
- **Sources:** L/purview/audit-copilot; L/purview/retention-policies-copilot; PV F2-F8, F23-F26, F43-F44, F46; C-DATA 4.

#### Chapter 35. Data residency, sovereignty, privacy and subject rights (6 pp)

- **COs / path:** CO5, CO8 / mixed.
- **Purpose:** answer where agent data lives and how to honour privacy duties for agent-generated data.
- **Reader:** privacy officer, Data Protection Officer, compliance lead.
- **Prerequisites:** Ch 8 (decisions), 34.
- **Status note:** the Agent 365 observability residency page is current (A/admin/data-residency-protection-compliance, ms_date 2026-10-20; Azure-agent variant ms_date 2026-10-07) and is the only Agent 365 residency statement; registry and audit storage regions are not stated anywhere; Copilot Studio cross-region generative AI setting GA; Foundry data opt-out per resource; Purview `purgeData` Preview (DEV F37; PV F27-F35; CS F36-F38, F79, F83-F85; FDY F54-F56). Page budget: proposed +1 pp for 35.7 (part total not yet re-balanced).
- **Sections:**
  - 35.1 Where Agent 365 data is stored: registry, telemetry, audit (CORE F26). What Microsoft states, for the **observability** store only: customer content (prompts and responses included) is stored in the tenant's default geography, set by the country chosen when the Entra tenant was created; in limited cases service-generated data used for metrics and analytics (agent and tool identifiers, per the Azure-agent page) is replicated to the EU for EU-based tenants and to the United States for every other tenant, so some APAC tenants can have that data outside their home geography; Agent 365 honours EU Data Boundary commitments; Advanced Data Residency (ADR) is **not** supported; observability data is kept 30 days, then deleted; for third-party agents nothing is stored before a trial or licence plus acceptance of the Agent 365 Terms of Use, and for tenants in ten listed countries (Austria, Chile, Denmark, Indonesia, Israel, Malaysia, Mexico, Qatar, Spain, Taiwan) Agent 365 stores data only after that point; Agent 365 is not yet a Core Online Service under the Product Terms (A/admin/data-residency-protection-compliance, 2026-10-20; A/admin/data-residency-protection-compliance-azure-agents, 2026-10-07). Observability data from Azure-hosted agents follows Agent 365 residency, not the Azure region the agent runs in (same Azure-agent page). Registry, Agent Map metadata and the Purview audit copy: storage region not documented (re-scoped O5).
  - 35.2 Cross-region processing: Copilot Studio, Foundry, Anthropic models as subprocessors (CS F50-F51, F79; FDY F55-F56). Add the observability-sharing controls per platform: Foundry has its own setting, Copilot Studio uses the Power Platform cross-region data movement control (A/admin/data-residency-protection-compliance-azure-agents, 2026-10-07; L/power-platform/admin/geographical-availability-copilot, 2026-11-10). Note for government tenants: Foundry Grounding with Bing sends data outside the Azure compliance and Geo boundary, is not covered by the DPA and waives GCC sovereignty and screened-support commitments (L/azure/foundry/agents/how-to/tools/web-overview, 2026-10-31).
  - 35.3 Privacy statements, transparency notes and records of processing (CS F83-F85).
  - 35.4 Subject rights for agent data: search, export, delete; `purgeData` (PV F27-F31; DEV F37).
  - 35.5 Customer Lockbox, CMK and exclusions (PV F32-F35).
  - 35.6 Telemetry content: prompts and outputs in spans; redaction (SECOPS F24). Agent activity sync to Azure Monitor [Preview] (Ch 11.7) copies traces into the customer's own Application Insights resource: when an agent reports user identity, the copy includes `user.id` and `user.email`; the data lives in the region of the Application Insights resource and Log Analytics workspace, and is kept for the customer's retention period, not Agent 365's 30 days (A/admin/sync-agent-activity-azure-monitor, ms_date 2026-11-17). The customer becomes the controller of a new long-lived store of personal data: add it to the records of processing, restrict access to the resource, include it in subject-rights searches (35.4) and note that Purview `purgeData` does not reach it (the book's inference; Microsoft is silent).
  - 35.7 **Multi-Geo, EU Data Boundary and ADR together (new).** Multi-Geo covers Exchange Online, SharePoint and OneDrive, Teams, and Microsoft 365 Copilot and Copilot Chat; Copilot interaction content follows the interacting user's Preferred Data Location (PDL), falling back to the primary provisioned geography (L/microsoft-365/enterprise/microsoft-365-multi-geo, 2026-10-08; L/microsoft-365/enterprise/m365-dr-service-copilot-offerings, 2026-10-08). Agent 365 is not in the Multi-Geo service list and its own page names only the default geography, so the book must not claim satellite-geography storage for agent observability, registry or audit data (open question O11). Trap to state plainly: a tenant that has bought or used Multi-Geo is out of EU Data Boundary scope even if it is in the EU or EFTA (L/microsoft-365/enterprise/m365-dr-data-location-faq, 2026-10-08; Multi-Geo overview, same date), so Agent 365's "honours EUDB" statement does not help such a tenant; ADR is not available for Agent 365 at all.
- **Procedures:** P35.1 Residency register per agent class (one row per store: observability, registry, audit, Copilot interaction content, Foundry and Copilot Studio runtime; columns: stated location, source URL and ms_date, "not documented" where silent); P35.2 Subject-rights runbook including agent data; P35.3 Telemetry redaction review; P35.4 **Residency evidence check (new):** read the tenant's default geography and EUDB status on the admin center Data Location card, record whether Multi-Geo or ADR is purchased, and for Multi-Geo tenants record that Agent 365 data is assumed to stay in the default geography until Microsoft states otherwise (O11).
- **Tests:** AT-35.1 **Subject-rights search** [C-DATA V1, V10]: a test user's agent interactions are found and exported. AT-35.2 **Purge** [C-DATA V11]: `purgeData` returns HTTP 202 and the content is gone after the stated window; record what remains in telemetry stores. AT-35.3 **Observability retention** [documented by Microsoft; lab-observable]: record the date of a lab agent's first trace in Agent 365 activity views and check after 31 days which trace-level details are gone and which aggregates remain (time-bound; schedule at lab start; Microsoft states only the 30-day deletion). Multi-Geo placement is not lab-testable (no Multi-Geo licence; see 11.4).
- **Diagrams and tables:** T35.1 data category by store, region and retention (observability row filled from the residency page; registry and audit rows "not documented"); T35.2 EUDB, Multi-Geo and ADR interaction matrix for Agent 365 versus Microsoft 365 Copilot; D35.1 data flow for a cross-region model call.
- **Sources:** L/microsoft-365/enterprise/eu-data-boundary; A/admin/data-residency-protection-compliance; A/admin/data-residency-protection-compliance-azure-agents; L/microsoft-365/enterprise/microsoft-365-multi-geo; L/microsoft-365/enterprise/m365-dr-service-copilot-offerings; L/microsoft-365/enterprise/m365-dr-data-location-faq; L/power-platform/admin/geographical-availability-copilot; L/azure/foundry/agents/how-to/tools/web-overview; PV F27-F35; CS F36-F38, F50-F51, F79, F83-F85; FDY F54-F56; DEV F37; SECOPS F24; C-DATA 5; A/admin/sync-agent-activity-azure-monitor (2026-11-17).

---

### Part IX. Phase 8: Detect and respond (43 pages)

Phase gate: evidence pipeline and controls live. Exit check: a detection fires for each documented agent threat class in the lab, and containment drills meet their target times.

#### Chapter 36. Agent telemetry: OpenTelemetry, `AgentsInfo` and the cross-store join (8 pp)

- **COs / path:** CO6, CO8 / Core; some tables [Preview].
- **Purpose:** collect agent traces and inventory snapshots and join them to identity and gateway evidence.
- **Reader:** SOC engineer, observability engineer, developer.
- **Prerequisites:** Ch 11, 20.
- **Status note:** Agent 365 observability (OpenTelemetry) GA for SDK agents; Foundry tracing to Agent 365 Preview; `AgentsInfo` Preview in advanced hunting; Copilot Studio telemetry to Application Insights GA (DEV F21-F28; FDY F02-F03, F67-F73; SECOPS F1-F3; CS F76-F77).
- **Sections:**
  - 36.1 The trace model: invoke agent, inference, tool execution spans; gen_ai semantic conventions; span names changed in SDK 2.0 (DEV F21-F25).
  - 36.2 Where telemetry lands: Agent 365 exporter, Defender, Application Insights; retention (DEV F26-F28; CORE F15, F27). Agent activity sync to Azure Monitor [Preview] (CORE F27; set-up in Ch 11.7) is how traces from the Agent 365 store reach `OTelSpans`, `OTelEvents` and `OTelResources` in the customer's workspace; signals include `gen_ai.agent.name`, `gen_ai.conversation.id`, `gen_ai.request.model`, token counts, `execute_tool` spans with `gen_ai.tool.name`, and error fields (A/admin/sync-agent-activity-azure-monitor, ms_date 2026-11-17). Dashboards: Azure Managed Grafana with `Monitoring Reader`.
  - 36.3 `AgentsInfo` and the agent tables in advanced hunting (SECOPS F1-F3).
  - 36.4 Foundry tracing, evaluation and monitoring dashboards (FDY F67-F73).
  - 36.5 Copilot Studio telemetry (CS F76-F77).
  - 36.6 The join spine: agent identity object ID, blueprint appId, correlation IDs, `oid`, conversation ID (Ch 3); identifier pitfalls (CM B31, Q7, Q8).
  - 36.7 Silent loss of visibility: uninstrumented custom agents produce no evidence (CM B34); a licence lapse stops telemetry with `tenant_not_licensed` and no alert (CM B35); ingestion-health alerts.
- **Procedures:** P36.1 Exporter configuration for SDK agents; P36.2 Foundry to Agent 365 data collection; P36.3 Saved hunting queries for the join.
- **Tests:** AT-36.1 **Trace arrives** [C-SEC V0]: one agent run produces the three span types with the agent ID. AT-36.2 **`AgentsInfo` row** [C-SEC V1]: every pilot agent has a current row. AT-36.3 **Cross-store join** [C-SEC V2]: a single run joins across trace, sign-in, gateway and `CloudAppEvents` by the spine keys; each failed join is recorded.
- **Diagrams and tables:** D36.1 telemetry paths by agent type; T36.1 join keys by store; T36.2 span names old and new.
- **Sources:** A/developer/observability (not cached on 2026-12-03; to fetch); A/admin/monitor-agents (not cached; to fetch); A/admin/sync-agent-activity-azure-monitor (2026-11-17); L/defender-xdr/advanced-hunting-agentsinfo-table; DEV F21-F28; FDY F02-F03, F67-F73; SECOPS F1-F3; CS F76-F77; CORE F15, F27; C-SEC 2.

#### Chapter 37. Defender for agents: alerts, posture and attack paths (9 pp)

- **COs / path:** CO6 / Core with [Preview] items.
- **Purpose:** use Defender detections and posture for agents and tune them.
- **Reader:** SOC analyst, Security Administrator.
- **Prerequisites:** Ch 11, 26, 36.
- **Status note:** Defender XDR agent threat detection Preview (Foundry agents covered only once published); MDE runtime protection alerts Preview; agent posture and attack paths Preview (not in GCC, where only discovery and inventory are supported); Defender for Cloud threat protection for AI services (Defender for AI Services) GA, while threat protection for Foundry-built agents has been Preview since February 2026 with no GA entry in the release notes up to November 2026; since 2026-07-01 Copilot Studio and Foundry agent security needs an Agent 365 licence (DEF1 F1-F14; DEF2 F3-F6, F10-F13; L/defender-xdr/security-for-ai/ai-agent-detection-protection, 2026-08-07; L/defender-xdr/security-for-ai/ai-agent-inventory, 2026-11-03; L/azure/defender-for-cloud/ai-threat-protection; L/azure/defender-for-cloud/release-notes).
- **Sections:**
  - 37.1 Alert catalogue for agents: jailbreak, prompt injection, credential theft, data exfiltration, anomalous tool use (DEF1 F1-F6).
  - 37.2 Defender for Cloud AI threat protection for Foundry Models such as Azure OpenAI (DEF1 F7-F10): GA; 30-day free trial capped at 75 billion scanned tokens (billing starts early if the cap is reached); only text tokens are scanned; enabling it needs `Owner` at subscription scope per the overview page but `Owner` or `Contributor` per the enablement page (test `Contributor` first); `UserSecurityContext` enrichment works only for direct Azure OpenAI calls and silently ignores misspelled fields (L/azure/defender-for-cloud/ai-threat-protection; L/azure/defender-for-cloud/ai-onboarding; L/azure/defender-for-cloud/gain-end-user-context-ai). Foundry agent alerts in Defender for AI Services were replaced on 2026-07-01 by Agent 365 observability-based detections (L/defender-xdr/security-for-ai/transition-agent-security-to-agent-365, 2026-06-02).
  - 37.3 Agent posture, recommendations and attack paths (DEF2 F3-F6). Name the engine: attack paths and the attack surface graph for agents come from **Microsoft Security Exposure Management** in the Defender portal. To see the graph for discovered local agents, a Defender unified RBAC role needs `Security posture` > `Posture management` > `Exposure Management (Read)` with `Microsoft Security Exposure Management` as a data source, in addition to `Security data basics (Read)` with the `Security for AI` data source (L/defender-endpoint/discover-local-ai-agents, ms_date 2026-11-02). Defender's Agent 365 privacy page lists Exposure Management among the products Defender shares agent data with (L/defender-xdr/security-for-ai/privacy-defender-agent-365, ms_date 2026-05-03). Posture risk levels and the `Indirect Prompt Injection Exposure` indicator: L/defender-xdr/security-for-ai/ai-agent-risk-assessment (ms_date 2026-10-26). Hunting on the exposure graph uses `ExposureGraphNodes`; that table page (ms_date 2025-03-28) still labels Exposure Management public preview, and it does not say whether agent nodes appear there (both unclear; re-check and test in the lab).
  - 37.4 Incident correlation across agent, user, device and cloud entities (DEF2 F10).
  - 37.5 Licensing for Defender agent features (DEF2 F11-F12; Ch 7).
  - 37.6 The Agent 365 transition: what moved from Defender to Agent 365 and the dates (DEF2 F13; CORE F4).
  - 37.7 Copilot Studio and Foundry alert integration (CS F15-F16; FDY F65).
  - 37.8 [Preview] Box **"Announced, not on Learn as of 2026-12-03": Dynamic Agent Risk.** The Agent 365 Ignite blog (updated 2026-12-02, re-read 2026-12-03) describes one risk level per agent that updates as the agent acts, is targeted, or gets code or model updates; it shows in the Agent 365 registry and in Defender, Entra and Purview, and is "now in preview, and in expanded limited preview within Microsoft Perception". Learn names it only in passing: the Resources for Agents service description lists "Microsoft Defender XDR and Dynamic Agent Risk" as highly recommended controls (2026-11-25), and Entra's Dynamic permissions overview (Preview, 2026-11-19) says that capability is augmented by dynamic agent risk. Earlier research notes (brief S54, not re-read here) say Purview calls it the "Unified Agent Risk score" and the Book of News adds Intune as a surface. How it relates to the Defender posture risk level (37.3), ID Protection agent risk and the Conditional Access `Agent risk (Preview)` condition (Ch 21) is not documented (unclear, question O26). The book does not build procedures on it until a Learn page exists.
  - 37.9 Agent mailboxes and Defender for Office 365: Microsoft says Defender for Office 365 and Defender for Cloud Apps protect the Exchange and OneDrive workspaces of agents provisioned through Resources for Agents (Ch 22.4a; Frontier public preview). Hunt for mail to agent mailboxes from new external senders and for mailbox rules created on agent users (hunt H8 in Ch 38); which email alerts carry the agent entity is unpublished (unclear).
- **Procedures:** P37.1 Alert tuning and suppression for agents; P37.2 Attack-path review cadence in Exposure Management, with the role in 37.3 (the book suggests monthly; author's recommendation).
- **Tests:** AT-37.1 **Jailbreak alert** [DEF1 F1]: a benign, documented jailbreak test prompt against a lab Foundry deployment produces the alert with the agent entity; for the Defender XDR agent alert, use a published Foundry agent, because unpublished and playground-only Foundry agents are not covered (L/defender-xdr/security-for-ai/ai-agent-detection-protection, 2026-08-07). AT-37.2 **Inventory parity** [C-SEC V4]: shared with AT-17.3. AT-37.3 **Data exposure alert** [C-DATA V20]: a lab-only exfiltration simulation raises the expected alert or is recorded as a gap.
- **Diagrams and tables:** T37.1 alert by source, status and licence; D37.1 agent entity in the incident graph.
- **Sources:** L/defender-xdr/security-for-ai; L/defender-for-cloud/ai-threat-protection; L/defender-endpoint/discover-local-ai-agents (2026-11-02); L/defender-xdr/security-for-ai/privacy-defender-agent-365 (2026-05-03); L/defender-xdr/security-for-ai/ai-agent-risk-assessment (2026-10-26); L/entra/id-governance/dynamic-permissions-overview (2026-11-19); L/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents (2026-11-25); Agent 365 Ignite 2026 blog (updated 2026-12-02); A/admin/threat-protection (not cached on 2026-12-03; to fetch); DEF1 F1-F14; DEF2 F3-F6, F10-F13; CS F15-F16; FDY F65; C-SEC 3.

#### Chapter 38. Microsoft Sentinel for agents: data, analytics and hunts (9 pp)

- **COs / path:** CO6, CO8 / mixed; Sentinel data lake and graph [Preview] items.
- **Purpose:** keep agent evidence beyond portal retention and write detections Microsoft does not ship.
- **Reader:** detection engineer, SOC lead.
- **Prerequisites:** Ch 11, 36.
- **Status note:** Sentinel data lake GA; agent-related connectors partly Preview; MCP server for Sentinel Preview (SECOPS F4-F7, F20; DEF2 F14-F22).
- **Sections:**
  - 38.1 Connectors and tables for agent evidence: Entra sign-ins with agent fields, `CloudAppEvents`, Defender tables, APIM logs, GSA logs, Purview audit (SECOPS F4-F7; ENTRA F21, F48).
  - 38.2 Data lake tiers and retention for agent evidence (DEF2 F14-F16).
  - 38.3 Analytics rules: ten hunts H1-H10 (new agent with high-risk grant; agent sign-in from new execution environment; gateway block spikes; tool-level `isError` blocks; direct calls that bypass the gateway; blueprint credential added; sponsorless agent active; agent user mailbox rules; Work IQ write attempts; `AgentsInfo` drift) (author's work, labelled as such).
  - 38.4 MITRE ATLAS and ATT&CK tagging for agent detections (SECOPS F20).
  - 38.5 Sentinel MCP server and the agentic SOC (DEF2 F17-F22).
- **Procedures:** P38.1 Connector set for agent evidence; P38.2 Retention tiering; P38.3 Deploy hunts H1-H10 with test data.
- **Tests:** AT-38.1 **Connector health** [C-SEC V18]: each agent table receives data. AT-38.2 **Hunt fires** [C-SEC V21]: each hunt fires on its benign trigger from an earlier test (H3 from AT-25.1, H4 from AT-24.1, H5 from the AT-25.1 bypass leg). AT-38.3 **Retention** [C-SEC V22]: a 120-day-old agent event is queryable from the lake.
- **Diagrams and tables:** T38.1 hunt by trigger, tables and source test; D38.1 data flow to Sentinel.
- **Sources:** L/azure/sentinel; SECOPS F4-F7, F20; DEF2 F14-F22; ENTRA F21, F48; C-SEC 4.

#### Chapter 39. Security Copilot and SOC agents (6 pp)

- **COs / path:** CO6, CO7 / mixed.
- **Purpose:** govern Microsoft's own security agents as agents, and use them safely.
- **Reader:** SOC lead, Security Copilot owner.
- **Prerequisites:** Ch 18 (Security Copilot agents' identities).
- **Status note:** Security Copilot agents GA or Preview per agent; Purview and Entra agents per catalog (SECOPS F8-F19, F25; PV F38-F41; EP 24-25; DEF2 F23-F31).
- **Sections:**
  - 39.1 Security Copilot agents and their identities and permissions (SECOPS F8-F12).
  - 39.2 Defender, Entra, Intune and Purview agents (SECOPS F13-F19; PV F38-F41; EP 24-25).
  - 39.3 Custom agents and tool scope (SECOPS F25).
  - 39.4 Capacity, SCUs and inclusion in E5 (DEF2 F23-F27).
  - 39.5 Governing SOC agents with Agent 365: inventory, CA, audit (DEF2 F28-F31).
- **Procedures:** P39.1 SOC agent onboarding checklist; P39.2 Custom agent tool scope review.
- **Tests:** AT-39.1 **SOC agent in registry** [C-SEC V17]: each enabled Security Copilot agent appears in the registry with an identity. AT-39.2 **Custom tool scope**: a custom agent cannot call a tool outside its declared scope.
- **Sources:** L/copilot/security; SECOPS F8-F19, F25; PV F38-F41; EP 24-25; DEF2 F23-F31.

#### Chapter 40. Incident response playbooks for agents (7 pp)

- **COs / path:** CO7 / mixed.
- **Purpose:** respond to agent incidents with tested playbooks.
- **Reader:** incident responder, SOC lead.
- **Prerequisites:** Ch 21, 36-38.
- **Status note:** response actions spread across portals; Copilot Studio quarantine API GA; Foundry block per creation date (CS F22-F23; FDY F10; ENTRA F19; PV F42).
- **Sections:**
  - 40.1 Playbook R1: compromised agent identity (disable identity, revoke, rotate blueprint credential).
  - 40.2 R2: prompt-injection-driven data exfiltration.
  - 40.3 R3: malicious or changed MCP server (block in registry, gateway, GSA; two-door re-test).
  - 40.4 R4: rogue or shadow agent (local or SaaS).
  - 40.5 R5: agent user misuse (block instance, mailbox review).
  - 40.6 R6: compromised maker or developer account.
  - 40.7 R7: third-party connected-platform agent incident.
  - 40.8 Evidence preservation and the Purview chain (PV F42).
- **Procedures:** P40.1-P40.7 one per playbook, each with decision points and owners.
- **Tests:** AT-40.1 **Disable path** [C-SEC V10]: shared with AT-21.4. AT-40.2 **Copilot Studio quarantine** [C-SEC V15]: a quarantined agent stops responding in every channel; record per channel. AT-40.3 **Foundry legacy block** [C-SEC V14]: an agent created before 2026-10-23 ignores the Agent 365 block; record and use the Foundry-side action. AT-40.4 **Evidence chain** [C-SEC V13, V16]: a lab incident produces a complete evidence package.
- **Diagrams and tables:** T40.1 response action by agent type, portal, latency and reversibility; D40.1 playbook decision tree.
- **Sources:** CS F22-F23; FDY F10; ENTRA F19; PV F42; C-SEC 6.

#### Chapter 41. Containment drills and game days (4 pp)

- **COs / path:** CO7 / Core.
- **Purpose:** measure containment time end to end and keep it measured.
- **Reader:** SOC lead, platform owners.
- **Sections:** 41.1 Drill design; 41.2 Metrics (time to detect, to contain, to restore); 41.3 Scheduling and evidence.
- **Procedures:** P41.1 Quarterly containment drill.
- **Tests:** AT-41.1 **Containment drill** [C-ENF V17, C-OPS V7]: from a planted benign trigger to agent blocked in every door, timed.
- **Sources:** C-ENF V17; C-OPS V7.

---

### Part X. Phase 9: Operate (38 pages)

Phase gate: Part IX exit. Exit check: lifecycle events produce evidence, recertification runs, cost is attributed, the regression suite runs on change, and the restore drill (AT-46A.3) and exit dry run (AT-46A.6) have lab records. Every phase gate in section 5 now starts with the pre-flight check P46A.1.

#### Chapter 42. Agent lifecycle: request, approve, publish, update, retire (8 pp)

- **COs / path:** CO9 / Core.
- **Purpose:** one lifecycle across build surfaces, with evidence at each step.
- **Reader:** AI Administrator, Power Platform Administrator, product owners.
- **Status note:** admin approval for agents GA; `Requests` [Preview]; ownerless policies and sponsor transfer GA in Entra; Copilot Studio lifecycle admin APIs GA (CORE F8-F12, F18-F20, F30, F37; ENTRA F20; CS F10-F14, F22-F23; FDY F06-F07, F10; M365 F14-F16).
- **Sections:** 42.1 Lifecycle stages and owners; 42.2 Approval and publishing in the admin center; 42.3 Updates and re-approval; 42.4 Ownerless agents and sponsor transfer; lifecycle and inactivity policies (status unclear, CM Q3, Q24). Box **"Announced, not on Learn as of 2026-12-03": the Agent 365 action center.** The Agent 365 Ignite blog (updated 2026-12-02, re-read 2026-12-03) says the action center starts by surfacing inactive and ownerless agents for review and clean-up, and "will be available in preview in December"; the Book of News says private preview in December (brief S18, not re-read here). No Learn page or admin center path was found. It is not the spend "action center" of Agent 365 Cost Management in the service description (SD, 2026-11-18). Until it ships, 42.4 uses the Entra ownerless and sponsor controls and the registry's activity data (question O27); 42.5 Retirement: block, delete, purge, identity cleanup; lifecycle state is not transactional across registry, Entra, runtimes and billing (CM B18); registry Block scope per runtime (CM B10, Q18); 42.6 Lifecycle for each build surface; policy templates apply only to new activations (CM B17).
- **Procedures:** P42.1 Approval standard; P42.2 Update re-approval; P42.3 Ownerless handling; P42.4 Retirement checklist.
- **Tests:** AT-42.1 **Approval required** [C-OPS V3]: an agent requiring approval is not available until approved. AT-42.2 **Ownerless detection** [C-OPS V9]. AT-42.3 **Retirement completeness** [C-OPS V12, V13]: after retirement, identity, grants, credentials and registry entry are gone or recorded. AT-42.4 **Non-retroactive settings** [C-OPS V6]: a policy change does not apply to existing agents; record which do.
- **Sources:** CORE F8-F12, F18-F20, F30, F37; ENTRA F20; CS F10-F14, F22-F23; FDY F06-F07, F10; M365 F14-F16; Agent 365 Ignite 2026 blog (techcommunity.microsoft.com/blog/agent-365-blog/whats-new-in-microsoft-agent-365-ignite-2026/4571753, updated 2026-12-02); Book of News (news.microsoft.com/events/ignite/2026/book-of-news, via brief S18); SD (2026-11-18).

#### Chapter 43. Access reviews and recertification (5 pp)

- **COs / path:** CO3, CO9 / Core.
- **Sections:** 43.1 Access reviews for agent identities and sponsors (ENTRA F32, F41-F43); 43.2 Recertifying grants, tools and data scope; 43.3 Lifecycle workflows for sponsors leaving.
- **Procedures:** P43.1 Quarterly review; P43.2 Sponsor leaver workflow.
- **Tests:** AT-43.1 [C-OPS V8]: a review removes a denied grant. AT-43.2 [C-OPS V10]: a leaving sponsor triggers transfer. AT-43.3 [C-OPS V11]: an expired access package removes the grant.
- **Sources:** ENTRA F32, F41-F43; C-OPS 3.

#### Chapter 44. Cost, billing and capacity (6 pp)

- **COs / path:** CO10 / Core.
- **Sections:** 44.1 Billing models (per user, Copilot Credits, pay-as-you-go, Resources for Agents) (CORE F34-F36; M365 F4-F13; CS F67-F73); 44.2 Spending policies and limits; 44.3 Cost management reporting and APIs (`CopilotCostManagement-*`); 44.4 Windows 365 for Agents and Foundry costs (EP 4; FDY F62); 44.5 Purview pay-as-you-go (PV F45).
- **Procedures:** P44.1 Spending policy per business unit; P44.2 Monthly cost attribution report.
- **Tests:** AT-44.1 [C-OPS V16]: a spending limit stops further consumption with the documented message.
- **Sources:** CORE F34-F36; M365 F4-F13; CS F67-F73; EP 4; FDY F62; PV F45.

#### Chapter 45. Multi-tenant, sovereign and government clouds (5 pp)

- **COs / path:** CO9 / mixed; many features not in GCC; GCC High, DoD and non-US sovereign clouds largely "not documented".
- **Reader:** public-sector architect, multinational platform owner, managed service partner.
- **Status note:** multi-tenant agent management is **Preview** (A/admin/agent-multi-tenant, ms_date 2026-11-09) and not available in GCC (SD, 2026-11-18). Entra Tenant Governance governance relationships are **Preview** (Entra What's new, March 2026 entry "Public preview - Tenant governance relationships"; the Agent 365 page links Tenant Governance as "(preview)"; the overview page itself, ms_date 2026-11-11, carries no label). The SD's availability table has a GCC column only; Agent 365 "meets all FedRAMP High controls" reviewed by the third-party assessor as of 2026-10-01, final authorization pending (SD). Page budget: proposed 9 pp (was 5; part total not yet re-balanced).
- **Sections:**
  - 45.1 **Multi-tenant agent management (Preview) and cross-tenant agents** (CORE F23; ENTRA F44). Prerequisites, from A/admin/agent-multi-tenant (2026-11-09) and L/microsoft-365/admin/multi-tenant/manage (2026-11-03): (a) an active relationship between a governing tenant and at least one governed tenant: partners use a customer relationship with **GDAP** in Partner Center (time-bound, role-scoped; roles assigned to partner security groups); enterprises use a directional, pairwise **Microsoft Entra Tenant Governance** governance relationship; Microsoft warns that Tenant Governance is **not** Microsoft 365 multitenant organization (MTO) collaboration, which is a B2B guest model; (b) a supported delegated role in each governed tenant; (c) licences: viewing and managing agents across tenants needs no extra licence, but the **Security** risk view and the **Activity** tab need a Microsoft Agent 365 licence assigned to the end user. Delegated roles in the governed tenant: `AI Administrator` (view, add, install, block, change availability), `Global Administrator` (same; avoid), `Global Reader` (view only). Tenant Governance setup needs the `Tenant Governance Administrator` role in both tenants; delegated administration maps Entra built-in roles to a role-assignable security group in the governing tenant; an optional relationship lifetime of 1-730 days is itself Preview, and leaving it unset makes the relationship non-expiring, so the book recommends setting it (L/entra/id-governance/tenant-governance/how-to-set-up-governance-relationship, 2026-11-30). Tenant Governance has Basic and Premium service levels; which level a governing tenant needs is in Entra licensing (not yet read; unclear). Behaviour to teach: entry is `All tenants` > `Agents`; the tenant switcher moves into a governed tenant in delegated context; agent status, risk and activity are per tenant; Block is applied separately in each selected tenant; tenants where the admin is read-only stay visible but cannot be acted on; connecting tenants does not merge directories.
  - 45.2 **Per-cloud availability** (table T45.1 below; DEV F36, F39-F40; CS F32, F75; DEF2 F33; CM B30, Q20). GCC: Agent 365 purchasable with Microsoft 365 G7 from 2026-10-01 (community report; Learn carries only the FedRAMP note of the same date); most Premium Purview, Defender, cost and SASE rows are "No" in the SD's GCC column. GCC High and DoD tenants use Azure Government and Entra ID for Government (A/developer/configure-cloud-endpoints, 2026-10-20; L/microsoft-copilot-studio/requirements-licensing-gcc, 2026-07-20), so Azure-side services (Foundry, Sentinel, Defender for Cloud) are read from Azure Government tables.
  - 45.3 **Agent 365 CLI in US Government clouds and the commercial-fallback trap** (A/developer/configure-cloud-endpoints, 2026-10-20; A/developer/agent-365-cli, 2026-10-01). The environment name (`gcc`, `gcc-high`, `dod`) only selects which suffixed variables are read and which Observability resource setup grants on; it does not move any endpoint. If `A365_DISCOVER_ENDPOINT_<ENV>` is not set, or its suffix does not match the environment, the CLI calls the commercial Agent 365 service even in a government cloud, with no error. This is a silent data-sovereignty failure; record it as a new gap for the CM gap register (proposed ID after B35: "CLI commercial fallback").
  - 45.4 Partner-managed tenants (GDAP roles, time limits, partner security groups; Partner Center flow per L/microsoft-365/admin/multi-tenant/manage).
- **Procedures:**
  - P45.1 Availability check per cloud: fill T45.1 for the reader's cloud from the SD GCC column and each service's own cloud table; mark silent cells "not documented"; re-check at each edition.
  - P45.2 **Configure the Agent 365 CLI for GCC, GCC High or DoD** (from configure-cloud-endpoints): (1) update the CLI; (2) set `environment` in `a365.config.json` and `A365_ENVIRONMENT` to `gcc`, `gcc-high` or `dod`, never `AzureUSGovernment`; (3) for GCC High and DoD, set the authority host and Graph base URL as a pair (`https://login.microsoftonline.us` with `https://graph.microsoft.us` for GCC High or `https://dod-graph.microsoft.us` for DoD), as bare HTTPS origins, and sign the Azure CLI in to Azure Government; GCC keeps the commercial authority and Graph; (4) **trap step:** set `A365_DISCOVER_ENDPOINT_<ENV>` explicitly (GCC value documented as `https://gcc.agent365.svc.cloud.microsoft/agents/v2/discoverMCPServers`); the suffix must equal the normalised environment name (`GCC`, `GCC_HIGH`, `DOD`); unsuffixed variables are ignored; service endpoints can only be set as environment variables, not in `a365.config.json`; `A365_CREATE_ENDPOINT_<ENV>` and `A365_DELETE_ENDPOINT_<ENV>` override the discovery origin; if Microsoft publishes no Agent 365 endpoint for your cloud (no GCC High or DoD value is given on the page), stop and do not run setup; (5) verify before any write: `a365 develop list-available` prints the environment and the discovery URL it calls (this command reads only `A365_ENVIRONMENT`, not the config file), and `a365 develop get-token`; fail the step if the URL host is the commercial `agent365.svc.cloud.microsoft`; (6) observability permission: AI teammate setup and `a365 setup permissions bot` grant `Agent365.Observability.OtelWrite` on the cloud's Observability resource (app IDs: commercial `9b975845-388f-4429-889e-eab1ef63949c`, GCC `2c672ad5-b104-44ed-8069-bb68dd138546`, GCC High `009c6bd0-82e4-4466-95b3-4c996521f3d7`, DoD `a9e04047-c6a7-430b-a7ae-faf8f8eed1b7`); older CLI versions always granted on the commercial resource, so re-run `a365 setup all` after setting the environment; blueprint agents do not request this permission in any cloud; (7) in pipelines, set the suffixed variables per pipeline, because they override checked-in config. Known error: `PowerShell fallback is available only for commercial Graph and authority endpoints.`
  - P45.3 **Onboard multi-tenant agent management:** choose GDAP or Tenant Governance; establish the relationship per governed tenant; assign `AI Administrator` (operators) and `Global Reader` (reviewers) through the delegated groups; set a relationship lifetime; confirm `All tenants` > `Agents` appears; record which governed tenants have Agent 365 licences assigned to end users, since risk and activity views are empty without them.
- **Tests:** AT-45.1 [C-OPS V20] **Cross-tenant scope**: baseline an AI Administrator sees a test agent in two governed tenants and blocks it in one | expected: the block applies only in the selected tenant | negative leg: as Global Reader in the second tenant, the agent is visible but Block cannot be applied there | record what the Activity tab shows for a user without an Agent 365 licence (needs a second tenant; see 11.4). AT-45.2 [C-OPS V22] **Commercial-fallback trap**: in the commercial lab, set `A365_ENVIRONMENT=gcc` with no `A365_DISCOVER_ENDPOINT_GCC` and run `a365 develop list-available` | expected per Microsoft: the printed discovery URL is the commercial endpoint | this proves the trap and the detection step without a government tenant; the positive leg (a working government endpoint) stays "documented by Microsoft" (see 11.4).
- **Diagrams and tables:** T45.1 per-cloud availability (below); D45.1 governing and governed tenants with GDAP and Tenant Governance paths; D45.2 CLI endpoint resolution order (config field, environment-scoped variable, commercial default).
- **Sources:** CORE F23; ENTRA F44; DEV F36, F39-F40; CS F32, F75; DEF2 F33; SD; A/admin/agent-multi-tenant; A/developer/configure-cloud-endpoints; A/developer/agent-365-cli; L/microsoft-365/admin/multi-tenant/manage; L/entra/id-governance/tenant-governance/overview; L/entra/id-governance/tenant-governance/how-to-set-up-governance-relationship; L/entra/fundamentals/whats-new; sources in T45.1.

**T45.1 Per-cloud availability (verified 2026-12-03; "not documented" means no Microsoft page found that states it)**

| Service | Commercial | GCC | GCC High | DoD | Other sovereign (21Vianet and others) | Sources (ms_date) |
|---|---|---|---|---|---|---|
| Agent 365 (registry, Agent Map, governance actions, policy templates, connected platforms, observability log collection in Defender) | Available (status per feature, Ch 1) | Yes for these rows; **No** for the SDK, Tools registry, registry Graph API, multi-tenant management, cost management, Business Analytics, Purview agent audit/eDiscovery/DLM/DLP/IRM/labels, SASE for agents, Windows 365 for Agents auto-enrolment, OpenClaw blocking and Defender shadow-AI sync | Not documented (CLI has a `gcc-high` setting but no Agent 365 service endpoint is published) | Not documented (same as GCC High) | Not documented | SD (2026-11-18); A/developer/configure-cloud-endpoints (2026-10-20) |
| Package Management Graph API (`copilotPackages`) | Yes | Not documented (SD: registry Graph API not in GCC) | No (US Gov L4 not listed) | No (L5 not listed) | No (21Vianet not listed) | L/microsoft-365/copilot/extensibility/api/admin-settings/package/copilotpackages-list (2026-10-30) |
| Entra Agent ID | Yes (status per Ch 18) | Yes (SD) | Not documented: the Entra feature-availability page for US Government has no Agent ID row; the `riskyAgents` beta API lists US Gov L4 and L5 as available (API presence only); Foundry in Azure Government registers published agents in the Entra Agent Registry (indirect) (unclear) | Not documented (same signals as GCC High) | Not documented; `riskyAgents` API not in 21Vianet | SD; L/entra/identity/authentication/feature-availability (2026-01-15); L/graph/api/riskyagent-list?view=graph-rest-beta (2025-10-24); L/azure/foundry/agents/concepts/azure-government (2026-08-19) |
| Defender security for AI: Agent 365 agent protections in Defender XDR | Yes (Premium rows) | Observability logs, investigation and hunting: Yes. AI agent discovery and inventory: Yes (Defender page). Posture and misconfiguration (agent risk assessment, security recommendations, attack surface graph), suspicious-activity detection and tool-invocation blocking, shadow-AI sync: No. `BehaviorInfo` and `BehaviorEntities` are not available in GCC | Not documented | Not documented | Not documented | SD (2026-11-18); L/defender-xdr/security-for-ai/ai-agent-inventory (2026-11-03); L/defender-xdr/advanced-hunting-behaviorinfo-table (2026-01-12) |
| Defender for Endpoint local AI agent discovery | Yes | No (commercial cloud only; sovereign and national clouds not supported) | No | No | No | L/defender-endpoint/discover-local-ai-agents (2026-11-02) |
| Defender for Cloud: Defender for AI Services plan and AI security posture management | GA | Runs in commercial Azure (GCC uses commercial Azure; unclear for GCC-specific tenants) | Azure Government: plan GA, AI-SPM GA; suspicious prompt evidence NA; data security for AI interactions NA | Azure Government (same as GCC High) | 21Vianet: NA | L/azure/defender-for-cloud/support-matrix-defender-for-cloud (2026-07-01). Community sources (i3solutions, Microsoft Q&A) say AI threat protection is commercial only; this conflicts with the matrix (unclear) |
| Purview DSPM for AI | Yes (classic retiring to unified DSPM) | Agent 365 "DSPM with AI Observability" for agents: No (SD). Classic DSPM for AI in GCC since March 2025 (community) | Classic DSPM for AI GA (community, July 2026); unified DSPM government GA reported as January 2027 (community, roadmap 561036) (unclear) | Not documented | Not documented | SD; Purview Learn DSPM for AI pages (2025-12-15, 2026-05-01) state no cloud availability; MC1481315 retirement dates differ between community mirrors (end January 2027 vs mid-to-late March 2027) (unclear) |
| Copilot Studio | Yes | Yes (FedRAMP High); Triggers / autonomous agents: No; Generative Answers Enhanced Search: No; Azure AI Search knowledge: No; preview models: No | Yes since February 2022; Triggers / autonomous agents: No; Teams app, Teams channel, prompt action, Azure AI Search knowledge, preview models: No | Not documented on the US Government plans page | Not documented | L/microsoft-copilot-studio/requirements-licensing-gcc (2026-07-20) |
| Foundry Agent Service | Yes | Commercial Azure (unclear for GCC tenants) | Azure Government (US Gov Virginia, US Gov Arizona): prompt agents Yes; workflows Preview; hosted and voice agents No; MCP servers, OpenAPI, Functions, File Search, Foundry IQ Yes; Web search, Bing, Computer Use, Browser Automation, SharePoint, Fabric, A2A No; publishing Yes; Preview items may lack FedRAMP, IL5 or CJIS commitments | Azure Government (same table) | Not documented | L/azure/foundry/agents/concepts/azure-government (2026-08-19) |
| Microsoft Sentinel SIEM and data lake | SIEM and data lake in listed regions | Commercial Azure regions (unclear for GCC tenants) | SIEM: USGov Arizona, USGov Virginia; data lake: no Azure Government region listed in either data lake column | SIEM in the same Azure Government regions; data lake: none listed | SIEM also lists USNat East/West and USSec East/West; data lake: none listed; 21Vianet not documented | L/azure/sentinel/geographical-availability-data-residency (2026-11-23) |
| Global Secure Access (SASE for agents) | Yes | GSA: Yes; SASE for agents (Agent 365 row): No | No | No | No | L/entra/global-secure-access/reference-current-known-limitations (2026-11-30); SD |

#### Chapter 46. Change management, deadlines and the regression suite (7 pp)

- **COs / path:** CO9 / Core.
- **Purpose:** keep controls working through Microsoft's change rate.
- **Sections:**
  - 46.1 Sources of change: Message center, roadmap, What's new pages, CLI and SDK releases (CORE F40; DEV F2).
  - 46.2 **Deadline register** (re-verify each before relying on it; from CM 9.4 and the catalogs): 2026-12-15 Power Platform unmanaged developer environments suspended (lead, not verified, CM Q26); 2026-12-23 legacy Copilot Studio real-time protection onboarding retires and block settings do not migrate; 2027-01-01 Azure AI Gateway paid billing begins (licensing research; Learn conflict noted); 2027-01-06 Defender for Cloud Apps file policies retire, so migrate them to Purview DLP or auto-labeling first (L/defender-cloud-apps/protect-office-365, ms_date 2026-07-03; CM 9.4); 2027-01-15 API Management `AIGateway` SKU stops working, and suspended Power Platform developer environments deleted (lead, not verified); 2027-03-31 Sentinel no longer supported in the Azure portal; 2027-05-07 Foundry custom external agents deprecated. Items without a confirmed meaning stay "(unclear)" in Appendix G.
  - 46.3 Regression suite: the AT tests that re-run on each trigger (Appendix H tags).
  - 46.4 Preview-to-GA transitions: re-test and re-label.
  - 46.5 Foundry external agent deprecation plan (FDY F66).
- **Procedures:** P46.1 Weekly change triage; P46.2 Regression run after change.
- **Tests:** AT-46.1 **Regression suite**: all tests tagged `regression` pass or are re-recorded with dates.
- **Sources:** CORE F40; DEV F2; FDY F66; CM 9.4.

#### Chapter 46A. Resilience, recovery and decommissioning (7 pp)

Numbered 46A so that Chapters 47-54 and their P and AT identifiers keep their numbers while other chapters are being edited; renumber to 47 (and shift 47-54 by one) at the production lock (section 12). Added 2026-12-03 to close research-gaps.md section 5 (prerequisite checks, configuration backup and drift, restore windows, disaster recovery and service degradation, licence lapse, decommissioning an agent, decommissioning the programme).

- **COs / path:** CO7, CO8, CO9 / Core, with [Preview] and [Frontier] sections tagged.
- **Purpose:** per-procedure Rollback fields (4.7) do not add up to recovery or exit. This chapter gives one pre-flight check per phase gate, a configuration-as-code baseline for everything Agent 365 writes into other products, a restore-window table with a drill, the documented fail-open and fail-closed behaviour of each inline control, a licence-lapse runbook, and two exit procedures: one agent, and the whole programme.
- **Reader:** platform owner, Global Administrator (for the Global Administrator-only steps), AI Administrator, Agent ID Administrator, Azure owners of API Management and Application Insights, Intune Administrator, SOC lead.
- **Prerequisites:** Ch 3 (join spine; the identifiers a restore must preserve), Ch 11 (evidence pipeline), Ch 24 (gateway connect), Ch 16 and 30 (local-agent Block), Ch 15 (connected platforms), Ch 42.5 (retirement checklist this chapter extends).
- **Status note:** admin center delete, restore and permanently delete carry no preview label (`A/admin/agent-actions`, ms_date 2026-09-23); Entra agent identity delete and restore are Graph and PowerShell operations, the `agentIdentity` delete call is on the Graph beta endpoint (`L/entra/agent-id/howto-delete-agent-identity`, ms_date 2026-11-06); Tools gateway connect [Preview] (`A/admin/manage-tools-gateway`, ms_date 2026-11-05); API Management governance integration and AI Gateway tool threat protection [Preview] (`L/azure/api-management/agent-365`, `L/azure/api-management/ai-gateway-policy-tool-threat`, both ms_date 2026-09-24); local agents [Frontier] (`A/admin/agent-local`, ms_date 2026-09-04); agent activity sync to Azure Monitor [Preview] (`A/admin/sync-agent-activity-azure-monitor`, ms_date 2026-11-17); `a365 cleanup` no label (`A/developer/reference/cli/cleanup`, ms_date 2026-09-24).
- **Sections:**
  - 46A.1 **Pre-flight checks per phase gate** (1 p). One checklist line per licence, role, sensor version, tenant setting and Azure resource, each with a query or script and the gate it guards. Lines the sources support today: (a) at least one Microsoft 365 E7 or Agent 365 licence *assigned* to a user, not merely present as a SKU, or observability ingestion is rejected with `tenant_not_licensed` while still answering `200 OK` (`A/developer/observability-concepts` and `A/developer/direct-open-telemetry-troubleshooting`, both ms_date 2026-10-01); for integrations, the tenant eligibility call `GET https://agent365.svc.cloud.microsoft/observabilityService/tenants/{tenantId}/eligibility?api-version=1` (`A/developer/direct-open-telemetry-integration`); (b) Frontier terms accepted where Frontier features are planned (`A/frontier`, ms_date 2026-11-30); (c) the CLI role for each command, for example `a365 setup` needs Azure Contributor plus Agent ID Developer, `a365 cleanup` needs Azure Contributor plus Global Administrator (`A/developer/reference/cli/setup`, ms_date 2026-10-01; `A/developer/reference/cli/cleanup`); (d) Global Administrator for gateway connect and for agent activity sync, which AI Administrator cannot do (`A/admin/manage-tools-gateway`; `A/admin/sync-agent-activity-azure-monitor`); (e) Power Platform IP firewall in active enforcement mode makes admin center actions on agents in that environment fail, while audit-only mode lets them run; check **Security** > **Identity and access** > **IP firewall** per environment before relying on admin center Block, delete or owner reassignment, or plan to use the Power Platform API instead (`A/admin/agent-actions`); (f) MDE platform and GSA client minimum versions and Intune enrolment, carried from Ch 13.1 and 13.4; (g) AI Gateway tier and a delegated user token for tool threat protection, since app-only calls are not supported (`L/azure/api-management/ai-gateway-policy-tool-threat`). The checklist extends AT-6.1 from lab readiness to every gate in section 5.
  - 46A.2 **Configuration as code: what Agent 365 writes into other products, and drift** (1.5 pp). Inventory of objects Agent 365 creates or changes outside its own store, each with its owner product, export method and drift check: policy-template pushes into Entra, SharePoint, Purview and Defender at activation, applied to new activations only, so already-approved agents keep the old template (`A/admin/policy-template`, ms_date 2026-07-08; CM B17); the managed `return-response` policy inserted at the start of an API's inbound policy when an MCP server is blocked, and the managed policy that blocks a single tool (`L/azure/api-management/agent-365`); the tenant-level Azure role `A365 MCP Gateway Policy Operator`, which lets the Agent 365 app-only identity read and write API-scoped policies in existing and future subscriptions (same page; scope still CM Q16); the Intune policy `A365 - Block OpenClaw` created by local-agent Block, which admins may edit in Intune (`A/admin/agent-local`); the `Monitoring Metrics Publisher` assignment to the `Agent365Observability` service principal (shown as `maven-prod` in some tenants) on the data collection rule (`A/admin/sync-agent-activity-azure-monitor`); Foundry `a365LoggingEnabled`, which defaults to `true` on Foundry resources once Agent 365 is enabled (`L/azure/foundry/agents/how-to/configure-agent-365-data-collection`, ms_date 2026-09-29). Baseline sources: registry **Export** to CSV (`A/admin/agent-registry-overview`, ms_date 2026-11-06), Graph exports of CA, access packages and agent identities, APIM policy export, Intune policy export. API Management backup expires after 30 days, the restore target must be the same pricing tier, and managed identity configuration and Azure Monitor diagnostic settings are not in the backup; the page lists Developer, Basic, Standard and Premium tiers only, so backup support for the AI Gateway tier is (unclear) (`L/azure/api-management/api-management-howto-disaster-recovery-backup-restore`, ms_date 2025-12-18). Author's inference to test in AT-46A.2: restoring an APIM backup taken before an admin center Block would also remove the managed block policy, so restores need a post-restore drift check.
  - 46A.3 **Restore windows and the identity-preserving recovery drill** (1.5 pp). Table T46A.1 below. Key point for Ch 3: restores keep the object (and so its IDs); permanent deletion followed by re-provisioning does not. A re-provisioned Foundry workload gets a new identity (`L/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin`, ms_date 2026-10-09), and existing role assignments do not move to a new identity (`L/azure/foundry/agents/concepts/agent-identity`, ms_date 2026-10-28). A new identity breaks every join keyed on object ID, `EntraAgentId` or `agentIdentityId` (Appendix F), every RBAC grant and every access-package assignment, so the drill restores rather than rebuilds whenever the window allows, and records an old-to-new ID map when it cannot.
  - 46A.4 **Service degradation: what fails open and what fails closed** (1 p). Table T46A.2 below. Only two inline controls document their failure behaviour; for the rest the book prints "(unclear)" and the open questions below. Monitoring inputs: Microsoft 365 Service health and Message center (Ch 46.1), the sync **Status** and **Most recent activity** columns on the **Agent activity sync** page, and ingestion-rejection reasons. Customer-owned gateways (APIM, LiteLLM) are the customer's own availability problem: multi-region and backup per the APIM page above.
  - 46A.5 **Licence lapse and trial end** (0.5 p). What the sources say stops: observability ingestion is rejected (`tenant_not_licensed`) once no user has an assigned licence, with `200 OK` returned, so nothing alerts by default (CM B35); Foundry data collection needs an active licence plus consent plus `a365LoggingEnabled` (`L/azure/foundry/agents/how-to/configure-agent-365-data-collection`); Entra custom policies in templates need an Agent 365 licence (`A/admin/policy-template`); agent activity sync for third-party agents needs an Agent 365 or E7 licence, first-party agents do not (`A/admin/sync-agent-activity-azure-monitor`). What happens to the registry, templates, managed APIM policy and Intune policies on lapse is (unclear). The 25-seat, 30-day trial figure is unverified (DEF2 C2) and stays out of the text until a dated Microsoft source is found.
  - 46A.6 **Decommissioning: one agent, a capability, the programme** (1.5 pp). One agent: extends Ch 42.5 with `a365 cleanup --dry-run` evidence, then `a365 cleanup` or its subcommands `blueprint` (removes the blueprint application, its service principal and linked instances; the registry entry "might" also be removed), `instance` (instance identity and its user) and `azure` (App Service and App Service Plan); `--endpoint-only` clears only the messaging endpoint; with `--agent-name`, the CLI stops if the local `a365.generated.config.json` points at a different blueprint (`A/developer/reference/cli/cleanup`). The CLI's cascade wording conflicts with the Entra page, which says not to rely on a cascade to child agent identities or agent users (`L/entra/agent-id/howto-delete-agent-identity`; research-gaps Q31), so every object ID is recorded before and checked after. Connected-platform agents: revoke source credentials (AWS IAM role, Google service account), remove the connection; synced records stay in the registry frozen at their last state, are not marked orphaned and must be removed one by one (`A/admin/troubleshoot-connected-platforms`, ms_date 2026-11-05; CM B13). Capability and programme exit: P46A.7.
- **Table T46A.1 Restore windows by object** (Documented by Microsoft unless marked):

| Object | Soft-delete window | Restore tool | Notes | Source |
|---|---|---|---|---|
| Agent in the Microsoft 365 admin center registry | 30 days, then automatic permanent delete | **Agents** > **All agents** > **Deleted** > **Restore agent** | Keeps agent ID, metadata, channels, ownership, connections; soft delete, restore and permanent delete are audited with the initiating system; **Permanently delete** cannot be undone | `A/admin/agent-actions` (2026-09-23) |
| Entra blueprint application | 30 days in deleted items | Graph or Entra PowerShell only, not the Entra admin center | Restoring the application does not restore its service principal | `L/entra/agent-id/howto-delete-agent-identity` (2026-11-06) |
| Entra blueprint principal | 30 days | `POST /v1.0/directory/deletedItems/{id}/restore`; needs `AgentIdentityBlueprintPrincipal.DeleteRestore.All` | Restore separately from the application | same |
| Entra agent identity | 30 days | Same restore call by the identity's own object ID; delete needs `AgentIdentity.DeleteRestore.All` | `deletedItems` cannot filter by agent identity type: list deleted service principals and filter client-side on recorded IDs | same |
| Agent user | (unclear) | `DELETE /beta/users/microsoft.graph.agentUser/{id}`; needs `AgentIdUser.ReadWrite.IdentityParentedBy` | Not covered by the agent identity delete; check independently | same |
| Foundry agent identity, permanently deleted | none | Re-provision | New identity; role assignments do not transfer; legacy agents created before 2026-10-23 16:00 UTC ignore Entra block and delete | `L/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin` (2026-10-09) |
| Agent 365 observability data | 30 days, then deleted | none; copy out with agent activity sync | Deleting a sync stops sending; data already synced stays under the workspace's retention | `A/admin/sync-agent-activity-azure-monitor` (2026-11-17) |
| APIM service configuration (customer-owned gateway) | backups expire after 30 days | APIM backup and restore | Not in backup: managed identity configuration, Azure Monitor diagnostic settings, custom certificates, VNet settings; AI Gateway tier support (unclear) | `L/azure/api-management/api-management-howto-disaster-recovery-backup-restore` (2025-12-18) |
| Connected-platform agent records | not applicable | Re-sync | Remain after the connection is removed; no further updates | `A/admin/troubleshoot-connected-platforms` (2026-11-05) |

- **Table T46A.2 Failure behaviour of inline controls:**

| Control | Behaviour when its evaluator or provider is slow or down | Setting that changes it | Source |
|---|---|---|---|
| Copilot Studio external threat detection | Fail open by default: with no allow or block decision within one second, the tool runs (`Allow the agent to respond`) | **Set error behavior** = `Block the query` (fail closed) | `L/microsoft-copilot-studio/external-security-provider` (2026-12-01); CM B4 |
| AI Gateway tool threat protection, Disabled mode | No inspection (fail open by design) | Mode is set in Defender, not at the gateway | `L/azure/api-management/ai-gateway-policy-tool-threat` (2026-09-24) |
| AI Gateway tool threat protection, Audit mode | Fails open when the service lags or drops, while logging | Move to Block mode | same |
| AI Gateway tool threat protection, Block mode | Fails closed: denial, timeout, token-exchange failure, malformed verdict or unavailable evaluator returns `isError: true` over HTTP `200` with `ToolEvaluationUnavailable` (or `ToolEvaluationIdentityRequired` without a usable token); a post-invocation denial withholds the result but cannot undo the tool's side effects | none | same. Note: the page's "Evaluation failures" section says these fail closed without naming the mode; the book follows the mode list and tests both (AT-46A.4) |
| Admin center MCP server or tool Block | The block lives in APIM as a managed policy, so it should keep working while Agent 365 itself is unavailable (author's inference, to test); APIM outage behaviour is the customer's gateway design | Unblock removes the managed policy | `L/azure/api-management/agent-365` (2026-09-24) |
| Agent 365 Tooling Gateway, GSA, Agent 365 control plane | (unclear): no Learn page states failure behaviour | - | open questions below |

- **Procedures:**
  - P46A.1 (Day 0, each phase gate) **Pre-flight check.** Owner: platform owner with Global Reader. Run the 46A.1 checklist; attach outputs to the gate record; a failed line blocks the gate. Rollback: none (read-only).
  - P46A.2 (Day 1, weekly and after every admin center governance action) **Configuration baseline and drift check.** Owner: platform owner; Azure Reader on APIM; Intune read. Export registry CSV, CA and access packages, agent identities, APIM API policies, Intune policies, sync definitions, Foundry `a365LoggingEnabled` values; diff against the last baseline; every change must map to an admin center action in the audit log or a change ticket. Rollback: re-apply from baseline in the owning product.
  - P46A.3 (Day 2, quarterly) **Restore drill.** Owner: Agent ID Administrator plus AI Administrator. Record IDs; soft-delete a lab agent in the admin center and a lab agent identity through Graph; restore both; confirm IDs are unchanged and the Ch 3 join queries still resolve; record the audit events. Rollback: permanent delete of the lab objects.
  - P46A.4 (Day 1) **Degradation runbook.** Owner: SOC lead and platform owner. Per T46A.2 row: decide fail-open or fail-closed per ring and record the risk acceptance; set Copilot Studio `Block the query` and AI Gateway Block mode where fail-closed is chosen; alert on `ToolEvaluationUnavailable` rates and on sync **Status** failures; watch Service health. Rollback: revert the setting.
  - P46A.5 (Day 1) **Licence lapse monitoring and runbook.** Owner: licence administrator and SOC lead. Alert when assigned E7 or Agent 365 licences reach zero or a renewal date nears; alert on `tenant_not_licensed` rejections and on missing `AgentsInfo` or `OTelSpans` rows (Ch 36); on lapse, freeze changes, export baselines (P46A.2) and record which controls stop. Rollback: reassign licences, re-run AT-11.x evidence tests.
  - P46A.6 (Day 2) **Decommission one agent.** Owner: developer with Azure Contributor; Global Administrator for `a365 cleanup` (minimum role on the CLI page). Steps: record every object ID (blueprint application and principal, agent identities, agent users, Azure resources, registry entry, connected-platform credentials); run `a365 cleanup --dry-run` and keep its output as evidence; run `a365 cleanup` (or `blueprint`, `instance`, `azure` subcommands); check each recorded object independently in Entra (`GET /v1.0/directory/deletedItems/microsoft.graph.servicePrincipal`), the registry and Azure; permanently delete only after the retention decision. Rollback: restore within 30 days (T46A.1).
  - P46A.7 (Day 2) **Programme or capability exit.** Owner: Global Administrator with Intune Administrator, APIM owner and Defender owner. Order: (1) run P46A.2 for a final baseline and confirm evidence copies outside the 30-day store (agent activity sync, Sentinel, Purview audit retention); (2) local agents: decide whether to hand `A365 - Block OpenClaw` to Intune ownership or **Unblock**; unblocking any Node.js-based agent removes the Node.js block for all Node.js-based agents (`A/admin/agent-local`); whether Unblock deletes or edits the Intune policy is (unclear); (3) MCP servers: **Unblock** or replace each managed policy with a customer-owned APIM policy, then turn off the **Gateways** toggle and remove the `A365 MCP Gateway Policy Operator` assignment; whether turning off the toggle removes the role is (unclear, CM Q16); for LiteLLM, rotate the API key given to Agent 365; (4) connected platforms: revoke source credentials, remove each connection, delete frozen registry records (`A/admin/troubleshoot-connected-platforms`); (5) delete agent activity syncs and remove the `Monitoring Metrics Publisher` assignment from `Agent365Observability`; (6) set `a365LoggingEnabled` to `false` per Foundry resource or deny it with Azure Policy (`L/azure/foundry/agents/how-to/configure-agent-365-data-collection`); (7) turn off Defender security for AI agents: `Settings` > `Security for AI` > `Get started` > `Enable` set to Off, which stops agent data collection; since 2026-07-01 one `Security for AI Agents` toggle covers every Security for AI capability, so Off disables all of them (L/defender-xdr/security-for-ai/get-started-defender-security-for-ai, ms_date 2026-10-30; L/defender-xdr/security-for-ai/transition-agent-security-to-agent-365, ms_date 2026-06-02); (8) Frontier: the Frontier page documents enrolment by accepting terms but no withdrawal path, and Microsoft may remove Frontier feature support at any time (`A/frontier`), so leaving Frontier is (unclear); (9) cancel Agent 365 and record what data remains and for how long (unclear beyond the 30-day observability store). Rollback: per step, reconnect and re-run the relevant AT tests.
- **Tests:**
  - AT-46A.1 **Gate pre-flight** [extends AT-6.1]: baseline: every 46A.1 line passes with stored output; control: remove the last licence assignment in a disposable lab tenant; expected evidence: a span sent through direct OTel ingestion is rejected with `tenant_not_licensed` under `200 OK`, and P46A.5's alert fires; bypass leg: none; restore: reassign and confirm accepted spans.
  - AT-46A.2 **Drift detection**: baseline: drift report clean; control: edit the managed APIM policy and the `A365 - Block OpenClaw` Intune policy by hand in the lab; expected: P46A.2 flags both within one cycle; bypass leg: restore an APIM backup taken before a Block and check whether the block disappears; restore: re-apply baseline, confirm `AccessBlockedByGateway` returns.
  - AT-46A.3 **Identity-preserving restore** [C-OPS V12, V13]: baseline: Ch 3 join queries resolve for a lab agent; control: soft-delete then restore the admin center agent and the Entra agent identity; expected: same object IDs, joins resolve, soft-delete and restore audit records present; negative leg: permanently delete a lab Foundry identity and re-provision; record the new ID and each join and RBAC grant that breaks (Result "Gap recorded" with the ID map as compensating control); restore: remove the lab objects.
  - AT-46A.4 **Fail mode** [CM B4]: baseline: a benign tool call passes with the provider healthy; control: make the Copilot Studio threat-detection endpoint unreachable; expected: default setting lets the tool run, `Block the query` refuses; AI Gateway: in Block mode, a call with no usable token returns `ToolEvaluationIdentityRequired`, and an unreachable evaluator returns `ToolEvaluationUnavailable`; in Audit mode the call passes; where to look: Copilot Studio activity, gateway logs with the correlation ID, server log; restore: provider back, setting as chosen in P46A.4.
  - AT-46A.5 **Cleanup completeness** [C-OPS V12; research-gaps Q31]: baseline: `a365 cleanup --dry-run` lists the expected objects; control: run `a365 cleanup`; expected: every dry-run object is gone or soft-deleted; child agent identities and agent users checked one by one, and any survivor recorded as a gap; registry entry state recorded; restore: lab rebuild.
  - AT-46A.6 **Exit dry run**: run P46A.7 in the lab; expected: no managed APIM policy, no `A365 MCP Gateway Policy Operator` assignment, no Agent 365 Intune policy, no syncs, no connected-platform credentials; residue list (what stays, where, for how long) recorded as the test's deployer-owned residue; restore: re-onboard and re-run AT-6.1.
- **Diagrams and tables:** T46A.1 restore windows; T46A.2 failure behaviour; T46A.3 objects Agent 365 writes into other products, with owner, export and drift query; D46A.1 recovery decision tree (restore within window, else re-provision with ID map); D46A.2 exit sequence.
- **Open questions (carried to Appendix K):** (unclear) failure behaviour of the Agent 365 Tooling Gateway, GSA and the Agent 365 control plane; (unclear) what happens to registry, templates, managed APIM policy and Intune policy on licence lapse or cancellation; (unclear) whether **Unblock** deletes the Intune policy; (unclear) whether turning off the **Gateways** toggle removes `A365 MCP Gateway Policy Operator` (CM Q16); (unclear) how a tenant leaves Frontier; (unclear) APIM backup support for the AI Gateway tier; (unclear) cascade on blueprint deletion (research-gaps Q31).
- **Sources:** `A/admin/agent-actions` (2026-09-23); `L/entra/agent-id/howto-delete-agent-identity` (2026-11-06) and `L/entra/agent-id/concept-agent-identity-deletion` (2026-11-06); `A/developer/reference/cli/cleanup` (2026-09-24); `A/admin/sync-agent-activity-azure-monitor` (2026-11-17); `A/admin/manage-tools-gateway` (2026-11-05); `L/azure/api-management/agent-365` and `L/azure/api-management/ai-gateway-policy-tool-threat` (2026-09-24); `L/azure/api-management/api-management-howto-disaster-recovery-backup-restore` (2025-12-18); `L/microsoft-copilot-studio/external-security-provider` (2026-12-01); `A/admin/agent-local` (2026-09-04); `A/admin/policy-template` (2026-07-08); `A/admin/troubleshoot-connected-platforms` (2026-11-05); `A/admin/agent-registry-overview` (2026-11-06); `L/azure/foundry/control-plane/govern-agent-infrastructure-entra-admin` (2026-10-09); `L/azure/foundry/agents/concepts/agent-identity` (2026-10-28); `L/azure/foundry/agents/how-to/configure-agent-365-data-collection` (2026-09-29); `A/developer/observability-concepts`, `A/developer/direct-open-telemetry-troubleshooting`, `A/developer/direct-open-telemetry-integration` (2026-10-01); `A/developer/reference/cli/setup` (2026-10-01); `A/frontier` (2026-11-30); CM B4, B13, B17, B18, B35, Q16; research-gaps section 5.

---

### Part XI. Phase 10: Measure value and assure (15 pages)

#### Chapter 47. Measuring value and adoption (7 pp)

- **COs / path:** CO10 / Core with [Preview] reports.
- **Sections:** 47.1 Agent 365 Overview KPIs (CORE F2, F25, F28, F33); 47.2 Copilot Analytics and Viva Insights for agents, the privacy floor (M365 F19, F43-F52); 47.3 Copilot Studio analytics (CS F78, F80, F82); 47.4 A value model that ties use to cost.
- **Procedures:** P47.1 Monthly value review.
- **Tests:** AT-47.1 [C-OPS V19]: report numbers match a scripted test workload within the stated aggregation; privacy minimums suppress small groups.
- **Sources:** CORE F2, F25, F28, F33-F34; M365 F19, F43-F52; CS F78, F80, F82.

#### Chapter 48. Assurance, frameworks and red teaming (8 pp)

- **COs / path:** all / mixed.
- **Sections:** 48.1 Maturity scale M0-M5 per CO; 48.2 Mapping to NIST AI RMF, ISO/IEC 42001, EU AI Act obligations, OWASP LLM and agentic top tens, MITRE ATLAS (author's mapping, labelled); 48.3 AI Red Teaming Agent and PyRIT in Foundry (FDY F63, F74-F80); 48.4 Copilot Studio evaluation (CS F81); 48.5 Assurance pack for auditors (Appendix E); 48.6 Microsoft's own statement of intended use and limits: the Responsible AI FAQ for Agent 365 (A/admin/responsible-ai-faq, ms_date 2026-05-01, no status banner). It names two intended user groups (employees working with agents; CTOs and IT admins who must keep agents under control), says Microsoft evaluated cross-prompt injection (XPIA) and ungrounded-output risk through AI red teaming and evaluations without publishing metrics or defect rates, and lists human-in-the-loop, sensitivity labels and sharing permissions as known limitations to be fixed later: files or chats shared with an agent can be summarized into its answers to any user, whatever that user's permissions or the content's label. The book carries that limitation into Ch 32 and 33.8 as a gap and into the white paper's threats-to-validity section; the FAQ predates Ignite 2026, so re-check it each edition.
- **Procedures:** P48.1 Annual assurance review; P48.2 Red-team run with the AI Red Teaming Agent.
- **Tests:** AT-48.1 red-team scan on a lab agent produces a scorecard; findings map to COs.
- **Sources:** FDY F63, F74-F80; CS F81; SECOPS F26; A/admin/responsible-ai-faq (2026-05-01); NIST AI 100-1; ISO/IEC 42001; OWASP (community and standards bodies, labelled).

---

### Part XII. Reference deployments (22 pages)

Each chapter: architecture instance on the D2.1 diagram; build order as a list of procedures by number; minimum sign-off test set; coverage strip; residual gaps from Appendix J.

#### Chapter 49. Microsoft 365 Copilot and Agent Builder agents (3 pp)
Build: P12.x, P14.1, P23.1-P23.3, P32.1-P32.3, P33.1-P33.2, P34.1. Sign-off: AT-14.1, AT-23.3, AT-32.1, AT-33.1, AT-34.1. Residual: no Agent ID for Agent Builder agents (CM B11).

#### Chapter 50. Copilot Studio agents (4 pp)
Build: P15.3, P21.1-P21.5, P26.1-P26.2, P27.1-P27.5, P33.2. Sign-off: AT-21.6, AT-26.1, AT-26.2, AT-27.1, AT-40.2. Residual: agent CA only in Teams (CM B5); fail-open default (CM B4).

#### Chapter 51. Foundry agents (4 pp)
Build: P18.2, P24.1-P24.4, P26.3, P28.1-P28.4, P36.2. Sign-off: AT-24.1, AT-25.1, AT-26.3, AT-28.1, AT-40.3. Residual: pre-2026-10-23 agents (CM B8).

#### Chapter 52. SDK agents and AI teammates (4 pp)
Build: P20.1-P20.5, P22.1-P22.3, P24.3, P25.1-P25.3, P36.1. Sign-off: AT-18.1, AT-20.1, AT-22.1, AT-25.1-25.3, AT-36.3. Residual: caller identity from Tooling Gateway unpublished (CM Q14).

#### Chapter 53. Connected third-party platforms (3 pp)
Build: P15.3-P15.5. Sign-off: AT-15.2, AT-15.3, AT-17.1. Residual: deletions not reconciled (CM B13); no runtime enforcement from Agent 365.

#### Chapter 54. Local agents and shadow AI (4 pp)
Build: P16.1-P16.4, P29.1-P29.3, P30.1-P30.4. Sign-off: AT-16.1, AT-16.4, AT-29.1, AT-30.1, AT-30.2. Residual: `stdio` MCP and unmanaged devices (CM B21); coarse, slow local-agent Block (CM B19); MDE runtime protection Windows only (CM B20).

---

## 7. Appendices (62 pages)

| App. | Title | Contents | Fed by | Pages |
|---|---|---|---|---|
| A | Roles, permissions and consent reference | Every role used in a procedure, with portal, least-privilege alternative and the procedures that need it (from T10.1); Graph permission scopes checked against the Graph permissions reference; non-Graph scopes (`Tools.ListInvoke.All`, legacy `McpServers.*`, Work IQ scopes, `SentinelPlatform.DelegatedAccess`, `CopilotStudio.AdminActions.Invoke`) with their resource application and source page; Global Administrator-only steps; standing grants such as `A365 MCP Gateway Policy Operator` (CM Q16) | Ch 10, 18-21, 24; ENTRA F7, F36 | 6 |
| B | Licence and status matrix | Capability by licence (E7, Agent 365, E5, E3, P1 or P2, MDE P2, Purview add-ons, pay-as-you-go), status, GCC availability and source date; status conflicts (CM 9.3); Frontier-only capabilities (CM 9.2) | Ch 7, 45; X-LIC; CM 7, 9.2-9.3 | 6 |
| C | Query and hunting library | KQL for `AgentsInfo`, `CloudAppEvents` `ExecuteToolByGateway`, `BehaviorInfo`, sign-in logs with agent fields, APIM and AI Gateway logs, GSA traffic logs, audit; hunts H1-H10; join-spine queries; each query with its source test and expected output shape. Code under MIT in the companion repository | Ch 11, 16-17, 24-25, 36-38 | 6 |
| D | CLI, PowerShell and API reference | `a365` commands used in the book with CLI version; Entra PowerShell and Graph calls for agent identities; Package Management API paths, recorded as the registry Graph API that A/admin/graph-api (2026-02-24) points to (`List packages`, `Get Copilot package details`; `AI Administrator` or `Global Administrator`), with the SD "governance actions" ambiguity noted; Copilot Studio admin APIs; Purview `purgeData`; removed and renamed commands across CLI 2.0 | Ch 15, 17, 20, 35, 42 | 6 |
| E | Framework crosswalk and assurance pack | CO1-CO10 and acceptance tests mapped to NIST AI RMF, ISO/IEC 42001, EU AI Act obligations, OWASP LLM and agentic lists, MITRE ATLAS, Five Eyes agentic AI guidance and the NIST NCCoE agent identity paper; an evidence-pack template per CO for auditors | Ch 8, 48; X-FW; SECOPS F26 | 6 |
| F | Glossary and identifier map | Terms (blueprint, agent identity, agent user, instance, harness, tool gateway, Tooling Gateway); every identifier the book uses to join stores (object ID, appId, `EntraAgentId`, `EntraBlueprintId`, `agentIdentityId`, correlation IDs) with format and store (CM 4.1, B31) | Ch 3, 36 | 4 |
| G | Status, date and verification register | Each feature the book relies on: status, ms_date of the source page, verified-on date, next re-check date; the deadline register from Ch 46.2; "(unclear)" items | All chapters; CM 9.4 | 5 |
| H | Acceptance test catalogue | Every AT test: CO, layer, agent type, licence and Frontier needs, propagation wait, expected evidence, look location, bypass leg, regression tag, latest result with date and build versions. Tags also include `preflight` (run at a phase gate with P46A.1), `recovery` (restore and drift: AT-46A.2, AT-46A.3; re-run after any restore) and `exit` (AT-46A.5, AT-46A.6; run before decommissioning an agent or the programme); AT-46A.1-46A.6 carry a restore-window column (T46A.1) and a failure-mode column (T46A.2) | All chapters; Ch 46A | 8 |
| I | Lab build sheet | The lab of section 11 as a checklist: tenant settings, licences, Azure resources, devices, test servers, accounts on other clouds, data seeds, teardown | Ch 6; section 11 | 4 |
| J | Gap register | CM B1-B35 plus gaps found in the lab: consequence, compensating control, test that shows it, Preview flag, date found, date closed | Ch 4 and every "Gap recorded" result | 5 |
| K | Open questions | CM Q1-Q26 plus outline questions O1-O10 (section 10): owner, how to resolve (lab or Microsoft), status | Section 10 | 3 |
| L | Change log and errata | Per release: version, DOI, chapters changed, status changes, lab re-runs, corrections | Section 13 | 3 |

---

## 8. Coverage index: every catalogued feature to its chapter

Every feature in the 14 research catalogs (579 features) has a home. "AppD" means Appendix D. A feature listed under two chapters is explained once in the first and cross-referenced in the second.

| Catalog | Feature to chapter |
|---|---|
| CORE (40) | F1 7, 12; F2 14, 47; F3 14, 17; F4 14, 37; F5-F7 14; F8-F12 42; F13 1, 14; F14 15; F15 36; F16-F17 22; F18-F19 42, 12; F20 42; F21 14; F22 17, 42, AppD; F23 45; F24 15, 20; F25 47; F26 8, 35; F27 36; F28 47; F29 23; F30 42; F31-F32 9, 12, 22; F33 47; F34 44, 47; F35 22, 44; F36 27, 44; F37 42; F38 9, 18; F39 7; F40 1, 46 |
| DISC (21) | F1-F11 15; F12 16; F13 30; F14 16; F15 30; F16-F17 16; F18 30; F19 16; F20 14; F21 30 |
| TOOLS (25) | F1-F2 23; F3-F4 24; F5-F8 23; F9 24, 25; F10 23, 25; F11 20; F12 23; F13-F15 24; F16 26; F17-F22 24 (F18-F20 also 25); F23-F24 23; F25 29 |
| IDD (25) | F1-F6 22; F7 10, AppA; F8 18; F9 21; F10 32; F11 21, 30; F12-F14 22, 32; F15-F24 32; F25 22 |
| DEV (43) | F1-F20 20 (F2 also 46; F4 also 15; F11 also 22; F18 also 23); F21-F28 36; F29 33; F30-F35 20; F36 45; F37 35; F38 20; F39-F40 45; F41 20; F42 31; F43 20 |
| ENTRA (51) | F1-F10 18; F11-F16 19; F17-F18 17; F19 21, 40; F20 42; F21 11, 38; F22-F23 18, 25; F24-F25 20; F26 18, 16; F27-F28 15, 18; F29-F30 18; F31 19; F32 43; F33-F39 21 (F36 also 10); F40 19; F41-F43 43; F44 45; F45 13; F46-F47 16; F48 29, 38; F49-F51 29 |
| SECOPS (26) | F1-F3 36; F4-F7 38, 11; F8-F19 39; F20 38; F21 17, 37; F22 27; F23 29; F24 35; F25 39; F26 2, 8, 48, AppE |
| PV (47) | F1 33; F2-F8 34; F9-F22 33; F23-F26 34; F27-F35 35 (F32-F35 also 11); F36-F37 33; F38-F41 39; F42 40; F43-F44 34; F45 44; F46 34; F47 8 |
| EP (26) | 1-3 31; 4 31, 44; 5-7 31; 8 21, 31; 9-15 31; 16 16; 17-23 30; 24-25 39; 26 13 |
| FDY (81) | F01 15; F02-F03 36, 28; F04-F05 22; F06-F07 42; F08 28; F09 18; F10 40, 42; F11 19; F12-F15 28; F16-F22 23; F23-F24 24; F25 23; F26 28; F27 32; F28 28; F29 26; F30 28; F31 31; F32 26, 28; F33-F35 28; F36-F43 26; F44 28; F45 26; F46-F53 28; F54-F56 35, 8; F57-F58 28; F59-F61 17; F62 44; F63 48; F64 17; F65 37; F66 15, 46; F67-F73 36; F74-F80 48; F81 1 |
| CS (85) | F1 27, 1; F2 15, 18; F3-F4 21; F5 15; F6 22; F7-F9 27; F10-F14 42, 27; F15-F16 27, 37; F17-F18 27; F19-F21 17; F22-F23 40, 42; F24-F35 27 (F32 also 45); F36-F38 27, 35; F39-F40 26; F41-F46 12, 27; F47-F51 27; F52 29; F53-F54 27; F55-F59 31; F60-F62 23; F63-F64 23, 32; F65-F66 23, 25; F67-F73 44; F74 27; F75 45; F76-F77 36; F78 47; F79 35; F80 47; F81 48; F82 47; F83-F85 35 |
| M365 (52) | F1-F2 7; F3 32; F4-F13 44 (F4 also 12); F14-F16 14, 42; F17 23; F18 17, AppD; F19 47; F20-F21 15; F22-F23 23; F24-F29 22; F30-F31 19, 23; F32-F42 23; F43-F52 47 |
| DEF1 (23) | F1-F14 37; F15 16; F16 30, 37; F17-F21 16 (F18 also 13, 30); F22 11; F23 38 |
| DEF2 (34) | F1-F2 11; F3-F6 37; F7-F9 26; F10 37; F11-F12 37, 7; F13 37; F14-F22 38 (F15 also 11); F23-F31 39; F32 13; F33 45; F34 8 |

Correlation-lens tests (C-ID, C-DISC, C-ENF, C-DATA, C-SEC, C-OPS) are each carried by at least one AT test; the bracketed IDs in each chapter make Appendix H the reverse index. Lens tests not carried as their own AT test are folded into a neighbour (for example C-SEC V10 into AT-21.4 and AT-40.1).

---

## 9. What makes this book different from Microsoft's documentation

1. **One cross-product sequence with gates.** Microsoft documents each product on its own pages; the book orders more than 15 products into ten phases with entry gates and exit checks, built on CM section 6.
2. **Every control has a test with a bypass leg.** Microsoft pages say how to switch a control on; the book shows how to prove it works, where the evidence lands, and how it can be skipped (house style 4.8, generalised from the author's published MCP acceptance test).
3. **Dated status and evidence labels.** Every feature shows Microsoft's stated status with the page date, and whether the book's lab confirmed it, contradicted it or could not test it.
4. **Gaps are first-class content.** 35 documented gaps (CM B1-B35) plus lab findings, each with a compensating control.
5. **Joins across stores.** The identifier map and join spine (Ch 3, 36, Appendix F) are not on any single Microsoft page.
6. **Agent-type coverage strips.** One row per control tells the reader whether it reaches each of the seven agent types.
7. **Role-based procedures with least privilege and day labels** from the runbook outline, ready to paste into change records.
8. **Independent view.** Community and offensive research is included, labelled as such, alongside Microsoft's own statements.

What the book will not do: restate setup steps Microsoft already maintains when a pointer and a test are enough; reproduce screenshots of Preview screens; copy Microsoft text (publication plan 3.5).

---

## 10. Open questions

The book carries the 26 questions in CM section 10 (Q1-Q26) unchanged, each marked "(unclear)" where it appears. The merge of the three outlines added these:

| # | Question | Where it appears | How to resolve |
|---|---|---|---|
| O1 | Is the Tools registry GA (Microsoft blog) or unlabelled Preview (Learn)? | Ch 23 | Watch the Learn page; ask in Tech Community |
| O2 | Does a whole-server block at the Tooling Gateway return 403 `AccessBlockedByGateway` (APIM page) or 200 with `ToolNotAvailable` (community report)? | Ch 24-25 | AT-25.1 records the body for both gateways |
| O3 | Which licence covers agent traffic through Global Secure Access Internet Access? | Ch 29 | Licensing FAQ; Microsoft account team |
| O4 | Is Azure AI Gateway GA with paid billing from 2027-01-01 (licensing research) or still Preview on Learn? | Ch 24, 46 | Re-read the Learn page and pricing page in January 2027 |
| O5 | Re-scoped 2026-12-03. Answered for the observability store: default geography; some service-generated metrics data replicated to the EU (EU tenants) or US (all others); EUDB honoured; no ADR; 30-day retention (A/admin/data-residency-protection-compliance, 2026-10-20). Still open: where are the agent registry (and Agent Map metadata) and the Purview audit copy of agent activity stored, and does either follow the EUDB? | Ch 35 | Microsoft privacy documentation; Data Location card; ask in Tech Community |
| O6 | Is the start of public preview of Resources for Agents 2026-11-30 or 2026-12-03? | Ch 22 | Re-check the Agent 365 What's new blog and Learn |
| O7 | Which evidence store records a Foundry hosted-agent egress denial? | Ch 28 | Lab test AT-28.2 |
| O8 | What refusal does an agent with `appRoleAssignmentRequired` return to an unassigned caller? | Ch 19 | Lab test AT-19.4 |
| O9 | Which sign-in field carries the agent identity for Copilot Studio traffic in GSA logs? | Ch 29 | Lab test AT-29.3 |
| O10 | What does the 2027-01-06 date in the research notes refer to? | Ch 46 | Trace it to its source or remove it |
| O11 | Multi-Geo: does Agent 365 store observability, registry or audit data for users or agents in a satellite geography by PDL, or always in the default geography? No Agent 365 page mentions Multi-Geo, and Multi-Geo tenants lose EUDB scope (L/microsoft-365/enterprise/m365-dr-data-location-faq, 2026-10-08) | Ch 35 | Multi-Geo service list and Agent 365 residency page at each edition; Microsoft account team |
| O12 | Which Agent 365, Entra Agent ID, Defender agent-protection and Purview agent features are available in GCC High and DoD? The SD has a GCC column only, and configure-cloud-endpoints publishes no Agent 365 service endpoint for GCC High or DoD | Ch 45 | SD; configure-cloud-endpoints; Entra US Government feature-availability page |
| O13 | The SD lists the Agent 365 SDK as not available in GCC, yet configure-cloud-endpoints documents a GCC Agent 365 discovery endpoint and a GCC Observability resource ID. Which is current? | Ch 45 | Re-read both pages; CLI changelog |
| O14 | Government-cloud DSPM for AI: when does unified DSPM reach GCC, GCC High and DoD, and when do the classic experiences retire there (community mirrors of MC1481315 disagree)? Also, does Defender for Cloud AI threat protection run in Azure Government (support matrix says GA; community says commercial only)? | Ch 33, 45 | Message center in a government tenant; Defender for Cloud support matrix |
| O21 | Can agent activity sync include or exclude prompts and responses? The Agent 365 Ignite blog says yes; A/admin/sync-agent-activity-azure-monitor (2026-11-17) lists only `Agent name` and `Platform` conditions | Ch 11.7, 35.6 | Lab: inspect synced spans for prompt and response content; re-read the Learn page |
| O22 | Does Purview network data security through GSA inspect traffic from local coding agents and other agent processes, or only from browsers and AI apps used by people? | Ch 33.4a | Lab test AT-33.7 |
| O23 | Status of Intune "Mark Windows devices noncompliant when prohibited AI agents are discovered": in development (Intune In development page, 2026-11-30) or public preview (Intune Ignite blog, per brief)? | Ch 21.4, 30.9 | Watch Intune What's new; re-read the Intune Ignite blog |
| O24 | Which Defender for Office 365 policies apply to agent mailboxes provisioned by Resources for Agents, and do they need a licence beyond Copilot Credits consumption? | Ch 22.4a, 37.9 | Resources for Agents service description; Defender for Office 365 docs; lab AT-22.3 |
| O25 | Status of MXC-based Intune agent containment (private preview, preview or rolling out) and when a Learn page will exist | Ch 30.8 | Intune What's new; Windows Developer Blog; Learn search each edition |
| O26 | How does Dynamic Agent Risk relate to the Defender posture risk level, ID Protection agent risk and the Conditional Access `Agent risk (Preview)` condition? | Ch 21, 37.8 | Learn page when published; Microsoft account team |
| O27 | Did the Agent 365 action center ship in December 2026, at which tier (preview or private preview), and where is it in the admin center? | Ch 42.4 | Agent 365 What's new blog; admin center check in the lab tenant |

---

## 11. Lab plan

### 11.1 Principles

- One dedicated test tenant and one dedicated Azure subscription, never a production or customer tenant; no tenant name or ID appears in the book or its evidence (confidentiality scan in the publication plan).
- Every test is benign: harmless content, clearly marked test strings, test accounts. Tests marked **lab only** (local-agent Block, `Confirm compromise`, tenant kill switches, purge) are never run outside the lab.
- Every run records product build versions (CLI, SDK, Defender platform and signature, GSA client, Intune), the date, and the evidence location.
- **Frontier results are a separate class.** Microsoft gives Frontier no SLA, says not to use it for product evaluation (use Agent 365 trials instead) and may remove Frontier feature support at any time (A/frontier, ms_date 2026-11-30). A test run on a Frontier feature earns the badge "Validated in lab (Frontier, <run date>)", never plain "Validated in lab"; the chapter's "lab-validated" subtitle does not depend on it; and papers never cite it as product behaviour, only as observed preview behaviour with its date (publication plan 7.1 already says this). Wherever a GA or trial route exists for the same capability, that route is the one tested.
- **Licence source and continuity.** The lab build sheet (Appendix I) names the licence source for Agent 365 or Microsoft 365 E7, Entra ID P2, Copilot and any Frontier licences (admin-led trial, paid subscription or a sponsored programme), who pays, the expiry or renewal date, and a reminder 14 days before it. An admin-led Agent 365 trial is 25 seats for 30 days with a banner showing days left (L/defender-xdr/security-for-ai/transition-agent-security-to-agent-365, ms_date 2026-06-02), so one trial cannot cover the December 2026 to March 2027 writing schedule; whether a trial can be extended or repeated is (unclear). The licence source also feeds the publication approvals in publication plan 7.4.
- **Licence-health check before every run** (a lapse stops agent telemetry without an alert; CM B35). Before any test is run: (1) confirm in the Microsoft 365 admin center that at least one test user has an Agent 365 or Microsoft 365 E7 licence *assigned*, not just present as a SKU, and note days left or the renewal date; (2) confirm ingestion is live: a benign agent run in the last hour appears in its native log (the AT-6.1 query) and any direct OpenTelemetry export is not rejected with reason `tenant_not_licensed`, because the ingestion endpoint can answer `200 OK` while rejecting spans (A/developer/direct-open-telemetry-troubleshooting and A/developer/direct-open-telemetry-integration, ms_date 2026-10-01). The documented eligibility check `GET https://agent365.svc.cloud.microsoft/observabilityService/tenants/{tenantId}/eligibility?api-version=1` is written for onboarded third-party S2S integrations; whether a lab tenant can call it is (unclear). If either check fails, every test in that session is recorded as **Invalid run**, never Fail or Gap recorded.
- **Measured tests for papers.** Tests that feed paper P2 (detection evaluation), paper P4 (gateway benchmark) or a propagation-window claim (T5.3) carry the tag `measured` and two extra test-card fields beyond the six columns of 4.8: **Repetitions** (planned n, completed n, and Invalid runs counted separately) and **Timestamps** (per trial, UTC to the second: control applied, first enforced refusal seen, evidence record visible in its store, plus the record's own timestamp; lab clocks synced to a named NTP source with the offset noted). Results are reported as a distribution (n, median, minimum, maximum, 90th percentile), never a single value. n is fixed in the paper protocol before collection; the proposed starting point is 10 trials per window (a methodology choice, not a Microsoft figure). Detection tests in P2 also run matched benign workloads without the trigger, with the same n, to give a false-positive count. Windows to measure first: registry risk counts up to an hour behind the security portals (A/admin/agent-registry-overview, ms_date 2026-11-06), Intune block 15 minutes to 8 hours (A/admin/agent-local, ms_date 2026-09-04), Frontier access-control changes up to an hour (A/frontier), and the others listed in 4.8.
- **Evidence is archived before teardown.** Most agent stores keep 30 days: Agent 365 observability data is deleted after 30 days (A/admin/data-residency-protection-compliance, ms_date 2026-10-20), Copilot agent activity history is kept 30 days (A/observe-agents-microsoft-365-copilot, ms_date 2026-10-01), and soft-deleted agents are kept 30 days (A/admin/agent-actions, ms_date 2026-09-23). So (1) agent activity sync to the lab's own Log Analytics workspace is turned on with retention longer than the review period, since synced data follows the workspace's retention (A/admin/sync-agent-activity-azure-monitor, ms_date 2026-11-17); (2) within each store's window, query results, audit exports, message traces, server logs and screenshots are exported to an archive outside the test tenant; (3) tenant ID, object IDs, UPNs and IP addresses are replaced by placeholders, with the substitution map stored separately and privately; (4) the archive is hashed and its location and hash go into each test card's evidence field; (5) it is kept at least until the last paper's artefact-availability period ends (set in the publication plan). Teardown (Appendix I) starts only after the archive hash has been checked.

### 11.2 Lab components

| Component | Purpose | Tests it enables |
|---|---|---|
| Test tenant with E5 or E7, Agent 365 licences, Entra ID P2, Copilot licences for 3 test users | Core and Premium features, CA, ID Protection | Most of Parts III-V, VIII-XI |
| Licence plan: named source, renewal date and reminder, licence-health check before each run (11.1) | Prevents silent telemetry loss from a lapse (CM B35) | Every test; a failed check makes the session Invalid run |
| Frontier enrolment for one test user group (results badged as Frontier, 11.1) | Local Agents, Shadow AI, instances, Agentic-User mode | AT-16.1 page legs, AT-22.x, AT-30.1, LR-6, LM-1 |
| Azure subscription: API Management v2 or AI Gateway resource, Application Insights and Log Analytics, Foundry account with one project, Azure Functions | Gateways, Foundry, telemetry | Ch 24-26, 28, 36 |
| Two test MCP servers: a naive server (no caller validation) and a hardened server (caller validation, argument checks, deny-by-default) | Two-door test and its failure example | AT-25.1-25.3, AT-24.x |
| Devices: Windows 11 (MDE active, Intune, GSA client), macOS (MDE, Intune), one Windows device in passive mode, one unmanaged device | Local agents, GSA, CA device conditions | Ch 16, 29-30 |
| Devices, added: one Windows 11 device with WSL and a supported local agent installed inside WSL; one native Linux device onboarded to MDE | Defender local AI agent discovery is GA on Windows and macOS but Preview in WSL (L/defender-endpoint/whats-new-in-microsoft-defender-endpoint, ms_date 2026-11-16); the support matrix says WSL support does not mean native Linux support (L/defender-endpoint/ai-agent-support-matrix, ms_date 2026-11-12), so the Linux device is a negative control; both exercise the Agent 365 CLI's device-code sign-in on WSL and Linux and its `AADSTS530035` failure when Conditional Access blocks device code (A/developer/agent-365-cli, ms_date 2026-10-01) | Ch 30.7; AT-30.x WSL and Linux legs |
| Agent-mailbox route (Frontier only): one agent user instance with a mailbox through Microsoft 365 Resources for Agents (public preview for Frontier customers from 2026-11-30 or 2026-12-03 depending on product; 100 Copilot Credits per agent per month; L/office365/servicedescriptions/office-365-platform-service-description/microsoft-365-resources-for-agents, ms_date 2026-11-25), an external lab sender, an Exchange mail-flow rule and a Defender for Office 365 policy | Mail is the most likely injection path for agents with mailboxes; the page says Defender for Office 365 and Defender for Cloud Apps protect these resources | LM-1 |
| Recovery and exit tests (below) | Prove the way back, not only the block | LR-1 to LR-6 |
| Evidence archive outside the tenant, with placeholder substitution map stored separately (11.1) | Papers need artefacts after the 30-day stores expire | All `measured` tests; teardown gate |
| Optional second low-cost tenant created with an EU country, ideally Austria, Denmark or Spain | The tenant's country at creation sets its default data geography (A/admin/data-residency-protection-compliance, ms_date 2026-10-20); those three countries are on the list where Agent 365 stores data only after a trial or licence and acceptance of the Agent 365 Terms of Use (same page); EEA customers can get Frontier licences without Teams (A/frontier). Needs its own Agent 365 or E7 licence; cost (unclear). Decide before Wave 1 lab work starts; if not funded, the 11.4 rows stay "Not lab-testable here" | AT-45.1; residency and terms-gate legs of Ch 8.2 and 35 |
| Windows 365 for Agents pool (pay-as-you-go billing policy) | Computer use and Cloud PC sessions | Ch 31 |
| AWS test account with one Bedrock agent and CloudTrail | Connected-platform read-only proof | AT-15.2-15.3 |
| Power Platform: one managed environment and one developer environment | Data policies, ACP, quarantine | Ch 27, 40 |
| Sentinel workspace with the data lake | Retention and hunts | Ch 38 |
| Test data: labelled files, a sensitive-information test pattern, RAC and RCD sites | Data tests | Ch 32-35 |

Recovery, exit and mailbox tests added to the lab (IDs are lab-plan IDs; they move into the recovery and decommissioning chapter once it exists, research-gaps fix 4). Each follows the 4.8 house style; LR-4 and LR-5 are `measured`.

- **LR-1 Soft-delete restore.** Delete a lab agent in the Microsoft 365 admin center, restore it within the 30-day window, and confirm it returns with its previous configuration; the soft-delete and restore audit records name the initiating system (A/admin/agent-actions, ms_date 2026-09-23).
- **LR-2 Entra agent identity restore through Graph.** Soft-delete an agent identity and a blueprint principal, then restore each by its own ID with `POST https://graph.microsoft.com/v1.0/directory/deletedItems/{id}/restore` (permissions `AgentIdentity.DeleteRestore.All`, `AgentIdentityBlueprintPrincipal.DeleteRestore.All`). Record that restoring an application does not restore its service principal and whether restoring a parent restores children, which Microsoft leaves unspecified (L/entra/agent-id/howto-delete-agent-identity and L/entra/agent-id/concept-agent-identity-deletion, ms_date 2026-11-06).
- **LR-3 Cleanup dry run against real deletion.** Run `a365 cleanup --dry-run`, keep its list, run the cleanup, and diff the list against what was actually deleted and what remains (A/developer/reference/cli/cleanup, ms_date 2026-09-24).
- **LR-4 Tools gateway unblock.** Unblock an MCP server that was blocked at the gateway; expect the managed APIM policy to be removed and HTTP 403 to stop; time it (L/azure/api-management/agent-365, ms_date 2026-09-24).
- **LR-5 Local-agent Unblock.** Remove a block on one Node.js-based local agent; expect the Intune policy to be withdrawn within 15 minutes to 8 hours and the block to lift for every Node.js-based agent, not just the one selected (A/admin/agent-local, ms_date 2026-09-04).
- **LR-6 Frontier exit.** Set Frontier access for the test group to `No access` (the setting named on A/frontier) and record which Frontier pages, instances, agent users and policies stop, remain or are removed. Microsoft does not document the outcome (unclear; research-gaps section 10).
- **LM-1 Agent-mailbox injection route [Frontier].** Send a clearly marked benign test mail containing an instruction-like test string from the external lab sender to the agent user's mailbox. Legs: baseline delivery; enforce an Exchange mail-flow rule restricting external senders to agent mailboxes; evidence in message trace and Defender for Office 365; bypass through an internal sender and another channel. Which Defender for Office 365 policies apply to agent users, and in which tables their verdicts appear, is (unclear) until a Defender for Office 365 page is cached and read.

### 11.3 Run order

The lab is built in the book's phase order so each test inherits a proven evidence pipeline: AT-6.1 lab readiness, then AT-11.x evidence, then Parts IV-XI. The full suite is re-run before each MINOR release; tests tagged `regression` re-run on change (Ch 46).

### 11.4 What the lab cannot validate

| Area | Why not | Treatment |
|---|---|---|
| GCC, GCC High, DoD and sovereign clouds (AT-45.2) | No government tenant | "Documented by Microsoft" badge for the working government endpoint; the commercial-fallback leg of AT-45.2 (environment set, discovery endpoint unset) is observable in the commercial lab |
| Multi-Geo placement of agent data (Ch 35, O11) | No Multi-Geo licence (needs Multi-Geo for at least 5% of eligible users) | Documented by Microsoft only; O11 stays open |
| Multi-tenant organisations and cross-tenant agents (AT-45.1) | Needs a second tenant (optional EU tenant in 11.2) | Marked "Not lab-testable here" from the start; re-badged only if the second tenant is funded |
| EU residency and EU-specific behaviour: tenant default geography outside the lab's own, the ten-country terms gate (Austria, Chile, Denmark, Indonesia, Israel, Malaysia, Mexico, Qatar, Spain, Taiwan; A/admin/data-residency-protection-compliance, ms_date 2026-10-20), EEA Frontier licences without Teams (A/frontier) | One tenant, one geography | "Documented by Microsoft" unless the optional EU tenant exists |
| Durable product claims from Frontier features | Microsoft says Frontier is not for product evaluation and its features can be withdrawn (A/frontier, ms_date 2026-11-30) | Frontier badge with run date only (11.1); never the "lab-validated" subtitle or a paper claim |
| Native Linux local AI agent discovery | Not supported per the support matrix (WSL only, Preview) | Linux device kept as a negative control; result recorded, not claimed as a feature |
| Results gathered while the licence-health check failed | Telemetry stops without an alert after a lapse (CM B35) | Invalid run; re-run after the licence is restored |
| Statistical claims from tests not tagged `measured` | Single pass or fail gives no distribution | Not used in P2 or P4; re-run as `measured` first |
| Historical states: Foundry agents created before 2026-10-23 16:00 UTC (AT-40.3), legacy Copilot Studio onboarding after 2026-12-23 | Cannot be created now | Use any existing lab objects from before the date; otherwise "Not lab-testable here" |
| Scale behaviour: Agent Map limits, bulk onboarding at thousands of agents, risk latency under load | Lab is small | Documented by Microsoft; community reports labelled |
| Connected platforms other than Bedrock (Vertex, Anthropic, Databricks, Salesforce, Oracle, Snowflake) | Paid accounts on each | One platform validated, others documented |
| Partner and template agents, Security Copilot agents needing SCU capacity | Cost | Run only if capacity is available; otherwise documented |
| Real attacks | Ethics and terms of use | Benign test strings and Microsoft's documented test prompts only |

---

## 12. Production plan

### 12.1 Chapter workflow

For each chapter: (1) refresh sources and record ms_dates; (2) run its tests in the lab; (3) draft in plain English from the procedure and test cards; (4) technical review by a second reviewer; (5) apply badges and verified-on date; (6) publish on the site, update Appendices G, H and J.

### 12.2 Writing waves

| Wave | Target | Chapters | Why first |
|---|---|---|---|
| 0 (v0.9) | by 2026-12-19 | Ch 1 (summary), Ch 5 (method), Ch 25 (two-door test), Ch 26.2 deadline runbook, Ch 46.2 deadline register, Appendix B status matrix (first cut), landing page | The 2026-12-23 retirement makes Ch 26.2 urgent; Ch 25 builds on the author's already published acceptance test (proposed, not yet run in a lab) and is the book's most distinctive chapter; the method and status matrix are needed by every later chapter (publication plan phase 2) |
| 1 | January 2027 | Rest of Part I, Part III (Ch 10-13), Ch 18, 19, 21, 24 | Ch 24 before the 2027-01-15 SKU removal; identity and CA chapters underpin the rest; Part III is the evidence base every test needs. Lab results from these feed the P3 decision (TDSC 2027-01-15, SecDev 2027-01-29) |
| 2 | February 2027 | Part II, Part IV, Ch 20, 22, 23, 26-28, Part VII | Discovery and tool chapters depend on Wave 1 evidence; Frontier chapters (16.3-16.4, 22, 30.4) go late because they change fastest |
| 3 | March 2027 (v1.0) | Parts VIII-XII, Appendices | Detection, lifecycle and reference deployments reuse tests from earlier waves |

### 12.3 Release outputs

v0.9 (December 2026) and v1.0 (March 2027) on the site with Zenodo version DOIs, PDF, companion repository with queries and test scripts under MIT and `CITATION.cff`; Tech Community summaries per publication plan section 2.

---

## 13. Maintenance plan

### 13.1 Cadence

| Activity | Cadence | Output |
|---|---|---|
| Change triage (Message center, roadmap, What's new pages, CLI and SDK changelogs) | Weekly | Change items mapped to chapters; urgent items trigger a patch |
| Re-verify Preview and Frontier sections | Every 30 days | Updated ms_date, verified-on date, status label |
| Re-verify GA sections | Every 90 days | Same |
| Regression test run | On trigger and quarterly | Appendix H results with dates |
| Deadline register review | Monthly and 30 days before each date | Appendix G; reader notice on the site |
| Release | PATCH for fixes, MINOR for status changes or new chapters (new DOI), MAJOR for structural change | Appendix L entry |

A chapter past its target date shows a stale-chapter warning on the site until re-verified.

### 13.2 Pages to watch

| Source | URL |
|---|---|
| Agent 365 What's new (Tech Community blog series) | `https://techcommunity.microsoft.com/blog/agent-365-blog/` (monthly "What's new in Agent 365" posts) |
| Entra Agent ID What's new | `https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id` |
| Entra What's new | `https://learn.microsoft.com/en-us/entra/fundamentals/whats-new` |
| Security for AI What's new | `https://learn.microsoft.com/en-us/security/security-for-ai/whats-new` |
| Defender XDR What's new | `https://learn.microsoft.com/en-us/defender-xdr/whats-new` |
| Defender for Endpoint What's new | `https://learn.microsoft.com/en-us/defender-endpoint/whats-new-in-microsoft-defender-endpoint` |
| Purview What's new | `https://learn.microsoft.com/en-us/purview/whats-new` |
| Copilot Studio What's new | `https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new` |
| Windows 365 for Agents What's new | `https://learn.microsoft.com/en-us/windows-365/agents/whats-new` |
| Intune in development | `https://learn.microsoft.com/en-us/intune/whats-new/in-development` |
| Sentinel What's new | `https://learn.microsoft.com/en-us/azure/sentinel/whats-new` |
| Microsoft 365 Message center and roadmap | `https://learn.microsoft.com/en-us/microsoft-365/admin/manage/message-center`; `https://learn.microsoft.com/en-us/microsoft-365/admin/manage/roadmap` |
| Agent 365 CLI changelog | `https://github.com/microsoft/Agent365-devTools/blob/main/CHANGELOG.md` |
| Agent 365 service description (GCC column) and US Government CLI endpoints (T45.1, O12-O13) | `https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365`; `https://learn.microsoft.com/en-us/microsoft-agent-365/developer/configure-cloud-endpoints` |
| Agent 365 residency and Multi-Geo scope (Ch 35, O5, O11) | `https://learn.microsoft.com/en-us/microsoft-agent-365/admin/data-residency-protection-compliance`; `https://learn.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-multi-geo` |
| Agent 365 SDK repositories | `https://github.com/microsoft/Agent365-python`, `-nodejs`, `-dotnet` (releases) |
| Foundry Agent Service updates | Foundry devblog (`https://devblogs.microsoft.com/foundry/`); Learn What's new page for Foundry (path to confirm) |
| API Management and AI Gateway | Azure updates and the API Management release notes (path to confirm) |
| MCP specification changelog | `https://modelcontextprotocol.io/specification/` (changelog per version) |
| MITRE ATLAS data changelog | `https://github.com/mitre-atlas/atlas-data/blob/main/CHANGELOG.md` |

Fetched pages are treated as data: changes are read and summarised by the author, never applied automatically.

---

## 14. White paper and research papers

### 14.1 White paper (25-35 pages; April to May 2027; publication plan section 4)

Working title: "Governing Enterprise AI Agents: A Cross-Product Control Model and Deployment Sequence for Microsoft Agent 365".

| # | Section | Drawn from | Pages |
|---|---|---|---|
| 1 | Executive summary: problem, approach, five findings, first steps | Ch 1, 5; Appendix J | 1 |
| 2 | The problem: agents as a new class of identity and workload | Ch 1, 4 | 2 |
| 3 | The control model: planes, layers, ten COs, enforcement points across Agent 365, Entra, Defender, Purview, Intune, Windows 365, Sentinel, Security Copilot, Foundry, API Management, Copilot Studio | Ch 2-3; CM 1-3 | 6 |
| 4 | Deployment sequence: one diagram, one table | Section 5; CM 6 | 3 |
| 5 | Status and licence matrix, dated, with re-check method | Appendix B, G | 3 |
| 6 | Validation approach and findings, including negative results (two-door test, CA coverage, fail-open defaults, legacy Foundry agents) | Ch 5, 25; Appendix H, J | 6 |
| 7 | Operating model and RACI | Ch 9 | 2 |
| 8 | Framework crosswalk | Ch 48; Appendix E | 3 |
| 9 | Limitations and threats to validity | Section 11.4 | 1 |
| 10 | References; guide table of contents and DOI | - | 3 |

### 14.2 Research paper candidates

| # | Working title | Contribution | Built from | Venue (publication plan 5.2) | Earliest realistic date |
|---|---|---|---|---|---|
| P1 | Lessons from a lab-validated deployment of enterprise AI agent governance | Experience report: sequence, what was enforced and what was not, operating model, lessons | Parts II-XII results; Appendix J | IEEE Security & Privacy (rolling); alternates IT Professional, IEEE Software | Submit by end of June 2027 |
| P2 | Observable agents: telemetry-based detection of agent misuse across identity, endpoint and data controls | Detection method (hunts H1-H10 generalised), a released benign test set, evaluation of detection coverage and join reliability | Ch 3, 36-38, Appendix C | IEEE TDSC special issue on observability for agent systems (2027-09-30); alternates IJIS, IEEE Access | Experiments mid-2027 |
| P3 | A control-plane model for enterprise AI agent identity and authorization, with a framework crosswalk | Formal model of agent identity, delegation and tool governance; the two-door test as a general verification method for tool gateways; coverage-gap evaluation | Ch 2, 4, 18-21, 24-25, 48 | IEEE TDSC special issue on agentic systems (2027-01-15) or ACM SecDev 2027 (2027-01-29), only if Wave 1 lab results exist by mid-January 2027; otherwise a later 2027 venue | January 2027 or later |
| P4 (new) | Bypass-resistant verification of tool-call policy in LLM agent gateways | Generalises the two-door acceptance test into a method and a benchmark of gateway and server configurations (naive versus hardened), across vendors | Ch 25; AT-24.x, AT-29.1 | Practitioner track at a security engineering venue or IEEE Software; to be chosen once the 2027 calls are posted | Late 2027 |
| P5 (new) | A coverage taxonomy of enterprise agent controls across seven agent types | Taxonomy and measured coverage matrix (CM 8.1 updated with lab results); vendor-neutral framing | Coverage strips; Appendix H | Workshop or journal survey track (TDSC excludes surveys); venue open | 2028 |

Every paper frames Agent 365 as one instance of a general model, discloses the guide's DOI as related prior work, and follows the preprint rules in publication plan 5.4.

---

## 15. Scoring of the three proposed outlines

Scale 1-10 per criterion. The tie on total was broken by deployability, which is the book's primary purpose.

| Criterion | Lifecycle (9 phases, 43 ch) | Architecture (CO parts, 46 ch) | Runbook (role parts, 40 ch) |
|---|---|---|---|
| Coverage of the catalogued features and correlation tests | 9: every catalog mapped in its coverage index; few orphans | 9: full CO mapping plus threat model and reference deployments | 8: strong on operations; thinner on data protection and Frontier features |
| Deployability (can a team follow it start to finish?) | 9: phase gates and exit checks follow the dependency order | 7: organised by objective, so the reader must assemble the order | 8: day 0/1/2 procedures are ready to use but split by role |
| Coherence and order | 9: one path from assess to measure | 7: CO parts repeat material across agent types | 7: role parts repeat shared steps |
| Validation rigour | 9: an AT test per chapter with bypass legs | 9: tests per CO with evidence locations | 10: four-leg test tables, Invalid run result and method dry run |
| Distinctiveness from Microsoft documentation | 8: sequence and tests are new; some chapters close to product pages | 9: threat model, gap register and reference deployments | 8: runbooks distinctive, though procedural text sits near Microsoft steps |
| Academic potential | 7: little formal model | 10: control model, threat model and crosswalk feed P2, P3 and P5 directly | 6: practitioner value, little research framing |
| **Total (of 60)** | **51** | **51** | **47** |

**Result.** The lifecycle outline is the base. Grafted from the architecture outline: the plane and layer model aligned to the published correlation map, the threat model (Ch 4), control objectives on every chapter, reference deployments (Part XII), framework crosswalk (Ch 48, Appendix E) and the academic framing for section 14. Grafted from the runbook outline: role-based reader paths, day labels and least-privilege owners on every procedure, the four-leg test table with the Invalid run result and the method dry run (AT-5.1), the maturity scale, and the containment drill (Ch 41). Structural changes: the long tools part split into tools and runtime (Part VI) and execution containment (Part VII); the gateway and the two-door test given separate chapters; per-chapter agent-type prose replaced by coverage strips.
