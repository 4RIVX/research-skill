#!/usr/bin/env python3
"""Print the comparable static fields from the Phase 4 measurement CSV."""

import csv
import json
from pathlib import Path

METRICS = Path(__file__).resolve().parents[1] / "data" / "phase4_static_metrics.csv"
FIELDS = (
    "repo",
    "tracked_files",
    "source_files",
    "nonblank_source_lines",
    "production_dependency_declarations",
    "development_dependency_declarations",
    "largest_source_file",
    "largest_source_file_bytes",
    "test_file_count_not_test_count",
    "git_commit_count",
    "git_branch_count",
)


def main() -> int:
    with METRICS.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    print(f"rows={len(rows)} unique_repos={len({row['repo'] for row in rows})}")
    for row in rows:
        print(json.dumps({field: row.get(field, "") for field in FIELDS}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())