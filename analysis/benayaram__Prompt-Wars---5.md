# benayaram/Prompt-Wars---5 (UtsavIQ)

1. **Leaderboard context:** Benayaram Rekha, Challenge 5 (event planning), **97.50**.
2. **Stack and layout:** React/Vite/strict TypeScript client, serverless API routes, pure `src/engine` modules for money, budgets, timelines, vendors and calendar export; Vercel.
3. **AI:** Six Gemini endpoints handle text extraction/explanations only; deterministic engine owns calculations. README documents JSON schemas, double Zod validation, model failover, prompt-injection guards and built-in fallback.
4. **Tests:** README claims 405 unit/integration and 14 Playwright e2e tests; CI gates 100% lines/statements/functions and 99.6% branches. axe is included; tests not run here.
5. **Automation and types:** README claims strict TypeScript/`noUncheckedIndexedAccess`, strict-typechecked ESLint, Prettier and CI on pushes.
6. **Security:** Server-only key, 8 KB body cap, same-origin check, rate limit, strict CSP/HSTS/security headers, output validation and prompt-injection controls. Per-instance in-memory limits/cache unless Vercel KV/Upstash is configured; `SECURITY.md` exists.
7. **Accessibility:** README claims WCAG 2.1 AA, axe checks across themes, skip link, focus/error handling, keyboard tablist, text-plus-icon states and support for forced colors/reduced motion.
8. **Efficiency:** Lazy-loaded Vendors/Ideas, memoization, 10-minute AI cache, cancel stale AI requests; initial JS is claimed under 100 kB gzipped.
9. **Docs/evidence:** Extensive challenge feature mapping, deterministic-vs-AI table, test breakdown, security/efficiency/accessibility docs and assumptions. README does not contain a direct event attribution in searched Markdown; much of its prose is near-identical to Akshay’s and Tharun’s planner READMEs.
10. **Google services:** Gemini API via `@google/genai`; hosted on Vercel.
11. **Git history:** 11 commits, 1 remote branch; first commit 2026-10-30, latest 2026-11-01.
12. **PromptWars clue/red flags:** Repo name quote: “Prompt-Wars---5”; prior public-post evidence in `results.md` links Benayaram to it, but README search found no event wording. The 184-line `src/engine/budget.ts` is identical in Akshay, Benayaram, Tharun and Yohima clones; origin/direction is unknown.