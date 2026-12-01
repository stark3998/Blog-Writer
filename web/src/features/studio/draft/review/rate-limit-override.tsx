import { Checkbox } from '@/components/ui/checkbox';
import { Field } from '@/components/ui/field';

/**
 * Beside the publish action, once the limit of new articles in 7 days held this article
 * (`publish_rate_limited`, `heldByRateLimit`): lifts the limit for this one publish
 * (`overrideRateLimit`). Off by default, so the next publish waits for room unless the owner
 * says otherwise.
 */
export function RateLimitOverride({
  checked,
  onCheckedChange,
}: {
  checked: boolean;
  onCheckedChange: (checked: boolean) => void;
}) {
  return (
    <Field
      orientation="horizontal"
      label="Publish it past the limit of new articles"
      description="Publishing was held: the limit of new articles in 7 days is reached (Settings > Slots). Without this, it’s held again until there’s room."
    >
      <Checkbox
        checked={checked}
        onCheckedChange={(value) => {
          onCheckedChange(value === true);
        }}
      />
    </Field>
  );
}
