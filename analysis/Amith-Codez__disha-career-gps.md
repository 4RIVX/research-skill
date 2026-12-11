# Amith-Codez/disha-career-gps

1. **Leaderboard context:** Amith Bhambhu, Challenge 9 (7Blocks shared leaderboard), **97.46**. Disha is PromptWars × InTheLoop career guidance; the score is not for this repo.
2. **Stack and layout:** Python 3.12/FastAPI/Pydantic backend, vanilla ES modules/static frontend, deterministic `app/engine`, route data in `app/data/routes.json`; Cloud Run or Vercel deployment.
3. **AI:** Gemini only personalizes prose/weekly tasks; deterministic career scores, timelines and reroutes stay in Python. Strict schemas, 8-second timeout, TTL/LRU cache, template/offline fallback and prompt-isolated student notes are described.
4. **Tests:** README claims pytest with ≥95% branch coverage and names unit/API/security/deployment/frontend tests, but no total case count. No e2e browser suite mentioned; tests not run.
5. **Automation and types:** GitHub Actions CI; mypy strict, Ruff lint/format. Python strict type hints; frontend vanilla JS with no TS strictness claim.
6. **Security:** CSP/security headers, 30 requests/minute per-IP in-memory limiter, 32 KB body cap, Pydantic `extra=forbid`, sanitization, prompt-injection isolation and non-root container; `SECURITY.md` exists.
7. **Accessibility:** README claims WCAG 2.2 AA, skip link, focus transfer, 4.5:1 contrast, live region, reduced motion and responsive 320px layout; tests listed for frontend markup. No axe/e2e browser automation stated.
8. **Efficiency:** Zero-API deterministic path, cache, async endpoints, gzip, static caching and frontend under 50 KB (README claim).
9. **Docs/evidence:** Exceptionally detailed evaluation scorecard and requirement-to-file/test traceability table, plus assumptions and limitations. Six curated pathways are disclosed; changing exam/fee facts require official verification.
10. **Google services:** Gemini API and Cloud Run; app can run offline without credentials.
11. **Git history:** 6 commits, 1 remote branch; first commit 2026-12-03, latest 2026-12-04 (commit dates proxy GitHub creation/push fields).
12. **PromptWars clue/red flags:** README quote: “PromptWars × InTheLoop, ‘AI-Powered Career OS’.” The explicit limitation is curated Telangana scope and per-process in-memory rate limiting; no code-copy issue noted.