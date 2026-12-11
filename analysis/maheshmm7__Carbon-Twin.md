# maheshmm7/Carbon-Twin

1. **Leaderboard context:** Mahesh, Challenge 3 (carbon-footprint awareness), **97.78**. The first-name-only row makes owner identity uncertain; this is a C candidate and the score is not a repo score.
2. **Stack and layout:** Next.js App Router/React/TypeScript; `src/app` pages and API, `src/components`, deterministic `src/lib/carbon-engine.ts`, Zustand `src/store`. Gemini handlers are `/api/carbon-coach` and `/api/generate-twin`.
3. **AI:** Gemini 2.5 provides carbon-coach chat and narrative generation; calculations remain deterministic. README claims Zod validation for client inputs and Gemini JSON; no offline fallback is documented.
4. **Tests:** Vitest. README claims coverage of 1,920 lifestyle combinations, but gives no total test count or coverage percentage. No e2e suite was identified; tests not run.
5. **Automation and types:** GitHub CI folder, TypeScript, ESLint and Next.js config are present. README lists `tsc`, lint and build checks; strict TS setting and formatter enforcement were not independently verified.
6. **Security:** In-memory IP rate limits, CSP, `X-Frame-Options`, `nosniff` and Zod checks are described. No `SECURITY.md` was identified in the reviewed material; limits/persistence behavior of rate limiting are not described.
7. **Accessibility:** No axe, skip-link, aria or contrast evidence found in the reviewed README.
8. **Efficiency:** Client-side deterministic simulator and Zustand persistence; no documented cache, lazy loading, or bundle-size measurement.
9. **Docs/evidence:** README is organized into overview, features, architecture, security, testing and deployment; cites methodology/about pages. It lacks an explicit prompt-to-evidence test matrix and limitations discussion in the reviewed text.
10. **Google services:** Gemini API via `@google/generative-ai`; deployment is Vercel, not a Google hosting service.
11. **Git history:** 19 commits, 1 remote branch; first commit 2026-06-12, latest 2026-06-21 (commit dates proxy GitHub creation/push fields).
12. **PromptWars clue/red flags:** README itself contains no event attribution in the inspected text; LinkedIn evidence cited in `results.md` says “Google PromptWars Challenge 3.” `Mahesh` versus profile “RANGALA MAHESH” remains an identity caveat; no code-copy evidence recorded.