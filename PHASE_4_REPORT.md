# Phase 4 report — revised PromptWars study

**Status: partially complete.** The 15-repository catalog, 14 local static measurements, evidence-based skill, and two brief-driven prototypes are in place. The uniform eight-file manual review and full third-party runtime checks were not completed, and the existing GitHub repository is already over the requested 10 MB limit.

## 1. Target set and score handling

- **15 targets:** 14 local checkouts plus one remote-read-only Challenge 4 repo. The selection includes SmartStadium, Carbon-Twin, AirWise, AirAlly, Vayu, EcoPilot, EcoStep, Wayfare, Electify-India, Delta Carbon Coach, four Challenge 5 planners, and Blaugrana Vision. Details, score source, link grade, event, and caveats are in `data/phase4_targets.csv`.
- **Score evidence:** leaderboard scores are marked separately from public README/post claims and the user-provided 97.08. Carbon-Twin, AirAlly, Wayfare, EventHarbor-AI, and Blaugrana Vision retain link/score-attribution caveats; do not treat a score as proof that a repo belongs to that participant.
- **Challenge 6:** AirWise's raw 98.78 and AirAlly's raw 98.80 are manual-inclusive totals. Per instruction, both are represented as approximately 97.78 AI-equivalent for comparison; this is a user-directed approximation, not an independently measured AI score. Vayu's 97.27 remains a public scorecard claim. EcoPilot's 97.27 is an unrelated partner-event claim with exact challenge mapping unknown, so it is not compared with Challenge 3 or 6.
- The excluded event cohort and three legal-assistance repositories were removed from the active repository, score, and static-metric tables and are not used in skill rules or Phase 4 comparisons. `tools/verify_phase4.py` checks the active tables, reports, analysis, and skill references for those exclusions.

## 2. Static measurement and repository study

`data/phase4_static_metrics.csv` has 14 unique `VERIFIED_STATIC` rows. The dependency-free `tools/measure_phase4.py` rebuilds it from local checkouts; static output includes tracked/source file counts, source lines, dependency declarations, largest source file, test-file count, documentation indicators, and Git-history shape. The remote repo remains explicitly partial.

- Local shape: 25–146 tracked files; 25–122 source-suffix files; 2,758–16,453 nonblank source lines; 4–17 production and 4–26 development dependency declarations; 6–35 test-named files; one branch in each local checkout.
- The proposed small-winner hypothesis is unsupported: median is 6,654.5 nonblank lines, and only 4/14 repos fall in the 3,000–5,000 planning range. This does not establish a size-to-score relationship.
- Four Challenge 5 budget modules have the same SHA-256 (`04830130a0e9dffd68a0ad1599e80e1c24b23862d4f6d1d37f162625bc297b2f`). Treat these projects as one dependent template cluster, not four independent examples.
- Full per-repo findings and the inventory are in `analysis/phase4-repo-review.md`; five-parameter comparisons are in `analysis/phase4-parameter-comparison.md`.

## 3. Five parameter findings

These are observed implementation patterns, not causes of scores. Evidence tags and per-rule repo counts are in `skill-draft/references/parameter-checklists.md`.

| Parameter | Finding | Evidence strength |
| --- | --- | --- |
| Problem Statement Alignment | Requirement-to-feature/code/evidence maps or equivalent appear in AirWise, SmartStadium, Delta, EcoStep, and Pranalika. | **STRONG observed pattern (5 repos); score effect UNKNOWN.** |
| Security | Boundary validation, server-side provider boundaries, and explicit fallback/error handling are documented or visible across five selected projects; implementation differs. | **WEAK pattern (5 repos); no audit/sub-score causality.** |
| Efficiency | Caching, lazy loading, preloading, and source size vary; no single practice separates the observed scores. | **UNKNOWN as a score separator.** |
| Testing | Deterministic domain test suites exist in six projects, but README test totals and coverage claims were not reproduced. | **WEAK pattern (6 repos); execution NOT_RUN.** |
| Accessibility | Semantic labels, keyboard focus/skip navigation, and text status cues appear in five project notes/source trees; no independent axe/Lighthouse run was completed. | **WEAK pattern (5 repos); conformance NOT_RUN.** |

Code Quality driver research is excluded. The skill uses only the requested basics: strict types, small functions, one clear structure, and no dead code or leftovers. No score weights or numeric score estimator are asserted.

## 4. Skill delivered

`skill-draft/SKILL.md` now starts from a problem statement alone and includes requirement mapping, one focused flow, evidence labels, no-key behavior, and event-rule rechecking. Supporting artifacts:

- `references/parameter-checklists.md`, `stack-and-structure.md`, `platform-rules.md`, `pitfalls.md`, and `weights-and-loss-ledger.md` separate observed patterns from weak hypotheses and unsupported score estimates.
- `template/README.md` maps each requirement to visible behavior, implementation, tests, and evidence status. The starter includes strict TypeScript configuration, CI, lint/test/a11y setup, docs, and a deterministic demo.
- `scripts/pre-submit-gate.py` checks GitHub public visibility, the `<10 MB` repository size, one branch/no bot-like branch, working-tree and Git-history secret patterns, and required evidence files. It does not execute project scripts by default; `--local-only` exists for nested demonstrations and marks remote checks `NOT_RUN`.
- No author code or README text was copied into the skill or prototypes. The score-estimator now returns `UNSUPPORTED` rather than producing an unvalidated number.

## 5. Brief-driven prototypes

The two projects in `skill-draft/blind-test/` use the official 7Blocks Education and Agriculture statements linked in their READMEs. Their exact challenge tracks were not represented in the Phase 4 target list; however, the broader historical corpus includes education-adjacent projects, so the education exercise is not a perfectly isolated blind test. There was no matching best-repo set reviewed for either track, so score-by-parameter comparisons against those winners remain unavailable.

- `edu-lab/`: interactive linear-function experiment with labeled sliders, a graph, plain-language result, and deterministic domain logic.
- `farm-share/`: synthetic equipment list and shared-cost calculator; no real supplier, price, booking, or availability is implied.
- Tests: **6/6** Node built-in tests passed (3 per prototype); syntax checks passed for both servers and browser entry points. Both local-only gates passed required-doc and working-tree secret-pattern checks.
- **NOT_RUN:** production build, browser/e2e, axe, Lighthouse, coverage, dependency audit, and public GitHub checks for the nested projects. Docker was installed but its daemon was unavailable, so no third-party repo commands ran.

## 6. Verification, blockers, and remaining work

- `tools/verify_phase4.py` passes: 15 unique targets, 14 unique static rows, 75 current repository-catalog rows, 33 current score rows, four identical Challenge 5 modules, and zero excluded-scope matches in active tables/reports/analysis/skill Markdown.
- The requested eight-file review for every repo is incomplete. `analysis/phase4-repo-review.md` states this boundary; prior reports and README statements are not substitutes for a uniform code review.
- License identifiers are recorded from the catalog; most remain `NA` or `not-declared`. No license has been inferred from repo topic or code style.
- The Challenge 4 remote repo was not cloned or run. GitHub metadata reports it public, MIT, about 160 KB, with a deployed URL; its 97.08 score remains user-provided and unverified.
- The existing `4RIVX/research-skill` GitHub repository was measured at **11,563 KB** before this Phase 4 commit, already above the requested 10 MB cap. This task did not rewrite history or delete existing data; a push cannot honestly be described as satisfying the cap. Any size-reduction plan would need explicit approval because it may require removing or rewriting existing repository content/history.

**Outcome:** the reusable skill and evidence-labeled comparisons are usable as a starting point, but neither a ~97.78 score nor 100s on the five other parameters can be promised. Complete the uniform eight-file reviews, run sandboxed verification when Docker is available, compare holdouts against same-track repos, and resolve the repository-size constraint before claiming full completion.

## 7. Follow-up on pending checks (2026-12-13)

- **AirAlly (`Samcode-16/AirAlly`) — VERIFIED in an isolated container:** transferred a disposable copy into `node:22-bookworm-slim`; the D: bind mount was empty, so Docker's `docker cp` path was used instead. Installed from the checked-in lockfile with `npm ci --ignore-scripts --no-audit --no-fund` while network-connected, then disconnected the container from the network before running project commands.
- **Results:** `npm run typecheck` passed; `npm test` passed 45/45 tests across six files, including eight accessibility tests; `npm run build` passed with Next.js 15.5.29. The project has no lint script, so lint was not run; dependency audit was not run because network access was disabled after installation.
- The disposable container was removed. The original checkout was not used as the execution directory or modified. This is one completed runtime check, not completion of the 14-repository matrix or the uniform code review.