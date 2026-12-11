# akshayparihardev/Promptwars-Challenge-3

1. **Leaderboard context:** Akshay Parihar, Challenge 5 (event planning), **97.50**. This repo targets Challenge 3; the listed score belongs only to his Challenge 5 leaderboard row.
2. **Stack and layout:** FastAPI/Python backend (`backend/app`, `app.main:app`), React 18/Vite/TypeScript frontend, Docker multi-stage container. Pure carbon engine, API and React app are separated into `backend/` and `frontend/`.
3. **AI:** Gemini 2.5 Flash is presentation-only; it receives precomputed carbon numbers and must not calculate them. Rule-based coaching is the fallback; location context is cached.
4. **Tests:** README lists `pytest` backend and Vitest frontend, plus axe-core accessibility checks. No test count/coverage percentage provided; tests not run.
5. **Automation and types:** GitHub Actions CI; README claims `mypy --strict`, `tsc`, Ruff and ESLint. Prettier is configured; exact TypeScript compiler flags not independently verified.
6. **Security:** Pydantic v2 numeric bounds, `slowapi` rate limiting, environment-only Gemini key, randomized local device identifier. No `SECURITY.md` was identified in the reviewed docs.
7. **Accessibility:** README claims axe-core, semantic HTML, skip links, ARIA announcements, reduced motion and keyboard navigation. No measured Lighthouse report.
8. **Efficiency:** Async background persistence, `lru_cache`, lazy-loaded React components and a unified container are documented; no bundle-size number.
9. **Docs/evidence:** README is organized by architecture, verification, security and rubric mapping; emission factors are cited. It maps rubric themes to implementation but not individual assertions to named test cases.
10. **Google services:** Gemini, Firestore and Cloud Run/Build-related deployment; hosting is Render.
11. **Git history:** 51 commits, 1 remote branch; first and latest commit 2026-06-21.
12. **PromptWars clue/red flags:** README quote: “Virtual PromptWars — Challenge 3 Submission.” No direct copying concern identified for this repo; implementation claims remain unverified because no scripts were run.