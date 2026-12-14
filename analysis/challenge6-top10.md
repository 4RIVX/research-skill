# Challenge 6 top-ten public-repo and manual-round study

Capture date: 2026-12-14. The logged-in leaderboard was viewed read-only; exact displayed rows/scores are in `data/challenge6_top10.csv`. Scores are recorded as manual-inclusive totals per the user's prior instruction, not as AI-only scores. No Hack2skill form was submitted or edited.

## Repository matches and confidence

| Rank | Leaderboard name | Score | Repo | Grade | Summary |
|---:|---|---:|---|:---:|---|
| 1 | Samudyatha K Bhat | 98.80 | [AirAlly](https://github.com/Samcode-16/AirAlly) | C | Account profile/name and strong brief match; public README/source do not explicitly attribute it to PromptWars Challenge 6. Existing detailed notes: `analysis/Samcode-16__AirAlly.md`. |
| 2 | Bishal Roy | 98.78 | [AirWise](https://github.com/roybishal362/airwise-urban-air-assistant) | A | Public Challenge 6 demo names Bishal, identifies the challenge, and links the repository. Existing code notes: `analysis/roybishal362__airwise-urban-air-assistant.md`. |
| 3 | Thakur Sahil Salaria | 98.77 | [SaafSaans](https://github.com/sahilsalaria811/saafsaans) | C | Public post says “Sahil Salaria” and PromptWars; repo/live demo fit Challenge 6. The leaderboard's “Thakur” name component is not independently matched, so this remains C. |
| 4 | Mohit Kumar | 98.75 | Not found | — | Public name/topic searches did not link a qualifying Challenge 6 repository to this participant. Air-quality results from other owners were excluded. |
| 5 | Arjun krishnan | 98.74 | Not found | — | Public name/topic searches did not establish a repo-owner match; similar projects and namesakes were excluded. |
| 6 | Joe Daniel | 98.73 | Not found | — | Public name/topic searches did not establish a repo-owner match; same-name results were ambiguous. |
| 7 | Shivansh Katiyar | 98.70 | Not found | — | A same-name profile was checked, but no matching Challenge 6 air-quality repo was identified. PromptWars repos under unrelated owners were excluded. |
| 8 | swarit Sharma | 98.69 | Not found | — | Searches did not surface a qualifying Challenge 6 repository; a different-challenge social clue was not reused. |
| 9 | Sara Sinha | 98.67 | Not found | — | Public participation evidence and a same-name profile were not enough to connect a Challenge 6 repository. |
| 10 | Ajit Sharma | 98.66 | Not found | — | Searches returned ambiguous or different-challenge references, not a qualifying Challenge 6 repo-owner link. |

“Not found” means no qualifying public repo was confirmed by the recorded exact-name + PromptWars/Challenge 6 + topic searches and profile/post cross-checks; it does not establish that no repository exists. Candidate repo links, confidence, video/demo URLs, and per-name notes are retained in the CSV.

## Code-level review of the three qualifying candidates

Evidence labels: **OBSERVED** = source/page/file structure was inspected; **CLAIMED** = README/post/video assertion not independently run; **INFERRED** = cautious synthesis. No third-party code was installed or executed for this phase.

### AirAlly — rank 1, repo/event grade C

- **Alignment — OBSERVED/CLAIMED:** Next.js App Router, React, TypeScript, and Zod; the README describes a family-centered smog plan, live air data, indoor-air steps, sustainable swaps, and impact explanations. `app/page.tsx`, `components/PlanView.tsx`, `lib/air.ts`, and `lib/profile.ts` form the visible data and UI path. The identity link to Samudyatha is strong, but the README does not say PromptWars.
- **Security — OBSERVED/CLAIMED:** `app/api/plan/route.ts`, `lib/profile.ts`, `lib/prompt.ts`, and `lib/rate-limit.ts` bound/validate request context, constrain model output, and keep provider handling server-side. The existing analysis notes document provider timeouts and a per-IP limiter; these were not runtime-tested here. The README reports response security headers; no `SECURITY.md` was found in the prior inventory.
- **Efficiency — CLAIMED/UNKNOWN:** README claims a small repository and provider failover. Cache duration, lazy loading, final bundle size, and performance were not measured in this phase.
- **Testing — OBSERVED/CLAIMED:** test files include `tests/air.test.ts`, `tests/routes.test.ts`, and `tests/accessibility.test.ts`; the README describes test/check scripts but gives no reproducible test count or coverage floor. No test command was run in Phase 6.
- **Accessibility — OBSERVED/CLAIMED:** an accessibility test file and keyboard-operated UI are present in existing source notes; no live axe/Lighthouse result or complete manual audit was established.
- **Google services — OBSERVED:** README/source notes identify Google Gemini as one provider; Kimi and Groq are alternate providers, and Open-Meteo supplies air/weather data. The model chain is not proof of evaluation credit.

### AirWise — rank 2, repo/event grade A

- **Alignment — OBSERVED/CLAIMED:** the repository separates the deterministic AQI calculator (`src/domain/aqi/calculator.ts`) from the assistant and uses a source/freshness-aware dashboard. `public/index.html` provides a challenge-specific entry point. The public demo video identifies Bishal, Challenge 6, and the linked repository.
- **Security — OBSERVED in prior code review:** `src/http/schemas.ts`, `src/http/middleware/requestGuards.ts`, and `src/http/middleware/security.ts` are the validation/request-boundary/security layers; `src/services/assistant/llm.ts` and `src/services/assistant/prompt.ts` contain model logic. The README describes request guards and security controls. Do not treat documentation claims as a fresh penetration test.
- **Efficiency — OBSERVED/CLAIMED:** `src/services/cache.ts` contains the cache layer. README's compressed bundle figure is a claim, not a measurement in this phase; no new performance trace was run.
- **Testing — CLAIMED:** README says 410 tests and coverage controls; these figures were not reproduced. Existing source inventory includes unit/API and browser tests plus CI configuration.
- **Accessibility — CLAIMED:** README and video describe accessibility checks; axe/Lighthouse results were not rerun here.
- **Google services — OBSERVED/CLAIMED:** the project uses Gemini for bounded assistant text and public environmental data services; exact live provider status was not tested.

### SaafSaans — rank 3, repo/event grade C

- **Alignment — OBSERVED:** the live homepage at `https://saaf-saans.netlify.app/` opens with “Know your air. Breathe easier,” describes live air quality and family planning, labels the Open-Meteo (CAMS) source and local update time, and leads to forecast, family plan, and impact sections. The page has a skip link and main landmark. The GitHub root lists `PROBLEM_ALIGNMENT.md` and separate domain docs.
- **Security — OBSERVED/CLAIMED:** `lib/plan.ts` caps output fields and list lengths, cleans text, and rejects incomplete plans; the direct `lib/http.ts` source shows per-client sliding-window limits, same-origin write checks, generic 500 messages, and a 10,000-character post-read body guard. README/docs claim server-only keys, CSP/headers, and audit/CodeQL. **Code-review caveat:** the `MAX_BODY_BYTES` check compares `raw.length` after reading/decoding the entire request, so the variable name overstates a byte-accurate pre-read limit; no attack testing was run.
- **Efficiency — CLAIMED (repository docs):** `EFFICIENCY.md` reports a prerendered page, parallel upstream calls, 8-second timeout/one retry, memory/CDN caching with stale fallback, optimized WebP, and a 295 KB compressed JavaScript payload; it reports Lighthouse Performance 90 and mobile timing metrics. These are author-reported measurements, not independently reproduced here.
- **Testing — CLAIMED:** `TESTING.md` reports 221 tests across 21 files, line coverage 97.1%, and enforced CI floors; it lists valid/bad-input, timeout, 4xx/5xx, provider-failure, no-key, malformed-model-output, rate-limit, CSRF, full-page journey, and axe cases. The root includes `tests/`, `vitest.config.mts`, and CI. No third-party code or test command was run.
- **Accessibility — OBSERVED on the live page / CLAIMED in repository docs:** the page exposes a skip link, named navigation, semantic regions, labeled forecast slider, live status, and a table alternative. `ACCESSIBILITY.md` claims WCAG 2.2 AA, zero violations across 22 Chromium scans, Lighthouse Accessibility 100, keyboard coverage, reduced motion, and 44px targets. Those audit numbers were not rerun here.
- **Google services — OBSERVED/CLAIMED:** README names Gemini for structured plan/chat output, Google Air Quality API and Geocoding when a Maps key is configured, with Open-Meteo/OSM fallbacks. The live footer says “Built with Gemini on Google Cloud”; actual provider-key configuration was not inspected.

## Public manual-round artifacts

- **AirWise:** linked public repository and a public demo video were identified in the prior public-source pass. The video introduces the family-air-quality workflow and connects it to the challenge; its runtime and whether every backend/provider path was live were not verified in this phase.
- **SaafSaans:** the live homepage was opened on 2026-12-14 and its first-screen content/source labels were inspected. A public LinkedIn post links the repo and says PromptWars; a qualifying video link was not found in the checks recorded here.
- **AirAlly:** README, public profile, and code notes were reviewed; a verified public deployed demo or challenge-linked demo video was not found in this phase.
- **Leaderboard ranks 4–10:** no identity-qualified repo/demo/video set was confirmed, so a top-vs-lower manual-artifact comparison is not possible.

## Patterns and limits

- **OBSERVED in 3/3 reviewed candidate projects:** a household-level air-quality journey is paired with explicit data, a day plan, and impact. AirAlly and AirWise source notes, plus SaafSaans's README and `lib/rulesPlan.ts`, separate deterministic data/impact/fallback logic from model wording. This describes three selected repos, not a causal explanation for ranks.
- **OBSERVED in 2/3 public examples:** an accessible live product/demo is available (AirWise material and SaafSaans live page). AirAlly has strong problem alignment but no public live/video artifact was confirmed here.
- **UNKNOWN:** what separates rank 1 from ranks 2–10, whether the same person owns the SaafSaans repo, the seven unmatched participants' actual implementations, the manual evaluator's rubric/weights, and the cause of the displayed totals. There is no evidence-based “lower-ranked repos lack X” comparison because qualifying lower-ranked repos were not identified.
- **No runtime execution:** safe-handling rules were followed; third-party repositories were read-only and no install/build/test scripts were run.