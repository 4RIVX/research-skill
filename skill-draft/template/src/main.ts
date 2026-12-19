import type { AnswerResponse } from "./schemas.js";

type Fetcher = typeof fetch;

function parseAnswer(value: unknown): AnswerResponse | null {
  if (!value || typeof value !== "object") return null;
  const candidate = value as { answer?: unknown; source?: unknown };
  if (
    typeof candidate.answer !== "string" ||
    candidate.answer.trim().length === 0 ||
    candidate.answer.length > 2_000 ||
    (candidate.source !== "gemini" && candidate.source !== "demo" && candidate.source !== "fallback")
  ) {
    return null;
  }
  return { answer: candidate.answer, source: candidate.source };
}

export function mountApp(root: ParentNode, fetcher: Fetcher = fetch.bind(globalThis)): void {
  const form = root.querySelector<HTMLFormElement>("#answer-form");
  const question = root.querySelector<HTMLTextAreaElement>("#question");
  const button = root.querySelector<HTMLButtonElement>("#submit");
  const mode = root.querySelector<HTMLElement>("#mode");
  const result = root.querySelector<HTMLElement>("#result");
  const error = root.querySelector<HTMLElement>("#error");
  if (!form || !question || !button || !mode || !result || !error) return;

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const text = question.value.trim();
    error.hidden = true;
    error.textContent = "";
    if (!text) {
      error.textContent = "Enter a question before continuing.";
      error.hidden = false;
      question.focus();
      return;
    }
    void submitQuestion(text, { fetcher, question, button, mode, result, error });
  });
}

type UiElements = {
  fetcher: Fetcher;
  question: HTMLTextAreaElement;
  button: HTMLButtonElement;
  mode: HTMLElement;
  result: HTMLElement;
  error: HTMLElement;
};

async function submitQuestion(text: string, ui: UiElements): Promise<void> {
  ui.button.disabled = true;
  ui.button.setAttribute("aria-busy", "true");
  ui.result.textContent = "Working…";
  try {
    const response = await ui.fetcher("/api/answer", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: text }),
    });
    const body: unknown = await response.json().catch(() => null);
    if (!response.ok) {
      ui.error.textContent = "The request could not be completed. Check the input and try again.";
      ui.error.hidden = false;
      ui.result.textContent = "No answer is available yet.";
      return;
    }
    const answer = parseAnswer(body);
    if (!answer) {
      ui.error.textContent = "The server returned an invalid response.";
      ui.error.hidden = false;
      ui.result.textContent = "No answer is available yet.";
      return;
    }
    ui.result.textContent = answer.answer;
    ui.mode.textContent = answer.source === "demo"
      ? "Local development demo — sample logic, not live data."
      : answer.source === "fallback"
        ? "Fallback notice — the AI service did not produce an answer."
        : "Gemini response — verify against the active brief.";
  } catch {
    ui.error.textContent = "Network error. Check your connection and try again.";
    ui.error.hidden = false;
    ui.result.textContent = "No answer is available yet.";
  } finally {
    ui.button.disabled = false;
    ui.button.removeAttribute("aria-busy");
  }
}

if (typeof document !== "undefined") mountApp(document);