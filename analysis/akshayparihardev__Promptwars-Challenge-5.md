# akshayparihardev/Promptwars-Challenge-5 (Aayojan)

1. **Leaderboard context:** Akshay Parihar, Challenge 5 (event planner), **97.50**.
2. **Stack and layout:** React/TypeScript client, serverless API routes, pure TypeScript `src/engine` for budgets/timeline/vendors, API and UI separated; Vercel deployment.
3. **AI:** Six Gemini endpoints handle language tasks only; deterministic code owns all math, dates, rankings and options. Schema-constrained JSON, Zod validation on server and client, prompt-injection fences, model failover/cooldowns and built-in non-AI answers are documented.
4. **Tests:** README claims **405 unit + 14 e2e** tests, 100% line coverage, with axe zero-violation checks; frameworks include Vitest and Playwright. No test execution performed in this review.
5. **Automation and types:** CI badge/workflow, strict TypeScript with `noUncheckedIndexedAccess`, no `any` per README; lint/typecheck and format checks are documented.
6. **Security:** Server-only Gemini key, Zod input/output validation, prompt-injection defenses, rate limiting/caching are described; user content is encoded/fenced. `SECURITY.md` was not confirmed in the reviewed README.
7. **Accessibility:** README claims axe checks in light/dark, desktop/mobile, zero violations; visible semantic and keyboard details are in the quality section. Claims not rerun.
8. **Efficiency:** Model fallback/caching, pure engine and client-synchronous calculations; no bundle-size figure in reviewed excerpts.
9. **Docs/evidence:** Extensive problem-to-feature and deterministic-vs-AI tables, architecture, assumptions, quality and evaluation-criteria section. README ties core rules to engine modules and describes injection test evidence.
10. **Google services:** Gemini API via `@google/genai`; hosted on Vercel, not Google Cloud.
11. **Git history:** 35 commits, 1 remote branch; first and latest commit 2026-10-26.
12. **PromptWars clue/red flags:** README says “Built for PromptWars Virtual, Challenge 5.” Red flag: `src/engine/budget.ts` has the same 184 lines as the corresponding file in Tharun Pilla’s, Benayaram Rekha’s and Yohima Shetty’s clones; this establishes shared code, not who copied from whom or its provenance.