# Phase 4: same-challenge parameter observations

## Evidence boundary

This compares 15 selected projects: 14 local checkouts with static measurements and one remote-read-only Challenge 4 repo. Score and link evidence are in `data/phase4_targets.csv`; reproducible static fields are in `data/phase4_static_metrics.csv`. The displayed Challenge 6 totals 98.78 and 98.80 include manual evaluation; for this comparison only, their AI scores are treated as approximately 97.78 as instructed. Public README test, coverage, bundle, Lighthouse, and axe figures remain **CLAIMED** unless reproduced. No third-party project command was run.

“STRONG” below means the pattern is repeatedly visible in the reviewed evidence, not that it causes a higher score. No causal score driver was established.

## Same-challenge context

| Challenge | Projects and score basis | What can be compared |
| --- | --- | --- |
| 3 — carbon footprint | Carbon-Twin 97.78 (leaderboard score; repo link C), EcoStep 97.50 (leaderboard), Delta 97.44 (leaderboard) | Three different documented approaches; Carbon-Twin's author link is uncertain. |
| 4 — stadium operations | SmartStadium 97.78 (leaderboard), Wayfare 97.67 (leaderboard; repo link C), Blaugrana Vision 97.08 (user-provided claim) | Two event-score records and one claimed score; only SmartStadium has an A-grade match in this catalog. |
| 5 — event planner | Four selected 97.50 rows: Tharun kumar Pilla, Akshay Parihar, Benayaram Rekha, and M Yohima Shetty (repo link C) | The four local budget modules have identical SHA-256; they are one dependent implementation cluster, not four independent examples. |
| 6 — urban air quality | AirWise raw 98.78 and AirAlly raw 98.80 include manual evaluation; AI-equivalent comparison value ~97.78 each by user instruction. Vayu's 97.27 is a public scorecard claim. | AI-equivalent totals are not independently separated; AirAlly's event attribution remains C-grade. |
| 2 — election assistant | Electify-India 97.41 (leaderboard) | One score-linked repo in this target set; there is no within-challenge pair. |
| 1 — large physical events | No qualifying high-score repo is in this 15-project target set. | No best-repo parameter comparison available. |
| Other partner event — carbon coach | EcoPilot 97.27 (README score claim; event named as PromptWars x VYOM NMIET, exact challenge mapping unknown) | Kept in the target set but excluded from Challenge 3/6 comparisons. |

Scores are not compared across challenges. The 97.50 Challenge 5 projects are not treated as independent evidence because of the identical module and copied documentation links.

## Problem Statement Alignment — STRONG observed pattern; score effect UNKNOWN

- **Common observation:** requirement-to-feature/code/test maps or equivalent challenge-alignment tables appear in AirWise, SmartStadium, Delta, EcoStep, and Pranalika (**5 repos**; README content, previously inspected source notes). These make reviewer evidence easy to locate.
- **Variation:** SmartStadium emphasizes stadium operations and Firestore-backed context; Wayfare emphasizes access-first routing; Carbon-Twin/EcoStep/Delta model emissions differently; AirWise grounds health guidance in measured air data. One feature set is not universal.
- **Interpretation:** alignment maps are repeatedly visible, but their presence does not establish that a judge reads or rewards them. Keep them as a traceability technique, not a score hack.

## Security — WEAK observed pattern; score effect UNKNOWN

- **Common observation:** boundary validation, server-side provider calls/keys, and explicit fallback/error behavior are documented in AirWise, AirAlly, Delta, SmartStadium, and Pranalika (**5 repos**; much of the source is supported by earlier focused reviews, while README-only claims remain labeled).
- **Variation/red flags:** in-memory rate limits occur in some projects; Firestore/Firebase rules and Cloud Secret Manager in others; `SECURITY.md` was absent or not confirmed in several earlier reviews. Electify's README describes a `VITE_GEMINI_API_KEY` direct-SDK fallback, which needs source verification before calling it safe.
- **Interpretation:** no security sub-scores or evaluator rationales are available for this target set, and no audits were run. The list is defensive practice, not evidence of score separation.

## Efficiency — UNKNOWN as a score separator

- **Observed differences:** AirWise README claims a 27.3 KB gzipped UI plus feed caching; SmartStadium claims about 78 KB initial bundle and lazy routes; Delta describes lazy-loaded charts; AirAlly has a compact measured source tree (3,669 nonblank lines) but no verified built bundle figure. These are unlike strategies across **at least 4 repos**.
- **Measured shape:** the 14 local trees span 2,758–16,453 nonblank source lines; only four are between 3,000 and 5,000. The median is 6,654.5 lines. This rejects a universal 3–5k-line “winner size” rule for this sample, but does not show that size affects a score.
- **Interpretation:** no single cache, lazy-load, dependency-count, or line-count pattern separates scores. Measure the actual build and requests before optimizing.

## Testing — WEAK observed pattern; score effect UNKNOWN

- **Common observation:** deterministic domain logic has a dedicated test suite in Carbon-Twin, EcoStep, Delta, AirWise, Wayfare, and Pranalika (**6 repos**, based on source trees/reports). Challenge 5's reviewed `budget.test.ts` exercises allocation sums, boundaries, capping, locked values, and redistribution.
- **Variation:** README claims range from no total count to hundreds of tests and e2e/coverage thresholds. For example, AirWise claims 410 tests, Delta 135 unit/integration plus 3 e2e, and Pranalika 405 plus 14 e2e; none were run here. `test_file_count_not_test_count` is the measured field.
- **Interpretation:** deterministic domain tests and negative cases are a reproducible engineering pattern, not a demonstrated scoring threshold. Counts/badges cannot be promoted to verified results.

## Accessibility — WEAK observed pattern; conformance NOT_RUN

- **Common observation:** semantic labels/headings, keyboard focus/skip navigation, and text status cues are described or visible in SmartStadium, AirAlly, Wayfare, Pranalika, and Electify (**5 repos**).
- **Variation:** some projects claim axe or Lighthouse results, others only list keyboard/ARIA features; the reviewed reports contain no independent audit for this comparison. SmartStadium, Delta, and AirWise have different stated targets and test coverage.
- **Interpretation:** include semantic and keyboard support in the starter, then run automated and manual checks. No accessibility sub-score evidence proves a particular feature caused the totals.

## Code Quality boundary

Code Quality driver research is intentionally excluded. The starter applies only the user-directed habits: strict types, small functions, one clear structure, and no dead code or leftovers. No repository-derived CQ rule is claimed.