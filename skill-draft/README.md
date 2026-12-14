# PromptWars 97 skill

Standalone skill package for turning a PromptWars problem statement into a small, evidence-mapped project and a clear manual-round presentation. Start with `SKILL.md`; references, scripts, and template are contained in this folder.

## Install for every project

Copy the contents of this folder so `SKILL.md` is at `%USERPROFILE%\.junie\skills\promptwars-97\SKILL.md` on Windows (or `~/.junie/skills/promptwars-97/SKILL.md` on macOS/Linux). Keep the directory name `promptwars-97`, matching the frontmatter `name`. In Junie CLI, use `/skills` to inspect discovered/enabled skills; the interactive listing is the final discovery check.

## Start from a problem statement

1. Start with the exact problem statement; it is enough to proceed. Follow `references/problem-statement-only.md` to record the brief, check official public rules when accessible, and label unavailable rules and assumptions instead of guessing.
2. Fill the atomic requirement map in `template/README.md` or a new project README; give each row a behavior, code path, test, and evidence label.
3. Pick one primary user journey, name exclusions, and adapt `template/` without retaining generic placeholder behavior.
4. Implement deterministic domain behavior and a labeled no-key demo before connecting a model.
5. Apply `references/recipes-*.md`, then `references/manual-round.md`; tick `references/self-audit.md` and `references/definition-of-done.md`.
6. Run package checks and the project gates in secret-free Docker; record actual results, commit, and date.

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

- `references/`: parameter recipes, manual-round recipe, evidence boundaries, audit, and definition of done.
- `template/`: runnable TypeScript/API starter with no-key behavior and quality gates.
- `scripts/`: package verifier, original-code similarity scanner, its tests, and static GitHub submission preflight; none executes a compared project.

## Changelog

- **2026-12-14 — Phase 6:** raised the goal to an aspirational leaderboard ambition; added manual-round guidance, six-parameter self-audit, and a read-only source-code similarity scanner with tests.
- **2026-12-14:** added a brief-only intake protocol with safe defaults and explicit assumption boundaries.
- **Phase 5:** packaged the standalone skill, evidence-labeled recipes, hardened no-key TypeScript/API template, and initial verification gates.

Run `python scripts/verify-package.py` and `python scripts/test_originality_check.py` from this folder. The goal is aspirational; the available evidence does not establish evaluator weights, scoring causality, or a score guarantee. No external repo source code, README prose, or assets are included.