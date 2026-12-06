---
name: joomla-plugin
description: Develop and review native Joomla event-driven plugins with service providers, event subscribers, typed event arguments, dependency injection, context guards and safe lifecycle behavior. Use for plg_ extensions, content and system events, event migrations and plugin debugging.
metadata:
  author: "Joomla! Türkiye"
  version: "0.1.0-draft"
---

# Joomla Plugin — JoomForge

Forge extensions. Not shortcuts.

Draft skill. Verify the exact Joomla release and event contract before coding.

## Detect
Identify plugin group, intended event, application client, dispatch context, expected event type and arguments, ordering, dependencies and existing enabled state. Do not guess events from names or outdated tutorials.

## Plan
Choose the narrowest event and group that meets the task. Define context guards, input/output contract, result or mutation behavior, repeat invocation behavior and failure policy. Avoid global system events when a narrower event works. Plan safe disable/recovery in a disposable test environment.

## Craft
- Use the target-version service provider, namespaced CMSPlugin extension class and SubscriberInterface where supported. Verify event classes, subscription signatures and result/mutation APIs against the target release.
- Inject required dependencies rather than assuming global application state. Guard site/admin/API/CLI contexts and component/view context where relevant.
- Validate untrusted event data. Escape output in its context and enforce authorization for sensitive operations. Never bypass ACL, CSRF or validation because a plugin runs inside Joomla.
- Keep side effects narrow, avoid recursive event dispatch and preserve existing event results and object state unless the contract requires changes. Avoid unconditional asset loading, remote requests or database queries on every page.
- Use language files, manifest group and plugin identity consistently; do not auto-enable a risky plugin on a live site. Handle missing optional dependencies deliberately.

## Validate
Test installation, enable/disable, event firing in intended context, non-firing or no-op in excluded contexts, multiple invocations, result integrity, ordering, errors and interactions with other extensions. Test negative authorization and malformed input where relevant. Test upgrade/uninstall and administrator recovery; never test risky system plugins in production.

## Deliver
Report verified event signatures, target and tested versions, side effects, configuration, rollback/recovery, exact test outcomes and missing evidence. Do not claim that a syntax pass proves event behavior.

Primary references:
- https://manual.joomla.org/docs/5.4/building-extensions/plugins/methods-and-arguments/
- https://manual.joomla.org/docs/5.4/building-extensions/plugins/plugin-events/
- https://manual.joomla.org/versions/

Developer: Joomla! Türkiye — https://joomlatr.org.
