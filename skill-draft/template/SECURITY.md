# Security

## Controls in this starter

- JSON bodies are capped at 16 KB; request objects are strict and the question is limited to 1–500 trimmed characters.
- The browser and API use a same-origin path; no cross-origin access is enabled. If a separate frontend origin is required, add an exact origin allowlist rather than wildcard CORS.
- The API applies CSP and browser security headers, `Cache-Control: no-store` on API responses, per-process rate limiting, and generic error responses.
- Gemini is server-side only. The key is passed in the `x-goog-api-key` header, never in the browser or URL. Model calls have an 8-second deadline and bounded/schema-checked output; provider failures return a clear notice that no AI answer was produced.
- The UI writes provider text with `textContent`; do not replace this with raw HTML rendering.
- `GEMINI_API_KEY` in `.env.example` is deliberately blank. Never commit `.env` or paste secrets into source, logs, screenshots, tests, or README.

## Deployment notes

- HSTS is sent only when `NODE_ENV=production`; terminate TLS at a trusted HTTPS proxy.
- `GEMINI_API_KEY` is required in production. `PROMPTWARS_DEMO_MODE=true` is only for local development/tests and is rejected in production, even if a key is set.
- Express trusts no proxy by default. If deployed behind a proxy, configure the exact trusted hop count/IPs before using forwarded client identity for rate limits.
- The in-memory limiter is not shared across instances; replace it with a shared store for horizontal scaling.
- The generic Gemini system instruction is not a complete prompt-injection defense or a domain policy. Give the model no tools, provide only necessary context, keep decisions in deterministic code, validate output, and label uncertainty.
- This repository has no production data retention, authentication, or vulnerability disclosure service. Report an issue privately through the host's security advisory feature when available; do not post exploit details publicly.

## Audit status

Record `npm run audit` output and date for the exact lockfile before submission. A dependency audit does not prove application security.