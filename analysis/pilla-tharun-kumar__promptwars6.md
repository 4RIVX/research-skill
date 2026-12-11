# pilla-tharun-kumar/promptwars6 (BreatheWay)

1. **Leaderboard context:** Tharun kumar Pilla, Challenge 5 (event planning), **97.50**. BreatheWay targets Challenge 6, so the score belongs only to his Challenge 5 row.
2. **Stack and layout:** React 19/Vite 6/strict TypeScript/Tailwind 4 client, Express 5 backend, Firebase Auth/Firestore; `src/components`, hooks, context, pure `src/lib/aqiCompute.ts`, services and tests are separated.
3. **AI:** Gemini 3.1 Flash Lite produces routine guidance after deterministic AQI/exposure computation. Missing key/quota uses heuristic routines. Input/type ranges are validated and Gemini runs server-side only.
4. **Tests:** README claims **74 tests in five Vitest/JSDOM suites**, plus V8 coverage command. No coverage percentage or real-browser e2e suite; the README’s test output is author-reported, not run here.
5. **Automation and types:** README claims strict TypeScript and Oxlint; npm lint/build/test/coverage scripts. CI workflow details were not verified from the README excerpt.
6. **Security:** Helmet CSP, dynamic CORS allowlist, 15 KB body cap, 30/min IP limiter, range sanitization, generic errors and Firestore per-user rules are described; `SECURITY.md` exists per the README scorecard.
7. **Accessibility:** README claims WCAG 2.2 AA, semantic regions, SVG text twins, keyboard skip link, focus ring, live alerts, multilingual RTL. No axe/e2e run by this review.
8. **Efficiency:** SHA-256 100-entry LRU (<10 ms claimed), pure compute engine, native SVG/no chart libraries, React memoization and offline-first browser persistence. README claims 91 KB gzip.
9. **Docs/evidence:** Extensive problem-alignment/scorecard, five-suite test table, security/accessibility/efficiency docs and assumptions. Important limitation: indoor air is theoretical until home sensors are connected; telemetry and filtration parameters are assumed.
10. **Google services:** Gemini, Firebase Auth and Firestore; deployment/cloud service claims should be checked against deployment config.
11. **Git history:** 2 commits, 1 remote branch; first and latest commit 2026-11-25.
12. **PromptWars clue/red flags:** Repo-name quote: “promptwars6”; `PROBLEM_ALIGNMENT.md` states “Challenge: [Challenge 6] Urban Air Quality Assistant.” No explicit Hack2Skill attribution found in searched Markdown; the repo name and challenge alignment are clues, not independent event proof. Extensive 600/600 and test claims remain unverified here.