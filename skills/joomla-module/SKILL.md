---
name: joomla-module
description: Develop, review and package native Joomla site or administrator modules with dependency injection, dispatcher, helpers, layouts, parameters, localization and menu assignments. Use for mod_ extensions, dynamic widgets, module overrides, caching and installation checks.
metadata:
  author: "Joomla! Türkiye"
  version: "0.1.0-draft"
---

# Joomla Module — JoomForge

Forge extensions. Not shortcuts.

Draft skill. Verify exact target versions; use joomla-core for security and joomla-design for frontend quality.

## Detect
Identify the module client, existing element, module instances, template positions, menu assignments, access levels, language, cache requirements and input sources. Choose a module for a reusable region of a Joomla page, not application-level routing or a disguised component.

## Plan
Map data to dispatcher/helper/service responsibilities and output to tmpl layouts. Define typed parameters with defaults, empty/error states, access constraints, cache keys and invalidation. Preserve the ability to configure multiple independent instances.

## Craft
- For modern target releases use services/provider.php with Joomla's module and dispatcher factory registration; use AbstractModuleDispatcher when its layout contract fits. Verify namespace, manifest module attribute and actual APIs.
- Pass view data through the dispatcher; keep complex data logic out of tmpl files. Use native layout selection and allow template overrides.
- Validate configured/request values; escape text/attributes in context. Distinguish plain-text preservation from HTML stripping: Joomla's string filter can discard text between comparison signs. When literal text is required, use a verified preservation filter with explicit server-side type, encoding, length and control-character validation; keep contextual escaping. Exercise actual administrator form save/reopen, not only direct database fixtures. Enforce access and publication constraints in data queries. Do not trust module visibility as authorization to fetch private records.
- Use native language files and meaningful parameter labels. Keep module configuration instance-local. Avoid hardcoded IDs, position assignments and menu assumptions in extension code.
- Scope CSS, register assets through Web Asset Manager, and account for duplicate instances. Avoid caching user-specific content across identities; AJAX requires its own authorization and input checks.
- Declare files, namespace and language resources consistently. Preserve extension identity during upgrades.

## Validate
Check syntax, ZIP inventory, installation, instance parameters, actual rendered output, module/menu assignments, published/unpublished states, two instances, access levels, localization, empty states and cache behavior where relevant. Test upgrade/uninstall separately. Never alter production assignments without authorization.

## Deliver
Report tested versions, installed element, paths, configuration and placement instructions, actual checks and missing coverage.

Primary references:
- https://manual.joomla.org/docs/5.4/building-extensions/modules/module-development-tutorial/
- https://manual.joomla.org/docs/5.4/building-extensions/modules/module-development-tutorial/step10_abstract_module_dispatcher/
- https://manual.joomla.org/versions/

Developer: Joomla! Türkiye — https://joomlatr.org.
