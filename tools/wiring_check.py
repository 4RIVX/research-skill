#!/usr/bin/env python3
"""Repository-level entry point for the self-contained static wiring checker."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[1] / "skill-draft" / "scripts" / "wiring-check.py"), run_name="__main__")