import { calculateExperiment } from "../src/domain.mjs";

const slope = document.querySelector("#slope");
const intercept = document.querySelector("#intercept");
const slopeValue = document.querySelector("#slope-value");
const interceptValue = document.querySelector("#intercept-value");
const line = document.querySelector("#line");
const status = document.querySelector("#status");
const result = document.querySelector("#result");
const description = document.querySelector("#plot-description");

function render() {
  const currentSlope = Number(slope.value);
  const currentIntercept = Number(intercept.value);
  const experiment = calculateExperiment({ slope: currentSlope, intercept: currentIntercept });
  const points = experiment.points.map(({ x, y }) => `${(x + 2) * 75},${90 - y * 9}`).join(" ");
  line.setAttribute("points", points);
  slopeValue.value = String(currentSlope);
  interceptValue.value = String(currentIntercept);
  description.textContent = `The line ${experiment.trend} as x increases; when x is 2, y is ${experiment.valueAtTwo}.`;
  status.textContent = `Changed slope to ${currentSlope} and intercept to ${currentIntercept}.`;
  result.textContent = `When x is 2, the rule gives y = ${experiment.valueAtTwo}. The line ${experiment.trend} as x grows.`;
}

slope.addEventListener("input", render);
intercept.addEventListener("input", render);
render();