# Score calibration: not supported

No score estimator or fitted parameter weights are used in this skill. Captured event pages list parameter names and impact tiers, but do not publish numeric weights or evaluator explanations. Public README/post scorecards are claims unless an evaluator page or screenshot verifies them.

The score target is therefore an aspiration only. Use the checklists to make requirements, implementation, and reproducible evidence easy to inspect; do not infer that a particular stack, line count, test count, or feature will produce a numerical score.

## Evidence boundary

- **VERIFIED:** the captured Virtual pages show six scored dimensions; they do not expose numeric weights.
- **HYPOTHESIS:** clearer requirement mapping, deterministic calculations, boundary validation, accessible UI, and reproducible tests may help a human or automated reviewer assess the project.
- **UNKNOWN:** the evaluator's exact inputs, weighting, thresholds, score variance, and response to implementation changes.
- **RULE:** never derive score rules from user-owned repositories, cross-challenge raw-score comparisons, or unverified claims.