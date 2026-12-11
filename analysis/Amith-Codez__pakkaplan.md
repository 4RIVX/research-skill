# Amith-Codez/pakkaplan

1. **Leaderboard context:** Amith Bhambhu, Challenge 9 (7Blocks shared leaderboard), **97.46**. PakkaPlan is the different Syntax Squad event-planner project; this score does not apply to it.
2. **Stack and layout:** Python 3.12/FastAPI/Pydantic backend; vanilla JS modules and static frontend; agents, rules, LLM adapters, orchestration, API and tests are separate. Hosted on Vercel.
3. **AI:** Mastermind/Workhorse/Devil’s Advocate agents produce and review a plan; 12 deterministic rules control approvals. Gemini→Groq→built-in fallback, schema validation, timeouts, circuit breaker, bounded retries, caching, and 0-AI recalculation after generation are described.
4. **Tests:** README claims 90 pytest/Hypothesis tests at 98% branch coverage, 11 Playwright + axe checks, and 10 `node:test` cases. No e2e result rerun in this review.
5. **Automation and types:** GitHub CI and CodeQL; mypy strict and `tsc --checkJs` strict; Ruff/ESLint limits and formatting checks. README says CI runs the full suite.
6. **Security:** Strict Pydantic, 32 KB cap, 12 plans/min IP limit, CSP/HSTS and related headers, output schema, prompt-injection escaping, no `innerHTML`, audit checks and `SECURITY.md`. Limits/cache are in-memory per instance (documented limitation).
7. **Accessibility:** README claims axe zero violations WCAG 2.2 AA in light/dark and 360px, keyboard focus/error handling and reduced motion; no Lighthouse result.
8. **Efficiency:** Three Workhorse tasks parallel; follow-up edits/rebalance/stress tests avoid AI; request cache, provider circuit breaker and small framework-free frontend described. No total bundle measurement.
9. **Docs/evidence:** Extensive clause-by-clause problem/test matrix, 12-rule table, sequence diagrams, README quality sections and honest limitations. Claims are specific and traceable, though not independently executed.
10. **Google services:** Gemini API. Groq is a non-Google backup; deployment is Vercel.
11. **Git history:** 10 commits, 1 remote branch; first and latest commit 2026-12-09.
12. **PromptWars clue/red flags:** README calls it “PromptWars x Syntax Squad” in the linked leaderboard research; main README describes a planning brief and full traceability. No copied-code signal identified.