import { z } from "zod";

export const AnswerRequestSchema = z.strictObject({
  question: z.string().trim().min(1).max(500),
});

export const AnswerTextSchema = z.string().trim().min(1).max(2_000);

export const AnswerResponseSchema = z.strictObject({
  answer: AnswerTextSchema,
  source: z.enum(["gemini", "demo"]),
});

export const GeminiResponseSchema = z.object({
  candidates: z.array(
    z.object({
      content: z.object({
        parts: z.array(z.object({ text: z.string().max(8_000) })).min(1),
      }),
    }),
  ).min(1),
});

export type AnswerResponse = z.infer<typeof AnswerResponseSchema>;