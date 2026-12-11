# vedant7007/delta-carbon-coach (Delta)

1. **Leaderboard context:** Vedant Manmath Idlgave, Challenge 3 (carbon-footprint awareness), **97.44**; this is the matching leaderboard challenge.
2. **Stack and layout:** Next.js 15 App Router/React 19/strict TypeScript; `src/lib/engine` deterministic pure functions, server route/service/repository layers, Firebase Auth and Firestore with in-memory demo store.
3. **AI:** Gemini 2.5 Flash only structures free-text logs and rephrases already-computed insights. App works with AI disabled; schemas, server-only key, rate limits and deterministic fallbacks are documented.
4. **Tests:** README claims **135 unit/integration + 3 Playwright e2e**; engine 99% and overall ~97% coverage, with thresholds ≥95%/≥80%. Axe and AI-disabled degradation path are included. Not run here.
5. **Automation and types:** GitHub Actions CI for lint/typecheck/test/build/e2e; strict TS, ESLint, Prettier; CI-gated coverage.
6. **Security:** Zod, Firebase token checks, deny-all client Firestore rules, nonce CSP/HSTS and security headers, per-user AI rate limit, Secret Manager, non-root Docker, least-privilege service account. No `SECURITY.md` status inferred.
7. **Accessibility:** README claims WCAG 2.1 AA, axe zero issues, Lighthouse a11y 100, skip link, accessible slider text, chart data-table alternative and reduced motion.
8. **Efficiency:** Lazy-loaded dashboard charts/simulator, memoization, summary cache headers, standalone Next output, measured Lighthouse figures. No app bundle byte total in reviewed text.
9. **Docs/evidence:** Extensive challenge and code-quality mapping, source-cited emissions methodology, Lighthouse caveats and limitations; e2e doc says protected pages require auth, while demo mode uses deterministic fallback.
10. **Google services:** Gemini, Firebase Auth/Firestore, Cloud Run, Cloud Build, Artifact Registry, Secret Manager.
11. **Git history:** 7 commits, 1 remote branch; first and latest commit 2026-10-08.
12. **PromptWars clue/red flags:** README quote: “Built for PromptWars Challenge 3.” Strongly documented separation of deterministic math from AI; Lighthouse and coverage claims are still author-reported, not run in this review.