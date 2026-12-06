# JoomBench — The AI Benchmark Engine

**Don't claim superiority. Prove it.**

JoomCraft's paired benchmark planning and result aggregation toolkit. Development status: no real agent trials or comparative results yet. Python 3.9+; standard library only. No API calls, agent execution, paid usage or automatic grading.

## Experimental protocol

Compare the same agent/model, task prompt, exact starting fixture, environment, tool permissions and token/time/tool-call budgets in two independent fresh sessions:

- baseline: no JoomCraft skills, AGENTS.md, examples, previous outputs or skill-derived instructions.
- joomcraft: the exact registered JoomCraft skill revision available; no extra task hints or extra budget.

Only skill availability changes in this initial experiment. Both arms have access to the same general Joomla documentation and evaluation tools under identical rules. Do not expose hidden acceptance checks or the other arm's outputs to either generator. Freeze the model ID/config, agent harness revision, environment and fixture hashes, skill revision, evaluator revision, prompts and budget before running. Record decoding settings, tool versions, network policy, accounting method and all deviations in the referenced evidence. The plan is hashed, not authenticated.

Counterbalance arm execution order per task with a seeded starting order; alternate across repetitions and shuffle pairs. Do not retry only failures or selectively report successful runs. Record failures, skipped tests, infrastructure errors and budget exhaustion; missing data is not a pass. Keep generators, graders and test fixtures separate. Run untrusted generated code only in disposable restricted environments, with no production credentials.

The default pilot is three tasks x five pairs = 15 paired comparisons / 30 agent runs. This is a feasibility pilot, not a powered superiority study. Additional models or environment configurations require separate plans; do not pool them without a predeclared analysis.

## Tasks and evaluation

The draft catalog contains editorial, institutional and documentation template tasks. Actual starting fixtures, frozen acceptance checks and an execution harness must be prepared before running real trials. The catalog does not itself supply these artifacts. Apply equal task-specific acceptance checks and native Joomla behavior tests to both arms; record exact route and viewport coverage.

Required gates: static, runtime, browser, acceptance, security_review and budget. Use JoomLint/JoomLab outputs where appropriate; their current homepage-only coverage is insufficient for all task requirements. Security review is evidence-based, not a guarantee. All required gates and measured budget constraints must pass for trial success. Missing measurements make a would-be pass incomplete; measured overruns count as failure. Do not promote a static pass to runtime pass.

Use blinded, independent JoomCritic reviewers on identical screenshot coverage and a frozen rubric where possible. Remove arm labels and disclose any unblinding. Keep qualitative design findings separate from technical pass rates; no composite aesthetic score or statistically calibrated effect claim. Include reviewer disagreement and missing visual evidence.

## CLI

Create a real config JSON with fields model, harness_revision, environment_sha256, skills_revision, fixture_sha256, evaluator_revision and budget (max_tokens, max_seconds, max_tool_calls). SHA-256 fields require 64 lowercase hexadecimal characters. Record actual identities; do not use placeholders for a live study.

    python3 benchmarks/joombench.py plan --config config.json --repeats 5 --seed 42 --out plan.json
    python3 benchmarks/joombench.py summarize --plan plan.json --results results.json --out summary.json

Use new output filenames. The plan contains the full identical prompt, its canonical JSON hash, both arms and execution order for every pair. The config and plan hashes identify data; the tool cannot verify that external runs actually honored them.

Results JSON: schema_version=1, plan_id copied from the plan, runs array. Each run requires pair_id, arm (baseline or joomcraft), artifact (reference to actual evidence), gates (all six gate names, each with status pass/fail/incomplete and nonempty evidence string), seconds, tokens and tool_calls (nonnegative measurements; unknown is null or omitted). A run with no output should still be recorded with appropriate failure/incomplete evidence. Use actual measured values including overruns. Do not include credentials or private data.

The summarizer reports pass/fail/incomplete/missing counts, pass rate using all planned runs in each arm as denominator, percentage-point difference (JoomCraft minus baseline), paired outcomes, per-task counts and paired median resource differences for resolved pairs with both measurements. It does not estimate statistical significance. Exit 0 means a plan was written or all pairs resolved (not that JoomCraft won); exit 2 means invalid input or unresolved pairs. Publish the plan, raw evidence, exclusions/deviations, and summary together.

## Tests

    python3 -m unittest discover -s benchmarks -v

Synthetic records in unit tests test arithmetic and validation only. They are not benchmark evidence.

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org.
