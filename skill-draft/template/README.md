# <Project> — <PromptWars challenge>

<One sentence naming the user, challenge, and outcome.> The included demo is deterministic and works without an API key; label any sample, estimated, or live values.

## Brief-to-code evidence map

| ID / exact requirement | User outcome and visible behavior | Data/provenance | Code path | Acceptance test | Evidence |
| --- | --- | --- | --- | --- | --- |
| R1: <atomic brief statement> | <screen and observable result> | <source/sample> | `<src/path>` | `<test path>` | `VERIFIED` / `CLAIMED` / `UNKNOWN` |
| R2: <atomic brief statement> | <screen and observable result> | <source/sample> | `<src/path>` | `<test path>` | `VERIFIED` / `CLAIMED` / `UNKNOWN` |

Include every requirement. Explain omissions and assumptions; do not imply an unimplemented item is complete.

## Run locally

```sh
npm ci
npm run dev:api
# In a second terminal:
npm run dev:web
```

Copy `.env.example` to `.env` only if a server-side Gemini key is needed; `dotenv` loads it in the API process. Leave it blank for the no-key demo. Never expose the key to browser code.

## Architecture, data, and limitations

Describe deterministic domain logic, the API/provider boundary, data sources and freshness, demo behavior, security limitations, and known assumptions. See `ARCHITECTURE.md`, `SECURITY.md`, `ASSUMPTIONS.md`, and `requirements-to-tests.md`.

## Google services

List each Google product, its role, and whether it is called by server or browser. If none are used, say so. Do not put credentials in the client or repository.

## Quality evidence

| Check | Command | Result | Date / commit / artifact |
| --- | --- | --- | --- |
| Lint | `npm run lint` | `PASS` / `FAIL` / `NOT_RUN` | <record> |
| Typecheck | `npm run typecheck` | `PASS` / `FAIL` / `NOT_RUN` | <record> |
| Tests / coverage | `npm run test:coverage` | <measured result> | <record> |
| Browser + axe | `npm run test:a11y` plus keyboard review | <result and limitations> | <record> |
| Build / audit | `npm run build`; `npm run audit` | `PASS` / `FAIL` / `NOT_RUN` | <record> |

## Deployment and submission

- Live demo/video: <URL or `NOT_DEPLOYED` / `NOT_REQUIRED`>
- Repository visibility, branch count, size, and secret scan: <result and check date>
- Attempt and current event requirements: <attempt number, exact policy, required fields>

## Evidence labels

- `VERIFIED`: reproduced page/command/source observation with date and artifact.
- `CLAIMED`: README, badge, or participant statement not reproduced.
- `STANDARD`: general engineering guidance, not a score rule.
- `INFERRED` / `UNKNOWN`: reasoning / unavailable evidence; never present as verified.