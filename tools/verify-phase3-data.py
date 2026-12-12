#!/usr/bin/env python3
"""Verify expected rows and report availability in the phase-3 static metrics CSV."""

import csv
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/phase3_static_metrics.csv")
with path.open(newline="", encoding="utf-8") as source:
    rows = list(csv.DictReader(source))

names = [row["repo"] for row in rows]
if len(names) != len(set(names)):
    raise SystemExit("FAIL: duplicate repository measurement rows")
measured = sum(row["status"] == "MEASURED" for row in rows)
missing = sum(row["status"] == "MISSING" for row in rows)
empty = sum(row["status"] == "EMPTY_OR_UNTRACKED" for row in rows)
if len(rows) != 14:
    raise SystemExit(f"FAIL: expected 14 phase-3 target rows; found {len(rows)}")
print(f"rows={len(rows)} unique={len(set(names))} measured={measured} empty_or_untracked={empty} missing={missing}")
for row in rows:
    print(
        f"{row['repo']} | {row['status']} | source_files={row.get('source_files', 'NA')}"
        f" | loc={row.get('source_lines_including_blank', 'NA')}"
        f" | fn_max={row.get('function_length_max_heuristic', 'NA')}"
        f" | branches={row.get('branch_token_count_heuristic', 'NA')}"
        f" | dup6={row.get('duplicate_six_line_windows_across_files', 'NA')}"
        f" | commits={row.get('git_commit_count', 'NA')}"
        f" | test_files={row.get('test_file_count_not_test_count', 'NA')}"
        f" | readme_sections={row.get('readme_sections', 'NA')}"
    )

catalog_path = Path("data/repos.csv")
with catalog_path.open(newline="", encoding="utf-8-sig") as source:
    catalog = list(csv.DictReader(source))
repo_keys = [(row["owner"].casefold(), row["repo"].casefold()) for row in catalog]
if len(repo_keys) != len(set(repo_keys)):
    raise SystemExit("FAIL: duplicate owner/repository rows in data/repos.csv")
if len(catalog) != 79:
    raise SystemExit(f"FAIL: expected 79 catalog rows; found {len(catalog)}")
print(f"repo_catalog_rows={len(catalog)} unique_owner_repo_pairs={len(set(repo_keys))}")

score_path = Path("data/subscores.csv")
with score_path.open(newline="", encoding="utf-8-sig") as source:
    scores = list(csv.DictReader(source))
if len(scores) != 36:
    raise SystemExit(f"FAIL: expected 36 score rows; found {len(scores)}")
print(f"subscore_rows={len(scores)}")

required_skill_files = [
    "PHASE_3_REPORT.md",
    "analysis/CQ_DRIVERS.md",
    "data/phase3_static_metrics.csv",
    "evidence/rubric/exclusive-edition-access.md",
    "skill-draft/SKILL.md",
    "skill-draft/references/weights-and-loss-ledger.md",
    "skill-draft/references/cq-drivers.md",
    "skill-draft/references/platform-rules.md",
    "skill-draft/references/pitfalls.md",
    "skill-draft/references/parameter-checklists.md",
    "skill-draft/scripts/pre-submit-gate.sh",
    "skill-draft/scripts/score-estimator.py",
    "skill-draft/template/package.json",
    "skill-draft/template/SECURITY.md",
    "skill-draft/template/ARCHITECTURE.md",
    "skill-draft/template/ASSUMPTIONS.md",
    "skill-draft/dry-run/BRIEF.md",
]
missing_skill = [name for name in required_skill_files if not Path(name).is_file()]
print(f"required_skill_files={len(required_skill_files)} missing_skill_files={len(missing_skill)}")
if missing_skill:
    raise SystemExit("FAIL: missing skill files: " + ", ".join(missing_skill))