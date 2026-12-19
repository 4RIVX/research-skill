# Brief-to-plan workflow

Start with only the user's Hack2skill link and exact problem statement. Read the page and public event rules read-only; never submit or alter an account. If the brief is inaccessible, ask for its text. Optional preferences are not blockers: use the defaults below and label assumptions.

## `BRIEF.md` template

```markdown
# Challenge brief (frozen)
- Captured at (date/time/time zone):
- Source URL(s):
- Exact problem statement: [paste verbatim]
- Explicit must-haves:
- Explicit constraints / exclusions:
- Official criteria / weights / impact tiers:
- Attempts / attempt-selection policy:
- Submission artifacts / limits / deadlines:
- Manual-round rules:
- Facts verified by browser/page:
- Claims from posts/README:
- Unknown or inaccessible details:
- Assumptions used to proceed:
```

Keep event-specific facts sourced; never inherit a past event's form fields, weights, deadline, or number of attempts. If the page says sign-in is required, use the already authenticated browser only; don't request credentials or change settings.

## Requirement map

Write one row for each atomic requirement; split compound statements so each can be verified.

| ID | Exact brief phrase | User/persona outcome | Observable UI behavior | Data/provenance/freshness | Code path | Demo input | Acceptance test | Evidence label |
|---|---|---|---|---|---|---|---|---|
| R1 | [quote/paraphrase with source] | [outcome] | [visible behavior] | [source/units/uncertainty] | [file/module] | [safe sample] | [test + assertion] | VERIFIED/INFERRED |

For each requirement, either map behavior→code→test or write the reason it is blocked/out of scope. An attractive UI or README paragraph alone does not count as an implementation.

## `PLAN.md` template and three-attempt strategy

Attempts below are a **planning template only**; first verify the live event allows them and what happens to prior attempts. If the policy is unknown, prepare changes locally and do not assume best/latest selection.

| Attempt | Goal | Change boundary | Exit gate |
|---|---|---|---|
| 1 — baseline | One complete, accurate, usable core journey; real model wired if required; honest demo/error states. | No speculative feature expansion. | All blocking requirements linked to UI/code/tests; lint/typecheck/tests/build/a11y/security checks recorded. |
| 2 — weakest evidence | Fix the single weakest verified criterion or high-risk defect. | One focused change; rerun affected tests and all gates. | Diff, evidence, and before/after status recorded. |
| 3 — presentation/reliability | Fix the next highest evidenced issue; verify deployment/video/docs. | Avoid late unrelated refactors. | Public URL, recording, descriptions and README all match deployed commit. |

## Suggested eight-hour budget (not a platform rule)

| Elapsed | Work |
|---|---|
| 0:00–0:35 | Freeze brief/rules, audience, data sources, and unknowns. |
| 0:35–1:10 | Requirement map, acceptance tests, architecture and exclusions. |
| 1:10–3:50 | Build the smallest full user journey and verify real API/model wiring. |
| 3:50–5:00 | Add domain, API-failure, boundary and accessibility tests; harden validation/errors. |
| 5:00–6:00 | Run quality/security/performance checks; fix one critical issue. |
| 6:00–7:00 | Deploy if authorized; verify signed-out, phone, health, API and provider configuration. |
| 7:00–7:40 | Record/edit/caption the video, finalize README/description fields/post draft. |
| 7:40–8:00 | Final reproducibility check, public-repo limits/secrets/history, delivery pack. |

If the event is shorter or has fewer attempts, reduce scope while preserving the complete core flow and safety gates. Never compress required verification into unsupported claims.