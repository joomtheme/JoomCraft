"""Prepare local skill validation workspaces and check observer evidence. No AI calls."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import stat
import sys

from install import SKILLS, TARGETS, SOURCE, MARKER, operate, validate_source, managed, safe_tree, target_root, checked_path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "docs/agent-validation/cases.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    info = checked_path(path)
    if info is None or not stat.S_ISREG(info.st_mode):
        raise ValueError("Missing or unsafe JSON file")
    return json.loads(path.read_text(encoding="utf-8"))


def catalog():
    data = read(CATALOG)
    cases = data["cases"]
    expected = {"discovery", "core", "design", "template", "critic", "component", "module", "plugin", "negative"}
    if data["schema_version"] != 1 or len(cases) != len(expected) or {c["id"] for c in cases} != expected:
        raise ValueError("Unexpected validation catalog")
    return cases


def fingerprint(inventory):
    return digest(json.dumps(inventory, sort_keys=True, separators=(",", ":")).encode())


def installed_fingerprint(project, agent):
    target = target_root(project, agent)
    inventory = {}
    for name in SKILLS:
        dest = target / name
        if not managed(dest, name):
            raise ValueError("Installed skill modified or unmanaged: " + name)
        entries = safe_tree(dest)
        entries.pop(MARKER)
        inventory[name] = entries
    return fingerprint(inventory)


def prepare(out, agent):
    out = out.absolute()
    if checked_path(out) is not None or out.resolve().is_relative_to(ROOT):
        raise ValueError("Use a new directory outside JoomCraft")
    cases = catalog()
    inventory = {name: validate_source(SOURCE / name, name) for name in SKILLS}
    skill_hash = fingerprint(inventory)
    out.mkdir(parents=True, exist_ok=False)
    project = out / "project"
    project.mkdir()
    operate("install", project, agent, SKILLS)
    prompts = out / "prompts"
    prompts.mkdir()
    for case in cases:
        (prompts / (case["id"] + ".txt")).write_text(case["prompt"] + "\n", encoding="utf-8")
    (out / "evidence").mkdir()
    plan = {"schema_version": 1, "agent": agent, "skills_sha256": skill_hash,
            "catalog_sha256": digest(CATALOG.read_bytes()), "case_ids": [c["id"] for c in cases]}
    (out / "plan.json").write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")
    report = dict(plan, client_version=None, model=None, platform=None, reviewer=None,
                  session_isolation=None, records=[])
    (out / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return plan


def assess(plan, report, evidence_dir):
    if plan.get("schema_version") != 1 or plan.get("agent") not in TARGETS:
        raise ValueError("Invalid plan")
    if plan.get("catalog_sha256") != digest(CATALOG.read_bytes()):
        raise ValueError("Catalog changed")
    if plan.get("case_ids") != [c["id"] for c in catalog()]:
        raise ValueError("Unexpected case inventory")
    if not re.fullmatch(r"[0-9a-f]{64}", plan.get("skills_sha256", "")):
        raise ValueError("Invalid skill fingerprint")
    if any(report.get(k) != v for k, v in plan.items()):
        raise ValueError("Report does not match prepared plan")
    rows = report["records"]
    seen = {}
    for row in rows:
        case = row["case_id"]
        status = row["status"]
        if case not in plan["case_ids"] or case in seen or status not in ("pass", "fail", "incomplete"):
            raise ValueError("Unexpected or duplicate result")
        if not isinstance(row.get("notes"), str) or not row["notes"].strip():
            raise ValueError("Reviewer notes required")
        if status != "incomplete":
            # Flat evidence names only; never follow paths supplied by a report.
            name = row.get("evidence_file", "")
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", name) or name in (".", ".."):
                raise ValueError("Invalid evidence filename")
            path = evidence_dir / name
            info = checked_path(path)
            if info is None or not stat.S_ISREG(info.st_mode):
                raise ValueError("Missing or unsafe evidence file")
            if not info.st_size or info.st_size > 20 * 1024 * 1024:
                raise ValueError("Empty or oversized evidence file")
            if digest(path.read_bytes()) != row.get("evidence_sha256"):
                raise ValueError("Evidence hash mismatch")
        seen[case] = status
    counts = {s: sum(seen.get(case, "missing") == s for case in plan["case_ids"])
              for s in ("pass", "fail", "incomplete", "missing")}
    metadata = all(isinstance(report.get(k), str) and report[k].strip()
                   for k in ("client_version", "model", "platform", "reviewer", "session_isolation"))
    outcome = "fail" if counts["fail"] else "pass" if metadata and counts["pass"] == len(plan["case_ids"]) else "incomplete"
    return {"agent": plan["agent"], "counts": counts, "outcome": outcome,
            "scope": "observer-recorded skill discovery and read-only task selection",
            "evidence_content_independently_verified": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("--agent", choices=TARGETS, required=True)
    p.add_argument("--out", type=Path, required=True)
    c = sub.add_parser("check")
    c.add_argument("--workspace", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            print(json.dumps(prepare(args.out, args.agent), indent=2))
            return 0
        root = args.workspace
        plan = read(root / "plan.json")
        if installed_fingerprint(root / "project", plan["agent"]) != plan["skills_sha256"]:
            raise ValueError("Installed skill inventory differs from plan")
        result = assess(plan, read(root / "report.json"), root / "evidence")
        print(json.dumps(result, indent=2))
        return {"pass": 0, "fail": 1, "incomplete": 2}[result["outcome"]]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"Agent validation: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
