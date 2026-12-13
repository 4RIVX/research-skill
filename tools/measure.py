#!/usr/bin/env python3
"""Dependency-free, read-only repository measurements for PromptWars research."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import statistics
import subprocess
import sys
from pathlib import Path
from typing import Any

SOURCE_SUFFIXES = {
    ".c", ".cc", ".cpp", ".cs", ".css", ".go", ".html", ".java", ".js",
    ".jsx", ".mjs", ".cjs", ".php", ".py", ".rb", ".rs", ".scss", ".sh",
    ".sql", ".svelte", ".swift", ".ts", ".tsx", ".vue", ".xml", ".yaml", ".yml",
}
SKIP_DIRS = {
    ".git", ".next", ".nuxt", ".venv", "venv", "node_modules", "vendor", "dist",
    "build", "coverage", "target", "out", "playwright-report", "test-results",
}
DOC_NAMES = {
    "ARCHITECTURE.md", "ASSUMPTIONS.md", "SECURITY.md", "TESTING.md", "CONTRIBUTING.md",
    "ACCESSIBILITY.md", "PROBLEM_ALIGNMENT.md", "PROBLEM-ALIGNMENT.md",
}
FUNCTION_PATTERNS = (
    re.compile(r"^\s*(?:export\s+)?(?:async\s+)?function\s+[\w$]+\s*\("),
    re.compile(r"^\s*(?:export\s+)?(?:const|let|var)\s+[\w$]+\s*=\s*(?:async\s*)?\([^)]*\)\s*=>"),
    re.compile(r"^\s*(?:async\s+)?def\s+[\w$]+\s*\("),
    re.compile(r"^\s*(?:public|private|protected|static|async|override|export|\s)+[\w<>\[\],? ]+\s+[\w$]+\s*\([^;]*\)\s*(?:\{|=>)"),
)
BRANCH_RE = re.compile(r"\b(if|else\s+if|for|while|case|catch|except|elif|switch)\b|&&|\|\||\?\s")
COMMENT_RE = re.compile(r"^\s*(//|/\*|\*|#|<!--|--)\s?")


def git_value(root: Path, *args: str) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, timeout=8, check=False
        )
        return result.stdout.strip() if result.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def source_paths(root: Path) -> list[Path]:
    found: list[Path] = []
    for current, dirs, files in os.walk(root):
        dirs[:] = [name for name in dirs if name not in SKIP_DIRS and not name.startswith(".")]
        for name in files:
            path = Path(current, name)
            if path.suffix.lower() in SOURCE_SUFFIXES:
                found.append(path)
    return found


def read_lines(path: Path) -> list[str]:
    try:
        return path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return []


def function_lengths(paths: list[Path]) -> list[int]:
    lengths: list[int] = []
    for path in paths:
        lines = read_lines(path)
        starts = [i for i, line in enumerate(lines) if any(pattern.search(line) for pattern in FUNCTION_PATTERNS)]
        for position, start in enumerate(starts):
            end = starts[position + 1] if position + 1 < len(starts) else len(lines)
            body = lines[start:end]
            first_indent = len(lines[start]) - len(lines[start].lstrip())
            last = 1
            for offset, line in enumerate(body[1:], 2):
                if line.strip() and len(line) - len(line.lstrip()) <= first_indent:
                    last = offset - 1
                    break
                last = offset
            lengths.append(max(1, last))
    return lengths


def duplicate_windows(paths: list[Path], width: int = 6) -> int:
    seen: dict[str, set[str]] = {}
    for path in paths:
        lines = [re.sub(r"\s+", " ", line.strip()) for line in read_lines(path)]
        lines = [line for line in lines if line and not line.startswith(("//", "#", "/*", "*"))]
        relative = path.as_posix()
        for start in range(max(0, len(lines) - width + 1)):
            block = "\n".join(lines[start : start + width])
            if len(block) < 80:
                continue
            digest = hashlib.sha1(block.encode("utf-8")).hexdigest()
            seen.setdefault(digest, set()).add(relative)
    return sum(1 for files in seen.values() if len(files) > 1)


def manifest_counts(root: Path) -> tuple[int, int, int]:
    manifests = [p for p in root.rglob("package.json") if not any(part in SKIP_DIRS for part in p.parts)]
    prod = dev = 0
    for manifest in manifests:
        try:
            data = json.loads(manifest.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        prod += len(data.get("dependencies", {}))
        dev += len(data.get("devDependencies", {}))
    other = sum(1 for name in ("pyproject.toml", "requirements.txt", "Cargo.toml", "go.mod") if (root / name).exists())
    return len(manifests) + other, prod, dev


def measure(root_arg: str) -> dict[str, Any]:
    root = Path(root_arg).resolve()
    if not root.is_dir():
        return {"repo": root_arg, "status": "MISSING", "evidence": "VERIFIED_STATIC"}
    files = source_paths(root)
    total_lines = nonblank = comments = branches = 0
    sizes: list[int] = []
    for path in files:
        lines = read_lines(path)
        total_lines += len(lines)
        nonblank += sum(bool(line.strip()) for line in lines)
        comments += sum(bool(COMMENT_RE.match(line)) for line in lines)
        branches += sum(len(BRANCH_RE.findall(line)) for line in lines)
        try:
            sizes.append(path.stat().st_size)
        except OSError:
            pass
    readme = next((p for p in (root / "README.md", root / "readme.md", root / "README.MD") if p.is_file()), None)
    headings = [line.strip() for line in read_lines(readme) if re.match(r"^#{1,6}\s+", line)] if readme else []
    funcs = function_lengths(files)
    manifests, prod_deps, dev_deps = manifest_counts(root)
    tracked = git_value(root, "ls-files")
    tracked_files = len([line for line in tracked.splitlines() if line]) if tracked else 0
    repository_status = "MEASURED" if files or tracked_files else "EMPTY_OR_UNTRACKED"
    test_files = sum(
        1 for p in root.rglob("*") if p.is_file()
        and re.search(r"(^|/)(tests?|__tests__)(/|$)|\.(test|spec)\.", p.as_posix(), re.I)
        and not any(part in SKIP_DIRS for part in p.parts)
    )
    git_root = git_value(root, "rev-parse", "--show-toplevel")
    is_repository_root = bool(git_root) and Path(git_root).resolve() == root
    branch_list = git_value(root, "branch", "--list") if is_repository_root else ""
    commit_count = git_value(root, "rev-list", "--count", "HEAD") if is_repository_root else ""
    first_commit = git_value(root, "log", "--reverse", "-1", "--format=%cI", "HEAD") if is_repository_root else ""
    last_commit = git_value(root, "log", "-1", "--format=%cI", "HEAD") if is_repository_root else ""
    authors = git_value(root, "log", "--format=%aN", "-n", "1000", "HEAD") if is_repository_root else ""
    named_docs = sorted(name for name in DOC_NAMES if (root / name).is_file())
    docs_dir_count = sum(
        1 for p in root.rglob("*") if p.is_file()
        and any(part.lower() in {"docs", "documentation"} for part in p.parts)
        and not any(part in SKIP_DIRS for part in p.parts)
    )
    largest_source = max(files, key=lambda path: path.stat().st_size, default=None)
    return {
        "repo": root_arg, "status": repository_status, "evidence": "VERIFIED_STATIC",
        "tracked_files": tracked_files, "source_files": len(files),
        "source_lines_including_blank": total_lines, "nonblank_source_lines": nonblank,
        "comment_line_ratio_approx": round(comments / max(nonblank, 1), 4),
        "function_count_heuristic": len(funcs), "function_length_max_heuristic": max(funcs, default=0),
        "function_length_p95_heuristic": round(statistics.quantiles(funcs, n=20)[18]) if len(funcs) >= 20 else max(funcs, default=0),
        "branch_token_count_heuristic": branches, "duplicate_six_line_windows_across_files": duplicate_windows(files),
        "largest_source_file": largest_source.relative_to(root).as_posix() if largest_source else "NA",
        "largest_source_file_bytes": max(sizes, default=0),
        "p95_source_file_bytes": round(statistics.quantiles(sizes, n=20)[18]) if len(sizes) >= 20 else max(sizes, default=0),
        "test_file_count_not_test_count": test_files, "package_manifest_count": manifests,
        "production_dependency_declarations": prod_deps, "development_dependency_declarations": dev_deps,
        "readme_sections": len(headings), "readme_headings": " | ".join(headings),
        "named_docs_present": ";".join(named_docs), "docs_directory_file_count": docs_dir_count,
        "git_commit_count": int(commit_count) if commit_count.isdigit() else "NA",
        "git_branch_count": len([line for line in branch_list.splitlines() if line.strip()]) if branch_list else "NA",
        "git_author_count_last_1000": len(set(authors.splitlines())) if authors else "NA",
        "git_metrics_status": "VERIFIED_REPOSITORY_ROOT" if is_repository_root else "NOT_ISOLATED_REPOSITORY_ROOT",
        "git_first_commit_date": first_commit or "NA", "git_last_commit_date": last_commit or "NA",
        "lint_typecheck_tests_coverage_build_audit": "NOT_RUN_BY_STATIC_MEASURER",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repos", nargs="+", help="Repository directories; relative to current directory or absolute")
    parser.add_argument("--format", choices=("json", "csv"), default="json")
    parser.add_argument("--output", help="Optional output path; parent directory must already exist")
    args = parser.parse_args()
    rows = [measure(repo) for repo in args.repos]
    if args.format == "json":
        output = "\n".join(json.dumps(row, ensure_ascii=False) for row in rows) + "\n"
    else:
        from io import StringIO
        stream = StringIO()
        fields = sorted({key for row in rows for key in row})
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
        output = stream.getvalue()
    if args.output:
        Path(args.output).write_text(output, encoding="utf-8", newline="")
    else:
        sys.stdout.write(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())