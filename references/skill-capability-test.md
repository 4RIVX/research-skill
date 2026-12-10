# Skill capability test — PromptWars x Parul University

**Test date:** 2026-12-10. This is a completed-edition exercise of the existing Prompt Wars Research and Build Playbook, not a new skill. It checks whether the workflow can make a useful development plan while respecting missing official evidence.

## 1. Competition and problem understanding

- **Selected edition:** PromptWars x Parul University, 2026-09-05; completed before this test.
- **Official source:** [Parul University event retrospective](https://www.paruluniversity.ac.in/news-and-awards/promptwars-x-parul-university-inside-a-google-backed-vibe-coding-hackathon).
- **What the source establishes:** participants received a surprise challenge to create an AI agent or website that mentors final-year students through project selection/design. It describes a live numerical leaderboard and says the top ten pitched working websites to a jury.
- **Boundary:** the retrospective is not the verbatim surprise prompt. Treat requirements below as a design interpretation of that published summary and recheck the original brief before building for this exact or a future event.

## 2. Official judging criteria and result interpretation

- **Official numeric criteria/weights:** not located in the retrospective or accessible event materials reviewed. No score formula, automated-versus-human split for the leaderboard, stage aggregation, tie-break, or judge feedback was found.
- **Results:** the official article names Dikshant Agarwal as topping the numerical leaderboard; it separately names Dev Sonar as winner, with Aryan Maurya and Harsh Chavan as award runners-up. Do not equate the award result with the numerical rank. No score or exact displayed rank string is published.
- **Skill outcome:** do not invent a weighted official rubric or estimate the historical score. Maintain an internal implementation checklist below, labeled as a product-planning tool rather than event criteria.

## 3. Historical examples selected and inspected

| Example | Why it is relevant | Pinned evidence | Limit |
| --- | --- | --- | --- |
| ProjectMentor AI / Project Architect AI | Same Parul challenge; official retrospective names Dikshant as numerical leader; project repo self-identifies as a PromptWars x Parul release | `dikshant363/projectmentor-ai`, `9d7488ddf313ac2484d764de5f7a5218580cfaed`; `app/api/generate-project/route.ts`, `lib/ai/gemini.ts`, `lib/validation/profileSchema.ts`, `lib/context/projectStore.ts` | High participant/project/event association; exact judged commit and submitted features unknown |
| Project OrbitMentor | Same event; official article identifies the project with award winner Dev Sonar | `Devsonar19/Project-OrbitMentor`, `4058ca8635c6da4cfb0af9be7abbe4fb4e8e76b6`; `src/server/geminiService.ts`, `src/server/validation.ts`, `src/server/cache.ts`, `src/data/fallbackEngine.ts` | High owner/project/event association; official article's Python backend description conflicts with the pinned Node/Express source; exact judged version unknown |
| EcoPilot and SmartStadium | Cross-event examples for bounded tool use, deterministic calculations, and explicit provenance | `chinmaymeshram1-wq/promptwar`, `57e1efb7caa1a68606b51714bdf75e060cd40baf`; `vinaybhadane/SmartStadium`, `350c87cd102f5d8b5e2803a36b2070ae84ad2e2c` | Different editions and reported result confidence; transfer engineering controls only, not rubrics or causal score claims |

Commit-pinned source findings are in [`repository-reverse-engineering.md`](repository-reverse-engineering.md), Cases A–D. Neither Parul repository is represented as the exact judged version; no competitor code was executed during the research.

## 4. Reusable implementation patterns retrieved

- Keep server-side model credentials and validate input at the API boundary (`app/api/generate-project/route.ts`, `lib/validation/profileSchema.ts`).
- ProjectMentor's generation endpoint uses a structured prompt and deterministic fallback (`lib/ai/gemini.ts`), but `JSON.parse` is not runtime schema validation. Add an explicit output schema, bounds, allowed enum checks, and safe fallback before displaying generated project plans.
- OrbitMentor demonstrates request/response generation plus deterministic fallbacks (`src/server/geminiService.ts`), but fixed “feasibility” labels are not calibrated and its cache keys omit personalization inputs (`src/data/fallbackEngine.ts`, `src/server/cache.ts`). Never present generated/fixed values as measured probability or competition score; include all relevant inputs in cache keys.
- EcoPilot's bounded agent/tool loop and deterministic calculation boundary (`server/agent.ts`, `server/agentTools.ts`, `shared/tools.ts`) are useful if the current product needs multiple model-guided steps. Do not add an agent when one validated request plus deterministic logic solves the brief.
- SmartStadium and EcoPilot expose useful workflow/provenance lessons (`server/src/features/operations/briefing.ts`, `src/components/results/PlanResult.tsx`), but their reported results do not prove these choices caused rank.

## 5. Design and criterion-to-feature map

Because official judging criteria are unknown, this is a **brief-to-feature and internal quality map**, not an official event rubric.

| Published brief need / internal quality check | Proposed feature | Evidence and acceptance test | Status as event criterion |
| --- | --- | --- | --- |
| Mentor final-year students through project selection | Profile intake with validated constraints; a small set of differentiated proposals with trade-offs and assumptions | Test invalid/empty profile, ensure every proposal maps to supplied interests/constraints, label unsupported facts | Brief-level product interpretation; official criterion/weight unknown |
| Help participants design the selected project | Architecture outline, milestone plan, risks, and a concrete first implementation task | Validate required fields in generated JSON; verify every milestone has an outcome and acceptance check | Brief-level product interpretation; official criterion/weight unknown |
| Deliver an “AI agent or website” | Functional web workflow with an optional bounded model service and a deterministic no-key/failure path | E2E profile → proposals → selected blueprint → export; simulate missing key, timeout, malformed output | Delivery form described by organizer; score weight/method unknown |
| Explain quality and trust | Show assumptions, model/fallback provenance, confidence caveats, and user-editable outputs | Tests ensure simulated/generated values are labeled and no placeholder score is called official | Internal reliability/UX check; not a published Parul criterion |
| Pitch a working website if shortlisted | Seeded demo flow, responsive UI, short walkthrough, accessible primary controls, deployed URL checked before pitch | Browser test at desktop/mobile sizes; keyboard pass; test deployed URL and no-console-error path | The retrospective confirms a top-ten pitch stage; its aggregation/weight is unknown |

## 6. Proposed architecture and realistic build plan

1. **Brief/rules pass:** retrieve the exact prompt, clarify allowed APIs/attempts and submission fields; keep official criteria marked unknown until an organizer source is found.
2. **Thin vertical slice:** accessible React/Next.js UI for profile → three-to-five project concepts → selected blueprint. Keep form state and generated results separate from the server secret.
3. **Deterministic domain layer:** implement input normalization, constraint matching, deduplication, and transparent ranking/filters in pure functions with unit tests; do not ask the model to invent numeric fit scores.
4. **Bounded AI adapter:** one server-side route using a schema-constrained response; runtime-validate every field, reject unknown actions, cap input/output/timing, and provide deterministic example/fallback output with provenance labels.
5. **Product quality:** show the rationale and assumptions for each proposal, allow edits, provide loading/empty/error states, and keep the first demo path short and seeded.
6. **Verification and delivery:** run type/lint/unit/E2E/build, invalid-input and missing-model tests; test keyboard/mobile/accessibility, deployment headers/URL, README, screenshots, and submission artifacts; rehearse a short pitch.
7. **Rubric iteration:** when official criteria are found, map each exact criterion to features/tests and re-prioritize. Without them, do not produce an “official” weighted score.

## 7. Source-level implementation evaluation (not event scoring)

| Internal quality area | Observed in the pinned Parul sources | Review finding / improvement | Official event score |
| --- | --- | --- | --- |
| Problem workflow | ProjectMentor repository describes profile → five project recommendations → blueprint/roadmap → mentor/viva/export (`README.md`, `components/mentor/VivaSimulator.tsx`) | A product-level match to the organizer's brief summary is plausible; exact submitted features unknown | Unknown |
| AI and data boundary | Server generation route validates/normalizes profile then calls Gemini; API key stays server-side (`app/api/generate-project/route.ts`, `lib/ai/gemini.ts`) | Add runtime output schema validation; expose deterministic fallback provenance | Unknown |
| Model output/reliability | ProjectMentor uses `JSON.parse` plus deterministic fallback; OrbitMentor bounds inputs and has fallbacks | Parse success does not ensure the declared object shape; OrbitMentor cache key omissions can cross-contaminate personalized results | Unknown |
| Generated scores | Viva path contains heuristic/generated scores; OrbitMentor fallback uses fixed feasibility percentages (`lib/ai/vivaEvaluator.ts`, `src/data/fallbackEngine.ts`) | Label as heuristic or remove; no calibration evidence supports probability-like language | Unknown |
| Tests/deployment | Repositories declare test and deployment setups; reports list tests | Tests were not run in this research; README metrics remain author claims; no exact judged deployment/version verification | Unknown |

**No official numeric self-score was produced.** The rubric is unpublished, judged artifacts are unknown, and the source review is static. This is the intended safe outcome, not a failed scoring calculation.

## 8. Test findings and remediation

- The pre-existing skill already described challenge analysis, rubric retrieval, historical case selection, implementation, testing, iteration, and result learning. The capability exercise found it did not yet expose a cross-competition synthesis reference or an evidence-bounded self-assessment app; `competitive-intelligence.md`, `score-lab/`, and the added `SKILL.md` workflow now address those handoff gaps.
- Initial Score Lab browser review exposed a root/index allow-list mistake and strict-CSP violations from inline bar styles. The server now allows only the intended app/research files, the index route works, and native progress controls render without relaxing CSP.
- A first repository-card iteration mapped a source-link field as though it were a source-path list. That display was removed; the app now links to the pinned source-analysis report for exact paths.
- The custom competition option initially lacked rubric editing. A user-entered criterion editor, 100%-total validation, source URL gate for user-marked published weights, and rating reset on rubric changes were added.
- Validation: ten Node tests pass, including rubric-weight/ID validity, evidence-required scores, readiness URLs, and custom-rubric bounds. Browser smoke tests exercised a user-entered custom rubric, published Syntax Squad weights, per-competition score history, custom-rubric-version isolation, and the 8/8 submission checklist; the app withheld results for invalid/unapplied rubrics and displayed no cross-event score series. At 390px there was no horizontal overflow; after final reload the app had zero console errors. All five test-only reviews and the workspace draft were removed from the primary app origin; the calculations were not competition results.

## 9. Capability-test conclusion

**Pass with a deliberate unknown-rubric limitation.** The playbook correctly interprets the public prompt summary, distinguishes the numeric leader from award winner, selects and compares relevant source-pinned projects, retrieves patterns, proposes an architecture and build/evaluation plan, and refuses to fabricate criteria or an official score. A new task with a published rubric can use the Score Lab's source-linked catalogue or user-entered rubric; external-source authentication, code review, and final competition judging remain human responsibilities.