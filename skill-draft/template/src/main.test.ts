import { beforeEach, describe, expect, it, vi } from "vitest";
import { mountApp } from "./main.js";

const markup = `
  <form id="answer-form">
    <textarea id="question"></textarea>
    <button id="submit" type="submit">Get an answer</button>
  </form>
  <p id="mode"></p><p id="result"></p><p id="error" hidden></p>
`;

function mount(fetcher: typeof fetch) {
  document.body.innerHTML = markup;
  mountApp(document, fetcher);
  return {
    form: document.querySelector<HTMLFormElement>("#answer-form")!,
    question: document.querySelector<HTMLTextAreaElement>("#question")!,
    result: document.querySelector<HTMLElement>("#result")!,
    error: document.querySelector<HTMLElement>("#error")!,
  };
}

describe("browser flow", () => {
  beforeEach(() => {
    document.body.innerHTML = "";
  });

  it("requires non-empty input before making a request", () => {
    const fetcher = vi.fn<typeof fetch>();
    const ui = mount(fetcher);
    ui.form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
    expect(ui.error.textContent).toContain("Enter a question");
    expect(fetcher).not.toHaveBeenCalled();
  });

  it("sends the primary user flow to the server API and renders its model result", async () => {
    const fetcher = vi.fn<typeof fetch>().mockResolvedValue(
      new Response(JSON.stringify({ answer: "Provider result", source: "gemini" }), { status: 200 }),
    );
    const ui = mount(fetcher);
    ui.question.value = "How can I map this brief?";
    ui.form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
    await vi.waitFor(() => expect(ui.result.textContent).toBe("Provider result"));
    expect(fetcher).toHaveBeenCalledWith("/api/answer", expect.objectContaining({
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: "How can I map this brief?" }),
    }));
    expect(document.querySelector("#mode")?.textContent).toContain("Gemini response");
  });

  it("renders provider text as text, never as HTML", async () => {
    const fetcher = vi.fn<typeof fetch>().mockResolvedValue(
      new Response(JSON.stringify({ answer: "<img src=x onerror=alert(1)>", source: "gemini" }), { status: 200 }),
    );
    const ui = mount(fetcher);
    ui.question.value = "How do I start?";
    ui.form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
    await vi.waitFor(() => expect(ui.result.textContent).toContain("<img"));
    expect(ui.result.querySelector("img")).toBeNull();
  });

  it("rejects malformed success bodies and reports HTTP failures safely", async () => {
    const fetcher = vi.fn<typeof fetch>().mockResolvedValue(
      new Response(JSON.stringify({ answer: "", source: "demo" }), { status: 200 }),
    );
    const ui = mount(fetcher);
    ui.question.value = "A valid question";
    ui.form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
    await vi.waitFor(() => expect(ui.error.textContent).toContain("invalid response"));

    fetcher.mockResolvedValue(new Response("{}", { status: 429 }));
    ui.form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
    await vi.waitFor(() => expect(ui.error.textContent).toContain("could not be completed"));
  });

  it("shows a generic failure on network or malformed response", async () => {
    const fetcher = vi.fn<typeof fetch>().mockRejectedValue(new Error("secret-bearing failure"));
    const ui = mount(fetcher);
    ui.question.value = "A valid question";
    ui.form.dispatchEvent(new Event("submit", { bubbles: true, cancelable: true }));
    await vi.waitFor(() => expect(ui.error.textContent).toContain("Network error"));
    expect(ui.error.textContent).not.toContain("secret-bearing");
  });
});