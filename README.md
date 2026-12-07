![JoomCraft — Build Joomla. Not AI Slop. | Joomla! Türkiye](assets/joomcraft-banner.svg)

# JoomCraft

**Build Joomla. Not AI Slop.**

An agent-agnostic initiative to teach AI coding agents how to build maintainable, secure, accessible and distinctive Joomla! websites and extensions.

**Status:** Pre-alpha / development, publication on hold. Seven draft skills, a project-local installer, native starter/notice fixtures, three original Joomla showcase templates and a bilingual static gallery preview exist. The exact Joomla 5.4.12 and 6.2.2 fixture matrix passed; see [final quality audit](docs/release/final-quality-audit.md). This is not general compatibility, production readiness or a security/WCAG certificate.

[ Türkçe ](README.tr.md) · [Manifesto](MANIFESTO.md) · [Architecture](ARCHITECTURE.md) · [Roadmap](ROADMAP.md) · [Contributing](CONTRIBUTING.md)

## Why JoomCraft?

AI can generate PHP and HTML. But writing code is not craftsmanship. JoomCraft aims to combine version-aware Joomla guidance, intentional design systems and reproducible quality checks.

## Planned MVP

| Workstream | Purpose |
| --- | --- |
| joomla-core | Joomla architecture and API guidance |
| joomla-design | Intentional design and accessibility |
| joomla-template | Native templates, overrides and assets |
| JoomLint | Static, installation and browser checks |
| joomla-critic (JoomCritic) | Independent evidence-based design review |
| joomla-component, joomla-module, joomla-plugin (JoomForge) | Native extension engineering |

Verified historical fixture targets: Joomla 5.4.12 / PHP 8.3.37 and Joomla 6.2.2 / PHP 8.4.28, MariaDB 11.4.14, Linux/amd64. Other versions/platforms are not verified. An exploratory Windows/Codex trial has been recorded; formal Codex, Claude Code and Cursor compatibility remains unverified.

## Install skills (development preview)

From a reviewed local checkout, run `python3 scripts/install.py install --agent codex --project /path/to/project`. Use `claude` or `cursor` for other target folders, and `--dry-run` to preview. The installer does not overwrite existing skills. [Installation guide](scripts/README.md). In a manual Windows trial, Codex reported discovery of all seven skills after correcting a workspace mismatch; native discovery traces remain pending.

[Agent validation protocol](docs/agent-validation/README.md) — nine read-only probes per client; formal client validation remains pending.

## First field trial

[Windows / Codex / JoomLab field report](docs/agent-validation/field-trials/2026-12-07-windows-codex.md) (7 December 2026): a generated Joomla module was installed, a plain-text preservation defect was reproduced and fixed, and upgrade and uninstall were observed in a disposable Joomla 6.2.2 image environment. Exploratory manual evidence, not full compatibility or comparative benchmark results.

## Development tools

- [JoomLint static scanner](packages/joomlint/)
- [JoomLint Browser Engine](packages/joomlint/browser/)
- [JoomCritic review skill](skills/joomla-critic/)
- [JoomForge extension skills and notice fixture](examples/extensions/) — draft; module fixture passed both target integrations ([CI](https://github.com/joomtheme/JoomCraft/actions/runs/47652283574))
- [JoomBench benchmark toolkit](benchmarks/) — paired planning and result aggregation; no comparative trials yet
- [First successful integration run](https://github.com/joomtheme/JoomCraft/actions/runs/47650577885)
- [JoomLab integration environment](docker/)
- [Native template fixtures](examples/templates/) — starter, Editorial, Institutional and Documentation
- [Bilingual showcase preview](showcase/) — static gallery from CI screenshots; no live demo or deployment
- [CI runs](https://github.com/joomtheme/JoomCraft/actions)

## Release engineering

Proposed first release: v0.1.0-alpha.1 (unreleased). [Changelog](CHANGELOG.md) · [Security policy](SECURITY.md) · [Candidate build and publication checklist](docs/release/README.md). Candidate ZIPs are CI artifacts, not published releases. No release approval is implied by passing CI.

## Principles

Joomla first. Secure by default. Design with intent. Test, don't assume. Stay agent-agnostic.

## Project developer

**Joomla! Türkiye**  
Website: https://joomlatr.org  
Contact: info@joomlatr.org

Born in Türkiye. Built for the world.

Community initiative; not a Joomla core distribution or a claim of official endorsement. Inspired by the design-quality approach of [Hallmark](https://github.com/nutlope/hallmark).

## Licensing

See the repository [LICENSE](LICENSE) (GNU GPL version 2). Third-party development tools retain their own licenses.
