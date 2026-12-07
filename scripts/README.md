# JoomCraft Installer

**One installation. Better Joomla development.**

Python 3.9+; no third-party dependencies, network downloads, agent execution, API keys, global configuration changes or automatic updates. Run from a reviewed local JoomCraft checkout. This is a development installer, not a published release or verified client integration.

## Project-local installation

| Target | Destination |
| --- | --- |
| codex | .agents/skills/ |
| claude | .claude/skills/ |
| cursor | .cursor/skills/ |

The project directory must already exist. The installer copies all seven skill directories and their references, not JoomLint/JoomLab executables or other repository files. Use --skill joomla-core (repeatable) to select a subset. Run separately for each agent if needed; clients may discover overlapping skills, so prefer one target per project.

From the JoomCraft checkout:

    python3 scripts/install.py validate
    python3 scripts/install.py install --agent codex --project /path/to/project --dry-run
    python3 scripts/install.py install --agent codex --project /path/to/project
    python3 scripts/install.py status --agent codex --project /path/to/project
    python3 scripts/install.py uninstall --agent codex --project /path/to/project

Substitute claude or cursor for codex. Review the skill contents before installation. Start a new agent session in the destination project and check whether the client discovers the expected skills. Client invocation and discovery tests remain pending.

## Protection and limitations

The installer preflights every selected skill before changing files, rejects symlinks, detected Windows reparse points (including junctions), special entries, linked ancestors and explicit parent traversal in inspected paths, and refuses existing unmanaged or changed directories. A per-skill receipt records SHA-256 hashes and directory inventory. Identical managed installs are no-ops. Uninstall only removes a directory matching its receipt, and refuses modified or extra entries. There is no force or in-place upgrade; remove an unmodified installation before installing a newer checkout. Back up and manually reconcile customized skills. Receipts detect ordinary edits, not malicious tampering. Use ordinary local directories, not junctions or cloud placeholder paths. Do not run against concurrently modified directories or untrusted local users. Filesystem checks are not a sandbox. I/O failures can leave partial state; inspect the project before retrying. Frontmatter validation only checks this repository's simple scalar subset, not full YAML/Agent Skills compliance.

## Tests

    python3 -m unittest discover -s scripts -p 'test_install.py' -v

Tests use disposable project directories. Windows CI includes real junction cases; POSIX runners skip those platform-specific cases. Windows symbolic-link tests may skip if the runner lacks the required privilege. Consult CI results for the tested revision; real agent discovery and invocation remain unverified.

References:
- https://developers.openai.com/api/reference/cli
- https://code.claude.com/docs/en/skills
- https://cursor.com/docs/context/skills
- https://agentskills.io/specification

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org.
