# write/

**This folder is empty at v0.9, deliberately.**

Everything else in this repository reads. This is the only folder where a script may change a
tenant, and nothing has earned a place in it yet.

## The rule

A tool belongs here only if all of these hold:

1. **It cannot be done safely by reading.** If the same outcome can be reached by producing a
   list for a human to act on, produce the list.
2. **It prints what it would do before doing it**, and does nothing on the first run without an
   explicit flag. A dry run is the default, not an option.
3. **Its header names the role it needs**, and that role is the narrowest one that works.
4. **It is reversible, and the reverse is in the same file.** A script that blocks something
   ships with the unblock.
5. **Its blast radius is stated in the header**, in the terms the guide uses: what else is
   affected, and what does not come back.

The CI gate enforces the boundary mechanically: a mutating call outside this folder fails the
build.

## Why nothing is here yet

The obvious candidates are the ones the guide is most careful about:

- **Blocking a server or a tool.** Blocking reaches every tool a server exposes and every
  dependent plugin, so the rollback's blast radius equals the change's. A human should choose it.
- **Moving a Conditional Access policy out of Report-only.** The point of Report-only is that
  somebody looks first.
- **Revoking consent.** Revocation is not documented to remove managed policies already inserted,
  so a script that revoked and reported success would be reporting something it had not checked.
- **Confirm compromise, or dismissing agent risk.** Dismissing clears all risk permanently.

Each of these is a decision with a cost, made once, by somebody who will be asked about it later.
Automating the decision saves a few minutes and removes the person who was accountable for it.

When something does land here, it arrives with its acceptance test, not before.
