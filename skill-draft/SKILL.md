# PromptWars skill: build from a problem statement

Use this playbook when only the challenge brief is available. It helps produce a focused, reviewable project; it does **not** predict or guarantee a score. Comparisons use only non-user-owned projects with documented same-challenge evidence.

## Workflow

1. **Freeze the inputs.** Copy the exact problem statement and current event rules into `BRIEF.md`; keep tiers, submission requirements, limits, dates, and assumptions separate. Mark evidence `VERIFIED`, `CLAIMED`, `FIT`, or `HYPOTHESIS`. **[USER_DIRECTED WORKFLOW; n=0 score-driver evidence]**
2. **Map requirements before coding.** For every requirement, write a user outcome, visible behavior, implementation path, test/verification, and source or assumption. Do not invent missing requirements. **[USER_DIRECTED WORKFLOW; n=0 score-driver evidence]**
3. **Choose one core flow.** Build one complete user journey first and cover every essential requirement before adding features. **[USER_DIRECTED WORKFLOW; n=0 score-driver evidence]**
4. **Use a practical structure.** See `references/stack-and-structure.md` for a default template; keep pure domain logic separate from UI and provider adapters. Framework choice is not a score claim. **[VERIFIED_PATTERN; n=5 repos show domain separation; score effect UNKNOWN]**
5. **Keep the core flow useful without keys.** Use deterministic behavior and clearly labeled sample data; AI may explain verified facts, but must not invent measurements, prices, dates, or safety-critical decisions. **[VERIFIED_PATTERN; n=5 repos; causal score effect UNKNOWN]**
6. **Create evidence as you build.** Test core calculations, invalid inputs, fallbacks, and one primary workflow; label each check `PASS`, `FAIL`, or `NOT_RUN`. README badges remain claims until reproduced. **[USER_DIRECTED WORKFLOW; n=0 score-driver evidence]**
7. **Recheck current event rules.** Run `skill-draft/scripts/pre-submit-gate.sh <project>` and verify public visibility, size, branches, secrets, submission fields, deadline, and attempts. Captured Virtual rules are historical and event-specific. **[VERIFIED for captured pages; current event must be rechecked]**

## Five-parameter checklists

Use `references/parameter-checklists.md` for the evidence-backed checks and per-rule repo counts. These are engineering patterns, not proven evaluator internals.

## Basic Code Quality habits

Use strict types, small cohesive functions, one clear structure, no dead code, and no generated leftovers. These are user-directed basics, **not conclusions from the repository comparison** (`n=0` repos used to derive them).

## README and submission gates

Use `template/README.md` to map each requirement to implementation and verification. The observed Virtual rules included a public repository, one branch, under 10 MB, and no secret-bearing configuration; recheck the active event. Do not commit credentials, private data, or bot-generated branches.

The gate reports static checks and project commands separately. Third-party code must only be executed in a disposable, secret-free Docker sandbox with network disabled after dependency installation. Do not run project scripts on the host as a shortcut.

## Optional / weak hypotheses

- Use **3–5k nonblank authored lines** as an initial planning budget, then expand only for mapped requirements. This range is not supported as a score predictor: only 4/14 measured local repositories fell in it, and median size was 6,654.5 lines. **[INFERRED; n=14]**
- Prefer TypeScript + React/Vite only when the brief needs a stateful UI; a smaller static app may be more appropriate. The sample contains multiple stacks and no score-separating framework. **[HYPOTHESIS; n=14]**
- Lazy-load noncritical routes and cache provider data only when freshness is visible and measured. **[WEAK; implementation varies across reviewed repos]**
- A richer feature set or larger test count may help reviewability, but neither was shown to cause higher scores. **[UNKNOWN]**
- No authoritative numeric weights or calibrated score estimator are used. Treat any target such as “about 97.78” as an aspiration, not a prediction.