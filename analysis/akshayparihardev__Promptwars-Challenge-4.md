# akshayparihardev/Promptwars-Challenge-4 (AEGIS)

1. **Leaderboard context:** Akshay Parihar, Challenge 5 (event planning), **97.50**. AEGIS targets Challenge 4; that leaderboard score does not describe this repo.
2. **Stack and layout:** Fastify/Prisma TypeScript monorepo with apps for API/web and a shared schema package; README describes clean domain/application/infrastructure layers.
3. **AI:** Deterministic rules filter severity before Gemini reasons over correlated incidents; absent key/provider selects rules-only behavior. README inconsistently says Gemini 2.5 Flash in the overview and Gemini 1.5 Flash in the detailed flow; model version needs verification.
4. **Tests:** Vitest for API; README names rules, scoring, use-case, route and security suites. Test count, coverage config and browser e2e count are not stated in the reviewed README; tests not run.
5. **Automation and types:** README claims strict TypeScript and Zod-shared types. Root npm scripts are documented; no CI workflow or formatter details confirmed from the excerpt.
6. **Security:** Zod boundary validation, role-based action authorization and environment-only API key are described. No rate-limit/header evidence or `SECURITY.md` was confirmed in the reviewed sections.
7. **Accessibility:** README claims WCAG 2.1 AA, skip link, live regions, reduced motion and focus outlines; no axe or Lighthouse report cited.
8. **Efficiency:** Rules-first gate avoids calling the LLM on low-severity items; offline deterministic path is available. Bundle/caching metrics not stated.
9. **Docs/evidence:** README is organized around challenge mapping, architecture and quality. Scalability claims (“80,000+ simultaneous users”) are aspirational and have no load-test evidence in the reviewed README.
10. **Google services:** Gemini; no additional Google product is confirmed by the reviewed text.
11. **Git history:** 19 commits, 1 remote branch; first and latest commit 2026-07-11.
12. **PromptWars clue/red flags:** README says “purpose-built to address every specific requirement of the Promptwars Challenge 4 prompt.” Challenge mismatch to the leaderboard row is explicit; README’s Gemini model version differs across sections.