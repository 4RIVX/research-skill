# Exodus2004/aeroshield-smog-assistant (AeroShield AI)

1. **Leaderboard context:** Kiran Reddy, Challenge 5 (event planning), **97.50**. AeroShield is a different Challenge 6 project; the score applies only to Challenge 5.
2. **Stack and layout:** Python 3.11/FastAPI/Pydantic backend, Vercel Node serverless handlers and browser `resilientEngine.js`; repo splits backend and frontend.
3. **AI:** Gemini provides a clean-air consultant; deterministic offline engine handles forecasts/impact and takes over under network failure. README does not detail LLM output schema or prompt-injection validation.
4. **Tests:** README claims **20/20 pytest tests**. No coverage percentage/config, frontend test count or e2e suite stated; tests not run.
5. **Automation and types:** GitHub Actions CI badge; `mypy --strict`, Ruff lint/format and Python 3.11 are claimed. No TypeScript strictness for the browser code.
6. **Security:** Strict Pydantic schemas, OWASP headers/security middleware and sanitized inputs are claimed; README provides no rate-limit values or `SECURITY.md` detail.
7. **Accessibility:** README badge claims WCAG 2.1 AAA; no axe, skip link or Lighthouse evidence detailed.
8. **Efficiency:** Three-tier backend/serverless/browser fallback and under-5ms local engine are claimed; no bundle/caching evidence.
9. **Docs/evidence:** Short capability overview includes impact metrics, routines, DIY purifier and community actions. It gives little test-to-requirement traceability or limitations.
10. **Google services:** Gemini API. Google Cloud hosting not specified; FastAPI/Vercel are named.
11. **Git history:** 5 commits, 1 remote branch; first and latest commit 2026-11-19.
12. **PromptWars clue/red flags:** README is not explicit; earlier repository dossier evidence in `results.md` says “identifies Kiran and PromptWars Virtual Challenge 6.” 20/20, AAA and security badges are unverified claims; keep attribution to the dossier, not README.