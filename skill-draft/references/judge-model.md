# Evidence-based judge model (self-review only)

This is a checklist model, not a score predictor. **VERIFIED for one user-supplied Exclusive Edition report only:** six parameters, 21 analyzer criteria, the weights below, and a 69.75 weighted result. The Exclusive Edition remains out of repo comparisons; this report is included only because the user explicitly supplied it to study evaluator feedback. The separate 14-row score fit makes similar weights a plausible planning reference (**FIT**), but ordinary-event use of these exact weights, criteria, criterion map, or caps is **UNKNOWN**.

## Parameter weights and arithmetic

| Parameter | Report score | Weight | Contribution |
|---|---:|---:|---:|
| Problem Statement Alignment | 20 | 30% | 6.00 |
| Code Quality | 85 | 20% | 17.00 |
| Security | 95 | 15% | 14.25 |
| Efficiency | 90 | 15% | 13.50 |
| Testing | 95 | 10% | 9.50 |
| Accessibility | 95 | 10% | 9.50 |
| **Total** |  | **100%** | **69.75 / 100** |

The report states that the judge scored parameters without seeing the weights; its synthesizer applied weights afterward. Calculation is `sum(parameter_score × weight)`, reproducing 69.75. The approximate fit from 14 verified score rows (Alignment .32, Code Quality .24, Security .17, Efficiency .11, Testing .08, Accessibility .08; fit error .06, held-out error .24) is **FIT**, not a substitute for official weights.

## Criteria, grouping, and actions

Criterion-to-parameter grouping is **INFERRED** from the criterion names and the report narratives; the report does not publish a per-criterion roll-up formula. All first 18 entries below are general engineering criteria in that report. The final three are **problem-specific for its legal brief** and must be replaced with requirements derived from a future brief.

| # | Criterion | Parameter (best-fit) | Report score / 10 | Evidence-based action for a 10 (action is INFERRED unless stated) |
|---:|---|---|---:|---|
| 1 | Project Structure | Code Quality | 9 | Keep frontend/backend and feature boundaries clear, and prove the user flow reaches the backend; the report explicitly says integration is needed for 10. |
| 2 | Architecture Design | Code Quality | 8 | Connect the UI to the API and maintain clear route, domain, and service layers; avoid fragmented components. |
| 3 | Code Modularity | Code Quality | 9 | Keep cohesive modules, shared utilities, centralized config, and reusable services without duplicated domain behavior. |
| 4 | Code Readability | Code Quality | 9 | Use descriptive types/names, logical control flow, and consistent formatting across the repository. |
| 5 | Code Documentation | Code Quality | 9 | Document public/complex logic and provide setup, architecture diagram, and brief-to-code explanation in README. |
| 6 | Coding Standards | Code Quality | 9 | Apply strict TypeScript consistently and enforce formatting/lint rules in every package. |
| 7 | Technical Complexity | Code Quality | 8 | Make any substantial technical capability serve the core flow; expose and test it rather than leaving sophisticated code orphaned. Complexity itself is not a goal. |
| 8 | Implementation Completeness | Code Quality | 6 | Complete the user-to-UI-to-API-to-provider path; verify every primary feature has a reachable implementation and honest failure state. |
| 9 | Functional Logic | Code Quality | 8 | Implement meaningful domain logic, minimize simplistic heuristics for semantic tasks, and cover the logic with tests. |
| 10 | Error Handling | Code Quality | 9 | Validate requests, centralize safe errors, bound provider calls, and demonstrate useful timeout/rate-limit/fallback behavior. |
| 11 | Configuration Management | Code Quality | 9 | Validate server environment at startup, fail fast in production, provide a secret-free example file, and never ship keys client-side. |
| 12 | Dependencies Integration | Code Quality | 9 | Declare only needed dependencies and verify each configured external integration is actually called by the product flow. |
| 13 | Maintainability Scalability | Code Quality | 8 | Keep one source of truth for analysis; use caching/data stores only when the actual requirements and measurements justify them. |
| 14 | Testing QA | Testing | 9 | Add meaningful unit, API/integration, edge/failure, and accessibility tests; run them in CI with evidence, not README-only counts. |
| 15 | Problem Alignment | Problem Statement Alignment | 6 | Trace each brief requirement to a visible user outcome, implementation, demo input, and acceptance test; prioritize the actual core need. |
| 16 | Security Privacy | Security | 9 | Use server-side secrets, relevant PII minimization, safe persistence/query patterns, security headers, request limits, and explicit validation. |
| 17 | Implementation Authenticity | Problem Statement Alignment | 2 | When the brief requires GenAI, make the primary user journey call a real model through the server; label deterministic fallback and never pass it off as AI. This report explicitly applied a 2/10 cap to the reviewed string-matching/canned primary flow. |
| 18 | Accessibility | Accessibility | 9 | Use semantic landmarks, accessible names, keyboard support, visible focus, contrast, and automated/manual accessibility checks; speech features are optional and only useful if the brief/user needs them. |
| 19 | Legal Information Understanding | Problem Statement Alignment | 8 | **Legal-only example:** structure and ground relevant legal information against traceable sources; for another brief, derive the equivalent domain-understanding criterion from that brief. |
| 20 | Legal Assistance Logic | Problem Statement Alignment | 8 | **Legal-only example:** turn analysis into actionable, user-facing assistance and useful outputs; replace with the domain's actual outcome requirement. |
| 21 | GenAI Implementation | Problem Statement Alignment | 6 | **Legal-only example:** make the model materially perform the required primary analysis, parse/bound output, and exercise failure handling; derive a new problem-specific criterion for other briefs. |

The report's three domain-specific legal criteria are not universal PromptWars criteria. A regular challenge may derive different criteria from its brief. Their grouping in the table is a best-fit interpretation, not a disclosed mapping.

## Other judge-recorded evidence

These are **CLAIMED by the supplied report** about the reviewed implementation; the skill did not independently inspect that Exclusive Edition repository, and they are not proven score causes.

- Praised security patterns: client-side PII redaction, parameterized SQL, Helmet/security headers, rate limiting, and Zod-validated environment configuration.
- Praised resilience/efficiency patterns: Redis caching, pgvector retrieval, and an LLM cascade for rate limits/model failures. The report still criticized duplicated frontend heuristics and backend analysis.
- Praised quality evidence: strict TypeScript, modular structure, JSDoc/README architecture, unit/integration/accessibility tests.
- Praised accessibility evidence: semantic landmarks, skip links, labels, ARIA tabs, keyboard handling, high-contrast variables, and Web Speech support.
- Central failure: the frontend bypassed the implemented backend for the primary contract-analysis path and showed keyword-derived results as AI. Secondary GenAI features did not cure that primary-flow authenticity gap.

## Caps and 9/10 versus 10/10

- **VERIFIED in this report:** a required-AI task whose primary user-facing AI is only string matching/canned output received at most 2/10 for Implementation Authenticity, even though a backend AI pipeline existed but the UI bypassed it.
- **VERIFIED per the supplied report findings:** a 9 is described as “exemplary”; a 10 requires flawless work, making about 90 a practical target rather than a proven hard cap. The raw report contains no 10/10 example, and this behavior is not established as universal.
- **Operational consequence:** treat missing end-to-end wiring as a release blocker. A real model call must be visible in the primary flow; offline/demo fallback must be labeled as fallback and cannot impersonate a model response.
- **No unsupported cap claims:** do not assume the same authenticity cap, exact 21 criteria, or thresholds apply to future events unless their report/rules show it.

## Use on a new challenge

1. Freeze the exact brief and event rules. Derive 2–4 challenge-specific criteria from explicit user outcomes; label them as derived, not official.
2. Score each checklist item only with file/test/live evidence. Use `references/judge-prompt.md` for a file-cited self-review.
3. If an actual evaluation report exists, follow `references/report-driven-iteration.md`; prioritize weighted gaps only if that event's weights are confirmed.
4. If weights or a report are absent, produce a qualitative gap list and mark weight, evaluator behavior, and score prediction **UNKNOWN**.

For related tools, see `references/judge-pack.md`, `scripts/parse_judge_report.py`, and `scripts/proxy_judge.py`.