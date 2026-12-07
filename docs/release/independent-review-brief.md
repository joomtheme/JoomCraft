# Independent JoomCritic review request

Status: pending. The implementation assistant must not be the independent reviewer. Use a separate reviewer (human or vision-capable agent) with no authoring role. No secrets or private-site data.

Evidence: [successful showcase CI 47845212543](https://github.com/joomtheme/JoomCraft/actions/runs/47845212543), six named runtime artifacts for the three designs on both targets; [gallery CI 47847074853](https://github.com/joomtheme/JoomCraft/actions/runs/47847074853). Review actual 1440/375 homepage and article screenshots and matching reports; record artifact name, revision, page, viewport and locale. Gallery is a static preview, not a native Joomla route. Repeat against updated evidence if source or browser changes.

Apply the [rubric](../../skills/joomla-critic/references/rubric.md) and [report contract](../../skills/joomla-critic/references/report-contract.md). Assess CR-01 through CR-09, separate measured results from visual judgment, describe specific evidence regions, prioritize real issues, and mark missing states not assessed. Do not rely on implementation assistant's conclusions, invent scores, or infer security from appearance. Review English and Turkish gallery navigation too; note synthetic English Joomla content. Include reviewer identity and independence, scope, findings, strengths and required follow-up. A pass is not release authorization.

Record independent results as a separate report with the exact evidence revision. No public deployment or source changes are authorized by this review request.
