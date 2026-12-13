import test from "node:test";
import assert from "node:assert/strict";
import { calculateRentalShare } from "../src/domain.mjs";

test("divides a sample daily cost across a community group", () => {
  const result = calculateRentalShare({ dailySampleCost: 900, households: 3 });
  assert.equal(result.perHousehold, 300);
  assert.equal(result.households, 3);
});

test("rounds the shared amount to cents", () => {
  assert.equal(calculateRentalShare({ dailySampleCost: 1000, households: 3 }).perHousehold, 333.33);
});

test("rejects invalid costs and group sizes", () => {
  assert.throws(() => calculateRentalShare({ dailySampleCost: 0, households: 2 }), RangeError);
  assert.throws(() => calculateRentalShare({ dailySampleCost: 100, households: 0 }), RangeError);
  assert.throws(() => calculateRentalShare({ dailySampleCost: 100, households: 9 }), RangeError);
});