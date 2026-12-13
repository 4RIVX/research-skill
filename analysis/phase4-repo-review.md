# Phase 4 repository review

## Scope and evidence

The selected set contains 14 local checkouts and one remote-read-only Challenge 4 repo. Reproducible inventory comes from `tools/measure_phase4.py` and is in `data/phase4_static_metrics.csv`; score/link grades and license catalog fields are in `data/phase4_targets.csv` and `data/repos.csv`. Source/README observations below are drawn from the existing repository analysis notes unless specifically marked as a claim. This Phase 4 pass did **not** complete the requested uniform eight-file manual review for every repo; it did not install dependencies or run any third-party code. File counts under `test_file_count_not_test_count` are paths, not test cases.

## Per-repo static inventory

`Tracked/source` is Git-tracked files / source-suffix files. `P/D` is declared production/development dependency count across manifests. `Tfiles` counts test-named paths; Git counts are local checkout history.

| Repo | Challenge / score used / link | Tracked/source · nonblank lines · P/D · Tfiles · commits/branches | Largest source file | License status |
| --- | --- | --- | --- | --- |
| `vinaybhadane/SmartStadium` | C4 · 97.78 verified leaderboard · A | 101/78 · 3,648 · 12/26 · 19 · 4/1 | `client/src/styles.css` (8,920 B) | `NA` in catalog |
| `maheshmm7/Carbon-Twin` | C3 · 97.78 leaderboard score, repo association uncertain · C | 86/68 · 7,245 · 9/9 · 6 · 19/1 | `src/app/about/AboutClient.tsx` (16,676 B) | `NA` |
| `roybishal362/airwise-urban-air-assistant` | C6 · raw 98.78; AI comparison 97.78 by user instruction · A | 146/116 · 16,453 · 7/21 · 27 · 18/1 | `public/index.html` (45,823 B) | `NA` |
| `Samcode-16/AirAlly` | C6 · raw 98.80; AI comparison 97.78 by user instruction · C | 38/28 · 3,669 · 4/4 · 7 · 7/1 | `app/globals.css` (26,505 B) | `NA` |
| `PrashantDevX/Vayu_Hack2Skill` | C6 · 97.27 public scorecard claim · C | 125/99 · 11,669 · 7/14 · 30 · 1/1 | `src/index.css` (75,272 B) | `not-declared` |
| `chinmaymeshram1-wq/promptwar` | VYOM NMIET partner event; exact challenge unknown · 97.27 README claim · C | 103/75 · 4,943 · 6/20 · 13 · 1/1 | `shared/tools.ts` (7,889 B) | `NA` |
| `Programmer-NITIN/EcoStep` | C3 · 97.50 verified leaderboard · A | 87/68 · 4,011 · 5/20 · 23 · 2/1 | `frontend/src/styles/theme.css` (19,984 B) | `NA` |
| `Shreekumar-Shah-AICTE/Wayfare` | C4 · 97.67 leaderboard score; participant identity link uncertain · C | 96/76 · 5,628 · 4/25 · 26 · 21/1 | `src/core/ingest.ts` (8,238 B) | `NA` |
| `LuciferAksh/Electify-India` | C2 · 97.41 verified leaderboard · A | 41/25 · 2,758 · 10/21 · 8 · 3/1 | `src/index.css` (24,562 B) | `NA` |
| `vedant7007/delta-carbon-coach` | C3 · 97.44 verified leaderboard · A | 124/100 · 6,064 · 17/21 · 25 · 7/1 | `src/lib/engine/factors.ts` (12,452 B) | `NA` |
| `pilla-tharun-kumar/Pranalika-challenge-5` | C5 · 97.50 verified leaderboard · A | 140/118 · 11,943 · 4/25 · 35 · 3/1 | `tests/ui/flows.test.tsx` (18,381 B) | `NA` |
| `akshayparihardev/Promptwars-Challenge-5` | C5 · 97.50 verified leaderboard · A | 140/117 · 11,614 · 4/25 · 35 · 35/1 | `tests/ui/flows.test.tsx` (18,381 B) | `NA` |
| `benayaram/Prompt-Wars---5` | C5 · 97.50 verified leaderboard · A | 143/122 · 12,471 · 4/25 · 35 · 11/1 | `tests/ui/flows.test.tsx` (18,381 B) | `not-declared` |
| `YohimaShetty/EventHarbor-AI` | C5 · 97.50 leaderboard score; repo identity link uncertain · C | 140/117 · 11,614 · 4/25 · 35 · 1/1 | `tests/ui/flows.test.tsx` (18,381 B) | `NA` |
| `abhinavkhedwal4-maker/blaugrana-vision` | C4 · 97.08 user-provided claim · A repo/event link | Remote only; GitHub API reports 160 KB | Not locally measured | MIT (GitHub API); README links a deployed URL |

The size hypothesis is not supported as a universal rule: 14 local repos range from 2,758 to 16,453 nonblank source lines, median 6,654.5; only 4/14 fall in 3,000–5,000. Repo size alone does not establish a score effect. The remote repo's GitHub size is below 10 MB, but no full source tree measurement or code execution was performed.

## Product and parameter notes from earlier inspections

All statements in this section about README-described tests, coverage, bundle size, service use, Lighthouse, or axe are **CLAIMED** unless explicitly marked as a static measurement above. No third-party lint/test/build/audit/a11y run was made in Phase 4.

- **SmartStadium:** prior notes describe a React/TypeScript UI and Node API, Firebase/Firestore and Gemini integrations, schema validation, security headers, and lazy routes. Its README claims a small initial bundle and a 78-test suite. These claims were not reproduced; license is not declared in the catalog.
- **Carbon-Twin / EcoStep / Delta:** all focus on emissions calculations but use distinct approaches. Earlier notes describe deterministic calculation modules plus visual explanation; README materials document their assumptions and evidence differently. Stack/provider/testing details beyond the static catalog were not re-audited here. Carbon-Twin's leaderboard-person match remains uncertain.
- **AirWise:** prior report notes an API-backed air-quality assistant with bounded input and a structured validation/fallback path. The README claims 410 tests and a 27.3 KB gzipped UI; neither was run/measured in this pass. Its raw Challenge 6 leaderboard total is manual-inclusive and is not used as the AI score.
- **AirAlly:** direct prior source notes confirm Zod-validated upstream values, provider timeouts, 15-minute caching, deterministic impact calculations, and explicit demo fallback; one AI plan can be absent when providers fail. The UI notes include keyboard-operated tabs and live status text. Its PromptWars attribution is C-grade; its raw 98.80 is treated as about 97.78 AI-only by instruction.
- **Vayu:** README/analysis notes describe a no-key/demo or fallback path and provider-backed air-quality functionality; test, CI, and metric totals remain claims. Its 97.27 is a public scorecard claim, not an official leaderboard result.
- **EcoPilot:** catalog associates the 97.27 public claim with a VYOM NMIET partner event, not a verified Virtual challenge. Its exact challenge mapping is unknown; it is retained for inventory but excluded from same-challenge scoring comparisons.
- **Wayfare:** earlier notes describe an access-first stadium route/planning experience, with a different emphasis from SmartStadium. Its linked author name does not fully match the leaderboard row; no score is reassigned to other challenges.
- **Electify-India:** earlier notes describe a plain-language election explainer and Firebase/Gemini references. Its README mentions a client-side `VITE_GEMINI_API_KEY` fallback; that pattern needs code verification before reuse and is not endorsed by this skill.
- **Challenge 5 planners:** the four `src/engine/budget.ts` files are byte-identical (SHA-256 `04830130a0e9dffd68a0ad1599e80e1c24b23862d4f6d1d37f162625bc297b2f`). README, workflow, and test files also overlap; count this as one dependent template cluster. Pranalika's README claims 405 unit and 14 e2e tests, while the other repos make similar or copied claims; none were executed. EventHarbor's CI badges point to another account's workflow.
- **Blaugrana Vision:** public GitHub metadata and the linked README establish repo/event relevance, public visibility, MIT license, size, and a live URL. The 97.08 score is user-provided and not independently verified; code, test, security, accessibility, and efficiency claims were not audited.

## Eight-file review and runtime status

The requested eight-file-per-repo review is **incomplete**. The supplied per-repo analysis notes and selected code files informed the observations above, but this pass did not reopen and record eight files for each of the 14 local repos; the remote Abhinav repo was not cloned. Thus entry point, handler, test, config, README, largest file, and UI were not all cross-checked uniformly for each project. No third-party scripts were installed or run; test-file counts and README metrics must not be reported as verified test results.

No Google service is claimed as independently verified in this pass. The previous per-repo notes and public READMEs mention Firebase/Firestore, Gemini, Google Cloud/Vertex AI, and Cloud Run in selected projects; service credentials/configuration and actual deployment use were not tested.