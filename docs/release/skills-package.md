# JoomCraft Skills — development candidate

Build Joomla. Not AI Slop.

This archive contains the seven draft JoomCraft skills and their project-local installer. It is not a Joomla extension ZIP. It does not contain JoomLint, JoomLab, JoomBench or their dependencies.

Extract into a new directory, inspect the source, then run:

    python3 scripts/install.py validate
    python3 scripts/install.py install --agent codex --project /path/to/project --dry-run
    python3 scripts/install.py install --agent codex --project /path/to/project

Use an existing project directory. Other folder targets: claude and cursor. The installer has been exercised against all three project-folder targets; formal native client discovery/invocation remains unverified. A manual Windows Codex trial reported discovery of seven skills but did not capture native traces. See scripts/README.md for status/uninstall and limitations. Use Python 3.9+; do not run in production environments.

See https://github.com/joomtheme/JoomCraft for the development tools and current validation evidence. GNU GPL version 2; see LICENSE. Developer: Joomla! Türkiye — https://joomlatr.org.
