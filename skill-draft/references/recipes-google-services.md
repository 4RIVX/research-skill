# Recipe — Google services and no-key mode

Google products are optional integrations, not a mandatory stack. Keep the product useful with no credentials and document exactly where each service runs.

## What the repos do

- **SmartStadium:** README architecture describes Gemini in the server assistant/report paths, Firestore for shared live operations, Cloud Run deployment, Secret Manager for credentials, and Cloud Logging. The API key/provider belongs in `server/src/lib/`; client calls go through `/api`.
- **Carbon-Twin:** `src/lib/gemini.ts` calls Gemini from server API routes and validates structured narrative output, but the inspected API route surfaces raw error text and missing-key behavior throws; do not copy without hardening.
- **AirWise:** README names Gemini and Claude providers behind server `/api` routes; its prompt/data/domain layers are separated. README reports provider fallback; source execution was not performed.
- **AirAlly:** `lib/llm.ts` builds server-side Gemini/Kimi/Groq providers and schema-validates model output; `app/api/plan/route.ts` invokes the adapter. Missing/failed models may yield a null plan rather than a deterministic plan, so its no-key behavior is not a universal model fallback.
- **Vayu:** `api/plan.ts` checks the server-side `GEMINI_API_KEY`, requests constrained output through `@google/genai`, and returns an explicit unavailable state when unconfigured; `src/pages/Dashboard.tsx` continues the deterministic UI.
- **Delta:** `src/lib/ai/client.ts` reads the key from validated server config and times out requests; `src/lib/config/env.ts` switches to demo/in-memory behavior when service config is absent; the API degrades quick-type to manual entry.
- **EcoStep:** `backend/app/insights/gemini.py` uses Vertex AI/ADC server-side and falls back to rules; `backend/app/config.py` centralizes service flags. README documents Cloud Run and Firestore.
- **Wayfare:** `src/ai/client.ts` calls Gemini only through a typed server client; `src/ai/narrator.ts` falls back to deterministic narration if there is no key, timeout, malformed output, or provider error. The route decision itself remains deterministic.

## MUST recipe

1. Keep Google API keys/service-account JSON exclusively in server environment or managed secrets; no `VITE_`/`NEXT_PUBLIC_` prefix for secrets, no key in a URL/query string, logs, screenshots, or README.
2. Validate env vars at startup/boundary; choose an explicit model/region and least-privilege service account. Separate AI endpoint from deterministic domain logic.
3. Send only minimal required context. Treat prompt text, retrieved documents, and model output as untrusted; do not send private identifiers by default.
4. Bound request time, retries, token/output length, input/history size, and spend; retry only transient errors and respect an overall deadline.
5. Parse structured output with a strict schema and domain rules before use. The model cannot authorize actions, calculate trusted facts, or make safety-critical decisions.
6. If no key, provider timeout, quota, malformed output, or safety validation failure occurs, keep the core workflow usable with deterministic demo/rule behavior. Label the source as `demo`, `rules`, `model`, or `unavailable`; never pretend a fallback is live data.
7. Mock the adapter in tests. Verify key-absent, success, invalid output, transient and permanent provider errors, timeout, and safe fallback without a live call.

## Original provider boundary sketch

```ts
import { z } from "zod";

export type AnswerSource = "gemini" | "demo";
export type AnswerProvider = (question: string, signal: AbortSignal) => Promise<string>;

export async function answerWithFallback(
  question: string,
  provider: AnswerProvider | null,
): Promise<{ answer: string; source: AnswerSource }> {
  if (!provider) return { answer: "Demo mode: adapt this response to the brief.", source: "demo" };
  try {
    const raw = await provider(question, AbortSignal.timeout(8_000));
    const answer = z.string().trim().min(1).max(2_000).parse(raw);
    return { answer, source: "gemini" };
  } catch {
    return { answer: "Demo mode: the model is unavailable; use the local workflow.", source: "demo" };
  }
}
```

`OBSERVED`: Gemini appears in ≥6 inspected projects; managed Google Cloud services appear in SmartStadium, Delta, and EcoStep. No service is required by this starter. A no-key path is an explicit reliability requirement; it does not prove a score effect.

## Google service wiring options

- **Gemini API / Vertex AI:** call from a server adapter only. For Gemini API, send the key in an authorization header where supported; for Vertex AI, prefer Application Default Credentials and a least-privilege service account. Validate endpoint/model/region from configuration rather than user input.
- **Firebase Authentication:** use the client SDK only for the public identity flow; verify ID tokens and authorization on the server. Never trust a client-supplied UID as permission.
- **Firestore:** access from a server repository or from a client only when Security Rules explicitly scope each record to the authenticated user. Validate document shape, retention, and access rules; use a deterministic in-memory adapter for no-key local mode.
- **Cloud Run:** deploy the API/container with a dedicated service identity, explicit resource/time limits, and secrets injected from Secret Manager. Do not bake credentials into the image or build arguments.
- **Cloud Logging / Monitoring:** log request IDs, durations, provider source, and error codes; redact prompts, personal data, tokens, and upstream response bodies. Configure alerting without logging secret-bearing payloads.

The reviewed README files mention these products; actual IAM, Firestore Rules, deployment wiring, and production behavior were not independently exercised in this research.