"""Validate catalog with upstream skills_ref and explicit local Markdown links."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit
from install import SKILLS, validate_source
from skills_ref import validate

ROOT = Path(__file__).resolve().parents[1] / "skills"

def main():
    failed = False
    for name in SKILLS:
        skill = ROOT / name
        validate_source(skill, name)
        errors = validate(skill)
        for doc in sorted(skill.rglob("*.md")):
            for link in re.findall(r"\]\(([^)\s]+)\)", doc.read_text(encoding="utf-8")):
                parts = urlsplit(link)
                if parts.scheme or parts.netloc or not parts.path:
                    continue
                target = (doc.parent / unquote(parts.path)).resolve()
                if not target.is_relative_to(ROOT.resolve()) or not target.is_file():
                    errors.append(f"Missing or outside skill catalog: {doc.relative_to(ROOT)} -> {link}")
        print(f"{name}: {'FAIL' if errors else 'PASS'}")
        for error in errors:
            print("  " + error)
        failed |= bool(errors)
    return int(failed)

if __name__ == "__main__":
    sys.exit(main())
