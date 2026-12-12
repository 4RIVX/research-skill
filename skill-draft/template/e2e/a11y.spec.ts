import { expect, test } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

test("demo is keyboard discoverable and has no automated axe violations", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: "PromptWars Starter" })).toBeVisible();
  await page.keyboard.press("Tab");
  await expect(page.getByLabel("Your question")).toBeFocused();
  const results = await new AxeBuilder({ page }).analyze();
  expect(results.violations).toEqual([]);
});