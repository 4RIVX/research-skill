# Shreekumar-Shah-AICTE/Antariksh-Mausam

1. **Leaderboard context:** Shah Shreekumar Jaymeshbhai, Challenge 4 (FIFA 2026 stadium), **97.67**. This C candidate instead matches one of 7Blocks’ space-weather prompts; the score is not a 7Blocks score and identity remains uncertain.
2. **Stack and layout:** TypeScript/Vite/React app; `shared/domain` pure models, `server/` ports/adapters/services, thin `api/` routes, and `src/features` UI. Deployed on Vercel.
3. **AI:** Gemini explains only checked live data; output numbers must match source snapshot, forbidden outage/health claims are blocked, and schema/tool checks force built-in answers on failure. Gemini TTS is also schema/claim constrained.
4. **Tests:** README claims **226 Vitest tests** plus five Playwright specs on desktop and phone with axe/CSP checks; CI coverage floors 95% lines, 93% statements, 91% functions, 77% branches. Not run here.
5. **Automation and types:** CI, CodeQL, npm audit, Dependabot; ESLint, TypeScript, coverage floors, test/readme checks. README says Node 24; strictness config not independently checked.
6. **Security:** 8 KB streamed cap, same-origin check, Zod request/output validation, Redis per-client/app rate limits fail closed, strict CSP/HSTS and security headers; `SECURITY.md` exists.
7. **Accessibility:** README claims WCAG 2.2 AA, axe across all three languages and device sizes, contrast test, keyboard replay, skip link, live regions and text equivalents.
8. **Efficiency:** CDN/Redis data and AI caching, nested request budgets, 138 KB gzipped JS claim, parallel feeds, request cancellation and PWA offline shell.
9. **Docs/evidence:** Strong problem→feature→file→test matrix, provenance model and explicit limitations. Live data sources include NOAA, NASA and INTERMAGNET; recorded fallback is labeled. Notifications are not implemented.
10. **Google services:** Gemini text, Gemini TTS; no Google Cloud hosting claim (Vercel/Upstash are used).
11. **Git history:** 25 commits, 7 remote branches; first and latest commit 2026-12-10.
12. **PromptWars clue/red flags:** README calls it “Space: Space Weather Dashboard”; GitHub metadata has a `promptwars` topic, but the README does not name Hack2Skill/7Blocks. This remains a C prompt-topic lead, not confirmed attribution to Shah.