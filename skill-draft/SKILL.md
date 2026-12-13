---
name: promptwars-97
description: Use when given a PromptWars problem statement to build a focused repo targeting an aspirational score of about 97.78 (about 90 Code Quality and 100 on the other five parameters); not a score prediction or guarantee.
---

# PromptWars 97 skill

Goal profile: ~97.78 total (about 90 Code Quality, 100 on the other five); aspirational only because weights, causes, and a calibrated predictor are unknown. Reuse recurring practices; never copy code, README prose, or assets.

Tags: `OBSERVED` (source, not runtime proof), `CLAIMED` (README/post), `STANDARD`, `INFERRED`, `UNKNOWN`. Recurring practices remain `MUST`; score effects are unknown. Sources/limits: `references/evidence-and-caveats.md`.

## Fixed workflow

1. **Freeze brief/rules.** Save exact brief, criteria/tiers, deadline, attempts/selection, form fields, limits, and submission requirements to `BRIEF.md`; source-tag each fact and mark gaps `UNKNOWN`. **Done:** all rules/unknowns are recorded.
2. **Map requirements.** Break the brief into atomic rows: persona/outcome, UI, data/provenance, code path, demo, acceptance test, proof. **Done:** every requirement maps to behavior, code, and verification or a stated blocker.
3. **Choose scope/stack.** Select one persona and smallest complete journey; preserve must-haves, list exclusions, use a familiar locked stack, and separate domain/UI/API/provider. **Done:** one end-to-end flow is scoped.
4. **Adapt `template/`.** Rename app, routes, map, demo, docs, and tests; retain strict types, server-only secrets, schemas, headers, rate limits, and no-key mode. **Done:** no generic placeholder masquerades as challenge behavior.
5. **Build core flow.** Implement deterministic behavior first; show problem, action, labeled demo. AI may explain verified inputs, not decide safety-critical or trusted numeric facts. **Done:** flow works without keys and labels demo/measured/estimated/unavailable data.
6. **Apply recipes.** Use all six `references/recipes-*.md` checklists. **Done:** each item has code + verification, or a reason it does not apply.
7. **Run gates in secret-free Docker.** Install with network; then lint, typecheck, tests/coverage, axe browser test, build, and audit. Disable network after install except for required audit/provider stubs. **Done:** dated `PASS`/`FAIL`/`NOT_RUN` for each; fix or explain failures.
8. **Pre-submit gate.** Run `python <skill-folder>/scripts/pre-submit-gate.py <project>`; check one branch, public repo, <10 MB, no bot branches/secrets in worktree or history; recheck current event rules. **Done:** all applicable checks pass; local-only is not a remote check.
9. **Attempts.** Attempt 1 is the baseline. Follow event policy thereafter; change only the weakest scored parameter and rerun gates. **Done:** each attempt has immutable evidence; never assume best/latest selection.

## Core MUSTs

- **Traceability — OBSERVED ≥5:** README requirement-to-feature/code/test maps. Specific first screen/demo and boundary states are `STANDARD`, not repeated-pattern claims.
- **Reliable boundaries — OBSERVED ≥5 collectively:** validation, server-side providers, fallback/errors recur; strict schemas, bounded output, safe envelopes are `STANDARD` where implementations vary.
- **Domain truth — OBSERVED ≥6:** deterministic logic/tests separated from UI/model. Label source, units, uncertainty, freshness (`STANDARD`).
- **Testing — OBSERVED ≥6:** deterministic domain suites. Add API negative/failure and primary user-flow/axe tests (`STANDARD`).
- **Accessibility — OBSERVED ≥5 + STANDARD:** landmarks, labels, focus, live status, reduced motion, axe; aim 44×44px targets where practical.
- **Efficiency — OBSERVED in several, not a score separator:** measure output; split/cache only for measured gains and visible freshness.
- **Basic Code Quality — USER_DIRECTED:** strict types, short cohesive functions, one clear structure, no dead code or generated leftovers.

## Submission definition

Before delivery, tick `references/definition-of-done.md`. Avoid copied docs/code, unsupported claims, client keys, unbounded inputs, raw model HTML/errors, fake live data, color-only status, and unmeasured optimization.

Use only this folder's `references/`, `scripts/`, and `template/`. Repo observations do not prove evaluator behavior or score causality.