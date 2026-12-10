# Skill improvement changelog

Append entries in reverse chronological order. Each entry should state the date, evidence or user need that prompted the change, the files updated, and any remaining uncertainty. Preserve previous entries; do not silently rewrite historical findings.

## 2026-12-10 — Surface unindexed repository inspections in the skill snapshot

- Updated `SKILL.md` to disclose two additional local repository snapshots whose selected source files were inspected but whose evidence has not yet been incorporated into the formal repository database or reverse-engineering reports: `Bhavesh-png/ecotrack-ai` at `eb431ae788bc9561e0ab487dbbd3ed4e9bba82c5` and `mohamed-kaif-1/MozhiMatch` at `d62c5fe288be36b4d07c661e103d4cf558144682`.
- Kept both as unindexed leads: the EcoTrack README does not identify a competition, while MozhiMatch's README says “Private hackathon submission repository” but does not name an event. No participant/rank/submission match was established, so formal REA counts and competition totals remain unchanged.
- Synchronized the same baseline and changelog update to the existing user-scope skill copy; follow-up work is to establish provenance and record source-backed analysis before counting either project as a researched competition result.

## 2026-12-10 — Surface current evidence baseline in the existing skill

- Added a dated, bounded research snapshot to `SKILL.md` so future activations immediately see the current inventory, TCU top-ten scope, repository/scoring coverage, and the fact that the broader research remains incomplete.
- Kept detailed counts and event-specific caveats in `references/research-coverage.md`; this summary is explicitly a snapshot and directs users back to that report.
- No new skill or research claims were created; existing skill workflow and capability-test results are preserved.

## 2026-12-10 — Deep REA, skill capability test, and Competition Score Lab

- Expanded the TCU Resilia case at commit `50e496af8f2f3ebe589f71632c8adaee55c023ec`, including exact source boundaries, forecasting/verification/allocation logic, tests, security configuration, and rubric mapping. The snapshot predates submissions; it is not claimed to be the judged build. Reconfirmed that one of ten TCU names has a plausible profile/repository association, with Medium identity, High event connection, and Unknown exact judged version; no lower-ranked replacement or unsubmitted participant was used.
- Ran exact GitHub user searches for the TCU top ten and owner-scoped `PromptWars` repository searches for returned candidate accounts. Search counts/handles and zero-match/API-rejection limitations are recorded in `research-coverage.md`; ambiguous names remain unverified, and no search miss is presented as proof that no repository exists.
- Added `competitive-intelligence.md` with source-pinned cross-event patterns and explicit evidence/result boundaries. Added `skill-capability-test.md`, exercising the existing skill against Parul's organizer retrospective and two pinned project repositories; it correctly declines to invent an official rubric or score.
- Built the separate local-first `score-lab/` application, connected to the existing research CSVs and scoring/case-study references. Added edition-specific rubric selection, user-entered custom criteria/weights, evidence-required self-assessment, internal-estimate labels, readiness checks, local score history, pinned-source/result records, and a loopback-only read allow-list. No historical database rows are changed by an assessment.
- Updated `SKILL.md`, `agent-skill-spec.md`, `research-coverage.md`, `scoring-methodologies.md`, `implementation-patterns.md`, and this changelog. Existing Chrome/Playwright extension configuration and earlier research records were preserved.
- Validation: ten Score Lab Node tests pass. Browser HTTP checks followed `/` to `/score-lab/` (200), returned 200 for the app, app JS, and leaderboard CSV, 404 for unlisted `research-coverage.md` and encoded traversal, and 405 for POST. Chrome verified evidence-backed custom scores (80.0, then 88.0), an 8/8 readiness checklist, custom-rubric version isolation, no horizontal overflow at 390px, and zero console errors after a clean reload. The primary app's test workspace/history were cleared; auxiliary test origins had no stored app data. No competitor repository was executed.
- Remaining work: only one official numeric leaderboard was opened; broader historical full top-five/top-ten cohorts, several TCU identities/repositories, exact judged commits, and official weighted rubrics remain unavailable. No claim is made that the ecosystem research is complete.

## 2026-12-10 — Expand official in-person event inventory

- Inspected the official PromptWars city map in Chrome and recorded 26 dated city rounds with 78 winner/runner-up podium placements and project titles. Added 78 city-specific participant records with no numeric scores and GitHub/repository matching explicitly unverified; the archive is a podium gallery, not a full leaderboard.
- Reconciled the working inventory to 38 distinct event/edition records after separating Mumbai's April 12 finance event from its June 13 mental-wellbeing event and accounting for existing Ahmedabad/Mysore records. Corrected the case study and scoring evidence; the June 22 Hack2Skill result matches the June podium, not the April event.
- Updated `research-coverage.md`, `research-case-studies.md`, `scoring-methodologies.md`, and `SKILL.md` to distinguish city/date editions, podium positions, numeric leaderboard ranks, and the in-person judging description.
- Remaining work: the city archive exposes podiums only; no city numeric leaderboards or score breakdowns were found, and GitHub identity/repository research for the 78 city-podium participants remains undone.

## 2026-12-10 — Connect Chrome, capture TCU top ten, inspect RESILIA

- Connected the existing Chrome `Default` profile through the official Playwright Extension; verified the selected Hack2Skill leaderboard URL and `Chrome/158.0.0.0` user agent without `Edg/`. Changed the board to 100 rows per page and verified 8 pages; transcribed the requested top ten only after the user narrowed scope. Preserved all previous 20 live rows and separately recorded the duplicate top-ten capture.
- Recorded the official TCU healthcare-stockout challenge, published evaluation dimensions, submission window, two-attempt allowance, live-board/finalist process, and unresolved score method/finality. Added a top-ten GitHub candidate record for Mohamed Kaif with medium identity confidence, high repository/event README evidence, and unknown exact judged version. Three distinct leaderboard-linked Hack2Skill profiles returned the signed-in user's `My Profile` page rather than participant details; no H2S GitHub link was exposed.
- Deeply inspected cloned RESILIA at `50e496af8f2f3ebe589f71632c8adaee55c023ec`, including forecast, verification, allocation, policy, UI, tests/configuration, and the passive public demo. The source snapshot predates the submission window; competitor code was not executed or built.
- Updated `SKILL.md`, `research-coverage.md`, leaderboard/participant/repository databases, `repository-reverse-engineering.md`, `scoring-methodologies.md`, `research-case-studies.md`, and `implementation-patterns.md`. Added the AbhiyantriX event-specific rubric description and retained historical Edge capture data as historical only.
- Remaining work: the TCU board's final result, numeric score methodology, weights, team names and individual breakdowns are unknown; nine TCU top-ten identities remain unresolved; the seven remaining leaderboard pages were not transcribed by user scope; broader historical cohorts and exact submission versions remain incomplete.

## 2026-12-10 — Verify live TCU Edge board and extend capture

- Verified the selected authenticated Edge page by its `Edg/158.0.0.0` user agent and supplied Hack2Skill leaderboard URL; captured the exact top ten live ranks/scores and ranks 11–20 as a comparison sample, retaining ties.
- Updated leaderboard and participant databases, coverage/scoring reports, and the TCU case study; kept the current board explicitly provisional/unknown-final and separated identity confidence from repository-match confidence. Added a participant identity-confidence field to the participant database.
- Strengthened `SKILL.md` to inspect scroll/lazy-load behavior and page-size/pagination controls, capture all accessible pages when feasible, and label partial leaderboards accurately.
- Remaining uncertainty: only pages 1–2 of 77 were transcribed; the page offered 10/25/50/75/100 rows per page, but the full roster was not traversed. The score type/rubric/finality are unknown, and no TCU top-ten GitHub identity or repository match was verified.

## 2026-12-10 — Add Parul and TCU repository evidence; diagnose Edge attachment

- Added source-pinned static reports for Parul's ProjectMentor AI and Project OrbitMentor and the TCU-associated MEDISIGHT AI repository; documented one additional partial TCU candidate review. Added identity/repository confidence records and the organizer's separate numerical-leader and award-winner outcomes; retained Aryan Maurya and Harsh Chavan with no guessed GitHub identities.
- Added challenge-specific Parul scoring evidence and unknowns, corrected the malformed empty-repository CSV row, and recorded the Parul numerical-leader claim without inventing a numeric rank or score. Candidate project audit/model metrics remain explicitly separate from official results.
- Verified current Microsoft Playwright MCP docs: its `--extension` path supports attaching to an existing Edge profile, preserves the logged-in session, and allows tab selection; the official extension is not among the four add-ons the user listed. Chrome DevTools MCP's `--autoConnect` is officially Chrome-only and the server is not exposed here. Edge's inspect UI shows `127.0.0.1:9222`, but its standard `/json/version` route returns HTTP 404 and the connected browser still reports Chrome, so no usable Edge connection is confirmed.
- Files updated: `SKILL.md`, `references/research-coverage.md`, `references/scoring-methodologies.md`, `references/research-case-studies.md`, `references/repository-reverse-engineering.md`, `references/implementation-patterns.md`, the leaderboard/participant/repository CSVs, and this changelog.
- Evidence: Parul University retrospective; public GitHub profiles, pinned commits and source; TCU organizer post and repository candidate; official Playwright MCP and Edge DevTools documentation. Competitor repositories were not executed, installed, built, deployed, or modified.
- Remaining uncertainty: TCU's authenticated board and original challenge/rubric remain inaccessible; the top-five/top-ten entries, scores, team names and status are unknown. No three complete leaderboard-backed cohorts or exact judged repository versions were established. Attaching Edge still requires a supported connection to its real CDP endpoint or the Playwright Extension.

## 2026-12-10 — Add current-event coverage and static repository reports

- Added separate leaderboard and repository CSV databases, an event-by-event coverage ledger, and commit-pinned static reverse-engineering reports for SmartStadium and EcoPilot; preserved the earlier 2026-12-09 case-study snapshot.
- Recorded the supplied Technical Community University names only as preliminary user-provided observations. The official leaderboard redirected to sign-in; its status, scores, team names, full standings, and dynamic pagination remain unknown.
- Added public evidence for PromptWars x Syntax Squad's event rules and rubric, including a conflict between its overview and detailed rules page; the project gallery is unpublished and no final top-five ranking was found.
- Expanded `SKILL.md` with the complete competition workflow and current-session tool checks; added evidence-backed provenance guidance to `implementation-patterns.md`.
- Evidence basis: official Hack2Skill/Devpost pages, public GitHub metadata and pinned source, a passive public EcoPilot demo snapshot, and the user's preliminary leaderboard description. No competitor code was executed, installed, built, or deployed.
- Remaining uncertainty: no connected Microsoft Edge session was available; the requested top-five research and at least three complete, leaderboard-backed challenge cohorts are not complete. Exa rate-limited during research; alternative public search and GitHub MCP were used.

## 2026-12-09 — Broaden research and add result-learning loop

- Expanded research coverage to independently investigate at least three distinct completed Prompt Wars or related ecosystem challenges when public evidence permits, with a top-five sample per challenge and top ten where practical.
- Added analysis of public submission descriptions, prompts/outputs, demos, videos, screenshots, technical documentation, deployment, and UX alongside static repository analysis.
- Strengthened exact-edition score-method analysis and comparisons; retained existing explicit gaps around complete final leaderboards, scoring implementation, and repository-to-submission matches.
- Added a sourced post-competition retrospective workflow and reusable template, including preservation of judged versions and dated, non-destructive updates to research records.
- Updated `SKILL.md` activation description and packaging checks to cover the expanded work and reference validation.
- Evidence basis: existing `research-case-studies.md` snapshot dated 2026-12-09 documents three separate event contexts but does not establish complete top-five cohorts for them; this update improves the process and does not claim that missing historical research has now been completed.