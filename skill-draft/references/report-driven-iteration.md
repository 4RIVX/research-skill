# Report-driven iteration

Use this procedure only when an actual evaluator report is available. Whether regular events expose such a report is **UNKNOWN**. Do not infer missing scores or rules.

1. Save the exact report as a dated, access-controlled research artifact; remove unrelated personal/account data before publishing. Record event, challenge, capture date, attempt, and whether the report is user-supplied or platform-captured.
2. Run `python scripts/parse_judge_report.py <report.txt>`. Review parser output against the source, including the parameter scores, criterion count, and arithmetic. A parser pass is not proof that the report is authentic.
3. Extract each criterion's score, reasoning, “to score higher” text, and file citations. Keep exact evaluator wording in the private evidence record where appropriate; summarize it in public materials.
4. Rank candidate fixes by `confirmed parameter weight × (target score − current score)` only when the event's weights are explicitly verified. If weights are unavailable, prioritize the evaluator's stated blocker and the highest-risk user-visible defect; label the ranking **INFERRED**.
5. Link each proposed fix to the exact file/flow and an acceptance test. Fix the single highest-priority issue; avoid unrelated refactors so the effect can be interpreted.
6. Re-run lint, typecheck, unit/API/browser tests, coverage, build, audit, accessibility checks, wiring check, and deployment smoke tests. Record pass/fail plus commit SHA. Never represent a local proxy score as the official score.
7. Compare a later report only when the same challenge, rubric, and comparable attempt are known. State sample size and confounders; don't claim causality from one before/after pair.

The included legal report is from the Exclusive Edition and is a single worked example. Its weights and criteria must not silently be applied to a regular challenge.