# Recipe — Security

Source inspection shows multiple layers in several repos; implementation quality and audits were not uniformly measured. The MUSTs below combine repeated patterns with explicitly labeled standard hardening.

## What the repos do

- **SmartStadium:** Express middleware and Zod route schemas; README documents strict unknown-key rejection, CORS allowlist, body size limit, rate controls, safe global errors, Helmet, and Secret Manager. `server/src/middleware/error-handler.ts` returns a generic client response for internal failures. These README claims were not reproduced by running its app.
- **AirWise:** API boundary, provider, rate-limit, and safety/relevance modules are separate. `src/services/assistant/prompt.ts` bounds history and labels user text as data; `README.md` documents CSP, same-origin checks, strict validation, rate limiting, and safe fallback.
- **AirAlly:** `lib/profile.ts` uses bounded enums/strings and a bounded note sanitizer; `app/api/plan/route.ts` parses through a shared request helper; `lib/rate-limit.ts` bounds memory; `lib/llm.ts` validates model output and tries configured providers.
- **Vayu:** `api/_lib/requestBody.ts` limits bytes while reading; `api/plan.ts` uses nested strict schemas, bounded values, method checks, output validation, and safe unavailable results; `api/_lib/gemini.ts` puts retry/timeout policy around provider calls.
- **Wayfare:** `src/server/security.ts` constructs nonce CSP and hardening headers; `src/server/respond.ts` emits stable error envelopes; handlers parse strict schemas; `src/ai/narrator.ts` has a deterministic fallback and sanitizes model text before display.
- **Wayfare key-handling caution:** `src/ai/client.ts` places the Gemini key in the endpoint query string. It is server-side, but query strings can be logged; prefer the provider's supported authorization header.
- **Delta/EcoStep:** `src/lib/config/env.ts` keeps server environment handling separate from client code; `backend/app/models.py` bounds numeric fields; `backend/app/insights/gemini.py` falls back to deterministic rules.
- **Carbon-Twin caution:** `next.config.ts` permits `unsafe-inline` and `unsafe-eval` for scripts and broad external images. `src/app/api/carbon-coach/route.ts` returns an exception message to the client and the inspected request schema is not `.strict()`. Do not copy those choices.

## MUST checklist

- Validate on the server boundary, not only in the browser. Reject unknown object keys; enforce supported content type and body byte/depth limits; bound string lengths, arrays, nested objects, finite numeric ranges, safe integer bounds, enums, dates/time zones, IDs, pagination, and file count/size/type/signature when those input types exist. Handle Unicode/control characters and canonicalize paths/identifiers before authorization. For URLs, allowlist schemes/hosts and block private/link-local destinations to prevent SSRF. Normalize only where the domain permits it.
- Give every external API a fixed host allowlist, bounded timeout, bounded output size, and explicit error mapping. Do not construct arbitrary fetch targets from user/model text.
- Keep provider keys server-only, read them from validated environment/secret storage, ignore real `.env` files, and never echo keys or raw upstream errors. Set `Cache-Control: no-store` for private/sensitive responses.
- Rate-limit expensive public endpoints. A process-local limiter is a single-instance safeguard only; use a shared store for multi-instance deployments, and derive client identity only from a configured trusted proxy.
- Return stable 4xx/5xx envelopes with safe public text and a server-side request ID. Never return stack traces, provider bodies, or unfiltered exception messages.
- Treat user text, retrieved documents, prior turns, and model output as untrusted. Keep core decisions/permissions outside the model; give no unnecessary tools; validate output against a schema and business rules; render as text, not raw HTML. Prompt delimiters are defense-in-depth, **not** a prompt-injection guarantee.
- Define CSP against actual assets: start with `default-src 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'none'; form-action 'self'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; connect-src 'self'`. Add only required origins. If inline scripts are necessary, use per-response nonces/hashes compatible with the rendering framework; do not use `unsafe-eval` in production. Test in report-only mode before enforcement when migrating.
- Also set `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`, and HTTPS-only HSTS in production; use `Cache-Control: no-store` where private data is returned. Keep `SECURITY.md` with scope, reporting channel, supported versions, and known limitations.

## Original boundary templates

```ts
import { z } from "zod";

export const InputSchema = z.strictObject({
  question: z.string().trim().min(1).max(500),
  count: z.number().int().min(1).max(20).optional(),
});

export function parseInput(value: unknown) {
  const parsed = InputSchema.safeParse(value);
  return parsed.success ? parsed.data : null;
}
```

```ts
const policy = [
  "default-src 'self'",
  "base-uri 'self'",
  "object-src 'none'",
  "frame-ancestors 'none'",
  "form-action 'self'",
  "script-src 'self'",
  "style-src 'self'",
  "img-src 'self'",
  "font-src 'self'",
  "connect-src 'self'",
].join("; ");
```

## Best-practice sources and evidence

- `STANDARD`: [OWASP Content Security Policy Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) recommends strict CSP approaches (nonce/hash) and defense against unsafe inline execution; [OWASP REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) covers request limits, 413/415 responses, safe headers, and `no-store`.
- `STANDARD`: [OWASP LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) says input screening and prompt labels are not complete defenses; validate permissions/actions and model output in trusted code.
- `OBSERVED: ≥5` projects expose input validation, provider boundaries, and error/fallback logic. This is not a claim that every repo includes every control above or that the evaluator rewards it.