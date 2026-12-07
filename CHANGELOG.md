# Changelog

All entries describe development changes, not a published release.

## Unreleased — proposed v0.1.0-alpha.1

### Added
- Seven draft Agent Skills: core, design, template, critic, component, module and plugin.
- Editorial, institutional and documentation design directions.
- JoomLint static template scanner and Chromium/axe-core browser audit.
- JoomLab disposable Joomla 5/6 test environment and CI matrix.
- JoomForge starter notice module, standalone starter template and ZIP builders.
- JoomBench paired experiment planning and descriptive result aggregation.
- Project-local skill installer with dry-run, status and guarded uninstall.
- Candidate release packaging, checksums, provenance and release checklist.

### Verified development milestones
- Template homepage installation/rendering and eight viewport audits on the Joomla 5.4.12 and 6.2.2 image targets: [CI 47650577885](https://github.com/joomtheme/JoomCraft/actions/runs/47650577885).
- Notice module installation, default/configured output, escaping and publication checks: [CI 47652283574](https://github.com/joomtheme/JoomCraft/actions/runs/47652283574).
- Installer validation and unit tests: [CI 47652669723](https://github.com/joomtheme/JoomCraft/actions/runs/47652669723) (static job).

- Exploratory Windows/Codex field trial: seven skills reported after workspace correction; generated module install, character-preservation bugfix, upgrade and uninstall observed in disposable Joomla 6.2.2 image environment ([field report](docs/agent-validation/field-trials/2026-12-07-windows-codex.md)).

### Known limitations
- Formal agent discovery and execution validation (including native traces), full specification compliance and independent JoomCritic evaluation remain incomplete. The exploratory Codex trial is not a compatibility certification.
- Joomla fixture checks are not a general compatibility, security or accessibility certification.
- Component and plugin implementation fixtures, broad lifecycle/ACL tests and immutable dependency pinning remain pending.
- No real comparative AI benchmark results exist.

No release or tag is created by this changelog.
