#!/usr/bin/env python3
"""Validate Phase 7 research row counts, CSV shape, and required evidence files."""

from __future__ import annotations

import csv
import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        return list(reader.fieldnames or []), list(reader)


def verify() -> dict[str, object]:
    repo_path = ROOT / "data" / "repos.csv"
    repo_fields, repo_rows = read_csv(repo_path)
    repo_keys = [(row.get("owner", "").casefold(), row.get("repo", "").casefold()) for row in repo_rows]
    duplicate_repo_keys = [key for key, count in Counter(repo_keys).items() if count > 1]
    duplicate_repo_details = [
        {
            "owner": key[0],
            "repo": key[1],
            "rows": [
                {
                    "csv_line": index + 2,
                    "challenge": row.get("challenge", ""),
                    "link_grade": row.get("link_grade", ""),
                    "repo_url": row.get("repo_url", ""),
                    "notes": row.get("notes", ""),
                    "row_data": row,
                }
                for index, row in enumerate(repo_rows)
                if (row.get("owner", "").casefold(), row.get("repo", "").casefold()) == key
            ],
        }
        for key in duplicate_repo_keys
    ]
    malformed_rows = [
        index + 2 for index, row in enumerate(repo_rows)
        if None in row or any(value is None for value in row.values())
    ]
    challenge6_rows = [row for row in repo_rows if "challenge 6" in row.get("challenge", "").casefold()]

    top10_path = ROOT / "data" / "challenge6_top10.csv"
    top10_fields, top10_rows = read_csv(top10_path)
    normalized_fields = {"".join(character for character in name.casefold() if character.isalnum()): name for name in top10_fields}
    name_field = next(
        (normalized_fields[name] for name in ("leaderboardname", "name", "participant", "participantname") if name in normalized_fields),
        None,
    )
    top10_names = [row.get(name_field, "").strip().casefold() for row in top10_rows] if name_field else []
    duplicate_top10_names = [name for name, count in Counter(top10_names).items() if name and count > 1]

    user_repos = ROOT / "data" / "user_supplied_repos.txt"
    required_paths = (
        ROOT / "evidence" / "judge-report-legal-69.75.txt",
        ROOT / "evidence" / "INDEX.md",
        ROOT / "evidence" / "rubric" / "challenge6-current-2026-12-19.md",
        ROOT / "analysis" / "challenge6-top10.md",
        ROOT / "analysis" / "joedanields__Breathwise.md",
        ROOT / "skill-draft" / "SKILL.md",
        ROOT / "PHASE_7_REPORT.md",
    )
    missing_required = [str(path.relative_to(ROOT)) for path in required_paths if not path.is_file()]
    result: dict[str, object] = {
        "repos_csv_rows_excluding_header": len(repo_rows),
        "repos_csv_field_count": len(repo_fields),
        "repos_csv_duplicate_owner_repo_keys": duplicate_repo_keys,
        "repos_csv_duplicate_details": duplicate_repo_details,
        "repos_csv_malformed_rows": malformed_rows,
        "challenge6_repo_records": len(challenge6_rows),
        "challenge6_repo_grade_counts": dict(Counter(row.get("link_grade", "") for row in challenge6_rows)),
        "challenge6_top10_rows_excluding_header": len(top10_rows),
        "challenge6_top10_name_field": name_field,
        "challenge6_top10_header": top10_fields,
        "challenge6_top10_duplicate_names": duplicate_top10_names,
        "user_supplied_repo_file_bytes": user_repos.stat().st_size if user_repos.exists() else None,
        "missing_required_files": missing_required,
        "passed": bool(
            repo_fields and not duplicate_repo_keys and not malformed_rows and len(top10_rows) == 10
            and name_field and not duplicate_top10_names and user_repos.is_file() and not missing_required
        ),
    }
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--duplicates-only", action="store_true", help="print only duplicate owner/repository rows")
    args = parser.parse_args(argv)
    result = verify()
    if args.duplicates_only:
        print(json.dumps(result["repos_csv_duplicate_details"], indent=2))
    else:
        print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())