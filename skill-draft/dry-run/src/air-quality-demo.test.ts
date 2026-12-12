import { describe, expect, it } from "vitest";
import { makeDemoPlan } from "./air-quality-demo";

describe("makeDemoPlan", () => {
  it("returns three labeled demo suggestions", () => {
    const plan = makeDemoPlan({ hasChildren: true, usesPublicTransit: false });
    expect(plan).toHaveLength(3);
    expect(plan.every((item) => item.startsWith("Demo:"))).toBe(true);
  });

  it("selects a distinct household routine", () => {
    expect(makeDemoPlan({ hasChildren: true, usesPublicTransit: true })[0])
      .toContain("indoor activity");
    expect(makeDemoPlan({ hasChildren: false, usesPublicTransit: true })[0])
      .toContain("before outdoor exercise");
  });
});