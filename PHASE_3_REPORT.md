# Phase 3 report — archived implementation record

**Disposition: superseded for score analysis.** This report now records only the earlier skill/template implementation and its validation status. The revised Phase 4 study excludes user-owned repositories and does not derive score rules from this phase.

## Evidence labels

- **VERIFIED** means directly captured, measured, or source-inspected in this task.
- **CLAIMED** means a public participant post or repository README says it; it was not confirmed on the Hack2skill evaluator page.
- **FIT** means an approximate model, not an official rubric or an independently recomputed model.
- **INFERRED** means a hypothesis or interpretation, not an observed evaluator rule.

## 1. Scope change

Phase 4 uses a separate, non-user-owned repo set and per-challenge comparisons. Earlier score-fit material and out-of-scope repo rows were removed from the active catalog, metrics table, and skill. No numerical weights or CQ driver are asserted.

## 2. Earlier measurement archive

`data/phase3_static_metrics.csv` is retained as a historical static inventory; it is not used to derive Phase 4 patterns or score conclusions. Rows outside the revised repository/event scope were removed. Test-file counts are not test counts, and the archived metrics do not show that size, tests, or architecture cause a score.

Third-party lint, typecheck, tests, coverage, build, live accessibility, and audits were not run in that earlier phase. Static measurement does not execute project code.

## 3. Earlier skill/template implementation

`skill-draft/` originated in Phase 3 and included a strict TypeScript starter, lint/typecheck/test/coverage/build checks, an offline Playwright/axe smoke test, and a deterministic no-key demo. Its earlier Challenge 6 scaffold was illustrative, not a finished submission or score claim.

The score-estimator file now returns `UNSUPPORTED`: there is no validated numeric score model. The current workflow and evidence-based checklists are described in `skill-draft/SKILL.md` and `skill-draft/references/parameter-checklists.md`.

## 4. Handoff

Phase 4 replaces the former score/CQ analysis with a scoped 14-repository review, same-challenge comparisons, and two brief-driven prototypes. Their test results and limitations are reported in `PHASE_4_REPORT.md`; no third-party repository code was executed or modified.