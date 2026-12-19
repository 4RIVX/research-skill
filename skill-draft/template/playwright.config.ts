import { defineConfig, devices } from "@playwright/test";

export default defineConfig({
  testDir: "./e2e",
  use: { ...devices["Desktop Chrome"], baseURL: "http://127.0.0.1:4173" },
  webServer: [
    {
      command: "npm run dev:api",
      url: "http://127.0.0.1:4174/api/health",
      reuseExistingServer: !process.env.CI,
      env: { ...process.env, NODE_ENV: "test", PROMPTWARS_DEMO_MODE: "true" },
    },
    {
      command: "npm run dev:web",
      url: "http://127.0.0.1:4173",
      reuseExistingServer: !process.env.CI,
    },
  ],
});