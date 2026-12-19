"""Positive and negative fixtures for the static wiring checker."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from wiring_check import inspect_project  # noqa: E402


class WiringCheckTests(unittest.TestCase):
    def write(self, root: Path, relative: str, text: str) -> None:
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_api_ui_provider_chain_passes(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.write(root, "src/main.ts", 'fetch("/api/answer", { method: "POST" });')
            self.write(root, "src/app.ts", 'app.post("/api/answer", () => runAnswer(question, createGoogleProvider(key)));')
            self.write(root, "src/assistant.ts", 'export function createGoogleProvider() { return fetch("https://generativelanguage.googleapis.com"); }')
            result = inspect_project(root)
            self.assertTrue(result["passed"], result["errors"])

    def test_orphan_backend_and_keyword_facade_fail(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.write(root, "frontend/src/App.tsx", 'function handleAnalyze(text) { return LegalAnalyzer.analyzeContract(text); }')
            self.write(root, "frontend/src/legalAnalyzer.ts", 'function evaluateRisk(text) { return text.includes("termination") ? "high" : "low"; }')
            self.write(root, "backend/src/app.ts", 'app.post("/api/analyze", () => { return "ok"; });')
            self.write(root, "backend/src/ai.ts", 'export const client = "gemini";')
            result = inspect_project(root)
            self.assertFalse(result["passed"])
            self.assertTrue(any("no non-test client reference" in error for error in result["errors"]))
            self.assertTrue(any("does not visibly call" in error for error in result["errors"]))
            self.assertTrue(any("facade" in error.lower() for error in result["errors"]))

    def test_missing_model_client_fails_even_when_route_is_referenced(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.write(root, "src/main.ts", 'fetch("/api/answer");')
            self.write(root, "src/app.ts", 'app.post("/api/answer", () => "static answer");')
            result = inspect_project(root)
            self.assertFalse(result["passed"])
            self.assertTrue(any("No model-provider" in error for error in result["errors"]))


if __name__ == "__main__":
    unittest.main()