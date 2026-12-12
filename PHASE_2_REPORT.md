# Phase 2 report — repository inventory and Challenge 5/6 expansion

**Phase 2 inventory completed; full Phase 3 for other repositories was not started.** A focused, read-only static study of the account's own score-linked submissions is included below, as requested. `data/repos.csv` contains the existing 42-repository baseline plus 34 unique additions: 14 Challenge 6 discoveries, 12 Challenge 5 discoveries/candidates, and 8 other repositories linked to score records. Repository rows are deduplicated by GitHub owner/repository; the per-attempt score history remains in `data/subscores.csv`.

**Evidence labels:** `VERIFIED` means directly observed in an account page, GitHub metadata, or local Git history; `CLAIMED` means stated in a README, post, or user-provided score; `INFERRED` means an identity, event, or origin conclusion not directly established. In the CSV, `score_confidence`, `link_grade`, and `deadline_status` carry the corresponding distinctions; `NA` means the value was not established.

## Priority: repos linked to `data/subscores.csv`

Mapped nine distinct repository identities to score records or submission evidence:

| Repository | Score used in catalog | Deadline / snapshot result | Evidence and caveat |
| --- | ---: | --- | --- |
| `4RIVX/Carbon-Footprint-Tracker` | 96.51 (`VERIFIED`) | 2026-06-21 23:59 IST; `d8d919a8736866c817dd365ba55cba7b2e8e562e` at 2026-06-21T16:52:12Z | Challenge 3 title and repo name match; the submission selector was blank. |
| `4RIVX/ArenaOS` | 91.82 (`VERIFIED`) | 2026-07-19 23:59 IST; `54bf349a391d5a43c10bcf8f2586b85ccdf5f04d` at 2026-07-19T18:08:35Z | Challenge 4 title suggests the vertical, but the selector was blank. |
| `arivumathisece2025-arch/eventCreator` | 96.62 (`VERIFIED`) | Challenge 5 working cutoff 2026-11-01 23:59 IST; no eligible snapshot SHA because GitHub reports the repository was created at 2026-11-01T20:27:35Z, after that cutoff. | The account evidence records this repo URL and `eventcreator.vercel.app`; the repository is accessible, but its creation/push timestamps are after the working cutoff. |
| `4RIVX/BreatheWise` | 96.87 (`VERIFIED`) | 2026-11-29 23:59 IST; `0dfd1a9d0740fe04d18e57a83da97288cd354e0e` at 2026-11-27T18:42:50Z | The submission page explicitly selects Challenge 6 and records the repo and deployment. |
| `4RIVX/OfferTrust` | 95.38 (`VERIFIED`) | Event cutoff 2026-11-30 17:00 IST; `5edd1eed72d8ef6689846bd484668f61db4fdfb8` at 2026-11-30T09:28:52Z | The Codex Monarch page explicitly selects OfferTrust and records the repository/deployment. |
| `4RIVX/CivicResolve` | 96.51 (`VERIFIED` score; repo link grade `C`) | 2026-11-21 22:00 IST; candidate repo SHA `b5f4bc96c64dd7b9ab61caaf9c473e00c802457b` at 2026-11-21T11:51:59Z | Public repo owner/name match the account and challenge option, but the submission evidence did not save its repo URL and the selector was blank; this remains a candidate association. |
| `4RIVX/LifeBridge` | 96.81 (`CLAIMED`) | Unknown; event/challenge/deadline were not supplied. | User-reported score only; the repository was created on 2026-12-05, but its score date/event are unknown, so no cutoff can be assigned. |
| `chinmaymeshram1-wq/promptwar` (EcoPilot) | 97.27 (`CLAIMED`) | Unknown; the VYOM NMIET event cutoff was not found. | README reports the score and provides a live demo; do not treat it as a Hack2skill Virtual leaderboard score. |
| `PrashantDevX/Vayu_Hack2Skill` | 97.27 (`CLAIMED`) | 2026-11-29 23:59 IST; `08c6ad8ca650d7b15af5daaeb69a1ae42c473cfe` at 2026-11-22T10:10:58Z | README identifies PromptWars Challenge 6 and reports the score; it is a README claim, not a platform score capture. |

`CivicResolve`'s score is verified, and `4RIVX/CivicResolve` is included as a `C` candidate: its public GitHub owner and repository name match the account/challenge option, and its repository creation/commit fall within the event window, but the saved submission evidence omits the repo URL and has a blank selector. The repo API has no homepage value and the submission capture does not retain a deployed URL, so `live_url` is `NA`. The other public score sources name projects such as CarbonWise, VoteQuest, Nexora, AegisBridge, FIFA FanConnect, StadiumAI Copilot, Blaugrana Vision, ArenaOS AI, ElectionGuide, and Greenproach. I searched these project names with PromptWars/GitHub and inspected the available posts/articles; I did not find another repository link that met the owner-and-project evidence bar. A Challenge 2 `VotePath` repo surfaced, but its README identifies a different author, so it was not assigned to the Amardeep/ElectionGuide score record. These are unresolved mappings, not claims that no repository exists.

The catalog's `score` is the latest or only score associated with that repo/challenge. For multi-attempt entries, all attempts remain in `data/subscores.csv`; scores from a person's different challenge are deliberately not copied onto a repo row. `A/B/C` retains the existing meaning: same person/same challenge; same person/different PromptWars challenge; or a candidate whose identity/event link is unresolved. Newly found event repos without a leaderboard identity are marked `C` and described as such in `notes`.

## Challenge 6 expansion

Added 14 public repositories. **VERIFIED:** the listed GitHub pages/repos were reachable in the sources checked and metadata is recorded where collected. **CLAIMED:** the repository README or public project article identifies the project as PromptWars Virtual Challenge 6; the `C` grade means no same-person leaderboard link was established for these additional authors:

- `pavankarthikeyaatchyuta-lab/BreatheWise-AI`
- `Heet6017/nivora`
- `bhagya0007/vayuwise-ai`
- `ASingha165/AERIS-AI`
- `Thanatos9404/exhale`
- `PrashantDevX/Vayu_Hack2Skill`
- `adityaZ-dev/VayuDost`
- `shivamdwivedicse/airsaathi-urban-air-quality`
- `sornambiga-7/AirAware-AI`
- `siddhesh-K7/BreatheWise-AI`
- `BishtNikhil/prana-ai`
- `Bhavana0212/swachh-vayu-ai`
- `swatiicfai/PromptWars-Challenge-6` (AuraAir)
- `saardhakram/shwas`

The first ten were checked through repository README/search evidence and GitHub API metadata. Their cutoff SHA and commit time are in `data/repos.csv`. For the four additional repositories, the public project evidence was inspected but the API metadata/deadline SHA was not collected; these fields are explicitly marked `NA`/`deadline-commit-not-queried`. Other surfaced posts (including Aireolifye and Airkind) did not expose a repository URL in accessible text, so no repo was invented.

The Challenge 6 cutoff, 2026-11-29 23:59 IST, is directly recorded in `evidence/rubric/pwvirtual-challenge6.md`.

## Challenge 5 expansion

Added 12 public repository links/candidates. **VERIFIED:** repository pages/links are reachable where stated. **CLAIMED:** README or public posts connect the explicit links to Challenge 5; `PriyanshCG/PromptWars` remains an **INFERRED candidate** because the fetched README does not name Hack2Skill or Challenge 5:

- Explicit README/search event links: `soumyadeepmagnusx/celebration-event-planner`, `ganeshkumart3095-cyber/samaroh`, `Harsha-code-per/UtsavOS`, `MdIbuA/Celebrai`, `psryogeshwar-14/CelebrateAI`, `Saurabhtbj1201/EventGenie-AI-Powered-Celebration-Event-Planner`, `vinaypinagadi/EventCraft-AI`, `ASingha165/Vow-Vibe-AI`, and `nilesh0199/ayojan_ace_promptwars_virtual_challenge5`.
- Public Challenge 5 posts link to `chakriburidi237-crypto/EventGenie-AI` and `Joshuamathewj2/Thoran`; both repository links resolved, but their separate app shortlinks did not, so live URLs and deadline SHAs are left unknown.
- `PriyanshCG/PromptWars` is included only as a **candidate**: the fetched README describes an event planner and the repo is named PromptWars, but the visible text does not explicitly identify Hack2Skill or Challenge 5.

For nine newly discovered repos plus the previously known `Exodus2004/celebration-event-planner`, GitHub API metadata and the last commit at/before the Challenge 5 cutoff were recorded. `satiricalguru/utsav-ai` returned HTTP 404 and is not in the catalog. The Challenge 5 close of 2026-11-01 23:59 IST is from a public challenge guide, not from the previously captured official account page; it is treated as a source-backed working cutoff, not a newly verified official account value. A public Hack2skill launch post establishes the event start but not the close time. The corrected EventCreator repo was accessible via the proper owner path, but GitHub timestamps place its creation after this working cutoff, so no SHA was recorded for it.

The search was human-paced and source-driven, not a complete census of every GitHub repository on the internet. This catalog means “public repos found in the cited searches and sources,” not proof that no additional public submission exists.

## Shared Challenge 5 budget module

**VERIFIED locally:** the four files `akshayparihardev/Promptwars-Challenge-5/src/engine/budget.ts`, `benayaram/Prompt-Wars---5/src/engine/budget.ts`, `pilla-tharun-kumar/Pranalika-challenge-5/src/engine/budget.ts`, and `YohimaShetty/EventHarbor-AI/src/engine/budget.ts` each have 184 lines and the same Git blob ID: `9578365c3bf4fa464f622184ec50d88c6731384e`.

- Earliest tracked addition among these four is Akshay's commit `730a3d544d83468b366daf641a29de62b1d2c74d`, dated 2026-10-26 10:27:41 IST.
- Benayaram's copy first appears in `7ab5c8d5c493bccf946116e2d55972c1584cd3ed` on 2026-10-30 13:31:10 IST; Tharun's in `6fdc3e00feb8b0272d3d895373a59018bbde7a7c` on 2026-10-30 23:13:20 IST; Yohima's one-commit repo has it on 2026-11-01 14:39:58 IST.
- Exact-identifier searches for `PRIORITY_WEIGHT`, `CONTINGENCY_PCT`, `scaleGuests`, and `categoryNeeds` did not surface an earlier public code source or tutorial containing this implementation. Other Challenge 5 projects have budget engines, but the inspected material did not establish the identical module.
- **INFERRED conclusion:** Akshay's repo is the earliest observed copy among these four, not a proven original source. Shared private material, an unindexed source, or another earlier origin cannot be ruled out; no copying direction is asserted.

## Dataset and limits

- **VERIFIED by script:** `data/repos.csv` has 76 unique owner/repository rows (42 baseline + 34 additions); there are 33 rows in `data/subscores.csv`; the CSV has no duplicate keys, blank fields, malformed repo URLs, or verified snapshots later than their listed deadlines. The 42 existing analysis reports were also counted.
- 9 distinct repository identities have a score/submission link from `data/subscores.csv` or its linked evidence; 6 have a verified pre-deadline commit SHA. `eventCreator` was created after the working cutoff and has no eligible snapshot; LifeBridge and EcoPilot lack a known deadline. CivicResolve remains a candidate repo-to-submission association.
- Known cutoff snapshot SHAs for the expanded Challenge 5/6 repositories and score-linked repos are stored in the CSV. Rows with incomplete metadata are marked `NA` and their reason is in `deadline_status` or `notes`.
- The pre-existing 42 baseline rows were retained. For baseline repositories outside the Challenge 5/6 and score-priority scope, GitHub `license`, `created_at`, `pushed_at`, live URL, and deadline snapshots were not re-collected in this phase and remain `NA` where absent; the existing per-repo analysis files remain the reference.
- No code from other analyzed repositories was copied. A narrow, read-only static inventory and Git-diff study of the account-linked repos is appended below; no project scripts, builds, or tests were run, and Phase 3 for other repos remains unstarted.

## Code Quality study: account submissions (scoped static-only)

### Evidence and limits

- **VERIFIED:** the logged-in submission captures in `evidence/rubric/` show the scores, current repository field where present, and attempt counts. Direct submission-page repo URLs were available for Carbon-Footprint-Tracker, ArenaOS, eventCreator, BreatheWise, and OfferTrust. CivicResolve's submission page did not save a repository URL; `4RIVX/CivicResolve` is only a candidate association and is excluded from the direct-link comparison.
- **VERIFIED:** Code Quality and other score values are captured in the submission evidence. There are 14 scored attempt records across the six entries, plus one failed CivicResolve retry with no score. The full row-level records and structural metrics are in `data/own_repo_attempt_metrics.csv`.
- **LIMITATION:** the detail UI showed only a relative age (for example, “a month ago”), not a UTC attempt timestamp. Same-site API reads returned HTTP 499/401; no timestamp was recovered. Therefore commit snapshots are **attempt-index reconstructions**, not proven exact-time snapshots. Commit hashes and Git commit times are verified independently.
- The static measurements are tracked-tree file counts, source-extension file/line counts, named test-path counts, package/dependency counts, and configuration-file presence. Source counts include tracked generated/artifact paths (notably ArenaOS); test-file counts are not test counts. Lint, typecheck, tests, coverage, builds, audit, complexity, duplication, secret scanning, and live-page metrics were not run; no dependencies were installed and no project scripts were executed.
- Challenge assignment caveat: the Challenge 3/4/5 detail pages displayed a blank selector; their titles/repository fields support the mapping but do not prove the selected vertical. BreatheWise and OfferTrust show the selected challenge explicitly.

### CQ 86 versus CQ 89

| Submission | Challenge association | Attempt CQ | First-to-final snapshot summary | What changed |
| --- | --- | --- | --- | --- |
| `4RIVX/ArenaOS` | Challenge 4 title; selector blank | 86 → 86 → 86 | 114 tracked files / 84 source files / 7,443 source lines / 0 named test files → 258 / 213 / 18,658 / 16 | 161 files changed; 14,700 insertions and 158 deletions. Most additions are under `artifacts/`, tests, generated types, and app code. |
| `4RIVX/OfferTrust` | OfferTrust explicitly selected | 86 → 86 | 81 / 57 / 16,767 / 5 → 113 / 92 / 22,428 / 12 | 117 files changed; 14,639 insertions and 7,968 deletions, including server/repository, UI, and test changes. |
| `4RIVX/BreatheWise` | Challenge 6 explicitly selected | 89 → 89 → 89 | 73 / 55 / 15,921 / 8 → 133 / 102 / 22,483 / 32 | 95 files changed; 9,856 insertions and 2,036 deletions, with changes across server, UI, tests, and docs. |

The CQ 89 repo is not distinguished by a simple size or test-file advantage: BreatheWise's final snapshot has more named test files than either CQ 86 repo, but fewer tracked/source files than ArenaOS and roughly the same source-line count as OfferTrust. BreatheWise has TypeScript, lint configuration, an env example, and CI at its final snapshot; OfferTrust also has those controls plus `SECURITY.md`, while ArenaOS has TypeScript/lint configuration but no CI, env example, or `SECURITY.md`. These mixed signals do **not** establish why the evaluator assigned 89 versus 86. Scores cross different challenges/events, and no evaluator rationale was shown.

### Attempt 1 versus final available attempt

- **ArenaOS (Attempt 1 → 3):** CQ stayed 86 while overall fell 92.15 → 91.82. The snapshot grew from the initial 1-commit tree to the 5-commit tree; the intermediate Attempt 2 tree contains 4 commits. Testing changed 81 → 98 → 96 and Alignment 93 → 88 → 88. The final change from Attempt 2 is the README commit; the earlier expansion added app code, tests, generated types, and evidence. Nothing in the visible scoring explains why CQ remained fixed.
- **BreatheWise (Attempt 1 → 3):** CQ stayed 89 while overall moved 96.88 → 96.87. The tree grew from 17 to 40 commits and 8 to 32 named test files. Testing declined 98 → 97 → 96 while Accessibility rose 98 → 99 → 99; Security 99, Efficiency 100, and Alignment 100 were unchanged.
- **eventCreator (Attempt 1 → 3):** CQ stayed 88 while overall moved 96.51 → 96.62. The commit-index snapshots grew from 21 to 24 commits and 122 to 126 tracked files; the diff is 34 files (+544/−261 lines). Testing rose 96 → 96 → 98. GitHub reports the repository creation after the working Challenge 5 cutoff, so its public availability at each attempt is not established.
- **OfferTrust (Attempt 1 → 2; no Attempt 3):** CQ stayed 86 while overall rose 93.28 → 95.38. The tree grew from 7 to 69 commits, 81 to 113 tracked files, and 5 to 12 named test files; the diff is 117 files (+14,639/−7,968 lines). Efficiency rose 80 → 100 while Testing moved 95 → 94; the score page supplies no explanation for the unchanged CQ.
- **Carbon-Footprint-Tracker (Attempt 1 → 2; no Attempt 3):** both scores were 96.51 and CQ was 88 on both. The selected attempt-index snapshots resolve to the same repository commit, so there is no code diff between those proxies; exact submission timestamps remain unknown.
- **CivicResolve (Attempt 1 → failed Attempt 2; no Attempt 3):** Attempt 1 scored 96.51/CQ 88; Attempt 2 failed and has no score. The candidate tree changed by 51 files (+2,053/−464 lines), but the submission page contains no repository URL, so this diff cannot be tied conclusively to the scored submission.

**Conclusion:** CQ did not move across the available revisions for any repo with repeat scores, even where tracked code and tests changed substantially. Because the evaluator exposes scores but no criterion-level explanation, the evidence shows *that* CQ stayed constant, not *why*. Public searches found three new qualifying full breakdowns, now added as `CLAIMED` rows in `data/subscores.csv`; Arsalan Shaikh’s existing 97.92/CQ 86 report remains there as well. EcoPilot and Vayu each report 97.27/CQ 89 and are below both requested thresholds, so they were not added again.

Qualifying external score reports (all `CLAIMED`, transcribed from participant posts):

- [Aditya Raj — LegalLens](https://www.linkedin.com/posts/aditya-raj-b44951294_promptwars-hack2skill-googlefordevelopers-activity-7509730417604849664-jDZr): 98.5 overall; CQ 100, Security 100, Efficiency 90, Testing 100, Accessibility 100, Alignment 100.
- [Jayant T. — Anubandh](https://www.linkedin.com/posts/jayant-t-a66142411_promptwars-anubandh-generativeai-activity-7509185794687832065-Q0b9): 99.25 overall; CQ 100, Security 100, Efficiency 95, Testing 100, Accessibility 100, Alignment 100.
- [Vaishnavi Kamthe — ClauseGuard](https://www.linkedin.com/posts/vaishnavi-kamthe-b9417a2b4_hack2skill-promptwars-ai-activity-7508505047828443136-nz7r): 98.5 overall; CQ 100, Security 100, Efficiency 90, Testing 100, Accessibility 100, Alignment 100.
- [Arsalan Shaikh](https://www.linkedin.com/posts/arsalanshaikh123_promptwars-googlefordevelopers-hack2skill-activity-7472617516389797888-ePcR): 97.92 overall; CQ 86, Security 98, Efficiency 100, Testing 98, Accessibility 96, Alignment 100. This row pre-existed the current search.

### Reproducibility and completeness

- **VERIFIED by script:** `data/own_repo_attempt_metrics.csv` contains 15 attempt-index rows: 14 scored and one failed retry; each row includes the score fields, repository URL status, commit SHA/date, static inventory, and unrun-check flags.
- `data/subscores.csv` now has 36 rows (14 `VERIFIED`, 22 `CLAIMED`), including the three new qualifying external reports and the previously recorded Arsalan report.
- No `npm install`, build, app launch, tests, or other repository scripts were run. Other-repository Phase 3 work was not started.