# Anurag-tech22/Airwise-0 (AirWise)

1. **Leaderboard context:** Anurag Thopate, Challenge 5 (event planning), **97.50**. This C candidate is an urban-air project; the score applies only to his Challenge 5 row and identity/event attribution remains unconfirmed.
2. **Stack and layout:** React 19/Vite/strict TypeScript client, Node 22/Express 5/Zod server, shared pure decision engine, Open-Meteo data and Google Cloud deployment.
3. **AI:** Optional Gemini explains rules-derived results; client engine is deterministic/offline. README says emergency phrasing is fixed before AI, server validates inputs and provides rule fallback; Vertex AI uses service-account credentials.
4. **Tests:** README badges claim 313 unit tests, 42 real-browser e2e, 100% coverage, 98.9% mutation score and 0 axe violations. Frameworks listed include Vitest, Supertest, Playwright, Stryker; no test execution in this review.
5. **Automation and types:** README lists GitHub Actions, CodeQL, Dependabot, ESLint, Prettier, strict TypeScript. Coverage tooling/config details were not checked.
6. **Security:** Strict CSP/no inline scripts, allow-listed cities and outbound hosts, Zod, Helmet, rate limits and no server storage are described. The README claims a secure design but no `SECURITY.md` was confirmed here.
7. **Accessibility:** README claims WCAG 2.2 AA, axe zero failures, four Lighthouse 100 scores, keyboard and screen-reader labels; these are repository claims, not reproduced.
8. **Efficiency:** README claims client logic around 104 KB gzipped, fallback for every provider, and lazy or cache patterns; no bundle was rebuilt. Caches and efficiency claims remain unverified.
9. **Docs/evidence:** Long README maps algorithms, trade-offs, evaluation evidence and limitations. The assumptions section says only 21 cities are allow-listed; site/demo link is still a placeholder.
10. **Google services:** Gemini via Vertex AI or Gemini API, Cloud Run, Cloud Logging; Open-Meteo is a non-Google data provider.
11. **Git history:** 2 commits, 11 remote branches; first and latest commit 2026-11-26.
12. **PromptWars clue/red flags:** README matches the Challenge 6 problem topic, but the reviewed README has no explicit PromptWars/Hack2Skill submission attribution; this remains a C candidate. Its badges and quality claims are self-reported.