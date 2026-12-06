# Documentation

## Intent

A fast, readable technical portal with clear navigation, stable links, code examples and accessible reference content.

## Starter tokens

| Role | Value |
| --- | --- |
| Canvas / surface | #FAFBFC / #FFFFFF |
| Text / muted | #182230 / #4D5E70 |
| Accent / accent text | #1857A8 / #FFFFFF |
| Border / focus | #D2DAE4 / #8A3F00 |
| Body / display | system-ui, sans-serif |
| Code | ui-monospace, SFMono-Regular, Consolas, monospace |
| Body size / leading | 1rem / 1.65 |
| Reading measure | 74ch |
| Space scale (rem) | 0.25, 0.5, 0.75, 1, 1.5, 2, 3 |
| Radius | 0.375rem |

Keep syntax highlighting legible and avoid relying on token colors alone. Use a restrained visual system that prioritizes headings, version context, inline links and examples.

## Native page composition

- Landing page: article or category view with real documentation entry points.
- Documentation detail: article view, heading anchors, contextual menu and optional related module.
- Search: installed search component/module; preserve results, errors and empty states.
- Illustrative module positions: header, navigation, docs-sidebar, toc, footer.

## Responsive and edge cases

Move secondary navigation into an accessible disclosure on small screens without losing keyboard access. Allow code/table regions to scroll independently when necessary; never introduce whole-page overflow. Preserve deep links and menu assignment. Verify long identifiers, version labels, missing headings and content expansion. Never invent supported versions or example test results.
