# JoomLab

**Build. Install. Test. Repeat.**

Disposable integration lab for JoomCraft, developed by Joomla! Türkiye. Development-only; no production credentials or deployments.

## Targets

| CMS image | PHP | Database |
| --- | --- | --- |
| joomla:5.4.12-php8.3-apache | 8.3 | mariadb:11.4 |
| joomla:6.2.2-php8.4-apache | 8.4 | mariadb:11.4 |

Joomla tags were listed in the official image documentation on 2026-12-06. Database and image tags can change; successful runs record image IDs. Full immutable digest pinning remains pending. Both target tags passed the starter homepage smoke and browser audits in [CI run 47650577885](https://github.com/joomtheme/JoomCraft/actions/runs/47650577885); this is fixture-specific evidence, not general compatibility certification.

## Run

Requires Docker Engine, Compose v2, Python 3.9+, network access to pull images and sufficient disk space. From repository root:

    python3 docker/smoke.py --joomla 5 --report /tmp/joomlab5.json
    python3 docker/smoke.py --joomla 6 --report /tmp/joomlab6.json

Use new report filenames. Each run generates random fixture credentials and a unique Compose project, builds the starter ZIP, starts a fresh DB/CMS, uses the official image's CMS auto-install option and an explicit Joomla CLI extension install, selects the starter style in the fixture database, verifies frontend HTML and stylesheet HTTP response, then removes only its own containers and volumes. Joomla is bound to an ephemeral loopback port; DB is not published. Do not run on a shared or production Docker host. If cleanup fails, inspect the unique project and clean up manually.

The fixture-only PHP helper changes template style rows directly; it is guarded by CLI and fixture configuration checks and is not a production integration API. This smoke test does not validate ACL, multilingual routing, lifecycle, security, responsive layout or WCAG compliance. Optional browser checks now run before teardown; see below.

Source: https://hub.docker.com/_/joomla

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org.

## Browser audit (development)

Install the dependencies described in [Browser Engine](../packages/joomlint/browser/README.md), then use a new report file and output directory:

    python3 docker/smoke.py --joomla 5 --report /tmp/lab5.json --browser-out /tmp/lab5-browser --axe packages/joomlint/browser/node_modules/axe-core/axe.min.js

CI runs known good/bad browser fixtures before the Joomla matrix audit. The first static CI passed; both original integration jobs timed out at the combined installation/readiness gate (run 47648893863). CMS bootstrap and extension installation are now separate checks with sanitized fixture diagnostics. A subsequent run failed at the extension installation stage; staging the ZIP in writable Joomla tmp resolved that gate. Explicit media asset paths resolved the remaining stylesheet check. Both target jobs passed in run 47650577885 with eight viewports each.

## JoomForge notice module fixture

Append `--with-module` to either smoke command to build and install the notice module, configure its single test instance in the starter template header, check default and changed text, verify HTML escaping, unpublish it and verify absence, then republish the default notice before browser checks. CI runs this option on both target images. The database helper is fixture-only and guarded; it is not a supported production configuration method. The module-enabled smoke and browser checks passed on both target images in [CI run 47652283574](https://github.com/joomtheme/JoomCraft/actions/runs/47652283574).

### Notice administrator form regression (QA-001)

With both `--with-module` and `--browser-out`, JoomLab additionally logs into the disposable administrator using its generated credential, edits the installed notice instance, submits the native form with its CSRF token, reopens it and checks independent guest rendering. Tests literal comparison characters and HTML-looking text, rejects excessive length and a control character through the server, and restores the empty/default state. No administrator screenshots, credentials or full response bodies are saved by this probe. Without browser dependencies the form check is explicitly skipped. Both CI integration jobs require it. Results are pending for the first implementation revision; this is not comprehensive ACL, CSRF or XSS testing.
