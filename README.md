# gitlab-enhanced

[![Built with Ona](https://ona.com/build-with-ona.svg)](https://app.ona.com/#https://github.com/Interested-Deving-1896/gitlab-enhanced) [![KDE Eco](https://img.shields.io/badge/KDE%20Eco-certified-brightgreen?logo=kde&logoColor=white&style=flat-square)](https://eco.kde.org/) [![Blue Angel](https://img.shields.io/badge/Blue%20Angel-DE--UZ%20215-0055a4?style=flat-square)](https://www.blauer-engel.de/en/certification/criteria)

<!-- AI:start:what-it-does -->
gitlab-enhanced is a local-first, Incus-native development-platform monorepo. It combines GitLab-oriented packaging and deployment with repository storage, LFS/IPFS integration, developer environments, CI acceleration, and supporting OpenOS tooling. Its purpose is to extend and integrate with upstream GitLab—not to silently replace upstream behavior or imply that every GitLab edition feature is available.
<!-- AI:end:what-it-does -->

## Architecture

<!-- AI:start:architecture -->
The repository is a modular Go monorepo (Go 1.25; Cobra CLI) with infrastructure and integration components around the core application. Its top-level layout includes:

- **`cmd/`, `core/`, `config/`, `store/`, `version/`** — CLI entry point, application logic, configuration, persistence, and build/version metadata.
- **`abstraction/`, `services/`, `utils/`** — shared interfaces, service implementations, and utilities.
- **`deploy/`, `runtime/`, `environments/`, `hosting/`** — deployment, Incus/runtime, developer environment, and hosting integrations.
- **`ipfs/`, `lfs/`, `bandwidth/`, `rewards/`** — storage, content-addressed distribution, bandwidth, and optional rewards-related components.
- **`packaging/`, `tools/`, `scripts/`, `ci/`** — package definitions, operational tools, automation scripts, and CI support.
- **`fsa-api/`, `dep-graph/`, `docs/`** — FSA integration, dependency graph material, and documentation.
- **`vendor/`** — vendored Go dependencies.

The list is a navigation aid, not a complete package inventory. See [docs/architecture.md](docs/architecture.md) for the component model and [docs/upstream-compatibility-audit.md](docs/upstream-compatibility-audit.md) for the current upstream compatibility baseline.
<!-- AI:end:architecture -->

## Install

<!-- Add installation instructions here. This section is yours — the AI will not modify it. -->

```bash
git clone https://github.com/Interested-Deving-1896/gitlab-enhanced.git
cd gitlab-enhanced
```

## Usage

<!-- Add usage examples here. This section is yours — the AI will not modify it. -->

## Configuration

<!-- Document configuration options here. This section is yours — the AI will not modify it. -->

## CI

<!-- AI:start:ci -->
GitHub Actions workflow definitions are maintained under `.github/workflows/`. The `Go CI` workflow checks module integrity, `gofmt`, `go test ./...`, and `go vet ./...` on relevant Go changes.

The GitLab origin now contains the root `.gitlab-ci.yml` merged through MR !22. Its source-head validation pipeline passed; the first post-merge `main` pipeline was blocked immediately by `ci_quota_exceeded`, before a runner or validation job started. GitHub Go CI, Validate Config, and PR Automation passed on the preceding PR head `23e5f96237ceb90028972498c13a2d6e93cd8fd5`. Subsequent README-only cleanup commits are documented in the PR description; the latest branch head is awaiting its own pull-request checks. These results establish separate provider-side validation, not full tree parity or mirror synchronization.

See [docs/upstream-compatibility-audit.md](docs/upstream-compatibility-audit.md) for the observed pipeline state and recommended CI recovery sequence.
<!-- AI:end:ci -->

## Mirror chain

<!-- AI:start:mirror-chain -->
This repo is maintained in [`Interested-Deving-1896/gitlab-enhanced`](https://github.com/Interested-Deving-1896/gitlab-enhanced) and mirrored through:

```
Interested-Deving-1896/gitlab-enhanced  ──►  OpenOS-Project-OSP/gitlab-enhanced  ──►  OpenOS-Project-Ecosystem-OOC/gitlab-enhanced
```

Changes flow downstream automatically via the hourly mirror chain in
[`fork-sync-all`](https://github.com/Interested-Deving-1896/fork-sync-all).
Direct commits to OSP or OOC are detected and opened as PRs back to `Interested-Deving-1896`.
<!-- AI:end:mirror-chain -->

## Contributors

<!-- AI:start:contributors -->
| Contributor | Commits |
|---|---|
| [@Interested-Deving-1896](https://github.com/Interested-Deving-1896) | 191 |
<!-- AI:end:contributors -->

## Origins

<!-- AI:start:origins -->

Imported from the OpenOS-Project GitLab — enhanced GitLab tooling for the OSP infrastructure.

| Origin | Host | Fork in I-D-1896 |
|--------|------|-----------------|
| [openos-project/git-management_deving/gitlab-enhanced](https://gitlab.com/openos-project/git-management_deving/gitlab-enhanced) | GitLab | ✅ |
<!-- AI:end:origins -->

## Resources

<!-- AI:start:resources -->
| File | Description |
|---|---|
| [dep-graph/origins.md](dep-graph/origins.md) | Dependency graph (Markdown table) |
| [docs/architecture.md](docs/architecture.md) | Detailed monorepo architecture |
| [docs/upstream-compatibility-audit.md](docs/upstream-compatibility-audit.md) | Upstream parity baseline and prioritized remediation plan |
<!-- AI:end:resources -->

## Accessibility

<!-- AI:start:accessibility -->
This repo uses automated accessibility auditing via `check-accessibility.yml`.

Checks include: CODEOWNERS ownership coverage, README screen-reader compatibility,
WCAG 2.1 AA HTML compliance, audio overview (espeak-ng), and Braille output (liblouis).

Run the [Check Accessibility](https://github.com/Interested-Deving-1896/gitlab-enhanced/actions/workflows/check-accessibility.yml)
workflow to generate the first report and accessibility artifacts.
See the [W3C Web Content Accessibility Guidelines (WCAG)](https://www.w3.org/WAI/standards-guidelines/wcag/)
for the underlying accessibility reference.
<!-- AI:end:accessibility -->

## License

<!-- AI:start:license -->
[GPL-3.0](LICENSE) © 2026 [Interested-Deving-1896](https://github.com/Interested-Deving-1896)
<!-- AI:end:license -->
