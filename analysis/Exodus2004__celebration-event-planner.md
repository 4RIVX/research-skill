# Exodus2004/celebration-event-planner

1. **Leaderboard context:** Kiran Reddy, Challenge 5 (event planning), **97.50**; the dossier identifies Kiran as the repository author.
2. **Stack and layout:** Python 3.11/FastAPI/Pydantic backend plus Preact/Vite frontend and Vercel API handlers; deterministic client engine provides offline planning. Backend entry is `app.main:app`.
3. **AI:** Gemini generates ideas/chat; deterministic client-side engine handles budgets/timelines and fallback if services fail. README does not detail strict AI-output validation.
4. **Tests:** README claims **19/19 pytest tests** covering health, headers, schema, budget/timeline and chat fallbacks. No coverage config, frontend unit count or e2e suite stated; tests not run.
5. **Automation and types:** GitHub Actions CI badge, `mypy --strict`, Ruff lint/format; README has no workflow details or TypeScript strictness for the Preact client.
6. **Security:** Pydantic validation, security headers, rate-limit telemetry and sanitized inputs claimed. No `SECURITY.md`, rate values or secret-handling detail confirmed.
7. **Accessibility:** README claims WCAG 2.1 AAA, high-contrast toggle, labelled controls, `aria-live` and keyboard access. No axe/Lighthouse evidence beyond badge claims.
8. **Efficiency:** Client deterministic failover, 3.5-second API timeout and 25.99 KB Brotli bundle claimed.
9. **Docs/evidence:** README is organized by prompt alignment, triple-redundancy architecture, rubric, API and submission evidence. Test/type/lint logs are described; numeric scores are self-reported.
10. **Google services:** Gemini API. Google Cloud Run is a documented backend option; Vercel also hosts the frontend/API.
11. **Git history:** 4 commits, 1 remote branch; first and latest commit 2026-10-23.
12. **PromptWars clue/red flags:** README quote: “Problem Statement Alignment” names PromptWars Challenge 5. The dossier path also links it to Kiran; email-like path text is intentionally omitted. README’s 100/100 and AAA claims were not independently tested.