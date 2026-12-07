"""Run one disposable Joomla starter smoke test; no production targets."""
import argparse
import json
from html.parser import HTMLParser
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys
import tempfile
import time
from urllib.parse import urljoin, urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, ProxyHandler

ROOT = Path(__file__).resolve().parents[1]
IMAGES = {"5": "joomla:5.4.12-php8.3-apache@sha256:652bf5a6bd0f4788a009615498601b8ec9089eebce8c7af2fce883c7d3ce510d",
          "6": "joomla:6.2.2-php8.4-apache@sha256:94de7bd9aacc0b6474f8c629e40966a4d218be9cfa3b0c5e7c5e35a1ffb010b6"}
DB_IMAGE = "mariadb:11.4@sha256:221c31c85c2243416cd7067326bc803694243bcf1d1edd3e655bee3e3124a476"
EXPECTED_CMS = {"5": "5.4.12", "6": "6.2.2"}
EXPECTED_PHP = {"5": "8.3.", "6": "8.4."}
PATCHED_IMAGES = {"5": "joomlab-patched-joomla5:ci", "6": "joomlab-patched-joomla6:ci"}
PATCHED_DB = "joomlab-patched-mariadb:ci"


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


HTTP = build_opener(ProxyHandler({}), NoRedirect())


def fetch(url):
    with HTTP.open(url, timeout=5) as response:
        return response.status, response.read(2_000_000).decode("utf-8", "replace")


class StylesheetLinks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "link" and "stylesheet" in (attributes.get("rel") or "").lower().split():
            href = attributes.get("href")
            if href:
                self.hrefs.append(href)


def starter_stylesheet(html, base, template="starter"):
    parser = StylesheetLinks()
    parser.feed(html)
    origin = urlsplit(base)
    expected = f"/media/templates/site/joomcraft_{template}/css/template.css"
    for href in parser.hrefs:
        url = urljoin(base + "/", href)
        parts = urlsplit(url)
        if (parts.scheme, parts.netloc, parts.path) == (origin.scheme, origin.netloc, expected):
            return url, len(parser.hrefs)
    return None, len(parser.hrefs)


def run(major, browser_out=None, axe_path=None, with_module=False, remediated=False, template="starter"):
    if template not in ("starter", "editorial", "institutional", "documentation"):
        raise ValueError("Unknown template")
    if template != "starter" and with_module:
        raise ValueError("Notice regression uses the baseline starter fixture")
    project = "joomlab-" + secrets.token_hex(6)
    target = PATCHED_IMAGES[major] if remediated else IMAGES[major]
    database = PATCHED_DB if remediated else DB_IMAGE
    result = {"target": target, "database": database, "remediated_candidate": remediated, "template": template,
              "outcome": "incomplete", "checks": [], "image_ids": {}}
    with tempfile.TemporaryDirectory(prefix="joomlab-") as directory:
        # The package is public; allow the container service account to read it.
        Path(directory).chmod(0o755)
        env = dict(os.environ, JOOMLAB_IMAGE=target, JOOMLAB_DB_IMAGE=database,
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
                            "--template", template, "--output", str(Path(directory) / "starter.zip")], check=True, timeout=60)
            if with_module:
                subprocess.run([sys.executable, str(ROOT / "examples/extensions/build.py"),
                                "--output", str(Path(directory) / "notice.zip")], check=True, timeout=60)
            selected_ids = {}
            if remediated:
                for service, image, upstream in (
                        ("joomla", target, IMAGES[major]), ("db", database, DB_IMAGE)):
                    selected_image = json.loads(subprocess.check_output(
                        ["docker", "image", "inspect", image], text=True, timeout=30))[0]
                    labels = selected_image["Config"].get("Labels") or {}
                    check("remediation candidate base " + service,
                          labels.get("org.joomcraft.lab.base") == upstream
                          and selected_image["Os"] == "linux" and selected_image["Architecture"] == "amd64")
                    selected_ids[service] = selected_image["Id"]
            dc("config", "--quiet", check=True, timeout=30)
            started = True
            options = ["--pull", "never"] if remediated else []
            dc("up", "-d", *options, check=True, timeout=600)
            port = dc("port", "joomla", "80", check=True, capture_output=True, text=True, timeout=30).stdout.strip()
            if not re.fullmatch(r"127\.0\.0\.1:[0-9]+", port):
                raise RuntimeError("Unexpected non-loopback port")
            base = "http://" + port
            deadline = time.monotonic() + 300
            ready = False
            result["readiness"] = {"configuration_present": False, "http_status": None}
            while time.monotonic() < deadline:
                probe = dc("exec", "-T", "joomla", "test", "-f", "/var/www/html/configuration.php", timeout=15, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                result["readiness"]["configuration_present"] = probe.returncode == 0
                if probe.returncode == 0:
                    try:
                        status, body = fetch(base + "/")
                        result["readiness"]["http_status"] = status
                        if status == 200:
                            ready = True
                            break
                    except (OSError, ValueError) as exc:
                        result["readiness"]["http_error_type"] = type(exc).__name__
                        if getattr(exc, "code", None):
                            result["readiness"]["http_status"] = exc.code
                time.sleep(5)
            check("CMS bootstrap and HTTP readiness", ready)
            # Record the installed CMS and actual running PHP/database versions.
            # Only read the disposable fixture configuration; print no credentials.
            version_probe = (
                'require "/var/www/html/configuration.php"; '
                '$c = new JConfig(); '
                'if ($c->host !== "db" || $c->db !== "joomlab" || $c->user !== "joomlab" '
                '|| $c->sitename !== "JoomLab Fixture") { exit(1); } '
                '$xml = simplexml_load_file("/var/www/html/administrator/manifests/files/joomla.xml"); '
                '$db = new mysqli("db", $c->user, $c->password, $c->db); '
                'echo json_encode(["joomla" => (string) $xml->version, "php" => PHP_VERSION, '
                '"database" => $db->query("SELECT VERSION()")->fetch_row()[0]], JSON_THROW_ON_ERROR);'
            )
            result["versions"] = json.loads(dc(
                "exec", "-T", "joomla", "php", "-r", version_probe, check=True,
                capture_output=True, text=True, timeout=30).stdout)
            check("exact CMS and runtime versions",
                  result["versions"]["joomla"] == EXPECTED_CMS[major]
                  and result["versions"]["php"].startswith(EXPECTED_PHP[major])
                  and result["versions"]["database"].startswith("11.4."))
            # InstallerHelper unpacks beside the archive. Preserve the read-only
            # fixture mount and stage a disposable copy in Joomla's writable tmp.
            staged = dc("exec", "-T", "--user", "www-data", "joomla", "cp",
                        "/fixtures/starter.zip", "/var/www/html/tmp/joomcraft-starter.zip",
                        timeout=30)
            check("stage starter in writable Joomla tmp", staged.returncode == 0)
            installed = dc("exec", "-T", "--user", "www-data", "joomla", "php", "cli/joomla.php",
                           "extension:install", "--path=/var/www/html/tmp/joomcraft-starter.zip", "--no-interaction",
                           capture_output=True, text=True, timeout=120)
            result["installer_exit_code"] = installed.returncode
            if installed.returncode != 0:
                diagnostic = installed.stdout + "\n" + installed.stderr
                for secret in (env["JOOMLAB_ADMIN_PASSWORD"], env["JOOMLAB_DB_PASSWORD"]):
                    diagnostic = diagnostic.replace(secret, "[redacted]")
                result["installer_diagnostic"] = diagnostic[-2000:]
            check("explicit starter extension installation", installed.returncode == 0)
            activated = dc("exec", "-T", "joomla", "php", "/joomlab/activate.php", template, timeout=30)
            check("fixture template activation", activated.returncode == 0)
            if template != "starter":
                seeded = dc("exec", "-T", "joomla", "php", "/joomlab/showcase-fixture.php",
                            template, capture_output=True, text=True, timeout=60)
                result["showcase_fixture_exit_code"] = seeded.returncode
                if seeded.returncode != 0:
                    diagnostic = re.search(
                        r"^Showcase fixture setup failed: ([a-z-]+) (database|fixture) ([0-9]+)$",
                        seeded.stderr, re.MULTILINE)
                    if diagnostic:
                        result["showcase_fixture_diagnostic"] = {
                            "stage": diagnostic.group(1), "type": diagnostic.group(2),
                            "code": int(diagnostic.group(3))}
                check("synthetic showcase content provisioning", seeded.returncode == 0)
                fixture = json.loads(seeded.stdout)
                result["showcase"] = fixture
            status, body = fetch(base + "/")
            check("starter is active", status == 200 and 'class="jc-site"' in body and 'id="jc-main"' in body)
            if template != "starter":
                check("showcase identity and native featured content", f'data-jc-template="{template}"' in body and fixture["heading"] in body and all(title in body for title in fixture["titles"]))
                check("native menu module", 'mod-menu' in body and "jc-nav" in body)
            css_url, link_count = starter_stylesheet(body, base, template)
            result["stylesheet_link_count"] = link_count
            check("stylesheet referenced", css_url is not None)
            status, css = fetch(css_url)
            check("stylesheet served", status == 200 and "--jc-canvas" in css)
            if with_module:
                staged_module = dc("exec", "-T", "--user", "www-data", "joomla", "cp",
                                   "/fixtures/notice.zip", "/var/www/html/tmp/joomcraft-notice.zip", timeout=30)
                check("stage notice module in writable Joomla tmp", staged_module.returncode == 0)
                module_install = dc("exec", "-T", "--user", "www-data", "joomla", "php", "cli/joomla.php",
                                    "extension:install", "--path=/var/www/html/tmp/joomcraft-notice.zip",
                                    "--no-interaction", capture_output=True, text=True, timeout=120)
                result["module_installer_exit_code"] = module_install.returncode
                if module_install.returncode:
                    diagnostic = module_install.stdout + "\n" + module_install.stderr
                    for secret in (env["JOOMLAB_ADMIN_PASSWORD"], env["JOOMLAB_DB_PASSWORD"]):
                        diagnostic = diagnostic.replace(secret, "[redacted]")
                    result["module_installer_diagnostic"] = diagnostic[-2000:]
                check("notice module installation", module_install.returncode == 0)
                for state, marker in (
                    ("default", "Welcome to JoomCraft."),
                    ("custom", "&lt;em&gt;JoomLab dynamic notice&lt;/em&gt; &amp; check"),
                    ("hide", None),
                    ("default", "Welcome to JoomCraft."),
                ):
                    selected = dc("exec", "-T", "joomla", "php", "/joomlab/module-fixture.php",
                                  state, timeout=30, capture_output=True, text=True)
                    check("notice fixture state " + state, selected.returncode == 0)
                    status, html = fetch(base + "/")
                    visible = 'class="mod-joomcraft-notice"' in html
                    expected = (not visible) if marker is None else (visible and marker in html)
                    if state == "custom":
                        expected = expected and "<em>JoomLab dynamic notice</em>" not in html
                    check("notice rendered state " + state, status == 200 and expected)
                match = re.fullmatch(r"Fixture module state selected: ([1-9][0-9]*)", selected.stdout.strip())
                check("notice fixture instance identified", match is not None)
                if browser_out is not None:
                    from notice_form import audit as notice_form_audit
                    form_checks = notice_form_audit(base, env["JOOMLAB_ADMIN_PASSWORD"], int(match.group(1)))
                    result["checks"].extend(form_checks)
                    if not form_checks or any(row["status"] != "pass" for row in form_checks):
                        raise RuntimeError("Notice administrator form regression")
                else:
                    result["checks"].append({"name": "notice administrator form regression", "status": "skip",
                                             "reason": "requires browser audit dependencies"})
            result["image_provenance"] = {}
            for service in ("joomla", "db"):
                cid = dc("ps", "-q", service, check=True, capture_output=True, text=True, timeout=30).stdout.strip()
                result["image_ids"][service] = subprocess.check_output(
                    ["docker", "inspect", "--format", "{{.Image}}", cid], text=True, timeout=30).strip()
                image_id = result["image_ids"][service]
                inspected = json.loads(subprocess.check_output(
                    ["docker", "image", "inspect", image_id], text=True, timeout=30))[0]
                expected = IMAGES[major] if service == "joomla" else DB_IMAGE
                digest = expected.split("@", 1)[1]
                repo_digests = inspected.get("RepoDigests") or []
                result["image_provenance"][service] = {
                    "platform": inspected["Os"] + "/" + inspected["Architecture"],
                    "repo_digests": repo_digests,
                    "requested_digest": digest,
                }
                if remediated:
                    result["image_provenance"][service]["upstream_base"] = expected
                    result["image_provenance"][service]["candidate_image_id"] = image_id
                    check("locally built candidate identity " + service, image_id == selected_ids[service])
                else:
                    check("pinned image digest " + service,
                          any(x.endswith("@" + digest) for x in repo_digests))
            if browser_out is not None:
                command = [sys.executable, str(ROOT / "packages/joomlint/browser/audit.py"),
                           base + "/", "--out", str(browser_out.resolve())]
                if axe_path is not None:
                    command += ["--axe", str(axe_path.resolve())]
                browser_run = subprocess.run(command, check=False, timeout=480)
                browser_status = {0: "pass", 1: "fail", 2: "incomplete"}.get(browser_run.returncode, "incomplete")
                result["browser_outcome"] = browser_status
                if browser_status == "incomplete":
                    raise RuntimeError("Browser audit incomplete")
                check("browser audit", browser_status == "pass")
                if template != "starter":
                    from showcase_browser import verify
                    route_report = verify(base, fixture, browser_out / "routes")
                    result["showcase_routes"] = route_report
                    check("native navigation and article views", all(row["status"] == "pass" for row in route_report))
            result["outcome"] = "pass"
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
            result["outcome"] = "fail" if any(c["status"] == "fail" for c in result["checks"]) else "incomplete"
            result["error_type"] = type(exc).__name__
        finally:
            if started:
                if result["outcome"] != "pass":
                    try:
                        logs = dc("logs", "--no-color", "--tail", "60", "joomla", capture_output=True, text=True, timeout=20)
                        diagnostic = logs.stdout + "\n" + logs.stderr
                        for secret in (env["JOOMLAB_ADMIN_PASSWORD"], env["JOOMLAB_DB_PASSWORD"]):
                            diagnostic = diagnostic.replace(secret, "[redacted]")
                        result["joomla_diagnostic"] = diagnostic[-6000:]
                    except (OSError, subprocess.SubprocessError):
                        result["diagnostic_unavailable"] = True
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
    parser.add_argument("--browser-out", type=Path)
    parser.add_argument("--axe", type=Path)
    parser.add_argument("--with-module", action="store_true", help="exercise JoomForge notice fixture")
    parser.add_argument("--remediated", action="store_true", help="test locally built remediation candidates; never pull their tags")
    parser.add_argument("--template", choices=("starter", "editorial", "institutional", "documentation"), default="starter")
    args = parser.parse_args()
    if args.browser_out is not None and args.browser_out.exists():
        parser.error("browser output directory must not already exist")
    if args.report.exists():
        parser.error("report path must not already exist")
    result = run(args.joomla, args.browser_out, args.axe, args.with_module, args.remediated, args.template)
    with args.report.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2)
        stream.write("\n")
    print(json.dumps(result, indent=2))
    sys.exit({"pass": 0, "fail": 1, "incomplete": 2}[result["outcome"]])
