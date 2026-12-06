# Editorial

## Intent

A content-first publication with strong typographic rhythm, editorial photography when supplied, and visible distinctions between lead, secondary and recent stories.

## Starter tokens

| Role | Value |
| --- | --- |
| Canvas / surface | #F8F6F1 / #FFFFFF |
| Text / muted | #17201D / #52605A |
| Accent / accent text | #8B2D24 / #FFFFFF |
| Border / focus | #D8D4CB / #005FCC |
| Body / display | system-ui, sans-serif / Georgia, serif |
| Body size / leading | 1rem / 1.65 |
| Article measure | 68ch |
| Space scale (rem) | 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4 |
| Radius | 0.25rem |

Use editorial headings, whitespace and fine rules. Use images only when relevant and available; avoid generic stock filler. Validate actual text, border and focus contrast by usage.

## Native page composition

- Home: featured or category blog as the main component; article modules for genuinely distinct secondary stories.
- Category: lead item and article list/grid, meaningful category heading and native pagination.
- Article: readable single-column body, metadata, fields, media captions and optional related content.
- Illustrative module positions: header, navigation, lead, sidebar, footer.

## Responsive and edge cases

Collapse secondary columns before compromising reading width. Allow titles to wrap without fixed height or clipping. Missing imagery must not leave blank aspect-ratio boxes; preserve article order and access rules. Test Turkish and English text, RTL if supported, absent modules and long unbroken terms.

No fake author, date, readership, image credits or related articles.
