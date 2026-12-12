# PromptWars project quality skill

Use this playbook when starting or refining a PromptWars submission. It consolidates the relevant research in this repository; no separate `ai-evaluated-hackathon-repo` source is present here to merge.

## Workflow

1. **Extract the brief and current event rules.** Write every requirement as a user outcome and a testable acceptance criterion. Capture event-specific criteria, impact tiers, submission limits, attempt-selection rule, repository size/branch rules, and required links. Mark facts `VERIFIED`, source statements `CLAIMED`, statistical fits `FIT`, and reasoning `INFERRED`. **[VERIFIED: Virtual Challenge 5/6 captures; FIT: `references/weights-and-loss-ledger.md`]**
2. **Build the smallest complete product.** Map each requirement to a screen, behavior, code location, and test before adding infrastructure. Keep the primary user workflow usable without an API key; use a deterministic demo/fallback and never put provider secrets in browser code. **[WEAK: repository README/code observations; not a score-causality claim]**
3. **Make quality evidence discoverable.** Keep modules small and typed, validate inputs and model outputs, centralize errors, test expected and failure paths, check keyboard/screen-reader behavior, and document limitations and decisions. **[WEAK: comparative repository observations; see `references/cq-drivers.md`]**
4. **Measure and review before submission.** Run `tools/measure.sh <repo>` for reproducible static inventory. In a disposable, secret-free sandbox, install dependencies with lifecycle scripts disabled, disable network, then run lint, typecheck, unit/integration tests, coverage, build, and available security/a11y checks. Do not equate README claims with test results. **[VERIFIED: safety policy from the project plan; check-list: `references/parameter-checklists.md`]**
5. **Submit evidence, not promises.** The README should include a requirement-to-evidence table with exact file/test/command references, real setup instructions, demo mode, Google-service usage, known limitations, and current metrics with dates. Verify the public repo, branch count, size, demo, and event-specific submission fields. **[VERIFIED: Virtual event capture; event-specific applicability must be checked]**

## Gates

- **Brief gate:** every required outcome has a visible implementation and a test or explicit, justified non-test validation. **[WEAK]**
- **Safety gate:** no secrets in history or client bundle; validated input/output; safe errors; legal/health disclaimers where relevant. **[WEAK]**
- **Quality gate:** lint/typecheck/tests/coverage/build/audit and accessibility checks are recorded as pass, fail, or not run with a reason; the gate script refuses arbitrary project execution outside an explicitly prepared sandbox. **[VERIFIED: design/safety requirement; not evaluator feedback]**
- **Evidence gate:** README claims match measured output; no copied README/code or fabricated metrics; event requirements are checked against the current event, not inherited from another edition. **[VERIFIED: project evidence rules]**

The score estimator is only a `FIT`-weighted diagnostic, not a predictor or a substitute for the platform evaluator. Held-out error is materially larger than fit error; see the ledger before using its output.