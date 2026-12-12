import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
    environment: "jsdom",
    include: ["src/**/*.test.ts"],
    coverage: {
      provider: "v8",
      thresholds: { lines: 70, functions: 70, branches: 60, statements: 70 },
    },
  },
});