# First Windows / Codex field trial — 2026-12-07

**Status: exploratory manual field evidence; formal client validation incomplete.**

This record documents a maintainer-operated trial of the development candidate, followed by a generated module's real Joomla lifecycle. It is not a release approval, a security or accessibility certification, or a comparative JoomBench result.

## Environment and provenance

- Candidate: proposed v0.1.0-alpha.1, source commit `bcc62715fc9a84874333db18358769a1b7c64611`; [candidate CI](https://github.com/joomtheme/JoomCraft/actions/runs/47653081025).
- Windows x64, Python 3.13.17; Codex desktop local workspace. Exact client version, model and clean-profile isolation were not recorded.
- JoomLab: Docker 29.10.1, Compose 5.8.1, WSL 3.0.5.0 with default WSL 2; requested images `joomla:6.2.2-php8.4-apache` and `mariadb:11.4`. Image digests and actual in-container PHP/CMS version were not independently captured. PHP 8.4.28 CLI was reported by the generated module's authoring agent.
- Candidate source Compose configuration was used manually with a disposable project, generated test credentials and a loopback-only port. The generated module was **not** the repository's notice fixture; the existing automated smoke runner was not used for this module.

## Skill discovery and task behavior

| Observation | Outcome and evidence |
| --- | --- |
| Installer validate and status | User-supplied PowerShell transcript: all seven skills validated and reported managed. |
| Initial discovery | Agent reported no Joomla skills; Get-Location returned C:\JoomCraft while skills were installed under C:\JoomCraft-Test. |
| Recovery | Installed the seven skills into the actual working directory, restarted Codex and opened a new session. |
| Discovery after recovery | Agent listed all seven skills and appropriate descriptions without being asked to search files. Native selector/loading trace was not captured. |
| Module planning | Agent announced module and core skill use without explicit skill names; produced a native, security-aware plan. |
| Unrelated negative control | Moon-phase answer was appropriate and did not mention Joomla. Absence of skill loading was not traced. |
| Implementation | Agent reported core, module and design skill use while producing mod_announcement 1.0.0. |
| Fix | Agent reported core and module skill use for 1.0.1. |

Discovered names: `joomla-core`, `joomla-design`, `joomla-template`, `joomla-critic`, `joomla-component`, `joomla-module`, `joomla-plugin`.

This was an exploratory trial using Turkish/adapted prompts, not the exact nine-case catalog or a prepared validation workspace. Recovery installed skills in the candidate's unpacked root rather than an isolated protocol workspace. Native invocation evidence, exact version/model metadata and remaining task probes are missing. No formal case pass or full Codex compatibility is asserted. Claude Code and Cursor remain untested.

## Generated module packages

The supplied ZIP bytes were independently rehashed and their ZIP CRCs checked when preparing this report. These identifiers refer to the privately supplied artifacts, not a JoomCraft release or signed attestation.

| Package | Files | SHA-256 |
| --- | ---: | --- |
| mod_announcement-1.0.0.zip | 9 | `dbc62561b74970b8a176ec0529396925dbbbb59fd635a40bca581dd46f443853` |
| mod_announcement-1.0.1.zip | 10 | `d166b49109e866a11ecebc342bb84f7af5c04b1a5b6771280030df051008f380` |

The 1.0.0 package contained a module manifest, service provider, dispatcher, layout, CSS and four translation files. 1.0.1 changed the manifest and added `src/Rule/AnnouncementtextRule.php`; the other eight files were byte-identical. Both used the same module identity and upgrade method. The generated packages lacked a bundled license; no package or source is published by this report.

The agent reported 16 local checks for 1.0.0 using stubs; for 1.0.1 it reported 31 Joomla core API regression checks plus the previous 16 checks. Those test scripts and the full authoring environment were not available to independently rerun all checks. Their reports explicitly distinguished CLI checks from installed-CMS testing.

## Runtime observations

Evidence categories: **transcript** = maintainer-supplied command or UI output; **screenshot** = reviewed screenshot of the manual test; **reported** = maintainer confirmation without detailed output. These are manual observations, not independently authenticated or automated results.

| Check | Result | Evidence |
| --- | --- | --- |
| Fresh JoomLab stack | Started, DB healthy; loopback front end opened | Transcript / reported |
| Install 1.0.0 | Joomla CLI reported extension installed successfully | Transcript |
| Admin module registration / configuration | Announcement appeared and configured Success notice rendered in Cassiopeia | Screenshot |
| Plain-text preservation 1.0.0 | **Failed**: comparison signs and intervening content lost | Screenshot |
| Upgrade to 1.0.1 | Joomla CLI reported extension installed successfully; prior title/type remained | Transcript / screenshot |
| Special-character regression | Original comparison signs, ampersand and quotes rendered | Screenshot |
| Harmless HTML markup | Literal b/em markup rendered as text after update | Screenshot |
| Independent module instances | Success and Critical notices with distinct content on same page | Screenshot |
| Invalid URL | ftp://example.com rejected with Invalid field: Link URL | Transcript |
| Valid HTTPS | Joomla Türkiye link saved and rendered; destination click not documented | Screenshot |
| Narrow viewport | Both notices readable, no visible overflow in supplied capture; exact viewport not independently measured | Screenshot |
| Future start date | Maintainer confirmed expected hiding | Reported |
| Registered access / guest | Maintainer confirmed expected hiding | Reported |
| Uninstall | Joomla UI reported module uninstall successful | Transcript |

English runtime labels were seen in JoomLab; a Turkish rendering was shown in a separate Joomla installation whose precise version and isolation were not recorded. This does not establish a complete multilingual runtime matrix.

## Defect FC-001 — destructive string filtering

- Reproduction: enter `5 < 10 & 10 > 5 — "JoomCraft"` in the message field on 1.0.0, save, reopen. The intervening characters were missing in both the saved admin field and rendered output.
- Diagnosis: the original manifest used Joomla's string filter for three plain-text fields. The agent's core API test report reproduced the loss. Source comparison confirms 1.0.1 replaces those filters with raw plus a custom server-side validation rule.
- Fix: validate string type, UTF-8, required content, length and control characters; retain existing context-aware output escaping and URL validation. The new rule does not recover text already removed by 1.0.0.
- Verification: in-place update and manual re-entry restored the original text; benign HTML markup displayed literally rather than formatting the content. **Closed for this reproduced symptom only.** This is not a comprehensive stored-XSS or administrator-security assessment.

## Remaining gates

- Exact protocol cases with native client discovery and invocation traces, version/model metadata, isolation and negative-control traces.
- Full automated lifecycle and security regression fixtures, administrator and site access permutations, start/end boundaries, cache behavior, multilingual matrix, keyboard/zoom and multiple viewport audits; broader XSS assessment.
- Component/plugin implementations, verified image digests, full Agent Skills specification, license/branding and release review.
- Paired skill-on/skill-off benchmark; a single successful generated module does not demonstrate causal quality improvement.

## Teardown and evidence handling

The maintainer reported removing the disposable Compose stack and volumes, uninstalling Docker Desktop and WSL, and disabling VirtualMachinePlatform. After restart, PowerShell returned no Docker command, no installed Microsoft.WSL package, and Disabled for VirtualMachinePlatform. Source and test artifacts were not targeted for removal. Residual cache directories were not audited.

This public summary deliberately excludes raw transcripts, screenshots, local access credentials, generated source and ZIP bytes. Private evidence was reviewed in the conversation; the repository does not contain a formal evidence-checker report for this trial.

Developer: Joomla! Türkiye — https://joomlatr.org.
