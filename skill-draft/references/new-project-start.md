# Starting in a fresh repository

This procedure uses only the user-level installed skill and the challenge statement. The research repository, cloned study repos, and D: drive are not runtime dependencies. The skill's own `template/`, `references/`, and `scripts/` are the source of the starter and instructions.

## Before coding

1. Read the user's exact problem statement. Create `BRIEF.md` in the project with the text verbatim, the source URL if supplied, and the capture date. A missing event link is not a blocker: label official rules, deadline, attempts, fields, and weights `UNKNOWN` or `NOT_CHECKED`; never borrow rules from an older event.
2. Read [problem-statement-only.md](problem-statement-only.md) and [brief-to-plan.md](brief-to-plan.md). Split the statement into atomic requirements and create `requirements-to-tests.md`; mark each row `STATED`, `INTERPRETATION`, or `UNKNOWN` and connect it to UI behavior, data/source, code, a demo input, and an acceptance test.
3. Pick a single user and one complete journey. Record assumptions, excluded scope, and data provenance in `ASSUMPTIONS.md`. Choose a small stack that fits the brief; do not add services or features solely because another repo used them.

## Bring in the starter safely

Run the scaffold script from the installed skill folder, not from a guessed D: path. Its default is a read-only preview. `--apply` copies only the bundled `template/` files that do not already exist in the target. It never replaces existing files; collisions are listed for review. It rejects unsafe destination paths and blocked parent paths.

Windows PowerShell, from the new repository root:

```powershell
python "$env:USERPROFILE\.junie\skills\promptwars-97\scripts\scaffold.py" --target . --dry-run
python "$env:USERPROFILE\.junie\skills\promptwars-97\scripts\scaffold.py" --target . --apply
```

macOS/Linux:

```sh
python3 "$HOME/.junie/skills/promptwars-97/scripts/scaffold.py" --target . --dry-run
python3 "$HOME/.junie/skills/promptwars-97/scripts/scaffold.py" --target . --apply
```

If the repository already has files, inspect every reported collision. Keep the user's version and merge only the needed starter configuration or README map by hand. In particular, reconcile `package.json` and its lockfile together; do not overwrite project configuration or copy `.env`/secrets. Review `git status` after scaffolding.

## Build and prove the first complete version

1. Adapt the starter's interface, routes, domain logic, tests, and docs to the requirement map. Delete irrelevant starter features; do not leave sample text or demo behavior looking like a completed challenge feature.
2. Keep deterministic domain calculations in testable functions. If the brief requires GenAI, wire the primary UI action to the server API and a real provider. Keep API keys server-side; the no-key demo is local/test-only and must be visibly labeled. A missing production key or host is a documented blocker, not a reason to fake AI output.
3. Implement validation, bounded inputs/outputs, safe errors, rate limits, accessibility, and failure states appropriate to the app. Follow the [parameter recipes](../SKILL.md) and map every requirement to a test or a written blocker.
4. Inspect the package scripts and dependency changes before installing. Run the project's lint, typecheck, unit/API tests with coverage, build, dependency audit, and browser/accessibility checks where configured. Record actual commands, results, dates, and commit in the README. Never claim a gate that was not run.
5. Use Docker for isolation when available and appropriate. If Docker is unavailable, do not delete/reset WSL, remove existing images, or install infrastructure without user approval; run safe checks on the authored project if possible and mark isolated checks `NOT_RUN`. Do not run third-party project code outside a disposable, secret-free sandbox.
6. Run the package's wiring, proxy-inventory, originality, and pre-submit scripts when applicable. These are evidence/checklist tools, not score predictors. Deploy or publish only with authorization; without credentials/authorization, report `NOT_DEPLOYED` and prepare a reproducible local project.

## Done means

- Every stated requirement has an observable implementation and acceptance test, or a specific `BLOCKED`/`OUT_OF_SCOPE` reason.
- The core user journey works from its first screen through its result; the README explains the requirement-to-code/test map, data sources, limitations, and how to run it.
- AI, live data, demo data, estimates, and fallbacks are labeled honestly; secrets remain server-side.
- Quality/security/accessibility checks have dated evidence, and anything unavailable is marked `NOT_RUN` rather than implied successful.
- The delivery report separates verified work from assumptions and says plainly that no leaderboard score is guaranteed.

## Boundaries of a statement-only start

The statement lets the agent design, implement, and test a useful project without asking about optional preferences. It cannot reveal current event rules, evaluator weights, submission-field requirements, manual judging, hosting credentials, or whether the event is still open. Read the official page read-only if a link is available; otherwise preserve those as unknowns. Never ask the user to paste a secret into chat, deploy/publish without authorization, or submit on Hack2skill.