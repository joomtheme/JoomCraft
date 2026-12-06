# Review report contract v1

A JoomCritic report supplements JoomLint and JoomLab; it never replaces their results. Use explicit evidence references and a reproducible scope.

Required top-level fields:

- schema_version: 1
- reviewer: model or human label when known, otherwise "unknown"
- independent_review: true, false or null (unknown)
- scope: page/route, revision, locale and available widths; unknown values must be explicit
- automated_outcome: pass, fail, incomplete or not-assessed, copied from applicable original evidence (fail takes priority over incomplete)
- evidence: identifiers for actual screenshots/reports, including viewport where applicable
- missing_evidence: descriptions of limitations
- dimensions: CR-01 through CR-09, each with status and rationale
- findings: list with id, dimension, severity, confidence, evidence_ids, observation, impact, recommendation, verification
- strengths: observations with evidence identifiers
- next_checks: concrete verification steps
- disposition: blocked, changes-recommended, manual-review-required or incomplete

Never mark a report as a release approval. If required automation failed, disposition is blocked. If required automation or visual evidence is missing, use incomplete unless a confirmed blocker takes precedence. A report with no material findings and successful automation still requires human review. Do not publish screenshots containing secrets or personal data.

See [example](example-review.json) for the shape. It is synthetic and deliberately incomplete, not an actual assessment of JoomCraft.
