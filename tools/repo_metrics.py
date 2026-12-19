#!/usr/bin/env python3
"""Project-level entry point for the self-contained read-only metrics inventory."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[1] / "skill-draft" / "scripts" / "repo_metrics.py"), run_name="__main__")