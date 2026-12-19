# Architecture

- `index.html` and `src/main.ts` implement the labeled browser flow; responses are inserted using `textContent`.
- `src/schemas.ts` holds strict API/environment schemas. `src/assistant.ts` isolates the Gemini adapter, explicit local-only no-key demo, and clearly labeled provider-failure notice.
- `src/env.ts` rejects production without a Gemini key and rejects the demo-mode flag in production.
- `src/app.ts` applies HTTP headers, JSON-size limits, rate limiting, request validation, stable errors, and production static serving.
- `src/rate-limit.ts` is a bounded process-local limiter; multi-instance deployments need a shared store.
- `src/server.ts` is the production API entry. Vite serves the browser app in development and proxies `/api` to port 4174.

**VERIFIED by source inspection:** these boundaries are present. Runtime behavior is only verified for the commands listed in the phase report; future challenge-specific decisions remain unimplemented until mapped from a brief.