# chourasiavinit9-dev/airally

1. **Leaderboard context:** vinit Chaurasia, Challenge 8 (Hoollow, Societal Benefit), **97.50**. This repo targets urban air quality/Challenge 6; the score applies only to the Hoollow row.
2. **Stack and layout:** Express/TypeScript server, React/Vite PWA, separate `lib/`, `src/lib/`, `src/components/`, `data/`, tests and static assets; Railway Docker deployment.
3. **AI:** Anthropic/Gemini provider router with numeric grounding validator and strict schemas; deterministic AQI/exposure and rule-based plans are the fallback. Red-flag health gate and sanitized prompts; app works with no API keys.
4. **Tests:** README claims **298 tests across 20 Vitest suites**, with API, security, cache, domain, accessibility and provider suites. Coverage/e2e browser suite not stated; tests not run here.
5. **Automation and types:** README claims strict TS, ESLint, Prettier, typecheck/lint/format/test scripts; no CI workflow was confirmed in reviewed README sections.
6. **Security:** XSS/prompt-injection guard, dual rate limits, 100 KB request ceiling, server-only keys, magic-byte image validation, CSP, safe DOM output and bounded cache/coalescing. No `SECURITY.md` status confirmed in reviewed README.
7. **Accessibility:** README claims WCAG 2.1 AA, contrast tests, dual cue labels, skip link, landmarks, polite live region, 44px targets, Hindi/Bengali language tags and AAA high-contrast theme.
8. **Efficiency:** README claims ~66.7 KB gzipped entry JS, lazy Leaflet/routes, O(1) LRU caches, request coalescing and 15-second provider timeout/retry.
9. **Docs/evidence:** Extensive problem-alignment and safety tables, 20-suite test breakdown, architecture and limitations. Explicit caveat: Hindi/Bengali copy needs native-speaker review before clinical deployment; small community counts are hidden by k-anonymity.
10. **Google services:** Gemini API. Anthropic, OpenAQ/Open-Meteo and Railway are additional non-Google services.
11. **Git history:** 45 commits, 1 remote branch; first and latest commit 2026-11-29.
12. **PromptWars clue/red flags:** README quote: “Hack2skill / Prompt Wars Submission.” It is a different brief from vinit’s Hoollow leaderboard row; no cross-challenge score is inferred. README performance claims are self-reported.