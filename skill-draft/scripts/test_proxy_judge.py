"""Tests for the read-only, non-scoring proxy inventory."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

from proxy_judge import audit_project, exclusive_weighted_rollup  # noqa: E402


class ProxyJudgeTests(unittest.TestCase):
    def write(self, root: Path, relative: str, text: str) -> None:
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def test_inventory_cites_files_and_never_predicts_a_score(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.write(root, "README.md", "## Brief-to-code evidence map\n| requirement | feature | code | test |\n")
            self.write(root, ".env.example", "GEMINI_API_KEY=\n")
            self.write(root, "tsconfig.json", '{"compilerOptions":{"strict":true}}')
            self.write(root, "src/env.ts", 'const env = z.object({ GEMINI_API_KEY: z.string() });')
            self.write(root, "src/schemas.ts", 'export const schema = z.strictObject({ question: z.string() });')
            self.write(root, "src/page.tsx", '<a href="#main">Skip link</a><main id="main" aria-live="polite"></main>')
            self.write(root, "src/page.test.ts", 'it("checks a requirement", () => {});')
            self.write(root, "src/main.ts", 'fetch("/api/answer");')
            self.write(root, "src/app.ts", 'app.post("/api/answer", () => runAnswer(question, createGoogleProvider(key)));')
            self.write(root, "src/assistant.ts", 'export function createGoogleProvider() { return fetch("https://generativelanguage.googleapis.com"); }')
            brief = root / "BRIEF.md"
            brief.write_text("The app shall help a participant.", encoding="utf-8")
            result = audit_project(root, brief)
            self.assertIn("not a score", result["result_type"])
            self.assertTrue(result["facts"]["requirement_map_in_readme"])
            self.assertTrue(result["facts"]["wiring_check"]["passed"])
            self.assertEqual(result["facts"]["criteria_count_in_report_reference"], 21)
            self.assertEqual(len(result["facts"]["criterion_checklist"]), 22)
            self.assertTrue(any("Deployment behavior" in gap for gap in result["gaps"]))

    def test_brief_candidates_and_exclusive_rollup_are_explicitly_bounded(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.write(root, "src/main.js", "console.log('hello');")
            brief = root / "BRIEF.md"
            brief.write_text("Build an assistant that helps families.\n- The app must show sourced air data.\n- The app should explain choices.", encoding="utf-8")
            result = audit_project(root, brief)
            self.assertEqual(result["facts"]["problem_specific_candidate_count"], 3)
            self.assertEqual(str(exclusive_weighted_rollup({
                "Problem Statement Alignment": 20, "Code Quality": 85, "Security": 95,
                "Efficiency": 90, "Testing": 95, "Accessibility": 95,
            })), "69.75")

    def test_missing_evidence_is_reported_as_gaps(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            self.write(root, "src/main.js", "console.log('hello');")
            result = audit_project(root)
            self.assertTrue(result["manual_review_required"])
            self.assertGreaterEqual(len(result["gaps"]), 7)
            self.assertIn("No test/spec files", " ".join(result["gaps"]))


if __name__ == "__main__":
    unittest.main()