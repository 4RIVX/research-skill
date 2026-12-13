import { calculateRentalShare } from "../src/domain.mjs";
import { EQUIPMENT } from "../src/data.mjs";

const cards = document.querySelector("#equipment");
const tool = document.querySelector("#tool");
const form = document.querySelector("#share-form");
const households = document.querySelector("#households");
const status = document.querySelector("#status");
const result = document.querySelector("#result");

for (const item of EQUIPMENT) {
  const card = document.createElement("article");
  const heading = document.createElement("h3");
  heading.textContent = item.name;
  const detail = document.createElement("p");
  detail.textContent = `${item.use}. Sample amount: ₹${item.dailySampleCost} per day.`;
  card.append(heading, detail);
  cards.append(card);

  const option = document.createElement("option");
  option.value = item.id;
  option.textContent = `${item.name} — sample ₹${item.dailySampleCost}/day`;
  tool.append(option);
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const selected = EQUIPMENT.find((item) => item.id === tool.value);
  if (!selected) {
    status.textContent = "Choose an item from the sample list.";
    return;
  }
  try {
    const share = calculateRentalShare({ dailySampleCost: selected.dailySampleCost, households: Number(households.value) });
    result.textContent = `Illustrative share: ₹${share.perHousehold.toFixed(2)} per household for one sample day.`;
    status.textContent = "Estimate only: no booking was made and local availability was not checked.";
  } catch (error) {
    result.textContent = "";
    status.textContent = error instanceof Error ? error.message : "Could not calculate this sample.";
  }
});