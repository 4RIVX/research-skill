---
name: promptwars-97
description: Use when given a PromptWars problem statement to build a focused repo targeting the top of the leaderboard: 100 on Alignment, Security, Efficiency, Testing, and Accessibility, Code Quality as high as the evaluator allows, and a strong manual round. This is an ambition, not a score prediction or guarantee.
---

# PromptWars 97 skill

Aspirational goal only; no score guarantee.

Evidence tags: `VERIFIED`/`OBSERVED` (what was directly checked), `CLAIMED` (README/post), `FIT` (small-sample estimate), `INFERRED`, `HYPOTHESIS`, `STANDARD`, `UNKNOWN`. Cite the source; no score cause is assumed. Limits: `references/evidence-and-caveats.md`.

## Fixed workflow

0. **Input:** the exact problem statement alone is enough; a Hack2skill link is optional. Save the brief in `BRIEF.md`, check public rules read-only when possible, and label missing facts `UNKNOWN`. **Done:** brief and evidence limits recorded.
1. **Rules:** capture criteria, fields, deadlines, attempts, limits, and manual/video rules; never transfer old-event rules. **Done:** facts separated from assumptions in `BRIEF.md`.
2. **Map:** atomic requirement → user outcome/UI → data/provenance → code → demo → acceptance test/proof. **Done:** every row has verification or a blocker.
3. **Scope:** one persona and smallest complete journey; list exclusions; separate domain/UI/API/provider. **Done:** one end-to-end plan.
4. **Scaffold:** from this installed skill, run `scripts/scaffold.py --target .` first as a dry run, then with `--apply`; it never overwrites existing files. Adapt the starter's routes, demo, docs, and tests. **Done:** conflicts reviewed; no placeholder passes as a feature.
5. **Build:** deterministic domain truth first. If AI is required, primary UI→API→real server model; demo only in local dev/tests, production requires key, provider failure says no AI answer. **Done:** traceable real flow and honest labels.
6. **Recipes:** use all six parameter/service recipes; implement or justify each checklist item. **Done:** evidence for each applicable requirement.
7. **Manual round:** deploy only with authorization; follow deployment, uptime, descriptions, video, LinkedIn, backup, incident, and originality guidance. **Done:** verified artifact or explicit blocker.
8. **Gates:** secret-free Docker; install, lint, typecheck, tests/coverage, axe, build, audit, Python tests, wiring, proxy. Disable network after install except audit/provider stubs. **Done:** dated, commit-linked PASS/FAIL/NOT_RUN.
9. **Report review:** use parser/iteration steps and judge model caveats. Only prioritize by verified event weights. **Done:** each fix cites evaluator text, file, and test; unknown weights stay UNKNOWN.
10. **Pre-submit:** run `scripts/pre-submit-gate.py`; check one branch, public repo, <10 MB, bot branches, secrets/worktree/history; refresh event rules. **Done:** all applicable checks pass; local checks aren't remote proof.
11. **Attempts/delivery:** attempt 1 is baseline; change one evidenced weakness per next attempt. Prepare repo, live URL, video, both descriptions, and original LinkedIn text. Never submit or assume attempt selection. **Done:** artifact paths/URLs or explicit `NOT_DEPLOYED`/`NOT_RUN`.

## Core MUSTs

- **Traceability — OBSERVED ≥5:** README maps requirements to behavior, code, tests. First-screen polish is STANDARD.
- **Boundaries — OBSERVED ≥5:** validation, server providers, safe errors/fallbacks; strict schemas and bounded output are STANDARD.
- **Authentic AI — VERIFIED in one report only:** if required, primary path calls a real model; never disguise canned/keyword output as AI. Generalization UNKNOWN.
- **Domain truth — OBSERVED ≥6:** separate deterministic facts/tests from UI/model; label source, units, uncertainty, freshness.
- **Testing — OBSERVED ≥6:** deterministic tests; add API failure and primary-flow/axe tests (STANDARD).
- **Accessibility — OBSERVED ≥5 + STANDARD:** landmarks, labels, focus, live status, reduced motion, axe, practical touch targets.
- **Efficiency — OBSERVED, not a proven separator:** measure; cache/split only for demonstrated benefit.
- **Code quality — USER_DIRECTED:** strict types, cohesive small functions, one structure, no dead/generated leftovers.

## Score discipline

More code/tests or a specific cache/split pattern have no proven score effect. Build the smallest complete journey; test requirements/risks and optimize only measured costs. No score guarantee.

## Judge and manual-round tools

`references/judge-pack.md` runs the report parser, wiring check, static evidence inventory, and deployment smoke check. They expose evidence/gaps; they do not predict scores.

## Submission definition

Before delivery, tick the definition-of-done and self-audit checklists. Avoid copied material, unsupported claims, client keys, unbounded input, raw model HTML/errors, fake live data, color-only status, and unmeasured optimization.

## Reference map

- Fresh repo and intake: [new-project start](references/new-project-start.md), [problem-statement-only](references/problem-statement-only.md), [brief-to-plan](references/brief-to-plan.md), [product framing](references/product.md), [evidence limits](references/evidence-and-caveats.md).
- Design/implementation: [design](references/design.md), [build standard](references/build-standard.md), [code craft](references/code-craft.md), [definition of done](references/definition-of-done.md), [self-audit](references/self-audit.md).
- Judge: [judge model](references/judge-model.md), [self-review prompt](references/judge-prompt.md), [local judge pack](references/judge-pack.md), [report-driven iteration](references/report-driven-iteration.md).
- Parameter recipes: [alignment](references/recipes-alignment.md), [security](references/recipes-security.md), [efficiency](references/recipes-efficiency.md), [testing](references/recipes-testing.md), [accessibility](references/recipes-accessibility.md), [Google services](references/recipes-google-services.md).
- Manual/submission: [manual round and deployment](references/manual-round.md), [submission and video](references/submission-and-video.md), [originality and safety](references/originality-and-safety.md).
- Challenge 6 case study: [brief analysis](references/challenge6-brief-analysis.md), [leaderboard study](references/leaderboard-study.md).

Use only this folder's `references/`, `scripts/`, and `template/`. Repo observations do not prove evaluator behavior or score causality. Follow `AGENTS.md`; the user's current instructions override this skill when they conflict.