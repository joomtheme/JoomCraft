# Core quality checklist

Manual review criteria; not an implemented automated scanner.

| ID | Criterion | Required evidence when applicable |
| --- | --- | --- |
| CORE-001 | Target versions identified | Runtime or package evidence; explicit unknowns |
| CORE-002 | Native supported APIs | Versioned manual or installed source |
| CORE-003 | No core modifications | Changed path review |
| CORE-004 | Extension packaging consistent | Manifest and archive file inventory |
| CORE-005 | Dependencies and assets registered | Provider/asset registration review and runtime checks |
| SEC-001 | Input validation | Allowed types, values and rejected inputs |
| SEC-002 | Contextual output escaping | Rendering review and hostile input fixture |
| SEC-003 | Safe database queries | Bound values and allowlisted dynamic identifiers |
| SEC-004 | Server-side ACL | Allowed and denied user-role tests |
| SEC-005 | CSRF protection | Missing/invalid token tests for applicable requests |
| I18N-001 | Language resources consistent | Key inventory and rendered locale checks |
| TEST-001 | PHP syntax valid | Command, exit status and files covered |
| TEST-002 | Installation and upgrade work | Isolated test results for claimed versions |
| TEST-003 | No unverified native-support claim | Compatibility-plugin state and results |

Use pass, fail, skip, error or not-applicable per check, with evidence and a reason for every skip/not-applicable. Required skipped checks block a verified release claim; confirmed high/critical security findings, package failures and required runtime failures block release. Do not average away blocking failures.

Review applicable additional concerns such as file uploads, SSRF, secret handling, deserialization, privacy, rate limits and dependencies. This list is not exhaustive.
