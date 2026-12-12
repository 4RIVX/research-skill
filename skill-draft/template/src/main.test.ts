import { describe, expect, it } from "vitest";
import { attachDemoControls, showDemoGuidance } from "./main";

describe("showDemoGuidance", () => {
  it("asks for input when the value is blank", () => {
    expect(showDemoGuidance("  ")).toContain("Enter a question");
  });

  it("returns deterministic guidance for a question", () => {
    expect(showDemoGuidance("How can I plan?"))
      .toContain("Demo response for: How can I plan?");
  });

  it("updates the live output when the demo button is clicked", () => {
    document.body.innerHTML = `
      <label for="question">Your question</label>
      <input id="question" />
      <button id="answer" type="button">Show demo guidance</button>
      <output id="result" aria-live="polite"></output>
    `;
    attachDemoControls(document);

    const input = document.querySelector<HTMLInputElement>("#question");
    const button = document.querySelector<HTMLButtonElement>("#answer");
    const result = document.querySelector<HTMLOutputElement>("#result");
    expect(input).not.toBeNull();
    expect(button).not.toBeNull();
    expect(result).not.toBeNull();
    input!.value = "How is the air today?";
    button!.click();
    expect(result!.textContent).toContain("Demo response for: How is the air today?");
  });
});