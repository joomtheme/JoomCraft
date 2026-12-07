# Gate A — preliminary security and alpha audit

Date: 2026-12-07. Reviewed source revision: `690019a8b5f3e4a8c43b54f4c63912cc98cc4fe3`.

**Decision: HOLD — remediation and verification pending.** This is a targeted source/documentation review, not a penetration test, dependency scanner result, legal opinion or full security audit. No release authorization.

## Evidence reviewed

Installer, installer tests/docs, release builder, fixture builders, static/browser scanner, agent evidence checker, Compose configuration and fixture-only PHP scripts, starter template and notice module entry points, all seven SKILL.md files, CI workflow, LICENSE, security policy and publication checklist. Last previously confirmed all-green CI: [47803135280](https://github.com/joomtheme/JoomCraft/actions/runs/47803135280); the reviewed planning revision's [CI 47804199214](https://github.com/joomtheme/JoomCraft/actions/runs/47804199214) was still in progress at inspection. No fresh tests were executed as part of this source review.

## Positive controls observed

- Installer is project-local, preflights selected skills, does not download or run agents, refuses conflicts and uses inventory receipts to protect ordinary edits. Receipts are not authenticity proofs; concurrent/untrusted local modifications are outside current scope.
- Release and fixture builders use explicit inventories, new output paths and deterministic ZIP metadata; archive checks and candidate reproducibility are wired into CI. Checksums are not signatures.
- CI requests contents: read, disables persisted checkout credentials, avoids pull_request_target and skips integration/candidate jobs on pull requests. No release or deployment step.
- JoomLab binds the CMS to loopback and does not publish the DB port; fixture DB helpers check CLI and fixture identity. Browser audit checks same-origin HTTP routes, blocks service workers and reports missing checks. This is for trusted disposable fixtures, not an isolation sandbox for arbitrary hostile pages.
- Root GPL v2 license exists and current fixture/skills archive builders include it. Starter and notice views use context-aware escaping for raw text. Skill guidance distinguishes authorization, CSRF, validation, escaping and evidence limitations.

## Findings and closure criteria

| ID | Priority | Status | Required closure |
| --- | --- | --- | --- |
| SEC-001 | High-priority release hold; actual impact not demonstrated | Scoped remediation verified; release scope review pending | Harden local filesystem boundary handling, including Windows junction/reparse points, across installer and relevant inventory/evidence tools. Reject unsafe paths before reads/writes/removal; preserve supported Python baseline or explicitly revise it. Add synthetic and real Windows regression coverage, including normal installs, external sentinel preservation and refusal cases. No hostile/concurrent local-user safety claim. |
| SEC-002 | Medium | Verified (CI 47813533560) | Resolve and pin verified full commit SHAs for checkout/upload-artifact; document provenance and run CI. |
| SEC-003 | Medium | Verified pinned baseline (CI 47836918246) | Capture platform-specific image provenance, actual CMS/PHP/DB versions and digests; pin reviewed image digests and define update policy. Review supported image security status before claiming compatibility. |
| SEC-004 | Required review | Open — image findings require remediation and review | Inventory Playwright 1.57.0, axe-core 4.14.1, browser binary, Python transitive dependencies, actions and Docker images; obtain current advisory scan and license/notice evidence. Top-level version pins alone are not a complete lock or vulnerability audit. |
| SEC-005 | Required verification | Verified all seven (CI 47836918246) | All seven SKILL.md headers manually inspected: required names match directory names, descriptions are descriptive and metadata values are strings. Run upstream skills-ref validator for each skill, check local references and include validation evidence. Current installer deliberately checks only a scalar subset. |
| QA-001 | Medium, functional release gate for notice fixture | Implemented form regression verified; malformed input and lifecycle scope pending | Address plain-text character preservation in the repository notice module, not just the privately generated example. Test actual Joomla form validation/save/reopen plus safe rendering on both target versions; include malformed and over-limit input and preserve default behavior. Existing direct-DB fixture tests do not prove form filtering behavior. |
| GOV-001 | Required maintainer decision | Open | Confirm GPL v2 distribution scope, third-party notices, branding/trademark wording and monitored security mailbox. Keep Hallmark inspiration independent; no upstream code/assets introduced by this review. |
| REL-001 | Required maintainer decision and evidence | Open | Approve exact development-only alpha scope, deferred checks and compatibility wording; complete required gates at a reviewed revision. Formal native agent discovery/invocation remains incomplete; no benchmark superiority claim. |

SEC-001 is a source-review concern requiring controlled reproduction and remediation, not a confirmed exploitable vulnerability. Keep detailed security reproductions in controlled synthetic tests or coordinated security reporting, not public exploit instructions.

QA-001 follows the [field trial](../agent-validation/field-trials/2026-12-07-windows-codex.md). The repository notice module uses a string-filtered message field; its smoke fixture changes stored parameters directly. This is a regression coverage gap and likely analogous character-loss behavior, not a reproduced failure of this repository fixture. Do not simply remove validation or output escaping when fixing it.

## Primary references

- Agent Skills specification and reference validator: https://agentskills.io/specification
- Python pathlib filesystem path semantics, including junctions: https://docs.python.org/3.12/library/pathlib.html
- GitHub Actions secure-use guidance: https://docs.github.com/en/actions/reference/security/secure-use
- Project [security policy](../../SECURITY.md) and [publication checklist](README.md).

## Remediation sequence

1. Focused filesystem safety changes and tests, including Windows CI, before packaging claims.
2. Notice module form regression and safe plain-text handling, with installed-CMS evidence.
3. Verified dependency/action/image pins, advisory and license evidence; full skill validation.
4. Review exact candidate CI, document unresolved scope and maintainer decisions; close Gate A only when required findings are resolved or legitimately outside explicitly approved scope.

## Remediation checkpoint — SEC-001

- Installer filesystem inspection now uses non-following metadata checks before descending into directories; detected Windows reparse points, symlinks, special entries and linked ancestors are refused. The agent validation reader and release candidate builder use the same boundary checks. JoomLint includes equivalent checks without introducing an external runtime dependency.
- Windows CI is now a required candidate dependency. [Run 47805672385](https://github.com/joomtheme/JoomCraft/actions/runs/47805672385) completed all 16 installer and 10 agent-validation tests successfully, without skips, including four real junction regression cases. Linux static checks passed in the same run.
- [Run 47805498826](https://github.com/joomtheme/JoomCraft/actions/runs/47805498826) recorded a browser fixture error at 375px in the Joomla 6 job; the precise cause was not established. Later [run 47805702252](https://github.com/joomtheme/JoomCraft/actions/runs/47805702252) passed static, Windows installer and both Joomla integration jobs, with candidate queued at inspection. Do not suppress or relabel browser errors.
- Latest scanner/release hardening revision `51b568e7b3a10e61ef9e5b668addc3f0b15cc228`: [CI 47805977069](https://github.com/joomtheme/JoomCraft/actions/runs/47805977069) in progress at inspection. Final combined CI and scope review remain required before closing SEC-001. Filesystem hardening is not a sandbox or a concurrent-modification defense; standalone fixture builders still require a reviewed trusted checkout.

No licenses, branding, credentials, hosting settings, tag or release changed. Gate A remains open; QA-001 and the remaining findings still require work.

## QA-001 remediation checkpoint

- Notice fixture manifest version 0.1.1 retains extension identity and now uses raw filtering with a namespaced NoticetextRule, bounded single-line UTF-8 validation (500 Unicode code points, no control/line separator characters) and translated error messages. Existing contextual output escaping and empty-message fallback are preserved.
- Fixture builder includes the rule and validates its error-message language keys. Joomla module skill now explicitly covers plain-text preservation and administrator save/reopen regression tests.
- New JoomLab browser probe uses the installed administrator form and its actual CSRF token in the disposable lab, checks persisted/reopened text, independent guest rendering, over-limit and control-character rejection, and restores the default. It deliberately bypasses browser maxlength to exercise server validation; it saves no administrator screenshots or credentials.
- New revision `e8f2ce5bd74e92eb9545c388a0925927dab41658`: [CI 47807064080](https://github.com/joomtheme/JoomCraft/actions/runs/47807064080) pending at inspection. Malformed non-string/invalid UTF-8 input cases and full upgrade/uninstall tests are not yet independently exercised; do not claim closure from code review.
- SEC-001 follow-up: [CI 47805977069](https://github.com/joomtheme/JoomCraft/actions/runs/47805977069) completed all five jobs successfully (static, Windows, Joomla 5, Joomla 6, candidate) at the final filesystem hardening revision. This validates the implemented scope, not arbitrary hostile filesystem behavior or standalone untrusted fixture builders.

Gate A remains open. No release or deployment authorized.

## QA-001 verification and SEC-002 remediation

- [CI 47812805145](https://github.com/joomtheme/JoomCraft/actions/runs/47812805145) passed all five jobs at `ceb2da1746074addbcc51aaa0e026ddbc313cd07`, including the administrator-form regression on both target images. Test revisions account for the disposable user's guided-tour preference, version-specific form identity and optional empty values represented as null by Registry. This is scoped evidence for literal-text preservation, escaped guest rendering, excessive-length/control-character rejection and default restoration; malformed UTF-8, non-string input and complete upgrade/uninstall coverage remain pending.
- SEC-002: all seven external action uses in the single CI workflow now reference full commit SHAs. The pins were taken from successful run 47812805145 download logs and independently resolved in the canonical upstream repositories. No major-version upgrade was made in this change.

| Action | Immutable source revision |
| --- | --- |
| checkout | [11d5960a326750d5838078e36cf38b85af677262](https://github.com/actions/checkout/commit/11d5960a326750d5838078e36cf38b85af677262) |
| upload-artifact | [ea165f8d65b6e75b540449e92b4886f43607fa02](https://github.com/actions/upload-artifact/commit/ea165f8d65b6e75b540449e92b4886f43607fa02) |

- Preserve contents: read, persist-credentials: false, event restrictions and candidate gates. No repository settings, permissions, secrets, triggers, release tags or deployments changed.
- Maintain these pins through reviewed upstream updates and CI. SHA pinning does not establish vulnerability-free dependencies; Node 20 action runtime deprecation and major-version upgrades, transitive dependencies and advisory review remain separate follow-up items under SEC-004. GitHub guidance: https://docs.github.com/en/actions/reference/security/secure-use. Final pinning CI pending.

## SEC-002–005 technical checkpoint

- SEC-002: [CI 47813533560](https://github.com/joomtheme/JoomCraft/actions/runs/47813533560) passed all five jobs on `e46ac1515336fe4440538680629a10e27781c111` after immutable action pins.
- SEC-003: Docker Hub Official Image index digests reviewed December 7, 2026; see [Docker baseline](../../docker/README.md). These are registry index digests, not the config IDs observed in prior CI. The exact pinned build and actual runtime versions require new CI. Joomla 5.4.12 and 6.2.2 are the December 1 security releases: https://www.joomla.org/announcements/release-news/joomla-6-2-2-5-4-12-security-release.html. OS/library and browser vulnerabilities still require review.
- SEC-004: pin all four observed Python browser packages; axe-core already has an exact version. CI records installed inventories and checks Python dependency consistency. A separate read-only advisory scan workflow records image and declared Python/npm package findings. It is evidence collection, not approval to publish; scan results require triage, including severity, fix availability, actual exposure and tool coverage. Package version pins do not provide a complete wheel/hash lock or browser advisory review.
- SEC-005: invoke the upstream reference validator from reviewed source commit 83021e2be457a9b6679148719c1f6074f0ad975e (Apache-2.0, development-only, not bundled), with pinned StrictYAML and dependencies. Add explicit local Markdown link checks. The reference validator is a format check, not agent execution or a complete semantic check of all references. CI results pending.

No live deployment, release tag or license changes. Gate A remains HOLD pending new evidence, remaining findings and maintainer decisions.

## Image remediation checkpoint

CI 47836918246 and latest documentation revision CI 47837140995 passed all five jobs; SEC-003 exact runtime and platform verified: Joomla 5.4.12/PHP 8.3.37, Joomla 6.2.2/PHP 8.4.28, MariaDB 11.4.14, linux/amd64. SEC-005 upstream validator and local Markdown links passed for all seven. Scan 47836918513 completed; OSV returned no matches for eight declared packages, but Trivy image findings remain open. See [image remediation](../../docker/remediation/README.md) for actual parsed counts, upstream constraints and candidate workflow. Do not claim SEC-004 closure or release approval from successful scan execution. A separate candidate build applies official-repository upgrades and rebuilds gosu with Go 1.26.11, rescans and tests both CMS targets. Results pending. Gate A remains HOLD.
