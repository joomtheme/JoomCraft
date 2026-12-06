# Override guidance

Inspect the exact installed layout and its input contract. Use the relevant html/<component>/<view>/ or html/<module>/ override path; layout-library overrides differ. Preserve routing, access restrictions, form tokens, labels, errors, pagination, metadata and content plugin output. Do not move data fetching or authorization into presentation. Escape raw text and attributes in context, preserving intentional trusted rendered HTML. Record upstream release/path, review diffs on upgrades and test original and overridden routes. Prefer scoped CSS if markup changes are unnecessary.

Reference: https://manual.joomla.org/docs/5.4/general-concepts/layouts/
