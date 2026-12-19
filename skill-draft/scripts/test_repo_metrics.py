"""Tests for the read-only project metrics inventory."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repo_metrics import collect_metrics  # noqa: E402


class RepoMetricsTests(unittest.TestCase):
    def test_inventory_counts_docs_tests_deps_and_largest_files_without_execution(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "README.md").write_text(
                "# Demo\n## Requirements\nA small project.\n```sh\n# install deps\n```\n",
                encoding="utf-8",
            )
            (root / "package.json").write_text('{"dependencies":{"zod":"1.0"},"devDependencies":{"vitest":"1.0"}}', encoding="utf-8")
            (root / "src").mkdir()
            (root / "src" / "app.ts").write_text("export function run() { return true; }\n", encoding="utf-8")
            (root / "tests").mkdir()
            (root / "tests" / "app.test.ts").write_text("it('works', () => {});", encoding="utf-8")
            (root / "node_modules").mkdir()
            (root / "node_modules" / "ignored.js").write_text("x" * 1000, encoding="utf-8")
            result = collect_metrics(root)
            self.assertEqual(result["test_file_count"], 1)
            self.assertEqual(result["declared_dependency_names_unique"], 2)
            self.assertIn("Requirements", result["readme_sections"])
            self.assertNotIn("install deps", result["readme_sections"])
            self.assertTrue(result["inventory_only"])
            self.assertFalse(any("node_modules" in item["path"] for item in result["largest_files"]))


if __name__ == "__main__":
    unittest.main()