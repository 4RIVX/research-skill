#!/usr/bin/env python3
"""Tests for the safe starter scaffolder."""

from __future__ import annotations

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from scaffold import TEMPLATE_ROOT, main, scaffold


class ScaffoldTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.skill_root = self.root / "installed-skill"
        self.template_root = self.skill_root / "template"
        (self.template_root / ".github" / "workflows").mkdir(parents=True)
        (self.template_root / "README.md").write_text("starter readme", encoding="utf-8")
        (self.template_root / ".github" / "workflows" / "ci.yml").write_text("name: ci", encoding="utf-8")

    def tearDown(self) -> None:
        self.temporary.cleanup()

    def run_scaffold(self, target: Path, *, apply: bool = False) -> tuple[int, str]:
        output = io.StringIO()
        status = scaffold(
            target,
            apply=apply,
            template_root=self.template_root,
            skill_root=self.skill_root,
            output=output,
        )
        return status, output.getvalue()

    def test_preview_does_not_create_target_or_files(self) -> None:
        target = self.root / "new-repo"
        status, output = self.run_scaffold(target)

        self.assertEqual(status, 0)
        self.assertIn("Preview only", output)
        self.assertFalse(target.exists())

    def test_documented_dry_run_flag_is_accepted(self) -> None:
        target = self.root / "new-repo"
        output = io.StringIO()
        with redirect_stdout(output):
            status = main(["--target", str(target), "--dry-run"])

        self.assertEqual(status, 0)
        self.assertIn("Preview only", output.getvalue())
        self.assertFalse(target.exists())

    def test_apply_copies_hidden_and_nested_template_files(self) -> None:
        target = self.root / "new-repo"
        status, output = self.run_scaffold(target, apply=True)

        self.assertEqual(status, 0)
        self.assertEqual((target / "README.md").read_text(encoding="utf-8"), "starter readme")
        self.assertEqual((target / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8"), "name: ci")
        self.assertIn("Copied 2 starter file(s)", output)

    def test_installed_template_scaffolds_complete_project_in_temporary_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / "fresh-project"
            status = scaffold(target, apply=True)

            self.assertEqual(status, 0)
            self.assertTrue((target / "package.json").is_file())
            self.assertTrue((target / "package-lock.json").is_file())
            self.assertTrue((target / "src" / "main.ts").is_file())
            self.assertTrue((target / "e2e" / "a11y.spec.ts").is_file())
            self.assertTrue(TEMPLATE_ROOT.is_dir())

    def test_existing_files_are_preserved_while_missing_files_copy(self) -> None:
        target = self.root / "existing-repo"
        target.mkdir()
        (target / "README.md").write_text("user content", encoding="utf-8")
        status, output = self.run_scaffold(target, apply=True)

        self.assertEqual(status, 0)
        self.assertEqual((target / "README.md").read_text(encoding="utf-8"), "user content")
        self.assertTrue((target / ".github" / "workflows" / "ci.yml").is_file())
        self.assertIn("KEEP    README.md", output)

    def test_existing_package_manifest_does_not_get_an_unmatched_starter_lockfile(self) -> None:
        (self.template_root / "package.json").write_text('{"name":"starter"}', encoding="utf-8")
        (self.template_root / "package-lock.json").write_text('{"name":"starter"}', encoding="utf-8")
        target = self.root / "existing-package"
        target.mkdir()
        (target / "package.json").write_text('{"name":"user-project"}', encoding="utf-8")

        status, output = self.run_scaffold(target, apply=True)

        self.assertEqual(status, 0)
        self.assertEqual((target / "package.json").read_text(encoding="utf-8"), '{"name":"user-project"}')
        self.assertFalse((target / "package-lock.json").exists())
        self.assertIn("manifest/lockfile pair needs manual merge", output)

    def test_blocked_parent_stops_before_any_file_is_copied(self) -> None:
        target = self.root / "blocked-repo"
        target.mkdir()
        (target / ".github").write_text("not a directory", encoding="utf-8")
        status, output = self.run_scaffold(target, apply=True)

        self.assertEqual(status, 2)
        self.assertIn("BLOCKED .github", output)
        self.assertFalse((target / "README.md").exists())

    def test_target_overlapping_skill_folder_is_rejected(self) -> None:
        status, output = self.run_scaffold(self.skill_root / "generated", apply=True)

        self.assertEqual(status, 2)
        self.assertIn("overlaps the installed skill folder", output)
        self.assertFalse((self.skill_root / "generated").exists())


if __name__ == "__main__":
    unittest.main()