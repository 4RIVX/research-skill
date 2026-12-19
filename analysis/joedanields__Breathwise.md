# Breathwise — Joe Daniel A / leaderboard Joe Daniel

## Evidence and attribution

- **Challenge/score:** Challenge 6 — Urban Air Quality Assistant; leaderboard rank 6 displayed **98.73**. This is the displayed total (treated as manual-inclusive per prior event analysis), not an AI-only score and not a score earned by the repository itself.
- **Person/event/repo link — VERIFIED, grade A:** Joe Daniel A's [public LinkedIn post](https://www.linkedin.com/posts/joe-daniel1911_promptwars-genai-gemini-activity-7532295749842415616-auGe) explicitly says he built Breathwise for PromptWars Challenge 6 and links to the app. The LinkedIn and [GitHub profile](https://github.com/joedanields) display Joe Daniel A; the [repository](https://github.com/joedanields/Breathwise) and `docs/SUBMISSION.md` identify the Challenge 6 project.
- **Sources inspected:** repository README, `functions/api/advise.ts`, `shared/advice/groundingGuard.ts`, `docs/SECURITY.md`, `docs/TESTING.md`, `docs/SUBMISSION.md`, public branch/commit pages, the live URL (first-screen accessibility snapshot), and its Git history in a network-isolated Docker container after a metadata-only fetch. No project scripts, installs, builds, or tests were run.
- **Version/date caveat:** GitHub metadata reports created 2026-11-25, `pushed_at` 2026-12-17, MIT license, size 1,480 KB; branch listing shows only `main`. History has 91 commits; root `6299bbe9c5f972f9dce0d1a6394ee936ce0ffff6` is dated 2026-11-25 18:48:12 +05:30 and current main tip `3bc1dc7b7cdbe6d30fd0a4a5d7ee2c4b1b5894d7` is dated 2026-11-28 20:52:11 +05:30. The API `pushed_at` and latest commit date conflict; neither is silently substituted for the other.
- **Deadline snapshots:** the earlier account capture used Nov. 29 23:59 IST; latest commit before it is `3bc1dc7b7cdbe6d30fd0a4a5d7ee2c4b1b5894d7`. The author's own submission guide says Nov. 28 noon IST; latest prior commit is `9c617fa7b31b9d6894414661d9a671eedb5abdde` at Nov. 28 10:04:07 IST. Preserve both until the official event rule is freshly reconfirmed.

## Code and five parameters

### Alignment

- **OBSERVED:** The live first view presents New Delhi current-air and weather cards, hourly PM2.5/48-hour readings, a generated-plan status, household plan, and Q&A region. It includes a skip link, main landmark, Open-Meteo/CAMS/GeoNames attribution, CPCB AQI note, and a general-not-medical-advice disclaimer. `docs/SUBMISSION.md` maps the brief to routines, indoor guidance, sustainable alternatives, and impact explanations.
- **OBSERVED in source/docs:** `functions/api/advise.ts` is the server advice route; `shared/advice/` handles structured request/plan behavior. The root and submission docs explain the intended sequence and include source/freshness labels.
- **CLAIMED:** AQI and impact numbers are computed from external data and deterministic factors; Gemini explains those facts. The LinkedIn post summarizes this as “code computes, AI interprets.” No model/data call was exercised here.

### AI and authenticity

- **OBSERVED:** The Cloudflare Pages Function comments say it keeps `GEMINI_API_KEY` server-side and builds prompts itself; the client sends structured validated data, not arbitrary prompts. The handler checks that the key exists, then passes request data and timeout/model configuration into `adviseResponse`.
- **OBSERVED:** `shared/advice/groundingGuard.ts` derives allowed numbers from a facts snapshot and flags ungrounded numbers in model text; it covers plan and chat text fields.
- **CLAIMED:** `docs/SECURITY.md` and `docs/TESTING.md` describe schema-constrained output and deterministic fallback. The route and UI were not run to verify every primary-flow condition.

### Security

- **OBSERVED/CLAIMED in docs and route:** `docs/SECURITY.md` specifies POST-only handling, allowed-origin checks, content type, 16 KB input bound, Zod request validation, per-IP/minute and daily limits, a 20-second Gemini timeout, generic upstream errors, output validation, and no-store API responses. The handler source confirms server-side key handling and response mapping.
- **CLAIMED:** same doc describes CSP/HSTS/nosniff headers, localStorage schema validation, sessionStorage BYOK, no third-party runtime scripts, and no exact coordinates in AI requests. These controls were not dynamically security-tested.
- **Prompt-injection treatment:** docs describe a delimited question, fixed system rules, constrained schema/output, and out-of-scope behavior. Effectiveness remains unverified.

### Efficiency

- **CLAIMED:** README/docs describe cache behavior, bounded upstream calls, asset caching, and a compact client bundle. The repository metadata gives size 1,480 KB, but no production bundle, live latency, or cache-hit measurement was reproduced in this study.
- **UNKNOWN:** Independent mobile payload size, cold-start time, cache freshness under data changes, and image/font impact were not measured.

### Testing and CI

- **CLAIMED, not run:** `docs/TESTING.md` documents Vitest, React Testing Library/MSW, Playwright across browser/mobile cases, axe, API validation/rate-limit/provider failure cases, and 80% overall coverage with 90% targets for pure logic. It gives test scenarios, not a reproducible current passing test count.
- **CLAIMED:** the docs describe CI steps for install, lint, typecheck, coverage, build, bundle-size checks, E2E, audit, and gitleaks. Workflow status was not independently audited against the current branch; a public latest run was shown as passed for commit `3bc1dc7`.
- No tests, builds, audits, or third-party scripts were run.

### Accessibility

- **CLAIMED:** testing docs describe axe checks across screens/states, keyboard-only onboarding, live status updates, and mobile journeys; target is zero serious/critical automated issues. No live axe, Lighthouse, screen-reader, or keyboard audit was run.

## Structure, documentation, and Google services

- **Stack — OBSERVED/CLAIMED:** React/Vite/TypeScript client; Cloudflare Pages Functions server; Zod schemas; Tailwind/Radix UI; TanStack Query; Gemini API; Vitest/Playwright. This list is primarily from the project manifest/README/docs and was not reinstalled.
- **Structure — OBSERVED:** `src/` contains the browser app/features, `functions/api/` holds the Pages Function endpoint, `shared/advice/` contains shared AI contracts/guards, and `docs/` contains security, testing, submission, and design notes.
- **Docs map:** `README.md` gives product/setup overview; `docs/SUBMISSION.md` maps requirements and submission artifacts; `docs/SECURITY.md` and `docs/TESTING.md` describe boundaries and verification. The submission guide marks the demo video as pending; this is a repository snapshot, not proof no video exists elsewhere.
- **Google services — OBSERVED/CLAIMED:** Gemini is the generative service. Cloudflare Pages/Functions/KV are hosting/rate-limit components, not Google services; public data sources include Open-Meteo and CAMS, with BigDataCloud geocoding.
- **Licensing:** MIT shown on GitHub.

## Red flags and confidence limits

- The README/docs make extensive coverage, resilience, and live-data claims that were not independently executed; keep them **CLAIMED**.
- A browser BYOK key is intentionally held in sessionStorage and sent directly to Google according to the security document; this is a documented design choice with a larger client exposure surface than server-only keys.
- GitHub `pushed_at` (Dec. 17) conflicts with the latest visible commit timestamp (Nov. 28); record both. The repo's submission guide's Nov. 28 noon deadline also conflicts with the previously captured event deadline.
- No official submission form or leaderboard row directly links to the GitHub account, but the author's public post does; this is why the match is A rather than a name-only inference.