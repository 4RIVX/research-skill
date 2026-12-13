// @ts-check

/** @typedef {{ dailySampleCost: number, households: number }} RentalShareInput */

/** @param {RentalShareInput} input */
export function calculateRentalShare(input) {
  const { dailySampleCost, households } = input;
  if (!Number.isFinite(dailySampleCost) || dailySampleCost <= 0 || dailySampleCost > 25_000) {
    throw new RangeError("Sample cost must be greater than zero and at most 25,000.");
  }
  if (!Number.isInteger(households) || households < 1 || households > 8) {
    throw new RangeError("Choose between 1 and 8 households.");
  }
  return { dailySampleCost, households, perHousehold: Math.round((dailySampleCost / households) * 100) / 100 };
}