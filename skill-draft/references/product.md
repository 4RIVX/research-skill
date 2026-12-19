# Product framing

This is a small method for turning an exact challenge brief into one useful user story—not permission to invent requirements.

## Persona and outcome

1. Name the user stated or directly implied by the brief. If multiple audiences appear, select the primary one and explicitly support others only where core behavior remains coherent.
2. Write an outcome sentence: **For [user], [product] helps [do what] using [relevant input/source], so they can [observable outcome].**
3. Identify the user's first question/action, the result that changes their next decision, and the evidence they need to trust the result.
4. Separate known facts, derived estimates, AI-generated language, and unavailable data in the UI and requirement map.

## Product story

Use the sequence **context → action → evidence-backed result → next step → limitation**. The first screen should demonstrate the challenge-specific action, not lead with a generic company slogan or empty chatbot. On the result screen, answer: “What should I do next?”, “Why?”, “What facts support this?”, and “What is uncertain?”

## Scope decisions

- Build one complete journey before adding secondary routes, dashboards, accounts, or integrations.
- Prioritize explicit user outcomes and safety constraints over novelty.
- Use one real data source per necessary data type and show provenance, units, and freshness.
- Use AI only for tasks requiring interpretation or language; keep trusted numeric/domain facts deterministic and testable.
- Define exclusions (e.g. medical diagnosis, emergency advice, unsupported locations) visibly and keep them aligned with the brief.
- Do not use fake live data or present a demo as a live measurement. Mark sample scenarios as sample.

## Value proposition review

Before implementation, ask:

- Can a first-time user identify the intended user and problem in five seconds?
- Can they complete the primary task without reading a long tutorial?
- Does the outcome include at least one piece of brief-specific evidence, not just generated prose?
- Can they tell whether a value is live, stale, modeled, estimated, or demo?
- Does the app state a safe next action when data/model access fails?

These are **STANDARD** product checks, not proven score predictors.