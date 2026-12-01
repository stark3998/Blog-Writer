import { Checkbox } from '@/components/ui/checkbox';
import { Field } from '@/components/ui/field';

export interface MinorFixProps {
  checked: boolean;
  onCheckedChange: (checked: boolean) => void;
}

/**
 * The "minor fix" choice of a correction to a live article (`minor` on approve and publish-now):
 * an added credit or link, a typo. The page keeps its updated date (`contentModifiedAt`), and the
 * correction note still shows.
 */
export function MinorFix({ checked, onCheckedChange }: MinorFixProps) {
  return (
    <Field
      orientation="horizontal"
      label="Minor fix"
      description="A credit, a link or a typo: the page keeps its “Updated” date. The note still shows."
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
