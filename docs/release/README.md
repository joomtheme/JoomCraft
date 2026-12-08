# Release engineering

Proposed first version: v0.1.0-alpha.1. This is a release candidate workflow, not approval to publish.

## Build candidates

Use a reviewed Git checkout with clean tracked files, Python 3.9+ and Git. From repository root:

    python3 scripts/release.py --version 0.1.0-alpha.1 --out /tmp/joomcraft-candidate

Choose an output directory that does not exist. Three ZIPs are built from the tracked skill inventory and existing fixture builders; a provenance JSON records the commit and package hashes. SHA256SUMS covers the ZIPs and provenance file. On GNU systems:

    cd /tmp/joomcraft-candidate
    sha256sum -c SHA256SUMS

Checksums detect corruption, not publisher authenticity. No cryptographic signing is implemented. Repeated builds from the same revision and Python/zlib environment should match byte-for-byte; CI checks this. Cross-toolchain ZIP byte identity is not promised. Untracked files outside skill directories are excluded; extra untracked files within the skill inventory and tracked modifications are rejected. Do not run concurrently with checkout changes.

CI prepares downloadable candidate artifacts only after static, Windows installer and both integration jobs succeed. The three showcase ZIPs are separately built/tested review-only artifacts. See the [final audit](final-quality-audit.md) and [residual risk register](residual-image-risk.md) for verified historical checksums and open gates. It does not create a GitHub release, tag or deployment. The version in candidate filenames identifies the proposed distribution, not a changed Joomla extension manifest version.

## Publication checklist (maintainer approval required)

- [ ] Review exact candidate commit and complete CI results, including candidate archive reproducibility and extracted installer smoke tests.
- [ ] Verify actual agent discovery/invocation on claimed clients, or narrow claims and explicitly approve a development-only scope.
- [ ] Review full skill format, local reference paths, installer and package safety.
- [ ] Complete security/dependency review; resolve critical/high findings and required failures.
- [ ] Confirm license/third-party notices, trademark/branding wording and monitored security contact.
- [ ] Review Joomla/PHP/database and browser evidence; record actual versions, digests and tested scope. Do not claim general compatibility.
- [ ] Confirm installation/removal instructions, limitations, changelog and package checksums.
- [ ] Approve exact version, tag and release notes; explicitly authorize publication.

For a public alpha, the maintainer must define and approve any narrowed scope and deferred tests. Required checks within that scope cannot be skipped. No comparative AI claims until real JoomBench trials exist. Do not automatically publish a green CI run.

Developer: Joomla! Türkiye — https://joomlatr.org — info@joomlatr.org.
