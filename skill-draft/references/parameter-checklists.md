# Per-parameter evidence checklist

These are engineering checks, not confirmed evaluator internals. Recommendations below are **WEAK** unless marked otherwise.

## Problem Statement Alignment — High in captured Virtual page

- Map every brief requirement to a user-facing behavior, implementation path, and verification artifact.
- Use the stated persona, constraints, and real-world context; label assumptions and unavailable data.
- Keep the main workflow demonstrable in the no-key demo; avoid unsupported claims in the README.
- Provide a requirement-to-evidence table. **[WEAK]**

## Code Quality — High in captured Virtual page

- Use small, cohesive modules; explicit names and types; centralize error handling; remove dead code and generated artifacts from source review.
- Keep strict compiler/lint settings and document how to run them; review the most important user paths and failure paths.
- Add comments only where they explain domain rationale; keep formatting consistent. **[WEAK]**

## Security — Medium in captured Virtual page

- Keep API credentials on the server; validate and bound input; sanitize rendered content; configure secure headers and rate limits for exposed endpoints.
- Fail closed for unsafe model output; avoid storing sensitive uploads unless necessary; document retention and deletion.
- Run dependency audit and secret scan; record the exact date/tool/result. **[WEAK]**

## Efficiency — Medium in captured Virtual page

- Bound request sizes/timeouts/retries; cache only safe, non-sensitive data; avoid repeated network/model calls.
- Lazy-load large routes/assets; report actual build payload and measure runtime behavior on a representative device.
- Do not optimize from unverified README claims. **[WEAK]**

## Testing — Low in captured Virtual page

- Cover domain calculations, validation boundaries, error/fallback paths, and at least one key user workflow.
- Set explicit coverage targets only when measured; distinguish test files, test cases, and executed pass/fail counts.
- Keep tests deterministic and avoid live model/API calls. **[WEAK]**

## Accessibility — Low in captured Virtual page

- Use semantic landmarks and labels, keyboard-operable controls, visible focus, sufficient contrast, and announced async states.
- Run axe on primary pages; manually test keyboard flow and zoom/responsive behavior. **[WEAK]**

## Cross-cutting submission readiness

- Verify public visibility, one branch, size below the event limit, deployed link, demo video, required post, and event-specific attempt policy. **[VERIFIED for captured Virtual pages; recheck event]**
- Include concise architecture, setup, demo-mode, limitation, and Google-service sections with evidence links. **[WEAK]**