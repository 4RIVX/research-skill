"""Local-only tests for safe URL handling and deployment smoke checks."""

from __future__ import annotations

import importlib.util
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

SCRIPT = Path(__file__).with_name("post-deploy-check.py")
SPEC = importlib.util.spec_from_file_location("post_deploy_check", SCRIPT)
assert SPEC is not None and SPEC.loader is not None
post_deploy_check = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(post_deploy_check)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Security-Policy", "default-src 'self'")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.end_headers()
        self.wfile.write(b'{"ok":true}')

    def log_message(self, _format: str, *_args: object) -> None:
        return


class PostDeployCheckTests(unittest.TestCase):
    def test_refuses_non_https_public_urls_and_embedded_credentials(self) -> None:
        with self.assertRaisesRegex(ValueError, "HTTPS"):
            post_deploy_check.validate_url("http://example.com")
        with self.assertRaisesRegex(ValueError, "credentials"):
            post_deploy_check.validate_url("https://user:pass@example.com")

    def test_local_smoke_checks_only_get_root_and_health(self) -> None:
        server = HTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{server.server_port}"
            result = post_deploy_check.run_checks(url, samples=2, max_seconds=2)
            self.assertTrue(result["passed"])
            self.assertEqual(len(result["results"]), 2)
            self.assertTrue(all(row["health"]["status"] == 200 for row in result["results"]))
        finally:
            server.shutdown()
            thread.join(timeout=2)
            server.server_close()

    def test_sample_count_is_bounded(self) -> None:
        with self.assertRaisesRegex(ValueError, "between 1 and 5"):
            post_deploy_check.run_checks("http://localhost:8000", samples=6)


if __name__ == "__main__":
    unittest.main()