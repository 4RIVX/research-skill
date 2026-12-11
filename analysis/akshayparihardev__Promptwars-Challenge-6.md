# akshayparihardev/Promptwars-Challenge-6 (Vaayu)

1. **Leaderboard context:** Akshay Parihar, Challenge 5 (event planning), **97.50**. Vaayu targets Challenge 6; the available score belongs only to his Challenge 5 leaderboard row.
2. **Stack and layout:** Next.js 16/React 19/TypeScript, Tailwind, Zod, Leaflet; app, components, libraries, server routes and Playwright tests are separated. `npm test` invokes Playwright.
3. **AI:** Gemini extracts editable routine constraints and explains a planner built from deterministic TypeScript computations. Structured JSON is validated; server-only key, model fallback and retry are documented. User reviews extracted fields before applying.
4. **Tests:** README says checks cover AQI/exposure math, validation, Gemini fallback, responsive UI, keyboard and stale data. `SUBMISSION_REVIEW.md` claims 32 Playwright tests passed by the author; this review did not run them. No coverage percentage/config is stated.
5. **Automation and types:** npm lint/typecheck/build/test scripts; TypeScript `strict: true`; ESLint 9. Review doc claims CI checks high-severity dependency advisories. No formatter or `SECURITY.md` evidence in reviewed docs.
6. **Security:** Bounded structured responses, validation, rate limits and server-only credentials are described in the review. CSP response tests and lexical filtering of generated Hindi assurances are noted; the review cautions lexical filtering cannot guarantee grounding.
7. **Accessibility:** Playwright + axe checks are claimed for key sections/dialogs and keyboard access. Review reports zero WCAG A/AA violations in specified fixtures/viewports; not independently reproduced.
8. **Efficiency:** Review compares gzip HTML+CSS at 7,518 bytes, explicitly excluding JS, images, fonts, latency and rendering. Stale-response handling and request deduplication are documented; no complete bundle measurement.
9. **Docs/evidence:** Short README documents methods and data sources; `SUBMISSION_REVIEW.md` includes criterion comparison, test caveats, viewport evidence and limitations. It notes tests use controlled fixtures.
10. **Google services:** Gemini API. OpenAQ/Open-Meteo, OSRM and OpenStreetMap provide other data/services.
11. **Git history:** 11 commits, 1 remote branch; first and latest commit 2026-11-30.
12. **PromptWars clue/red flags:** README quote: “Built for PromptWars Virtual Challenge 6 — Urban Air Quality Assistant.” `SUBMISSION_REVIEW.md` contains comparative analysis of other air-quality repos; no copied code was established from the reviewed evidence.