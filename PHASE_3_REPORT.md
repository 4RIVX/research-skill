# Phase 3 report — time-boxed score and Code Quality study

**Disposition: partially complete.** The skill, template, and Challenge 6 dry run were built and tested. Repository inventory and a focused four-repository code review were completed, but the official Exclusive Edition top-ten list was not accessible, manual review was not completed for every repository, and the researched repositories' lint/test/build/audit commands were not run.

## Evidence labels

- **VERIFIED** means directly captured, measured, or source-inspected in this task.
- **CLAIMED** means a public participant post or repository README says it; it was not confirmed on the Hack2skill evaluator page.
- **FIT** means the user-supplied approximate statistical fit, not an official rubric or a model independently recomputed here.
- **INFERRED** means a hypothesis or interpretation, not an observed evaluator rule.

## 1. Exclusive Edition repositories and leaderboard

The read-only account page attempt is documented in [`evidence/rubric/exclusive-edition-access.md`](evidence/rubric/exclusive-edition-access.md). **VERIFIED:** the logged-in `/innovator-dashboard` My Initiatives view stayed empty and had 11 console errors; it exposed no Exclusive event rubric, initiative row, attempt policy, or official leaderboard. I did not sign in again, change settings, or take screenshots.

| Author | Public-post result (**CLAIMED**) | Repository and catalog status |
| --- | --- | --- |
| Aditya Raj | LegalLens; overall 98.5, CQ 100; rank 11/1,004 | [Aditya-Coder477/LegalLens](https://github.com/Aditya-Coder477/LegalLens) — `A`; public clone measured. The post links the repo; the repo README identifies it as an Indian legal data pipeline. |
| Jayant T. | Anubandh; overall 99.25, CQ 100; rank 5/1,004 | [GODVECTOR-1/Anubandh](https://github.com/GODVECTOR-1/Anubandh) — `A`; public clone measured. The author post's link resolves to this repo. |
| Vaishnavi Kamthe | ClauseGuard; overall 98.5, CQ 100; rank 3/1,004 | [vaishnavi-ctrl-jpg/ClauseGuard-AI-Legal-](https://github.com/vaishnavi-ctrl-jpg/ClauseGuard-AI-Legal-) — `C`; clone returned “Repository not found,” so source, license, and current public availability are unverified. |

The posts say all six scores were 100 except Efficiency 90 for LegalLens and ClauseGuard, and 95 for Anubandh. These are **CLAIMED** numbers, not verified account scorecards. Two posts claim a top-ten rank (Jayant and Vaishnavi); Aditya claims rank 11. The other eight top-ten identities and their repos remain **UNKNOWN** because no official top-ten page was available. No substitutes were invented.

## 2. Rubric comparison and fitted weights

| Dimension | Captured Virtual Challenge 5 tier | Virtual weight (**FIT**) | Exclusive candidate (**FIT**) |
| --- | --- | ---: | ---: |
| Problem Statement Alignment | High | 0.32 | 0.32 |
| Code Quality | High | 0.24 | 0.24 |
| Security | Medium | 0.17 | 0.17 |
| Efficiency | Medium | 0.11 | 0.15 |
| Testing | Low | 0.08 | 0.08 |
| Accessibility | Low | 0.08 | 0.08 |

The captured Virtual Challenge 5/6 pages show six dimensions and the Challenge 5 impact tiers, but **no numeric weights**. The weight figures and reported fit error 0.06 / held-out error 0.24 are the user's supplied Claude analysis (**FIT**); this task did not recompute the regression. The Exclusive figures are not an account-captured rubric. Its candidate weights sum to 1.04 and are normalized only to compute a transparent weighted mean in `skill-draft/scripts/score-estimator.py`. The estimator reports the FIT label and the large held-out error; it is not a rank or score predictor.

## 3. Fixed static measurement

`data/phase3_static_metrics.csv` records the fixed script output for the six own-repo entries, three CQ-100 author leads, and five requested reference projects. The correct EcoPilot and Vayu paths were taken from `data/repos.csv` (`chinmaymeshram1-wq/promptwar` and `PrashantDevX/Vayu_Hack2Skill`); earlier nearby folders `EcoStep` and `Airwise-0` were not substituted.

- **VERIFIED by `tools/verify-phase3-data.py`:** 14 unique target rows; 12 measurable source trees, 1 empty/untracked checkout (`4RIVX/CivicResolve`), and 1 inaccessible repo (`ClauseGuard`).
- The 12 measurable trees contain 1,455 source-suffix files and 212,078 source lines including blanks. The file-pattern match found 251 test-named paths; this is **not** a count of tests or proof they pass.
- The CSV includes approximate function lengths, branch-token counts, duplicate six-line windows, file sizes, comment ratios, README headings, named docs, dependency declarations, and Git commit/branch/author/date shape. Function lengths, branch counts, and duplication are explicitly heuristic; they are not cyclomatic-complexity or plagiarism measurements. Git stats are emitted only when the target is its own Git root.
- `CivicResolve` has a Git history object but no tracked/source files in the local checkout; its score/repo association remains the previously noted candidate, not an inspected implementation.
- Static measurement does not execute repositories. **NOT RUN** on the 12 reference/account trees: lint, typecheck, tests, coverage, build, live/a11y, and dependency audits. This avoids running third-party project scripts without completing the requested per-repo sandbox installation/review, which exceeded the time-box.

## 4. Code review and comparison

[`analysis/CQ_DRIVERS.md`](analysis/CQ_DRIVERS.md) contains the ranked findings, evidence levels, and file-level notes. **VERIFIED:** at least five core files were opened for each of the two fetchable CQ-100 examples and two of the six account repos in the 86–89 group (21 files total, including test modules). The reviewed patterns include:

- LegalLens: typed/Pydantic configuration, HTTP and catalogue boundaries, deterministic legal-domain classification, and normalization/classification tests; the sampled transport helper returns the original URL on a broad redaction exception, and the robots-unknown policy defaults to permissive.
- Anubandh: shared Zod contract, normalization with citation offset maps, signed sessions, explicit answer-response guards, rate limiting, and focused `node:test` boundary cases. Its limiter deliberately fails open when storage fails.
- BreatheWise: bounded Zod input/output schemas, typed pure protection planning, source/freshness-aware station selection, and tests for prompt sanitization and error handling.
- OfferTrust: Zod input bounds, typed repository abstraction, deterministic role guidance, structured Gemini extraction after common-identifier redaction, and fixed-time guidance tests. The sampled provider error path returns `err.message`, which merits a user-display review.

These are engineering observations, not explanations of the scores. The account's CQ 86–89 scores staying fixed across substantial diffs is a **STRONG observation**; the reason is **UNKNOWN**. Organization, type strictness, validation, and error handling are **WEAK hypotheses** as score drivers. The CQ-100 comparisons cross events/challenges and use participant-post scores, so any causal comparison is **UNKNOWN**. Three own repos (Carbon-Footprint-Tracker, ArenaOS, eventCreator) were measured but not manually opened across five files; CivicResolve had no source tree. No source review was possible for ClauseGuard or the unenumerated top ten.

## 5. Skill, scripts, and starter template

Created `skill-draft/` with evidence-labeled `SKILL.md`, references for fitted weights/loss, CQ drivers, observed platform rules, pitfalls, and per-parameter checklists. The project contained no `ai-evaluated-hackathon-repo` source to merge; the material was consolidated into this single skill rather than duplicating a second skill.

- `tools/measure.py` is the dependency-free static measurer; `tools/measure.sh` is its Bash wrapper. The Python entry point was run directly. The wrapper could not run in the minimal browser image because Python was absent; the script itself was measured and verified through Python.
- `skill-draft/scripts/pre-submit-gate.sh` defaults to static checks and explicitly reports project commands as `NOT_RUN`; it refuses opt-in commands unless the caller declares the prepared offline sandbox.
- `skill-draft/scripts/score-estimator.py` supports Virtual and Exclusive-fit profiles, validates each input is 0–100, and labels outputs **FIT**. A sample returned 96.79 (Virtual) and 96.9135 (normalized Exclusive fit); an input of 101 was rejected.
- `skill-draft/template/` includes strict TypeScript, ESLint, Vitest/v8 coverage gates, Playwright/axe keyboard and accessibility smoke test, CI, no-key deterministic demo, and `ARCHITECTURE.md`, `SECURITY.md`, `ASSUMPTIONS.md`, and requirements-to-tests docs. It uses no Google service; its README says to document any added service. It has no committed lockfile, so installs are not lockfile-reproducible.

## 6. Dry run and verification

The skill was applied to the past Urban Air Quality Assistant brief in `skill-draft/dry-run/BRIEF.md`. It produced a tiny deterministic, no-key scaffold and a requirements-to-tests table; the demo does not use real air data, make medical recommendations, or calculate a validated impact. `tools/measure.py skill-draft/dry-run` measured two source files, 31 source lines, one test-named file, one package manifest, and no isolated Git root. The missing pieces are real data provenance/freshness, validated exposure and impact factors, accessible full UI, and deployment/submission evidence. This was a scaffold dry run, not a finished submission or score claim.

**VERIFIED first-party template checks in Docker:** dependency installation used `--ignore-scripts`; `npm audit` reported zero vulnerabilities. With the test container on `--network none`, lint, typecheck, three unit tests, coverage, and build passed (100% statements/functions/lines; 88.88% branches against configured thresholds). Production output was 0.90 kB HTML, 0.44 kB CSS, and 1.12 kB JS before gzip. The separate offline Playwright/axe run passed one keyboard/a11y test with no axe violations. The static pre-submit gate passed all six required-file checks and, by design, did not run project commands.

The audit result reflects the dependency resolution on 2026-12-12, not a permanent guarantee. npm emitted non-fatal deprecation/support warnings for `whatwg-encoding` and ESLint 9.39.5; the audit itself found no vulnerabilities.

## 7. Completeness and remaining work

- **Not completed:** official Exclusive rubric/attempt policy and official top-ten names/repositories; five-file manual review of every 86–89/reference repo; lint/typecheck/test/coverage/build/audit for every researched repo; live Lighthouse/accessibility metrics across their deployments.
- **Why:** account initiative data did not load, Vaishnavi's linked repo was unavailable, and running all third-party checks safely would exceed this time-box. No person was contacted and no researched third-party repository code was modified or executed.
- **Conclusion:** the toolchain and starter were validated on our own sample, but this is a partial Phase 3 report. The observed data do not establish why a 97.50 score differs from 97.78 or 98.80; the supplied weight fit is weakly calibrated and cross-event score comparisons are not causal evidence.