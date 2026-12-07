"""Project-local JoomCraft skill installer. No downloads or agent execution."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import stat
import sys

SOURCE = Path(__file__).resolve().parents[1] / "skills"
SKILLS = ("joomla-core", "joomla-design", "joomla-template", "joomla-critic",
          "joomla-component", "joomla-module", "joomla-plugin")
TARGETS = {"codex": ".agents/skills", "claude": ".claude/skills", "cursor": ".cursor/skills"}
MARKER = ".joomcraft-install.json"


def checked_stat(path):
    """Inspect a single entry without following symlinks or Windows junctions."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    # Python 3.9+ exposes Windows file attributes on stat_result.
    # Refuse all detected reparse points, not just symlinks.
    if (stat.S_ISLNK(info.st_mode)
            or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
            or not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode))):
        raise ValueError(f"Unsafe filesystem entry: {path}")
    return info


def checked_path(path):
    """Check ancestors before inspecting the final entry; no concurrent edits supported."""
    path = Path(path)
    if ".." in path.parts:
        raise ValueError(f"Parent traversal is not supported: {path}")
    path = path.absolute()
    for parent in reversed(path.parents):
        info = checked_stat(parent)
        if info is not None and not stat.S_ISDIR(info.st_mode):
            raise ValueError(f"Expected directory: {parent}")
    return checked_stat(path)


def safe_tree(root):
    info = checked_path(root)
    if info is None or not stat.S_ISDIR(info.st_mode):
        raise ValueError(f"Expected real directory: {root}")
    files = {}
    pending = [root]
    while pending:
        directory = pending.pop()
        for p in sorted(directory.iterdir()):
            info = checked_stat(p)
            if info is None:
                raise ValueError(f"Entry disappeared: {p}")
            rel = p.relative_to(root).as_posix()
            if stat.S_ISDIR(info.st_mode):
                files[rel] = None
                pending.append(p)
            else:
                files[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return files


def validate_source(source, name):
    files = safe_tree(source)
    if MARKER in files or "SKILL.md" not in files:
        raise ValueError(f"Invalid source inventory: {name}")
    md = (source / "SKILL.md").read_text(encoding="utf-8")
    parts = md.split("\n---\n", 1)
    if not md.startswith("---\n") or len(parts) != 2:
        raise ValueError(f"Missing frontmatter: {name}")
    # Validate the simple scalar subset used by this repository, not arbitrary YAML.
    for field in ("name", "description"):
        values = re.findall(r"^" + field + r":\s*([^\n]+)$", parts[0], re.M)
        if len(values) != 1 or not values[0].strip():
            raise ValueError(f"Missing or duplicate {field}: {name}")
        value = values[0].strip().strip('"').strip("'")
        if field == "name" and value != name:
            raise ValueError(f"Skill name mismatch: {name}")
        if field == "description" and not 1 <= len(value) <= 1024:
            raise ValueError(f"Invalid description length: {name}")
    return files


def target_root(project, agent):
    info = checked_path(project)
    if info is None or not stat.S_ISDIR(info.st_mode):
        raise ValueError("Project must be an existing real directory")
    target = project.absolute()
    for part in TARGETS[agent].split("/"):
        target = target / part
        info = checked_stat(target)
        if info is not None and not stat.S_ISDIR(info.st_mode):
            raise ValueError(f"Unsafe target path: {target}")
    return target


def managed(root, name):
    files = safe_tree(root)
    if MARKER not in files:
        return False
    try:
        receipt = json.loads((root / MARKER).read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return False
    files.pop(MARKER)
    return receipt == {"schema_version": 1, "owner": "JoomCraft", "skill": name, "files": files}


def operate(command, project, agent, names, dry_run=False, source=SOURCE):
    target = target_root(project, agent)
    actions = []
    for name in names:
        if name not in SKILLS:
            raise ValueError("Unknown skill: " + name)
        dest = target / name
        exists = checked_stat(dest) is not None
        if command == "install":
            inventory = validate_source(source / name, name)
            if exists:
                if managed(dest, name) and {k: v for k, v in safe_tree(dest).items() if k != MARKER} == inventory:
                    actions.append(("unchanged", name, inventory))
                    continue
                raise ValueError(f"Conflict: {dest}; no overwrite performed")
            actions.append(("install", name, inventory))
        elif command == "uninstall":
            if not exists:
                actions.append(("absent", name, None))
            elif not managed(dest, name):
                raise ValueError(f"Unmanaged or modified skill: {dest}; no removal performed")
            else:
                actions.append(("remove", name, None))
        else:
            actions.append(("managed" if exists and managed(dest, name) else "unmanaged" if exists else "absent", name, None))
    if dry_run or command == "status":
        return [(action, name) for action, name, _ in actions]
    if command == "install":
        target.mkdir(parents=True, exist_ok=True)
        created = []
        try:
            for action, name, inventory in actions:
                if action != "install":
                    continue
                dest = target / name
                dest.mkdir(exist_ok=False)
                created.append(dest)
                for rel, checksum in inventory.items():
                    dst = dest / rel
                    if checksum is None:
                        dst.mkdir(parents=True, exist_ok=True)
                        continue
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    with dst.open("xb") as stream:
                        stream.write((source / name / rel).read_bytes())
                if safe_tree(dest) != inventory:
                    raise ValueError("Source changed during install")
                with (dest / MARKER).open("x", encoding="utf-8") as stream:
                    json.dump({"schema_version": 1, "owner": "JoomCraft", "skill": name, "files": inventory}, stream, indent=2)
                    stream.write("\n")
        except (OSError, ValueError):
            for dest in reversed(created):
                shutil.rmtree(dest)
            raise
    elif command == "uninstall":
        for action, name, _ in actions:
            if action == "remove":
                dest = target / name
                if not managed(dest, name):
                    raise ValueError(f"Skill changed before removal: {dest}")
                shutil.rmtree(dest)
    return [(action, name) for action, name, _ in actions]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("install", "status", "uninstall", "validate"))
    parser.add_argument("--agent", choices=TARGETS)
    parser.add_argument("--project", type=Path)
    parser.add_argument("--skill", choices=SKILLS, action="append")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    names = tuple(dict.fromkeys(args.skill or SKILLS))
    try:
        if args.command == "validate":
            for name in names:
                print(f"validated {name}: {len(validate_source(SOURCE / name, name))} entries")
        else:
            if args.agent is None or args.project is None:
                parser.error("--agent and --project are required")
            for action, name in operate(args.command, args.project, args.agent, names, args.dry_run):
                print(f"{'dry-run: ' if args.dry_run else ''}{action}: {name}")
    except (ValueError, OSError) as exc:
        print(f"JoomCraft Installer: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
