#!/usr/bin/env python3
"""Static Code Quality evidence inventory; reports maintainability signals, never a score."""

from __future__ import annotations

import argparse
import ast
import json
import re
from pathlib import Path
from typing import Any

from repo_metrics import SOURCE_SUFFIXES, project_files, read_text

TS_SUFFIXES = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs"}
LOOSE_ANY_PATTERN = re.compile(r":\s*any\b|\bas\s+any\b|<\s*any\s*(?:\[\])?\s*>|,\s*any\s*[>,]")


class PythonFunctionVisitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.functions: list[dict[str, Any]] = []

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self.functions.append({"name": node.name, "start": node.lineno, "lines": getattr(node, "end_lineno", node.lineno) - node.lineno + 1})
        self.generic_visit(node)

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self.functions.append({"name": node.name, "start": node.lineno, "lines": getattr(node, "end_lineno", node.lineno) - node.lineno + 1})
        self.generic_visit(node)


def python_complexity(node: ast.AST) -> int:
    branches = sum(isinstance(item, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.IfExp, ast.Match)) for item in ast.walk(node))
    boolean_ops = sum(len(item.values) - 1 for item in ast.walk(node) if isinstance(item, ast.BoolOp))
    return 1 + branches + boolean_ops


def audit_project(project: Path, long_function_lines: int = 50) -> dict[str, Any]:
    root = project.resolve()
    files = project_files(root)
    text_files = [(path, text) for path in files if (text := read_text(path)) is not None]
    findings: list[dict[str, Any]] = []
    python_functions: list[dict[str, Any]] = []
    python_complex: list[dict[str, Any]] = []
    ts_any: list[dict[str, Any]] = []
    ts_suppressions: list[dict[str, Any]] = []
    long_lines: list[dict[str, Any]] = []
    TODOs: list[dict[str, Any]] = []
    ignored_outputs: list[dict[str, Any]] = []
    strict_configs: list[str] = []
    ts_function_declarations = 0
    syntax_errors: list[str] = []

    for path, text in text_files:
        relative = str(path.relative_to(root))
        is_source = path.suffix.lower() in SOURCE_SUFFIXES
        lines = text.splitlines()
        if path.name == "tsconfig.json" and re.search(r'"strict"\s*:\s*true', text):
            strict_configs.append(relative)
        for line_number, line in enumerate(lines, start=1):
            if not is_source:
                continue
            if len(line) > 160:
                long_lines.append({"file": relative, "line": line_number, "length": len(line)})
            if re.search(r"\b(?:TODO|FIXME|HACK)\b", line):
                TODOs.append({"file": relative, "line": line_number, "marker": re.search(r"\b(?:TODO|FIXME|HACK)\b", line).group(0)})
            if re.search(r"\bconsole\.(?:log|debug)\s*\(", line):
                ignored_outputs.append({"file": relative, "line": line_number, "kind": "console log/debug (review; not automatically a defect)"})
            if path.suffix.lower() in TS_SUFFIXES:
                if LOOSE_ANY_PATTERN.search(line) and not re.search(r"//.*\bany\b", line):
                    ts_any.append({"file": relative, "line": line_number})
                if re.search(r"@ts-(?:ignore|nocheck)", line):
                    ts_suppressions.append({"file": relative, "line": line_number})

        if path.suffix.lower() == ".py":
            try:
                tree = ast.parse(text)
            except SyntaxError as error:
                syntax_errors.append(f"{relative}:{error.lineno}: {error.msg}")
                continue
            visitor = PythonFunctionVisitor()
            visitor.visit(tree)
            for function in visitor.functions:
                function["file"] = relative
                python_functions.append(function)
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    estimated = python_complexity(node)
                    if estimated > 10:
                        python_complex.append({"file": relative, "function": node.name, "start": node.lineno, "estimated_cyclomatic_complexity": estimated})
        elif path.suffix.lower() in TS_SUFFIXES:
            ts_function_declarations += len(re.findall(r"\bfunction\b|=>", text))

    long_functions = [item for item in python_functions if item["lines"] > long_function_lines]
    tests = [str(path.relative_to(root)) for path in files if re.search(r"(?:^|[/\\])(?:tests?|e2e|spec)(?:[/\\]|$)|\.(?:test|spec)\.", str(path.relative_to(root)), re.IGNORECASE)]
    if not tests:
        findings.append({"level": "REVIEW", "message": "No recognizable test files found."})
    if not strict_configs:
        findings.append({"level": "REVIEW", "message": "No TypeScript strict:true config found; this is not applicable to non-TypeScript projects."})
    if long_functions:
        findings.append({"level": "REVIEW", "message": f"{len(long_functions)} Python function(s) exceed {long_function_lines} lines."})
    if python_complex:
        findings.append({"level": "REVIEW", "message": f"{len(python_complex)} Python function(s) have estimated complexity above 10."})
    if ts_any or ts_suppressions:
        findings.append({"level": "REVIEW", "message": "TypeScript 'any' or compiler suppressions exist; inspect context rather than treating every instance as a defect."})
    if TODOs:
        findings.append({"level": "REVIEW", "message": f"{len(TODOs)} TODO/FIXME/HACK marker(s) found; decide whether each is intentional."})

    return {
        "project": str(root),
        "result_type": "static code-quality evidence inventory; not a score or evaluator prediction",
        "strict_typescript_configs": strict_configs,
        "python_function_count": len(python_functions),
        "long_python_functions": long_functions[:50],
        "high_complexity_python_functions": python_complex[:50],
        "typescript_function_token_count_approximate": ts_function_declarations,
        "typescript_any_occurrences": ts_any[:100],
        "typescript_suppressions": ts_suppressions[:100],
        "long_lines_over_160_chars": long_lines[:100],
        "todo_markers": TODOs[:100],
        "console_log_debug_review_list": ignored_outputs[:100],
        "test_files": tests,
        "python_syntax_errors": syntax_errors,
        "review_findings": findings,
        "limitations": [
            "No source was executed, type-checked, or linted.",
            "Python function length/branch complexity use AST; TypeScript function count is a loose token count, not cyclomatic complexity.",
            "A marker such as TODO, console.log, any, or a long line requires human review and is not automatically a defect.",
            "This static audit does not detect every dead code path, vulnerability, or duplicated implementation.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--long-function-lines", type=int, default=50)
    args = parser.parse_args(argv)
    if not args.project.is_dir() or args.long_function_lines < 1:
        parser.error("project must exist and long-function-lines must be positive")
    print(json.dumps(audit_project(args.project, args.long_function_lines), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())