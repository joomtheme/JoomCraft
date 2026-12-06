"""Run one disposable Joomla starter smoke test; no production targets."""
import argparse
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
import tempfile
import time
from urllib.request import build_opener, HTTPRedirectHandler, ProxyHandler

ROOT = Path(__file__).resolve().parents[1]
IMAGES = {"5": "joomla:5.4.12-php8.3-apache", "6": "joomla:6.2.2-php8.4-apache"}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


HTTP = build_opener(ProxyHandler({}), NoRedirect())


def fetch(url):
    with HTTP.open(url, timeout=5) as response:
        return response.status, response.read(2_000_000).decode("utf-8", "replace")


def run(major):
    project = "joomlab-" + secrets.token_hex(6)
    result = {"target": IMAGES[major], "database": "mariadb:11.4",
              "outcome": "incomplete", "checks": [], "image_ids": {}}
    with tempfile.TemporaryDirectory(prefix="joomlab-") as directory:
        # The package is public; allow the container service account to read it.
        Path(directory).chmod(0o755)
        env = dict(os.environ, JOOMLAB_IMAGE=IMAGES[major],
                   JOOMLAB_DB_PASSWORD=secrets.token_hex(24),
                   JOOMLAB_ADMIN_PASSWORD="Lab!" + secrets.token_hex(24),
                   JOOMLAB_FIXTURE_DIR=directory)
        compose = ["docker", "compose", "-p", project, "-f", str(ROOT / "docker/compose.yml")]

        def dc(*args, **kw):
            return subprocess.run(compose + list(args), env=env, cwd=ROOT, **kw)

        def check(name, condition):
            result["checks"].append({"name": name, "status": "pass" if condition else "fail"})
            if not condition:
                raise RuntimeError(name)

        started = False
        try:
            subprocess.run([sys.executable, str(ROOT / "examples/templates/build.py"),
                            "--output", str(Path(directory) / "starter.zip")], check=True, timeout=60)
            dc("config", "--quiet", check=True, timeout=30)
            started = True
            dc("up", "-d", check=True, timeout=600)
            port = dc("port", "joomla", "80", check=True, capture_output=True, text=True, timeout=30).stdout.strip()
            if not re.fullmatch(r"127\.0\.0\.1:[0-9]+", port):
                raise RuntimeError("Unexpected non-loopback port")
            base = "http://" + port
            deadline = time.monotonic() + 300
            ready = False
            while time.monotonic() < deadline:
                probe = dc("exec", "-T", "joomla", "test", "-f", "/var/www/html/templates/joomcraft_starter/index.php", timeout=15, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                if probe.returncode == 0:
                    try:
                        status, body = fetch(base + "/")
                        if status == 200 and "JoomLab Fixture" in body:
                            ready = True
                            break
                    except (OSError, ValueError):
                        pass
                time.sleep(5)
            check("automatic installation and HTTP readiness", ready)
            dc("exec", "-T", "joomla", "php", "/joomlab/activate.php", check=True, timeout=30)
            status, body = fetch(base + "/")
            check("starter is active", status == 200 and 'class="jc-site"' in body and 'id="jc-main"' in body)
            check("stylesheet referenced", "/media/templates/site/joomcraft_starter/css/template.css" in body)
            status, css = fetch(base + "/media/templates/site/joomcraft_starter/css/template.css")
            check("stylesheet served", status == 200 and "--jc-canvas" in css)
            for service in ("joomla", "db"):
                cid = dc("ps", "-q", service, check=True, capture_output=True, text=True, timeout=30).stdout.strip()
                result["image_ids"][service] = subprocess.check_output(
                    ["docker", "inspect", "--format", "{{.Image}}", cid], text=True, timeout=30).strip()
            result["outcome"] = "pass"
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
            result["outcome"] = "fail" if any(c["status"] == "fail" for c in result["checks"]) else "incomplete"
            result["error_type"] = type(exc).__name__
        finally:
            if started:
                try:
                    dc("down", "--volumes", "--remove-orphans", check=True, timeout=120)
                except (OSError, subprocess.SubprocessError):
                    result["cleanup_failed"] = True
                    if result["outcome"] == "pass":
                        result["outcome"] = "incomplete"
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--joomla", choices=IMAGES, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    if args.report.exists():
        parser.error("report path must not already exist")
    result = run(args.joomla)
    with args.report.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
    print(json.dumps(result, indent=2))
    sys.exit({"pass": 0, "fail": 1, "incomplete": 2}[result["outcome"]])
