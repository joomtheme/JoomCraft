"""Browser fixture tests; actual Chromium + axe are required for integration."""
import os
from pathlib import Path
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import unittest

import audit


class Fixture(BaseHTTPRequestHandler):
    def do_GET(self):
        bad = self.path == "/broken"
        style = "width:1800px" if bad else "max-width:100%"
        extra = '<img src="/pixel.svg"><script>throw new Error("fixture")</script>' if bad else ""
        if self.path == "/pixel.svg":
            body = b'<svg xmlns="http://www.w3.org/2000/svg" width="1" height="1"></svg>'
            kind = "image/svg+xml"
        else:
            body = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                    '<meta name="viewport" content="width=device-width, initial-scale=1">'
                    '<title>Fixture</title></head><body><main><h1>Fixture</h1>'
                    '<a href="#content">Read more</a><div id="content" style="' + style +
                    '">Example content</div>' + extra + '</main></body></html>').encode()
            kind = "text/html"
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class PolicyTests(unittest.TestCase):
    def test_loopback(self):
        self.assertEqual(audit.origin("http://127.0.0.1:9000/"), ("http", "127.0.0.1", 9000))
        for url in ("https://127.0.0.1:9000/", "http://localhost:9000/", "http://example.org:9000/",
                    "http://user@127.0.0.1:9000/", "http://127.0.0.1/"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                audit.origin(url)

    def test_report_states(self):
        for status, expected in (("pass", "pass"), ("skip", "incomplete"), ("error", "incomplete"), ("fail", "fail")):
            report = {"viewports": [{"checks": [{"status": status}] * 7}] * 8}
            self.assertEqual(audit.outcome(report), expected)
        self.assertEqual(audit.outcome({"viewports": []}), "incomplete")


class BrowserTests(unittest.TestCase):
    def test_good_and_bad_fixtures(self):
        axe = Path(__file__).parent / "node_modules/axe-core/axe.min.js"
        self.assertTrue(axe.is_file(), "Install the pinned axe-core dependency before integration tests")
        server = ThreadingHTTPServer(("127.0.0.1", 0), Fixture)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{server.server_port}"
            with tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                good = audit.audit(base + "/", root / "good", axe, os.getenv("CHROMIUM_EXECUTABLE"))
                self.assertEqual(good["outcome"], "pass", good)
                self.assertEqual(len(list((root / "good").glob("*.png"))), 8)
                bad = audit.audit(base + "/broken", root / "bad", axe, os.getenv("CHROMIUM_EXECUTABLE"))
                self.assertEqual(bad["outcome"], "fail", bad)
                checks = {c["id"]: c for c in bad["viewports"][0]["checks"]}
                for code in ("BR-002", "BR-005", "BR-006"):
                    self.assertEqual(checks[code]["status"], "fail", checks)
        finally:
            server.shutdown()
            server.server_close()
            thread.join()


if __name__ == "__main__":
    unittest.main()
