#!/usr/bin/env python3
"""Remove out-of-scope historical score/repo rows and add the supplied C4 candidate."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = ("legallens", "anubandh", "clauseguard", "exclusive edition", "promptwars-exclusive", "promptwars_exclusive")
CATALOG = ROOT / "data" / "repos.csv"
NEW_REPOSITORY = [
    "abhinavkhedwal4-maker",
    "blaugrana-vision",
    "PromptWars Virtual Challenge 4",
    "A",
    "97.08",
    "USER_PROVIDED_CLAIMED",
    "https://blaugrana-vision.vercel.app",
    "MIT",
    "2026-07-18T10:24:18Z",
    "2026-07-19T12:46:21Z",
    "2026-07-19 23:59 IST",
    "NA",
    "NA",
    "not-collected",
    "https://github.com/abhinavkhedwal4-maker/blaugrana-vision",
    "https://lnkd.in/dX6eEE7D",
    "Challenge 4 repo is linked from the author post; 97.08 is user-provided/claimed, not independently verified. GitHub API reports public, 160 KB, MIT; README links the deployed site. Remote source was read but not cloned or run.",
]


def read_csv(path: Path) -> tuple[list[str], list[list[str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.reader(handle))
    if not rows:
        raise ValueError(f"Empty CSV: {path}")
    return rows[0], rows[1:]


def write_csv(path: Path, header: list[str], rows: list[list[str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def in_excluded_scope(row: list[str]) -> bool:
    text = " ".join(row).casefold()
    return any(term in text for term in EXCLUDED)


def filter_table(path: Path) -> tuple[int, int]:
    header, rows = read_csv(path)
    kept = [row for row in rows if not in_excluded_scope(row)]
    removed = len(rows) - len(kept)
    write_csv(path, header, kept)
    return len(kept), removed


def main() -> int:
    for relative in ("data/repos.csv", "data/subscores.csv", "data/phase3_static_metrics.csv"):
        path = ROOT / relative
        kept, removed = filter_table(path)
        print(f"{relative}: {kept} rows retained; {removed} out-of-scope rows removed")

    header, rows = read_csv(CATALOG)
    challenge6_totals = {
        "https://github.com/roybishal362/airwise-urban-air-assistant": "98.78",
        "https://github.com/Samcode-16/AirAlly": "98.80",
    }
    for row in rows:
        if len(row) > 16 and row[14] in challenge6_totals:
            raw_total = challenge6_totals[row[14]]
            row[4] = "97.78"
            row[5] = "USER_DIRECTED_AI_EQ_APPROX"
            note = f"Raw leaderboard total {raw_total} includes manual evaluation; AI-equivalent comparison uses ~97.78 per user instruction."
            if note not in row[16]:
                row[16] = f"{row[16].strip()} {note}".strip()
    repo_url = NEW_REPOSITORY[14]
    existing_index = next((index for index, row in enumerate(rows) if len(row) > 14 and row[14] == repo_url), None)
    if existing_index is None:
        rows.append(NEW_REPOSITORY)
        write_csv(CATALOG, header, rows)
        print("data/repos.csv: added the Challenge 4 Abhinav repository row")
    else:
        rows[existing_index] = NEW_REPOSITORY
        write_csv(CATALOG, header, rows)
        print("data/repos.csv: Challenge 4 Abhinav repository row already present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())