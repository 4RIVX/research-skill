# Prompt Wars Research & Build Playbook

[![MIT License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Validation](https://github.com/4RIVX/research-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/4RIVX/research-skill/actions/workflows/validate.yml)

An evidence-led Junie skill for researching completed Prompt Wars competitions, learning from public project artifacts, and planning stronger future submissions. The repository also includes a local-first project assessment app and source-linked research records.

## What is included

- **Junie skill:** [`SKILL.md`](SKILL.md) describes the research and build workflow. Detailed evidence, coverage limits, data, and reusable patterns live in [`references/`](references/).
- **Competition Score Lab:** [`score-lab/`](score-lab/README.md) is a local assessment workspace that connects to the research records. It does not submit work, fetch or run competitor code, or claim to predict official scores or ranks.
- **Research snapshots:** [`research/README.md`](research/README.md) explains the intentionally local, static-only competitor repository clones; their source URLs and pinned commits are recorded in the research references.

## Current evidence snapshot

The research is intentionally transparent about gaps; this is not a claim that the Prompt Wars ecosystem has been exhaustively covered. As documented in [`references/research-coverage.md`](references/research-coverage.md) on **2026-12-10**:

- 38 event/edition records are represented in the working inventory.
- One official numeric leaderboard was opened; the requested TCU top ten came from a live, pre-deadline board, so final standings and score meaning remain unknown.
- Six repositories have substantial static analysis, but the reviewed projects are not a complete, verified set of leaderboard leaders.
- No exact judged TCU submission commit is verified, and historical leaderboard cohorts and official scoring details remain incomplete.

Treat the evidence labels, dates, source links, and confidence levels in the references as part of the findings. Historical patterns are hypotheses for planning, not guarantees of competition results.

## Use the skill in Junie

Install the skill directory at the user scope so it can be discovered across repositories. Copy `SKILL.md`, `references/`, and `score-lab/` together because the skill links to those supporting resources.

From PowerShell at the repository root:

```powershell
$destination = Join-Path $env:USERPROFILE '.junie\skills\leaderboard-research-skill'
New-Item -ItemType Directory -Path $destination -Force | Out-Null
Copy-Item .\SKILL.md, .\references, .\score-lab -Destination $destination -Recurse -Force
```

Then rescan skills with `/skills` or start a new Junie session. The user-scope directory on macOS/Linux is `~/.junie/skills/leaderboard-research-skill`.

## Run Competition Score Lab

Requires Node.js 22 or newer; there are no third-party packages to install.

```powershell
node .\score-lab\server.mjs
```

Open <http://127.0.0.1:4173/score-lab/>. The server binds to loopback and exposes only the app and an allow-list of research references. Drafts and score history stay in browser `localStorage`; ratings are self-assessments, not organizer results. See the [Score Lab guide](score-lab/README.md) for rubric semantics and workflow details.

## Validate changes

```powershell
node .\scripts\validate-skill.mjs
npm --prefix .\score-lab test
```

GitHub Actions runs the same package and test checks on Node.js 22 and 24 for pushes and pull requests to `main`.

## Research and contribution standards

Contributions should preserve source traceability and keep official results, participant reports, repository observations, and hypotheses distinct. Do not infer identity or submission matches from similar names, transfer scoring criteria between events, or execute competitor repositories. See [`CONTRIBUTING.md`](CONTRIBUTING.md) and the evidence principles in [`SKILL.md`](SKILL.md).

## License

This project is distributed under the [MIT License](LICENSE).