# Cross-competition engineering intelligence

**Research snapshot:** 2026-12-10. This synthesis compares only source-pinned, publicly inspected projects from distinct PromptWars formats. It does not assert that a repository is the exact judged build unless the evidence says so, and it does not treat an observed feature as the cause of a rank or award. Challenge-specific evaluation evidence remains in [`scoring-methodologies.md`](scoring-methodologies.md); detailed source-path reports and commit boundaries are in [`repository-reverse-engineering.md`](repository-reverse-engineering.md).

## Evidence cohorts and comparison limits

| Project / edition | Result evidence | Source snapshot | Confidence boundary |
| --- | --- | --- | --- |
| SmartStadium — PromptWars Virtual Challenge 4 | Vinay Bhadane reports #1 of 46,270; participant-reported, not an archived official board | `vinaybhadane/SmartStadium`, `350c87cd102f5d8b5e2803a36b2070ae84ad2e2c` | Medium project/challenge connection; exact judged commit unknown |
| EcoPilot — Build Beyond AI / PromptWars at VYOM Club, NMIET | Author reports AI-evaluation #2, 97.27/100, and a distinct first prize after pitch/viva | `chinmaymeshram1-wq/promptwar`, `57e1efb7caa1a68606b51714bdf75e060cd40baf` | High first-party project/event association; result is not organizer-verified; exact judged commit unknown |
| ProjectMentor AI — PromptWars x Parul University | University retrospective names Dikshant Agarwal as numerical leader; no score or exact rank string | `dikshant363/projectmentor-ai`, `9d7488ddf313ac2484d764de5f7a5218580cfaed` | High participant/project/event association; exact judged commit unknown |
| OrbitMentor — PromptWars x Parul University | University retrospective separately names Dev Sonar as award winner; not necessarily the numerical leader | `Devsonar19/Project-OrbitMentor`, `4058ca8635c6da4cfb0af9be7abbe4fb4e8e76b6` | High owner/project/event association; organizer description conflicts with observed backend stack; exact judged commit unknown |
| RESILIA — PromptWars x TCU | Chrome board showed Mohamed Kaif at live rank #4 / 97.27 before submission close; score type and finality unknown | `mohamed-kaif-1/Resilia`, `50e496af8f2f3ebe589f71632c8adaee55c023ec` | Medium identity, high project/event README connection, unknown exact submission; commit predates submission opening |

The public TCU board's published finalist-shortlisting dimensions are not an official weighted scoring rubric. The TCU source snapshot predates submissions. Parul's numerical leaderboard and award outcome are separate; EcoPilot's rank/score are author-reported; SmartStadium's rank is participant-reported. No exact judged SHA is verified for these projects. No project-to-score causal effect is established.

## Reusable observations, with evidence level

### 1. Architecture patterns

- **Repeated pattern:** keep domain calculations separate from user-interface and model-provider code. SmartStadium has pure crowd calculations under `server/src/features/operations/crowd.ts`; EcoPilot keeps emissions math in `shared/tools.ts`; RESILIA separates forecasting, verification, allocation, procurement, and policy logic under `src/domain/` from React pages/state. This supports isolated tests and makes assumptions easier to inspect.
- **Applicability:** useful for Challenge 4's code-quality/testing dimensions and for TCU's broadly published functionality/execution language, but it is not a TCU score formula. Select client-only, serverless, or full server architecture from the current product's data/privacy/runtime needs; no single stack repeats across all cases.

### 2. Frontend practices

- **Observed:** EcoPilot provides an example input, explicit demo/AI mode, result provenance, charts, and an expandable agent trace (`src/components/PlanForm.tsx`, `src/components/results/PlanResult.tsx`, `src/components/results/AgentTrace.tsx`). RESILIA splits the workflow into seven task views and derives its Overview's primary action from the current simulation (`src/pages/OverviewPage.tsx`); SmartStadium separates spectator and operator workflows (`client/src/features/assistant/AssistantPage.tsx`, `client/src/features/operations/OperationsPage.tsx`).
- **Repeated pattern:** expose a clear first action, real workflow state, and a visible result/next step. Relevant to usability and demonstration quality; only SmartStadium's competition has publicly described accessibility as a technical evaluation dimension. The other events' weights are unknown.

### 3. Backend engineering

- **Observed:** SmartStadium uses an Express API and Firestore; EcoPilot adapts a shared Node handler to Vercel, Vite development, and Cloud Run; ProjectMentor and OrbitMentor use server-side generation routes; RESILIA has no backend/API in the inspected snapshot. This is a set of alternatives, not a repeated requirement.
- **Engineering use:** place credentials and privileged actions server-side when external services or sensitive data are required; do not introduce a database/auth service to a client-only prototype unless persistence or access control calls for it. TCU's exact architecture rubric is not published.

### 4. AI integration

- **Observed:** SmartStadium uses Gemini for bounded natural-language assistance and operations briefings; EcoPilot uses Gemini function calls to interpret user lifestyle text and select deterministic calculation tools; ProjectMentor and OrbitMentor use request/response generation; RESILIA and MEDISIGHT use statistical/optimization logic without an LLM.
- **Repeated caution:** use an LLM only when it improves the actual task. A challenge mentioning AI is not evidence that every workflow needs an agent or that model use improves a score. This is a product/architecture observation, not an outcome predictor.

### 5. Prompt engineering

- **Observed:** SmartStadium's assistant prompt constrains grounding, missing-data abstention, language, and answer length (`server/src/features/assistant/prompts.ts`). EcoPilot instructs the model to extract stated facts, avoid guessing, call tools in order, and select only known actions (`server/agentPrompt.ts`). ProjectMentor and OrbitMentor request JSON-shaped outputs, but their reviewed response paths parse JSON without complete runtime schema validation.
- **Engineering use:** pair precise instructions with application-side schema validation, authorization, bounds, and an abstain/fallback path. A typed prompt or successful `JSON.parse` alone is not output validation. Exact prompt-quality weights are unknown except in Syntax Squad's separate published rules, whose overview conflicts with its detailed rubric.

### 6. Agentic workflows

- **Observed:** EcoPilot has a bounded tool-call loop (six-turn default, 15-second model-call timeout), validates tool arguments, enforces call ordering, and uses server-held calculation state (`server/agent.ts`, `server/agentTools.ts`). The other inspected assistants are simpler request/response systems; RESILIA has no agent.
- **Engineering use:** add an agent loop only when multiple grounded steps are essential; cap turns/time, validate every tool call, preserve deterministic state, and give useful fallback. These are reliability controls, not evidence of higher rank.

### 7. UI/UX patterns

- **Observed:** RESILIA presents before/after verification plans and explains cutoff timing (`src/pages/VerificationPage.tsx`); EcoPilot shows calculation methodology and model/tool provenance; SmartStadium has loading/error states, language choice, and text status. Repo declarations and author reports are not equivalent to a fresh accessibility audit.
- **Engineering use:** communicate what is live, simulated, generated, calculated, or missing. Accessibility and presentation must be checked against the selected edition's rules, not imported from a different event.

### 8. Product innovation and problem fit

- **Single-case observation:** RESILIA models stale inventory uncertainty as a decision: it ranks stock counts by their allocation swing, protects donor reserves, and checks whether confirmation can arrive before dispatch closes (`src/domain/verification.ts`, `src/domain/allocation.ts`, `src/domain/reserve.ts`). This is a coherent approach to the TCU stockout prompt; it is not evidence that the provisional rank was caused by those features.
- **Single-case observation:** MEDISIGHT uses multi-model forecasts and lexicographic optimization for inventory redistribution (`backend/app/engines/forecasting.py`, `backend/app/engines/redistribution.py`), but it is not matched to a top-ten name or result and is excluded from ranked comparisons.
- **Engineering use:** make the key domain decision and trade-offs visible; do not add generative AI or features just to appear innovative.

### 9. Testing and reliability

- **Observed:** RESILIA's source defines forecast leakage tests, invariant/conservation tests, verification cases, and dashboard E2E tests (`tests/unit/forecast.test.ts`, `tests/unit/invariants.test.ts`, `tests/unit/verification.test.ts`, `tests/e2e/dashboard.spec.ts`). EcoPilot has tests for deterministic tools, agent behavior, validation, caching, and fallbacks. SmartStadium has unit and UI tests in its repository.
- **Evidence boundary:** these are inspected test definitions and author-reported outcomes; competitor suites were not run. Future builds should run the tests themselves and map them to current rubric requirements instead of relying on README badges or test counts.

### 10. Security practices

- **Observed:** EcoPilot bounds request size, validates schemas, applies rate limits/timeouts, and keeps its model key server-side. RESILIA's `src/domain/validation.ts` bounds scenario sizes and rejects invalid identifiers/quantities; `vercel.json` declares strict CSP and security headers, but `docs/EVIDENCE.md` says those headers were not yet live. MEDISIGHT's demo-role switch/default demo mode requires release review before real data.
- **Engineering use:** assess threats and data sensitivity for the current app, prove deployed controls at runtime, and never describe a checked-in header or README claim as production-verified. Security's exact competition weight is only known where an edition-specific source publishes it.

### 11. Performance techniques

- **Observed:** EcoPilot bounds turns, per-call time, overall request time, and uses caching; SmartStadium caches generated reports for a TTL and caps model output; RESILIA ships benchmark scripts and describes a multi-policy simulation budget in its evidence doc. Those benchmark outcomes were not reproduced in this research.
- **Engineering use:** establish a workload and measure the actual build; enforce timeouts and budgets for remote calls. Do not equate reported latency or benchmark numbers with competition scores.

### 12. Presentation and demonstration

- **Observed:** Parul's retrospective says the top ten pitched working websites, with Dev Sonar's award separated from Dikshant's numerical-leader status. EcoPilot's author reports a separate pitch/viva award after AI evaluation. A Mumbai participant says broken deployment links affected the live event flow; that remains first-person reporting. TCU's page describes a finalist round but does not publish how it combines with the leaderboard.
- **Engineering use:** keep repo, deployment, documentation, screenshots, and a short demo path consistent and testable; rehearse the exact primary workflow. Do not infer stage weighting or award rank from a demo anecdote.

## Cross-competition evaluation framework

1. Select the exact competition edition and record its official source URL, submission artifact, deadline, attempts, evaluation stages, published criteria/weights, and finality status.
2. Keep published rubric dimensions distinct from finalist-shortlisting factors, technical audit scores in a repository, participant score reports, and analyst-created internal estimates.
3. If official weights are published, calculate only a **local self-assessment using those published weights**. It is not the organizer's score. If weights or scoring logic are unknown, any numeric assessment must be visibly labeled **internal estimate—not official** and must list its assumptions.
4. Link each criterion to a user-visible feature, exact source/artifact, and reproducible verification. Use `unknown` rather than assigning a score where evidence is absent.
5. Compare a future project only to historical projects from the same challenge when available. Cross-event patterns can inform architecture but cannot substitute for the current rubric.
6. Preserve rank, score type, source, timestamp, identity confidence, repository/event confidence, and exact-submission confidence separately. A same-name GitHub user or an event-related repository is not an identity/submission match by itself.

## References

- [`repository-reverse-engineering.md`](repository-reverse-engineering.md) — commit-pinned source paths, architecture, prompts, tests, security, and limitations.
- [`research-case-studies.md`](research-case-studies.md) — event/result context and official/participant evidence distinctions.
- [`scoring-methodologies.md`](scoring-methodologies.md) — per-edition judging evidence and unknowns.
- [`implementation-patterns.md`](implementation-patterns.md) — actionable future build guidance grounded in these findings.