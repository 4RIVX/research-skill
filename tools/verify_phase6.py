"""Validate Phase 6 dataset counts and required artifacts without network access."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def main() -> None:
    leaderboard = rows(ROOT / "data" / "challenge6_top10.csv")
    repos = rows(ROOT / "data" / "repos.csv")
    required = [
        ROOT / "PHASE_6_REPORT.md",
        ROOT / "analysis" / "challenge6-top10.md",
        ROOT / "evidence" / "rubric" / "challenge6-account-rules.md",
        ROOT / "skill-draft" / "references" / "manual-round.md",
        ROOT / "skill-draft" / "references" / "self-audit.md",
        ROOT / "skill-draft" / "scripts" / "originality-check.py",
    ]

    expected_ranks = [str(number) for number in range(1, 11)]
    assert [row["rank"] for row in leaderboard] == expected_ranks, "leaderboard must have ranks 1–10 in order"
    assert len({row["leaderboard_name"] for row in leaderboard}) == 10, "leaderboard names must be unique"
    assert all(float(row["displayed_score"]) > 0 for row in leaderboard), "every displayed score must parse"

    repo_keys = [(row["owner"].casefold(), row["repo"].casefold()) for row in repos]
    assert len(repo_keys) == len(set(repo_keys)), "repository catalog contains duplicate owner/repo keys"
    sahil = [row for row in repos if row["owner"].casefold() == "sahilsalaria811" and row["repo"].casefold() == "saafsaans"]
    assert len(sahil) == 1 and sahil[0]["link_grade"] == "C", "SaafSaans must be cataloged once as grade C"
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    assert not missing, f"required Phase 6 files missing: {missing}"

    print(f"Challenge 6 leaderboard entries: {len(leaderboard)}")
    print(f"Repository catalog entries: {len(repos)}; unique owner/repo keys: {len(set(repo_keys))}")
    print(f"Unique repo candidates in top ten: {sum(row['link_grade'] in {'A', 'B', 'C'} for row in leaderboard)}")
    print(f"Required Phase 6 files present: {len(required)}/{len(required)}")


if __name__ == "__main__":
    main()