# Harsha-code-per/Aura

1. **Leaderboard context:** Harshavardhan K, Challenge 9 **97.25** and Challenge 10 **97.37**. Aura targets Challenge 3; neither leaderboard score applies to this repo.
2. **Stack and layout:** Next.js App Router/React/TypeScript, Tailwind, Firebase Auth/Firestore, Recharts and GSAP; `app/`, `components/`, Firebase utilities, emission data and `lib/actions/gemini-parser.ts`.
3. **AI:** Gemini cascade across six models; offline regex heuristic fallback and 30-minute server cache. README says AI parses free text, deterministic emission factors compute totals; output schema/validation is not described.
4. **Tests:** README lists Vitest and one `carbon-engine.test.ts` for fallbacks/diets/cache; no test count, coverage config or e2e suite stated. Not run here.
5. **Automation and types:** TypeScript config, Vitest config and npm scripts shown; CI, lint and formatter are not documented in this README.
6. **Security:** Firebase Email/Google/GitHub Auth, Firestore CRUD sanitization, server-side Gemini key are described. No rate limits, HTTP headers, `SECURITY.md` or detailed output-validation evidence in README.
7. **Accessibility:** No axe, skip link, ARIA, contrast or Lighthouse claims in the README.
8. **Efficiency:** 30-minute in-memory cache and React `useMemo` analytics; no bundle-size/lazy-loading figures.
9. **Docs/evidence:** Short but clear challenge alignment, assumptions, project tree and deployment; cites India GHG factors and baseline assumptions. Lacks rubric-to-test and limitations tables.
10. **Google services:** Gemini, Firebase Auth, Firestore; Google OAuth is a sign-in option.
11. **Git history:** 7 commits, 1 remote branch; first and latest commit 2026-06-09.
12. **PromptWars clue/red flags:** README quote: “Challenge 3 — Carbon Footprint Awareness Platform.” PromptWars attribution is not stated in README; the matching carbon brief is clear, but event linkage in the external post is required. Six-model availability/failover claims are unverified.