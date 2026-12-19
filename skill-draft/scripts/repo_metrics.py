#!/usr/bin/env python3
"""Read-only project size, tests, dependencies, docs and Git-history inventory."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any

IGNORED_DIRS = {
    ".git", ".next", ".venv", "__pycache__", "build", "coverage", "dist", "node_modules",
    "target", "vendor", "venv",
}
TEXT_SUFFIXES = {
    ".c", ".cc", ".cpp", ".cs", ".css", ".go", ".h", ".hpp", ".html", ".java", ".js",
    ".jsx", ".mjs", ".cjs", ".json", ".md", ".php", ".py", ".rb", ".rs", ".scss", ".sh", ".sql",
    ".svelte", ".toml", ".ts", ".tsx", ".vue", ".yaml", ".yml",
}
SOURCE_SUFFIXES = {
    ".c", ".cc", ".cpp", ".cs", ".css", ".go", ".h", ".hpp", ".html", ".java", ".js", ".jsx", ".mjs",
    ".cjs", ".php", ".py", ".rb", ".rs", ".sh", ".sql", ".svelte", ".ts", ".tsx", ".vue",
}
DOC_NAMES = ("README.md", "ARCHITECTURE.md", "SECURITY.md", "ASSUMPTIONS.md", "LICENSE", "LICENSE.md")
TEST_PATH = re.compile(r"(?:^|[/\\])(?:tests?|e2e|spec)(?:[/\\]|$)|\.(?:test|spec)\.[^.]+$", re.IGNORECASE)


def project_files(root: Path) -> list[Path]:
    found: list[Path] = []
    for current, directories, filenames in os.walk(root, followlinks=False):
        directories[:] = sorted(
            name for name in directories
            if name.casefold() not in IGNORED_DIRS and not (Path(current) / name).is_symlink()
        )
        for name in sorted(filenames):
            path = Path(current) / name
            try:
                if path.is_symlink() or not path.resolve().is_relative_to(root):
                    continue
                if path.stat().st_size <= 10_000_000:
                    found.append(path)
            except OSError:
                continue
    return found


def read_text(path: Path) -> str | None:
    if path.suffix.lower() not in TEXT_SUFFIXES:
        return None
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None


def markdown_headings(text: str) -> list[str]:
    headings: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if re.match(r"^\s*(?:```|~~~)", line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            headings.append(match.group(1))
    return headings


def git_metadata(root: Path) -> dict[str, Any]:
    if not shutil.which("git") or not (root / ".git").exists():
        return {"available": False, "reason": "Git executable or local .git metadata not found."}

    def run(*args: str) -> str | None:
        try:
            result = subprocess.run(
                ["git", "-C", str(root), "--no-optional-locks", *args],
                check=False, capture_output=True, text=True, timeout=8,
                env={**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_OPTIONAL_LOCKS": "0"},
            )
        except (OSError, subprocess.TimeoutExpired):
            return None
        return result.stdout.strip() if result.returncode == 0 else None

    commits = run("rev-list", "--all", "--count")
    branches = run("branch", "--all", "--format=%(refname:short)")
    latest = run("log", "-1", "--format=%aI")
    first = run("log", "--reverse", "-1", "--format=%aI")
    return {
        "available": True,
        "commit_count_all_refs": int(commits) if commits and commits.isdigit() else None,
        "branch_names": branches.splitlines() if branches else [],
        "branch_count_all_refs": len(branches.splitlines()) if branches else None,
        "first_author_timestamp": first,
        "latest_author_timestamp": latest,
        "meaning": "Local Git metadata only; GitHub created_at/pushed_at and deadline commit need separate public-source checks.",
    }


def collect_metrics(project: Path, top_files: int = 10) -> dict[str, Any]:
    root = project.resolve()
    files = project_files(root)
    suffix_counts: Counter[str] = Counter()
    dependency_names: set[str] = set()
    test_files: list[str] = []
    text_files: list[tuple[Path, str]] = []
    total_bytes = 0
    source_line_count = 0
    total_text_line_count = 0
    for path in files:
        try:
            size = path.stat().st_size
        except OSError:
            continue
        total_bytes += size
        suffix_counts[path.suffix.lower() or "[no extension]"] += 1
        if TEST_PATH.search(str(path.relative_to(root))):
            test_files.append(str(path.relative_to(root)))
        text = read_text(path)
        if text is not None:
            text_files.append((path, text))
            total_text_line_count += len(text.splitlines())
            if path.suffix.lower() in SOURCE_SUFFIXES:
                source_line_count += len(text.splitlines())
        if path.name == "package.json":
            try:
                manifest = json.loads(path.read_text(encoding="utf-8"))
                for group in ("dependencies", "devDependencies", "peerDependencies", "optionalDependencies"):
                    names = manifest.get(group, {})
                    if isinstance(names, dict):
                        dependency_names.update(str(name) for name in names)
            except (OSError, UnicodeError, json.JSONDecodeError):
                continue

    readme = next((text for path, text in text_files if path.relative_to(root).as_posix().casefold() == "readme.md"), "")
    readme_headings = markdown_headings(readme)
    readme_words = len(re.findall(r"\b[\w'-]+\b", readme))
    largest = []
    for path in sorted(files, key=lambda item: (-item.stat().st_size, item.as_posix().casefold()))[:top_files]:
        text = read_text(path)
        largest.append({
            "path": str(path.relative_to(root)),
            "bytes": path.stat().st_size,
            "lines": len(text.splitlines()) if text is not None else None,
        })

    docs = {name: (root / name).is_file() for name in DOC_NAMES}
    ci_files = sorted(
        str(path.relative_to(root)) for path in files
        if ".github/workflows/" in path.relative_to(root).as_posix().casefold()
        or path.name.casefold() in {"azure-pipelines.yml", "bitbucket-pipelines.yml", "jenkinsfile"}
    )
    return {
        "project": str(root),
        "inventory_only": True,
        "file_count_excluding_ignored_dirs": len(files),
        "source_line_count": source_line_count,
        "text_line_count_including_docs": total_text_line_count,
        "local_bytes_excluding_ignored_dirs": total_bytes,
        "extensions": dict(sorted(suffix_counts.items())),
        "declared_dependency_names_unique": len(dependency_names),
        "test_file_count": len(test_files),
        "test_files": test_files,
        "readme_word_count": readme_words,
        "readme_sections": readme_headings,
        "root_docs": docs,
        "ci_workflow_files": ci_files,
        "largest_files": largest,
        "git_history": git_metadata(root),
        "limitations": [
            "No project scripts, tests, builds, or dependencies were executed.",
            "Git local timestamps are not GitHub created_at/pushed_at; score/deadline attribution requires separate evidence.",
            "Dependency count is declared manifest names, not installed or transitive packages.",
            "Ignored directories and files over 10 MB are omitted from this inventory.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--top-files", type=int, default=10)
    args = parser.parse_args(argv)
    if not args.project.is_dir() or not 1 <= args.top_files <= 50:
        parser.error("project must exist and --top-files must be between 1 and 50")
    print(json.dumps(collect_metrics(args.project, args.top_files), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())