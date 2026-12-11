---
title: "Deadline runbook: legacy Copilot Studio real-time protection onboarding retires 2026-12-23"
slug: "copilot-studio-protection-retirement"
part: "Part VI. Phase 5: Constrain tools and the agent runtime"
chapter: "26.2"
order: 26.2
summary: "Before 2026-12-23, disable the legacy Copilot Studio onboarding in Defender, then re-create and enable your blocking rules; old settings do not migrate."
draft: true
since: "0.9"
last_verified: 2026-12-10
applies_to:
  licenses: ["Microsoft Agent 365 or Microsoft 365 E7"]
  roles: ["Security Administrator", "Power Platform Administrator", "AI Reader"]
control_objectives: ["CO4", "CO7"]
features:
  - name: "Defender real-time protection for Copilot Studio agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Defender real-time protection for Agent 365 Tooling Servers"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Defender real-time protection for Foundry agents"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Legacy Copilot Studio onboarding for Defender real-time protection"
    status: "Deprecated"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Automatic tenant-level onboarding of Copilot Studio agents to real-time protection"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
  - name: "Security for AI agents in Microsoft Defender (Get started)"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
  - name: "Defender threat detection for AI agents (agent activity in CloudAppEvents)"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
  - name: "BehaviorInfo advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table"
    source_date: 2026-01-12
  - name: "BehaviorEntities advanced hunting table"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorentities-table"
    source_date: 2026-01-12
  - name: "Microsoft Entra Agent ID"
    status: "GA"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
  - name: "Copilot Studio external threat detection"
    status: "Preview"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider"
    source_date: 2026-12-01
  - name: "Copilot Studio built-in prompt-injection protection (UPIA and XPIA)"
    status: "Unclear"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider"
    source_date: 2026-12-01
  - name: "Copilot Studio standard harness"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview"
    source_date: 2026-11-13
  - name: "Harness column in the Power Platform admin center agent inventory"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/manage-usage-microsoft-copilot-harness"
    source_date: 2026-10-28
  - name: "Power Platform inventory"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/power-platform/admin/power-platform-inventory"
    source_date: 2026-11-06
  - name: "Advanced hunting in Microsoft Defender"
    status: "No label"
    evidence: "documented"
    source: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview"
    source_date: 2026-11-09
sources:
  - key: "defender-rtp"
    title: "Protect AI agents in real time using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection"
    source_date: 2026-07-01
    accessed: 2026-12-03
  - key: "defender-transition"
    title: "Transition Microsoft Copilot Studio and Microsoft Foundry agent security capabilities to Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365"
    source_date: 2026-06-02
    accessed: 2026-12-03
  - key: "mda-rtp-legacy-url"
    title: "Protect AI agents in real time using Microsoft Defender (former Defender for Cloud Apps URL)"
    url: "https://learn.microsoft.com/en-us/defender-cloud-apps/real-time-agent-protection-during-runtime"
    source_date: 2026-07-01
    accessed: 2026-12-03
  - key: "defender-ai-get-started"
    title: "Enable security for AI agents using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai"
    source_date: 2026-10-30
    accessed: 2026-12-03
  - key: "defender-ai-inventory"
    title: "Discover AI agents and assess security posture using Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory"
    source_date: 2026-12-01
    accessed: 2026-12-10
  - key: "xdr-agent-detect"
    title: "Detect and investigate threats to AI agents using Microsoft Defender (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection"
    source_date: 2026-08-07
    accessed: 2026-12-03
  - key: "defender-behaviorinfo"
    title: "BehaviorInfo (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table"
    source_date: 2026-01-12
    accessed: 2026-12-03
  - key: "defender-behaviorentities"
    title: "BehaviorEntities (Preview)"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorentities-table"
    source_date: 2026-01-12
    accessed: 2026-12-03
  - key: "xdr-ah-overview"
    title: "Proactively hunt for threats with advanced hunting in Microsoft Defender"
    url: "https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview"
    source_date: 2026-11-09
    accessed: 2026-12-03
  - key: "entra-agentid-whats-new"
    title: "What's new in Microsoft Entra Agent ID"
    url: "https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id"
    source_date: 2026-12-06
    accessed: 2026-12-10
  - key: "cs-agent-id"
    title: "Microsoft Entra Agent IDs for Copilot Studio agents"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities"
    source_date: 2026-08-21
    accessed: 2026-12-03
  - key: "cs-whats-new"
    title: "What's new in Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new"
    source_date: 2026-11-04
    accessed: 2026-12-03
  - key: "cs-harnesses"
    title: "Harnesses in Copilot Studio"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview"
    source_date: 2026-11-13
    accessed: 2026-12-03
  - key: "cs-external-threat-detection"
    title: "Enable external threat detection and protection for Copilot Studio custom agents (preview)"
    url: "https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider"
    source_date: 2026-12-01
    accessed: 2026-12-03
  - key: "pp-copilot-harness-costs"
    title: "Manage costs for agents powered by the Microsoft Copilot harness"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/manage-usage-microsoft-copilot-harness"
    source_date: 2026-10-28
    accessed: 2026-12-03
  - key: "pp-inventory"
    title: "Power Platform inventory"
    url: "https://learn.microsoft.com/en-us/power-platform/admin/power-platform-inventory"
    source_date: 2026-11-06
    accessed: 2026-12-03
  - key: "learn-module-cs-rtp-u1"
    title: "Introduction (training module: Enable real-time protection for Copilot Studio agents)"
    url: "https://learn.microsoft.com/en-us/training/modules/enable-protection-copilot-studio-agents/1-introduction"
    source_date: 2026-04-21
    accessed: 2026-12-03
  - key: "learn-module-cs-rtp-u2"
    title: "Explore Copilot Studio AI agent protection (training module: Enable real-time protection for Copilot Studio agents)"
    url: "https://learn.microsoft.com/en-us/training/modules/enable-protection-copilot-studio-agents/2-explore-copilot-studio-ai-agent-protection"
    source_date: 2026-05-03
    accessed: 2026-12-03
  - key: "learn-module-cs-rtp-u3"
    title: "Enable protection in Microsoft Defender (training module: Enable real-time protection for Copilot Studio agents)"
    url: "https://learn.microsoft.com/en-us/training/modules/enable-protection-copilot-studio-agents/3-enable-protection-microsoft-defender"
    source_date: 2026-04-21
    accessed: 2026-12-03
  - key: "a365-sd"
    title: "Microsoft Agent 365"
    url: "https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365"
    source_date: 2026-11-18
    accessed: 2026-12-03
  - key: "a365-agent-actions"
    title: "Governance and lifecycle actions for agents available in Microsoft 365 admin center"
    url: "https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions"
    source_date: 2026-09-23
    accessed: 2026-12-03
---
On 2026-12-23 Microsoft retires the legacy Copilot Studio onboarding (Deprecated; Learn, 2026-07-01) for Defender real-time protection (Preview for Copilot Studio; Learn, 2026-07-01). Its blocking settings do not migrate.[^defender-rtp] To keep blocking, tenants that used it must disable it, then re-create and enable blocking rules before that date.[^defender-rtp] This runbook follows Defender's real-time protection page as read on 2026-12-03 and has not been lab-tested. An older page may disagree; see the conflict note.[^defender-transition]

> **Evidence status:** product statements are documented by Microsoft on the dated page cited; AT-26.4 and anything marked as the author's are not. The procedure and test are marked *Lab status: Not yet run*.

## Who is affected

Defender's notice covers tenants that used the "existing onboarding experience" for Copilot Studio.[^defender-rtp] Copilot Studio real-time protection inspects only tool invocations by agents on the standard harness (No label; Learn, 2026-11-13),[^defender-rtp] which runs rule-based agents and agent flows.[^cs-harnesses]

A Microsoft training module (2026-04-21) describes a Defender for Cloud Apps proxy for tool invocations.[^learn-module-cs-rtp-u3] Author's inference: this is the retiring onboarding, since the former Defender for Cloud Apps article opens the real-time protection page.[^mda-rtp-legacy-url] To test it, look for the module's App ID field and connection status at step 3.[^learn-module-cs-rtp-u3]

**Government Community Cloud (GCC).** Tool-invocation blocking and `BehaviorInfo` (Preview; Learn, 2026-01-12) are unavailable in GCC,[^a365-sd][^defender-behaviorinfo] so this runbook cannot restore blocking there (author's reading). Author's design: do not disable the old onboarding before 2026-12-23; ask Microsoft what replaces it, and record a compensating control.

## What changes and what does not migrate

Microsoft documents no export of the old settings (unclear).

| Aspect | Training module (2026-04-21; retiring onboarding, inferred) | Real-time protection rules (Learn, 2026-07-01) |
|---|---|---|
| What blocks | Defender for Cloud Apps, before the tool runs[^learn-module-cs-rtp-u3] | Enabled custom rules, by detection type and agent; the built-in **Default** rule only audits[^defender-rtp] |
| Record of a block | A blocked message to the user and an alert under **Incidents & alerts**[^learn-module-cs-rtp-u3] | A behavior (Defender data built from raw events) in `BehaviorInfo`, with what happened, why, and the agent, user and tool;[^defender-behaviorinfo][^defender-rtp] user message not documented (unclear) |

Microsoft replaced alerts from Agent 365 real-time protection rules (GA for Tooling Servers; Learn, 2026-07-01; Preview on a 2026-09-23 admin page,[^a365-agent-actions] not followed here) with `BehaviorInfo` behaviors.[^defender-transition][^defender-rtp]

Of six threats the module's unit 2 (2026-05-03) lists,[^learn-module-cs-rtp-u2] two match no detection type (author's mapping): extracting system instructions or tool details, and external users misusing internal-only tools. Leaks through agent responses also go uncovered.[^defender-rtp] Give each gap an owner and a compensating control.

## Steps before 2026-12-23

### P26.4 Move Copilot Studio blocking to real-time protection rules [Preview]

| Field | Value |
|---|---|
| Owner role (least privilege) | Security Administrator (Microsoft Entra ID role) to onboard;[^defender-ai-get-started] role for steps 3 and 4 not stated (unclear). AI Reader for the step 1 inventory (No label; Learn, 2026-11-06);[^pp-inventory] Power Platform Administrator to change threat detection connections (viewing role unclear)[^cs-external-threat-detection] |
| Day label | Day 2 (change) |
| Prerequisites | Agent 365 onboarding[^defender-ai-get-started] and license;[^defender-transition] Security Administrator or higher;[^defender-ai-get-started] security for AI agents with the Microsoft 365 app connector[^defender-rtp] showing **Connected**[^defender-ai-get-started] |
| Status of features used | Preview: Copilot Studio real-time protection (Learn, 2026-07-01), external threat detection (2026-12-01), `BehaviorInfo` and `BehaviorEntities` (2026-01-12). Deprecated: legacy onboarding (2026-07-01). GA: Microsoft Entra Agent ID (2026-12-06).[^entra-agentid-whats-new] No label: security for AI agents (2026-10-30), standard harness (2026-11-13), **Harness** column (2026-10-28) |
| Steps | Below |
| Rollback | Rules only; step 3 has no documented undo (unclear) |
| Evidence produced | Chapter 5 workbook rows (P5.2) |
| Acceptance test | AT-26.4 |
| Verified on | 2026-12-03 (documentation only) |
| Lab status | Not yet run |

**Plan first** (author's design). Treat step 3 as one-way: first record each new rule's scope, exclusions and detection types. Rehearse steps 3 to 5 and AT-26.4 in any non-production tenant with the old onboarding. In **Scope**, name the agents the old setup protected; check their environments monthly for new agents. **All** also covers Foundry agents (Preview; Learn, 2026-07-01) and Agent 365 Tooling Servers,[^defender-rtp] so use it only if an agent cannot be named, after an audit period for those. Naming agents without an Entra agent ID is not documented (unclear). Run steps 3 and 4 in one window, blocking at once since the **Default** rule already audits all agents;[^defender-rtp] warn owners of agents without audit behaviors in `BehaviorInfo` that blocking is untested. Book the window by 2026-12-16, allowing for a support case. Microsoft gives no time zone (unclear), so finish by 2026-12-21 and re-read the notice that day.

1. **Inventory** (Documented by Microsoft: UI labels; author's design). In the Power Platform admin center, list agents under **Manage** > **Copilot Studio**, with their **Harness** column.[^pp-copilot-harness-costs] Give every agent not on the standard harness an owner and a compensating control.[^defender-rtp] Note which agents have an Entra agent ID (check in the Microsoft Entra admin center); only those appear under **Exclude**.[^defender-rtp] Agents created before Agent IDs became automatic keep app registrations unless migrated: May 2026 per the Agent ID page (2026-08-21), July 2026 per Copilot Studio What's new (2026-11-04); plan for May to July 2026.[^cs-agent-id][^cs-whats-new]
2. **Record the old settings** (Documented by Microsoft: UI labels; author's design). For Defender, the module shows a **Real time protection during agent runtime** section and its connection status under **System** > **Settings** > **Security for AI agents** (or **Security for AI**).[^learn-module-cs-rtp-u3] In the Power Platform admin center, threat detection is set per environment at **Security** > **Threat detection** > **Additional threat detection**;[^cs-external-threat-detection] the module uses **Security** > **Threat Protection** > **Microsoft Defender - Copilot Studio AI Agents**.[^learn-module-cs-rtp-u3] Check both. Record data sharing, **Azure Entra App ID**, **Endpoint link** and **Set error behavior** (default **Allow the agent to respond**),[^cs-external-threat-detection] plus any environment group setting (no steps documented; unclear). Treat generative-orchestration agents in environments that point at Defender as those the old setup protected.
3. **Disable the legacy onboarding** (Documented by Microsoft) in Defender under **Settings** > **Security for AI** > **Get started** > **Copilot Studio**, before re-creating the rules.[^defender-rtp] Microsoft names no control, success sign, undo or time for blocking to stop (unclear), so record the page before and after. Leave the **Get started** page's own **Enable** toggle on; **Off** stops AI agent data collection.[^defender-ai-get-started]
4. **Re-create and enable blocking rules** (Documented by Microsoft). Open **Settings** > **Security for AI** > **Policies & rules** > **Real-time protection** and select **Create rule**. On **Rule details**, turn **Status** on, fill in **Rule name** and **Rule description**, and select **Next**. Set **Scope** to **All** or named agents, with any exemptions under **Exclude**. Under **Detection types**, pick from **Secret exfiltration**, **Malicious content propagation**, **Evasion techniques** and **Unsafe email domain**, then select **Apply**. Select **Next**, review, and select **Create**.[^defender-rtp]
5. **Confirm** (Documented by Microsoft: UI labels; author's design). Check each rule's status, action and scope in the list, and its detection rules in the details pane, against your plan.[^defender-rtp] Then run AT-26.4.

**Power Platform side.** Whether the new rules need each environment's threat detection connection is undocumented (unclear); keep it until AT-26.4 passes there (author's design). Author's inference: if the old endpoint stops answering, **Set error behavior** applies. By default the tool runs when no decision arrives within one second; **Block the query** could block every tool call by generative-orchestration agents (classic agents skip the check).[^cs-external-threat-detection] Test with one benign tool call per recorded environment from such an agent after step 3 and after 2026-12-23.

## Agents without an enabled blocking rule after retirement [Preview]

Microsoft's notice says such agents run in audit mode (security alerts, no blocking).[^defender-rtp] The page also says the **Default** rule records behaviors.[^defender-rtp] Agent 365 rule alerts became behaviors,[^defender-transition] so whether these alerts reach **Incidents & alerts** is unclear; check both.

## The separate 2026-07-01 change

Microsoft's transition page (last updated 2026-06-02) said Agent 365 real-time protection **Block** rules would stop enforcing on 2026-07-01 until re-created under **Settings** > **Security for AI** > **Policies & rules** > **Real-time protection**.[^defender-transition] It limited that change to Agent 365, not Copilot Studio real-time protection through Defender for Cloud Apps.[^defender-transition] In the same window, confirm each old Agent 365 blocking rule has an enabled replacement (author's check).

## Two Microsoft pages may disagree

> **Conflict note.** If, as this guide infers, the legacy onboarding is the Defender for Cloud Apps path, two Defender pages disagree. The transition page (last updated 2026-06-02) says Copilot Studio real-time protection through Defender for Cloud Apps is unchanged for tenants that keep using it, with no action required.[^defender-transition] The real-time protection page (last updated 2026-07-01; read 2026-12-03) says the legacy onboarding retires on 2026-12-23 and asks for action.[^defender-rtp] The book follows the real-time protection page, because its body has later dates and the former Defender for Cloud Apps URL opens it.[^mda-rtp-legacy-url] This guide plans to re-read both pages on 2026-12-16 and on or after 2026-12-24.

## Automatic tenant-level onboarding [Preview]

Automatic tenant-level onboarding (Preview; Learn, 2026-07-01) was to start rolling out on 2026-11-22, for supported Copilot Studio agents in tenants with Security for AI agents on.[^defender-rtp] Microsoft gives no end date and does not say whether supported agents are standard-harness ones (unclear).

Author's inference: automatic onboarding brings auditing, not blocking, because the **Default** rule only audits and blocking needs an enabled custom rule.[^defender-rtp] To test it, check the rules list for any rule it adds.

## Licensing and role prerequisites

| Need | What Microsoft says |
|---|---|
| License | Since 2026-07-01, Defender's Copilot Studio agent security, real-time protection included, needs a Microsoft Agent 365 license (also called "Agent 365-eligible", undefined; unclear), sold stand-alone or in Microsoft 365 E7;[^a365-sd] tenants without one lost it.[^defender-transition] The training module (2026-04-21) still accepts Defender for Cloud Apps plus Copilot Studio licenses; this guide follows the later transition page.[^learn-module-cs-rtp-u1] |
| Service tier | Threat detection (Preview; Learn, 2026-08-07), alerts and tool-invocation blocking are Premium, not in the Core set included with a Microsoft cloud subscription, and not in GCC[^xdr-agent-detect][^a365-sd] |
| Roles | See the P26.4 card. Advanced hunting (No label; Learn, 2026-11-09): Security Reader or Global Reader (endpoint data follows Defender for Endpoint RBAC), or **Security data basics (read)** for the Alerts & behaviors tables[^xdr-ah-overview] |

## Rollback [Preview]

**Edit rule** and the toolbar's **Enable**, **Disable** and **Delete** manage rules.[^defender-rtp] Author's inference: disabling or deleting a custom rule returns the agent to the audit-only **Default** rule, which AT-26.4's negative leg tests. Do not roll back with a Defender toggle. **Enable** off on the **Get started** page stops data collection;[^defender-ai-get-started] **Security for AI Agents** off disables every Security for AI capability.[^defender-transition]

## Evidence to keep

Record these, with UTC time and operator, in the Chapter 5 workbook (P5.2) outside the tenant (author's design):

- the inventory (step 1) and old settings (steps 2 and 3);
- the **Real-time protection** list and details panes;
- the AT-26.4 query rows and **Incidents & alerts** entries.[^learn-module-cs-rtp-u3]

Keep real identifiers only there, protected as sensitive data, and record screens as UI paths (section 5.7); shared copies use placeholders such as `<tenant-id>`. Export within 30 days, the advanced hunting default for native Defender data.[^xdr-ah-overview]

## AT-26.4 Legacy migration check [Preview]

AT-26.4 [no correlation test] · Day 2 · COs: CO4, CO7 · Lab status: Not yet run · Expected result: Pass · Run after P26.4, before 2026-12-23, and again on the first working day after it. Purpose: shows, for one agent and detection type, that blocking comes from an enabled rule, not the legacy onboarding. Run it per re-created rule; a pass covers only the agent tested.

| Benign baseline | Control step | Expected evidence | Where to look | Bypass or negative leg | Restore and retention |
|---|---|---|---|---|---|
| A standard-harness, generative-orchestration test agent with an Entra agent ID, in an environment that points at Defender (step 2), calls a send-mail tool. The call runs and shows in `CloudAppEvents`.[^xdr-agent-detect] Trigger proof: exclude the agent from existing custom rules with the chosen detection type; the note 1 trigger then runs, and the **Default** rule records a matching behavior.[^defender-rtp] No matching behavior: change the trigger. Blocked: note 2 | Enable a rule for the test agent with that detection type,[^defender-rtp] then resend the trigger | No message is sent; a new behavior names what happened, why, and the agent, user and tool[^defender-rtp] | Rules page; the sending mailbox; **Investigation & response** > **Hunting** > **Advanced hunting** (query below)[^defender-ai-inventory] | Disable the rule and repeat. Expected (author's inference): as in the trigger proof.[^defender-rtp] Still blocked: note 2 | Delete the test rule and exclusions, then re-run the baseline. Export within 30 days |

```kusto
BehaviorInfo
| where Timestamp > datetime(<run-start-utc>)
| join kind=leftouter (
    BehaviorEntities
    | where Timestamp > datetime(<run-start-utc>)
    | project BehaviorId, EntityType, EntityRole, DetailedEntityRole, Application
  ) on BehaviorId
| project Timestamp, BehaviorId, ActionType, Title, Description, ServiceSource,
    DetectionSource, AccountUpn, EntityType, EntityRole, DetailedEntityRole,
    Application, AdditionalFields
| order by Timestamp asc
```

No documented column names the rule (unclear).[^defender-behaviorinfo][^defender-behaviorentities]

Run notes:

1. Put the trigger in the tool call's inputs.[^defender-rtp] Microsoft publishes no test trigger (unclear); use made-up values, such as a recipient at `example.net` for **Unsafe email domain**, never a live secret or malicious URL. Avoid **Evasion techniques**, whose triggers may look like the prompt injection that Copilot Studio's built-in protection (Unclear; Learn, 2026-12-01) blocks.[^cs-external-threat-detection]
2. Pass: the control leg blocks with a new behavior whose `ActionType`, `Title`, `Description` or `AdditionalFields` names the chosen detection type, not another control, and the negative leg runs. If no field names it, Pass rests on the negative leg; note (unclear).[^defender-behaviorinfo] Fail: no refusal in the control leg, as in [Chapter 5](/guides/agent-365/acceptance-test-method), or a trigger-proof or negative-leg block that no other enabled rule, **Set error behavior**, built-in protection or tool error explains (possibly the old path). Invalid run: one of those explains it; the baseline, trigger proof, **Connected** connector status,[^defender-ai-get-started] enabled **Default** rule or license-health check fails; or `BehaviorInfo` has no rows for any agent, since it needs Defender for Cloud Apps and User and Entity Behavior Analytics.[^defender-behaviorinfo]
3. The old setup protected only new sessions,[^learn-module-cs-rtp-u3] and Microsoft gives no time for rule changes to apply (unclear). Author's choice: after each change, send the trigger every 15 minutes, each in a new conversation, until the leg's expected block or run happens or 60 minutes pass, and allow 60 more minutes for behaviors.
4. Dependency leg (test tenant only; author's design): with the rule on, clear **Allow Copilot Studio to share data with your selected provider** (or turn off the module's **Enable Microsoft Defender - Copilot Studio AI Agents**) for the agent's environment, select **Save** and repeat the trigger.[^cs-external-threat-detection][^learn-module-cs-rtp-u3] Still blocked: the rule does not need that connection. Not blocked: it does; keep the step 2 connections. Then restore it from the step 2 record; the save fails if the provider does not authorize the app,[^cs-external-threat-detection] which step 3 may cause (author's inference).

## After 2026-12-23

On or after 2026-12-24, this guide plans to re-read the real-time protection page, move the legacy onboarding to Retired if the retirement took effect, and log the result, including any new date, in its changelog. Dates and re-check dates are in the [deadline register](/guides/agent-365/deadline-register); feature status is in the [status matrix](/guides/agent-365/status).

## How this chapter was made

This section was researched and drafted with AI assistance from Microsoft pages read on 2026-12-03. Each product statement was checked against its cited page. The author reviews and approves each chapter before release.

## Sources

[^defender-rtp]: Microsoft Learn, "Protect AI agents in real time using Microsoft Defender" (last updated 2026-07-01, though its body gives dates up to 2026-12-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-real-time-protection>

[^defender-transition]: Microsoft Learn, "Transition Microsoft Copilot Studio and Microsoft Foundry agent security capabilities to Microsoft Agent 365" (last updated 2026-06-02; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/transition-agent-security-to-agent-365>

[^mda-rtp-legacy-url]: Microsoft Learn, "Protect AI agents in real time using Microsoft Defender", at its former Defender for Cloud Apps URL, which opened the page above on 2026-12-03 (last updated 2026-07-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-cloud-apps/real-time-agent-protection-during-runtime>

[^defender-ai-get-started]: Microsoft Learn, "Enable security for AI agents using Microsoft Defender" (last updated 2026-10-30; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/get-started-defender-security-for-ai>

[^defender-ai-inventory]: Microsoft Learn, "Discover AI agents and assess security posture using Microsoft Defender" (last updated 2026-12-01; accessed 2026-12-10). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-inventory>

[^xdr-agent-detect]: Microsoft Learn, "Detect and investigate threats to AI agents using Microsoft Defender (Preview)" (last updated 2026-08-07; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/security-for-ai/ai-agent-detection-protection>

[^defender-behaviorinfo]: Microsoft Learn, "BehaviorInfo (Preview)" (last updated 2026-01-12; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorinfo-table>

[^defender-behaviorentities]: Microsoft Learn, "BehaviorEntities (Preview)" (last updated 2026-01-12; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-behaviorentities-table>

[^xdr-ah-overview]: Microsoft Learn, "Proactively hunt for threats with advanced hunting in Microsoft Defender" (last updated 2026-11-09; accessed 2026-12-03). <https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview>

[^entra-agentid-whats-new]: Microsoft Learn, "What's new in Microsoft Entra Agent ID" (last updated 2026-12-06; accessed 2026-12-10). <https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id>

[^cs-agent-id]: Microsoft Learn, "Microsoft Entra Agent IDs for Copilot Studio agents" (last updated 2026-08-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/admin-use-entra-agent-identities>

[^cs-whats-new]: Microsoft Learn, "What's new in Copilot Studio" (last updated 2026-11-04; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/whats-new>

[^cs-harnesses]: Microsoft Learn, "Harnesses in Copilot Studio" (last updated 2026-11-13; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/harnesses-overview>

[^cs-external-threat-detection]: Microsoft Learn, "Enable external threat detection and protection for Copilot Studio custom agents (preview)" (last updated 2026-12-01; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-copilot-studio/external-security-provider>

[^pp-copilot-harness-costs]: Microsoft Learn, "Manage costs for agents powered by the Microsoft Copilot harness" (last updated 2026-10-28; accessed 2026-12-03). <https://learn.microsoft.com/en-us/power-platform/admin/manage-usage-microsoft-copilot-harness>

[^pp-inventory]: Microsoft Learn, "Power Platform inventory" (last updated 2026-11-06; accessed 2026-12-03). <https://learn.microsoft.com/en-us/power-platform/admin/power-platform-inventory>

[^learn-module-cs-rtp-u1]: Microsoft Learn training module "Enable real-time protection for Copilot Studio agents", unit "Introduction" (last updated 2026-04-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/training/modules/enable-protection-copilot-studio-agents/1-introduction>

[^learn-module-cs-rtp-u2]: Microsoft Learn training module "Enable real-time protection for Copilot Studio agents", unit "Explore Copilot Studio AI agent protection" (last updated 2026-05-03; accessed 2026-12-03). <https://learn.microsoft.com/en-us/training/modules/enable-protection-copilot-studio-agents/2-explore-copilot-studio-ai-agent-protection>

[^learn-module-cs-rtp-u3]: Microsoft Learn training module "Enable real-time protection for Copilot Studio agents", unit "Enable protection in Microsoft Defender" (last updated 2026-04-21; accessed 2026-12-03). <https://learn.microsoft.com/en-us/training/modules/enable-protection-copilot-studio-agents/3-enable-protection-microsoft-defender>

[^a365-sd]: Microsoft Learn, "Microsoft Agent 365" service description (last updated 2026-11-18; accessed 2026-12-03). <https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-agent-365/microsoft-agent-365>

[^a365-agent-actions]: Microsoft Learn, "Governance and lifecycle actions for agents available in Microsoft 365 admin center" (last updated 2026-09-23; accessed 2026-12-03). <https://learn.microsoft.com/en-us/microsoft-agent-365/admin/agent-actions>
