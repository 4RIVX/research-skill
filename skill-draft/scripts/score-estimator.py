#!/usr/bin/env python3
"""Transparent FIT-only weighted-score diagnostic; not an evaluator clone."""

import argparse
import json

VIRTUAL = {
    "alignment": 0.32,
    "code_quality": 0.24,
    "security": 0.17,
    "efficiency": 0.11,
    "testing": 0.08,
    "accessibility": 0.08,
}
EXCLUSIVE = {**VIRTUAL, "efficiency": 0.15}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--event", choices=("virtual", "exclusive-fit"), default="virtual")
    for key in VIRTUAL:
        parser.add_argument("--" + key.replace("_", "-"), type=float, required=True, dest=key)
    args = parser.parse_args()
    for key in VIRTUAL:
        value = getattr(args, key)
        if not 0 <= value <= 100:
            parser.error(f"--{key.replace('_', '-')} must be between 0 and 100")
    weights = VIRTUAL if args.event == "virtual" else EXCLUSIVE
    total_weight = sum(weights.values())
    estimate = sum(getattr(args, key) * weight for key, weight in weights.items()) / total_weight
    result = {
        "estimate": round(estimate, 4),
        "event_profile": args.event,
        "weights_used_normalized": {key: round(value / total_weight, 6) for key, value in weights.items()},
        "evidence": "FIT (user-supplied approximate model, not independently recomputed)",
        "reported_in_sample_error": 0.06,
        "reported_held_out_error": 0.24,
        "warning": "Diagnostic only; not official weights, not a rank prediction, and not comparable across events.",
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())