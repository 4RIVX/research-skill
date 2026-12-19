#!/usr/bin/env python3
"""Command-name-compatible entry point for the static wiring check."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).with_name("wiring_check.py")), run_name="__main__")