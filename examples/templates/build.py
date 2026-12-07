"""Build native JoomCraft template ZIPs from explicit inventories."""
import argparse
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = ("starter", "editorial", "institutional", "documentation")

def inventory(template):
    if template not in TEMPLATES:
        raise ValueError("Unknown template")
    return (ROOT / "examples/templates" / ("joomcraft-" + template), tuple(p.replace("starter", template) for p in FILES))

FILES = (
    "templateDetails.xml", "index.php", "joomla.asset.json",
    "media/css/template.css",
    "language/en-GB/tpl_joomcraft_starter.ini",
    "language/en-GB/tpl_joomcraft_starter.sys.ini",
    "language/tr-TR/tpl_joomcraft_starter.ini",
    "language/tr-TR/tpl_joomcraft_starter.sys.ini",
)

def validate(template="starter"):
    SOURCE, FILES = inventory(template)
    identity = 'joomcraft_' + template
    asset = 'template.joomcraft-' + template
    manifest = ET.parse(SOURCE / "templateDetails.xml").getroot()
    if (manifest.tag, manifest.get("type"), manifest.get("client"), manifest.findtext("name")) != ("extension", "template", "site", identity):
        raise ValueError("Unexpected manifest identity")
    declared = {n.text for n in manifest.findall("./files/filename")}
    if declared != {"index.php", "joomla.asset.json", "templateDetails.xml", "LICENSE"}:
        raise ValueError("Unexpected template inventory")
    media = manifest.find("media")
    if media is None or media.get("destination") != "templates/site/" + identity or media.get("folder") != "media" or [n.text for n in media.findall("folder")] != ["css"]:
        raise ValueError("Unexpected media declaration")
    languages = manifest.find("languages")
    if languages is None or languages.get("folder") != "language":
        raise ValueError("Missing language declaration")
    if {"language/" + n.text for n in languages.findall("language")} != {p for p in FILES if p.startswith("language/")}:
        raise ValueError("Language inventory mismatch")
    php = (SOURCE / "index.php").read_text(encoding="utf-8")
    positions = set(re.findall(r'<jdoc:include type="modules" name="([^"]+)"', php))
    if positions != {n.text for n in manifest.findall("./positions/position")}:
        raise ValueError("Module position mismatch")
    assets = json.loads((SOURCE / "joomla.asset.json").read_text(encoding="utf-8"))["assets"]
    if len(assets) != 1 or (assets[0]["name"], assets[0]["type"], assets[0]["uri"]) != (asset, "style", "media/templates/site/" + identity + "/css/template.css"):
        raise ValueError("Unexpected asset registration")
    if f"useStyle('{asset}')" not in php:
        raise ValueError("Missing stylesheet activation")
    keys = set(re.findall(r"Text::_\('(TPL_[A-Z0-9_]+)'\)", php))
    keys.add(manifest.findtext("description"))
    for lang in ("en-GB", "tr-TR"):
        text = (SOURCE / f"language/{lang}/tpl_{identity}.ini").read_text(encoding="utf-8")
        if not keys <= set(re.findall(r"^([A-Z0-9_]+)=", text, re.M)):
            raise ValueError(f"Missing language keys: {lang}")
    for name in FILES:
        path = SOURCE / name
        if not path.is_file() or not path.resolve().is_relative_to(SOURCE.resolve()):
            raise ValueError(f"Missing or unsafe source: {name}")
    if not (ROOT / "LICENSE").is_file():
        raise ValueError("Repository LICENSE required")

def build(output, template="starter"):
    SOURCE, FILES = inventory(template)
    validate(template)
    output = output.resolve()
    if output.suffix.lower() != ".zip":
        raise ValueError("Output must have a .zip extension")
    if output.is_relative_to(SOURCE.resolve()):
        raise ValueError("Output must be outside source fixture")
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
    print(f"Built and archive-checked {output}; Joomla runtime not tested")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--template", choices=TEMPLATES, default="starter")
    args = parser.parse_args()
    build(args.output, args.template)
