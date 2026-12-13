#!/usr/bin/env python3
"""Validate Phase 4 counts, scope exclusions, size statistics, and duplicate signal."""

import csv
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGETS = ROOT / "data" / "phase4_targets.csv"
METRICS = ROOT / "data" / "phase4_static_metrics.csv"
EXCLUDED = ("legallens", "anubandh", "clauseguard", "exclusive edition", "promptwars-exclusive")
ACTIVE_TEXT = (
    ROOT / "data" / "repos.csv",
    ROOT / "data" / "subscores.csv",
    ROOT / "data" / "phase3_static_metrics.csv",
    ROOT / "data" / "phase4_targets.csv",
    ROOT / "PHASE_2_REPORT.md",
    ROOT / "PHASE_3_REPORT.md",
    ROOT / "PHASE_4_REPORT.md",
    ROOT / "analysis" / "CQ_DRIVERS.md",
    ROOT / "analysis" / "phase4-parameter-comparison.md",
    ROOT / "skill-draft" / "SKILL.md",
    ROOT / "skill-draft" / "references" / "parameter-checklists.md",
    ROOT / "skill-draft" / "references" / "platform-rules.md",
    ROOT / "skill-draft" / "references" / "pitfalls.md",
    ROOT / "skill-draft" / "references" / "weights-and-loss-ledger.md",
    *(ROOT / "analysis").glob("*.md"),
    *(ROOT / "skill-draft").rglob("*.md"),
)
PLANNER_MODULES = (
    ROOT / "repos" / "pilla-tharun-kumar__Pranalika-challenge-5" / "src" / "engine" / "budget.ts",
    ROOT / "repos" / "akshayparihardev__Promptwars-Challenge-5" / "src" / "engine" / "budget.ts",
    ROOT / "repos" / "benayaram__Prompt-Wars---5" / "src" / "engine" / "budget.ts",
    ROOT / "repos" / "YohimaShetty__EventHarbor-AI" / "src" / "engine" / "budget.ts",
)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    targets = read_csv(TARGETS)
    metrics = read_csv(METRICS)
    catalog = read_csv(ROOT / "data" / "repos.csv")
    assert len(targets) == 15 and len({(row["owner"], row["repo"]) for row in targets}) == 15
    assert len(metrics) == 14 and len({row["repo"] for row in metrics}) == 14
    assert all(row["status"] == "MEASURED" for row in metrics)
    assert {row["phase4_comparison_score"] for row in targets if row["challenge"].startswith("Challenge 6")} == {"97.78", "97.27"}

    out_of_scope = []
    for path in ACTIVE_TEXT:
        text = path.read_text(encoding="utf-8", errors="replace").casefold()
        for term in EXCLUDED:
            if term in text:
                out_of_scope.append(f"{path.relative_to(ROOT)} contains {term}")
    assert not out_of_scope, "Out-of-scope text remains: " + "; ".join(out_of_scope)

    lines = sorted(int(row["nonblank_source_lines"]) for row in metrics)
    median = (lines[6] + lines[7]) / 2
    in_planning_range = sum(3_000 <= value <= 5_000 for value in lines)
    hashes = {hashlib.sha256(path.read_bytes()).hexdigest() for path in PLANNER_MODULES}
    assert len(hashes) == 1, "Challenge 5 shared module hashes differ"

    print(f"targets={len(targets)} local_static_metrics={len(metrics)} unique=verified")
    print(f"repo_score_rows={len(read_csv(ROOT / 'data' / 'repos.csv'))}; subscores={len(read_csv(ROOT / 'data' / 'subscores.csv'))}")
    print(f"nonblank_source_lines_min={lines[0]} median={median:g} max={lines[-1]} in_3000_to_5000={in_planning_range}/{len(lines)}")
    print(f"challenge5_budget_sha256={next(iter(hashes))} identical_files={len(PLANNER_MODULES)}")
    for target in targets:
        match = next(
            (row for row in catalog if row.get("owner", "").casefold() == target["owner"].casefold()
             and row.get("repo", "").casefold() == target["repo"].casefold()),
            None,
        )
        license_value = match.get("license", "UNKNOWN") if match else "REMOTE_ONLY_OR_UNKNOWN"
        print(f"license {target['owner']}/{target['repo']}: {license_value}")
    print("out_of_scope_active_tables_and_rules=0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())