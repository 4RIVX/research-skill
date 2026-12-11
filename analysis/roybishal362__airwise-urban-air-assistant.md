# roybishal362/airwise-urban-air-assistant (AirWise)

1. **Leaderboard context:** Bishal Roy, Challenge 6 (Urban Air Quality Assistant), **98.78**; this is the matching leaderboard row.
2. **Stack and layout:** Node 20+/Express/TypeScript server and vanilla-JS PWA; pure `src/domain` engines, `src/services`, `src/server`, `public/js` frontend, shared `src/contracts` API types.
3. **AI:** Gemini or Claude explains deterministic air brief; rule-based assistant if unavailable. Numeric grounding, medical red-flag gate, bounded prompts, Zod schemas, request timeout and user-text sanitization are documented.
4. **Tests:** README claims **410 tests**, Vitest + fast-check + axe-core, coverage floors 100% lines/99.3% statements/99.8% functions/95.1% branches; browser tests use Playwright. No test execution in this review.
5. **Automation and types:** CI on Node 20/22; strict TS on server, type-checked JSDoc in browser; ESLint strict type-aware/SonarJS, Prettier, CodeQL, npm audit and size/complexity gates.
6. **Security:** Same-origin guard, Zod, CSP/security headers, 8 KB body cap, per-IP rate limits, output sanitization, restricted upstream hosts, no persistent user data, and `SECURITY.md`.
7. **Accessibility:** README claims WCAG 2.2 AA, axe zero issues, contrast tests, keyboard ARIA tabs, skip link, focus/status announcements, reduced motion and responsive 320px layout.
8. **Efficiency:** README claims 27.3 KB gzipped UI; caches/coalesces feeds, reduces request duplication, bundles/minifies JS, static CDN and compression. Live data stations/forecasts are freshness bounded.
9. **Docs/evidence:** Extensive problem→feature→file→test map; full security, testing, efficiency, accessibility and limitations docs. Repo distinguishes live station observations from model estimates and discloses fallback behavior.
10. **Google services:** Gemini; other core services are OpenAQ/Open-Meteo and Vercel. No Google Cloud hosting claim.
11. **Git history:** 18 commits, 1 remote branch; first and latest commit 2026-11-25.
12. **PromptWars clue/red flags:** README quote: “Chosen vertical: Challenge 6, Urban Air Quality Assistant.” Bishal’s linked public demo explicitly attributes AirWise to PromptWars Challenge 6; that is the strongest person/event evidence here. README metrics remain unverified in this read-only review.