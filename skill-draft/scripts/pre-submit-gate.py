#!/usr/bin/env python3
"""Check GitHub submission constraints without executing project code."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

MAX_REPOSITORY_KB = 10 * 1024
IGNORED_DIRS = {".git", "node_modules", "dist", "coverage", ".next", ".venv", "repos"}
TEXT_SUFFIXES = {
    ".cjs", ".css", ".env", ".html", ".js", ".json", ".md", ".mjs", ".py", ".sh",
    ".toml", ".ts", ".tsx", ".txt", ".yaml", ".yml",
}
SECRET_PATTERNS = (
    ("private key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("OpenAI-style key", re.compile(r"\bsk-[A-Za-z0-9]{24,}\b")),
    ("credential assignment", re.compile(r"(?i)\b(?:api[_-]?key|secret[_-]?key|access[_-]?token|password)\b\s*[:=]\s*[\"']?(?!your[-_ ]|replace|example|demo|placeholder|changeme)[A-Za-z0-9_./+=-]{16,}")),
)
BOT_BRANCH = re.compile(r"(?:^|[/_-])(?:bot|dependabot|renovate|copilot)(?:$|[/_-])", re.IGNORECASE)
REQUIRED_DOCS = ("README.md", "SECURITY.md", "ARCHITECTURE.md", "ASSUMPTIONS.md", ".env.example")
GIT_TEXT_GLOBS = (
    "*.cjs", "*.css", "*.env", "*.html", "*.js", "*.json", "*.md", "*.mjs", "*.py",
    "*.sh", "*.toml", "*.ts", "*.tsx", "*.txt", "*.yaml", "*.yml",
)


def run_git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(root), *args],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return result.stdout.strip()


def github_repository(remote: str) -> tuple[str, str] | None:
    match = re.search(r"github\.com[:/]([^/]+)/([^/]+?)(?:\.git)?$", remote.strip())
    if not match:
        return None
    return match.group(1), match.group(2)


def github_json(url: str) -> object:
    request = Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "promptwars-pre-submit-gate"})
    with urlopen(request, timeout=12) as response:
        return json.load(response)


def scan_for_secrets(root: Path) -> list[str]:
    findings: list[str] = []
    for path in root.rglob("*"):
        if not path.is_file() or any(part in IGNORED_DIRS for part in path.parts):
            continue
        if path.name in {".env.example", ".env.sample", ".env.template"}:
            continue
        if (path.suffix.lower() not in TEXT_SUFFIXES and not path.name.lower().startswith(".env")) or path.stat().st_size > 1_000_000:
            continue
        try:
            content = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for label, pattern in SECRET_PATTERNS:
            if pattern.search(content):
                findings.append(f"{path.relative_to(root)}: possible {label}")
    return findings


def scan_git_history(root: Path) -> tuple[int, list[str]]:
    command = ["git", "-C", str(root), "log", "--all", "--format=", "--patch", "--", *GIT_TEXT_GLOBS]
    process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding="utf-8", errors="replace")
    findings: set[str] = set()
    current_path = "unknown path"
    if process.stdout is not None:
        for line in process.stdout:
            if line.startswith("diff --git a/"):
                path_match = re.search(r"^diff --git a/(.*?) b/", line)
                if path_match:
                    current_path = path_match.group(1)
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    findings.add(f"{current_path}: possible {label} in Git history")
    return process.wait(), sorted(findings)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", nargs="?", default=".", type=Path, help="project directory inside a GitHub clone")
    parser.add_argument("--local-only", action="store_true", help="skip GitHub visibility/size/branch checks for a nested prototype")
    args = parser.parse_args()
    project = args.repo.resolve()
    if not project.is_dir():
        print(f"FAIL project directory does not exist: {project}")
        return 2

    try:
        git_root = Path(run_git(project, "rev-parse", "--show-toplevel"))
        local_branches = run_git(git_root, "branch", "--format=%(refname:short)").splitlines()
        remote = run_git(git_root, "remote", "get-url", "origin")
    except (subprocess.CalledProcessError, FileNotFoundError) as error:
        print(f"FAIL Git repository/origin unavailable: {error}")
        return 2

    failures = 0
    if len(local_branches) == 1:
        print(f"PASS local branches: {local_branches[0]}")
    else:
        print(f"FAIL local branches: expected 1, found {len(local_branches)} ({', '.join(local_branches)})")
        failures += 1

    if args.local_only:
        print("NOT_RUN GitHub visibility/size/branch checks: local-only mode for a nested prototype")
    else:
        repository = github_repository(remote)
        if repository is None:
            print(f"FAIL origin is not a GitHub repository: {remote}")
            failures += 1
        else:
            owner, name = repository
            api_base = f"https://api.github.com/repos/{owner}/{name}"
            try:
                metadata = github_json(api_base)
                if metadata.get("private") is False:
                    print("PASS repository visibility: public")
                else:
                    print("FAIL repository visibility: not public")
                    failures += 1

                size_kb = metadata.get("size")
                if isinstance(size_kb, int) and size_kb < MAX_REPOSITORY_KB:
                    print(f"PASS GitHub repository size: {size_kb} KB (< 10240 KB)")
                else:
                    print(f"FAIL GitHub repository size: {size_kb!r} KB (limit is < 10240 KB)")
                    failures += 1

                branches = github_json(f"{api_base}/branches?per_page=100")
                names = [entry.get("name", "") for entry in branches] if isinstance(branches, list) else []
                if len(names) == 1:
                    print(f"PASS GitHub branches: {names[0]}")
                else:
                    print(f"FAIL GitHub branches: expected 1, found {len(names)} ({', '.join(names)})")
                    failures += 1
                bot_names = [branch for branch in names if BOT_BRANCH.search(branch)]
                if bot_names:
                    print(f"FAIL bot-like branches: {', '.join(bot_names)}")
                    failures += 1
                else:
                    print("PASS bot-like branches: none found")
            except (HTTPError, URLError, TimeoutError, ValueError, AttributeError) as error:
                print(f"FAIL public GitHub checks could not be verified: {error}")
                failures += 1

    findings = scan_for_secrets(project)
    if findings:
        print("FAIL possible secrets:")
        for finding in findings:
            print(f"  {finding}")
        failures += 1
    else:
        print("PASS working-tree secret-pattern scan: no matches")

    if not args.local_only and project == git_root:
        history_status, history_findings = scan_git_history(git_root)
        if history_status != 0:
            print("FAIL Git-history secret scan could not complete")
            failures += 1
        elif history_findings:
            print("FAIL possible secrets in Git history:")
            for finding in history_findings:
                print(f"  {finding}")
            failures += 1
        else:
            print("PASS Git-history secret-pattern scan: no matches")
    else:
        print("NOT_RUN Git-history secret scan: nested project or local-only mode")

    for document in REQUIRED_DOCS:
        status = "PASS" if (project / document).is_file() else "WARN"
        print(f"{status} required evidence file: {document}")

    print("NOT_RUN project commands: lint, typecheck, tests, coverage, build, accessibility, audit")
    print("Project commands are intentionally not run by this static gate; use a disposable, secret-free, network-disabled sandbox.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())