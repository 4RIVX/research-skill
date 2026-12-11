# pilla-tharun-kumar/Pranalika-challenge-5 (Pranalika)

1. **Leaderboard context:** Tharun kumar Pilla, Challenge 5 (event planning), **97.50**.
2. **Stack and layout:** React/Vite/strict TypeScript client, serverless API routes, pure `src/engine` modules for budgets, timeline, vendors and calendar; Vercel.
3. **AI:** Gemini performs six language tasks; the deterministic engine owns math and dates. README describes schema-constrained JSON, server/client validation, prompt-injection safeguards, model failover and deterministic fallback.
4. **Tests:** README claims 405 unit/integration + 14 Playwright e2e tests, 100% line/statement/function coverage and 99.6% branches; axe checks included. Tests not run here.
5. **Automation and types:** README claims strict TypeScript with `noUncheckedIndexedAccess`, strict ESLint, Prettier, and CI on pushes; quality scripts documented.
6. **Security:** Same-origin-only APIs, server-only Gemini key, Zod input/output validation, 8 KB cap, rate limit, CSP/HSTS/security headers and `SECURITY.md`. Limits/cache may be per instance without Vercel KV.
7. **Accessibility:** README claims axe zero violations, skip link, focus/error handling, keyboard tablist, contrast, reduced motion and forced-colors support.
8. **Efficiency:** Lazy tabs, memoization, cancellation, cached model responses, and claimed initial JS under 100 kB gzipped.
9. **Docs/evidence:** Long README maps features to evaluation requirements and tests, includes technical architecture, quality and limitations. The README is highly similar to Akshay’s and Benayaram’s planner descriptions.
10. **Google services:** Gemini API via `@google/genai`; hosted on Vercel.
11. **Git history:** 3 commits, 1 remote branch; first and latest commit 2026-10-30.
12. **PromptWars clue/red flags:** README quote: “Built for PromptWars Virtual, Challenge 5: Celebration & Event Planner.” Its 184-line `src/engine/budget.ts` is identical to Akshay’s, Benayaram’s and Yohima’s copy; repository history is only three commits, so provenance/direction cannot be established.