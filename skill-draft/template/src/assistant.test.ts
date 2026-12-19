import { describe, expect, it, vi } from "vitest";
import { answerQuestion, createGoogleProvider } from "./assistant.js";

describe("optional Gemini adapter and fallback", () => {
  it("keeps the no-key path deterministic", async () => {
    expect(createGoogleProvider(" ")).toBeNull();
    await expect(answerQuestion("Plan a demo", null)).resolves.toEqual({
      answer: "Demo mode: adapt this deterministic response to the active brief and its verified facts.",
      source: "demo",
    });
  });

  it("sends the key in a header and validates the provider payload", async () => {
    const fetcher = vi.fn<typeof fetch>().mockResolvedValue(
      new Response(JSON.stringify({ candidates: [{ content: { parts: [{ text: "A brief-grounded answer." }] } }] }), { status: 200 }),
    );
    const provider = createGoogleProvider("test-only-key", fetcher);
    expect(provider).not.toBeNull();
    await expect(provider!("Question", AbortSignal.timeout(1_000))).resolves.toBe("A brief-grounded answer.");
    const [url, init] = fetcher.mock.calls[0]!;
    expect(url).not.toContain("test-only-key");
    expect(new Headers(init?.headers).get("x-goog-api-key")).toBe("test-only-key");
  });

  it("returns a clearly labeled failure notice after provider failures, malformed output, or excessive output", async () => {
    await expect(answerQuestion("Question", async () => { throw new Error("upstream secret"); }))
      .resolves.toMatchObject({ source: "fallback", answer: expect.stringContaining("No AI-generated answer was produced") });
    await expect(answerQuestion("Question", async () => "x".repeat(2_001)))
      .resolves.toMatchObject({ source: "fallback" });

    const provider = createGoogleProvider("key", vi.fn<typeof fetch>().mockResolvedValue(
      new Response(JSON.stringify({ candidates: [] }), { status: 200 }),
    ));
    await expect(answerQuestion("Question", provider)).resolves.toMatchObject({ source: "fallback" });

    const malformedJson = createGoogleProvider("key", vi.fn<typeof fetch>().mockResolvedValue(
      new Response("{not-json", { status: 200 }),
    ));
    await expect(answerQuestion("Question", malformedJson)).resolves.toMatchObject({ source: "fallback" });

    const oversizedResponse = createGoogleProvider("key", vi.fn<typeof fetch>().mockResolvedValue(
      new Response("x".repeat(65_000), { status: 200 }),
    ));
    await expect(answerQuestion("Question", oversizedResponse)).resolves.toMatchObject({ source: "fallback" });

    const unavailable = createGoogleProvider("key", vi.fn<typeof fetch>().mockResolvedValue(
      new Response("provider unavailable", { status: 503 }),
    ));
    await expect(answerQuestion("Question", unavailable)).resolves.toMatchObject({ source: "fallback" });
  });
});