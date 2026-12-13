#!/usr/bin/env python3
"""Emit an explicit unsupported status instead of inventing a score estimate."""

import json


def main() -> int:
    print(
        json.dumps(
            {
                "status": "UNSUPPORTED",
                "estimate": None,
                "reason": "No official numeric weights or validated score model are available.",
                "evidence": "Captured parameter names and tiers only; score causality is UNKNOWN.",
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())