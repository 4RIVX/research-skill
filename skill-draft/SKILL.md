---
name: promptwars-97
description: Use when given a PromptWars problem statement to build a focused repo targeting the top of the leaderboard: 100 on Alignment, Security, Efficiency, Testing, and Accessibility, Code Quality as high as the evaluator allows, and a strong manual round. This is an ambition, not a score prediction or guarantee.
---

# PromptWars 97 skill

Goal: reach the top of the leaderboard with 100 on Alignment, Security, Efficiency, Testing, and Accessibility, Code Quality as high as the evaluator allows, and a strong manual round. This is an ambition, not a prediction: weights, evaluator behavior, and score causes are unknown. Reuse practices, never code, README prose, or assets.

Tags: `OBSERVED` (source, not runtime proof), `CLAIMED` (README/post), `STANDARD`, `INFERRED`, `UNKNOWN`. Recurring practices remain `MUST`; score effects are unknown. Sources/limits: `references/evidence-and-caveats.md`.

## Fixed workflow

1. **Freeze brief/rules.** Treat the problem statement alone as enough to start; follow `references/problem-statement-only.md`. Save the exact brief and any verifiable criteria, deadlines, attempts, form fields, limits, and manual-round rules to `BRIEF.md`; cite sources and mark inaccessible details `UNKNOWN`. **Done:** requirements are separated from assumptions and work can proceed without waiting on optional preferences.
2. **Map requirements.** Break the brief into atomic rows: persona/outcome, UI, data/provenance, code path, demo, acceptance test, proof. **Done:** every requirement maps to behavior, code, and verification or a stated blocker.
3. **Choose scope/stack.** Select one persona and smallest complete journey; preserve must-haves, list exclusions, use a familiar locked stack, and separate domain/UI/API/provider. **Done:** one end-to-end flow is scoped.
4. **Adapt `template/`.** Rename app, routes, map, demo, docs, and tests; retain strict types, server-only secrets, schemas, headers, rate limits, and no-key mode. **Done:** no generic placeholder masquerades as challenge behavior.
5. **Build core flow.** Implement deterministic behavior first; show problem, action, labeled demo. AI may explain verified inputs, not decide safety-critical or trusted numeric facts. **Done:** flow works without keys and labels demo/measured/estimated/unavailable data.
6. **Apply recipes.** Use all six `references/recipes-*.md` checklists. **Done:** each item has code + verification, or a reason it does not apply.
7. **Prepare the manual round.** Follow `references/manual-round.md`: deploy and verify the live app, write honest change/GenAI descriptions, record a concise accessible demo video, prepare an original LinkedIn post, and run the similarity check against authorized public reference repos. **Done:** every required artifact is reachable, accurate, and distinct; no unsupported quality claims remain.
8. **Run gates in secret-free Docker.** Install with network; then lint, typecheck, tests/coverage, axe browser test, build, and audit. Disable network after install except for required audit/provider stubs. **Done:** dated `PASS`/`FAIL`/`NOT_RUN` for each; fix or explain failures.
9. **Pre-submit gate.** Run `python <skill-folder>/scripts/pre-submit-gate.py <project>`; check one branch, public repo, <10 MB, no bot branches/secrets in worktree or history; recheck current event rules. **Done:** all applicable checks pass; local-only is not a remote check.
10. **Attempts.** Attempt 1 is the complete baseline. Follow the verified event policy thereafter; change one thing at a time to address the weakest evidenced parameter, or a verified high-risk defect when sub-scores are unavailable, then rerun gates. **Done:** each attempt has immutable evidence; never assume best/latest selection.

## Core MUSTs

- **Traceability — OBSERVED ≥5:** README requirement-to-feature/code/test maps. Specific first screen/demo and boundary states are `STANDARD`, not repeated-pattern claims.
- **Reliable boundaries — OBSERVED ≥5 collectively:** validation, server-side providers, fallback/errors recur; strict schemas, bounded output, safe envelopes are `STANDARD` where implementations vary.
- **Domain truth — OBSERVED ≥6:** deterministic logic/tests separated from UI/model. Label source, units, uncertainty, freshness (`STANDARD`).
- **Testing — OBSERVED ≥6:** deterministic domain suites. Add API negative/failure and primary user-flow/axe tests (`STANDARD`).
- **Accessibility — OBSERVED ≥5 + STANDARD:** landmarks, labels, focus, live status, reduced motion, axe; aim 44×44px targets where practical.
- **Efficiency — OBSERVED in several, not a score separator:** measure output; split/cache only for measured gains and visible freshness.
- **Basic Code Quality — USER_DIRECTED:** strict types, short cohesive functions, one clear structure, no dead code or generated leftovers.

## Score discipline

No evidence shows that larger repositories, more tests by themselves, or a specific caching/splitting pattern raises scores. Build the smallest complete, polished journey; add features and tests for requirements and risk, and optimize only against measurements. Do not treat the leaderboard goal as a formula or guarantee.

## Submission definition

Before delivery, tick `references/definition-of-done.md` and `references/self-audit.md`. Avoid copied docs/code, unsupported claims, client keys, unbounded inputs, raw model HTML/errors, fake live data, color-only status, and unmeasured optimization.

Use only this folder's `references/`, `scripts/`, and `template/`. Repo observations do not prove evaluator behavior or score causality.