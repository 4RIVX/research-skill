import { z } from "zod";

export const AnswerRequestSchema = z.strictObject({
  question: z.string().trim().min(1).max(500),
});

export const AnswerTextSchema = z.string().trim().min(1).max(2_000);

export const AnswerResponseSchema = z.strictObject({
  answer: AnswerTextSchema,
  source: z.enum(["gemini", "demo", "fallback"]),
});

const OptionalApiKeySchema = z.preprocess(
  (value: unknown) => typeof value === "string" && value.trim() === "" ? undefined : value,
  z.string().trim().min(1).optional(),
);

export const ServerEnvironmentSchema = z.object({
  NODE_ENV: z.enum(["development", "test", "production"]).default("development"),
  PORT: z.coerce.number().int().min(1).max(65_535).default(4174),
  GEMINI_API_KEY: OptionalApiKeySchema,
  PROMPTWARS_DEMO_MODE: z.enum(["true", "false"]).default("false"),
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