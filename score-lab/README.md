# Competition Score Lab

A local-first project assessment workspace for PromptWars submissions. It connects directly to the existing research CSVs and linked scoring/case-study references; it does not duplicate or alter the research records.

## Start

Requires Node.js 20 or newer. No third-party packages are used.

From the repository root in PowerShell:

```powershell
node .\score-lab\server.mjs
```

Open `http://127.0.0.1:4173/score-lab/` in your browser. The server binds to loopback only and serves the Score Lab assets plus an allow-list of research reference files; it does not expose the repository root as a general file server.

## Use

1. Select the exact competition edition. The panel shows the published scoring notes found in the local research reference and links to source material.
2. Enter the problem statement, project summary, repository/demo/documentation/artifact URLs, architecture, AI approach, test evidence, and security boundaries.
3. Rate every displayed criterion from 0 to 5 and attach evidence or a gap note. An incomplete rubric shows no numeric result and cannot be added to score history.
4. Review the criterion contributions, improvement actions, readiness checklist, local score progression, and event-relevant leaderboard/repository evidence.
5. Re-evaluate after changes; progression, export, and clearing are scoped to the selected competition so unlike rubrics are not compared as one score series.

For a future event not in the catalogue, choose **Create a custom rubric**, enter its exact name/challenge, then list criteria as `Label | weight | description` (one per line). Weights must total 100. Mark them as published only if you provide a source URL; the app records that you entered the source but does not independently authenticate its contents or operative status. A changed custom rubric clears its prior ratings and starts a distinct score-history series, preventing comparisons across rubric versions.

Drafts and assessment history are stored in the browser's `localStorage`; they are not sent to a server. The app does not fetch GitHub repositories, inspect deployment URLs, upload screenshots, call an LLM, or submit anything to an organizer. Every evaluation is a human-provided self-assessment.

## Score semantics

- **Published-rules weighted self-assessment:** only Syntax Squad's detailed rules currently provide the weights included here. The event overview conflicts with that detailed rubric; the mismatch is called out in the UI and in `references/scoring-methodologies.md`. The result is still the user's self-rating, never an official organizer score.
- **Internal estimate — not official:** TCU, Virtual Challenge 4, Parul, VYOM, and the custom starter use planning weights where no verified official weights/formula were found. A custom rubric marked as published uses user-entered weights and a user-provided source URL, but the app does not verify either; its score remains a non-official self-assessment.
- The app does not predict rank, infer why another submission scored well, or import a competitor's score as a target. Provisional standings, participant reports, award results, identity confidence, event connection, and exact judged version remain separate evidence.

## Local research connections

The app loads `references/leaderboard-database.csv`, `references/participant-database.csv`, `references/repository-database.csv`, `references/scoring-methodologies.md`, and `references/research-case-studies.md` over the local loopback server. Result-linked repository comparisons are limited to names configured for the selected event and recorded evidence; unverified event-related candidates are not silently promoted to winners.

The **Load Resilia research example** button fills a source-pinned snapshot as an example. It does not import ratings, claim the commit is the judged version, or assert that Resilia's features caused the provisional rank.

## Validate

Run the core/parser/rubric tests from the project root:

```powershell
node --test .\score-lab\tests\score-core.test.js
```

To run the application and its full manual workflow, start the server as above, load the Resilia example, inspect the TCU source/result caveats, rate each criterion, evaluate, verify that the result says **Internal estimate — not an official score**, then change a rating and save again to see progression. No competitor project is executed by this app.