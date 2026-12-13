# <Project name> — <challenge name>

One-sentence description of the user and the exact outcome this project supports. State that the current demo works without an API key and clearly distinguish sample data from live data.

## Brief-to-code evidence map

| Problem-statement requirement | User-visible behavior | Implementation path | Test / verification | Status and evidence |
| --- | --- | --- | --- | --- |
| <quote or precise paraphrase> | <screen, control, result> | `<path/to/file>` | `<test or command>` | `VERIFIED` / `CLAIMED` / `UNKNOWN` |

Include every requirement. Explain intentionally omitted features and assumptions instead of implying they are complete.

## Run locally

```sh
npm ci
npm run dev
```

## Quality checks

| Check | Command | Result | Date / artifact |
| --- | --- | --- | --- |
| Lint | `npm run lint` | <PASS / FAIL / NOT_RUN> | <output link or reason> |
| Typecheck | `npm run typecheck` | <PASS / FAIL / NOT_RUN> | <output link or reason> |
| Tests / coverage | `npm run test:coverage` | <measured counts, not a badge> | <output link> |
| Accessibility | `npm run test:a11y` plus keyboard review | <result and limitations> | <output link> |
| Build / audit | `npm run build`; `npm run audit` | <PASS / FAIL / NOT_RUN> | <output link> |

## Demo mode and data provenance

Describe the deterministic no-key path, the sample inputs, where sample data came from, and how the UI labels estimates or unavailable data. Never present sample output as live or verified fact.

## Architecture and security

Link `ARCHITECTURE.md`, `SECURITY.md`, `ASSUMPTIONS.md`, and `requirements-to-tests.md`. Identify input validation, server/client boundaries, secret handling, error behavior, and known limitations.

## Google services

List each Google product, what it does, and whether it is called from client or server. If none are used, say so. Do not place API keys in the browser or repository.

## Deployment and submission

- Live demo: <URL or NOT_DEPLOYED>
- Demo video: <URL or NOT_REQUIRED>
- Public repository / branch / size: <checked result and date>
- Submission attempt and event-specific requirements: <links and exact values>

## Evidence labels

- `VERIFIED`: reproduced command/page observation with date and evidence.
- `CLAIMED`: README or participant statement not independently reproduced.
- `FIT`: approximate statistical result only; not an official rubric.
- `HYPOTHESIS`: plausible explanation that has not been tested.