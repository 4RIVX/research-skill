# Manual-round and presentation playbook

This guidance helps make the submission easy to inspect; it does not predict or guarantee a score.

## What is verified for PromptWars Virtual Challenge 6

- **VERIFIED — logged-in, read-only dashboard, 2026-12-19:** the current Challenge 6 card gives the Urban Air Quality Assistant brief; its initiative notices state GenAI is mandatory, only the top 400 are displayed, and a video is mandatory. `Forms` had no visible fields and `Submissions` said no ongoing rounds / information unavailable; current attempt count and fields were not visible.

- **VERIFIED — earlier logged-in submission-page capture, read-only, 2026-12-12:** the page lists Code Quality, Security, Efficiency, Testing, Accessibility, and Problem Statement Alignment. It showed a maximum of three submissions and fields for a public GitHub repository, deployed project URL, demo-video URL, deployment-change description, GenAI-service description, and LinkedIn-post URL. It required a public repository under 10 MB and said the video may be an unlisted YouTube video or a Drive link with access granted. These form details were not visible in the current 2026-12-19 page view.
- **VERIFIED — same earlier page capture:** the submission history displayed three attempts and a score card for the latest attempt. The page did not state which attempt is used for the final contest ranking. Do not infer best-of-three or latest-of-three from the displayed card.
- **VERIFIED — current initiative notice, 2026-12-19:** video submission is mandatory, the page links to a video guide, and only the top 400 scores display.
- **VERIFIED — official Hack2skill public post, 2026-11-26:** it says final Top 400 rankings and swag credits are determined after manual evaluations once submissions close, and suggests using attempts for a working v1, sharper prompt/recommendations, then UI/README/deployment polish.
- **UNKNOWN:** no public manual-round rubric, parameter weights, impact tiers, or rule for choosing among attempt scores was visible in the account page or the cited post. No seventh parameter was listed in the page’s six-parameter list; this does not prove that no separate manual rubric exists.

The account-page facts are a fresh observation, not a reusable rule for every event. Re-open the current event instructions before each submission and update `BRIEF.md`.

## Live deployment recipe

1. Choose a hosting target that supports the app’s actual runtime. Deploy the production build from the intended commit; set secrets only in the host’s server-side environment. Never put API keys in the browser bundle, repository, screen recording, or deployment description.
2. Make the first view explain the named user problem, the primary action, and whether values are live, sampled, estimated, or unavailable. Include a working no-key/demo path if the provider is optional.
3. Confirm the production URL from a signed-out/private browser session; do not rely on a developer session, localhost, or a deployment preview requiring access.
4. Smoke-test the primary path, one invalid input, one provider failure/fallback, responsive layout, keyboard access, and source/freshness labels. Inspect browser console/network errors and verify there is no leaked secret.
5. Check HTTPS, deployed commit, API health, error behavior, headers/CSP, mobile layout, and that all linked assets load. Re-run the smoke checks after the final deployment and record date/commit.

### Production availability hardening

- **STANDARD:** Set every required production environment variable in the host's secret/config store. Keep model keys server-side; production must fail closed if a required provider key is absent. Never enable the local no-key demo flag on the public deployment.
- **STANDARD:** Expose a minimal, non-sensitive health endpoint and check both the page and health route. Review cold starts, host sleep/quotas, and logs; configure a warm instance or health ping only if the host permits it and doing so does not create deceptive traffic or unexpected cost.
- **STANDARD:** Keep a second deployment path/host ready as a recovery backup. Deploy the same reviewed commit and verify it before relying on it; don't submit an unverified backup URL.
- **INFERRED conservative operating rule:** collect three passing signed-out checks at distinct times/days before using a URL in a submission. Repeated samples in one script run do not count as separate-day evidence. Retain timestamp, URL, commit, status, and health result.
- **STANDARD:** After submission, check the public URL daily until results are announced, and recheck after host/dependency changes. Avoid sending any credentials or personal data in health requests.

Use `python scripts/post-deploy-check.py <url> --samples 2` for bounded GET/status/timing/header checks. It is not a mobile/private-browser test, does not validate provider credentials, and cannot establish multi-day uptime. Manually check the URL in a signed-out private session and on a phone.

### Outage incident checklist

1. Record when the failure began, current URL, host status, deployed commit, and safe error text; do not paste secret values into logs or reports.
2. Check host health/logs, DNS/TLS, health endpoint, environment-variable *presence* (not values), provider status/quota, and whether a deployment or free-tier sleep caused the outage.
3. If safe, roll back to the last verified commit or switch to the already-tested backup. Preserve the same truthful demo/AI labels; never replace the failed model with undisclosed canned output.
4. Re-run signed-out page/API, mobile, accessibility, and security checks; update the user and submission materials with the actual recovered URL/commit.
5. If the official submission window is affected, ask the user to decide whether to update the platform entry. The agent must not submit or edit it.

### Post-deploy checklist

- [ ] Public URL loads without sign-in and the URL is the one submitted.
- [ ] First screen states the challenge-specific user/outcome and offers the main action.
- [ ] Primary journey completes with demo data and with live providers when configured.
- [ ] Demo, estimated, stale, and live values are labeled and have provenance/freshness.
- [ ] Invalid inputs, timeouts, rate limits, and provider failures have safe, usable responses.
- [ ] No browser console errors, broken assets, exposed keys, or unintended personal data.
- [ ] Keyboard and mobile flows work; focus, status messages, and contrast are legible.
- [ ] Production build/commit, API health, HTTPS, security headers, and CSP are checked.
- [ ] The public GitHub repository meets the event size/visibility rule and contains no secrets.

## Submission descriptions

### Deployment-change description

Use the platform’s deployment-change field to name what changed between this deployed version and the prior attempt. State the deployed commit/version, user-visible changes, the most relevant requirement(s), and the checks actually run. Mention any known limitation. Keep it factual and within the displayed field limit; do not say “fixed” or “verified” unless you can point to evidence. If nothing changed, say so plainly rather than inventing a change.

### GenAI-service description

Name each actual provider/model and the exact task it performs. Describe what user/context data is sent, where the call runs (server or browser), how inputs and outputs are bounded/validated, what deterministic code computes, and what happens with no key, a timeout, or malformed output. State when no GenAI service is used. Do not claim grounding, privacy, or safety behavior that was not implemented and checked.

## Demo video recipe

No official duration limit was visible in the reviewed Challenge 6 form. **INFERRED recommendation:** aim for about 2–3 minutes so the main user flow and evidence fit without rushing; this is advice, not a rule or a measured score factor. The official page says the video is mandatory and the account form accepts an unlisted YouTube link or an accessible Drive link.

### Script structure

1. **0:00–0:15 — problem and user:** identify the specific brief and who needs help.
2. **0:15–0:35 — first screen:** show the live app, primary action, and data/demo labels before architecture slides.
3. **0:35–1:20 — complete journey:** enter a realistic, non-sensitive example and show the user-visible result and direct impact.
4. **1:20–1:50 — trust:** show data source/freshness, deterministic calculation, where GenAI is used, and one fallback/limitation.
5. **1:50–2:20 — quality:** show a keyboard/mobile/accessibility or error state and summarize tests actually run.
6. **2:20–2:40 — handoff:** show the live URL and public repository/README; invite the reviewer to try the same path.

### Recording workflow

- Use a clean browser profile and a preloaded, deterministic demo case; hide account data, API keys, private dashboards, and irrelevant notifications.
- Record the deployed build at a readable desktop resolution, then briefly show a narrow/mobile viewport if it matters. Use a visible cursor and readable zoom; narrate actions and wait for each result.
- Make one honest continuous walk-through or clearly disclose edits. Do not fake live data, hide failures, or show a different build from the submitted URL.
- Add captions (human-reviewed subtitles or a corrected caption file), check names/numbers/timing, and ensure the video remains playable without sound. Verify the chosen unlisted/Drive permissions from a signed-out view.
- For a reproducible capture, add a Playwright scenario with a fixed demo input and deterministic expected result; use Playwright's `recordVideo` context option or a screen recorder while the scenario is replayed. Keep the script and capture tied to the deployed commit, then review the video manually before publishing.
- Optional voice-over and assembly may use free tools, but confirm current license/redistribution terms. Use only music with a license that permits the intended public upload; attribution alone does not grant music rights. Silence is preferable to uncertain licensing.

## LinkedIn post template

Write a new post in your own words; replace every bracket and omit any claim you cannot prove:

> I built **[project]** for **PromptWars [challenge]** to help **[user]** with **[specific problem]**. The live demo lets you **[one concrete action/result]**. It uses **[data source and freshness / labeled demo data]**; **[AI provider]** is used for **[bounded task]**, while **[deterministic module]** handles **[calculation/decision]**. I tested **[actual checks and results]**. Try it: **[live URL]** · Code: **[public repo URL]** · Walkthrough: **[video URL]**. Known limitation: **[plain limitation]**. #PromptWars #BuildWithAI #GoogleForDevelopers

Use the participant’s own language, do not paste another entrant’s post, and verify all three links are public.

## First-screen and README recipe

### App first screen

- Name the specific problem and the intended user in the main heading/subheading.
- Put the main task/action and one representative result above the fold; include a realistic sample path when live data/API keys are unavailable.
- Show source, timestamp/freshness, units, uncertainty, and whether a value is measured, estimated, or sample data.
- Make the most important next step obvious; avoid a generic chat box as the only evidence of alignment.

### README first screen

- Start with project name, the user outcome, challenge identifier, and public live/repo/video links.
- Add one original screenshot or short GIF only if it is current, licensed, accessible, and representative; do not reuse another repo’s visuals.
- Put the brief-to-feature/code/test map near the beginning, followed by setup/no-key demo steps and actual verification evidence.
- Keep limitations, data provenance, AI boundaries, and security notes findable. Never publish fake badges, unsupported metrics, or copied prose.

## Originality check

Run the bundled scanner against local copies of the public reference repos you are authorized to inspect:

```text
python scripts/originality-check.py <new-project> --reference-root <public-reference-repos>
```

It reads source-code files only, skips common generated/vendor folders and Markdown, and reports file-pair token-shingle Jaccard overlap. Review every high-overlap pair manually; framework boilerplate, generated files, common algorithms, and standard test scaffolding can produce false positives. A low score is not proof of originality, and a high score is not a plagiarism finding.

Stay distinct: design from the brief and your own requirements map; write fresh domain logic, names, UI copy, README, tests, and assets; preserve licenses/attributions for dependencies and externally sourced facts; explain any borrowed standards or data. Do not copy code, text, visual assets, prompts, or a repo’s distinctive layout. The checker performs no network access and does not copy or execute either project.

## Evidence boundary

`OBSERVED` means source/page content was inspected; `CLAIMED` means a README, post, or video says it; `STANDARD` is general practice; `INFERRED` is advice drawn from limited examples; `UNKNOWN` means not established. The three reviewed top-three candidate repos share a household-centered air-quality flow and direct impact framing, but seven of the ten leaderboard names had no qualifying repo located. This small, incomplete sample cannot show what separates ranks or what the manual evaluator rewards.