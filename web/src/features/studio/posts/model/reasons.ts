import type { Finding } from './types';

/**
 * Why approval cannot be asked for yet, as the composer lists it under Approve: one concrete
 * sentence per reason and the control that clears it, when one does (a link to Settings > Policy,
 * "Run the checks", "Render the slides"). What only an edit clears has no control: the text and
 * the Checks are right there.
 */

/** What clears a reason, as a control beside it. */
export type ReasonAction = 'settings' | 'run_checks' | 'render';

export interface ApprovalReason {
  readonly text: string;
  readonly actions?: readonly ReasonAction[];
}

/** Settings > Policy: the blocklist and the employer AI-use policy. */
export const POLICY_PATH = '/settings/policy';

/**
 * Findings a check fails closed with while a setting is missing: the blocklist was never saved,
 * or the employer AI-use policy is not confirmed. Only the setting clears them (then a new run).
 */
export const SETTING_FINDINGS: ReadonlySet<string> = new Set(['blocklist-not-configured', 'ai-use-not-confirmed']);

/** Findings of a check that could not finish (a service was down or did not answer): run it again. */
export const UNFINISHED_FINDINGS: ReadonlySet<string> = new Set([
  'claims-unavailable',
  'claims-check-failed',
  'near-duplicate-unavailable',
  'slop-unavailable',
]);

/** Findings whose Settings > Policy link helps: the settings above, and a blocklist match. */
export const POLICY_FINDINGS: ReadonlySet<string> = new Set([...SETTING_FINDINGS, 'claims-blocklist-hit']);

/** True for a finding no edit of the text clears (a setting, or a check that did not finish). */
export function notAboutTheText(finding: Pick<Finding, 'code'>): boolean {
  return SETTING_FINDINGS.has(finding.code) || UNFINISHED_FINDINGS.has(finding.code);
}

/** Each reason once (by its words), with the controls of every copy. */
export function uniqueReasons(reasons: readonly ApprovalReason[]): ApprovalReason[] {
  const merged = new Map<string, ReasonAction[]>();
  for (const reason of reasons) {
    const actions = merged.get(reason.text) ?? [];
    for (const action of reason.actions ?? []) if (!actions.includes(action)) actions.push(action);
    merged.set(reason.text, actions);
  }
  return [...merged].map(([text, actions]) => (actions.length > 0 ? { text, actions } : { text }));
}
