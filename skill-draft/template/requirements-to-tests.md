# Requirements-to-evidence table

| Requirement | Implementation | Test / gate | Evidence status |
| --- | --- | --- | --- |
| Accept one bounded question and reject unknown keys | `src/schemas.ts`, `src/app.ts` | `src/schemas.test.ts`, `src/api.test.ts` | Source implemented; tests must be run for each commit |
| Keep the core usable without a key or provider | `src/assistant.ts` | `src/assistant.test.ts`, `src/api.test.ts`, `e2e/a11y.spec.ts` | Deterministic demo path implemented |
| Keep provider secrets server-only and validate model output | `src/assistant.ts`, `src/schemas.ts`, `.env.example` | `src/assistant.test.ts` | Source implemented; no live provider call made |
| Bound API payload, rate, errors, and browser policy | `src/app.ts`, `src/rate-limit.ts` | `src/api.test.ts` | Source implemented; run API tests and inspect headers |
| Render model text safely and support keyboard use | `src/main.ts`, `index.html`, `src/style.css` | `src/main.test.ts`, `e2e/a11y.spec.ts` | Source implemented; axe is not full conformance proof |
| Implement the selected challenge brief | Not defined until a brief is frozen | Add requirement-specific domain, API, and E2E tests | `UNKNOWN` / not part of this generic starter |