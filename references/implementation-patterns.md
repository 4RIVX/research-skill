# Evidence-weighted competition build patterns

Use this playbook for future PromptWars challenges and other hackathons. The current competition brief, rules, event format, and rubric always override historical patterns. Evidence references point to [`research-case-studies.md`](research-case-studies.md) and the commit-pinned [`repository-reverse-engineering.md`](repository-reverse-engineering.md); observed patterns are not proven causes of high scores.

## 1. Convert the brief into an explicit build target

Before implementation, extract:

- The target user, urgent problem, context, and constraints.
- Required artifacts: source, deployed app, prompt/process evidence, README, demo, presentation, or narrative post.
- Hard rules: time window, allowed tools, team/solo format, attempt limits, latest-vs-best attempt, eligibility, and deployment requirements.
- Exact judging dimensions and weights, separating automated evaluation from human review.

Create a traceability matrix and fill only what official sources establish:

| Official criterion / requirement | User-visible feature | Acceptance check | Evidence to show | Priority / weight |
| --- | --- | --- | --- | --- |
| Use the exact wording | Small complete workflow | Testable behavior | Screen, test, or demo step | Copy published weight; otherwise `not published` |

Avoid importing rubric criteria from another PromptWars edition. If evaluation details are unknown, label the gap and prioritize explicit problem fit, functional completion, and required artifacts without inventing weights.

## 2. Scope for a working, demonstrable core

1. Choose one primary persona and the most valuable end-to-end job they need to complete.
2. Define a narrow, reliable vertical slice before brainstorming add-ons.
3. Build the first functional path early: input → useful transformation/action → clear result → recovery or next step.
4. Add secondary features only after the core path and required submission artifacts work.
5. Keep a visible time budget for testing, deployment, documentation, and demo rehearsal; a feature that cannot be demonstrated is not finished.

This is a transferable delivery heuristic, not a claim that smaller scope always wins. The Mumbai case shows a first-person account emphasizing a usable interface, a deployed link, and a live judge review; it does not provide a controlled comparison.

## 3. Choose technology and architecture from constraints

- Prefer the user's existing stack when viable; otherwise choose familiar tools with low setup and deployment friction.
- Keep architecture proportionate to the competition window. A small full-stack app with clear API/data boundaries is usually easier to verify than unnecessary services.
- Separate deterministic domain logic from network/model adapters and presentation. SmartStadium's pure crowd calculations and EcoPilot's server-side calculation tools are concrete examples in the case studies.
- Keep secrets server-side. Validate inputs and model/tool outputs at boundaries; set request limits, timeouts, and safe error responses.
- Make the deployment target part of the design from the start: environment variables, build command, health endpoint, expected port, demo data, and cold-start/API limits.
- Do not add a database, auth system, real-time feed, or multi-agent architecture unless the problem needs it and time remains to verify it.

## 4. Use AI where it adds value, not as the source of truth

Design AI features as a bounded pipeline:

1. Provide the task, user context, trusted domain facts, constraints, and output schema explicitly.
2. Mark untrusted user text as data rather than instructions; do not let it override the system role or application policy.
3. Use structured tool/function calls for constrained actions; validate every argument and enforce tool ordering and authorization in application code.
4. Use deterministic code for arithmetic, thresholds, permissions, eligibility, comparisons, and other correctness-sensitive results. Do not let the model invent numbers that the application can compute.
5. Bound retries, turns, output size, and per-call/request time. Handle quota, timeout, malformed output, empty results, and model unavailability.
6. Provide a deterministic fallback or sample/demo mode when possible; label sample data and never present it as live data.
7. Expose useful provenance or an activity trace where it helps the user understand what happened, without leaking private prompts, credentials, or internal secrets.

Useful prompt specification checklist:

- Role and intended audience.
- Specific task and trusted context.
- Required fields, allowed values, and output format.
- Constraints and explicit unknown/abstain behavior.
- Edge cases and what not to assume.
- One or more representative examples only when they clarify behavior.
- Validation and fallback behavior implemented outside the prompt as well.

EcoPilot's source is a concrete case of schema-validated tools, server-owned calculation state, bounded turns, timeouts, fallback models, and deterministic narrative; SmartStadium's briefing prompt bounds output to four sections and 220 words. These are observed in their repositories, not universal scoring requirements.

## 5. Make the interface communicate usefulness immediately

- Give the landing state one obvious primary action and show the intended outcome.
- Use realistic sample inputs or a demo path that works without a secret API key when the challenge allows it.
- Present the result in domain-specific language with the most important next action above secondary detail.
- Provide loading, empty, success, failure, retry, and offline/sample states; never leave fake controls that imply a feature works.
- Check keyboard flow, semantic headings/landmarks, labels, focus, contrast, responsive layout, and reduced motion.
- Avoid relying on color alone for status, and make generated claims distinguishable from measured/live data.

Treat accessibility as both a product requirement and, where the current rubric says so, an evaluation criterion. Do not assume its weight from a different event.

## 6. Verify quality proportionately

Before freezing the submission:

- Run the relevant lint, type-check, tests, and production build.
- Test the main acceptance path and at least one invalid/edge input and failure path.
- Verify model schema parsing, rate limits, deterministic calculations, and fallback behavior when relevant.
- Open the actual deployed URL in a clean browser/session; verify the primary workflow, console/network errors, mobile layout, and demo data.
- Confirm secrets are absent from client bundles and repository history; use environment variables and provide safe `.env.example` placeholders.
- Confirm the submitted repository, deployment URL, README, prompt/process artifacts, and event form all agree and are accessible.
- Capture honest evidence: test commands/results, performance/accessibility measurements, screenshots, and a short demo path. Do not publish unrun or stale metrics.

The project READMEs in the case studies report extensive tests and Lighthouse/axe measurements, but those assertions were not rerun here. Future implementations should distinguish automated evidence from README claims.

## 7. Iteration and final review

Use short, rubric-directed loops:

1. Build the smallest working core.
2. Compare the implementation with the traceability matrix and current rubric.
3. Fix missing requirements, broken main flows, security/data correctness, and deployment first.
4. Improve UX and evidence presentation next.
5. Recheck all user-visible paths after each AI-generated change.
6. Stop adding features when they threaten stability or required deliverables.

For events with resubmissions, verify whether the **latest** or **best** attempt counts before deciding when to submit. Preserve each attempt's repository/demo and score so you can explain what changed.

## 8. Make provenance and trust boundaries visible

- Label sample/simulated data at the point where it appears; do not describe seeded or synthetic metrics as live telemetry. In the SmartStadium snapshot, the server simulates occupancy while the dashboard calls its data real-time (`repository-reverse-engineering.md`, SmartStadium `server/src/features/operations/service.ts`, `client/src/features/operations/OperationsPage.tsx`). This is an observed transparency gap, not a score explanation.
- Distinguish model-generated narrative, deterministic calculations, demo output, and fallback output in the UI. EcoPilot's result view labels Gemini/demo/fallback sources and links its displayed factors to the same module used by its calculations (`repository-reverse-engineering.md`, EcoPilot `src/components/results/PlanResult.tsx`, `src/views/MethodologyView.tsx`).
- Treat prompts as one layer, not the only control: validate inputs and tool outputs, enforce allowed actions in application code, and make unknown/unsupported information abstain or remain visibly missing.
- **Evidence level:** provenance labels and deterministic-vs-model separation are directly observed in these repositories; any effect on a competition score is **Unknown**.

## 9. Reporting and causal restraint

In the final build report, include:

- Exact event/challenge and rubric source.
- Requirement → feature → verification mapping.
- Implemented stack and architecture decisions with reasons.
- Test/build/deployment evidence and remaining gaps.
- AI boundary, prompt design, model limits, and fallback behavior.
- Which historical pattern was applied and why it fits this challenge.
- What is observed vs hypothesized; never promise a score, rank, prize, or causal effect.

## 10. Evidence supplement — 2026-12-10

These are transferable engineering cautions and patterns observed in the Parul and TCU candidate repositories. They are **not** verified score predictors; see the commit-pinned source paths in [`repository-reverse-engineering.md`](repository-reverse-engineering.md) and the edition-specific evidence in [`scoring-methodologies.md`](scoring-methodologies.md).

- **Keep award outcomes separate from platform ranks.** Parul University's retrospective names Dikshant Agarwal as topping its numerical leaderboard and Dev Sonar as the award winner; do not reduce these distinct signals to one rank or assume a human-pitch award is the board's first place.
- **Repeatable architecture pattern — structured generation plus a fallback.** ProjectMentor AI and OrbitMentor both request JSON-shaped LLM output and provide deterministic alternatives. Pair that availability pattern with runtime schema validation, bounded outputs and explicit “heuristic/fallback” labels; their observed code's `JSON.parse`/TypeScript typing alone does not validate the full output structure.
- **Use domain-appropriate non-LLM methods.** MEDISIGHT AI's inspected TCU candidate uses forecasting, FEFO rules and lexicographic MILP rather than an LLM. This shows a technically coherent deterministic route for inventory allocation, not that it matched the unknown TCU challenge or earned a result.
- **Cache the entire personalization context.** OrbitMentor's idea cache key omits tier and its blueprint key omits skills/summary. When adding caching, include all inputs that can change the output and test key separation; otherwise a fast response can return another request's personalized result.
- **Label generated metrics as estimates, not measured confidence.** Both Parul repositories contain generated/fixed “feasibility” or score values without public calibration evidence; MEDISIGHT has forecast/uncertainty outputs but no reproduced accuracy metrics. Show definitions and provenance before presenting such numbers.
- **Pin the source without overclaiming submission identity.** Parul's organizer description of OrbitMentor's Python backend conflicts with the pinned Node/Express repository; a same-day commit is not proof of the judged version. Store the SHA, event connection, and exact-submission confidence separately, and seek an organizer submission link or timestamped artifact before making a direct implementation-to-result comparison.
- **Single-case observation — make uncertain inventory actionable with explicit constraints.** The TCU-linked RESILIA snapshot combines deterministic stock forecasts, stale-count verification ranked by allocation swing, donor reserve protection, dispatch cutoffs, and FEFO allocation (`repository-reverse-engineering.md`, SHA `50e496af8f2f3ebe589f71632c8adaee55c023ec`). Its README says the data is synthetic and the profile/repository association is only medium-confidence; the commit predates the submission window. Treat this as one plausible product approach for a matching healthcare-stockout brief, not as evidence that the features earned rank #4.
- **Use the simplest valid AI approach for the task.** RESILIA's inspected application uses transparent statistical baselines and deterministic simulation, not an LLM or external AI service. This is a single-project observation and does not imply that AI is unnecessary in a future challenge; decide from the current problem, explicit rubric, and user value.
- **Protect real-world boundaries in sensitive prototypes.** RESILIA explicitly labels its clinical/warehouse/purchasing data as synthetic and states that it has no live integrations. That is a documented design boundary, not a production safety/security certification; any future real-data integration requires an independent privacy, security, and domain review.
- **Separate test design from verified performance.** RESILIA's repository includes unit and E2E test definitions for forecast/decision logic, responsive behavior, accessibility, and performance, but the code was not executed in this research. Cite test source and run results separately; never convert an author's test inventory into verified reliability or competition score evidence.
- **Causal conclusion remains unknown.** Parul's official score details and TCU's board/rubric are unavailable; no feature, model, UI element, code volume, or test count can be credited with causing a high rank from these sources.

## 11. Cross-competition evidence and Score Lab loop

Use [`competitive-intelligence.md`](competitive-intelligence.md) for the source-pinned synthesis across Challenge 4, VYOM, Parul, and TCU. The comparison currently covers five project snapshots across four distinct event contexts; it does not provide complete top-ten cohorts or comparable judging outcomes. MEDISIGHT is a deep, unranked TCU-associated candidate and must not be presented as a top-ten comparison.

- **Repeated architecture observation:** SmartStadium, EcoPilot, and RESILIA isolate domain logic from UI and, where used, model calls (`repository-reverse-engineering.md`, `server/src/features/operations/crowd.ts`, `shared/tools.ts`, `src/domain/`). Keep calculations, eligibility, and invariants deterministic and testable; choose backend/persistence from actual constraints, not a presumed winning stack.
- **Repeated AI/reliability observation:** EcoPilot, ProjectMentor, and OrbitMentor pair model output with deterministic fallback paths, but fallback/model-generated values are not automatically calibrated and JSON parsing alone is not schema validation. Enforce runtime schemas, allowed actions, server-side secrets, timeouts, fallback labels, and evidence checks in the application.
- **Demonstration and product observation:** task-specific user flows, visible provenance, result explanation, a reliable deployment URL, and a concise demo path are useful review practices observed across code and event narratives. No causal score or universal rubric weight is established.
- **Future build:** derive the criterion-to-feature-to-verification matrix from the current official brief. Apply historical patterns only when they fit; re-run tests and verify deployed behavior before claiming quality.
- **Score Lab:** `score-lab/` is a local-first assessment aid, not an evaluator. Prefer official weights when sourced; otherwise use clearly labeled internal estimates, require evidence notes, keep all results out of the historical leaderboard database, and avoid rank predictions. For unknown future events, enter the exact published rubric and source in the custom editor; the app records user-entered weights but cannot authenticate their source.
- **Iteration:** save/re-evaluate the user's own project as a local progression record. Before submitting, independently confirm exact event rules, deployment, repository, README, screenshots, and submission form. A rising self-assessment is not evidence that the official score will rise.