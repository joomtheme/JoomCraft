# JoomForge — extension engineering fixtures

**Forge extensions. Not shortcuts.**

Three draft skills: [component](../../skills/joomla-component/), [module](../../skills/joomla-module/) and [plugin](../../skills/joomla-plugin/).

The first fixture, mod_joomcraft_notice, is an original standalone site module with a native dispatcher, a plain-text message parameter, override-ready layout, and English/Turkish language files. It has no data writes, external services or custom JavaScript. The layout escapes raw configured text.

Build from repository root (Python 3.9+; optional trusted PHP CLI):

    python3 examples/extensions/build.py --output /tmp/joomcraft-notice.zip --lint-php

Use a new output filename. The builder validates the fixture's declared inventory, namespace and language keys, includes the repository LICENSE, optionally runs PHP syntax checks, and verifies the resulting ZIP. It is not a general module scanner.

Install only in a disposable Joomla instance, publish the module in a valid position, select menu assignments and configure the message. With no message the module uses a translated default. JoomLab can exercise the module on its starter template using the dedicated fixture option. The fixture helper modifies only the fresh test database; it is not an extension API or production deployment procedure.

Intended targets: Joomla 5.4.12 and 6.2.2, matching JoomLab. The module fixture passed the static and runtime checks on both image targets in [CI run 47652283574](https://github.com/joomtheme/JoomCraft/actions/runs/47652283574). This does not establish general extension compatibility. Component and plugin implementations, full ACL, two-instance, multilingual runtime, update/uninstall and broader security tests remain pending.

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org.
