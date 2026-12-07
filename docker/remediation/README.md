# Image remediation — development lab only

Baseline: [scan 47836918513](https://github.com/joomtheme/JoomCraft/actions/runs/47836918513), artifact 16067373258, independently parsed on 2026-12-07. The JSON reports contain the following raw finding counts, not unique vulnerabilities or verified exploitability:

| Target | Critical | High | Critical/high with a reported fixed version |
| --- | ---: | ---: | ---: |
| Joomla 5 | 4 | 248 | 134 |
| Joomla 6 | 4 | 248 | 134 |
| MariaDB | 1 | 25 | 26 |

Both Joomla scans have 158 high/critical entries against linux-libc-dev; this is a userspace kernel-header package, not the actual host kernel. Do not equate these with exploitable running kernel defects; inspect host separately. The Debian tracker still lists CVE-2026-6653 in trixie libxml2 as affected/no DSA; scanner and distro fixed-version assessments may differ (e.g. CVE-2026-139281). Do not remove package records, add blanket ignores, or install packages from unstable to improve counts.

MariaDB findings are Go standard library entries in /usr/local/bin/gosu (1.20 built with Go 1.24.6); the upstream project advises reachability checking with govulncheck, not treating every compiled-in advisory as reachable. All 26 high/critical findings name fixed versions in Go 1.26.11 or earlier supported patch releases. Rebuild the same upstream gosu 1.20 source commit 29b939aa5bd4dc588af765b8248f6e39150d2565 (Apache-2.0) with checksum-verified Go 1.26.11, preserve its license and user-switch behavior. Use upstream go.sum; no gosu source/binaries distributed in JoomCraft ZIPs. Verify via rescanning rather than assuming the rebuild resolved all findings.

Workflow: build temporary derived images from the exact pinned official bases, upgrade packages from existing signed repositories (no changed suite or trust settings), scan before/after with same Trivy DB, retain all reports, and run existing Joomla 5/6 installation, notice-form, and browser checks on derived images. Candidate tags are local CI-only, never pulled or published; the default pinned official baseline remains unchanged until review. Package repository contents can change; this is an evaluated build recipe, not a reproducibly pinned derived-image distribution. No images, executables or third-party code are bundled or uploaded.

Completion criteria: verify scan and actual image IDs match runtime evidence; triage every residual high/critical entry, check vendor fix availability and reachability; document any proposed time-limited exception with maintainer approval. Unfixed, unresolved or unverified applicable high/critical findings block release. A green build/scan workflow alone is not a security pass. Do not promote the derived images before new results and review. Browser/runner/advisory coverage remains separate.

References:
- https://security-tracker.debian.org/tracker/CVE-2026-6653
- https://security-tracker.debian.org/tracker/CVE-2026-139281
- https://github.com/tianon/gosu/blob/29b939aa5bd4dc588af765b8248f6e39150d2565/SECURITY.md
- https://go.dev/dl/
- https://go.dev/doc/devel/release
