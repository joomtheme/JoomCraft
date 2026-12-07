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
