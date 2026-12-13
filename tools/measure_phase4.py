#!/usr/bin/env python3
"""Rebuild the Phase 4 static metrics from the selected local checkouts."""

import csv
import sys
from io import StringIO
from pathlib import Path

from measure import measure

ROOT = Path(__file__).resolve().parents[1]
LOCAL_TARGETS = (
    ("vinaybhadane", "SmartStadium"),
    ("maheshmm7", "Carbon-Twin"),
    ("roybishal362", "airwise-urban-air-assistant"),
    ("Samcode-16", "AirAlly"),
    ("PrashantDevX", "Vayu_Hack2Skill"),
    ("chinmaymeshram1-wq", "promptwar"),
    ("Programmer-NITIN", "EcoStep"),
    ("Shreekumar-Shah-AICTE", "Wayfare"),
    ("LuciferAksh", "Electify-India"),
    ("vedant7007", "delta-carbon-coach"),
    ("pilla-tharun-kumar", "Pranalika-challenge-5"),
    ("akshayparihardev", "Promptwars-Challenge-5"),
    ("benayaram", "Prompt-Wars---5"),
    ("YohimaShetty", "EventHarbor-AI"),
)


def main() -> int:
    rows = []
    for owner, repo in LOCAL_TARGETS:
        path = ROOT / "repos" / f"{owner}__{repo}"
        if not path.is_dir():
            print(f"MISSING local checkout: {path}", file=sys.stderr)
            return 2
        rows.append(measure(str(path.relative_to(ROOT))))

    fields = sorted({key for row in rows for key in row})
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    destination = ROOT / "data" / "phase4_static_metrics.csv"
    destination.write_text(output.getvalue(), encoding="utf-8", newline="")
    print(f"Wrote {len(rows)} static rows to {destination.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())