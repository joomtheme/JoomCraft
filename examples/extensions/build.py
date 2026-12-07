"""Build the JoomForge notice module from its explicit source inventory."""
import argparse
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "examples/extensions/mod_joomcraft_notice"
ELEMENT = "mod_joomcraft_notice"
FILES = (
    ELEMENT + ".xml", "services/provider.php", "src/Dispatcher/Dispatcher.php", "src/Rule/NoticetextRule.php", "tmpl/default.php",
    "language/en-GB/" + ELEMENT + ".ini", "language/en-GB/" + ELEMENT + ".sys.ini",
    "language/tr-TR/" + ELEMENT + ".ini", "language/tr-TR/" + ELEMENT + ".sys.ini",
)


def validate():
    for name in FILES:
        path = SOURCE / name
        if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(SOURCE.resolve()):
            raise ValueError("Missing or unsafe fixture source: " + name)
    manifest = ET.parse(SOURCE / (ELEMENT + ".xml")).getroot()
    if (manifest.tag, manifest.get("type"), manifest.get("client"), manifest.get("method")) != ("extension", "module", "site", "upgrade"):
        raise ValueError("Unexpected module identity")
    if manifest.findtext("namespace") != "JoomCraft\\Module\\Notice" or manifest.find("namespace").get("path") != "src":
        raise ValueError("Unexpected namespace")
    folders = manifest.findall("./files/folder")
    if {f.text for f in folders} != {"services", "src", "tmpl", "language"}:
        raise ValueError("Unexpected folder inventory")
    if [(f.text, f.get("module")) for f in folders if f.get("module")] != [("services", ELEMENT)]:
        raise ValueError("Unexpected module entry point")
    if [f.text for f in manifest.findall("./files/filename")] != ["LICENSE"]:
        raise ValueError("Unexpected declared files")
    keys = {manifest.findtext("name"), manifest.findtext("description")}
    keys.update(f.get("label") for f in manifest.findall(".//field"))
    keys.update(f.get("message") for f in manifest.findall(".//field") if f.get("message"))
    dispatcher = (SOURCE / "src/Dispatcher/Dispatcher.php").read_text(encoding="utf-8")
    keys.update(re.findall(r"Text::_\('(MOD_[A-Z0-9_]+)'\)", dispatcher))
    for lang in ("en-GB", "tr-TR"):
        for suffix in (".ini", ".sys.ini"):
            text = (SOURCE / f"language/{lang}/{ELEMENT}{suffix}").read_text(encoding="utf-8")
            required = keys if suffix == ".ini" else {manifest.findtext("name"), manifest.findtext("description")}
            if not required <= set(re.findall(r"^([A-Z0-9_]+)=", text, re.M)):
                raise ValueError("Missing translation keys: " + lang + suffix)
    if not (ROOT / "LICENSE").is_file():
        raise ValueError("Repository LICENSE required")


def build(output, lint_php=False):
    validate()
    if lint_php:
        for name in FILES:
            if name.endswith(".php"):
                subprocess.run(["php", "-n", "-l", str(SOURCE / name)], check=True, timeout=10)
    output = output.resolve()
    if output.suffix.lower() != ".zip" or output.is_relative_to(SOURCE.resolve()):
        raise ValueError("Expected .zip output outside the fixture source")
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for name in sorted((*FILES, "LICENSE")):
            path = ROOT / name if name == "LICENSE" else SOURCE / name
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 6, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None or set(archive.namelist()) != set((*FILES, "LICENSE")):
            raise ValueError("Archive verification failed")
    print(f"Built and archive-checked {output}; Joomla runtime not tested by builder")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--lint-php", action="store_true")
    args = parser.parse_args()
    build(args.output, args.lint_php)
