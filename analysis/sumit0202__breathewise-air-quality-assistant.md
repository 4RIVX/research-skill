# sumit0202/breathewise-air-quality-assistant

1. **Leaderboard context:** Sumit Ahuja, Challenge 2 (election assistant), **97.52**. The C-grade identity link is uncertain; this repo targets Challenge 6, so the score does not describe it.
2. **Stack and layout:** Dependency-free Node HTTP service with vanilla TypeScript browser modules; `src/client/main.ts` wires the UI, `src/server/app.ts` routes API requests, `scripts/build.ts` bundles the client.
3. **AI:** Gemini is optional and user-opt-in; server prompt is grounded in the plan/live data, with user text fenced. A deterministic local assistant is the fallback; optional location, family and schedule inputs are not required.
4. **Tests:** Pure rule functions are unit tested; README includes no total count/coverage percentage. No e2e or coverage config is claimed; tests were not run.
5. **Automation and types:** TypeScript is stripped using Node’s built-in module support; README says its build script checks client/server import separation. No strictness, CI, lint or formatter evidence was confirmed in the reviewed README.
6. **Security:** Server validation, rate limiting, ten-minute cache and hidden Maps key are described. AI requires opt-in and fences untrusted text. No `SECURITY.md` or security-header detail was found in the reviewed README.
7. **Accessibility:** Client flow includes live-region announcements; plan marks use text labels in addition to color. No axe/e2e evidence stated.
8. **Efficiency:** Small dependency-free client; per-service provider fallbacks, TTL cache, and optional APIs. No bundle-size or lazy-loading measurement stated.
9. **Docs/evidence:** README is unusually explicit about recommendation rules, source provenance and limitations; it maps modules but not rubric criteria to tests. It notes forecasts are estimates, not direct observations.
10. **Google services:** Gemini, Air Quality, Geocoding, Weather, Pollen, Maps Static, Maps URLs and Calendar links; Open-Meteo is a fallback.
11. **Git history:** 9 commits, 1 remote branch; first commit 2026-11-28, latest 2026-11-29 (commit dates proxy GitHub creation/push fields).
12. **PromptWars clue/red flags:** README quote: “PromptWars Virtual, Challenge 6.” C-grade issue: GitHub account has no display name and the post-to-repo link was not verified; no copied-content concern noted.