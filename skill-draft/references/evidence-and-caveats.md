# Evidence set and limitations

## Reviewed repos

Source inspection was performed on the checked-out project files named below. This verifies that code/configuration is present; it does **not** verify deployment behavior, test results, README metrics, or evaluator use.

| Repo | Score / link boundary | Inspected evidence paths |
| --- | --- | --- |
| SmartStadium | Challenge 4 97.78, leaderboard/repo link A | `README.md`, `client/src/features/home/HomePage.tsx`, `client/vite.config.ts`, `server/src/features/assistant/prompts.ts`, `server/src/middleware/error-handler.ts`, `server/src/index.ts`, `server/src/features/stadium/routes.ts` |
| Carbon-Twin | Challenge 3 leaderboard score 97.78; first-name participant link C | `README.md`, `src/app/HomeClient.tsx`, `src/lib/carbon-engine.ts`, `src/lib/validators.ts`, `src/app/api/carbon-coach/route.ts`, `src/lib/gemini.ts`, `next.config.ts`, `tests/unit/carbon-engine.test.ts` |
| AirWise | Challenge 6 raw total 98.78 includes manual evaluation; comparison value ~97.78 is user-directed, link A | `README.md`, `public/index.html`, `src/services/assistant/prompt.ts`, `src/domain/`, `src/http/`, `tests/`, `.github/workflows/ci.yml` |
| AirAlly | Challenge 6 raw total 98.80 includes manual evaluation; comparison value ~97.78 is user-directed, link C | `README.md`, `app/page.tsx`, `app/api/plan/route.ts`, `lib/profile.ts`, `lib/prompt.ts`, `lib/rate-limit.ts`, `lib/llm.ts`, `tests/routes.test.ts`, `tests/accessibility.test.ts` |
| Vayu | Challenge 6 97.27 public scorecard claim, link C | `README.md`, `src/App.tsx`, `src/pages/Dashboard.tsx`, `src/components/AppShell.tsx`, `src/index.css`, `api/plan.ts`, `api/_lib/requestBody.ts`, `api/_lib/rateLimit.ts`, `api/_lib/gemini.ts`, `api/_lib/aiOutput.ts`, `api/plan.test.ts` |
| Delta Carbon Coach | Challenge 3 leaderboard score 97.44, link A | `README.md`, `src/app/page.tsx`, `src/components/AppShell.tsx`, `src/lib/ai/client.ts`, `src/lib/config/env.ts`, `src/app/api/ai/parse/route.ts`, `tests/api/activities.test.ts`, `e2e/delta.spec.ts`, `next.config.ts` |
| EcoStep | Challenge 3 leaderboard score 97.50, link A | `README.md`, `frontend/src/App.tsx`, `frontend/src/components/CalculatorForm.tsx`, `frontend/package.json`, `.github/workflows/ci.yml`, `backend/app/models.py`, `backend/app/carbon/calculator.py`, `backend/app/routes/calculate.py`, `backend/app/insights/gemini.py`, `backend/tests/test_calculator.py` |
| Wayfare | Challenge 4 leaderboard score 97.67; participant-name link C | `README.md`, `src/app/layout.tsx`, `src/middleware.ts`, `src/server/security.ts`, `src/server/handlers.ts`, `src/server/respond.ts`, `src/core/validation.ts`, `src/server/rateLimit.ts`, `src/ai/client.ts`, `src/ai/narrator.ts`, `src/ai/fallback.ts`, `e2e/smoke.spec.ts`, `.github/workflows/ci.yml` |

## Interpretation rules

- `OBSERVED` means a pattern was directly visible in a checked-out source/config file; this is not a runtime test.
- `CLAIMED` means a README, badge, post, or scorecard asserts the fact. Do not report its test totals, accessibility score, Lighthouse score, or bundle size as measured here.
- `STANDARD` means general security/accessibility guidance, not a pattern proven in these repos or a PromptWars scoring rule.
- Carbon-Twin’s leaderboard identity is first-name-only; AirAlly and Wayfare have C-grade event/person association. Do not treat those scores as repository scorecards.
- AirWise/AirAlly Challenge 6 totals include manual assessment; the ~97.78 comparison value follows the user’s instruction, not a separately captured AI-only score.
- Four Challenge 5 projects shared identical budget code and README material, so they are not independent examples. They are excluded from the eight-repo recipe counts.
- No inspected evidence establishes which code a judge reads, parameter weights, score thresholds, or score causality. No scoring estimator is part of this skill.