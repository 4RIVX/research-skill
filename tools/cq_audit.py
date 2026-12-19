#!/usr/bin/env python3
"""Project-level entry point for the self-contained static CQ audit."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[1] / "skill-draft" / "scripts" / "cq_audit.py"), run_name="__main__")