# Residual image risk register — review pending

Source: [remediation artifact 16068961541](https://github.com/joomtheme/JoomCraft/actions/runs/47838553713/artifacts/16068961541), raw joomla5-after.json and joomla6-after.json. Both images report identical CVE sets. Source-package grouping uses Trivy Packages.SrcName; counts are per-image binary-package/advisory records, not unique exploits. No fixed version reported for any listed record; four Perl records are fix_deferred. Vendor review below is preliminary, not approval or blanket ignore.

| Source package | Unique CVEs | Records | Exposure assessment and required check |
| --- | ---: | ---: | --- |
| linux | 30 | 30 | linux-libc-dev headers; not a running kernel. Check runner/host kernel independently. |
| util-linux | 4 | 36 | Tools and shared libraries; verify per-CVE executable/library use and privileges. |
| imagemagick | 5 | 15 | Image processing; no untrusted media in synthetic fixtures. Check real PHP extension/runtime paths before any broader claim. |
| libxml2 | 7 | 7 | XML processing used by Joomla manifests/PHP; investigate reachable parser paths. |
| expat | 5 | 5 | XML parser library; assess dependent processes and input. |
| curl | 2 | 4 | CLI/shared library; verify actual outgoing HTTP handling and vulnerable feature. |
| cups | 3 | 3 | Printing library; check services, dependencies and reachability. |
| sqlite3 | 3 | 3 | Shared library; test database uses MariaDB but SQLite availability does not prove non-applicability. |
| ncurses | 1 | 4 | Terminal libraries; review local tools and affected input. |
| perl | 1 | 4 | Deferred vendor fix; verify execution paths. |
| systemd | 1 | 2 | Libraries, not necessarily a running systemd service; verify affected path. |
| libx11 | 1 | 2 | X11 libraries; assess dependent binaries and inputs. |
| libfontenc | 1 | 1 | Font encoding; assess image/font processing paths. |
| tiff | 1 | 1 | Image parser; assess reachable decoding paths. |
| acl | 1 | 1 | Filesystem ACL library; assess actual calls and privileges. |
| Total | 66 | 118 | Same counts in each candidate; 236 records overall. |

Critical scanner IDs: CVE-2026-6653 (libxml2) and CVE-2026-143060 (linux-libc-dev). Debian tracker for [CVE-2026-6653](https://security-tracker.debian.org/tracker/CVE-2026-6653) marks trixie no-dsa/minor issue; this differs from scanner severity and does not establish safety. [CVE-2026-143060](https://security-tracker.debian.org/tracker/CVE-2026-143060) is a kernel-source advisory; installed headers are not evidence of the host's kernel status. Review the actual host separately. Review every CVE against vendor tracker, exact target/version and execution path; do not auto-accept all records based on grouping. No exceptions approved, no scan entries suppressed.

Development-only controls: disposable loopback fixtures, synthetic content, generated credentials, no DB host port, no production use; runner/browser isolation not a hostile-code sandbox. The three proposed candidate ZIPs do not bundle these images. A narrower release requires explicit maintainer scope approval, not a claim that infrastructure findings have been fixed.

Next: repeat scanning with refreshed advisory DB, inspect vendor fix availability, determine applicability and severity, resolve applicable blocking issues or document justified scope decisions. Keep experimental candidates separate from defaults until verified/adopted.

## 2026-12-08 repeat scan and critical vendor review

The new raw scan artifact [16073572547](https://github.com/joomtheme/JoomCraft/actions/runs/47849622580/artifacts/16073572547) was reopened: same 66 CVEs and 118 records per Joomla candidate, 114 affected + 4 fix_deferred each; no reported fixed version. MariaDB remains zero high/critical. Do not conflate the new successful scanner job with closure.

- CVE-2026-6653: Debian tracker currently lists the installed libxml2 source version 2.12.7+dfsg+really2.9.14-2.1+deb13u3 as vulnerable, with trixie no-dsa/minor issue. Scanner critical severity and vendor urgency differ; no safe stable fix is established. XML parser availability warrants review of actual input paths, no blanket exception.
- CVE-2026-143060: Debian lists trixie security kernel 6.12.121-1 as vulnerable. The finding matches linux-libc-dev headers at that version; this is not the running host kernel or proof that ksmbd is active. Host configuration/version evidence is missing. Keep the finding open pending host review.

Both source references above were checked on 2026-12-08. Remaining high findings still need case-by-case vendor applicability assessment. Do not substitute unstable distribution packages, remove packages merely to suppress scanning or claim risk acceptance from this record. The project release ZIPs do not contain the lab images.

## Evidence boundary — 2026-12-08

Artifact 16073572547 inventory: each linux-libc-dev package lists 1,520 files (934 /usr/include, 584 /usr/lib/linux/uapi, two documentation files), no installed kernel image or module listed. All 30 Linux-source records per image match this package. These 60 records require separate host-kernel review, not automatic closure. https://packages.debian.org/trixie/linux-libc-dev. New smoke probes capture daemon, container and Linux runner kernel versions and compare daemon/container equality. Version evidence alone is not a host-security verdict.

Checked Debian [libxml2](https://security-tracker.debian.org/tracker/source-package/libxml2) and [util-linux](https://security-tracker.debian.org/tracker/source-package/util-linux): seven and four recorded CVEs respectively are open in trixie. CVE-2026-74860 concerns Python SAX bindings; scanned inventories contain no Python or python3-libxml2 package, but untracked bindings have not been excluded. No DSA does not mean not affected. Critical CVE-2026-6653 remains open.

New evidence-only reconciliation queries Debian's official JSON data once in CI, hashes the input and each scan, matches binary/source inventory, compares source versions with dpkg, and retains every high/critical record, including unknown and non-Debian records. Even a resolved/not-affected vendor match remains open pending applicability review. CI verification pending. No scan entry suppressed, no unstable suite substitution.
