#!/usr/bin/env python3
"""Validate the PromptWars skill's local package structure without running app code."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]


def markdown_links_are_internal() -> bool:
    valid = True
    for markdown_file in ROOT.rglob("*.md"):
        text = markdown_file.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            parsed = urlparse(target)
            if parsed.scheme or target.startswith("#"):
                continue
            local_path = (markdown_file.parent / parsed.path).resolve()
            if ROOT not in local_path.parents or not local_path.is_file():
                print(f"Invalid local link: {markdown_file.relative_to(ROOT)} -> {target}")
                valid = False
    return valid


def main() -> int:
    skill_path = ROOT / "SKILL.md"
    skill = skill_path.read_text(encoding="utf-8")
    skill_bytes = len(skill.encode("utf-8"))
    manifest_path = ROOT / "template" / "package.json"
    lock_path = ROOT / "template" / "package-lock.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    lock_matches = all(
        lock["packages"][""][group] == manifest[group]
        for group in ("dependencies", "devDependencies")
    )

    unit_test_files = sorted((ROOT / "template" / "src").glob("*.test.ts"))
    unit_api_cases = sum(
        len(re.findall(r"\bit\s*\(", test_file.read_text(encoding="utf-8")))
        for test_file in unit_test_files
    )
    a11y_file = ROOT / "template" / "e2e" / "a11y.spec.ts"
    a11y_scenarios = len(re.findall(r"^\s*test\s*\(", a11y_file.read_text(encoding="utf-8"), re.MULTILINE))
    recipes = sorted((ROOT / "references").glob("recipes-*.md"))
    required_files = [
        ROOT / "README.md",
        ROOT / "references" / "definition-of-done.md",
        ROOT / "references" / "evidence-and-caveats.md",
        ROOT / "references" / "manual-round.md",
        ROOT / "references" / "new-project-start.md",
        ROOT / "references" / "problem-statement-only.md",
        ROOT / "references" / "self-audit.md",
        ROOT / "template" / "src" / "env.ts",
        ROOT / "template" / ".github" / "workflows" / "ci.yml",
        ROOT / "template" / "SECURITY.md",
        ROOT / "template" / "requirements-to-tests.md",
        ROOT / "scripts" / "pre-submit-gate.py",
        ROOT / "scripts" / "scaffold.py",
        ROOT / "scripts" / "test_scaffold.py",
        ROOT / "scripts" / "originality-check.py",
        ROOT / "scripts" / "test_originality_check.py",
        ROOT / "scripts" / "parse_judge_report.py",
        ROOT / "scripts" / "test_parse_judge_report.py",
        ROOT / "scripts" / "wiring-check.py",
        ROOT / "scripts" / "wiring_check.py",
        ROOT / "scripts" / "test_wiring_check.py",
        ROOT / "scripts" / "proxy_judge.py",
        ROOT / "scripts" / "test_proxy_judge.py",
        ROOT / "scripts" / "post-deploy-check.py",
        ROOT / "scripts" / "test_post_deploy_check.py",
        ROOT / "AGENTS.md",
        ROOT / "references" / "judge-model.md",
        ROOT / "references" / "judge-prompt.md",
        ROOT / "references" / "judge-pack.md",
        ROOT / "references" / "report-driven-iteration.md",
        ROOT / "references" / "brief-to-plan.md",
        ROOT / "references" / "product.md",
        ROOT / "references" / "design.md",
        ROOT / "references" / "build-standard.md",
        ROOT / "references" / "code-craft.md",
        ROOT / "references" / "submission-and-video.md",
        ROOT / "references" / "originality-and-safety.md",
        ROOT / "references" / "leaderboard-study.md",
        ROOT / "references" / "challenge6-brief-analysis.md",
        ROOT / "scripts" / "repo_metrics.py",
        ROOT / "scripts" / "test_repo_metrics.py",
        ROOT / "scripts" / "cq_audit.py",
        ROOT / "scripts" / "test_cq_audit.py",
    ]
    frontmatter_ok = (
        skill.startswith("---\nname: promptwars-97\n")
        and "description:" in skill.split("---", 2)[1]
        and "PromptWars" in skill.split("---", 2)[1]
        and "top of the leaderboard" in skill.split("---", 2)[1]
        and "100 on Alignment" in skill.split("---", 2)[1]
        and "strong manual round" in skill.split("---", 2)[1]
    )
    no_toys = not (ROOT / "blind-test").exists() and not (ROOT / "dry-run").exists()
    links_ok = markdown_links_are_internal()
    reference_files = sorted((ROOT / "references").glob("*.md"))
    missing_skill_reference_links = [
        str(path.relative_to(ROOT)) for path in reference_files
        if f"references/{path.name}" not in skill
    ]

    report = {
        "skill_bytes": skill_bytes,
        "frontmatter_valid": frontmatter_ok,
        "manual_round_guidance_present": (ROOT / "references" / "manual-round.md").is_file(),
        "six_parameter_self_audit_present": (ROOT / "references" / "self-audit.md").is_file(),
        "originality_scanner_and_tests_present": (
            (ROOT / "scripts" / "originality-check.py").is_file()
            and (ROOT / "scripts" / "test_originality_check.py").is_file()
        ),
        "parameter_recipe_files": len(recipes),
        "unit_api_test_files": len(unit_test_files),
        "unit_api_test_cases_defined": unit_api_cases,
        "a11y_scenarios_defined": a11y_scenarios,
        "package_lock_matches_manifest": lock_matches,
        "required_files_present": all(path.is_file() for path in required_files),
        "relative_markdown_links_internal": links_ok,
        "reference_files": len(reference_files),
        "reference_files_not_linked_from_skill": missing_skill_reference_links,
        "blind_test_and_dry_run_absent": no_toys,
    }
    print(json.dumps(report, indent=2))

    passed = (
        skill_bytes <= 6_656
        and frontmatter_ok
        and report["manual_round_guidance_present"]
        and report["six_parameter_self_audit_present"]
        and report["originality_scanner_and_tests_present"]
        and len(recipes) == 6
        and len(unit_test_files) == 5
        and unit_api_cases == 24
        and a11y_scenarios == 1
        and lock_matches
        and report["required_files_present"]
        and links_ok
        and not missing_skill_reference_links
        and no_toys
    )
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())