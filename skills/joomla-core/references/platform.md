# Platform references

Initial intended targets: Joomla 5.4 and 6.x. No verified runtime matrix yet. Select the exact major/minor documentation and tagged CMS source for the installed version. Do not use the upcoming documentation as evidence that an API exists in a released version.

## Source selection

| Task | Primary source |
| --- | --- |
| Choose versioned manual | https://manual.joomla.org/versions/ |
| Joomla 5.4 runtime requirements | https://manual.joomla.org/docs/5.4/get-started/technical-requirements/ |
| API signatures | https://api.joomla.org/ |
| Exact implementation | https://github.com/joomla/joomla-cms (select release tag) |
| 5.4 to 6.0 migration | https://manual.joomla.org/migrations/54-60/ |
| Compatibility plugin behavior | https://manual.joomla.org/migrations/54-60/compat-plugin/ |
| Joomla 5.4 Web Asset Manager | https://manual.joomla.org/docs/5.4/general-concepts/web-asset-manager/ |
| Joomla 5.4 compatibility policy | https://manual.joomla.org/docs/5.4/development-strategy/backward-compatibility-policy/ |

The version index links to the appropriate manual for other releases. Within it, consult the extension-specific guide, security documentation, dependency injection, database, routing and asset management chapters as needed.

## Version contract

Record exact CMS, PHP, database engine/version, client and compatibility-plugin state. Compare the installed release's API and migration notes, including deprecated and removed methods. A successful lint check is not evidence of runtime compatibility. When supporting multiple releases, verify each separately. If a reference cannot be accessed, state that limitation and consult installed source when possible.

Do not copy upstream source into this repository without license review and attribution.
