import { ServerEnvironmentSchema } from "./schemas.js";

export type ServerEnvironment = ReturnType<typeof loadServerEnvironment>;

export function loadServerEnvironment(values: NodeJS.ProcessEnv = process.env) {
  const parsed = ServerEnvironmentSchema.safeParse(values);
  if (!parsed.success) {
    const invalidFields = parsed.error.issues.map((issue) => issue.path.join(".")).join(", ");
    throw new Error(`Server environment configuration is invalid: ${invalidFields}`);
  }

  const config = parsed.data;
  const localDemoAllowed = config.NODE_ENV !== "production" && config.PROMPTWARS_DEMO_MODE === "true";
  if (config.NODE_ENV === "production" && config.PROMPTWARS_DEMO_MODE === "true") {
    throw new Error("PROMPTWARS_DEMO_MODE cannot be enabled in production.");
  }
  if (!config.GEMINI_API_KEY && !localDemoAllowed) {
    throw new Error("GEMINI_API_KEY is required; no-key demo mode must be enabled only for local development/tests.");
  }
  return config;
}