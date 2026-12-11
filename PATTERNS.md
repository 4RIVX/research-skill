# PromptWars Repository Patterns

## Scope and evidence

- **42 repository clones were reviewed and 42 per-repository reports were saved** under [`analysis/`](analysis/). Each report records the leaderboard row/score separately from the repository’s apparent challenge.
- The review was read-only: no dependencies were installed and no build, test, or repository script was run. Test totals, coverage, performance and accessibility numbers below are repository/README claims unless explicitly described as file/config evidence.
- Leaderboard scores are challenge-specific, some names have multiple rows, and several A/B/C links are cross-challenge or provisional. They must not be interpreted as each repository’s score.

## What the strongest documented projects share

These are recurring engineering patterns in the best-documented projects, **not proof that any one pattern caused a leaderboard score**:

- **The highest raw leaderboard values are challenge-specific and include both confirmed and provisional repo links:** Samudyatha’s 98.80 row has the strong but unattributed [AirAlly](analysis/Samcode-16__AirAlly.md) candidate; Bishal’s 98.78 row has the direct [AirWise](analysis/roybishal362__airwise-urban-air-assistant.md) match; Mahesh’s 97.78 row has the C-grade [Carbon-Twin](analysis/maheshmm7__Carbon-Twin.md); Vinay’s 97.78 row has the [SmartStadium](analysis/vinaybhadane__SmartStadium.md) match. Do not treat the candidate repositories as verified submissions or compare raw scores across different challenge rubrics.

- **Deterministic core; AI as a constrained assistant.** Carbon calculations, medical triage, stadium routing and planner arithmetic stay in regular code; models explain, extract or personalize. Examples: [EcoStep](analysis/Programmer-NITIN__EcoStep.md), [AirWise](analysis/roybishal362__airwise-urban-air-assistant.md), [Delta](analysis/vedant7007__delta-carbon-coach.md), [IntentBridge](analysis/Harsha-code-per__IntentBridge.md), and [PakkaPlan](analysis/Amith-Codez__pakkaplan.md).
- **Graceful degradation.** Missing keys, timeouts, quotas or provider failure lead to deterministic or clearly labeled local behavior instead of fabricated success. Examples: [BreatheWise](analysis/sumit0202__breathewise-air-quality-assistant.md), [AirWise](analysis/roybishal362__airwise-urban-air-assistant.md), [Exam Reader](analysis/NITISH-027__exam-reader.md), and [Aura](analysis/Harsha-code-per__Aura.md).
- **An explicit requirement-to-evidence chain.** The most actionable READMEs map a brief/rubric to feature, module and test rather than relying only on feature claims. Examples: [Disha](analysis/Amith-Codez__disha-career-gps.md), [AirWise](analysis/roybishal362__airwise-urban-air-assistant.md), [ScamSentry](analysis/Harsha-code-per__ScamSentry.md), [IntentBridge](analysis/Harsha-code-per__IntentBridge.md), [Delta](analysis/vedant7007__delta-carbon-coach.md), and [PakkaPlan](analysis/Amith-Codez__pakkaplan.md).
- **Boundary-focused verification.** The stronger test plans exercise schemas, edge cases, timeouts/fallbacks, security and accessibility, with browser checks where UI behavior matters. Examples include AirWise’s README-described unit/browser suites, IntentBridge’s safety-invariant table, and Exam Reader’s mocked provider/HTTP tests and optional browser suites. None was executed in this review.
- **Privacy and safety controls are visible in the architecture.** Useful controls include server-only keys, bounded inputs, same-origin/rate limits, user review before saving, evidence-grounded outputs and explicit disclaimers. Examples: [Exam Reader](analysis/NITISH-027__exam-reader.md), [PakkaPlan](analysis/Amith-Codez__pakkaplan.md), [Bishal’s AirWise](analysis/roybishal362__airwise-urban-air-assistant.md), and [IntentBridge](analysis/Harsha-code-per__IntentBridge.md).
- **Limitations and assumptions are documented.** Examples: AirWise distinguishes observations from forecasts; IntentBridge describes first-aid scope and fallback behavior; [stadium-core](analysis/Anurag-tech22__stadium-core.md) discloses assumed feeds; [BreatheWay](analysis/pilla-tharun-kumar__promptwars6.md) labels sensor-dependent indoor-air estimates as theoretical.

## What lower-ranked rows or less-complete repos lack—and what cannot be concluded

- **A general quality-versus-score conclusion is not supported.** Scores are from different challenge leaderboards, and many repositories are B/C cross-challenge leads. For example, [Sumit’s BreatheWise](analysis/sumit0202__breathewise-air-quality-assistant.md) is a Challenge 6 candidate while Sumit’s listed score is from Challenge 2; [Amith’s PakkaPlan](analysis/Amith-Codez__pakkaplan.md) targets Syntax Squad while his supplied score is from 7Blocks. The same issue affects several other rows.
- **Lower ranks sometimes have no verifiable repository for their actual brief.** The lower-ranked 7Blocks/Syntax Squad names do not gain a matching repo merely because the same person owns another PromptWars project; [Harshavardhan’s Aura](analysis/Harsha-code-per__Aura.md) is Challenge 3, not his Challenge 9/10 row, and [Exam Reader](analysis/NITISH-027__exam-reader.md) is Techverse accessibility, not Syntax Squad event management.
- **Some smaller/demo projects lack evidence that a quality claim is reproducible.** [ArenaPulse](analysis/YohimaShetty__trial_promptwars4.md) has no test harness or backend and simulates live actions; [Aura](analysis/Harsha-code-per__Aura.md) names one test file without a count/coverage report; [E-Votegyan](analysis/chourasiavinit9-dev__E-votegyan.md) uses a user-pasted Gemini key and browser-console tests. These are concrete gaps in those repos, not a basis for ranking unrelated scores.
- **Copied documentation and shared files are not independent evidence.** The four Challenge 5 planner clones share an identical 184-line budget module; EventHarbor’s README also carries Akshay’s live/CI links. The clones’ histories do not establish who originated the shared content, so copied claims should not be counted as four independent validations. See [Aayojan](analysis/akshayparihardev__Promptwars-Challenge-5.md), [Pranalika](analysis/pilla-tharun-kumar__Pranalika-challenge-5.md), [UtsavIQ](analysis/benayaram__Prompt-Wars---5.md), and [EventHarbor](analysis/YohimaShetty__EventHarbor-AI.md).
- **A prompt/topic match is not event attribution.** Carbon Twin, AirAlly (Sam), Wayfare, stadium-core and several other candidates closely fit a brief but do not independently establish a PromptWars submission. Keep identity/event confidence separate from technical quality; see their individual reports.

## Reusable project skeleton

Use the structure and practices as design inspiration only; do not copy repository code.

```text
project/
├── src/
│   ├── app/                 # screens and route composition
│   ├── components/          # accessible UI components
│   ├── domain/              # deterministic, pure problem logic
│   ├── shared/schemas/      # request/response and model-output schemas
│   ├── services/            # data sources and application services
│   ├── providers/llm/       # prompt, adapter, timeout, validation, fallback
│   └── server/              # API boundaries, auth, limits and secret handling
├── tests/
│   ├── unit/                # domain rules and edge cases
│   ├── integration/         # API, provider mocks, persistence boundaries
│   ├── accessibility/       # axe/keyboard/contrast checks
│   └── e2e/                 # critical user journeys, if applicable
├── docs/
│   ├── PROBLEM_ALIGNMENT.md # brief → feature → source → test
│   ├── SECURITY.md          # threat model and reporting path
│   ├── ASSUMPTIONS.md       # data, demo behavior and limitations
│   └── DECISIONS.md         # important trade-offs
├── .github/workflows/       # typecheck, lint, unit/integration, build
├── README.md
└── package.json or pyproject.toml
```

### Recommended workflow, derived from the reviewed examples

1. Copy the official problem statement into a requirements table; mark each item as user-visible, data, safety or operational.
2. Record assumptions, sources, sensitive inputs and prohibited model behavior before implementation.
3. Implement and test deterministic domain rules first; use an LLM only where language understanding/generation adds value.
4. Put the model behind a server-side provider adapter. Validate input and structured output, bound time/size, ground claims, add timeouts and a clearly labeled fallback.
5. Add focused unit tests for normal and adversarial boundaries, API integration tests with mocked providers, then browser/accessibility tests for critical flows.
6. Add same-origin/auth policy, rate limiting, payload caps, security headers, server-only secrets, safe rendering and privacy-conscious logs.
7. Map each requirement to implementation and tests. State which data is live, simulated, stale, estimated or user-provided.
8. Configure CI to run typecheck, lint/format, tests and build. Treat badges and README metrics as claims until CI artifacts verify them.
9. Write deployment instructions, limitations, data provenance and a short demo checklist; review owner/event attribution separately from technical fit.

## Checklist for the next challenge

- [ ] Confirm the official brief, leaderboard challenge title and score row; never transfer a score to a different project/challenge.
- [ ] Convert the brief into acceptance criteria and an implementation/test traceability table.
- [ ] Identify source datasets, freshness, licensing, assumptions and whether any displayed values are simulated.
- [ ] Keep critical calculations/decisions deterministic and explainable; constrain LLM use to the appropriate role.
- [ ] Validate requests and model output with schemas; test malformed output, timeouts, quota exhaustion and no-key mode.
- [ ] Keep API credentials server-side; add payload bounds, rate limits, origin/auth checks, secure headers and safe output rendering.
- [ ] Test core logic, API contracts, failure paths and UI journeys; add axe/keyboard/contrast checks where relevant.
- [ ] Check mobile layout, reduced motion, screen-reader labels, keyboard navigation and text equivalents for charts/status.
- [ ] Measure bundle/network behavior before claiming caching, lazy loading, coverage or performance numbers.
- [ ] Set up CI for typecheck, lint/format, tests and build; report actual results, not just badges.
- [ ] Document deployment, privacy, safety limits, test commands, data sources and limitations.
- [ ] Record the exact PromptWars event/challenge clue and repo-owner evidence; label ambiguous matches as candidates, never confirmed.
- [ ] Compare the final README to the source and verify no copied template claims, placeholder links, stale local paths or duplicated files remain.