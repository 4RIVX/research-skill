# Fitted weights and loss ledger

## What is known

- **VERIFIED:** the Virtual Challenge 5 account capture displays six scored dimensions and tiers: Code Quality (High), Problem Statement Alignment (High), Security and Efficiency (Medium), Testing and Accessibility (Low). It displays no numeric weights. The Virtual Challenge 6 account capture also displays six scores. Sources: `evidence/rubric/pwvirtual-challenge5.md` and `evidence/rubric/pwvirtual-challenge6.md`.
- **FIT (Claude analysis supplied by the user; not independently recomputed here):** approximate Virtual weights: Alignment 0.32, Code Quality 0.24, Security 0.17, Efficiency 0.11, Testing 0.08, Accessibility 0.08. Reported in-sample fit error 0.06 and held-out error 0.24; the small verified sample and held-out miss make this a weak calibration.
- **FIT (same source):** Efficiency may be about 0.15 in the legal Exclusive event. The reported values are approximate and total 1.04 with the other listed weights; the estimator normalizes them before calculating a weighted mean. No official Exclusive account rubric was captured, so this is not event-verified.
- **VERIFIED:** the account's repeated attempts show Code Quality unchanged for the observed submissions despite substantial repository/tree changes. This demonstrates score stability in these records, not what the evaluator inspected or why the score stayed fixed.
- **CLAIMED:** three Exclusive legal posts report Code Quality 100. Their overall scores and sub-scores are participant-post data, not platform-verified here.

## Use and loss

The estimator accepts six 0–100 scores, applies a transparent normalized weighted mean, and prints the FIT labels and reported loss figures. It does not estimate rank, attempt-selection policy, or evaluator response to code changes. Do not use the estimate for cross-challenge ranking or to claim a likely score.

| Parameter | Virtual fit | Exclusive fit candidate | Evidence |
| --- | ---: | ---: | --- |
| Problem Statement Alignment | 0.32 | 0.32 | FIT |
| Code Quality | 0.24 | 0.24 | FIT |
| Security | 0.17 | 0.17 | FIT |
| Efficiency | 0.11 | 0.15 | FIT; Exclusive-specific number is especially uncertain |
| Testing | 0.08 | 0.08 | FIT |
| Accessibility | 0.08 | 0.08 | FIT |

## Calibration gaps

- No numeric official weights or criterion-level evaluator rationale were visible in the reviewed account captures (**VERIFIED as an observation of those pages only**).
- The three CQ-100 Exclusive records are **CLAIMED**, not evaluator-page records, and are not enough to validate weights.
- The stated 0.06 fit error and 0.24 held-out error are **FIT**, supplied by the user as Claude's analysis; this task did not recompute the model from raw data.
- A zero movement in CQ across a user's revisions does not prove that the evaluator ignores code; it only limits what this dataset can identify (**INFERRED**).