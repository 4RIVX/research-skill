# Pitfalls and evidence discipline

- **Do not treat correlation or fitted weights as official rubric.** The approximate weight fit has reported held-out error 0.24. **[FIT]**
- **Do not compare scores across different challenges/editions as if calibrated identically.** The available rubric pages and the three scored owner submissions cover different verticals/events. **[VERIFIED context; comparison constraint]**
- **Do not assume more lines, tests, commits, CI, or a more elaborate architecture causes a higher Code Quality score.** The user's attempts show CQ unchanged through major diffs, but do not expose evaluator rationale. **[VERIFIED observation; cause UNKNOWN]**
- **Do not reuse participant-post sub-scores as platform-verified facts.** The three Exclusive legal scorecards are claimed. **[CLAIMED]**
- **Do not attribute repos from a similar name or topic alone.** Require a direct author link, profile match, README attribution, submission page, or commit/credit evidence. **[VERIFIED project evidence policy]**
- **Do not copy code, README text, or metrics from analyzed repos.** Extract patterns, then independently implement and cite evidence. **[VERIFIED project plan rule]**
- **Do not run third-party scripts on the host.** Inspect package scripts first; install with lifecycle scripts disabled in a disposable sandbox, then disable network before tests/builds. Do not provide API keys or personal credentials. **[VERIFIED project plan rule]**
- **Don't overclaim evaluation:** `NOT_RUN` is not pass; test-file count is not test count; README badges and coverage claims remain `CLAIMED` until reproduced. **[VERIFIED evidence policy]**