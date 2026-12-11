# Anurag-tech22/carbon-ai

1. **Leaderboard context:** Anurag Thopate, Challenge 5 (event planning), **97.50**. Carbon AI targets PromptWars Challenge 3; that score is not a Challenge 3 result.
2. **Stack and layout:** React 18/Vite/strict TypeScript frontend with Zustand/Tailwind; FastAPI/Python backend, SQLite/SQLAlchemy, separate `frontend/` and `backend/`.
3. **AI:** Gemini Eco-Coach provides sustainability advice; deterministic calculator handles emissions. README claims auth, input validation and fallback through backend, but does not explain response schema or offline AI behavior.
4. **Tests:** README claims pytest and 100% integration-test coverage of core modules; no test count, coverage config, or e2e suite stated. Tests not run.
5. **Automation and types:** TypeScript strict is claimed; no explicit CI workflow, linter or formatter was verified in the reviewed README.
6. **Security:** JWT auth, bcrypt, Pydantic, SlowAPI, CORS and environment secrets are listed. No rate values, security-header detail, or `SECURITY.md` were found in reviewed material.
7. **Accessibility:** README claims semantic `aria-label`s and color-contrast compliance; no axe, skip link, or Lighthouse evidence.
8. **Efficiency:** Zustand, SQLite indexes and React Error Boundaries are claimed; no caching, lazy-load or bundle evidence.
9. **Docs/evidence:** README is organized by vision, architecture, features and deployment, but uses broad “100%” rubric claims without a criterion-to-test mapping or limitations section.
10. **Google services:** Gemini API. Hosting is Vercel; SQLite is local/application storage.
11. **Git history:** 1 commit, 1 remote branch; first and latest commit 2026-06-18.
12. **PromptWars clue/red flags:** README badge says “Google x Hack2Skill — PromptWar Challenge 3.” Rubric percentages are self-reported, and this README’s security/testing claims are not independently validated.