---
name: joomla-template
description: Create, review, package and modernize native Joomla site templates and overrides using templateDetails.xml, module positions, Web Asset Manager, responsive CSS and language files. Use for Joomla template development, Cassiopeia customization, child templates, overrides, ZIP packaging and installation validation.
metadata:
  author: "Joomla! Türkiye"
  version: "0.1.0-draft"
---

# Joomla Template

Build Joomla. Not AI Slop.

Draft skill for Joomla 5.4 and 6.x targets; runtime support is unverified.

## Detect
Inspect exact Joomla/PHP versions, active template, parent relationship, styles, menu assignments, module positions, extensions and overrides. Read matching released Joomla documentation. Use joomla-core and joomla-design when available.

## Plan
Choose the smallest change: scoped CSS, view override, supported child template or standalone site template. Preserve existing style assignments and routes. Never edit CMS core or upstream templates in place. Record assumptions and check [template contract](references/template-contract.md).

## Craft
- Keep manifest identity, declared files, installed media, languages and positions consistent.
- Render metadata, styles, scripts, messages, component and modules through Joomla's document renderer. Count optional modules before allocating regions.
- Use Web Asset Manager with unique names and verified installed paths. Avoid duplicate frameworks and unapproved external assets.
- Preserve native dynamic content, navigation, form tokens, ACL and plugin events. Escape raw values in context, but preserve intended CMS-rendered markup.
- Respect language/direction, semantic landmarks, keyboard focus and responsive layout.
- Keep overrides minimal and document exact upstream source; see [override guidance](references/overrides.md).
- Package a root templateDetails.xml, declared files, media and applicable license. Exclude credentials, local configuration and caches.

## Validate
Use [quality gates](references/quality-gates.md). Check PHP syntax, XML, JSON, archive inventory and language keys. Install in disposable Joomla, assign style, test real articles, modules, navigation, roles, messages, forms, error/offline/component-only behavior and update/uninstall as relevant. Test responsive layouts and keyboard operation. Do not alter a live site without authorization.

## Deliver
Report changed paths, design choice, packaging instructions, actual test results and known gaps. Separate intended targets from tested versions. Do not claim installability or security from static checks alone.

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org.
