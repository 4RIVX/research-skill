import "dotenv/config";
import { createGoogleProvider } from "./assistant.js";
import { createApp } from "./app.js";
import { loadServerEnvironment } from "./env.js";

const config = loadServerEnvironment();
const provider = createGoogleProvider(config.GEMINI_API_KEY);

createApp({ provider }).listen(config.PORT, "0.0.0.0", () => {
  console.log(`PromptWars starter API listening on ${config.PORT}`);
});