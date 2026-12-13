# Recipe — Testing

Use tests to make each brief requirement reproducible. README badges and reported test counts are not results until the commands are run on the submitted commit.

## What the repos do

- **Carbon-Twin:** `tests/unit/carbon-engine.test.ts` covers deterministic calculations and iterates through all represented quiz combinations.
- **EcoStep:** `backend/tests/test_calculator.py` checks annualization, household splitting, totals, units, and finite outputs; `.github/workflows/ci.yml` runs ruff, mypy, pytest, frontend checks, coverage, and build.
- **Delta:** `tests/api/activities.test.ts` covers valid creation, invalid factor/amount, auth, malformed JSON, and query bounds; `e2e/delta.spec.ts` covers a demo flow and axe scan.
- **AirWise/AirAlly:** README/paths organize domain, API/route, and accessibility tests; AirAlly `tests/routes.test.ts` covers invalid input, success, AI failure, and rate limiting; `tests/accessibility.test.ts` checks semantic markup and focus/reduced-motion CSS.
- **Vayu:** `api/plan.test.ts` exercises method/input/body limits, no-key fallback, output parsing, and provider paths; `api/_lib/gemini.test.ts` covers transient/nontransient errors and timeout/retry behavior.
- **Wayfare:** `e2e/smoke.spec.ts` covers its demo route and automated axe; `.github/workflows/ci.yml` separates quality and browser jobs.
- **SmartStadium:** README describes server/client test suites and coverage config; those numeric claims are `CLAIMED` until run. Code paths include route/service tests.

## MUST test matrix

| Layer | Required cases |
| --- | --- |
| Pure domain | normal values; zero/empty; minimum/maximum; rounding/units; each branch; invariant/property cases; invalid domain state |
| Validation | valid request; missing/blank field; unknown key; wrong type/enum; boundary and just-outside boundary; malformed JSON; oversized body; wrong media type |
| API | expected success code/body; 400/413/415/429 and generic 500; no secret/error leakage; cache headers; rate-limit reset/retry behavior |
| Provider/AI | key absent; valid structured response; empty/malformed/schema-invalid output; timeout; quota/transient failure; nontransient failure; deterministic fallback; prompt injection in user data; output length and escaping |
| UI/E2E | primary requirement journey; demo/no-key flow; empty/error/loading state; keyboard interaction; responsive/route entry; axe scan of the primary rendered screen |

Mock provider interfaces and clocks instead of calling live services. Keep assertions about behavior and response status, not private implementation details. Use fixed seeds for randomness and record the exact tested commit.

## CI and coverage recipe

CI should use a lockfile install (`npm ci`), then lint, typecheck, unit/API tests with a declared coverage floor, production build, dependency audit, and a separate Playwright/axe step with a pinned browser. Preserve command output/artifacts. Start with an achievable meaningful floor (template: 80% statements/branches/functions/lines); exclude only non-executable entry glue with a written reason. Add integration/E2E coverage in proportion to the risk of the flow; do not inflate counts with duplicate assertions.

## Original test template

```ts
it("rejects an out-of-range value without calling the provider", async () => {
  const provider = { answer: vi.fn() };
  const response = await request(createApp({ provider }))
    .post("/api/answer")
    .send({ question: "x".repeat(501) });

  expect(response.status).toBe(400);
  expect(provider.answer).not.toHaveBeenCalled();
  expect(response.body).not.toHaveProperty("stack");
});
```

`OBSERVED`: dedicated deterministic-domain suites are visible in at least six projects. Coverage thresholds/test counts and CI results from public docs are `CLAIMED` unless reproduced; they do not prove a score cause.