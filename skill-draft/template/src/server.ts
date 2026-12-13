import "dotenv/config";
import { createApp } from "./app.js";

const port = Number(process.env.PORT ?? 4174);
if (!Number.isInteger(port) || port < 1 || port > 65_535) {
  throw new RangeError("PORT must be a valid TCP port.");
}

createApp().listen(port, "0.0.0.0", () => {
  console.log(`PromptWars starter API listening on ${port}`);
});