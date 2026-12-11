# Harsha-code-per/ScamSentry

1. **Leaderboard context:** Harshavardhan K, Challenge 9 **97.25** and Challenge 10 **97.37**. ScamSentry is civic cyber safety, not a listed challenge; neither score applies to it.
2. **Stack and layout:** TypeScript/React 19/Vite client, Hono/Node server, Zod v4, Gemini; `src/server` features/middleware/services, `src/client` pages/components, shared contracts, tests and Playwright e2e.
3. **AI:** Deterministic scam/risk engine first; Gemini explains only grounded evidence and verbatim user-message quotes. Zod schemas, XML-fenced text, timeout/fallback to deterministic bilingual explanation; no stored user message text.
4. **Tests:** README reports **27 tests across 14 files**, 96.42% line coverage, plus **4/4 Playwright + axe** e2e. CI result claims are not independently run.
5. **Automation and types:** CI and CodeQL workflows, ESLint, TypeScript, coverage badge, npm audit; README claims 0 lint warnings and zero audit vulnerabilities.
6. **Security:** Same-origin, 16 KB cap, rate limit, CSP, strict Zod, SHA-256 cache, output sanitization, server-only keys, anonymous counters only; a `SECURITY.md` exists.
7. **Accessibility:** README claims WCAG 2.2 AA and axe zero issues, EN/HI, screen-reader/keyboard pages; pixel/desktop e2e.
8. **Efficiency:** 128-entry/15-minute cache, compact Hono UI, deterministic fallback, abortable API calls and no heavy UI libraries; no bundle-size figure shown in inspected sections.
9. **Docs/evidence:** Exceptionally detailed feature-to-test map, threat model, sources and verification table. Explicit constraints: no auth, no stored messages; Indian reporting routes are fixed and AI must not invent them.
10. **Google services:** Gemini, Cloud Run-ready container, self-hosted Google fonts.
11. **Git history:** 11 commits, 1 remote branch; first and latest commit 2026-12-06.
12. **PromptWars clue/red flags:** README documents “Civic Cyber Safety & Citizen Fraud Prevention,” but does not name Hack2Skill/PromptWars; only repo metadata carries the event topic. This is a C lead, not a confirmed qualifying repo; quality badges are self-reported.