// @ts-check

/** @typedef {{ slope: number, intercept: number }} LineExperiment */
const INPUT_X = [-2, -1, 0, 1, 2];

/** @param {LineExperiment} experiment */
export function calculateExperiment(experiment) {
  const { slope, intercept } = experiment;
  if (!Number.isFinite(slope) || slope < -3 || slope > 3) throw new RangeError("Slope must be between -3 and 3.");
  if (!Number.isFinite(intercept) || intercept < -4 || intercept > 4) throw new RangeError("Intercept must be between -4 and 4.");
  const points = INPUT_X.map((x) => ({ x, y: slope * x + intercept }));
  const trend = slope > 0 ? "rises" : slope < 0 ? "falls" : "stays level";
  return { points, valueAtTwo: slope * 2 + intercept, trend };
}