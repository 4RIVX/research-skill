# YohimaShetty/EventHarbor-AI (README title: Aayojan)

1. **Leaderboard context:** M Yohima Shetty, Challenge 5 (event planning), **97.50**. Owner name omits the leaderboard initial, so identity is C-grade; score is only that row’s score.
2. **Stack and layout:** README describes React/Vite/strict TypeScript client, serverless API routes, and pure `src/engine` modules for budget/timeline/vendors; Vercel.
3. **AI:** README claims six Gemini language-only touchpoints, deterministic calculations, JSON schemas/Zod validation, model fallback and prompt-injection guards.
4. **Tests:** README claims 405 unit/integration + 14 Playwright e2e tests, 100% line coverage and axe zero issues. The report badges and CI links point to Akshay Parihar’s repository; no test execution in this review.
5. **Automation and types:** README claims strict TS, ESLint, Prettier, CI and Vercel deployment, but badge/workflow links point to Akshay’s repo; independently verified automation is not established.
6. **Security:** README claims server-only key, same-origin check, input caps, rate limiting, CSP/HSTS and `SECURITY.md`; those copied README claims are not independently validated for this clone.
7. **Accessibility:** README claims WCAG 2.1 AA, axe checks, skip link, focus management and reduced motion; copied test badge links to Akshay’s project.
8. **Efficiency:** README claims lazy tabs, caching and <100 KB initial JS; no independent build/measurement was performed.
9. **Docs/evidence:** README is effectively copied from Akshay’s Aayojan and includes Akshay’s live-app and CI links. `src/engine/budget.ts` is byte-identical across the four planner clones; provenance/direction is unknown.
10. **Google services:** Gemini API via `@google/genai`; Vercel hosting.
11. **Git history:** 1 commit, 1 remote branch; first and latest commit 2026-11-01.
12. **PromptWars clue/red flags:** README quote: “Built for PromptWars Virtual, Challenge 5: Celebration & Event Planner.” That event claim is in copied README text; one-commit history, third-party links and shared budget code prevent treating this as an independently verified submission.