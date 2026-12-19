#!/usr/bin/env python3
"""Make bounded, read-only HTTP checks against a user-supplied deployment URL."""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen

MAX_BODY_BYTES = 64 * 1024
LOGIN_PATH = re.compile(r"/(?:login|signin|sign-in|auth)(?:/|$)", re.IGNORECASE)
CHECK_HEADERS = (
    "content-security-policy", "strict-transport-security", "x-content-type-options", "x-frame-options"
)


def validate_url(value: str) -> str:
    parsed = urlparse(value)
    local_http = parsed.scheme == "http" and parsed.hostname in {"localhost", "127.0.0.1", "::1"}
    if parsed.scheme != "https" and not local_http:
        raise ValueError("Use an HTTPS deployment URL (HTTP is allowed only for localhost tests).")
    if not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("The URL must have a hostname and must not contain embedded credentials.")
    return value.rstrip("/")


def fetch_check(url: str, timeout: float, max_seconds: float) -> dict[str, object]:
    request = Request(url, headers={"User-Agent": "promptwars-post-deploy-check/1.0", "Accept": "text/html,application/json"})
    start = time.perf_counter()
    try:
        with urlopen(request, timeout=timeout) as response:
            body = response.read(MAX_BODY_BYTES + 1)
            status = response.status
            final_url = response.geturl()
            headers = {name.lower(): value for name, value in response.headers.items()}
    except HTTPError as error:
        status = error.code
        final_url = error.geturl()
        headers = {name.lower(): value for name, value in error.headers.items()}
        body = error.read(MAX_BODY_BYTES + 1)
    except (URLError, TimeoutError, OSError) as error:
        return {"url": url, "passed": False, "error": type(error).__name__, "elapsed_ms": round((time.perf_counter() - start) * 1000, 1)}

    elapsed_ms = round((time.perf_counter() - start) * 1000, 1)
    final = urlparse(final_url)
    login_redirect = bool(LOGIN_PATH.search(final.path))
    warnings = [f"missing {name}" for name in CHECK_HEADERS if name not in headers]
    if len(body) > MAX_BODY_BYTES:
        warnings.append("response body truncated after 64 KiB")
    return {
        "url": url,
        "final_url": final_url,
        "status": status,
        "elapsed_ms": elapsed_ms,
        "content_type": headers.get("content-type", ""),
        "security_headers_present": [name for name in CHECK_HEADERS if name in headers],
        "warnings": warnings,
        "login_path_detected": login_redirect,
        "passed": 200 <= status < 400 and elapsed_ms <= max_seconds * 1000 and not login_redirect,
    }


def run_checks(base_url: str, health_path: str = "/api/health", samples: int = 1,
               timeout: float = 8.0, max_seconds: float = 3.0) -> dict[str, object]:
    base = validate_url(base_url)
    if not 1 <= samples <= 5:
        raise ValueError("samples must be between 1 and 5")
    root_url = base + "/"
    health_url = urljoin(base + "/", health_path.lstrip("/"))
    results = [
        {"sample": sample, "root": fetch_check(root_url, timeout, max_seconds),
         "health": fetch_check(health_url, timeout, max_seconds)}
        for sample in range(1, samples + 1)
    ]
    passed = all(row["root"]["passed"] and row["health"]["passed"] for row in results)
    return {
        "base_url": base,
        "samples_in_this_run": samples,
        "results": results,
        "passed": passed,
        "limitations": [
            "A single run, even with repeated samples, does not satisfy a multi-day uptime history.",
            "This check cannot verify a phone/private-browser session, provider-key correctness, complete UX, or every login-wall flow.",
            "Missing security headers are warnings; review them for the actual host and app requirements.",
        ],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="public HTTPS deployment URL; no request body is sent")
    parser.add_argument("--health-path", default="/api/health")
    parser.add_argument("--samples", type=int, default=1, help="repeat GET checks in this run (1–5)")
    parser.add_argument("--timeout", type=float, default=8.0)
    parser.add_argument("--max-seconds", type=float, default=3.0)
    args = parser.parse_args(argv)
    try:
        result = run_checks(args.url, args.health_path, args.samples, args.timeout, args.max_seconds)
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())