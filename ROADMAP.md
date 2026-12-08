# Roadmap

Draft scope; dates and versions are planning targets, not commitments.

## Phase 0 — Foundation

- [x] Project name, slogan and developer identity
- [x] Initial project documentation
- [ ] Confirm license and trademark/branding requirements
- [ ] Review upstream projects and record reuse versus independent implementation decisions
- [x] Define pinned Joomla/PHP/database test matrix (fixture-specific; security review remains open)

## Phase 1 — v0.1 / Skills MVP

- [x] Draft joomla-core SKILL.md and references
- [x] Draft joomla-design SKILL.md and references
- [x] Draft joomla-template SKILL.md and references
- [x] Implement project-local skill installer with frontmatter subset checks, dry-run, status and safe uninstall
- [x] Add installer unit tests and CI wiring
- [x] Verify installer unit tests in CI (run 47652669723)
- [x] Verify seven skills with upstream reference validator and local Markdown link gate (run 47836918246; semantic/client verification remains pending)
- [x] Implement agent validation workspaces, nine-case catalog and observer evidence checker
- [x] Add synthetic validation tests and wire them into CI
- [ ] Verify validation protocol tests in CI
- [x] Record exploratory Windows/Codex installer and skill discovery/task behavior ([field trial](docs/agent-validation/field-trials/2026-12-07-windows-codex.md)); agent self-report, native traces pending
- [ ] Complete exact client protocol with native discovery/invocation evidence for Codex, Claude Code and Cursor
- [x] Add native Joomla template fixture source and ZIP builder
- [x] Execute ZIP builder and PHP syntax checks in first static CI run
- [ ] Add one override fixture
- [x] Draft three initial design systems (editorial, institutional, documentation)
- [x] Validate three initial design systems in native Joomla fixtures (CI 47849621728; manual review pending)
- [x] Demonstrate native featured articles, menu routes and module positions (CI 47849621728)
- [ ] Publish tested installation instructions and known limitations

Exit gate: reproducible template install/render on every claimed target; agent output can be compared with a baseline.

## Phase 2 — v0.2 / JoomLint

- [x] Define initial static check report schema and severity model
- [x] Implement static template manifest, path, asset JSON and PHP syntax checks
- [ ] Integrate version-aware API checks
- [x] Implement browser screenshot, overflow, first-Tab, console/network and axe checks
- [x] Add positive/negative browser fixtures and JoomLab CI wiring
- [x] Verify browser fixtures and Joomla 5.4.12 / 6.2.2 homepage audits (run 47650577885; eight viewports each)
- [x] Draft JoomCritic review skill, rubric and report contract
- [ ] Exercise JoomCritic with an independent vision-capable agent and actual screenshots
- [ ] Add full keyboard, zoom and real-content checks
- [x] Report static failures, errors and skipped checks in text and JSON
- [x] Add and locally run 10 temporary fixture tests
- [x] Add JoomLab Docker Compose and fixture smoke runner
- [x] Add GitHub Actions static and Joomla 5/6 integration workflows
- [x] Verify first static CI and packaged starter scan (run 47648893863)
- [x] Resolve fixture installation/asset failures; first full CI passed ([run 47650577885](https://github.com/joomtheme/JoomCraft/actions/runs/47650577885))
- [x] Verify immutable image digests and actual runtime versions (run 47836918246; security findings remain open)

Exit gate: required checks run reproducibly and known blocking defects are detected.

## Phase 3 — v0.3+ / Extension skills

- [x] Draft JoomForge component, module and plugin skills
- [x] Add notice module source, ZIP builder and fixture-specific static validation
- [x] Wire module install, configured/default output, escaping and publication checks into JoomLab CI
- [x] Verify module fixture static and runtime checks on both targets (run 47652283574)
- [ ] Add component and plugin implementation fixtures
- [ ] ACL, multilingual behavior and security fixtures
- [x] Observe generated module install, upgrade, defect regression and uninstall in a manual Joomla 6.2.2 image trial (see field report above)
- [ ] Automate install, upgrade and uninstall lifecycle checks across claimed targets

## Alpha completion and showcase

See the [alpha completion plan](docs/release/alpha-completion-plan.md) for ordered delivery gates and proposed scope.

- [ ] Complete security, dependency, skill format and release scope audit
- [x] Implement initial original Editorial, Institutional and Documentation native template sources and synthetic sample content fixture (CI 47845212543 passed)
- [x] Validate initial showcase fixtures on both targets with screenshots and automated evidence (CI 47845212543; independent visual review and expanded coverage pending)
- [x] Implement bilingual review-only static showcase and installation documentation (all 16 pages passed in CI 47849621966; refreshed evidence requires new CI)
- [ ] Obtain hosting/deployment and narrowed alpha scope approval; publish only after required gates pass

Portfolio, Events and Community designs are deferred beyond the first alpha.

## Release engineering — proposed v0.1.0-alpha.1

- [x] Add changelog, security reporting policy and release checklist
- [x] Implement candidate skills, template and module ZIP packaging with checksums and commit provenance
- [x] Add CI candidate job after static and Joomla integration gates
- [x] Verify reproducibility and extracted installer smoke tests in candidate CI (run 47653081025)
- [ ] Complete security, licensing/branding, client verification and maintainer release review
- [ ] Obtain explicit approval to create a tag and publish the first alpha

## Phase 4 — Public beta and v1.0

- [x] Add JoomBench paired planning, draft task catalog and descriptive aggregation CLI
- [x] Add synthetic unit tests and wire them into CI
- [x] Verify JoomBench unit tests in CI (run 47651751439)
- [ ] Freeze starting fixtures, hidden acceptance tests and agent execution harness
- [ ] Run blinded JoomCritic reviews on matching visual evidence

- [ ] Run paired skill-on/skill-off benchmarks on identical tasks, models and budgets, with multiple runs
- [ ] Publish prompts, environment, sample sizes, failures and scoring rules
- [ ] Review results with community contributors
- [ ] Publish documentation and supported compatibility matrix
- [ ] Release after security, installation and required test gates pass

No benchmark results exist yet. The initial showcase scope is proposed in the alpha completion plan; a Joomla Türkiye production template or deployment remains subject to separate maintainer approval and testing.
