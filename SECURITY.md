# Security policy

JoomCraft is a pre-alpha community development project by Joomla! Türkiye. No production-supported release exists yet.

## Report a vulnerability

Please email info@joomlatr.org with the subject "JoomCraft security report". Include the affected revision, environment, reproduction steps, expected and actual behavior, and impact. Use a disposable synthetic fixture; redact credentials, personal information and live-site data. Do not publish exploitable details in a public issue before coordination. If GitHub private vulnerability reporting is enabled, it may also be used.

The maintainer must confirm the reporting mailbox is monitored before public alpha publication. No fixed response or remediation SLA is promised. Coordinate disclosure with the maintainer; do not test other people's sites without permission. For Joomla core vulnerabilities use the Joomla project's own security reporting process.

## Safe use

Review the source and skills before executing or installing them. Use isolated test environments, least privilege, trusted dependencies and no production credentials. JoomLint, JoomLab and JoomCritic provide limited evidence, not guarantees. Do not treat a passing check as security certification.

## Release gates

Confirmed critical/high security defects, failed required tests and missing required release evidence block publication. Report dependency risks and unresolved findings in the release review. Never place credentials or private screenshots in CI artifacts.
