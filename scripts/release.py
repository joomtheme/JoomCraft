"""Build review-only JoomCraft release candidates from a clean Git checkout."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import zipfile
import zlib

from install import SKILLS, validate_source, checked_path

ROOT = Path(__file__).resolve().parents[1]
STAMP = (2026, 12, 6, 0, 0, 0)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, timeout=30)


def sha256(path):
    with path.open("rb") as stream:
        digest = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
        return digest.hexdigest()


def clean_revision():
    if git("status", "--porcelain", "--untracked-files=no").strip():
        raise ValueError("Tracked checkout must be clean")
    return git("rev-parse", "HEAD").decode("ascii").strip()


def tracked_inventory():
    raw = git("ls-files", "-z", "--", "skills/", "LICENSE", "scripts/install.py",
              "scripts/README.md", "docs/release/skills-package.md")
    paths = [p.decode("utf-8") for p in raw.split(b"\0") if p]
    fixed = {"LICENSE": "LICENSE", "scripts/install.py": "scripts/install.py",
             "scripts/README.md": "scripts/README.md", "docs/release/skills-package.md": "README.md"}
    entries = {}
    for rel in paths:
        if rel in fixed:
            dest = fixed[rel]
        else:
            parts = rel.split("/")
            if len(parts) < 3 or parts[0] != "skills" or parts[1] not in SKILLS:
                raise ValueError("Unexpected tracked skill path: " + rel)
            if any(p in ("", ".", "..") or p.startswith(".") for p in parts):
                raise ValueError("Unsafe or hidden skill path: " + rel)
            if Path(rel).suffix.lower() not in (".md", ".json"):
                raise ValueError("Unexpected skill file type: " + rel)
            dest = rel
        source = ROOT / rel
        info = checked_path(source)
        if info is None or not stat.S_ISREG(info.st_mode) or not source.resolve().is_relative_to(ROOT):
            raise ValueError("Unsafe or missing tracked source: " + rel)
        if dest in entries:
            raise ValueError("Duplicate archive path: " + dest)
        entries[dest] = source
    if not set(fixed.values()) <= set(entries):
        raise ValueError("Missing package documentation, installer or license")
    for skill in SKILLS:
        actual = validate_source(ROOT / "skills" / skill, skill)
        # Reject untracked files inside skill directories rather than silently distributing them.
        expected = {"skills/" + skill + "/" + p for p, h in actual.items() if h is not None}
        if expected != {p for p in entries if p.startswith("skills/" + skill + "/")}:
            raise ValueError("Skill inventory differs from tracked files: " + skill)
    return entries


def build_skills(output, entries):
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, source in sorted(entries.items()):
            info = zipfile.ZipInfo(name, date_time=STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, source.read_bytes())
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None or len(archive.namelist()) != len(entries) or set(archive.namelist()) != set(entries):
            raise ValueError("Skills archive verification failed")


def build(version, output):
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+-alpha\.[1-9][0-9]*", version):
        raise ValueError("Expected candidate version such as 0.1.0-alpha.1")
    output = output.absolute()
    if checked_path(output) is not None:
        raise ValueError("Output must be a new directory")
    if output.resolve().is_relative_to(ROOT):
        raise ValueError("Use an output directory outside the checkout")
    revision = clean_revision()
    entries = tracked_inventory()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.mkdir(exist_ok=False)
    try:
        skills_zip = output / f"joomcraft-skills-{version}.zip"
        template_zip = output / f"joomcraft-starter-{version}.zip"
        module_zip = output / f"joomcraft-notice-{version}.zip"
        build_skills(skills_zip, entries)
        for script, archive in (("examples/templates/build.py", template_zip),
                                ("examples/extensions/build.py", module_zip)):
            subprocess.run([sys.executable, str(ROOT / script), "--output", str(archive)],
                           cwd=ROOT, check=True, timeout=60)
        if clean_revision() != revision:
            raise ValueError("Checkout changed during build")
        packages = [{"name": p.name, "sha256": sha256(p), "bytes": p.stat().st_size}
                    for p in (skills_zip, template_zip, module_zip)]
        provenance = output / "provenance.json"
        provenance.write_text(json.dumps({
            "schema_version": 1, "candidate_version": version, "source_commit": revision,
            "python": sys.version.split()[0], "zlib": zlib.ZLIB_RUNTIME_VERSION,
            "status": "development-candidate", "release_approved": False,
            "packages": packages,
        }, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        lines = [f"{sha256(p)}  {p.name}\n" for p in sorted((skills_zip, template_zip, module_zip, provenance))]
        (output / "SHA256SUMS").write_text("".join(lines), encoding="ascii")
    except (OSError, ValueError, subprocess.SubprocessError, zipfile.BadZipFile):
        # Only the directory created exclusively by this invocation; concurrent edits unsupported.
        shutil.rmtree(output)
        raise
    print(f"Built development candidate {version} from {revision}; publication not approved")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    try:
        build(args.version, args.out)
    except (OSError, ValueError, subprocess.SubprocessError, zipfile.BadZipFile) as exc:
        print(f"JoomCraft candidate build: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
