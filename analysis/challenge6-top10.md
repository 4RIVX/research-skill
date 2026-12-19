# Challenge 6 top-ten public-repo and manual-round study

Leaderboard capture: 2026-12-14; public-repo follow-up: 2026-12-19. The logged-in leaderboard was viewed read-only; exact displayed rows/scores are in `data/challenge6_top10.csv`. Scores are recorded as manual-inclusive totals per the user's prior instruction, not as AI-only scores. No Hack2skill form was submitted or edited.

## Repository matches and confidence

| Rank | Leaderboard name | Score | Repo | Grade | Summary |
|---:|---|---:|---|:---:|---|
| 1 | Samudyatha K Bhat | 98.80 | [AirAlly](https://github.com/Samcode-16/AirAlly) | C | Account profile/name and strong brief match; public README/source do not explicitly attribute it to PromptWars Challenge 6. Existing detailed notes: `analysis/Samcode-16__AirAlly.md`. |
| 2 | Bishal Roy | 98.78 | [AirWise](https://github.com/roybishal362/airwise-urban-air-assistant) | A | Public Challenge 6 demo names Bishal, identifies the challenge, and links the repository. Existing code notes: `analysis/roybishal362__airwise-urban-air-assistant.md`. |
| 3 | Thakur Sahil Salaria | 98.77 | [SaafSaans](https://github.com/sahilsalaria811/saafsaans) | C | Public post says “Sahil Salaria” and PromptWars; repo/live demo fit Challenge 6. The leaderboard's “Thakur” name component is not independently matched, so this remains C. |
| 4 | Mohit Kumar | 98.75 | Not found | — | Checked exact name with PromptWars, Challenge 6, AQI/smog and GitHub/LinkedIn; no same-person Challenge 6 repo link. Other-owner air-quality repos excluded. |
| 5 | Arjun krishnan | 98.74 | Not found | — | Exact-name public profile/posts point to other PromptWars challenges; no Challenge 6 repo link found in GitHub/LinkedIn searches. Similar namesakes excluded. |
| 6 | Joe Daniel | 98.73 | [Breathwise](https://github.com/joedanields/Breathwise) | A | Joe Daniel A's public LinkedIn post says he built Breathwise for PromptWars Challenge 6; the profile links to the GitHub owner whose name matches. Repo docs identify the challenge and public live app. Score is the captured leaderboard total, not an AI-only score. |
| 7 | Shivansh Katiyar | 98.70 | [airwise](https://github.com/SK8-infi/airwise) | C | The public GitHub profile identifies SK8-infi as Shivansh Katiyar and lists a matching air-quality assistant. No checked source explicitly ties this repo to PromptWars, so it is only a same-topic candidate. |
| 8 | swarit Sharma | 98.69 | Not found (repo) | — | A public LinkedIn post confirms HawaKhata for PromptWars Virtual, but has no GitHub link; the public GitHub profile lists four unrelated repos. No repo attribution found. |
| 9 | Sara Sinha | 98.67 | Not found (repo) | — | A public LinkedIn post confirms her Challenge 6 air-quality app but does not link a repo. A same-name GitHub profile's old BreatheEasy fork has no PromptWars evidence and was excluded. |
| 10 | Ajit Sharma | 98.66 | Not found | — | Exact-name public results point to PromptWars Challenges 4/5 or ambiguous accounts; no Challenge 6 repo-owner link found in GitHub/LinkedIn searches. |

“Not found” means no qualifying repo was confirmed after exact-name/PromptWars/Challenge 6/topic searches, public-profile checks, and surfaced LinkedIn posts; for Swarit and Sara, event posts exist but contain no repo URL. This does not prove no repository exists. Public profile/repo leads with no event attribution remain C candidates, never A matches.

## Code-level review of the confirmed/candidate top-ten projects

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

### Breathwise — rank 6, repo/event grade A

- **Identity/event — VERIFIED:** GitHub profile `joedanields` displays Joe Daniel A and links with the LinkedIn identity; the Nov. 28 public post says Breathwise was built for PromptWars Challenge 6 and links to the live app. `docs/SUBMISSION.md` names the challenge and repository. Leaderboard “Joe Daniel” is a shortened display of that public name.
- **Alignment — OBSERVED/CLAIMED:** the public app uses a three-step household flow and a source/freshness-labeled live air dashboard; `docs/SUBMISSION.md` maps air data, routines, indoor guidance, sustainable alternatives, and impact explanations to requirements. The author claims deterministic AQI/impact computations and per-person plans.
- **AI — OBSERVED/CLAIMED:** `functions/api/advise.ts` is the primary server endpoint; `shared/advice/` handles prompts, schemas, grounding and provider requests. README/docs describe Gemini plan and Q&A output with deterministic plan fallback. The model path is described as explaining computed facts, not generating AQI/impact numbers.
- **Security — OBSERVED/CLAIMED:** `functions/api/advise.ts` and `docs/SECURITY.md` describe origin checks, JSON/body limits, Zod request/output validation, KV rate limits, upstream timeout, safe errors, CSP/HSTS and gitleaks. Household profiles are stored locally; the BYOK key is held in session storage and sent directly to Google per the security doc. None of these claims were penetration-tested.
- **Efficiency — CLAIMED:** docs describe query/data caching, bounded provider calls, and a compact client bundle; no independent bundle, cold-start, or latency measurement was run here.
- **Testing — CLAIMED:** `docs/SUBMISSION.md` claims coverage around 99% and E2E; `docs/TESTING.md` describes Vitest, Playwright and axe. These numbers were not executed or independently reproduced. The demo video remains marked pending in the public submission guide.
- **Accessibility — CLAIMED/OBSERVED:** README/docs describe semantic UI, keyboard support, responsive pages, and axe/Playwright checks; no live axe/Lighthouse run was done in this phase.
- **Google services — OBSERVED/CLAIMED:** Gemini is the AI provider; Open-Meteo/CAMS and BigDataCloud are used for air/geocoding; Cloudflare Pages/Functions and KV are non-Google hosting/storage.
- **Git history — VERIFIED metadata:** Breathwise has 91 commits on one branch; its root and both cutoff SHAs are recorded in `data/repos.csv`. GitHub API reports created 2026-11-25, `pushed_at` 2026-12-17 and repository size 1,480 KB; the latest commit timestamp is Nov. 28, so pushed-at/latest-commit discrepancy remains. Shivansh's repo has a `main` default branch, but total commits/branches and its deadline SHA were not captured.

### Shivansh Katiyar — rank 7, same-topic candidate grade C

- **Identity — VERIFIED; event attribution UNKNOWN:** public GitHub profile `SK8-infi` displays Shivansh Katiyar. The public README describes a family/winter-smog AI air-quality app, but doesn't name PromptWars/Challenge 6; repository timing and topic fit make it a candidate only.
- **OBSERVED/CLAIMED:** README advertises a live Vercel demo, Gemini structured output, 180 tests, 100% line/branch/function coverage, WCAG 2.2 AAA, and zero SonarJS issues. These badges were not executed or independently measured. The README credits Open-Meteo/CAMS and CPCB breakpoints. Source inspection of `src/compose.ts`, `src/plan/planner.ts`, `src/air/client.ts`, `src/core/config.ts`, `src/http/app.ts`, and `src/http/rate-limit.ts` confirms the Gemini/live-air/fallback/cache wiring and request safeguards; no source-level test execution occurred.
- GitHub API metadata: created 2026-11-25, pushed 2026-12-16, 418 KB, MIT, default branch `main`; no score is attributed to the repo. Rank 7's 98.70 is a leaderboard display only.

## Public manual-round artifacts

- **AirWise:** linked public repository and a public demo video were identified in the prior public-source pass. The video introduces the family-air-quality workflow and connects it to the challenge; its runtime and whether every backend/provider path was live were not verified in this phase.
- **SaafSaans:** the live homepage was opened on 2026-12-14 and its first-screen content/source labels were inspected. A public LinkedIn post links the repo and says PromptWars; a qualifying video link was not found in the checks recorded here.
- **AirAlly:** README, public profile, and code notes were reviewed; a verified public deployed demo or challenge-linked demo video was not found in this phase.
- **Breathwise:** live page opened read-only on 2026-12-19; first-screen snapshot shows a skip link, main landmark, household air dashboard, AI-plan status, Open-Meteo/CAMS/GeoNames credits, CPCB-based AQI note, and “general guidance, not medical advice.” The author's submission guide marks the video pending; no public demo-video URL was confirmed.
- **Shivansh's airwise candidate:** README links to `https://airwise-alpha.vercel.app`; its live first screen was opened read-only and shows household/group inputs, language choice, Open-Meteo/CAMS source and uncertainty disclosure, Gemini language note, and a medical-advice disclaimer. No demo-video URL was confirmed.
- **Swarit HawaKhata:** the post and public profile describe a Cloud Run project and performance claims, but no source repo or demo-video URL was linked from the checked post/profile.
- **Sara Sinha:** the Challenge 6 post describes the UI/features, but no repository or video link appears in the checked post result.
- The ten rows currently resolve to two A-grade links, three C candidates, and five participants with no qualifying repo. Unranked projects are not known to be lower-ranked, so there is no evidence-based top-vs-lower score comparison; do not assign row scores to C repos.

## Patterns and limits

- **OBSERVED across four code-reviewed projects:** a household-level air-quality journey is paired with live/sourced data, a day plan, and impact; AirAlly, AirWise, SaafSaans, and Breathwise docs/source describe deterministic data or impact separately from model wording. This describes selected repo ideas, not a causal score explanation.
- **OBSERVED:** four of five reviewed top-ten matches/candidates have a public page/demo artifact (AirWise, SaafSaans, Breathwise, Shivansh's candidate); AirAlly has strong problem alignment but no public live/video artifact was confirmed here.
- **UNKNOWN:** what separates rank 1 from ranks 2–10; whether the same participant owns AirAlly or SaafSaans; whether Shivansh's repository was submitted; the five remaining participants' repository implementations; manual rubric/weights; and score causes. The public unranked repos are not called “lower-ranked”; no score-linked lower-ranked comparison is supported.
- **No runtime execution:** safe-handling rules were followed; third-party repositories were read-only and no install/build/test scripts were run.