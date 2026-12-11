# Acceptance-test cards

One JSON file per acceptance test, validated by `../validate_record.py` against
`../schema/test-record.schema.json` plus the method rules the schema cannot express.

**Every card here has `labStatus: "not-run"` and `result: "not-run"`.** That is not a placeholder
awaiting cleanup; it is the accurate state. No lab has run any test in this guide. A card records
what the cited Microsoft pages say to expect, where to look, and what would make a result
meaningless — so that whoever does run it has somewhere honest to put the answer.

## Using one

Copy the card, fill in the observed fields, set `labStatus: "run"` with a `runDate`, and set
`result`. Then run the validator before you trust your own record:

```bash
python3 acceptance/validate_record.py my-run/AT-24.1.json
```

The validator will refuse a `pass` that the legs do not support. That is its job. The most common
rejections are the ones worth knowing in advance:

- **The baseline did not pass.** A refusal without a passing benign baseline proves nothing — a
  broken route, an expired secret or a missing role all produce refusals too. The honest result is
  `invalid-run`.
- **The run did not wait out the documented window.** `AT-11.3` reads on day 31 for a reason.
  Reading early cannot tell "expired as designed" from "not expired yet".
- **The bypass leg was skipped.** An untested bypass is an unknown, not a pass.
- **The bypass succeeded.** That is `gap-recorded`, never `pass`, and it needs a compensating
  control — or an explicit statement that nothing compensates. `AT-24.1` is expected to land here.
- **Evidence was unreadable.** `no` and `no-access` are different answers. Two controls in this
  guide return zero rows rather than an error when permissions are missing, so an empty result is
  not a pass.

## The five cards

| Card | Chapter | Why this one is in the starter set |
|---|---|---|
| `AT-11.1` | 11 | An observation test, where the control step is a pipeline being on and the negative leg is that pipeline deliberately broken. Shows how a card records a license precondition whose failure makes the session an invalid run. |
| `AT-11.3` | 11 | The only card whose `documentedWindowMinutes` does real work: a thirty-day retention window, read on day 31. Also carries a leg zero that can end the card in `not-run` with a structural reason. |
| `AT-21.3` | 21 | The inverted shape. The control is expected *not* to apply, and leg 4 carries a negative leg rather than a bypass. Recorded explicitly so nobody reads it as a bypass that was refused. |
| `AT-24.1` | 24 | Two denial shapes from one control, one of which returns HTTP 200 with an error body. The bypass is expected to succeed, which makes `gap-recorded` the expected result rather than a disappointment. |
| `AT-24.2` | 24 | An undocumented refusal shape: `expectedRefusal` is all nulls with `documented: false`. The card exists to record a format, not to confirm one. |

The remaining cards in the guide are not yet encoded as JSON. The schema covers them; the files
have not been written.
