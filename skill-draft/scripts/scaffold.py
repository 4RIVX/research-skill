#!/usr/bin/env python3
"""Safely copy the bundled PromptWars starter into a new project."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path
from typing import TextIO


SKILL_ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_ROOT = SKILL_ROOT / "template"


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
    except ValueError:
        return False
    return True


def scaffold(
    target: Path,
    *,
    apply: bool = False,
    template_root: Path = TEMPLATE_ROOT,
    skill_root: Path = SKILL_ROOT,
    output: TextIO | None = None,
) -> int:
    """Preview or copy missing starter files without replacing user files."""
    out = output or sys.stdout
    raw_target = target.expanduser().absolute()
    current = Path(raw_target.anchor)
    for part in raw_target.parts[1:]:
        current = current / part
        if current.is_symlink():
            print(f"Refusing a target path that traverses a symlink: {current}", file=out)
            return 2

    resolved_target = raw_target.resolve()
    resolved_skill = skill_root.resolve()
    resolved_template = template_root.resolve()
    if resolved_target == Path(resolved_target.anchor):
        print("Refusing a filesystem root as the project target.", file=out)
        return 2
    if (
        resolved_target == resolved_skill
        or _is_within(resolved_target, resolved_skill)
        or _is_within(resolved_skill, resolved_target)
    ):
        print("Refusing a target that overlaps the installed skill folder.", file=out)
        return 2
    if not resolved_template.is_dir():
        print(f"Starter template directory is missing: {resolved_template}", file=out)
        return 2
    if resolved_target.exists() and not resolved_target.is_dir():
        print("The project target exists and is not a directory.", file=out)
        return 2
    for parent in resolved_target.parents:
        if parent.exists() and not parent.is_dir():
            print(f"A target parent is not a directory: {parent}", file=out)
            return 2

    source_files = sorted(resolved_template.rglob("*"))
    if any(path.is_symlink() for path in source_files):
        print("Refusing a starter template containing symlinks.", file=out)
        return 2
    files = [path for path in source_files if path.is_file()]
    to_copy: list[tuple[Path, Path]] = []
    skipped: list[Path] = []
    skipped_package_pair: list[Path] = []
    blocked: list[Path] = []
    package_files = {Path("package.json"), Path("package-lock.json")}
    package_pair_conflict = any(
        (resolved_target / relative).exists() or (resolved_target / relative).is_symlink()
        for relative in package_files
    )

    for source in files:
        relative = source.relative_to(resolved_template)
        destination = resolved_target / relative
        if relative in package_files and package_pair_conflict:
            if destination.exists() or destination.is_symlink():
                skipped.append(relative)
            else:
                skipped_package_pair.append(relative)
            continue
        if destination.exists() or destination.is_symlink():
            skipped.append(relative)
            continue

        parents = list(relative.parents)
        blocked_for_file = False
        for parent in reversed(parents[:-1]):
            destination_parent = resolved_target / parent
            if destination_parent.is_symlink() or (
                destination_parent.exists() and not destination_parent.is_dir()
            ):
                blocked.append(parent)
                blocked_for_file = True
                break
        if not blocked_for_file:
            to_copy.append((source, destination))

    if blocked:
        unique_blocked = sorted(set(blocked), key=lambda path: path.as_posix())
        print("Cannot scaffold because a destination parent is not a safe directory:", file=out)
        for path in unique_blocked:
            print(f"  BLOCKED {path.as_posix()}", file=out)
        return 2

    for source, _destination in to_copy:
        print(f"ADD     {source.relative_to(resolved_template).as_posix()}", file=out)
    for relative in skipped:
        print(f"KEEP    {relative.as_posix()} (already exists; not overwritten)", file=out)
    for relative in skipped_package_pair:
        print(f"KEEP    {relative.as_posix()} (manifest/lockfile pair needs manual merge)", file=out)

    if not apply:
        print("Preview only; no files changed. Re-run with --apply to copy missing files.", file=out)
        return 0

    resolved_target.mkdir(parents=True, exist_ok=True)
    copied = 0
    for source, destination in to_copy:
        parent = destination.parent
        current = parent
        while current != resolved_target:
            if current.is_symlink():
                print(f"Refusing a symlink destination parent: {current}", file=out)
                return 2
            current = current.parent
        parent.mkdir(parents=True, exist_ok=True)
        if destination.exists() or destination.is_symlink():
            print(f"KEEP    {destination.relative_to(resolved_target).as_posix()} (appeared during copy)", file=out)
            continue
        shutil.copy2(source, destination)
        copied += 1

    print(f"Copied {copied} starter file(s); existing files were preserved.", file=out)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", required=True, type=Path, help="new project directory")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--dry-run", action="store_true", help="preview; this is the default")
    action.add_argument("--apply", action="store_true", help="copy missing files")
    args = parser.parse_args(argv)
    return scaffold(args.target, apply=args.apply)


if __name__ == "__main__":
    raise SystemExit(main())