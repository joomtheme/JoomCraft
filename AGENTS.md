# Agent instructions

These rules apply to work in the JoomCraft repository.

## Before changing anything

- Read README.md, MANIFESTO.md, ARCHITECTURE.md and ROADMAP.md.
- Inspect the existing files and git diff. Preserve unrelated user changes.
- Verify the target Joomla/PHP versions and primary documentation. State uncertainty instead of inventing API signatures.
- Prefer a focused, reviewable change; no broad rewrite unless requested.

## Joomla development

- Follow the target Joomla architecture and supported APIs. Do not import WordPress patterns or rely on compatibility plugins to disguise deprecated code.
- Prefer dependency injection and namespaces where appropriate. Use Web Asset Manager for scripts and styles; do not edit core files.
- Validate inputs, escape at the output context, bind SQL parameters, check ACL at the enforcement point, and validate CSRF tokens for state-changing requests.
- Keep translatable text in language files and respect RTL, keyboard access and semantic HTML.
- Validate extension manifests, package paths, install/update/uninstall behavior and missing dependencies as applicable.

## Skill development

- Follow https://agentskills.io/specification.
- Use a directory name matching the skill name. Supply YAML name and description; describe when the skill applies.
- Keep instructions focused. Move lengthy version-specific references and examples into separate files.
- Source technical claims to official documentation; record versions. Never embed credentials or assume network access.
- Do not execute downloaded scripts without reviewing them and obtaining appropriate authorization.

## Verification and reporting

Run relevant available checks, record exact commands and results. Do not invent successful tests or publish unverified compatibility, security or benchmark scores. Missing dependencies and skipped tests must be explicit. Require isolated test environments for installation and browser checks.

## Repository governance

Do not change licenses, branding, release tags, production systems, repository permissions or secrets without explicit maintainer approval. Do not add third-party code without checking its license and preserving required attribution. Keep user-supplied data and credentials private.

Project developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org.
