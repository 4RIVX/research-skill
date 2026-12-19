# Code craft and reviewer checklist

## Core practices

- Enable strict type checking, keep types at API/provider boundaries, and reject unknown request keys.
- Keep one source of truth for domain rules; don't duplicate analysis in UI and server.
- Write cohesive short functions with names that state intent; refactor long functions only when tests protect behavior.
- Separate side effects (network/storage/clock) from deterministic domain logic so they can be injected and tested.
- Use centralized environment parsing, error mapping, HTTP response schemas, and structured server-only logs that omit secrets/PII.
- Prefer clear data types, exhaustive handling of tagged unions, and explicit `null`/unavailable semantics. Avoid `any`, broad casts, hidden global state, dead code, unused dependencies and TODO placeholders in the primary flow.
- Keep comments for non-obvious intent/invariants, not to restate code; add JSDoc to public APIs and complex domain functions when useful.
- Pin dependencies with a lockfile; review licenses and production/dev separation; do not run unknown postinstall scripts on the host.
- Preserve accessible names and stable selectors when refactoring UI.

## Test design

| Layer | Required cases |
|---|---|
| Domain | Typical, empty, boundary, invalid, unit conversion, uncertainty and deterministic repeatability. |
| Data client | Timeout, malformed schema, stale cache, partial data, unavailable source and retry limit. |
| API | Valid request; extra keys; oversized body; missing fields; auth/origin rules; 429; safe 4xx/5xx envelope. |
| Model/provider | Success/schema parse; blocked output; numeric fabrication; injection-like user input; timeout, quota and invalid JSON; labeled fallback. |
| UI | Main user flow calls API; pending/empty/error/success states; keyboard and focus; small viewport and reduced motion. |
| Accessibility | axe on real routes plus manual keyboard/labels/focus/status/contrast review. |

Tests should assert product behavior, not only that a function ran. Test names/README counts are not results unless an actual command passed.

## 21 criterion crosswalk (practical checklist)

These category associations reflect the supplied report's wording, not its hidden evaluator mapping. For full scores/actions/caveats, see `references/judge-model.md`.

1. **Project Structure:** one documented feature tree and a fully wired main path.
2. **Architecture Design:** UI/API/domain/provider boundaries with traceable data flow.
3. **Code Modularity:** cohesive modules; no duplicate source-of-truth logic.
4. **Code Readability:** descriptive names/types and consistent formatting.
5. **Code Documentation:** setup, architecture diagram and behavior/limits in README.
6. **Coding Standards:** strict types, lint and formatting run in CI.
7. **Technical Complexity:** only requirement-justified complexity, reachable from the primary flow.
8. **Implementation Completeness:** each must-have works end-to-end or has an explicit blocker.
9. **Functional Logic:** meaningful deterministic domain behavior; no semantic-task keyword facade.
10. **Error Handling:** central safe errors with user-actionable states and test coverage.
11. **Configuration Management:** schema-validated environment and production fail-fast behavior.
12. **Dependencies Integration:** every declared service is used and its failure is handled.
13. **Testing QA:** adversarial/edge/failure tests and actual CI evidence.
14. **Maintainability/Scalability:** one behavior source; measured, justified cache/queue/service boundaries.
15. **Problem Alignment:** requirement map aligns interface, data, demo and tests.
16. **Security/Privacy:** least data, server secrets, request bounds, headers, rate limits, safe storage.
17. **Implementation Authenticity:** primary flow calls real model when required; clearly labeled failure/demo states.
18. **Accessibility:** semantic/keyboard/assistive technology evidence.
19–21. **Brief-specific criteria:** derive from the next challenge, not the legal-only criteria in the supplied report.

## Safe pull-request hygiene

- Inspect the diff and run all affected tests, then full gates.
- Do not weaken assertions, skip failing tests, or declare success from code inspection alone.
- Keep user changes and unrelated untracked files intact.
- Before delivery, list the evidence not collected and all tests not run.