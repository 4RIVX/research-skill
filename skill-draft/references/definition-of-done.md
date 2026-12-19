# Submission definition of done

## Brief and alignment

- [ ] Exact active brief and event rules are saved; unknowns, deadline, attempt policy, submission fields, and limits are explicit.
- [ ] Every atomic requirement maps to user-visible behavior, implementation, demo input, acceptance test, and evidence.
- [ ] First screen shows the specific problem and the primary action; synthetic/demo/stale data is unmistakably labeled.
- [ ] README contains a complete requirement-to-code/test map and records only reproduced results as `VERIFIED`.

## Product and five parameters

- [ ] A deterministic, clearly labeled no-key demo works in local development/tests; if GenAI is required, the production primary flow calls the real server-side model. Calculations/decisions remain separate from AI/UI.
- [ ] Inputs, payloads, provider responses, errors, timeouts, retries, rate limits, and output sizes are bounded and tested.
- [ ] Security headers/CSP match actual assets; secrets are server-only; `SECURITY.md`, `.env.example`, and safe errors are present.
- [ ] Production build and dependency/bundle behavior were measured; any cache exposes freshness and avoids private data.
- [ ] Tests cover happy path, invalid/boundary inputs, failure/fallback, API status codes, and the primary user journey.
- [ ] Keyboard flow, landmarks, labels, focus, live feedback, contrast, reduced motion, charts, target size, and axe results were checked; no claim of full conformance from axe alone.
- [ ] Google products and their server/client roles are documented, or the README says none are used.
- [ ] Strict types, small cohesive functions, one understandable structure, and no dead/generated leftovers.

## Submission and evidence

- [ ] `npm ci`, lint, typecheck, tests/coverage, accessibility, build, and audit are recorded with commit/date/output.
- [ ] Exactly one branch; repo is public; remote repo size is below 10 MB; no bot branches.
- [ ] Working-tree and Git-history secret scans pass; no credentials, private data, or accidental build/dependency artifacts are committed.
- [ ] Required deployment/video/social/repository fields match the active event; current attempt policy is followed.
- [ ] Attempt 1 is a recorded baseline; each later attempt changes only the weakest parameter and preserves the prior evidence.

## Avoid

Copied READMEs/code, unverified badges, invented live data, client-side secrets, broad `unsafe-*` CSP, raw model HTML/errors, arbitrary user-derived URLs, oversized inputs, color-only meaning, claims of score causality, and unmeasured “optimization.”