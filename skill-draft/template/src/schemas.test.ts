import { describe, expect, it } from "vitest";
import { loadServerEnvironment } from "./env.js";
import { AnswerRequestSchema, AnswerResponseSchema } from "./schemas.js";

describe("API contracts", () => {
  it("trims a valid question and rejects blank or oversized input", () => {
    expect(AnswerRequestSchema.parse({ question: "  Help me plan  " }).question).toBe("Help me plan");
    expect(AnswerRequestSchema.safeParse({ question: "  " }).success).toBe(false);
    expect(AnswerRequestSchema.safeParse({ question: "x".repeat(501) }).success).toBe(false);
  });

  it("rejects unknown request keys and invalid output shape", () => {
    expect(AnswerRequestSchema.safeParse({ question: "Valid", isAdmin: true }).success).toBe(false);
    expect(AnswerResponseSchema.safeParse({ answer: "Okay", source: "remote" }).success).toBe(false);
    expect(AnswerResponseSchema.safeParse({ answer: "Okay", source: "demo", extra: "ignored" }).success).toBe(false);
  });
});

describe("server environment", () => {
  it("allows explicit no-key demo only outside production", () => {
    expect(loadServerEnvironment({ NODE_ENV: "development", PROMPTWARS_DEMO_MODE: "true" }).GEMINI_API_KEY).toBeUndefined();
    expect(() => loadServerEnvironment({ NODE_ENV: "production", PROMPTWARS_DEMO_MODE: "true" }))
      .toThrow("PROMPTWARS_DEMO_MODE cannot be enabled");
    expect(() => loadServerEnvironment({ NODE_ENV: "production", GEMINI_API_KEY: "server-secret", PROMPTWARS_DEMO_MODE: "true" }))
      .toThrow("PROMPTWARS_DEMO_MODE cannot be enabled");
  });

  it("requires a key or explicit local demo and validates the port", () => {
    expect(() => loadServerEnvironment({ NODE_ENV: "development" })).toThrow("GEMINI_API_KEY is required");
    expect(loadServerEnvironment({ NODE_ENV: "production", GEMINI_API_KEY: "server-secret" }).NODE_ENV)
      .toBe("production");
    expect(() => loadServerEnvironment({ NODE_ENV: "development", PROMPTWARS_DEMO_MODE: "true", PORT: "70000" }))
      .toThrow("PORT");
  });
});