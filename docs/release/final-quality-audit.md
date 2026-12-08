# Final quality audit — checkpoint, not release authorization

Date: 2026-12-07. Reviewed baseline: [7fa525e](https://github.com/joomtheme/JoomCraft/commit/7fa525eacd810ff6111505fbc29897355a23f412). Decision: **HOLD**.

## Verified evidence

- [Main CI 47847074858](https://github.com/joomtheme/JoomCraft/actions/runs/47847074858) passed static, Windows installer, Joomla 5/6 integrations and candidate packaging.
- [Showcase CI 47845212543](https://github.com/joomtheme/JoomCraft/actions/runs/47845212543) passed all six design/CMS combinations, at an earlier source revision. Joomla 5.4.12/PHP 8.3.37 and 6.2.2/PHP 8.4.28, MariaDB 11.4.14, Linux/amd64. Eight homepage viewports plus six article-route checks per combination. Not a general compatibility or accessibility certificate.
- [Gallery CI 47847074853](https://github.com/joomtheme/JoomCraft/actions/runs/47847074853): two language homepages, 56/56 checks each, no recorded axe violations/incomplete rules. Detail pages were not included in that audit.
- Candidate artifact [16071279279](https://github.com/joomtheme/JoomCraft/actions/runs/47847074858/artifacts/16071279279) independently opened. ZIP CRC, SHA256SUMS (all four entries), regular-file entries, no duplicate names and identical LICENSE bytes across all three inner archives verified. Provenance identifies 7fa525eacd810ff6111505fbc29897355a23f412, Python 3.12.3/zlib 1.3, development-candidate/release_approved=false. Archive inventory: skills 26 files, starter 9, notice 10. No container/browser/test dependencies bundled. Checksums are not signatures.
- Extracted skills archive: local Python 3.13.5 validation and install/status/uninstall succeeded for codex, claude, cursor project-directory targets in disposable directories; no files remained. This is installer evidence, not native agent compatibility.

| Package (0.1.0-alpha.1) | SHA-256 at reviewed baseline |
| --- | --- |
| skills | 1049413119e760cb09544d230ff957aa08e1d180dcdd0b4ee91d50807fe41a81 |
| starter | 532d32b5ab5b2a8115222c1f22d0d5b6058f6f29fc846ba6a93bcc11fdaddf66 |
| notice | 108a846e1d18e6a83e76a5e7d6ef349909bea4015dd3bb5a7dc86be9b0a4bed1 |

These hashes belong to the historical baseline; rebuild and inspect the exact final candidate after any source/docs changes.

## Source-review scope and changes

Targeted review revisited release/installer archive contents and prior filesystem checks, notice rule/dispatcher/layout, administrator form regression, smoke runner, image comparison, dependency inventory, gallery generator, browser tests/CI and publication documentation. Not an exhaustive line-by-line re-audit of every repository file, penetration test, or proof of exploitability. Earlier audits remain relevant.

- Raw smoke failure logs and CLI output were previously copied into JSON with only literal-password replacement. Other sensitive values (e.g. session identifiers) cannot be reliably redacted that way. Remove these fields while retaining exit codes, named checks and bounded structured fixture diagnostics. This does not retroactively sanitize historical artifacts; no disclosure established by this review.
- Gallery archive previously linked to a remote license without including a local copy. Copy root LICENSE into the generated gallery; link locally. Existing three release ZIPs retain their GPL v2 license.
- Prior Chromium 143.0.7499.4 is outdated. Update Playwright to 1.65.3 (published Dec 1, 2026); metadata requires Python >=3.10 and greenlet>=3.1.1,<4.0.0. Retain greenlet 3.5.6, remove no-longer-required pyee and typing-extensions pins. Upstream driver be480cb5adbb37990e8c7042025ae2dedfdc330a declares Chromium 159.0.8154.6; actual installed version and advisory applicability require verification. The newer branch is not evidence of complete browser security. The installer Python 3.9+ requirement is unchanged.
- Extend gallery audits to every page in both languages (16 pages, same eight widths); do not overwrite or relabel historical Joomla evidence. New CI and updated screenshots must be reviewed.

## Residual security risks

Reopened [remediation artifact 16068961541](https://github.com/joomtheme/JoomCraft/actions/runs/47838553713/artifacts/16068961541) and parsed before/after data. Both remediation runtime/browser tests passed and image IDs match the compared candidates. The high/critical records reduced from 252 to 118 for each Joomla image and 26 to zero for MariaDB: 294 fewer records total. The 236 remaining records represent the same 66 distinct CVE IDs in both Joomla candidates; 114 affected + 4 fix_deferred records per image, no reported fixed version. Candidates are not default images or distributed packages. See [risk register](residual-image-risk.md). The host kernel is a separate security boundary. Findings are not equivalent to proven exploitable JoomCraft defects. Do not accept or suppress remaining findings without review.

Browser and CI runtime supply chain remain open. No-match OSV result on eight historical declared packages is not a browser scan; repeat against new requirements. Node action runtime review, signed/hash-complete dependencies, actual browser advisory assessment and current image/vendor applicability remain pending.

References: [Playwright metadata](https://github.com/microsoft/playwright-python/blob/v1.65.3/pyproject.toml), [driver browser manifest](https://github.com/microsoft/playwright/blob/be480cb5adbb37990e8c7042025ae2dedfdc330a/packages/playwright-core/browsers.json), [Chrome December 2025 security update](https://chromereleases.googleblog.com/2025/12/stable-channel-update-for-desktop.html), [Chrome December 2026 release](https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html).

## Visual review and proposed release scope

Prior [visual review](showcase-visual-review.md) was performed by the implementation assistant, not an independent reviewer. Use the [independent review brief](independent-review-brief.md); no independent score or sign-off exists.

Propose three review-only distributions: seven draft skills + project-local installer, starter template fixture, notice module fixture. Showcase templates and gallery are source/CI demonstration artifacts, not three additional release ZIPs or live services. No production support, full Joomla compatibility, native client certification, benchmark superiority, full WCAG/security guarantee, update/uninstall lifecycle certification, or official endorsement. Broader agent, ACL, category/pagination, RTL, zoom, lifecycle and malformed-input tests remain open. User must explicitly approve any narrowed scope and deferrals; no waiver presumed.

## Before publication

- Verify new browser and all CI jobs, re-inspect final artifacts and security/advisory results. No automatic approval from green CI.
- Independent visual review; complete required tests or document an explicitly approved, justified narrower scope.
- Assess remaining package risks and browser, host and action-runtime advisories. No unresolved applicable blocking high/critical issue in approved scope.
- Confirm monitored security contact, GPL/third-party notices and branding/trademark requirements. Approve exact version/revision and distribution scope.
- Approve GitHub Pages hosting separately and publish only on explicit authorization. No settings, release or tag changed.

## 2026-12-08 — verification checkpoint

Reviewed baseline: [b5248a3](https://github.com/joomtheme/JoomCraft/commit/b5248a34b560ad6a9ff536439a06014fef8cb176). All 15 jobs across five workflows succeeded. Decision remains HOLD; successful scan execution is not security clearance.

| Workflow | Run | Jobs |
| --- | --- | --- |
| Main CI | [47849621911](https://github.com/joomtheme/JoomCraft/actions/runs/47849621911) | 5/5 |
| Showcase | [47849621728](https://github.com/joomtheme/JoomCraft/actions/runs/47849621728) | 7/7 |
| Gallery | [47849621966](https://github.com/joomtheme/JoomCraft/actions/runs/47849621966) | 1/1 |
| Dependency review | [47849622309](https://github.com/joomtheme/JoomCraft/actions/runs/47849622309) | 1/1 |
| Image remediation | [47849622580](https://github.com/joomtheme/JoomCraft/actions/runs/47849622580) | 1/1 |

Actual downloaded evidence: 16 gallery report files, each with 56 passing checks (896 total), no recorded incomplete axe rules; all six showcase runtime/browser reports passed 56 homepage checks and six native article-route checks per combination, no incomplete axe rules, Chromium 159.0.8154.6. Refreshed screenshot hashes now pin the new showcase run rather than relabel the earlier evidence. Gallery preview artifact [16071054804](https://github.com/joomtheme/JoomCraft/actions/runs/47849621966/artifacts/16071054804) has 16 HTML pages, valid CRC and local LICENSE identical to all six inspected package licenses. New gallery preview after evidence refresh is still required.

Candidate artifact [16072798103](https://github.com/joomtheme/JoomCraft/actions/runs/47849621911/artifacts/16072798103): verified all SHA256SUMS entries, CRC, regular safe archive paths, license equality and provenance at this exact revision. Extracted skills validation and install/status/uninstall repeated successfully in local Python 3.13.5 for three folder targets. No native agent invocation claim.

| Package | SHA-256 |
| --- | --- |
| skills | 1f1230ecbfc43d9768b4778c43b6d7bb3857178b61673723327c723edca63bb0 |
| starter | 532d32b5ab5b2a8115222c1f22d0d5b6058f6f29fc846ba6a93bcc11fdaddf66 |
| notice | 108a846e1d18e6a83e76a5e7d6ef349909bea4015dd3bb5a7dc86be9b0a4bed1 |
| showcase documentation (separate CI fixture) | 35e10fe5d2d8fc00bf2448fff0b3434fda4bf96dc6e13f7e199b509fbcb87328 |
| showcase editorial (separate CI fixture) | 85646d884762bfbb8bdef8fedf13f07c9e2d56ba463f2fd28c1550978631873d |
| showcase institutional (separate CI fixture) | 8675681f801cae3b3ef63f54a7f54dfae64525ba34e448c12f5695a668aeec18 |

Showcase static artifact [16073925171](https://github.com/joomtheme/JoomCraft/actions/runs/47849621728/artifacts/16073925171): each of three ZIPs has nine files, valid CRC, matching checksum and identical GPL v2 LICENSE. These are review-only source/fixture artifacts, not published releases. Hashes refer to the reviewed historical revision, not subsequent commits.

Dependency artifact [16072178431](https://github.com/joomtheme/JoomCraft/actions/runs/47849622309/artifacts/16072178431): OSV returned zero matches for six declared exact packages (Playwright, greenlet, axe-core, StrictYAML, python-dateutil, six); no browser binary coverage. Remediation artifact [16073572547](https://github.com/joomtheme/JoomCraft/actions/runs/47849622580/artifacts/16073572547) again shows 118 high/critical records per Joomla candidate (66 distinct CVEs shared by both), four deferred records per image, no reported fix; MariaDB zero high/critical. Both runtime checks passed with the new browser. This confirms improvement, not safety. [Risk register](residual-image-risk.md) includes updated vendor checks. Chromium 159.0.8154.6 was announced as beta by Google on November 18, 2026; December 2 early stable Windows/Mac builds 159.0.8154.58/.59 are newer. Do not claim the Playwright binary is the latest patched stable or infer that a platform-specific update fixes every applicable advisory.

Independent JoomCritic remains pending: the author cannot self-certify independence; a separate reviewer must inspect actual screenshots with the rubric. No separate reviewing agent is available in this session. Proposed alpha scope remains limited to development skills/installer and two native fixtures; no production support. Explicit maintainer scope, mailbox and trademark/notice decisions, independent evidence and applicable security closure are outstanding. No deployment, tag or release. New manifest/docs commit requires its own CI review.

## Closure work — 2026-12-08

At b1151f0, main CI 48029195879, showcase 48029196241 and gallery 48029196348 completed 13/13 jobs. Subsequent review confirms header inventory scope for 60 records and vendor open status of seven libxml2 and four util-linux CVEs. Added full per-record vendor reconciliation, kernel evidence probe and Node 24 immutable action pins. See risk register and third-party review. CI must verify new code. No risk waived, host/browser/vendor applicability and independent visual review remain open. Maintainer explicitly instructed not to publish until audit items close. No release, tag or Pages settings changed.
