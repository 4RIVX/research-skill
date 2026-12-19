# PromptWars 97 skill

Standalone skill package for starting from only a PromptWars link and exact problem statement, then building/verifying an original project and preparing the submission pack. Start with `SKILL.md`; all references, scripts, and the starter template are in this folder.

## Install for every project

Place this folder at `%USERPROFILE%\.junie\skills\promptwars-97\` on Windows (or `~/.junie/skills/promptwars-97/` on macOS/Linux), replacing only the old `promptwars-97` folder. Keep `SKILL.md` directly inside it and preserve the matching frontmatter/folder name. Use Junie's skill reader or `/skills` to verify discovery; do not delete neighboring skills or configuration files.

## Start from a problem statement

1. Provide the Hack2skill link and exact brief. The skill freezes the brief/rules read-only; it asks only if the brief itself is inaccessible or a real blocker needs your decision.
2. Fill the atomic requirement map in `template/README.md` or a new README; each row needs behavior, code path, data evidence, and test.
3. Pick one primary journey, list exclusions, adapt `template/`, and ensure the UI/API/provider are actually wired.
4. If the brief requires GenAI, connect the primary flow to a real server-side model. The explicit no-key demo is for local development/tests only; production requires the configured key.
5. Apply the six parameter/service recipes and manual-round guide; tick the self-audit and definition-of-done checklists.
6. Run package and project gates in secret-free Docker, then prepare the repo, deployed URL, demo video, two descriptions, and original LinkedIn draft. Never submit to Hack2skill.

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
- `scripts/`: package verifier, report parser, static wiring/proxy/deployment/metrics/CQ inventories, originality scanner, and tests; none executes a compared project.

## Changelog

- **2026-12-14 — Phase 6:** raised the goal to an aspirational leaderboard ambition; added manual-round guidance, six-parameter self-audit, and a read-only source-code similarity scanner with tests.
- **2026-12-14:** added a brief-only intake protocol with safe defaults and explicit assumption boundaries.
- **2026-12-19 — Phase 7:** added the evidence-bounded 21-criterion judge model, report parser, AI-wiring guard, non-scoring proxy inventory, deployment smoke check, Challenge 6 case study, and original planning/product/design/code/manual-round guides; restricted no-key mode to local development/tests.
- **Phase 5:** packaged the standalone skill, evidence-labeled recipes, hardened no-key TypeScript/API template, and initial verification gates.

Run `python scripts/verify-package.py` and each `python scripts/test_*.py` from this folder. The goal is aspirational; current evaluator weights, scoring causality, and a score guarantee are unknown. No external repo source code, README prose, or assets are included.