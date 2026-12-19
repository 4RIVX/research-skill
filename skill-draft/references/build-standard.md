# Build standard

The standard is a repeatable, evidence-first implementation workflow. Only the quoted judge report's behavior is **VERIFIED** for one Exclusive Edition case; use general practices below as **STANDARD** unless an evidence note is attached. It is not a score formula.

## Architecture baseline

```text
src/
  domain/          deterministic facts, calculations, and schemas
  server/          environment, provider, service orchestration, safe errors
  http/            routes, request validation, headers, rate limits
  ui/              semantic screens and accessible states
  shared/          bounded API contracts; no secret values
tests/             unit, API/integration, browser/accessibility
docs/              ARCHITECTURE, SECURITY, ASSUMPTIONS, requirement map
```

Use a single clear structure, strict TypeScript (or a typed equivalent), lockfile, lint/typecheck/test/build gates, and CI. Choose the simplest host that supports the actual backend; do not claim model functionality from a static-only page if the brief requires real AI.

## End-to-end authenticity gate

When a brief requires GenAI, trace the primary user action all the way through:

`visible UI → request schema → API route → server-side model client → bounded/validated response → visible result`.

The evaluator report that informed this rule described a frontend that bypassed an existing AI backend and showed keyword-derived answers as AI; that one case capped Implementation Authenticity at 2/10. **General-event applicability is UNKNOWN**, but the project must not misrepresent its behavior.

- Provider keys only in server environment/secret storage. Validate configuration at startup and do not log key values.
- Give the model only the necessary, verified context; treat user text as untrusted and defend the system prompt boundary.
- Validate model response schema, length, allowed fields, HTML/URL policy, and numeric claims. Escape/render as text, not raw HTML.
- Set request/output/token/time bounds and handle rate limits/timeouts/invalid JSON/upstream errors.
- If provider failure has deterministic fallback, label it as such. If there is no useful safe fallback, say the AI service did not produce an answer.
- No-key demo mode must be explicitly opt-in for local development/tests and must be rejected in production. Never make canned output appear as real AI.
- Test the real call boundary with injected fake providers; never use live keys in tests or videos.

## Data/domain gate

- Keep numeric/regulated/safety-critical facts and derived metrics in deterministic domain code with units, inputs, source, timestamp, and uncertainty.
- Validate third-party API data and fail closed to an explicitly stale/unavailable state when missing/invalid.
- Keep model prose separate from trusted data; verify model numbers against the deterministic fact set.
- Use stable, brief-grounded sources; list fallback data and mark sample values.

## Traceability/docs gate

README must include: exact brief summary; requirement-to-feature/code/test map; quickstart with no secret values; architecture and request flow; sources/units/freshness; AI and fallback behavior; tests/check commands; live/demo links and limitations. Add `ARCHITECTURE.md`, `SECURITY.md`, `ASSUMPTIONS.md`, and `requirements-to-tests.md` when they improve evidence and handoff.

## 21-criterion checklist pointer

Use `references/judge-model.md` for the supplied report's complete 21 criteria and bounded findings. Before release, check:

- Structure, design, modularity, readability, docs, standards, technical complexity, completeness, logic, error handling, config, dependencies, and maintainability (13 **Code Quality** criterion labels inferred from that report).
- Testing QA with meaningful unit/API/failure/browser/a11y tests (**Testing**).
- Problem Alignment and Implementation Authenticity plus brief-derived domain requirements (**Alignment**; exact criterion roll-up inferred).
- Security Privacy with input/output validation, secret handling, headers/rate limits (**Security**).
- Accessibility with semantic/keyboard/screen-reader/contrast evidence (**Accessibility**).
- Efficiency with measurements of payload/cache/provider/latency; avoid speculative infra (**Efficiency**).

## Release blocker checklist

- [ ] Primary UI uses every claimed backend feature; no orphan backend or canned-AI facade.
- [ ] Production config fails when required key is absent or local demo is enabled.
- [ ] Requirement map, source/provenance, failure states and test evidence are accurate.
- [ ] Tests cover valid, invalid, boundary, network/provider failure and fallback cases.
- [ ] Live app, video, descriptions and README all match the same deployed commit.
- [ ] Secret/history/repository limit and branch rules are rechecked against current event instructions.