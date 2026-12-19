# Starting from only a problem statement

Use this protocol when the exact challenge statement is the only user-provided input. A Hack2skill link is helpful but optional. The brief is sufficient to begin building; missing event details are tracked, not treated as a reason to stall. For concrete first-repo commands, use [the fresh-project runbook](new-project-start.md).

## Intake

1. Preserve the exact statement in `BRIEF.md`, with its source and capture date if known.
2. Extract atomic requirements: intended user, situation, desired outcome, required capabilities, constraints, data needs, and explicit exclusions. Mark each item `STATED`, `INTERPRETATION`, or `UNKNOWN`.
3. If public browsing is available, check the official challenge page for rules that can change the implementation or submission. Record the URL and date. Do not sign in, register, submit, or change account state. If unavailable, record `NOT_CHECKED` and continue.
4. Create `requirements-to-tests.md`: for each requirement, connect user-visible behavior, implementation area, demo input, acceptance test, and evidence. Use the smallest complete user journey; put assumptions and deferred features in `ASSUMPTIONS.md`.

## Safe defaults when details are missing

- Prefer a familiar, small stack and a single end-to-end flow; record why it was chosen and keep decisions reversible.
- Keep domain decisions deterministic and testable. If the brief requires GenAI, wire the primary UI flow to a real server-side model in production; keep the no-key demo local/test-only and validate all model output.
- Use synthetic demo data only when clearly labeled. Do not imply it is live, sourced, or representative.
- Do not deploy, publish, spend money, use credentials, contact people, or submit/register for an event unless the user explicitly authorizes that action.
- Treat scoring weights, evaluator behavior, attempt-selection policy, and unavailable rules as `UNKNOWN`. Never infer a score from repository patterns.
- For health, legal, financial, safety, or other high-impact topics, avoid unsupported advice; provide provenance, uncertainty, safe escalation paths, and an appropriately narrow scope.

## Clarification gate

Do not ask about optional preferences: choose a conventional, low-risk default and document it. Ask only when a missing fact prevents a safe or authorized action, or when two plausible interpretations would produce materially different and hard-to-reverse outcomes. Otherwise choose the lower-risk interpretation, state it in `ASSUMPTIONS.md`, and keep moving.

Before calling a requirement complete, verify the behavior and its test. Label implementation reasoning as an interpretation, not an official rule. Report blockers and `NOT_CHECKED` items plainly; do not fill gaps with invented facts, claims, or score guarantees.