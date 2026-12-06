---
name: joomla-design
description: Design, redesign and review distinctive Joomla websites, templates, layouts and extension interfaces with native CMS content, responsive typography, accessibility and evidence-based visual quality checks. Use for Joomla frontend design, UI UX, design systems, category blogs, article views, menus, modules, template overrides or visual audits.
metadata:
  author: "Joomla! Türkiye"
  version: "0.1.0-draft"
---

# Joomla Design

Build Joomla. Not AI Slop.

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org

Draft skill; no verified agent or Joomla runtime compatibility yet.

## 1. Detect

Identify the target Joomla release, active template/style, page types, audience, content model, brand assets, languages, existing CSS and module positions. Inspect representative pages and existing visual references where available. Distinguish redesign, new design and audit-only tasks. In audit-only mode, do not edit files.

Respect explicit brand requirements. If content or visual evidence is unavailable, record assumptions and avoid inventing brand claims, user reviews or production data.

## 2. Plan

Write a concise design brief: audience, primary action, visual concept, typographic hierarchy, palette, layout rhythm and mapping to Joomla content. Choose or adapt one of the [design directions](references/design-directions.md); never force a preset onto an established brand.

For each page type identify the component output, menu item, modules, override needs and empty/long/multilingual content cases. Read [native content mapping](references/native-content.md). For implementation consult the target-version Joomla manual; use joomla-core when available.

## 3. Craft

- Establish a coherent type scale, spacing scale, color roles and content widths; expose reusable CSS custom properties.
- Create hierarchy with layout, typography and contrast before adding decoration. See [anti-slop principles](references/anti-slop.md).
- Keep real content, links, navigation, pagination, permissions, forms, messages and localization functional. Do not replace CMS data with static mockups in production code.
- Use template overrides or alternative layouts when justified. Scope CSS to the intended template/view, use logical properties where appropriate, and load assets through Joomla Web Asset Manager. Do not modify CMS core.
- Preserve keyboard operation, visible focus, semantic landmarks, accessible names and meaningful image alternatives. Prefer reduced-motion-friendly interactions.
- Use responsive layouts based on content; test text expansion, missing images, optional modules, empty lists and narrow viewports.

## 4. Validate

Follow [design quality gates](references/quality-gates.md). Inspect actual browser rendering at representative widths when authorized and available. Capture screenshots and record page, viewport, tool and evidence. Test keyboard navigation, zoom, long content and relevant Joomla menu/module assignments. If no browser or runtime is available, mark checks skipped; static CSS review is not a visual test.

Review the design against the brief and fix high-impact issues before cosmetic refinements. Preserve behavior during revisions. Do not claim WCAG conformance from automated checks alone.

## 5. Deliver

Report selected design direction and why it fits, changed files, native content mapping, screenshots if actually captured, checks passed/failed/skipped, and outstanding risks. For audit-only requests, return findings with severity, evidence and proposed fixes without changing the project.
