# Programmer-NITIN/EcoStep

1. **Leaderboard context:** Nitin Patidar, Challenge 3 (carbon footprint), **97.50**. The score is from the leaderboard row, not a repository score; his separate Challenge 1 row was 97.11.
2. **Stack and layout:** FastAPI/Python backend (`backend/app`, entry documented as `uvicorn app.main:app`), React/Vite/TypeScript frontend (`frontend`), Docker single-container deployment. README describes carbon math, API, persistence and UI as separate layers.
3. **AI:** Vertex AI Gemini 2.5 Flash supplies structured coaching; strict response schema and temperature 0.4. Deterministic recommendations take over when Gemini is disabled or fails; README says backend can run offline.
4. **Tests:** README claims `pytest` backend with a 100% gate and Vitest frontend with ≥90% statements/≥85% branches, including axe assertions. No case count is stated; tests were not run.
5. **Automation and types:** README lists GitHub Actions CI, Ruff, mypy, ESLint, Prettier, and strict Python/TypeScript checks. Config files are present in the repository; no test/build commands were executed.
6. **Security:** Pydantic validation, `slowapi` rate limiting, environment/ADC credentials, and no committed service account are documented. Security headers and `SECURITY.md` were not identified in the README evidence reviewed.
7. **Accessibility:** README claims keyboard operation, labelled controls, live/status regions and AA contrast; automated axe tests are claimed, not independently run.
8. **Efficiency:** Cloud Run single-container design; asynchronous background persistence, `lru_cache`, and frontend lazy loading are claimed.
9. **Docs/evidence:** Long README maps features to APIs, architecture, tests and deployment; cites emission factors. Limitation: rubric/coverage statements are repository claims, not reproduced here.
10. **Google services:** Gemini via Vertex AI, Firestore, Cloud Run, Cloud Build, Artifact Registry; ADC is used in production.
11. **Git history:** 2 commits, 1 remote branch; first commit 2026-06-21, latest commit 2026-06-21 (latest reachable commit used as the last-push proxy).
12. **PromptWars clue/red flags:** README quote: “Virtual PromptWars — Challenge 3.” No copying concern identified from the reviewed README; this is one of several different Challenge 3 implementations.