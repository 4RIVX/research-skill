#!/usr/bin/env python3
"""Read-only source similarity triage; reports overlap, never plagiarism verdicts."""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path


SOURCE_SUFFIXES = {
    ".c", ".cc", ".cpp", ".cs", ".css", ".go", ".h", ".hpp", ".html",
    ".java", ".js", ".jsx", ".mjs", ".cjs", ".php", ".py", ".rb", ".rs",
    ".scss", ".sh", ".sql", ".svelte", ".ts", ".tsx", ".vue",
}
IGNORED_DIRS = {
    ".git", ".next", ".venv", "__pycache__", "assets", "build", "coverage",
    "dist", "node_modules", "target", "vendor", "venv",
}
TOKEN = re.compile(r"[A-Za-z_$][A-Za-z0-9_$]*|\d+(?:\.\d+)?|===|!==|=>|==|!=|<=|>=|&&|\|\||\?\?|[^\s]")


def token_shingles(source: str, width: int = 5) -> set[tuple[str, ...]]:
    """Normalize layout/comments and return token windows for one source file."""
    if width < 1:
        raise ValueError("shingle width must be positive")
    text = re.sub(r"/\*.*?\*/", " ", source, flags=re.DOTALL)
    text = re.sub(r"(?m)^\s*//.*$", " ", text)
    text = re.sub(r"(?m)^\s*#.*$", " ", text)
    tokens = [token.lower() for token in TOKEN.findall(text)]
    return {tuple(tokens[index : index + width]) for index in range(len(tokens) - width + 1)}


def jaccard(left: set[tuple[str, ...]], right: set[tuple[str, ...]]) -> float:
    """Return token-shingle Jaccard similarity, or zero when either side is empty."""
    union = left | right
    return len(left & right) / len(union) if union else 0.0


def source_files(root: Path, minimum_bytes: int = 160) -> list[Path]:
    """List likely source files, excluding generated, vendor, asset, and doc trees."""
    root = root.resolve()
    found: list[Path] = []
    for current, directories, filenames in os.walk(root):
        directories[:] = sorted(name for name in directories if name.casefold() not in IGNORED_DIRS)
        for filename in sorted(filenames):
            path = Path(current) / filename
            if path.suffix.lower() not in SOURCE_SUFFIXES:
                continue
            if ".min." in path.name.lower() or path.name.lower().endswith(".generated.ts"):
                continue
            try:
                if path.stat().st_size < minimum_bytes:
                    continue
            except OSError:
                continue
            found.append(path)
    return found


def fingerprints(files: list[Path], width: int) -> dict[Path, set[tuple[str, ...]]]:
    result: dict[Path, set[tuple[str, ...]]] = {}
    for path in files:
        try:
            shingles = token_shingles(path.read_text(encoding="utf-8", errors="ignore"), width)
        except OSError:
            continue
        if shingles:
            result[path] = shingles
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="new project directory to inspect")
    parser.add_argument("--reference-root", required=True, type=Path, help="directory containing public reference repo checkouts")
    parser.add_argument("--threshold", type=float, default=0.22, help="minimum Jaccard similarity to report (default: 0.22)")
    parser.add_argument("--shingle-size", type=int, default=5, help="tokens per comparison window (default: 5)")
    parser.add_argument("--top", type=int, default=3, help="maximum reference matches printed per project file")
    args = parser.parse_args()

    if not args.project.is_dir() or not args.reference_root.is_dir():
        parser.error("project and reference-root must be existing directories")
    if not 0 < args.threshold <= 1:
        parser.error("threshold must be greater than 0 and at most 1")
    if args.top < 1 or args.shingle_size < 1:
        parser.error("top and shingle-size must be positive")

    project_root = args.project.resolve()
    reference_root = args.reference_root.resolve()
    project = fingerprints(source_files(project_root), args.shingle_size)
    references = fingerprints(source_files(reference_root), args.shingle_size)
    print(f"Project source files: {len(project)}; reference source files: {len(references)}")
    if not project or not references:
        print("No comparable source files found; check paths and source suffixes.")
        return 2

    reported = 0
    for project_file, left in project.items():
        candidates: list[tuple[float, Path]] = []
        for reference_file, right in references.items():
            if project_file.resolve() == reference_file.resolve():
                continue
            score = jaccard(left, right)
            if score >= args.threshold:
                candidates.append((score, reference_file))
        candidates.sort(key=lambda item: (-item[0], str(item[1]).casefold()))
        for score, reference_file in candidates[: args.top]:
            print(f"{score:.3f}\t{project_file.relative_to(project_root)}\t{reference_file.relative_to(reference_root)}")
            reported += 1
    if reported == 0:
        print("No file pairs crossed the threshold; this is not proof of originality.")
    print("Review reported pairs manually. Common boilerplate can overlap; this is not a plagiarism verdict.")
    return 0


if __name__ == "__main__":
    sys.exit(main())