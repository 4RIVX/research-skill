# PromptWars 97 skill

Standalone, D-drive-independent skill package. A PromptWars link is useful but optional: the exact problem statement alone is enough to start an original project, record unknown event rules, and prepare a verified project. Start with `SKILL.md`; references, scripts, and the starter template live beside it in this folder.

## Install for every project

Place this folder at `%USERPROFILE%\.junie\skills\promptwars-97\` on Windows (or `~/.junie/skills/promptwars-97/` on macOS/Linux), replacing only the old `promptwars-97` folder. Keep `SKILL.md` directly inside it and preserve the matching frontmatter/folder name. Use Junie's skill reader or `/skills` to verify discovery; do not delete neighboring skills or configuration files.

## Start from a problem statement

1. Select `promptwars-97` in Junie in any project; the skill and starter are loaded from `%USERPROFILE%\.junie\skills\promptwars-97`, not from the research checkout on D:.
2. Give the agent the exact problem statement. Add the event link if you have it; if not, rules are marked `UNKNOWN` and the implementation continues with reversible assumptions.
3. From the new repo root, preview and then copy the bundled starter (no existing file is overwritten):

   ```powershell
   python "$env:USERPROFILE\.junie\skills\promptwars-97\scripts\scaffold.py" --target . --dry-run
   python "$env:USERPROFILE\.junie\skills\promptwars-97\scripts\scaffold.py" --target . --apply
   ```

   On macOS/Linux, use `python3 "$HOME/.junie/skills/promptwars-97/scripts/scaffold.py" --target . --dry-run` and repeat with `--apply`. Existing-path conflicts are reported and skipped for deliberate manual merging.
4. Freeze `BRIEF.md`; map each atomic requirement to visible behavior, source/data, code, demo input, and a passing acceptance test. Build one complete user journey and replace every starter placeholder.
5. If GenAI is required, wire the primary flow through the server to a real model. The no-key demo is local/test-only; production needs a user-provided server-side key and authorized hosting.
6. Follow all six recipes and the manual-round guide, then run the checks that are available and record actual results. If Docker, credentials, or deployment authorization are unavailable, do not reset/install storage or pretend the gated work passed; mark it `NOT_RUN`/`NOT_DEPLOYED` and continue safe local checks. Never submit to Hack2skill.

The starter provides a disciplined baseline, not an automatic high score. A problem statement cannot reveal hidden event rules, evaluator behavior, manual judging, available credentials, or hosting access; the skill labels these gaps instead of inventing facts or guaranteeing a rank. See [the fresh-project runbook](references/new-project-start.md) for the full sequence and safety boundaries.

## Decision log template

```text
Date / brief URL:
Challenge and exact requirements:
Official rules captured / unknowns:
Primary user and complete flow:
Chosen stack and reason:
Data sources, units, freshness, and demo mode:
AI service, server boundary, validation, and fallback:
Manual-round artifacts and deployment URL:
Alternatives rejected / explicit exclusions:
Verification evidence and unresolved risks:
Attempt number / policy source / change made:
```

## Package map

- `references/`: six parameter recipes, Challenge 6 case study, judge/report model, brief-to-plan, design/code craft, manual/video, safety and evidence guidance.
- `template/`: TypeScript/API starter with a server model path, local-only no-key demo, tests, CI and README requirement map.
- `scripts/`: safe starter scaffolder, package verifier, report parser, static wiring/proxy/deployment/metrics/CQ inventories, originality scanner, and tests; none executes a compared project.

## Changelog

- **2026-12-14 — Phase 6:** raised the goal to an aspirational leaderboard ambition; added manual-round guidance, six-parameter self-audit, and a read-only source-code similarity scanner with tests.
- **2026-12-14:** added a brief-only intake protocol with safe defaults and explicit assumption boundaries.
- **2026-12-19 — Phase 7:** added the evidence-bounded 21-criterion judge model, report parser, AI-wiring guard, non-scoring proxy inventory, deployment smoke check, Challenge 6 case study, and original planning/product/design/code/manual-round guides; restricted no-key mode to local development/tests.
- **2026-12-19 — Fresh-project usability:** added a no-overwrite scaffold command and a problem-statement-only runbook that works from the user-level installed folder without the D: research checkout.
- **2026-12-19 — Package independence:** replaced a parser-test dependency on the research repo's private-to-package evidence path with a synthetic fixture; bundled tests can run after installation.
- **Phase 5:** packaged the standalone skill, evidence-labeled recipes, hardened no-key TypeScript/API template, and initial verification gates.

Run `python scripts/verify-package.py` and each `python scripts/test_*.py` from this folder. The goal is aspirational; current evaluator weights, scoring causality, and a score guarantee are unknown. No external repo source code, README prose, or assets are included.