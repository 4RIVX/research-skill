"""Regression tests for report parsing using a synthetic, portable fixture."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SKILL_ROOT / "scripts"))

from parse_judge_report import CRITERIA, PARAMETERS, parse_report  # noqa: E402


def synthetic_report() -> str:
    parameter_scores = {
        "Problem Statement Alignment": 20,
        "Code Quality": 85,
        "Security": 95,
        "Efficiency": 90,
        "Testing": 95,
        "Accessibility": 95,
    }
    lines = ["Weighted score", "69.75 / 100"]
    for name, score in parameter_scores.items():
        lines.extend([name, f"{score} / 100"])
    lines.extend(["Analyzer criteria", "21"])
    for name in sorted(CRITERIA):
        lines.extend([
            name,
            "9 / 10",
            "Synthetic criterion summary.",
            "Reasoning",
            "Synthetic rationale. To score higher, verify the criterion with a test.",
            "Citations",
            "1",
            "src/example.ts",
        ])
    return "\n".join(lines)


class JudgeReportTests(unittest.TestCase):
    def test_synthetic_report_has_21_criteria_and_reproduces_69_75(self) -> None:
        result = parse_report(synthetic_report())
        self.assertEqual(result["criterion_count_declared"], 21)
        self.assertEqual(len(result["criterion_scores"]), 21)
        self.assertTrue(all(item["reasoning"] for item in result["criteria"]))
        self.assertTrue(all(item["citations"] for item in result["criteria"]))
        self.assertEqual(result["weighted_total"], "69.75")

    def test_rollup_arithmetic_uses_all_six_parameter_weights(self) -> None:
        scores = {
            "Problem Statement Alignment": 20,
            "Code Quality": 85,
            "Security": 95,
            "Efficiency": 90,
            "Testing": 95,
            "Accessibility": 95,
        }
        total = sum(scores[name] * weight for name, weight in PARAMETERS.items())
        self.assertEqual(str(total), "69.75")

    def test_missing_criterion_is_not_silently_accepted(self) -> None:
        report = synthetic_report()
        with self.assertRaisesRegex(ValueError, "Expected 21 unique criteria"):
            parse_report(report.replace("Project Structure\n9 / 10", "Project Structure\nscore unavailable", 1))


if __name__ == "__main__":
    unittest.main()