# Architecture — proposal

Status: draft; no implementation or compatibility claim is implied.

## Components

- Portable Agent Skills under skills/: joomla-core, joomla-design, joomla-template, joomla-critic, joomla-component, joomla-module and joomla-plugin. The last three form JoomForge; its first fixture is under examples/extensions/.
- Versioned reference material, fetched or checked against primary sources; minimal instructions in each SKILL.md with optional references/, scripts/ and assets/.
- Design systems: content scenarios, tokens, typography, layouts, module positions and accessibility requirements.
- JoomLint: proposed optional CLI orchestrating existing static analyzers and browser tests; adapters must return explicit pass/fail/skip/error results.
- Fixtures and benchmarks: reproducible installation and rendering tasks, isolated from production. JoomBench provides paired plans and descriptive aggregation under benchmarks/; the agent execution harness and frozen acceptance fixtures remain future work.

## Proposed repository layout

    skills/
      joomla-core/
      joomla-design/
      joomla-template/
    design-systems/
    packages/joomlint/
    compatibility/
    examples/
    benchmarks/
    tests/
    docker/
    docs/

Directories above are planned, not yet implemented.

## Workflow

1. Detect the exact installed Joomla/PHP versions, extension type and existing conventions. If unknown, record assumptions and do not claim support.
2. Select the relevant skill and versioned reference. Use official API and migration docs; avoid deprecated or removed APIs.
3. Produce a small, reviewable change. Use native Joomla templates/overrides and Web Asset Manager for frontend assets.
4. Run available static checks, then install in an isolated Joomla instance and exercise representative pages and roles.
5. Report results with check identifiers, tool versions, evidence, severity and remediation; never convert a skipped check into a pass.

## Quality gates

Block release for confirmed critical/high security issues, syntax or package failures, required installation failures and missing required checks. A numeric score must not override blocking failures. Automated checks are not a security or WCAG certification.

Proposed adapters: PHP lint, PHPCS, PHPStan, XML/manifest checks, ESLint, Stylelint, Playwright, axe-core and Lighthouse. Tool selection and thresholds require fixture validation. Prefer reuse over building analyzers from scratch.

## Security and privacy

Run untrusted fixtures in isolated disposable environments, with no production credentials, restricted privileges and network access only when required. Never install packages, access external services or modify live sites without authorization. Redact secrets and personal data from reports.

## Compatibility

Initial test targets: Joomla 5.4 and 6.x. Pin exact CMS, PHP, database and tool versions before tests; publish only verified combinations. Keep version-specific APIs separate when necessary. English is the initial canonical technical documentation language; Turkish translation is maintained alongside it.

## Primary references

- https://manual.joomla.org/
- https://api.joomla.org/
- https://developer.joomla.org/roadmap
- https://agentskills.io/specification
- https://github.com/joomla/joomla-cms
- https://github.com/nutlope/hallmark (inspiration; not a dependency)
