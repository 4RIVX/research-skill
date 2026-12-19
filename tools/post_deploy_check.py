#!/usr/bin/env python3
"""Repository-level entry point for the self-contained deployment smoke checker."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[1] / "skill-draft" / "scripts" / "post-deploy-check.py"), run_name="__main__")