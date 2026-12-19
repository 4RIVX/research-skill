#!/usr/bin/env python3
"""Inventory static evidence and gaps for a human self-review; assigns no score."""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

SKIP_PARTS = {".git", "node_modules", "dist", "build", "coverage", ".next", "vendor"}
TEXT_SUFFIXES = {".cjs", ".css", ".env", ".html", ".js", ".json", ".md", ".mjs", ".py", ".sh", ".toml", ".ts", ".tsx", ".txt", ".yml", ".yaml"}
SCRIPT_DIR = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("wiring_check", SCRIPT_DIR / "wiring_check.py")
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("Unable to load the local wiring-check helper.")
WIRING = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WIRING)

PARAMETERS = (
    "Problem Statement Alignment", "Code Quality", "Security", "Efficiency", "Testing", "Accessibility"
)
EXCLUSIVE_WEIGHTS = {
    "Problem Statement Alignment": Decimal("0.30"), "Code Quality": Decimal("0.20"),
    "Security": Decimal("0.15"), "Efficiency": Decimal("0.15"),
    "Testing": Decimal("0.10"), "Accessibility": Decimal("0.10"),
}
REPORT_CRITERIA = (
    ("Project Structure", "Code Quality"), ("Architecture Design", "Code Quality"),
    ("Code Modularity", "Code Quality"), ("Code Readability", "Code Quality"),
    ("Code Documentation", "Code Quality"), ("Coding Standards", "Code Quality"),
    ("Technical Complexity", "Code Quality"), ("Implementation Completeness", "Code Quality"),
    ("Functional Logic", "Code Quality"), ("Error Handling", "Code Quality"),
    ("Configuration Management", "Code Quality"), ("Dependencies Integration", "Code Quality"),
    ("Testing QA", "Testing"), ("Maintainability Scalability", "Code Quality"),
    ("Problem Alignment", "Problem Statement Alignment"), ("Security Privacy", "Security"),
    ("Implementation Authenticity", "Problem Statement Alignment"), ("Accessibility", "Accessibility"),
    ("Legal Information Understanding", "Problem Statement Alignment"),
    ("Legal Assistance Logic", "Problem Statement Alignment"), ("GenAI Implementation", "Problem Statement Alignment"),
)


def included_files(root: Path) -> list[Path]:
    return [
        path for path in root.rglob("*")
        if path.is_file() and path.suffix.lower() in TEXT_SUFFIXES
        and not any(part in SKIP_PARTS for part in path.parts)
        and path.stat().st_size <= 1_000_000
    ]


def derive_problem_specific_candidates(text: str | None) -> list[str]:
    """Return up to four requirement lines as human-reviewed candidate criteria."""
    if not text:
        return []
    candidates = []
    for line in text.splitlines():
        cleaned = re.sub(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)", "", line).strip()
        if not cleaned or cleaned.startswith("#") or len(cleaned) < 20:
            continue
        if re.search(r"\b(?:must|shall|should|build|create|design|provide|support|enable|help)\b", cleaned, re.IGNORECASE):
            candidates.append(cleaned)
    if not candidates:
        candidates = [sentence.strip() for sentence in re.split(r"(?<=[.!?])\s+", text) if len(sentence.strip()) >= 20]
    return candidates[:4]


def exclusive_weighted_rollup(scores: dict[str, object]) -> Decimal:
    """Calculate the supplied Exclusive Edition example only; do not use as a regular-event default."""
    if set(scores) != set(PARAMETERS):
        raise ValueError("A manual scorecard must contain exactly the six named parameters.")
    try:
        values = {name: Decimal(str(scores[name])) for name in PARAMETERS}
    except InvalidOperation as error:
        raise ValueError("Parameter scores must be numeric.") from error
    if any(not value.is_finite() or value < 0 or value > 100 for value in values.values()):
        raise ValueError("Parameter scores must be between 0 and 100.")
    return sum((values[name] * EXCLUSIVE_WEIGHTS[name] for name in PARAMETERS), Decimal("0"))


def audit_project(project: Path, brief: Path | None = None) -> dict[str, object]:
    root = project.resolve()
    files = included_files(root)
    contents: dict[str, str] = {}
    for path in files:
        try:
            contents[str(path.relative_to(root))] = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

    tests = sorted(path for path in contents if re.search(r"(^|/)(?:tests?|e2e)(/|$)|\.(?:test|spec)\.", path, re.IGNORECASE))
    docs_expected = ("README.md", "ARCHITECTURE.md", "SECURITY.md", "ASSUMPTIONS.md", ".env.example")
    docs_present = [name for name in docs_expected if (root / name).is_file()]
    readme = contents.get("README.md", "")
    requirement_map = bool(re.search(r"requirement.{0,30}(?:map|evidence)|requirements-to-tests|brief-to-code", readme, re.IGNORECASE))
    env_validator_files = [
        path for path, text in contents.items()
        if re.search(r"(?:env|environment|process\.env)", path, re.IGNORECASE)
        and re.search(r"zod|z\.object|pydantic|BaseSettings|safeParse", text, re.IGNORECASE)
    ]
    env_example_present = (root / ".env.example").is_file()
    validation_files = [path for path, text in contents.items() if re.search(r"z\.strictObject|z\.object|pydantic|schema\.parse", text, re.IGNORECASE)]
    accessibility_files = [
        path for path, text in contents.items()
        if re.search(r"skip.?link|aria-(?:label|live|role)|axe-core|AxeBuilder|@axe", text, re.IGNORECASE)
    ]
    strict_type_files = [
        path for path, text in contents.items()
        if path.endswith("tsconfig.json") and re.search(r'"strict"\s*:\s*true', text)
    ]

    wiring = WIRING.inspect_project(root)
    def matching_paths(pattern: str) -> list[str]:
        return [path for path, text in contents.items() if re.search(pattern, path, re.IGNORECASE) or re.search(pattern, text, re.IGNORECASE)]

    generic_evidence = {
        "Project Structure": ["README.md", "package.json"],
        "Architecture Design": matching_paths(r"ARCHITECTURE\.md|server|api|domain|service"),
        "Code Modularity": matching_paths(r"(?:^|/)(?:src|app|lib)/"),
        "Code Readability": matching_paths(r"\.ts$|\.tsx$|\.py$"),
        "Code Documentation": matching_paths(r"README\.md|ARCHITECTURE\.md|jsdoc|docstring"),
        "Coding Standards": matching_paths(r"tsconfig\.json|eslint|prettier|pyproject\.toml"),
        "Technical Complexity": matching_paths(r"(?:domain|engine|calculator|pipeline|algorithm)"),
        "Implementation Completeness": ["README.md"] if requirement_map else [],
        "Functional Logic": matching_paths(r"(?:domain|engine|calculator|service)"),
        "Error Handling": matching_paths(r"error|exception|rate.?limit|safeParse|middleware"),
        "Configuration Management": env_validator_files + ([".env.example"] if env_example_present else []),
        "Dependencies Integration": matching_paths(r"package\.json|gemini|generativelanguage|openai|anthropic"),
        "Testing QA": tests,
        "Maintainability Scalability": matching_paths(r"ARCHITECTURE\.md|\.github/workflows|ci\.yml|SECURITY\.md"),
        "Problem Alignment": ["README.md"] if requirement_map else [],
        "Security Privacy": matching_paths(r"SECURITY\.md|security|rate.?limit|helmet|csp|pii|redact"),
        "Implementation Authenticity": ["src/main.ts", "src/app.ts"] if wiring["passed"] else [],
        "Accessibility": accessibility_files,
        "Legal Information Understanding": [],
        "Legal Assistance Logic": [],
        "GenAI Implementation": [],
    }
    criterion_checklist = []
    for name, parameter in REPORT_CRITERIA:
        legal_example = name in {"Legal Information Understanding", "Legal Assistance Logic", "GenAI Implementation"}
        paths = generic_evidence[name]
        criterion_checklist.append({
            "criterion": name,
            "parameter_best_fit_inferred": parameter,
            "status": "LEGAL_BRIEF_ONLY_EXAMPLE" if legal_example else ("STATIC_EVIDENCE" if paths else "MANUAL_REVIEW_REQUIRED"),
            "supporting_paths": sorted(set(paths))[:12],
            "caveat": "This report criterion is legal-brief-specific; replace for other briefs." if legal_example else "Static presence is not proof of quality or score.",
        })
    brief_text = brief.read_text(encoding="utf-8", errors="replace") if brief else None
    specific_candidates = derive_problem_specific_candidates(brief_text)
    for index, candidate in enumerate(specific_candidates, start=1):
        brief_path = str(brief.resolve().relative_to(root)) if brief and brief.resolve().is_relative_to(root) else (str(brief.resolve()) if brief else "")
        criterion_checklist.append({
            "criterion": f"Problem-specific candidate {index}",
            "parameter_best_fit_inferred": "Problem Statement Alignment",
            "status": "INFERRED_CANDIDATE_REQUIRES_HUMAN_REVIEW",
            "supporting_paths": [brief_path],
            "candidate_text": candidate,
            "caveat": "Derived from brief text, not an official evaluator criterion; confirm coverage with the user-facing flow and tests.",
        })
    facts: dict[str, object] = {
        "text_file_count": len(contents),
        "test_files": tests,
        "requirement_map_in_readme": requirement_map,
        "expected_docs_present": docs_present,
        "env_example_present": env_example_present,
        "environment_validation_evidence": env_validator_files,
        "request_or_data_validation_evidence": validation_files,
        "accessibility_evidence_files": accessibility_files,
        "strict_typescript_configs": strict_type_files,
        "criteria_count_in_report_reference": len(REPORT_CRITERIA),
        "exclusive_weights_reference_only": {name: str(weight) for name, weight in EXCLUSIVE_WEIGHTS.items()},
        "regular_event_weights": "UNKNOWN; the report weights are from one user-supplied Exclusive Edition example.",
        "authenticity_cap_note": "One supplied report capped the reviewed keyword/canned primary AI flow at 2/10; generalization is UNKNOWN.",
        "criterion_checklist": criterion_checklist,
        "problem_specific_candidate_count": len(specific_candidates),
        "wiring_check": wiring,
        "live_url_checked": False,
        "brief_path": str(brief.resolve()) if brief else None,
        "brief_exists": brief.is_file() if brief else None,
    }
    gaps: list[str] = []
    if not requirement_map:
        gaps.append("README has no recognizable brief-to-feature/code/test requirement map; verify manually.")
    if not tests:
        gaps.append("No test/spec files were identified.")
    if not env_example_present:
        gaps.append("No .env.example was found.")
    if not env_validator_files:
        gaps.append("No environment-schema validation pattern was identified; inspect configuration manually.")
    if not validation_files:
        gaps.append("No request/data-validation pattern was identified.")
    if not accessibility_files:
        gaps.append("No accessibility markup or automated-check pattern was identified.")
    if not wiring["passed"]:
        gaps.extend(str(error) for error in wiring["errors"])
    if not (brief and brief.is_file()):
        gaps.append("No readable brief file was supplied; alignment cannot be assessed from source evidence alone.")
    gaps.append("Deployment behavior is not checked by this static inventory; use scripts/post-deploy-check.py with an authorized live URL.")
    return {
        "result_type": "static evidence inventory; not a score, ranking, or evaluator prediction",
        "project": str(root),
        "facts": facts,
        "gaps": gaps,
        "manual_review_required": True,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--brief", type=Path)
    parser.add_argument("--score-card", type=Path, help="optional JSON with six manually entered scores")
    parser.add_argument("--apply-exclusive-weights", action="store_true", help="explicitly apply only the supplied Exclusive Edition weights")
    args = parser.parse_args(argv)
    if not args.project.is_dir():
        print(f"ERROR: project directory does not exist: {args.project}", file=sys.stderr)
        return 2
    if args.brief and not args.brief.is_file():
        print(f"ERROR: brief file does not exist: {args.brief}", file=sys.stderr)
        return 2
    if bool(args.score_card) != args.apply_exclusive_weights:
        parser.error("--score-card and --apply-exclusive-weights must be provided together")
    result = audit_project(args.project, args.brief)
    if args.score_card:
        try:
            scores = json.loads(args.score_card.read_text(encoding="utf-8"))
            total = exclusive_weighted_rollup(scores)
        except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as error:
            parser.error(f"invalid manual scorecard: {error}")
        result["exclusive_example_rollup"] = {
            "weighted_total": str(total.quantize(Decimal("0.01"))),
            "label": "CALCULATED using the supplied Exclusive Edition weights only; not a regular-event prediction",
        }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())