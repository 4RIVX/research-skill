"""Regression tests for the supplied report and weighted roll-up."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
PROJECT_ROOT = SKILL_ROOT.parent
sys.path.insert(0, str(SKILL_ROOT / "scripts"))

from parse_judge_report import PARAMETERS, parse_report  # noqa: E402


class JudgeReportTests(unittest.TestCase):
    def test_supplied_report_has_21_criteria_and_reproduces_69_75(self) -> None:
        report = PROJECT_ROOT / "evidence" / "judge-report-legal-69.75.txt"
        result = parse_report(report.read_text(encoding="utf-8"))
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
        report = (PROJECT_ROOT / "evidence" / "judge-report-legal-69.75.txt").read_text(encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Expected 21 unique criteria"):
            parse_report(report.replace("Project Structure\n9 / 10", "Project Structure\nscore unavailable", 1))


if __name__ == "__main__":
    unittest.main()