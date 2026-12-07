"""Query OSV for declared exact development package versions; not a security certificate."""
import datetime
import json
from pathlib import Path
import re
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
BROWSER = ROOT / "packages/joomlint/browser"
OUT = ROOT / "dependency-reports"

def main():
    OUT.mkdir(exist_ok=True)
    report = {"scope": "declared-development-packages", "status": "incomplete",
              "queried_at": datetime.datetime.now(datetime.timezone.utc).isoformat(), "packages": []}
    try:
        packages = []
        for line in (BROWSER / "requirements.txt").read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            name, version = line.split("==")
            packages.append(("PyPI", name, version))
        packages += [("npm", name, version) for name, version in
                     json.loads((BROWSER / "package.json").read_text())["devDependencies"].items()]
        packages += [("PyPI", "strictyaml", "1.7.3"), ("PyPI", "python-dateutil", "2.9.0.post0"),
                     ("PyPI", "six", "1.17.0")]
        for ecosystem, name, version in packages:
            if not re.fullmatch(r"[0-9][a-zA-Z0-9.]*", version):
                raise ValueError("Exact package versions required")
            request = urllib.request.Request("https://api.osv.dev/v1/query", method="POST",
                data=json.dumps({"package": {"name": name, "ecosystem": ecosystem}, "version": version}).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(request, timeout=45) as response:
                result = json.load(response)
            if result.get("next_page_token"):
                raise ValueError("Paginated advisory result requires review")
            report["packages"].append({"ecosystem": ecosystem, "name": name, "version": version,
                "advisories": [v["id"] for v in result.get("vulns", [])]})
        report["status"] = "review-required" if any(p["advisories"] for p in report["packages"]) else "no-matches-in-queried-data"
    except Exception as exc:
        report["error_type"] = type(exc).__name__
        raise
    finally:
        (OUT / "package-advisories.json").write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
