# PromptWars research case studies

**Research snapshot:** 2026-12-10. Public pages and source files were reviewed read-only. GitHub CLI (`gh`) was not installed; public GitHub pages, raw source URLs, and the unauthenticated GitHub API were used instead. Several public repositories are cloned and pinned for static inspection; no competitor repository was executed or built. See [`repository-reverse-engineering.md`](repository-reverse-engineering.md) for source paths and commit boundaries.

## Executive findings and coverage

- The official PromptWars Virtual site describes a recurring build/deploy competition with technical and narrative submission components. Its challenge brief, rules, and judging details vary by edition; this file keeps Challenge 4, Challenge 5, and other formats separate. [PromptWars Virtual](https://promptwars.in/promptwarsVirtual.html)
- No official final top-five/top-ten leaderboard snapshot was found in the accessible sources. Challenge 4 has an especially strong participant-reported #1 claim plus several lower-rank reports, but these do not constitute a complete top-five cohort. Do not infer missing top names from scattered posts.
- Official sources now document two distinct PromptWars In-Person Mumbai rounds: April 12 (finance literacy) and June 13 (exam-season mental well-being). Both have podiums but no complete numeric leaderboard or scores; Ian John Almeida's participant-reported ranking/pitch account matches the June brief, not the April event. No podium submission repository was verified.
- A separate PromptWars collaboration has a detailed participant-owned project repository with a reported AI-evaluation rank/score and a distinct judged prize. Those are valuable engineering observations, but the evaluation claims are not independently confirmed by an organizer leaderboard or rubric.
- No organizer-owned scoring implementation or detailed score-calculation source code was identified during this research. This means **not located**, not proof that no such code exists.

The expanded machine-readable records, source URLs, team-status fields, and uncertainty labels are in [`participant-database.csv`](participant-database.csv). [`research-ledger.csv`](research-ledger.csv) is an earlier compact extract; neither file is an exhaustive participant export.

## Case A — PromptWars Virtual Challenge 4

### Event and scoring evidence

The challenge is titled **Smart Stadiums & Tournament Operations**. The official series page says participants submit code and a live preview, plus narrative artifacts including a technical blog post and a LinkedIn build-in-public post. [Official series page](https://promptwars.in/promptwarsVirtual.html)

The Hack2Skill [Challenge 4 explainer](https://www.youtube.com/watch?v=9-forxKsm0E) describes evaluation dimensions including code quality, security, efficiency, testing, accessibility, and problem-statement alignment. The earlier series explanation also says the latest of three attempts counts; retain that as an edition-specific rule only. No weights or official scorer source code were found in the reviewed materials. The live/current platform view was not captured as a dated final leaderboard snapshot.

| Person | Publicly reported placement | Score information | Evidence class and caveat |
| --- | --- | --- | --- |
| Vinay Bhadane | #1 of 46,270 | 5,000 Prompt Credits, which are rank-based reward credits rather than an AI evaluation score | First-party [participant post](https://www.linkedin.com/posts/vinaybhadane_promptwars-hack2skill-googlefordevelopers-activity-7492983669800869888-h_t1); not independently captured from the official leaderboard |
| Shreyansh Gupta | #278 of 46,719 | AI evaluation score 88.81/100; report gives 100 efficiency, 98 problem alignment, 98 accessibility, and 96 security | [Times of India report](https://timesofindia.indiatimes.com/education/news/iit-madras-student-ranks-among-top-0-6-in-google-for-developers-hackathon-meet-shreyansh-gupta-the-young-developer-building-with-ai-and-ar/articleshow/133731262.cms) and participant post; secondary reporting, no matched project repository established |
| Mohammed Faizal M | #296 of 46,249 | Not stated in located source | First-party [participant post](https://www.linkedin.com/posts/mohammed-faizal-m-b3242b311_promptwars-vibecoding-generativeai-activity-7492919387277049856-ckip); no matched repository established |
| Peddapudi Siva | Top 400; exact rank not stated | Not stated | First-party [participant post](https://www.linkedin.com/posts/peddapudi-siva-5781b32ba_google-promptwars-activity-7497994988090191872-MTd0); not a top-five/top-ten placement |

The participant-count denominators differ (46,270; 46,719; 46,249). They may reflect different snapshots or counts, but the sources do not resolve this, so retain the original counts rather than normalizing them. Only Vinay's post says top rank; the dataset therefore records a **participant-reported top-one result**, not a verified official top-five leaderboard.

### Repository candidate: `vinaybhadane/SmartStadium`

- **Match confidence:** Medium. The participant profile lists a StadiumIQ/Challenge 4 project, the repository README names Vinay Bhadane and maps a stadium product to challenge requirements, but no official submission link or exact submitted artifact was found. [Participant profile](https://in.linkedin.com/in/vinaybhadane) · [repository snapshot](https://github.com/vinaybhadane/SmartStadium/tree/350c87cd102f5d8b5e2803a36b2070ae84ad2e2c)
- **Snapshot:** commit `350c87cd102f5d8b5e2803a36b2070ae84ad2e2c`, observed 2026-07-08 in the prior repository review. The snapshot may not match the code submitted during judging.
- **Architecture and stack (README claims):** React 19/TypeScript/Vite client; Node 22/Express 5/TypeScript server; Gemini, Firestore, Cloud Run, Secret Manager, and Cloud Logging. The README describes a feature-folder monorepo and maps navigation, crowd management, accessibility, transport, sustainability, multilingual support, and operations reports to its interface. [README at the snapshot](https://github.com/vinaybhadane/SmartStadium/blob/350c87cd102f5d8b5e2803a36b2070ae84ad2e2c/README.md)
- **Verified source observation:** `server/src/features/operations/crowd.ts` computes occupancy percentage from `occupancy / capacity`, applies named busy/critical thresholds, and clamps a simulated random-walk occupancy to configured bounds. The random source is injectable, enabling deterministic tests. [Source](https://github.com/vinaybhadane/SmartStadium/blob/350c87cd102f5d8b5e2803a36b2070ae84ad2e2c/server/src/features/operations/crowd.ts)
- **Verified source observation:** `server/src/features/operations/briefing.ts` converts a Firestore-derived situation snapshot into zone, incident, and sustainability text, then asks Gemini for exactly four concise operational sections under 220 words. A bounded TTL cache avoids repeating inference for the same latest report. [Source](https://github.com/vinaybhadane/SmartStadium/blob/350c87cd102f5d8b5e2803a36b2070ae84ad2e2c/server/src/features/operations/briefing.ts)
- **Repository-author claims, not independently tested:** the README reports automated tests, security hardening, accessibility audits, and performance measurements. Participant code was not run; those claims are not treated as independently verified test results.

### Additional Challenge 4 candidate, not a verified leader

The GitHub profile for [Arnab De](https://github.com/Arnabde2006) links [`stadium-copilot`](https://github.com/Arnabde2006/stadium-copilot), describes it as a PromptWars Virtual Challenge 4 project, and reports a 90.97/100 AI evaluation score. No rank was found, so this score does not put the project in a top-five sample. It is an optional unranked comparison candidate; do not infer leaderboard placement from score or repository claims.

## Challenge 5 and 6 selection notes

These editions were checked as potential cohorts but are not represented as ranked samples because a dated, complete top-five/top-ten leaderboard and defensible repository matches were not found.

- The Hack2Skill [Challenge 5 explainer](https://www.youtube.com/watch?v=fdi63eSyyYM) discusses code quality, security, efficiency, testing, accessibility, and problem-statement alignment, describing alignment and code quality as especially impactful. It says the post-evaluation top 400 earn credits; it does not publish an official top-five leaderboard snapshot or scoring implementation in the accessible material. Treat this as Challenge 5 evidence only.
- The Hack2Skill [Challenge 6 explainer](https://www.youtube.com/watch?v=-T4IllyVC6o) says the submission-time leaderboard is not final, a final evaluation occurs after submissions close, and only the final submission score is considered. It also describes post-evaluation top-400 rewards and a grievance process. No complete public top-five snapshot was located, so no Challenge 6 participant was promoted into a leader cohort based on a claimed score alone.
- Candidate repositories found for event planning and air-quality projects were not assigned ranks without leaderboard evidence. Public availability or detailed README claims do not establish that a project ranked highly or was the exact submitted artifact.

## Case B1 — PromptWars In-Person Mumbai (2026-04-12)

Hack2Skill's [April 12 announcement](https://www.linkedin.com/posts/hack2skill_promptwars-mumbai-buildwithai-activity-7446152449658167297-5G1p) describes a one-day Mumbai build using Google Antigravity. The official [PromptWars city map](https://promptwars.in/promptwars.html#promptwars-locations) separately dates a Mumbai round to April 12 and identifies its finance-literacy brief and podium: **Aryan Sharma / FinSwipe** (winner), **Puru Goyal / FinBuddy** (first runner-up), and **Devang Deokule / FinLit** (second runner-up). This is an official podium record, not a numeric leaderboard export; no scores, complete board, rubric weights, repositories, or exact submission artifacts were found.

## Case B2 — PromptWars In-Person Mumbai (2026-06-13)

The official [PromptWars city map](https://promptwars.in/promptwars.html#promptwars-locations) dates a second Mumbai round to June 13, with a student exam-season mental-well-being brief and podium: **Ian John Almeida / Saathi**, **Priyank Patil / Mind Ease**, and **Abhishek Tiwari / Mind Mirror**. A separate [Hack2Skill result post](https://www.instagram.com/p/DZ4uJDkCn_f) published June 22 names the same trio, and the [Hack2Skill X post](https://x.com/hack2skill/status/2069017980550398129) echoes it. These sources identify the June podium; they are not results for the April finance round.

Ian's [first-person account](https://www.linkedin.com/posts/ianalmeida_i-won-my-first-hackathon-hosted-by-google-activity-7476099538068443136-DHEz) describes a brief about students preparing for competitive exams; he reports being #13, then #8 after five broken deployment links were disqualified, and then winning after code review and a judge pitch. He describes using Cursor with Claude Code, parallel AI services, an intentionally Duolingo-inspired interface, and checking deployment links. The matching brief/podium strongly associates the account with the June round, but the reported leaderboard movement and workflow remain participant narrative, not official scoring rules. The official sources do not publish numeric scores, the complete leaderboard, criterion weights, or the exact final numeric rank.

The city map publishes project titles but no GitHub links. Search found a possible [GitHub profile](https://github.com/Ian-Almeida), but no repository was explicitly linked from the event post or reliably connected to the submitted app. The other podium finishers likewise have no confidently matched submission repositories in the accessible evidence. This event supports process lessons from a participant account, not code-level REA of the full podium.

## Case C — PromptWars collaboration at VYOM Club, NMIET

The repository owner describes **Build Beyond AI / PromptWars Hackathon 2026** with Google for Developers, H2S, and VYOM Club, NMIET, held on 2026-10-23. This is kept separate from PromptWars Virtual. The accessible evidence is participant-owned rather than an organizer-published event result.

### Reported result and match confidence

The author of [`chinmaymeshram1-wq/promptwar`](https://github.com/chinmaymeshram1-wq/promptwar/tree/57e1efb7caa1a68606b51714bdf75e060cd40baf) reports **97.27/100 and AI-evaluation rank #2** in a code-review round, then **1st prize** after a separate pitch/viva round. The README lists security, efficiency, accessibility, and problem-alignment scores of 100, testing 98, and code quality 89 “since refactored.” These are distinct result types and participant-reported values; code quality is explicitly post-refactor in the README. No official leaderboard, rubric, or score breakdown was located for this collaboration. [README at snapshot](https://github.com/chinmaymeshram1-wq/promptwar/blob/57e1efb7caa1a68606b51714bdf75e060cd40baf/README.md)

The GitHub API identifies `57e1efb7caa1a68606b51714bdf75e060cd40baf` as the observed `main` commit, authored 2026-10-23 17:33 UTC; its commit message adds post-result documentation and award photos. The owner explicitly connects this repository to the event, so repository-to-project confidence is high, but no immutable original submission snapshot was found.

### Static source findings

- **Product and architecture (README):** EcoPilot turns a free-text weekly lifestyle description into a personalized carbon-reduction plan. React 19/TypeScript/Vite calls a shared Node handler deployable as a Vercel function, Cloud Run container, and Vite development endpoint; Gemini performs extraction/planning while shared tools calculate emissions, benchmarks, action rankings, and projections. The repository lists Zod, `@google/genai`, Firebase telemetry, Vitest/Testing Library, and axe-core. See the [architecture and technologies in README](https://github.com/chinmaymeshram1-wq/promptwar/blob/57e1efb7caa1a68606b51714bdf75e060cd40baf/README.md).
- **Bounded agent loop:** `server/agent.ts` defaults to a six-turn maximum and 15-second per-call timeout, supports a fallback model, records token usage, and returns a deterministic narrative if a model response fails after valid data extraction. [Source at snapshot](https://github.com/chinmaymeshram1-wq/promptwar/blob/57e1efb7caa1a68606b51714bdf75e060cd40baf/server/agent.ts)
- **Schema-checked tool boundary:** `server/agentTools.ts` validates lifestyle and narrative arguments with Zod, enforces call ordering, computes benchmarks/rankings from server-side state rather than model-supplied numbers, and filters proposed actions to known IDs. Invalid or unknown calls return an error to the model rather than being accepted. [Source at snapshot](https://github.com/chinmaymeshram1-wq/promptwar/blob/57e1efb7caa1a68606b51714bdf75e060cd40baf/server/agentTools.ts)
- **Prompt and UX claims:** the README describes an agent trace, model/token visibility, demo mode, deterministic fallback, explicit methodology, bounded request handling, and security/accessibility practices. These can be checked in the repository but were not all independently validated against a running application.
- **Testing/deployment claims:** the README claims 112 tests, 93% coverage, axe/Lighthouse results, container CI, and live smoke tests. None were rerun for this research, consistent with the static-only rule.

## Cross-case interpretation

| Evidence-backed observation | Evidence | Reusable interpretation | Confidence / limitation |
| --- | --- | --- | --- |
| Separate deterministic state/math from AI-generated narrative | SmartStadium crowd thresholds and telemetry; EcoPilot validated calculation tools and model-selected explanations | Keep calculations, eligibility, ranking, and other invariants in deterministic code; use AI for language, extraction, or prioritization with bounded outputs | Repeated technical pattern across two repositories from different editions; does not prove a causal rank advantage |
| Map the product explicitly to the prompt | SmartStadium README requirement map; EcoPilot README feature/evaluator table | Make every requirement visible in the product and in reviewer-facing documentation | Observed in two repository docs; the documents are author-written and one rubric is not independently verified |
| Bound AI operations and provide useful fallback behavior | SmartStadium report TTL; EcoPilot turn/time budgets, fallback model/narrative and demo path | Treat latency, quota exhaustion, and unavailable models as normal product states | Direct code/repository evidence; no causal score claim |
| A working deployment and presentation matter in a live event | Hack2Skill describes deployed prototypes; Ian's first-person account stresses broken demo links and a judge pitch | Verify the actual submitted URL, seeded demo path, and presentation flow before submission | Official organizer statement plus participant narrative; exact scoring weights unavailable |
| Reported metric, leaderboard place, reward credits, and judged prize can diverge | Challenge 4 credits vs AI score; EcoPilot AI rank #2 vs claimed judged first prize; Mumbai winner narrative | Store every result with a type, source, and timestamp; never collapse into a single “score” | Strongly supported across sources; no shared scoring framework |

**Do not claim:** that these projects won because they used a particular framework, number of features, model, UI style, or test count. The cohort is incomplete, artifacts may have changed after judging, and scoring code/official full rankings are unavailable.

## Evidence gaps and next research actions

1. Request or discover a dated official leaderboard export for each challenge; record score labels, tie behavior, and whether it is pre- or post-evaluation.
2. Locate organizer-owned exact-edition rubrics and evaluation code, if published; distinguish inaccessible/not found from nonexistent.
3. Follow participant-owned links to exact repositories and preserve the commit submitted, not merely today's `main` branch.
4. For each rank in the top-five sample, separately record missing profile, missing repository, or uncertain match instead of dropping the row.
5. Re-run the discovery process for each new challenge. This snapshot is not a permanent leaderboard or an edition-independent judging rubric.

## Research supplement — 2026-12-10

The earlier 2026-12-09 snapshot above is preserved as historical context. The current TCU evidence is from authenticated Google Chrome and limited to the top ten per the user's narrowed scope; the board remains live and its finality is unknown. The Chrome capture, event inventory, and research gaps are in [`research-coverage.md`](research-coverage.md). The public Syntax Squad event/rules pages and their rubric discrepancy remain a separate edition. Commit-pinned static source analysis of SmartStadium, EcoPilot, two Parul projects, and the TCU MEDISIGHT and RESILIA projects is in [`repository-reverse-engineering.md`](repository-reverse-engineering.md); `MediStock-TCU` has only partial repository evidence. Structured leaderboard and repository records are maintained separately in [`leaderboard-database.csv`](leaderboard-database.csv) and [`repository-database.csv`](repository-database.csv). No complete official final leaderboard or three complete leaderboard-backed historical cohorts were established.

## Case D — PromptWars x Parul University (2026-09-05)

### Official challenge and results

Parul University's [event retrospective](https://www.paruluniversity.ac.in/news-and-awards/promptwars-x-parul-university-inside-a-google-backed-vibe-coding-hackathon) describes a surprise brief asking participants to build an AI agent or website that mentors final-year students through project selection/design. It reports 510 registrations and 300+ attendees, not a count of scored submissions. It describes a live numerical leaderboard, with the top ten invited to pitch working websites to a jury. The article says **Dikshant Agarwal topped the numerical ranking**, then separately names **Dev Sonar** as winner, **Aryan Maurya** as first runner-up, and **Harsh Chavan** as second runner-up. It provides no numeric score, exact displayed rank, rubric weights, stage-combination formula, or full leaderboard. Do not equate the numerical leader with the award winner.

The university article gives a challenge summary, not a verbatim copy of the original surprise prompt. Criteria cannot be inferred from its wording. Per-event evaluation facts and unknowns are tracked in [`scoring-methodologies.md`](scoring-methodologies.md).

### Participant/project matches and pinned repositories

- **Dikshant Agarwal — ProjectMentor AI / Project Architect AI:** GitHub's public profile API for [`dikshant363`](https://github.com/dikshant363) returns the display name “Dikshant Agarwal”; the account owns [`projectmentor-ai`](https://github.com/dikshant363/projectmentor-ai/tree/9d7488ddf313ac2484d764de5f7a5218580cfaed). Its README calls this an “Official PromptWars x Parul University Hackathon Release” and links the event. Together with Parul's numerical-leader statement this supports a **High** identity/project/event match, but neither an organizer repository link nor exact judged SHA was found. Observed `main` SHA `9d7488ddf313ac2484d764de5f7a5218580cfaed` was committed `2026-09-05T13:44:40+05:30`; a same-day head is not proof of the submitted version.
- **Dev Sonar — Project OrbitMentor:** Parul names Dev as award winner and calls the winning project Project OrbitMentor. GitHub's public profile API for [`Devsonar19`](https://github.com/Devsonar19) returns “Dev Sonar”; its [`Project-OrbitMentor`](https://github.com/Devsonar19/Project-OrbitMentor/tree/4058ca8635c6da4cfb0af9be7abbe4fb4e8e76b6) name/owner matches. This is a **High** owner/project/event match, but the exact judged version remains **Unknown**. Observed `main` SHA `4058ca8635c6da4cfb0af9be7abbe4fb4e8e76b6` was committed `2026-09-05T13:52:53+05:30`.
- **Repository-versus-retrospective mismatch:** the university article describes OrbitMentor as React/TypeScript with a Python backend calling Gemini. The pinned source is a React/TypeScript/Vite frontend with an Express/Node backend and Vercel serverless handlers. The repository README also advertises Gemini 3.8 Flash, while the article's architecture summary does not name a model version. This is an unresolved provenance/version discrepancy; do not silently rewrite the observed source or assert it is the exact judged code.
- **Public project artifacts:** the article links a live ProjectMentor AI demo at `https://projectmentor-ai.vercel.app/`, but does not link the repositories. The OrbitMentor repository has no clearly identified live demo URL in its reviewed README. Neither demo was browser-inspected in this pass.

### Evidence limits

Only four names are published in the article (the numerical leader and three award podium finishers); the top-ten pitch cohort is not fully named, so a complete top-five/top-ten roster cannot be produced. No participant score breakdown or official rubric was located. Repo scorecards, badges, tests, audit results, and generated model match/feasibility values are project artifacts or author claims, not event scores. No causal feature-to-rank claim is supported.

## Case E — PromptWars x Technical Community University / Technical Community Universe

The user supplied the label **Prompt Wars X – Technical Community University** and the Hack2Skill board URL. The official event page identifies the challenge as **The Last-Mile Healthcare Crisis: Preventing Essential Medicine Stockouts Before They Happen**. It lists submissions from Dec 8, 2026 08:00 to Dec 10 17:00 IST, a finale through Dec 11 18:00 IST, and two submission attempts. It says post-deadline leaderboard standings determine the top-three winners, but also describes a judge-evaluated finalist round; how these outcomes combine is not stated. The page labels team size “Solo” while also using “teams.” A Chrome/Playwright Extension connection was verified on the supplied leaderboard; the user agent contained `Chrome/158.0.0.0` and did not contain `Edg/`. See [`research-coverage.md`](research-coverage.md) for source and status details.

### Chrome live leaderboard capture — 2026-12-10

The selected Chrome tab URL was the supplied Hack2Skill leaderboard, and `navigator.userAgent` identified Chrome rather than Edge. The event page says a score is shown after submissions and that the board is real-time; the page captured before the Dec 10 deadline is therefore live/provisional, not final. Its table columns are `Rank`, `Innovator`, and `Score`; score semantics, team names, and a participant total are not shown.

| Live rank | Innovator exactly displayed | Score exactly displayed |
| ---: | --- | ---: |
| 1 | Vinay S. Bhadane | 97.78 |
| 1 | Kishan | 97.78 |
| 3 | BHAVESH RAM G V | 97.29 |
| 4 | Mohamed Kaif | 97.27 |
| 5 | Yash vardhan Singh Chauhan | 97.21 |
| 6 | Sakshi Pandurang Patil | 97.10 |
| 6 | Ritesh Yadav | 97.10 |
| 6 | kishan sah | 97.10 |
| 9 | Anshu Singh | 97.08 |
| 9 | Harshika kathi | 97.08 |

The two page-one rank-1 entries, three rank-6 entries, and two rank-9 entries are preserved as displayed ties. The page initially showed 77 pages at 10 rows per page, with options 10/25/50/75/100. After selecting 100, the page count changed to eight. Per the user's narrowed scope, only the first ten rows were transcribed in this Chrome pass; scrolling and page-size behavior were checked, but the complete eight-page roster was not extracted. The previous 20 live entries from pages 1–2 remain preserved in [`leaderboard-database.csv`](leaderboard-database.csv); the new Chrome rows are a second capture of the same top-ten names.

Public GitHub user discovery was conducted for the top ten. One plausible participant identity was found: the rank-4 `Mohamed Kaif` name aligns with a public GitHub profile self-identifying as Mohamed Kaif S A and linking `mohamed-kaif-1/Resilia` (identity confidence **Medium**). The repository README explicitly connects the project to PromptWars × TCU (event/project match **High**), but the pinned commit predates the official submission window, so the exact judged version is **Unknown**. The other nine participants have no verified GitHub identity or submission repository in this pass. Additional exact-name GitHub user searches returned no result for `Vinay S. Bhadane` and `Harshika kathi`; results were highly ambiguous for `Kishan` (18,839), `Ritesh Yadav` (162), `kishan sah` (14), and `Anshu Singh` (582). Searches returned candidate accounts `gvbhavesh` for `BHAVESH RAM G V`, `Yashchauhan7535`/`rex5005` for Yash vardhan Singh Chauhan, and `sakshipatil261207` for Sakshi Pandurang Patil; none has a corroborating Hack2Skill link or a verified TCU submission repository, so these remain **Unverified** and are not identity matches. Three distinct leaderboard-linked Hack2Skill profile routes (ranks 1, 2, and 4) rendered the same signed-in `Arivumathi S | My Profile` page and only a Hack2Skill company LinkedIn link; they provide no verified target-participant identity or GitHub link. Source-level findings for Resilia are in [`repository-reverse-engineering.md`](repository-reverse-engineering.md). Do not attribute its rank to any feature: final score methodology, official rubric weights, and finality remain unknown.

### TCU-associated repository leads

- **MEDISIGHT AI — `shivangsaxena1011/TechnicalCommunityUniversity-Hackathon-PromptWars`:** the README links the Hack2Skill TCU event and calls the project MEDISIGHT AI. GitHub's public profile API gives owner `shivangsaxena1011` the display name **Shivang Saxena**. Observed `main` SHA `20f6ff584f14c89f680809b166bbf1d51cf341c4` (`2026-12-06T01:27:15+05:30`) is pinned for static inspection. This establishes a strong repository-to-event candidate link, not a match to any of the three supplied names, a ranked entry, or the exact judged build.
- **MEDISIGHT product claim versus observed implementation:** this is a healthcare supply-chain forecasting, FEFO inventory, and redistribution application. Source shows FastAPI/Pydantic, SQLite WAL, React 18/TypeScript/Vite, scikit-learn, SciPy/HiGHS MILP, and a Leaflet-based digital-twin UI. No generative model client, prompt, RAG pipeline, vector store, or agent loop was found in the reviewed tree; “AI” here describes statistical/optimization decision support, not an LLM agent.
- **MediStock candidate:** `innocentgaming/PromptWars-x-Technical-Community-University-Adi`, SHA `31f007c6e9b76555400bf048fff89cde155250dc`, has only partial static evidence and no verified leaderboard identity. Its README and internal evaluation report display different self-authored audit figures; these are not competition scores. The repo's name/date are not sufficient to claim participant ownership or exact submission.
- **Empty repository:** `marysten555/promptwars-project` describes a TCU submission but has no source/commit. Neither its owner nor the source report could be linked to the supplied leaderboard names.

### Technical observations and boundaries

MEDISIGHT's forecasting selector compares moving average, EWMA, Holt-DOW, and intermittent-demand SBA approaches, with RidgeCV gated behind an 80-day history threshold; its canonical demo seed creates only 60 days. Therefore RidgeCV is ineligible on that default seed. The seed code labels itself deterministic but derives a wave from Python's built-in `hash()`, which is process-randomized unless separately seeded, so repeatability across processes is not established by the code. A 3-stage lexicographic MILP prioritizes unmet clinical demand, then expiry rescue, then costs; the tests encode conservation, expiry and transfer constraints. These are source observations, not an official TCU rubric or proven rank advantage.

The code includes PBKDF2-HMAC-SHA256 password hashing, hashed/revocable bearer sessions, typed role permissions, SQLite `BEGIN IMMEDIATE` transactions, and audit records. However, the app defaults `MEDISIGHT_DEMO_MODE` to true and enables demo-role switching; some read handlers do not visibly require an actor although mutation handlers do. Treat this as a release-hardening review item only; no endpoint was probed or tested. The README's claims of 17 passing tests and frontend type safety were not rerun because competitor code was not executed.