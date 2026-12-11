# Samcode-16/AirAlly

1. **Leaderboard context:** Samudyatha K Bhat, Challenge 6 (Urban Air Quality Assistant), **98.80**. Profile identity matches, but repository event attribution is unconfirmed; score belongs to the leaderboard row only.
2. **Stack and layout:** Next.js 15 App Router/React 19/TypeScript 5.6/Zod; `app/page.tsx`, API routes, components, and `lib/` for air data, deterministic impact, prompt, LLM router and rate limiting.
3. **AI:** Gemini→Kimi→Groq chain with per-provider timeout; strict Zod plan schema, grounded prompts, sanitized profile notes and deterministic route/data math. Demo fallback uses severe-smog Delhi sample.
4. **Tests:** README lists Vitest unit/route/accessibility tests, with `npm test` and `npm run check`; no total test count, coverage config or e2e suite stated. Not run here.
5. **Automation and types:** TypeScript `typecheck`; no CI, lint or formatter configuration is claimed in README.
6. **Security:** Server-only provider keys, Zod request/model validation, 8 requests/min/IP plan limiter, prompt-injection delimiters, and Next.js security response headers are described. In-memory rate limiting is process-local; no `SECURITY.md` reported.
7. **Accessibility:** Responsive dashboard, print view and theme controls are described; accessibility tests are mentioned but no axe/Lighthouse/skip-link details or result count.
8. **Efficiency:** README claims total tracked repo under 200 KB and multiple model failovers; does not report bundle, lazy loading or caching measurements.
9. **Docs/evidence:** README is structured by feature, architecture, stack, project tree and safeguards. Important disclaimer: general environmental guidance, not medical advice; no problem-to-test matrix or limitations table.
10. **Google services:** Google Gemini API; Kimi and Groq are non-Google providers; Open-Meteo supplies air/weather data.
11. **Git history:** 7 commits, 1 remote branch; first and latest commit 2026-11-29.
12. **PromptWars clue/red flags:** README says “Smog-smart daily action plans for families” but does not mention PromptWars/Hack2Skill/Challenge 6. The close brief match plus owner-profile identity makes it a strong C candidate, not an attributed submission.