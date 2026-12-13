import { describe, expect, it } from "vitest";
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