/* @vitest-environment node */
import { mkdtemp, rm, writeFile } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import request from "supertest";
import { describe, expect, it, vi } from "vitest";
import { createApp } from "./app.js";

describe("POST /api/answer", () => {
  it("returns a labeled no-key demo and security headers", async () => {
    const response = await request(createApp({ provider: null })).post("/api/answer").send({ question: "How do I start?" });
    expect(response.status).toBe(200);
    expect(response.body.source).toBe("demo");
    expect(response.headers["content-security-policy"]).toContain("object-src 'none'");
    expect(response.headers["x-content-type-options"]).toBe("nosniff");
    expect(response.headers["cache-control"]).toBe("no-store");
    expect(response.headers["x-request-id"]).toBeTruthy();
  });

  it("calls a provider only for valid strict input", async () => {
    const provider = vi.fn(async () => "Verified response");
    const app = createApp({ provider });
    const invalid = await request(app).post("/api/answer").send({ question: "Question", extra: true });
    expect(invalid.status).toBe(400);
    expect(provider).not.toHaveBeenCalled();

    const valid = await request(app).post("/api/answer").send({ question: "  Question  " });
    expect(valid.status).toBe(200);
    expect(valid.body).toEqual({ answer: "Verified response", source: "gemini" });
    expect(provider).toHaveBeenCalledWith("Question", expect.any(AbortSignal));
  });

  it("maps malformed JSON, unsupported media type, and oversized input to safe codes", async () => {
    const app = createApp({ provider: null });
    const malformed = await request(app).post("/api/answer").set("Content-Type", "application/json").send("{broken");
    expect(malformed.status).toBe(400);
    expect(malformed.body.error.code).toBe("invalid_json");

    const wrongType = await request(app).post("/api/answer").set("Content-Type", "text/plain").send("question");
    expect(wrongType.status).toBe(415);
    expect(wrongType.body.error.code).toBe("unsupported_media_type");

    const oversizedBody = JSON.stringify({ question: "x".repeat(17_000) });
    const oversized = await request(app).post("/api/answer").set("Content-Type", "application/json").send(oversizedBody);
    expect(oversized.status).toBe(413);
    expect(oversized.body.error.code).toBe("payload_too_large");
  });

  it("rate limits requests with a Retry-After response", async () => {
    const app = createApp({ provider: null, limit: 1, windowMs: 60_000 });
    expect((await request(app).post("/api/answer").send({ question: "First" })).status).toBe(200);
    const limited = await request(app).post("/api/answer").send({ question: "Second" });
    expect(limited.status).toBe(429);
    expect(limited.headers["retry-after"]).toBeTruthy();
  });

  it("never returns provider exception details", async () => {
    const response = await request(createApp({ provider: async () => { throw new Error("private upstream detail"); } }))
      .post("/api/answer").send({ question: "Question" });
    expect(response.status).toBe(200);
    expect(response.body.source).toBe("fallback");
    expect(response.body.answer).toContain("No AI-generated answer was produced");
    expect(JSON.stringify(response.body)).not.toContain("private upstream detail");
  });

  it("maps unexpected handler failures to a generic 500 response", async () => {
    const response = await request(createApp({
      provider: null,
      answer: async () => { throw new Error("private implementation detail"); },
    })).post("/api/answer").send({ question: "Question" });
    expect(response.status).toBe(500);
    expect(response.body.error.code).toBe("internal_error");
    expect(JSON.stringify(response.body)).not.toContain("private implementation detail");
  });
});

describe("GET /api/health", () => {
  it("returns a non-cacheable health response", async () => {
    const response = await request(createApp({ provider: null })).get("/api/health");
    expect(response.status).toBe(200);
    expect(response.body).toEqual({ ok: true });
    expect(response.headers["cache-control"]).toBe("no-store");
  });
});

describe("static shell and safe deployment headers", () => {
  it("serves the configured built shell and returns a stable 404", async () => {
    const directory = await mkdtemp(join(tmpdir(), "promptwars-template-"));
    try {
      await writeFile(join(directory, "index.html"), "<main>starter shell</main>", "utf8");
      const app = createApp({ provider: null, staticDirectory: directory });
      const home = await request(app).get("/");
      expect(home.status).toBe(200);
      expect(home.text).toContain("starter shell");
      const missing = await request(app).get("/api/missing");
      expect(missing.status).toBe(404);
      expect(missing.body.error.code).toBe("not_found");
    } finally {
      await rm(directory, { recursive: true, force: true });
    }
  });

  it("adds HSTS only when the server is configured for production", async () => {
    const previous = process.env.NODE_ENV;
    process.env.NODE_ENV = "production";
    try {
      const response = await request(createApp({ provider: null })).get("/api/health");
      expect(response.headers["strict-transport-security"]).toBe("max-age=31536000");
    } finally {
      if (previous === undefined) delete process.env.NODE_ENV;
      else process.env.NODE_ENV = previous;
    }
  });

  it("uses the no-key adapter when no provider is injected", async () => {
    const previous = process.env.GEMINI_API_KEY;
    delete process.env.GEMINI_API_KEY;
    try {
      const response = await request(createApp()).post("/api/answer").send({ question: "Demo" });
      expect(response.status).toBe(200);
      expect(response.body.source).toBe("demo");
    } finally {
      if (previous === undefined) delete process.env.GEMINI_API_KEY;
      else process.env.GEMINI_API_KEY = previous;
    }
  });
});