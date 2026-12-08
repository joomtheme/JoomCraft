# JoomLint Browser Engine

**Good code deserves good design.**

Development-only Chromium audit of trusted, disposable JoomLab fixture pages. Do not point this at production or private data. HTTP loopback URLs with explicit ports only; ordinary cross-origin requests are intercepted and service workers disabled. This is not a security sandbox (redirects and other browser networking may bypass interception). Use an isolated runner with restricted network access. Screenshots can contain page content: use public synthetic fixtures only.

## Setup

From repository root, in an isolated Python environment:

    python3 -m pip install -r packages/joomlint/browser/requirements.txt
    python3 -m playwright install chromium
    npm install --prefix packages/joomlint/browser --ignore-scripts --no-audit --no-fund

The verified browser update pins Playwright 1.65.3 and axe-core 4.14.1; Python 3.10+ is required for the browser environment (the installer still supports 3.9+). The upstream Python release lists greenlet as its only runtime dependency; the old pyee and typing-extensions pins are removed. The pinned driver revision be480cb5adbb37990e8c7042025ae2dedfdc330a declares Chromium 159.0.8154.6. These are version pins, not a hash lock or a claim that all browser vulnerabilities are fixed. CI 47849621911 and 47849621728 verified actual Chromium 159.0.8154.6; 47849621966 audited all 16 gallery pages. The browser is a pinned test binary, not a claim of the newest stable patch level. Playwright is Apache-2.0; axe-core is MPL-2.0. Dependencies are installed separately, not vendored into JoomCraft. See https://playwright.dev/python/ and https://github.com/dequelabs/axe-core for upstream notices.

## Run

    python3 packages/joomlint/browser/audit.py http://127.0.0.1:8000/ --out /tmp/joomlint-browser --axe packages/joomlint/browser/node_modules/axe-core/axe.min.js

Use the actual port of a trusted disposable fixture and a new output directory. Eight widths: 320, 375, 390, 768, 1024, 1280, 1440 and 1920 CSS pixels; height 900. Each has its own fresh Chromium context, viewport screenshot and JSON findings. Missing axe results are incomplete, never a pass.

| ID | Check |
| --- | --- |
| BR-001 | HTTP navigation success and expected origin |
| BR-002 | Whole-page horizontal overflow (1 CSS px tolerance) |
| BR-003 | Viewport screenshot captured |
| BR-004 | First Tab reaches a rendered element; not a full keyboard/focus review |
| BR-005 | axe-core WCAG A/AA tagged automated rules; incomplete rules listed |
| BR-006 | Uncaught JavaScript and console error events |
| BR-007 | Failed same-origin HTTP requests and intercepted external requests |

Exit 0: implemented automated checks passed. Exit 1: detected failure. Exit 2: incomplete. Manual review always required. No aesthetic score, full WCAG conformance claim, zoom test, complete keyboard traversal, visual regression baseline or AI critique yet. Browser version and per-viewport results are recorded; report excludes raw console messages, URLs and DOM text.

Local development limitation: Chromium launched but this environment blocked loopback HTTP. CI fixture tests and Joomla integration must verify actual navigation and axe results.
