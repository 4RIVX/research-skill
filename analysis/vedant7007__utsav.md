# vedant7007/utsav (Utsav)

1. **Leaderboard context:** Vedant Manmath Idlgave, Challenge 3 (carbon footprint), **97.44**. Utsav is a separate Challenge 5 event-planner repo; this score does not apply to it.
2. **Stack and layout:** Next.js 16 App Router/React 19/strict TypeScript/Tailwind 4; `src/app`, planner/plan/UI components, hooks, pure `src/lib/planner`, AI and HTTP/security layers. Vercel deployment.
3. **AI:** Gemini generates ideas, extra tasks, palette, run sheet, invitation and plan Q&A; deterministic pure functions handle budget/timeline/checklists. Zod schemas, model fallback and LRU cache; full planner works offline.
4. **Tests:** README claims **185 unit/API/component tests** at 98.7% lines / 92.8% branches, and 10 Playwright scenarios (20 desktop/mobile runs); axe per screen. Tests not run here.
5. **Automation and types:** README claims strict TS with `noUncheckedIndexedAccess`, type-aware ESLint, Prettier, CI/CodeQL; verify command includes lint, typecheck, coverage, build and e2e.
6. **Security:** Same-origin guard, Zod, 32 KB limit, rate limits, nonce CSP and security headers, server-only key, prompt-injection fences, `SECURITY.md`, audit/CodeQL/Dependabot are documented.
7. **Accessibility:** README claims WCAG 2.1 AA, axe on every desktop/mobile screen, skip link, focus management, live regions, tables, contrast and reduced motion.
8. **Efficiency:** 200-entry/30-minute cache, low-cost Gemini model, lazy route components, no chart/UI libraries; offline deterministic path. Bundle size described as small, no measured bytes in the excerpt.
9. **Docs/evidence:** Excellent requirement-to-feature map, architecture tree, test evidence and evaluation criteria. Assumptions are explicitly estimates/user-editable; plans stay in browser with no database.
10. **Google services:** Gemini API and Google Calendar interoperability via `.ics`; hosting is Vercel.
11. **Git history:** 22 commits, 8 remote branches; first and latest commit 2026-11-01.
12. **PromptWars clue/red flags:** README quote: “Built for PromptWars Virtual, Challenge 5: Celebration and Event Planner.” Test and accessibility scores are author-reported; no shared-code flag identified in the reviewed materials.