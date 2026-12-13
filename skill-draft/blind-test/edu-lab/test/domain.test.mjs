import test from "node:test";
import assert from "node:assert/strict";
import { calculateExperiment } from "../src/domain.mjs";

test("calculates points and a sample output from the chosen equation", () => {
  const result = calculateExperiment({ slope: 2, intercept: 1 });
  assert.deepEqual(result.points[0], { x: -2, y: -3 });
  assert.equal(result.valueAtTwo, 5);
  assert.equal(result.trend, "rises");
});

test("shows how changing slope and intercept affects the result", () => {
  assert.equal(calculateExperiment({ slope: 0, intercept: 3 }).trend, "stays level");
  assert.equal(calculateExperiment({ slope: -1, intercept: 2 }).valueAtTwo, 0);
  assert.equal(calculateExperiment({ slope: 1, intercept: 2 }).valueAtTwo, 4);
});

test("rejects values outside the displayed controls", () => {
  assert.throws(() => calculateExperiment({ slope: 4, intercept: 0 }), RangeError);
  assert.throws(() => calculateExperiment({ slope: 0, intercept: -5 }), RangeError);
});