# JoomLint — The JoomCraft Quality Engine

Don't assume quality. Verify it.

Status: 0.1.0-dev. Read-only static scanner for unpacked standalone Joomla site template packages. Not a production readiness, security or Joomla compatibility certificate.

## Usage

Python 3.9+ and a trusted PHP CLI on PATH. No Python third-party dependencies.

From repository root:

    python3 packages/joomlint/joomlint.py scan /path/to/unpacked-template
    python3 packages/joomlint/joomlint.py scan /path/to/unpacked-template --format json

Use an extracted package, not a repository root. For the starter example, build the package and extract it into a disposable directory first so that the LICENSE file is included. Use ordinary local paths, not junctions or cloud placeholders. Do not scan a directory being concurrently modified. These checks are not a filesystem sandbox. Use a restricted isolated environment for untrusted inputs.

## Implemented checks

| ID | Scope |
| --- | --- |
| JL-001 | Bounded directory inventory; reject symlinks, detected Windows reparse points, linked ancestors and special files |
| JL-002 | XML parse and basic standalone site template identity; reject DTD/entities |
| JL-003 | Declared file/folder/language source paths and index.php |
| JL-004 | Optional root asset JSON and basic name/type uniqueness |
| JL-005 | PHP syntax via php -n -l, not application execution |

JL-101 (installation), JL-102 (version compatibility/security), JL-103 (browser/accessibility/visual review) are explicitly skipped. These IDs are scanner-specific and cover only parts of the broader skill quality gates.

## Report contract v1

Top-level schema_version, tool_version, scope, outcome, runtime_verified, counts, checks. Each check has id, status, severity, required and detail. Status: pass, fail, skip, error, not-applicable. Required failures produce exit 1; required skipped/error checks produce exit 2 if no required failure; static pass produces exit 0. runtime_verified is always false. Non-applicable and skipped out-of-scope checks do not establish compatibility. No aggregate quality score.

## Tests

    cd packages/joomlint
    python3 -m unittest -v

The development tests generate temporary fixtures for valid and invalid PHP, XML, paths, assets, symlinks, missing tooling and JSON output.

Local development run: Python 3.13.5 / PHP 8.4.24, 10 tests passed. No Joomla runtime or full repository checkout was available in that environment. CI and actual packaged starter integration remain pending.

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org.
