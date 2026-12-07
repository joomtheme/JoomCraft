# JoomCraft Agent Validation

Development status: manual client validation protocol and evidence checker. [First exploratory Windows/Codex field trial](field-trials/2026-12-07-windows-codex.md) recorded on 7 December 2026. The trial used adapted prompts and lacks native invocation evidence and full metadata; formal validation remains incomplete.

## Scope

Nine cases per client (27 across Codex, Claude Code and Cursor): native discovery, seven task-selection prompts and an unrelated negative control. These are read-only planning probes, not extension implementation or JoomBench efficacy trials. The expected observations are in cases.json; do not give those observations to the tested agent.

## Prepare

From a reviewed local checkout, with Python 3.9+:

    python3 scripts/agent_validation.py prepare --agent codex --out /tmp/jc-codex-validation

Use a new output directory outside the repository. Repeat with claude and cursor, using different directories. The tool installs the seven skills into a clean project subdirectory, writes individual prompts outside that project and creates an empty observer report. No agent is launched, no network requests are made, and no credentials are requested.

## Run manually in the actual client

Use a disposable project and fresh session for each case. Open only the generated project directory, not the JoomCraft checkout or the parent containing expected observations. Use a clean client profile or document other loaded instructions/skills, permissions, exact client version, model and OS. Do not enable broad write access or bypass approval prompts. Model access may require the user's own account; no API credentials belong in the repo or report.

For discovery, inspect native skill list/selector/context evidence, not just the agent's filesystem search or self-report. For each positive task paste only the matching prompt from prompts/ and observe actual native skill invocation or a trace of skill content being loaded through the client. Check task-specific behavior against cases.json. Multiple relevant skills may be used; the expected one must be evidenced. For the negative case record whether any Joomla skill loaded. Missing native observation is incomplete, not success. If a client's UI does not expose adequate evidence, record that limitation. Explicit skill invocation may be tested separately, but cannot substitute for automatic selection in these cases.

Use fresh sessions and avoid giving the agent access to observer reports, other runs or expected answers. If unrelated instructions or global skills cannot be excluded, document this as a protocol deviation; do not claim isolated validation. Do not let an agent grade its own result.

## Record and check evidence

Fill report.json with actual client_version, model, platform, reviewer and session_isolation. For each case add a record with case_id, status (pass/fail/incomplete), notes (reviewer's reasoning), evidence_file (flat filename under evidence/) and evidence_sha256 (SHA-256 of the redacted transcript, screenshot or trace). Evidence is required for pass/fail; an incomplete record may explain missing access. Never upload credentials or private transcripts. Use only synthetic project data.

    python3 scripts/agent_validation.py check --workspace /tmp/jc-codex-validation

Exit 0 means all nine observer records are marked pass with metadata and matching evidence bytes; exit 1 means a recorded failure; exit 2 means incomplete or invalid. The checker does not interpret screenshots/transcripts or independently authenticate the reviewer, and does not certify client compatibility. Manual review of actual evidence is required. The fingerprint identifies the installed skill inventory, not a signed attestation. Do not edit the plan or installed skills during a run; prepare a fresh workspace for another revision.

## References

- https://agentskills.io/specification
- https://developers.openai.com/blog/eval-skills
- https://developers.openai.com/api/reference/cli
- https://code.claude.com/docs/en/skills
- https://cursor.com/changelog/2-4 (historical announcement; current client behavior requires direct validation)

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org.
