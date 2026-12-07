"""JoomLint: read-only static checks for standalone Joomla site template packages."""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import xml.etree.ElementTree as ET

VERSION = "0.1.0-dev"
LIMIT = 2 * 1024 * 1024
MAX_ENTRIES = 2000


def checked_entry(path):
    """Reject links, detected Windows reparse points and special entries."""
    info = path.lstat()
    if (stat.S_ISLNK(info.st_mode)
            or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
            or not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode))):
        raise ValueError("linked or special filesystem entry")
    return info


def read_text(path):
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("text file exceeds size limit")
    return data.decode("utf-8-sig")


def scan(root):
    checks = []

    def add(code, status, detail, required=True, severity="major"):
        checks.append(dict(id=code, status=status, severity=severity,
                           required=required, detail=detail))

    def report():
        counts = {s: sum(c["status"] == s for c in checks)
                  for s in ("pass", "fail", "skip", "error", "not-applicable")}
        outcome = ("fail" if any(c["required"] and c["status"] == "fail" for c in checks)
                   else "incomplete" if any(c["required"] and c["status"] in ("skip", "error") for c in checks)
                   else "pass")
        return dict(schema_version=1, tool_version=VERSION, scope="static-site-template",
                    outcome=outcome, runtime_verified=False, counts=counts, checks=checks)

    root = Path(root).absolute()
    try:
        if ".." in root.parts:
            raise ValueError("parent traversal not supported")
        for directory in (*reversed(root.parents), root):
            if not stat.S_ISDIR(checked_entry(directory).st_mode):
                raise ValueError("expected a real package directory")
        files, dirs = set(), set()
        for current, children, names in os.walk(root, followlinks=False, onerror=lambda e: (_ for _ in ()).throw(e)):
            for name in children + names:
                p = Path(current) / name
                rel = p.relative_to(root).as_posix()
                info = checked_entry(p)
                (dirs if stat.S_ISDIR(info.st_mode) else files).add(rel)
                if len(files) + len(dirs) > MAX_ENTRIES:
                    raise ValueError("package exceeds entry limit")
        add("JL-001", "pass", "Package inventory is within limits; no detected links, reparse points or special files")
    except (OSError, ValueError):
        add("JL-001", "error", "Cannot safely inventory package directory")
        return report()

    manifest = None
    try:
        text = read_text(root / "templateDetails.xml")
        if re.search(r"<!\s*(?:DOCTYPE|ENTITY)\b", text, re.I):
            raise ValueError("DTD/entity declarations are not supported")
        manifest = ET.fromstring(text)
        if manifest.tag != "extension" or manifest.get("type") != "template" or manifest.get("client") != "site":
            raise ValueError("expected standalone site template manifest")
        if manifest.find("parent") is not None:
            raise ValueError("child templates are outside scan scope")
        if not re.fullmatch(r"[a-z][a-z0-9_-]*", manifest.findtext("name", "")) or not manifest.findtext("version", "").strip():
            raise ValueError("missing or invalid name/version")
        add("JL-002", "pass", "Manifest parsed; site template identity present")
    except (OSError, UnicodeError, ET.ParseError, ValueError):
        manifest = None
        add("JL-002", "fail", "Missing, malformed or unsupported site template manifest", severity="blocking")

    def path_ok(value, inventory):
        if not value or "\\" in value or ":" in value or any(part in ("", ".", "..") for part in value.split("/")):
            return False
        p = PurePosixPath(value)
        return not p.is_absolute() and value in inventory

    if manifest is None:
        add("JL-003", "skip", "Manifest unavailable")
    else:
        missing = 0
        for section in manifest.findall("files") + manifest.findall("media") + manifest.findall("languages"):
            prefix = section.get("folder", "")
            if prefix and not path_ok(prefix, dirs):
                missing += 1
                continue
            for entry in section:
                if entry.tag in ("filename", "folder", "language"):
                    name = (entry.text or "").strip()
                    path = prefix + "/" + name if prefix else name
                    if not path_ok(path, dirs if entry.tag == "folder" else files):
                        missing += 1
        if "index.php" not in files or not any(
            (entry.text or "").strip() == "index.php" and not section.get("folder")
            for section in manifest.findall("files") for entry in section.findall("filename")
        ):
            missing += 1
        add("JL-003", "fail" if missing else "pass", f"{missing} missing or unsafe declared paths (including required index.php)", severity="blocking")

    if "joomla.asset.json" not in files:
        add("JL-004", "not-applicable", "No root asset registry; other registration methods not assessed", required=False)
    else:
        try:
            registry = json.loads(read_text(root / "joomla.asset.json"))
            assets = registry["assets"]
            if not isinstance(assets, list):
                raise ValueError("assets must be a list")
            seen = set()
            for asset in assets:
                name, kind = asset["name"], asset["type"]
                if not isinstance(name, str) or not name.strip() or kind not in ("style", "script", "preset") or (kind, name) in seen:
                    raise ValueError("invalid or duplicate asset")
                seen.add((kind, name))
            add("JL-004", "pass", "Asset registry JSON and basic name/type uniqueness valid; URLs not checked")
        except (OSError, UnicodeError, ValueError, KeyError, TypeError, RecursionError):
            add("JL-004", "fail", "Malformed asset registry or invalid/duplicate asset entries")

    php_files = sorted(p for p in files if p.lower().endswith(".php"))
    php = shutil.which("php")
    if not php_files:
        add("JL-005", "skip", "No PHP files found")
    elif php is None:
        add("JL-005", "skip", "PHP CLI unavailable")
    else:
        failed = errors = 0
        for name in php_files:
            try:
                path = root / name
                if path.stat().st_size > LIMIT:
                    errors += 1
                    continue
                result = subprocess.run([php, "-n", "-l", str(path)], stdout=subprocess.DEVNULL,
                                        stderr=subprocess.DEVNULL, timeout=5, check=False,
                                        cwd=root, env={"PATH": os.defpath})
                if result.returncode == 255:
                    failed += 1
                elif result.returncode != 0:
                    errors += 1
            except (OSError, subprocess.TimeoutExpired):
                errors += 1
        add("JL-005", "fail" if failed else "error" if errors else "pass",
            f"PHP syntax: {len(php_files)-failed-errors}/{len(php_files)} passed; {failed} failed; {errors} errors", severity="blocking")

    for code, detail in (("JL-101", "Joomla installation and lifecycle"), ("JL-102", "API compatibility and security review"), ("JL-103", "Browser, accessibility and visual review")):
        add(code, "skip", detail + " not implemented in this static scanner", required=False)
    return report()


def main(argv=None):
    parser = argparse.ArgumentParser(prog="joomlint")
    parser.add_argument("--version", action="version", version=VERSION)
    sub = parser.add_subparsers(dest="command", required=True)
    cmd = sub.add_parser("scan", help="scan an unpacked standalone site template")
    cmd.add_argument("path", type=Path)
    cmd.add_argument("--format", choices=("text", "json"), default="text")
    args = parser.parse_args(argv)
    report = scan(args.path)
    if args.format == "json":
        print(json.dumps(report, indent=2))
    else:
        print(f"JoomLint {VERSION} | static-site-template")
        for check in report["checks"]:
            print(f'{check["status"].upper():14} {check["id"]} {check["detail"]}')
        print(f'Static outcome: {report["outcome"]}; Joomla runtime not verified')
    return {"pass": 0, "fail": 1, "incomplete": 2}[report["outcome"]]


if __name__ == "__main__":
    sys.exit(main())
