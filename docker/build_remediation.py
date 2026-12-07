"""Build and compare disposable Linux/amd64 remediation candidates, never publish."""
import collections
import json
import os
from pathlib import Path
import subprocess
import sys

from smoke import IMAGES, DB_IMAGE, PATCHED_IMAGES, PATCHED_DB

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {"joomla5": (IMAGES["5"], PATCHED_IMAGES["5"], "joomla"),
           "joomla6": (IMAGES["6"], PATCHED_IMAGES["6"], "joomla"),
           "mariadb": (DB_IMAGE, PATCHED_DB, "mariadb")}

def call(*args):
    subprocess.run(args, check=True)

def inspect(image):
    return json.loads(subprocess.check_output(["docker", "image", "inspect", image], text=True))[0]

def counts(path):
    data = json.loads(path.read_text())
    if not isinstance(data.get("Results"), list):
        raise ValueError(f"Missing scan results: {path.name}")
    findings = [v for result in data["Results"] for v in (result.get("Vulnerabilities") or [])]
    severity = collections.Counter(v["Severity"] for v in findings)
    fixable = collections.Counter(v["Severity"] for v in findings if v.get("FixedVersion"))
    return {"severity": dict(severity), "with_reported_fix": dict(fixable),
            "high_or_critical": severity["HIGH"] + severity["CRITICAL"],
            "high_or_critical_with_reported_fix": fixable["HIGH"] + fixable["CRITICAL"]}

def main():
    scanner, context, out = map(Path, sys.argv[1:])
    out.mkdir(parents=True, exist_ok=True)
    # Use the same downloaded database for baseline and patched scans.
    call(str(scanner), "image", "--download-db-only")
    summary = {"status": "incomplete", "targets": {}}
    try:
        for name, (base, candidate, kind) in TARGETS.items():
            call("docker", "pull", "--platform", "linux/amd64", base)
            original = inspect(base)
            digest = base.split("@", 1)[1]
            if not any(x.endswith("@" + digest) for x in original.get("RepoDigests", [])):
                raise RuntimeError("Pinned upstream digest not found")
            call("docker", "build", "--no-cache", "--platform", "linux/amd64",
                 "--build-arg", "BASE_IMAGE=" + base,
                 "-f", str(ROOT / "docker/remediation" / ("Dockerfile." + kind)),
                 "-t", candidate, str(context))
            modified = inspect(candidate)
            entry = {"base": base, "base_image_id": original["Id"],
                     "candidate": candidate, "candidate_image_id": modified["Id"]}
            summary["targets"][name] = entry
            for label, image in (("before", base), ("after", candidate)):
                report = out / f"{name}-{label}.json"
                call(str(scanner), "image", "--image-src", "docker", "--platform", "linux/amd64",
                     "--skip-db-update", "--scanners", "vuln", "--format", "json",
                     "--list-all-pkgs", "--timeout", "10m", "--output", str(report), image)
                entry[label] = counts(report)
            entry["remaining_review_required"] = entry["after"]["high_or_critical"] > 0
        summary["status"] = "review-required" if any(
            x["remaining_review_required"] for x in summary["targets"].values()) else "no-high-critical-matches-in-image-scan"
    finally:
        (out / "comparison.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps(summary, indent=2))

if __name__ == "__main__":
    main()
