# Submission pack and demo video

Follow the current event's guide first; the length/timing suggestions here are **STANDARD**, not platform requirements. Never submit the form or edit event account fields on the user's behalf.

## Submission artifact checklist

- Public repository at the event-required visibility/size/branch limit; no secrets or bot branches.
- Public deployed URL matching the reviewed commit; see `references/manual-round.md` for private-session/phone/health checks and the outage plan.
- Demo-video URL with correct permissions (test signed out), audible/captioned, and consistent with the final deployed app.
- Deployment-change description: state the deployed commit, what changed, where it is hosted, and what was checked; avoid “fully tested” unless the exact gates were run.
- GenAI-service description: model/provider and server route, what the model does, verified context passed, output validation, failure behavior, and whether a demo/fallback is present. Never claim the model does deterministic calculations or uses live data if it doesn't.
- Original LinkedIn post text/link if required; do not make unsupported score/impact claims or collect other participants' personal details.

Prepare text/URLs for the user to review. The agent may publish/deploy only with explicit authorization and accessible credentials; it never completes the Hack2skill submission.

## Suggested video recipe (90–150 seconds)

Check the event guide for its actual maximum/minimum. A concise recording may follow:

1. **0–8 s:** exact challenge/title and one-sentence user outcome.
2. **8–20 s:** show the real deployed first screen and identify live/demo status.
3. **20–45 s:** enter a safe, fixed example and start the primary flow.
4. **45–90 s:** show the result, data provenance, units, impact explanation, and the next user action.
5. **90–115 s:** show one limitation/failure state or accessibility affordance and explain the actual AI boundary.
6. **115–150 s:** show the public repository/README requirement map and mention what is not supported.

Keep the main result in the first half. Avoid long code walkthroughs, loading screens, repeated navigation, fabricated data, hidden API keys, private dashboards, and claims that were not tested.

## Reproducible capture workflow

1. Pin the deployed commit, environment, deterministic fixture, and viewport. Use a test account or safe sample; never place personal data or a real secret in video input.
2. Create a Playwright script that opens the deployed URL, uses an accessible locator, enters the fixed sample, waits for the real request/result, and records the browser context with Playwright `recordVideo`. Do not mock the model/provider for a clip advertised as live AI; record a clearly labeled demo if no key/provider exists.
3. Run the script against the final deployment and review network/console logs; confirm the public key is not in the page/request URL. Do not record Developer Tools if they could reveal credentials.
4. Rehearse once, record the shortest clear take, verify playback and sound from a signed-out view, then provide captions/subtitles and manually correct names/numbers.
5. Optional voice-over/editing tools must be free/authorized for the use; check terms before uploading media. Use silence or appropriately licensed music rather than uncertain music rights.
6. Save a source script and artifact path/URL, date, viewport, deployed commit, and verification notes. Keep the final video consistent with the live site.

## Description templates

### Deployment-change description

```text
Deployed commit: [short SHA]
Host / public URL: [verified URL]
Change: [actual user-visible feature and route]
Verification: [commands/flows run, date, and result]
Known limitations: [provider/data/accessibility gaps that remain]
```

### GenAI-service description

```text
Model/provider: [actual model and server-side SDK/API]
Primary flow: [UI action → API route → model call → validated result]
Grounding/context: [verified sources/data sent; note any user data]
Validation/privacy: [request/output schema, server-only secret, data retention]
Failure/demo mode: [exact labeled fallback and when it appears]
Limitations: [model/data/coverage limits; no unsupported accuracy claims]
```

## Original LinkedIn post template

Write in your own voice; replace every bracket and delete claims without evidence:

```text
I built [original project name] for [official event/challenge] to help [user] [observable outcome].

The main flow [one real action/result]. It uses [actual data sources] and [actual GenAI service, if any] for [bounded task]; [deterministic calculation/fallback] is clearly labeled. One limitation is [honest limitation].

Try the deployed app: [public URL]
Source and requirement/test map: [public repository]
Demo: [video URL]

#PromptWars #[challenge-specific tag] #[relevant technology]
```

Do not post participant contact details, private screenshots, secret values, unsupported metric/score claims, or copied phrasing.