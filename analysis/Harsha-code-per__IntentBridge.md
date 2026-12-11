# Harsha-code-per/IntentBridge

1. **Leaderboard context:** Harshavardhan K, Challenge 9 **97.25** and Challenge 10 **97.37**. IntentBridge is an emergency first-aid societal-benefit app; those scores do not apply and no listed row matches this project.
2. **Stack and layout:** Strict TypeScript/React 19/Vite, Hono, Zod 4, three.js, Firestore and Cloud Run. `src/shared` schemas/config, `src/server` features/ports/adapters, `src/client` components/pages, tests and Playwright e2e.
3. **AI:** Gemini extracts structured facts with quoted evidence; rules merge/triage, and AI wording cannot reorder/drop steps, add numbers or reduce severity. Rules-only fallback; myth/Fact Check API and weather are separate signals.
4. **Tests:** README claims **126 unit/component/HTTP tests, 97.9% line coverage, 15 e2e runs** with axe; safety invariants each have named test references. Not run here.
5. **Automation and types:** CI/CodeQL, ESLint, strict TS, format/type/coverage/build/e2e scripts; README claims complexity/file-size limits.
6. **Security:** Same-origin, 6 MiB upload cap, schema validation, rate limiting, CSP/security headers, evidence quotes, no user text persistence, secrets from environment/Secret Manager; `SECURITY.md` exists.
7. **Accessibility:** README claims WCAG 2.2 AA, axe clean desktop/phone, Lighthouse 100, keyboard path, reduced motion and multilingual labels.
8. **Efficiency:** AI/cache, lazy 3D scene, offline static substitute, lazy bridge page (31 KB gzip claimed), Cloud Run min 0/max 1; Firestore counts with memory fallback.
9. **Docs/evidence:** Extensive exact-brief mapping, safety invariant → source → test matrix, measured quality table and assumptions. This is high-risk medical guidance; README states it is first aid, not diagnosis, and tells users to call emergency services.
10. **Google services:** Gemini, Google Fact Check Tools, Cloud Run, Firestore, Cloud Logging, Google Maps.
11. **Git history:** 9 commits, 1 remote branch; first and latest commit 2026-12-07.
12. **PromptWars clue/red flags:** README calls the vertical “Societal benefit: emergency first response in India,” but does not name PromptWars/Hack2Skill. The `promptwars` topic plus broad societal-benefit theme is only a C lead; no Hoollow attribution confirmed.