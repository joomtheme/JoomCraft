# Third-party and publication review

Date: 2026-12-07. Development-only tools are not included in the three candidate ZIPs. This inventory is a preliminary license review, not a complete transitive license clearance or legal opinion.

| Dependency | Source and license reviewed | Scope |
| --- | --- | --- |
| [Playwright Python 1.57.0](https://github.com/microsoft/playwright-python/blob/v1.57.0/LICENSE) | Apache-2.0 | Browser test environment |
| [axe-core 4.14.1](https://github.com/dequelabs/axe-core/blob/v4.14.1/LICENSE) | MPL-2.0 | Browser test environment |
| [greenlet 3.5.6](https://github.com/python-greenlet/greenlet/blob/3.5.6/LICENSE) | MIT with separately licensed Stackless/Python-derived portions | Python browser dependency |
| [pyee 13.0.1](https://github.com/jfhbrook/pyee/blob/v13.0.1/LICENSE) | MIT | Python browser dependency |
| [typing-extensions 4.16.0](https://github.com/python/typing_extensions/blob/4.16.0/LICENSE) | Python license text | Python browser dependency |
| [checkout](https://github.com/actions/checkout/blob/11d5960a326750d5838078e36cf38b85af677262/LICENSE) | MIT | CI |
| [upload-artifact](https://github.com/actions/upload-artifact/blob/ea165f8d65b6e75b540449e92b4886f43607fa02/LICENSE) | MIT | CI |
| [Agent Skills reference validator](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/LICENSE) | Apache-2.0 | Separate CI checkout; no vendoring |
| [Trivy 0.77.0](https://github.com/aquasecurity/trivy/blob/v0.77.0/LICENSE) | Apache-2.0 | Separate CI advisory review |
| [Hallmark](https://github.com/nutlope/hallmark/blob/main/LICENSE) | MIT | Inspiration only; no dependency intended |

The root project license is GNU GPL version 2. Do not incorporate third-party source or assets into GPL v2 distributions without verifying compatibility and preserving notices. The browser binary, container OS packages, validator's Python dependencies and action bundles have additional licenses and need full inventory/notice review before any redistribution. This inventory does not grant permission to bundle them. Preserve the original repository license.

Joomla! name and logo are trademarks of Open Source Matters, Inc.; consult https://tm.joomla.org/trademark-policy and https://trademark.joomla.org/joomla-name-and-logo-use.html. Current documentation states no official endorsement. Confirm the actual scope of any necessary permission and trademark disclaimer with the maintainer before public branding/deployment. No trademark authorization is inferred from project ownership. Do not copy Hallmark layouts/assets as a substitute for original showcase designs.

## Publication decision

The remaining publication blockers are: new CI at the exact pinned runtime baseline, dependency scan completion and triage (including browser advisories and transitive coverage), client-scope decision, malformed-input/lifecycle coverage or documented authorized deferral, monitored security contact, trademark/branding review and maintainer approval of exact tag/release. No automatic publishing or live site deployment. The static showcase can be planned independently, but release remains on hold until the approved scope's gates pass.

## Node runtime remediation — 2026-12-08

Canonical upstream release metadata, README, action.yml and LICENSE reviewed. checkout v7.0.1 ([3d3c42e](https://github.com/actions/checkout/commit/3d3c42e5aac5ba805825da76410c181273ba90b1)) and upload-artifact v7.0.2 ([cf430e0](https://github.com/actions/upload-artifact/commit/cf430e030ddbb5b0abf93d22962f4752f3646cd9)) use Node 24 and MIT. Existing inputs, read-only permissions, unique artifact names and persist-credentials:false retained. checkout requires runner >=2.327.1. GHES not claimed. Source configuration updated; new CI required. No comprehensive transitive dependency security guarantee.
