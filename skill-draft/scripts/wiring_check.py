#!/usr/bin/env python3
"""Static check for user-flow-to-API-to-model wiring; never executes the project."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SKIP_PARTS = {".git", "node_modules", "dist", "build", "coverage", ".next", "vendor"}
SOURCE_SUFFIXES = {".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx"}
ROUTE_PATTERN = re.compile(r"\bapp\s*\.\s*(?:get|post|put|patch|delete)\s*\(\s*(['\"`])([^'\"`]+)\1", re.IGNORECASE)
MODEL_PATTERN = re.compile(
    r"generativelanguage\.googleapis\.com|api\.openai\.com|api\.anthropic\.com|"
    r"chat\.completions|model\.generate",
    re.IGNORECASE,
)
SERVICE_CALL_PATTERN = re.compile(
    r"\b((?:answerQuestion|runAnswer|generate\w*|create\w*(?:Provider|ModelClient)|"
    r"ask\w*Model|call\w*Model))\s*\(",
    re.IGNORECASE,
)


def source_files(root: Path) -> list[Path]:
    return [
        path for path in root.rglob("*")
        if path.is_file() and path.suffix.lower() in SOURCE_SUFFIXES
        and not any(part in SKIP_PARTS for part in path.parts)
        and path.stat().st_size <= 1_000_000
    ]


def inspect_project(root: Path) -> dict[str, object]:
    root = root.resolve()
    files = source_files(root)
    contents: dict[Path, str] = {}
    for path in files:
        try:
            contents[path] = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

    errors: list[str] = []
    route_defs: list[tuple[Path, str]] = []
    for path, text in contents.items():
        route_defs.extend(
            (path, match.group(2))
            for match in ROUTE_PATTERN.finditer(text)
            if match.group(2).startswith("/api/") and not match.group(2).rstrip("/").endswith("/health")
        )
    if not route_defs:
        errors.append("No backend HTTP routes were identified in source files.")

    route_usage: dict[str, str] = {}
    for route_file, route in route_defs:
        references = [
            path for path, text in contents.items()
            if path != route_file and not path.name.endswith((".test.ts", ".spec.ts", ".test.js", ".spec.js"))
            and re.search(rf"{re.escape(route)}", text)
        ]
        if references:
            route_usage[route] = ", ".join(str(path.relative_to(root)) for path in references[:3])
        else:
            errors.append(f"Backend route {route!r} in {route_file.relative_to(root)} has no non-test client reference.")

    provider_files = {
        path for path, text in contents.items()
        if MODEL_PATTERN.search(text) and not path.name.endswith((".test.ts", ".spec.ts", ".test.js", ".spec.js"))
    }
    model_calls = {
        match.group(1).casefold()
        for path in provider_files
        for match in SERVICE_CALL_PATTERN.finditer(contents[path])
    }
    route_model_calls = {
        match.group(1).casefold()
        for route_file, _route in route_defs
        for match in SERVICE_CALL_PATTERN.finditer(contents.get(route_file, ""))
    }
    connected_calls = sorted(model_calls & route_model_calls)
    if not provider_files:
        errors.append("No model-provider client implementation was identified.")
    if not connected_calls:
        errors.append("The backend route does not visibly call a model/provider service function.")

    facade_files: list[str] = []
    for path, text in contents.items():
        if path in provider_files or path.name.endswith((".test.ts", ".spec.ts", ".test.js", ".spec.js")):
            continue
        semantic_analysis = re.search(
            r"analyzeContract|evaluateRisk|risk\s*score|classify.*(?:answer|analysis)|(?:answer|analysis).*keyword",
            text,
            re.IGNORECASE | re.DOTALL,
        )
        keyword_logic = re.search(r"\.includes\s*\(|\bkeyword\s*(?:===|==|in)\b|\bif\s*\([^)]*\.match\s*\(", text, re.IGNORECASE)
        if semantic_analysis and keyword_logic:
            facade_files.append(str(path.relative_to(root)))
    if facade_files:
        errors.append("Possible keyword/heuristic facade in primary analysis file(s): " + ", ".join(facade_files))

    return {
        "project": str(root),
        "routes_found": [{"path": route, "file": str(path.relative_to(root))} for path, route in route_defs],
        "routes_with_client_reference": route_usage,
        "provider_files": sorted(str(path.relative_to(root)) for path in provider_files),
        "connected_provider_calls": connected_calls,
        "possible_facade_files": facade_files,
        "errors": errors,
        "passed": not errors,
        "limitations": "Static heuristic only; not proof of runtime calls, provider authenticity, or semantic correctness.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="project directory to inspect read-only")
    args = parser.parse_args(argv)
    if not args.project.is_dir():
        print(f"ERROR: project directory does not exist: {args.project}", file=sys.stderr)
        return 2
    result = inspect_project(args.project)
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())