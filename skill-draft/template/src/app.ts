import { randomUUID } from "node:crypto";
import express, { type ErrorRequestHandler } from "express";
import { resolve } from "node:path";
import { answerQuestion, createGoogleProvider, type AnswerProvider } from "./assistant.js";
import { FixedWindowRateLimiter } from "./rate-limit.js";
import { AnswerRequestSchema } from "./schemas.js";

const MAX_BODY_BYTES = "16kb";
const CSP = [
  "default-src 'self'",
  "base-uri 'self'",
  "object-src 'none'",
  "frame-ancestors 'none'",
  "form-action 'self'",
  "script-src 'self'",
  "style-src 'self'",
  "img-src 'self' data:",
  "font-src 'self'",
  "connect-src 'self'",
].join("; ");

export type AppOptions = {
  provider?: AnswerProvider | null;
  answer?: typeof answerQuestion;
  limit?: number;
  windowMs?: number;
  staticDirectory?: string;
};

export function createApp(options: AppOptions = {}) {
  const app = express();
  app.disable("x-powered-by");
  const limiter = new FixedWindowRateLimiter(options.limit ?? 20, options.windowMs ?? 60_000);
  const provider = options.provider === undefined
    ? createGoogleProvider(process.env.GEMINI_API_KEY)
    : options.provider;
  const runAnswer = options.answer ?? answerQuestion;

  app.use((_request, response, next) => {
    response.setHeader("X-Request-Id", randomUUID());
    response.setHeader("Content-Security-Policy", CSP);
    response.setHeader("X-Content-Type-Options", "nosniff");
    response.setHeader("X-Frame-Options", "DENY");
    response.setHeader("Referrer-Policy", "strict-origin-when-cross-origin");
    response.setHeader("Permissions-Policy", "camera=(), microphone=(), geolocation=()");
    if (process.env.NODE_ENV === "production") {
      response.setHeader("Strict-Transport-Security", "max-age=31536000");
    }
    next();
  });
  app.use(express.json({ limit: MAX_BODY_BYTES, strict: true }));

  app.get("/api/health", (_request, response) => {
    response.setHeader("Cache-Control", "no-store");
    response.json({ ok: true });
  });

  app.post("/api/answer", (request, response) => {
    response.setHeader("Cache-Control", "no-store");
    if (!request.is("application/json")) {
      response.status(415).json({ error: { code: "unsupported_media_type", message: "Send a JSON request." } });
      return;
    }

    const decision = limiter.check(request.ip || request.socket.remoteAddress || "unknown");
    response.setHeader("RateLimit-Limit", String(limiter.limit));
    response.setHeader("RateLimit-Remaining", String(decision.remaining));
    if (!decision.allowed) {
      response.setHeader("Retry-After", String(decision.retryAfterSeconds));
      response.status(429).json({ error: { code: "rate_limited", message: "Too many requests. Try again shortly." } });
      return;
    }

    const parsed = AnswerRequestSchema.safeParse(request.body);
    if (!parsed.success) {
      response.status(400).json({ error: { code: "invalid_request", message: "Check the request fields and try again." } });
      return;
    }

    void runAnswer(parsed.data.question, provider)
      .then((answer) => response.status(200).json(answer))
      .catch(() => response.status(500).json({ error: { code: "internal_error", message: "An unexpected error occurred." } }));
  });

  const webRoot = options.staticDirectory ?? resolve(process.cwd(), "dist");
  app.use(express.static(webRoot, { index: false }));
  app.get("/", (_request, response) => {
    response.sendFile(resolve(webRoot, "index.html"), (error) => {
      if (error && !response.headersSent) {
        response.status(404).json({ error: { code: "not_found", message: "The app page is unavailable." } });
      }
    });
  });

  app.use((_request, response) => {
    response.status(404).json({ error: { code: "not_found", message: "The requested resource was not found." } });
  });

  const errorHandler: ErrorRequestHandler = (error: unknown, _request, response, _next) => {
    if (response.headersSent) {
      _next(error);
      return;
    }
    const details = error && typeof error === "object"
      ? error as { status?: unknown; type?: unknown }
      : {};
    response.setHeader("Cache-Control", "no-store");
    if (details.status === 413 || details.type === "entity.too.large") {
      response.status(413).json({ error: { code: "payload_too_large", message: "The request is too large." } });
      return;
    }
    if (details.status === 400 || details.type === "entity.parse.failed") {
      response.status(400).json({ error: { code: "invalid_json", message: "The request body is not valid JSON." } });
      return;
    }
    response.status(500).json({ error: { code: "internal_error", message: "An unexpected error occurred." } });
  };
  app.use(errorHandler);

  return app;
}