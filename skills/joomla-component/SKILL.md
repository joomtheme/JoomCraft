---
name: joomla-component
description: Develop and review native Joomla components with administrator and site MVC, service providers, routing, forms, ACL, database schema and upgrade lifecycle. Use for custom com_ extensions, CRUD, component migrations and Joomla component security reviews.
metadata:
  author: "Joomla! Türkiye"
  version: "0.1.0-draft"
---

# Joomla Component — JoomForge

Forge extensions. Not shortcuts.

Draft skill. Verify exact Joomla and PHP versions before implementation. Use joomla-core and joomla-design where available.

## Detect
Identify site, administrator and API requirements, existing component identity, namespace, routes, tables, data ownership, user roles, schema versions and dependencies. Use a component only when the task needs application-level functionality; a module or override may suffice.

## Plan
Map requests to controllers, domain/data operations to models or services, and output to views/layouts. Specify menu item types, routing, forms, permission actions, ownership rules and install/update/uninstall data policy before writing code. Document migrations, backups and rollback limitations; do not silently drop user data.

## Craft
- Use the target-version component service provider, dispatcher, MVC factory and PSR-4 namespace mapping. Verify API signatures and client paths against the installed release.
- Keep administrator and site code separated. Register API routes only when required and use the relevant application authentication and authorization model.
- Use native forms and validation; validate CSRF tokens for state-changing browser actions. Enforce ACL and record ownership at each operation boundary, including bulk actions, direct URLs and model/service calls.
- Use the Joomla database API with bound values and allowlisted identifiers; constrain queries by access, publication and language where applicable. Use transactions for atomic changes and reviewed migrations for schema evolution.
- Use native routing and menu assignments, escape raw output in context, preserve language strings, messages and pagination. Load assets with Web Asset Manager.
- Keep manifest, namespace, SQL install/update paths, menu entries and packaged files consistent. Avoid speculative APIs or compatibility aliases.

## Validate
Check package inventory, syntax, install, upgrade and uninstall in an isolated CMS. Test site/admin routes, permitted and denied roles, ownership, malformed input, missing tokens, pagination, language and database migration. Add negative tests for each protected operation. Test browser output and accessibility where applicable. Missing required evidence blocks compatibility claims.

## Deliver
Report exact target and tested versions, architecture, changed paths, data lifecycle, authorization tests, known gaps and reproducible checks. Do not claim security certification.

Primary references: https://manual.joomla.org/docs/5.4/building-extensions/components/ and https://manual.joomla.org/versions/ (select target release). Developer: Joomla! Türkiye — https://joomlatr.org.
