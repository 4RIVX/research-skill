# Pitfalls and evidence discipline

- Do not infer official weights or promise a numerical score; captured pages show dimensions but not evaluator rationale. **[VERIFIED observation; score model UNKNOWN]**
- Compare scores only within the same challenge and distinguish leaderboard rows from author-reported claims. Challenge 6's displayed 98.x totals include human evaluation; use the user-directed AI-equivalent approximation only where explicitly indicated. **[VERIFIED context / USER_DIRECTED treatment]**
- Do not use user-owned repositories to derive rules. Code Quality is treated only with the user-directed basic habits; no CQ driver analysis is part of this skill. **[USER_DIRECTED]**
- Four Challenge 5 planner repos share an identical 184-line budget module (matching SHA-256); count them as one dependent template cluster, not four independent examples. **[VERIFIED by local file comparison]**
- Do not attribute a repository from a similar name or topic alone; record link grade and evidence. **[VERIFIED evidence policy]**
- Do not copy code, README text, or metrics from analyzed repositories. Extract a pattern, independently implement it, and cite the evidence supporting a claim. **[USER_DIRECTED safety rule]**
- Do not run third-party scripts on the host. Inspect scripts first; use a disposable, secret-free Docker sandbox, install with lifecycle scripts disabled, then disable network for tests/builds. **[USER_DIRECTED safety rule]**
- `NOT_RUN` is not pass; test-file count is not test count; README badges and coverage claims remain `CLAIMED` until reproduced. **[VERIFIED evidence policy]**