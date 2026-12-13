# Practical stack and structure template

This is a convenience baseline, not a score rule. The reviewed projects vary across Next.js, Vite, Express, FastAPI, and static PWA designs; no single framework was shown to separate scores. **[HYPOTHESIS; 14 local projects inventoried; score effect UNKNOWN]**

## Default browser-first starter

- TypeScript with strict compiler options; React/Vite only when the brief needs a stateful UI. **[PRACTICAL DEFAULT; 0 score-driver evidence]**
- Pure typed domain functions under `src/domain/`; provider-specific code under `src/services/`; request validation at `src/server/` boundaries where a backend is needed. **[VERIFIED_PATTERN; at least 5 projects have deterministic domain modules; score effect UNKNOWN]**
- UI components under `src/ui/` or `src/components/`, with sample fixtures under `src/demo/`; keep sample/demo labels visible and never mix mock data with live data silently. **[PRACTICAL DEFAULT; 0 score-driver evidence]**
- Unit tests under `tests/unit/`; request/UI integration tests under `tests/integration/`; one browser smoke test under `tests/e2e/` only if a browser runner is available. **[PRACTICAL DEFAULT; 0 score-driver evidence]**
- Keep `README.md`, `ARCHITECTURE.md`, `SECURITY.md`, `ASSUMPTIONS.md`, and `requirements-to-tests.md` at project root. **[USER_DIRECTED DELIVERABLE]**

## Choose the smallest stack that fits

| Need | Starting point | Boundary |
| --- | --- | --- |
| Static explainer, calculator, or small interactive flow | HTML/CSS/TypeScript or vanilla JS with JSDoc checks | Avoid a server, database, or LLM until the brief requires it. |
| Multi-view interactive product | React + Vite + TypeScript | Keep domain behavior independent of React. |
| Authenticated/server-rendered app | Next.js or an existing supported server stack | Keep keys and authoritative validation server-side. |
| Data API or background calculations | FastAPI or a Node API already supported by the deployment | Keep provider adapters replaceable and deterministic logic testable. |

The table is an implementation starting point, not a claim about evaluator internals. Record why the chosen stack is the simplest complete fit for the brief.