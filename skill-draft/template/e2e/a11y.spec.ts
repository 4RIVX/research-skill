import { expect, test } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";

test("no-key primary flow is keyboard reachable and has no axe violations", async ({ page }) => {
  await page.goto("/");
  await expect(page.getByRole("heading", { name: /challenge brief into a useful next step/i })).toBeVisible();
  await page.keyboard.press("Tab");
  await expect(page.getByRole("link", { name: "Skip to main content" })).toBeFocused();
  await page.keyboard.press("Tab");
  await expect(page.getByLabel("What do you need help with?")).toBeFocused();
  await page.getByLabel("What do you need help with?").fill("Show a brief-grounded demo step.");
  await page.getByRole("button", { name: "Get an answer" }).click();
  await expect(page.getByText(/Demo mode: adapt this deterministic response/)).toBeVisible();
  const results = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21aa", "wcag22aa"])
    .analyze();
  expect(results.violations).toEqual([]);
});