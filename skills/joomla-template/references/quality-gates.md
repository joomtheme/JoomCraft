# Template quality gates

Manual criteria, not an automated scanner.

| ID | Check | Evidence |
| --- | --- | --- |
| TPL-001 | Manifest and identity | XML parse and installed element |
| TPL-002 | Declared paths and media | Archive inventory and installed paths |
| TPL-003 | PHP syntax | php -l |
| TPL-004 | Asset registration and URL | JSON and HTTP/console checks |
| TPL-005 | Native document output | Rendered component and messages |
| TPL-006 | Module positions | Populated and empty region checks |
| TPL-007 | Localization and RTL | Language and rendered pages |
| TPL-008 | Override behavior | Upstream diff and runtime |
| TPL-009 | Responsive accessibility | Browser and keyboard checks |
| TPL-010 | Safe ZIP | Archive inventory |
| TPL-011 | Installation and assignment | Disposable Joomla install log |
| TPL-012 | Lifecycle and alternate layouts | Update/uninstall/error/offline tests |

Record pass/fail/skip/error/not-applicable and evidence. Required skipped checks, failed installation, syntax/package failures and confirmed serious security issues block verified releases.
