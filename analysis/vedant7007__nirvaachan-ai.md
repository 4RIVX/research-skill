# vedant7007/nirvaachan-ai (NirvaachanAI)

1. **Leaderboard context:** Vedant Manmath Idlgave, Challenge 3 (carbon footprint), **97.44**. NirvaachanAI targets election literacy/Challenge 2; 97.44 is only his Challenge 3 score.
2. **Stack and layout:** Next.js App Router, React/Tailwind/Framer Motion, strict TypeScript; `app/` pages and routes, `components/`, `data/`, `hooks/`, `lib/`, and `middleware.ts` are separated.
3. **AI:** Gemini chatbot and Search-grounded news; curated knowledge/news fallback on quota/network failure. Political neutrality instructions, sanitized inputs and server-side API proxy are documented.
4. **Tests:** README claims **176 tests / 19 files** with Vitest and Testing Library, security/API/data/accessibility tests; coverage report is run in CI, but no percentage given. No e2e browser suite mentioned; not run here.
5. **Automation and types:** GitHub Actions lint/test/coverage/build, strict TypeScript, ESLint, Prettier; README describes CI on pushes.
6. **Security:** 20 req/min IP limiter, 50 KB request cap, input sanitization, strict CSP/HSTS/other headers, Firebase config validation and `SECURITY.md` are claimed.
7. **Accessibility:** README claims AA contrast, semantic landmarks, ARIA labels/roles, skip link, keyboard access, visible focus, responsive 320–1920px. No axe/Lighthouse report in reviewed text.
8. **Efficiency:** Ten statically generated pages, route splitting, 87–150 KB first-load JS per route, memoized hooks, image-free SVG design and multi-stage Docker.
9. **Docs/evidence:** Long rubric-by-rubric scorecard, implementation paths, assumptions and repo structure. Political neutrality and India-only/modern-browser scope are explicit; many quantitative claims are self-reported.
10. **Google services:** Gemini 2.0 Flash, Google Search grounding, Firebase Auth/Firestore, Google Analytics 4, Cloud Run and Cloud Build.
11. **Git history:** 12 commits, 1 remote branch; first and latest commit 2026-10-08.
12. **PromptWars clue/red flags:** README quote: “Built for PromptWars Virtual 2026.” Repo is explicitly election-literacy themed, a different challenge from Vedant’s leaderboard row; coverage and accessibility claims were not reproduced.