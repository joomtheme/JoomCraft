# Native Joomla content mapping

Use the installed CMS version and extension's actual view and layout names. The mappings below are conceptual, not a guaranteed file path contract.

| Design area | Preferred Joomla source |
| --- | --- |
| Header/navigation | Menu module, template positions, menu assignments |
| Main content | Component output for the active menu item |
| Editorial landing page | Featured/category blog views and configured article modules |
| Article detail | Article view, fields, metadata and content plugin output as appropriate |
| Contextual navigation | Menu or related-content modules |
| Footer | Configured modules and template structure |
| Forms and feedback | Native extension form rendering, validation and system messages |
| Site identity | Template style parameters or site configuration where appropriate |

## Integration constraints

- Keep navigation URLs, pagination, article metadata, content plugin behavior and access restrictions intact. Never fetch restricted data directly to make a layout easier.
- Render optional module regions only when appropriate; do not leave empty decorative containers. Document new positions in the template manifest and test menu assignments.
- Retain form tokens, field names, labels, error messages and required behavior in overrides. Do not duplicate component logic inside a presentation layer.
- Preserve language strings, directionality and long text. Test different content states and access roles.
- Inspect the installed template and exact upstream release before overriding. Track upstream changes; do not blindly copy old overrides.
- Use Joomla Web Asset Manager for CSS/JS; avoid duplicate framework loading and broad styles that break extension output.

## Primary references

- https://manual.joomla.org/versions/
- https://manual.joomla.org/docs/5.4/general-concepts/layouts/
- https://manual.joomla.org/docs/5.4/general-concepts/web-asset-manager/
- https://manual.joomla.org/docs/5.4/building-extensions/templates/template-details-file/
- https://manual.joomla.org/docs/5.4/building-extensions/modules/module-development-tutorial/step2-tmpl-file/

Select the equivalent documentation for the exact target release. These links are starting points, not compatibility proof.
