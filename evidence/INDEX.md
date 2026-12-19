# Phase 7 evidence index

This index separates observed material from interpretation. The Exclusive Edition is excluded from public-repository comparisons and skill recipes; the user's own report is the expressly authorized exception for studying judge behavior.

| ID | Fact | Evidence label | Source / limits |
|---|---|---|---|
| E1 | The supplied code-evaluation report is for `promptwars-virtual-exclusive-edition`, problem `PS_375ECE82`, and reports 69.75/100. | VERIFIED (source artifact) | `judge-report-legal-69.75.txt`; user-provided pasted text, not independently fetched. Its final strength citation is truncated (`frontend/src/s`); all six parameter summaries and 21 criterion sections precede it. The six attached images were inspected and are chat screenshots, not additional report pages, so they do not complete that citation. |
| E2 | The report describes six weighted parameters with weights Alignment 30%, Code Quality 20%, Security 15%, Efficiency 15%, Testing 10%, Accessibility 10%. | VERIFIED (report content) | Same artifact; its arithmetic reproduces 69.75. This is not established as the regular-event rubric. |
| E3 | The report has 21 analyzer criteria and per-criterion scores, reasoning, and file citations. | VERIFIED (report content) | Same artifact; `scripts/parse_judge_report.py` extracts criterion scores/reasoning/citations and checks the count and weighted arithmetic. |
| E4 | A required GenAI primary workflow implemented only with keyword matching/canned output was capped at 2/10 on Implementation Authenticity; the report says the UI bypassed its built backend pipeline. | VERIFIED (report content) | Same artifact; applies to that reviewed submission and brief, not necessarily every event. |
| E5 | Criteria-to-parameter assignments in `references/judge-model.md` are inferred where the report does not publish an explicit per-criterion mapping or formula. | INFERRED | Assigned from criterion names and the report's six parameter narratives; do not treat as evaluator internals. |
| E6 | Approximate weights fitted from 14 verified score rows: Alignment ~0.32, Code Quality ~0.24, Security ~0.17, Efficiency ~0.11, Testing ~0.08, Accessibility ~0.08; fit error 0.06 and held-out error 0.24. | FIT | User-provided analysis; small/noisy sample, not the official rubric. |
| E7 | Challenge 6 totals around 98.x include manual evaluation and should not be treated as AI-only totals; the expected AI score was described as about 97.78. | CLAIMED | User-provided interpretation of public Hack2skill material; not independently remeasured here. |
| E8 | The prior Challenge 6 form capture listed up to three submissions and six fields; the current dashboard still makes GenAI/video mandatory and shows top-400 visibility, but no current fields/attempt policy. | VERIFIED (two separate captures) | Current read-only notice: `evidence/rubric/challenge6-current-2026-12-19.md`; prior form details only: `evidence/rubric/pwvirtual-challenge6.md`, 2026-12-12. |
| E9 | The Challenge 6 top ten has five public repo links (two A, three C) and five entries without a qualifying repo link; the user-supplied repo list is empty. | VERIFIED (local records) | `analysis/challenge6-top10.md`, `data/challenge6_top10.csv`, and empty `data/user_supplied_repos.txt`; no claim that unlisted repos do not exist. |
| E10 | Recommendations about deployment verification, test coverage, accessibility, privacy, and report-driven fixes are engineering guidance, not demonstrated score causes. | STANDARD / INFERRED | See the linked recipes and `references/report-driven-iteration.md`. |
| E11 | The supplied analysis describes a 9/10 as “exemplary” and says a 10 requires flawless work; about 90 is a practical target, not a proven hard cap. | VERIFIED per user-supplied judge-report findings; generalization UNKNOWN | This interpretation is included in the Phase 7 task instructions; the raw report itself provides no example score of 10. |
| E12 | The user reports that a prior submission was excluded from the Top 400 after its deployed URL failed and that a grievance form was later opened. | CLAIMED | User-provided account and chat screenshots `AIR_Screenshot_2026-12-19_06-23-26.png` / `...06-23-49.png`; not independently verified. Drives availability checks only; it is not evidence that URL uptime alone caused the ranking. |
| E13 | Challenge 7 may be announced soon. | CLAIMED | Friend/user-provided timing; not verified and not used as a schedule assumption. |
| E14 | The user's friend has a private high-scoring skill; only a list of file-name ideas was supplied. | CLAIMED | Do not access, request, or reproduce that private skill. Build original guidance from the listed ideas and public evidence. |
| E15 | Public reports attributed to Aditya Raj (LegalLens), Jayant T. (Anubandh), and Vaishnavi Kamthe (ClauseGuard) show Code Quality 100. | CLAIMED | User-provided Phase 7 input; all three belong to the excluded Exclusive Edition repo cohort and are not studied as target repositories. |
| E16 | The user wants a reusable skill to start with only the Hack2skill link and exact problem statement; a friend recommends DeV as a tool for research/building. | CLAIMED | Chat screenshots `AIR_Screenshot_2026-12-19_06-23-18.png`, `...06-23-34.png`, and `...06-23-56.png`; neither the private skill nor DeV's claimed effectiveness was accessed or independently verified. DeV installation remains out of scope. |
| E17 | The user reports personal manual results around 96.5–96.9. | CLAIMED | Chat screenshot `AIR_Screenshot_2026-12-19_06-23-56.png`; not independently verified and not used as score data or a fitted weight. |
| E18 | A winner graphic appears in a chat screenshot, but the image does not establish which event or leaderboard it represents. | OBSERVED | `AIR_Screenshot_2026-12-19_06-23-26.png`; no names or ranking values from it were added to the research dataset. |

## Weight roll-up from the supplied report

`20 × 0.30 + 85 × 0.20 + 95 × 0.15 + 90 × 0.15 + 95 × 0.10 + 95 × 0.10 = 69.75`.

The report says the judge scored parameters without seeing weights and the synthesizer applied them afterward. This one Exclusive Edition scorecard is not proof that regular PromptWars events use these weights or criteria. Treat transfer to regular events as a plausible but unconfirmed planning reference (FIT/HYPOTHESIS) until a regular-event report confirms it.

Privacy note: the six supplied chat images were inspected in place. They include contact details, so raw images and contact information were not copied into the project or transcribed; only the relevant, explicitly labeled claims above were retained.

## Evidence vocabulary

- **VERIFIED:** directly present in a supplied artifact or reproduced with a dated check; say which.
- **CLAIMED:** stated by a participant, post, or README and not independently reproduced.
- **FIT:** statistical estimate from a limited dataset; include sample size and error.
- **INFERRED:** interpretation of evidence; never present it as a platform rule.
- **HYPOTHESIS:** a testable idea about evaluator behavior, not established.
- **STANDARD:** conventional engineering recommendation, not PromptWars-specific evidence.
- **UNKNOWN:** not established by available sources; state what was checked.