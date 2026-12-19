#!/usr/bin/env python3
"""Parse the supplied text report and reproduce its six-parameter roll-up."""

from __future__ import annotations

import argparse
import json
import re
import sys
from decimal import Decimal
from pathlib import Path

PARAMETERS = {
    "Problem Statement Alignment": Decimal("0.30"),
    "Code Quality": Decimal("0.20"),
    "Security": Decimal("0.15"),
    "Efficiency": Decimal("0.15"),
    "Testing": Decimal("0.10"),
    "Accessibility": Decimal("0.10"),
}
CRITERIA = {
    "Project Structure", "Architecture Design", "Code Modularity", "Code Readability",
    "Code Documentation", "Coding Standards", "Technical Complexity", "Implementation Completeness",
    "Functional Logic", "Error Handling", "Configuration Management", "Dependencies Integration",
    "Testing Qa", "Maintainability Scalability", "Problem Alignment", "Security Privacy",
    "Implementation Authenticity", "Legal Information Understanding", "Legal Assistance Logic",
    "Genai Implementation", "Accessibility",
}


def parse_report(text: str) -> dict[str, object]:
    """Return parameter scores, criterion scores, and the recomputed weighted total."""
    criteria_markers = list(re.finditer(r"^Analyzer criteria\s*\n\s*(\d+)\s*$", text, re.MULTILINE))
    if not criteria_markers:
        raise ValueError("Report does not declare its analyzer-criteria count.")
    criteria_marker = criteria_markers[-1]
    declared_count = int(criteria_marker.group(1))
    before_criteria = text[: criteria_marker.start()]
    after_criteria = text[criteria_marker.end() :]

    parameter_scores: dict[str, Decimal] = {}
    for name in PARAMETERS:
        match = re.search(
            rf"^{re.escape(name)}\s*\n\s*(\d+(?:\.\d+)?)\s*/\s*100\s*$",
            before_criteria,
            re.MULTILINE,
        )
        if match:
            parameter_scores[name] = Decimal(match.group(1))
    if set(parameter_scores) != set(PARAMETERS):
        missing = sorted(set(PARAMETERS) - set(parameter_scores))
        raise ValueError(f"Report is missing parameter score(s): {', '.join(missing)}")

    criterion_scores: dict[str, int] = {}
    criterion_sections: list[tuple[str, int, int]] = []
    heading_score = re.compile(r"^([A-Za-z][A-Za-z ]*)\s*\n\s*(\d+)\s*/\s*10\s*$", re.MULTILINE)
    recognized_headings: list[tuple[re.Match[str], str]] = []
    for match in heading_score.finditer(after_criteria):
        name = " ".join(match.group(1).split())
        normalized = name.casefold()
        for expected in CRITERIA:
            if expected.casefold() == normalized:
                if expected in criterion_scores:
                    raise ValueError(f"Duplicate criterion section: {expected}")
                criterion_scores[expected] = int(match.group(2))
                recognized_headings.append((match, expected))
                break
    if declared_count != len(CRITERIA) or len(criterion_scores) != declared_count:
        raise ValueError(
            f"Expected {len(CRITERIA)} unique criteria; report declares {declared_count} "
            f"and parser found {len(criterion_scores)}."
        )

    parsed_criteria: list[dict[str, object]] = []
    for index, (heading, name) in enumerate(recognized_headings):
        block_end = recognized_headings[index + 1][0].start() if index + 1 < len(recognized_headings) else len(after_criteria)
        block = after_criteria[heading.end() : block_end].strip()
        reasoning_match = re.search(r"^Reasoning\s*$", block, re.MULTILINE)
        citation_match = re.search(r"^Citations\s*$", block, re.MULTILINE)
        if reasoning_match is None or citation_match is None or citation_match.start() < reasoning_match.end():
            raise ValueError(f"Criterion section is missing Reasoning/Citations: {name}")
        summary = block[: reasoning_match.start()].strip()
        reasoning = block[reasoning_match.end() : citation_match.start()].strip()
        citation_lines = block[citation_match.end() :].strip().splitlines()
        if not citation_lines or not citation_lines[0].strip().isdigit():
            raise ValueError(f"Criterion citation count is missing: {name}")
        citation_count = int(citation_lines[0].strip())
        citations = [line.strip() for line in citation_lines[1 : citation_count + 1] if line.strip()]
        if len(citations) != citation_count:
            raise ValueError(f"Criterion citation list is incomplete: {name}")
        recommendation_match = re.search(
            r"(?:To score higher|To earn (?:a )?10)\s*[:,]?\s*(.+?)(?:\.|$)",
            summary + " " + reasoning,
            re.IGNORECASE,
        )
        parsed_criteria.append({
            "name": name,
            "score_out_of_10": criterion_scores[name],
            "summary": summary,
            "reasoning": reasoning,
            "recommendation_text": recommendation_match.group(1).strip() if recommendation_match else None,
            "citation_count_declared": citation_count,
            "citations": citations,
        })

    total = sum(parameter_scores[name] * weight for name, weight in PARAMETERS.items())
    stated = re.search(r"^Weighted score\s*\n\s*(\d+(?:\.\d+)?)\s*/\s*100\s*$", before_criteria, re.MULTILINE)
    if stated and Decimal(stated.group(1)) != total:
        raise ValueError(f"Weighted arithmetic mismatch: report says {stated.group(1)}, recomputed {total}.")

    return {
        "rubric_scope": "Exclusive Edition report only; not a verified regular-event rubric",
        "parameter_weights": {name: str(weight) for name, weight in PARAMETERS.items()},
        "parameter_scores": {name: str(score) for name, score in parameter_scores.items()},
        "criterion_count_declared": declared_count,
        "criterion_scores": criterion_scores,
        "criteria": parsed_criteria,
        "weighted_total": str(total.quantize(Decimal("0.01"))),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="plain-text evaluator report")
    args = parser.parse_args(argv)
    try:
        result = parse_report(args.report.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())