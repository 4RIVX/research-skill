"""Tests for the static Code Quality audit inventory."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cq_audit import audit_project  # noqa: E402


class CodeQualityAuditTests(unittest.TestCase):
    def test_reports_python_function_and_typescript_review_signals(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "tsconfig.json").write_text('{"compilerOptions":{"strict":true}}', encoding="utf-8")
            (root / "src").mkdir()
            (root / "src" / "app.ts").write_text("const result: any = value;\n// @ts-ignore\nconst run = () => true;\n", encoding="utf-8")
            (root / "logic.py").write_text("def too_long():\n" + "    value = 1\n" * 55 + "    return value\n", encoding="utf-8")
            (root / "tests").mkdir()
            (root / "tests" / "test_logic.py").write_text("def test_smoke():\n    assert True\n", encoding="utf-8")
            result = audit_project(root)
            self.assertTrue(result["strict_typescript_configs"])
            self.assertEqual(len(result["long_python_functions"]), 1)
            self.assertTrue(result["typescript_any_occurrences"])
            self.assertTrue(result["typescript_suppressions"])
            self.assertIn("not a score", result["result_type"])


if __name__ == "__main__":
    unittest.main()