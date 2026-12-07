# Alpha completion plan — proposed v0.1.0-alpha.1

Date: 2026-12-07. Planning record, not release authorization.

## Objective and scope

Ship a clearly labeled development alpha and an original, evidence-backed Joomla showcase. Avoid expanding to a general-purpose theme marketplace before the initial release. Hallmark inspires the gallery and demonstration approach, not a copied design, theme catalog, asset set or runtime dependency.

Existing baseline: seven draft skills, project-local installer, JoomLint static/browser checks, JoomLab, starter template and notice module fixtures, JoomBench planning, reproducible candidate builds and an exploratory Windows/Codex field trial. See [field report](../agent-validation/field-trials/2026-12-07-windows-codex.md) and [successful CI](https://github.com/joomtheme/JoomCraft/actions/runs/47803135280). These do not establish full client compatibility or general security/accessibility certification.

## Delivery sequence

| Gate | Deliverables | Acceptance |
| --- | --- | --- |
| A — Security and scope audit | Findings register, dependency and license inventory, skill specification and package/installer review, CI trust review, release claim matrix | No unresolved critical/high findings or required failures; exact test scope, limitations and maintainer decisions recorded |
| B — Design library | Editorial, Institutional, Documentation design directions expanded into original native template implementations and synthetic content fixtures | Distinct visual systems, native component output/menu/module positions, local WAM assets, responsive content and reproducible ZIPs |
| C — Showcase validation | JoomLab integration for each demo; screenshots, static and browser reports, independent visual review | Each claimed target actually tested; required checks pass; no fake screenshots or scores; review limitations explicit |
| D — Showcase website | Static public gallery source, English/Turkish installation and limitations, demo pages and evidence links | Preview validated locally/CI; accessible navigation and real links; no live publishing or hosting changes without approval |
| E — Alpha release | Exact candidate revision and checksums, CI evidence, release notes, license notices and installation/removal instructions | All required scoped gates pass; explicit maintainer approval of scope, deferred items, exact tag, release and deployment |

Work proceeds gate by gate. Audit and implementation are separate changes. Keep existing fixtures and tests intact. No calendar deadline is promised.

## Three first showcase entries

Use original layouts and locally hosted assets with recorded rights. Use synthetic editorial articles, service pages and documentation rather than private or fabricated real-world claims.

- **Editorial**: article/category views, long headlines, optional images, featured content, native pagination and navigation.
- **Institutional**: service and information pages, hierarchy and navigation, contact path using actual native behavior or clearly labeled examples. No mock successful form submission.
- **Documentation**: category navigation, article layout, code samples, long content and mobile reading.

Each entry has a native Joomla installable template ZIP and separately documented sample content provisioning in disposable JoomLab only; source, prompt/provenance, desktop/mobile screenshots from actual rendering, static/runtime/browser evidence, license/attribution and known limitations. A template ZIP does not imply that example content is installed automatically. Joomla 5.4.12 / PHP 8.3 and Joomla 6.2.2 / PHP 8.4 with MariaDB 11.4 are the proposed initial image targets; record actual runtime versions and digests before making compatibility claims.

Required showcase checks: package inventory, syntax, native install/activation, real content render, local asset delivery, responsive overflow at the eight existing widths, keyboard focus, axe checks, console/network errors, useful mobile navigation and manual visual review. Exercise upgrade/uninstall if offered; document gaps. Automated accessibility checks do not constitute WCAG certification. Failed required checks block publication of the affected entry.

## Website and hosting

Proposed structure: Home, Showcase, individual demo pages, Skills, Getting started, Documentation, Evidence, GitHub. Start with a static gallery of verified screenshots and evidence; label static previews explicitly. A native live Joomla demo requires a separate controlled Joomla host; GitHub Pages cannot execute PHP or MariaDB. Link live demos only after deployment, maintenance and security are approved. Prefer GitHub Pages for the static gallery as a proposal, not a decision to enable it. A Joomla Türkiye domain/subdomain is a later maintainer decision. No production changes.

Showcase entries must distinguish planned, generated, tested and deployed status. Do not display benchmark rankings without paired trials. Maintain English canonical technical text with Turkish user-facing documentation. Preserve existing branding and GPL v2; do not reuse third-party code or images without verified license and attribution.

## Deferred beyond first alpha

Portfolio, Events and Community designs; expanded theme catalog; component/plugin implementation fixtures; comprehensive client validation and broader compatibility; paired JoomBench experiments and more extensive security/accessibility checks. These remain roadmap tasks, not completed work. Any deferred item required by the final claimed scope must instead be completed before publication. A development-only alpha with narrower claims requires explicit maintainer approval under the [publication checklist](README.md).

## Immediate work

Start Gate A with a read-only audit of the current repository and exact candidate CI evidence. Record findings, proposed remediation and unresolved decisions. Re-run relevant checks after focused changes; avoid requiring the maintainer to reinstall Docker/WSL for routine CI validation. Confirm the monitored security contact, licensing/branding, client scope and hosting choice with the maintainer before release. No release, tag, site deployment or permission change is authorized by this plan.
