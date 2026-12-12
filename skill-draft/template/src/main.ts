export function showDemoGuidance(input: string): string {
  const normalized = input.trim();
  if (!normalized) return "Enter a question to see the local demo response.";
  return `Demo response for: ${normalized}. Replace this deterministic example with a validated, brief-grounded workflow.`;
}

export function attachDemoControls(root: ParentNode): void {
  const button = root.querySelector<HTMLButtonElement>("#answer");
  const question = root.querySelector<HTMLInputElement>("#question");
  const result = root.querySelector<HTMLOutputElement>("#result");
  if (!button || !question || !result) return;

  button.addEventListener("click", () => {
    result.textContent = showDemoGuidance(question.value);
  });
}

if (typeof document !== "undefined") attachDemoControls(document);