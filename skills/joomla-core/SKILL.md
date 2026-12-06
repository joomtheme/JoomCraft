---
name: joomla-core
description: Develop, review, debug and modernize Joomla CMS extensions, templates, overrides and integrations using version-aware native Joomla APIs. Use for Joomla PHP, MVC, modules, plugins, manifests, routing, ACL, database queries, language files, asset management or migration tasks.
metadata:
  author: "Joomla! Türkiye"
  version: "0.1.0-draft"
---

# Joomla Core

Build Joomla. Not AI Slop.

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org

Draft skill; its compatibility and effectiveness have not yet been tested.

## 1. Detect

Inspect the project before editing. Determine the exact Joomla and PHP versions, database target, extension type, site/administrator/API client, existing namespace and package conventions. Record unknowns. Do not infer the installed CMS version from a generic composer constraint alone.

Consult [platform references](references/platform.md) for the relevant task. If the target is unknown, provide conditional guidance rather than guessing API signatures.

## 2. Plan

Identify the smallest change that satisfies the task. Preserve existing routes, extension identifiers, user data and unrelated edits. Select the correct Joomla extension type; use an override for presentation-only changes when sufficient. Check target-version documentation and core examples before choosing an API. Never use legacy aliases merely to make new code run.

## 3. Craft

- Respect the native extension lifecycle and namespace conventions. Use service providers and dependency injection where appropriate to the extension type and target release.
- Separate request handling, domain/data operations and rendering. Use native routing, forms, language resources, permissions and layouts where applicable.
- Use Joomla's database abstraction and bind untrusted values. Allowlist dynamic SQL identifiers or sort directions; binding a value does not make an identifier safe.
- Validate inputs, escape outputs for their context, check authorization on the server at the operation boundary, and validate CSRF tokens for state-changing browser requests. Authentication, authorization and CSRF checks are distinct.
- Register and load frontend assets through the Web Asset Manager. Avoid editing CMS core or shipping duplicated framework assets.
- Keep installation manifests, media paths, namespaces and translation keys consistent with packaged files. Account for upgrades and uninstall behavior when changing schemas.
- Prefer semantic HTML, accessible controls and responsive layouts. Preserve extension functionality over visual decoration.

For detailed review gates see [quality checklist](references/quality-checklist.md).

## 4. Validate

Run the applicable checks available in the environment: PHP syntax, configured coding/static analysis, manifest/package consistency, tests, and installation/upgrade checks in a disposable Joomla instance. Exercise the affected user roles and routes; include negative authorization tests where relevant. Verify native operation without a backward compatibility plugin if claiming native support. Do not disable a compatibility plugin on a live site.

Never run an unreviewed script, install software, alter live data or deploy without authorization. If a required check cannot run, mark it skipped or blocked, not passed.

## 5. Deliver

Summarize the actual changes, intended and tested versions separately, validation commands and results, remaining risks, and any manual installation or review steps. Do not claim production readiness or comprehensive security based on static checks alone.
