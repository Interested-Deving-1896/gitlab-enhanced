# Upstream GitLab compatibility audit

**Audit date:** 2026-11-29  
**Scope:** GitLab upstream feature baseline, the GitHub development repository, and the connected GitLab origin project.  
**Mode:** Repository inspection and review-branch remediation. No production deployment, secret access, privileged runner execution, or merge was performed.

## Executive summary

gitlab-enhanced is a substantial local-first development-platform monorepo, not merely a thin wrapper around GitLab. The inspected GitLab origin describes a Go 1.25/Cobra application with Incus deployment/runtime, developer environments, LFS/IPFS storage, packaging, CI acceleration, and OpenOS/FSA integration.

The immediate problem is not a lack of ambitious feature ideas. It is the absence of a verifiable upstream-compatibility and release-validation process. The project documentation overstates or misdescribes parts of the current repository layout, and the inspected GitLab origin has no configured GitLab CI file or active recent pipeline evidence. The enumerated GitHub Actions workflows also lacked a Go-specific build/test/vet workflow. A least-privilege Go validation workflow and a GitLab CI configuration have now been added on the review branch. The Go CI run completed successfully: module verification, Go tests, and `go vet` passed in module mode. Formatting drift remains visible as a non-blocking warning. The inherited `Validate Config` workflow also proved over-generalized for this repository: it attempted to validate missing FSA-specific config files and scripts, and a missing `tests/` directory. A file-presence gate has been added so validators only run when their inputs exist; that final workflow revision still needs a fresh run.

## Repositories and observed state

| Surface | Observation |
|---|---|
| GitHub development repository | `Interested-Deving-1896/gitlab-enhanced`; latest commit returned by the connected GitHub integration was `e5cfe59a` on 2026-11-24. |
| GitLab origin | [openos-project/git-management_deving/gitlab-enhanced](https://gitlab.com/openos-project/git-management_deving/gitlab-enhanced), project ID 81560812, default branch `main`. |
| GitLab origin activity | Last project activity reported 2026-11-23; latest inspected `main` commit is `ca8b6c77` dated 2026-11-22. |
| GitLab origin CI configuration | Project `ci_config_path` is empty; root `.gitlab-ci.yml` returned 404 on `main`. A root pipeline has been proposed in GitLab [MR !22](https://gitlab.com/openos-project/git-management_deving/gitlab-enhanced/-/merge_requests/22). |
| GitLab origin pipelines | Before this audit, the latest historical pipeline was #151 (failed, 2026-05-25). New MR pipeline #153 for !22 was created but immediately failed with `ci_quota_exceeded`; the job never started, so GitLab has not yet validated the new configuration or source tree. |
| GitHub Actions | The workflow directory contains repository automation, accessibility, SBOM, mirroring, token health, and other workflows, but no Go-specific build/test/vet workflow was found in the inspected list. A new `.github/workflows/go-ci.yml` now runs module verification, formatting, tests, and vet on relevant changes. |
| Project storage | GitLab reported about 105 MB of job artifacts versus about 13.9 MB of repository data. Artifact retention and cleanup deserve review. |
| GitLab project settings | Shared runners enabled; job-token scope restriction disabled; pipeline variable override minimum role is Developer; fork pipelines may run in the parent project; merge is not configured to require a successful pipeline. Review these settings against the trust model. |

The GitHub and GitLab heads are close in time but were not proven to be the same commit. Do not assume the mirror is synchronized solely because both repositories are active. A full ancestry/content comparison is a separate required check.

## Repository architecture and documentation drift

The root README described a much smaller tree (`core/`, `config/`, `ipfs/dwarfs-pin/`, `store/`, `scripts/`, `docs/`, `ci/`) than the actual GitLab origin tree. The inspected root contains additional major areas including `abstraction/`, `bandwidth/`, `deploy/`, `environments/`, `fsa-api/`, `hosting/`, `lfs/`, `packaging/`, `rewards/`, `runtime/`, `services/`, `tools/`, `utils/`, `vendor/`, and `version/`.

The detailed `docs/architecture.md` is a better description of the system's local-first, Incus-oriented platform model. The README should remain a short navigation layer and link to that architecture document rather than maintain a stale pseudo-tree.

The module path in `go.mod` remains `gitlab.com/openos-project/git-management_deving/gitlab-enhanced`. This may be intentional because it is the imported origin's canonical Go module path. Do not mass-rewrite it without checking import paths, release consumers, and compatibility policy.

## Upstream GitLab baseline

As of the audit date, the current upstream release is **GitLab 19.6** (released 2026-11-19). The compatibility process should track release notes, API changes, deprecations, edition/tier availability, and self-managed constraints—not simply copy every upstream feature into this project.

High-value upstream capabilities to map explicitly:

1. **CI/CD components and typed inputs** — reusable, versioned pipeline components and validated inputs should be preferred over opaque pipeline-variable contracts where supported.
2. **Packages and registries** — map Container Registry, package registries, Terraform modules, dependency proxy/virtual registry, and artifact flows to this project's packaging and storage adapters.
3. **Security and compliance** — map dependency/container scanning, SBOM generation, secret detection, vulnerability workflows, and compliance capabilities to the available upstream edition/tier and to local alternatives.
4. **Observability and operations** — integrate logs, metrics, traces, health checks, backup/restore, and capacity signals. Validate which observability capabilities are generally available versus beta.
5. **Geo and multi-site resilience** — evaluate GitLab Geo and tier constraints against the project's replication/federation ambitions; do not claim equivalent DR from a basic mirror.
6. **Duo, agentic workflows, and MCP governance** — treat AI agents, MCP tool governance, resumable sessions, and scheduled automations as optional integrations whose availability depends on GitLab release, deployment type, edition/tier, and configuration.
7. **Merge/review automation** — align auto-merge, merge trains/time windows, approvals, and policy checks with upstream behavior rather than reimplementing them inconsistently.

A parity matrix must label each feature as: **native upstream**, **enhanced integration**, **local alternative**, **planned**, **not applicable**, or **blocked by edition/tier/configuration**. Record the minimum GitLab version, edition/tier, deployment type, API surface, tests, and owner for each row.

### Initial parity matrix

This is an evidence-based first pass, not a claim of complete feature parity. The codebase contains related subsystems, but their compatibility with GitLab's current APIs and edition-specific behavior has not yet been demonstrated.

| GitLab 19.6 capability area | Evidence in gitlab-enhanced | Initial status |
|---|---|---|
| Repository hosting and core GitLab APIs | GitLab-oriented deployment and hosting components exist; API contract coverage was not established in this pass. | **Partial integration — contract tests needed** |
| CI/CD pipelines, components, typed inputs | Runner/CI support and Incus execution components exist; no current GitLab CI config was present on origin main. | **Local execution components — upstream parity unverified** |
| Package and container registries | Packaging, storage, LFS, and IPFS components exist; registry API compatibility was not demonstrated. | **Partial/local alternatives — parity unverified** |
| Security scanning, SBOM, compliance | A GitHub SBOM workflow exists; GitLab-native scanning and compliance tier mapping were not established. | **Partial — edition/tier mapping needed** |
| Observability | Operational documentation and runtime services exist; a complete GitLab 19.6 logs/metrics/traces integration was not verified. | **Not yet mapped** |
| Geo, replication, disaster recovery | IPFS and mirror-related components exist; no evidence of GitLab Geo equivalence or tested multi-site recovery. | **Local replication concepts — not Geo parity** |
| Duo, agentic workflows, MCP governance | No verified GitLab 19.6 Duo/MCP integration was found in the inspected material. | **Planned / not yet mapped** |
| Merge/review automation | GitHub PR automation and repository workflows exist; parity with GitLab approvals, merge trains, and auto-merge policies was not verified. | **Partial — API and policy mapping needed** |



## Findings requiring remediation

### P0 — CI and repository integrity

- Restore a real GitLab CI configuration or explicitly declare GitLab CI unsupported and remove claims that its jobs already exist. The project currently has an empty GitLab `ci_config_path` and no root `.gitlab-ci.yml` on its inspected `main` branch. A least-privilege root `.gitlab-ci.yml` has now been added to the GitHub review branch; it will not execute on the GitLab origin until the change is merged and propagated there.
- A new GitHub Actions workflow, `.github/workflows/go-ci.yml`, and a root GitLab CI configuration, `.gitlab-ci.yml`, have been added on this review branch. It runs `go mod verify`, a non-blocking report of gofmt drift, and `go test -mod=mod` plus `go vet -mod=mod` with read-only repository permissions. The first attempt found multiple unformatted source files and stopped before tests. The next attempt exposed that the checked-in `vendor/modules.txt` does not match the root `go.mod`; the workflow now uses module mode to avoid relying on that stale vendor metadata. The latest GitHub Go CI run completed successfully: module verification, `go test -mod=mod`, and `go vet -mod=mod` passed. Formatting drift remains a non-blocking warning. The inherited `Validate Config` run initially failed on repository-inapplicable checks (missing config files, validator scripts, and `tests/`). The review branch now detects required files before invoking those validators; its latest run passed the CI Required gate, with schema and action-pin checks successful and unrelated validators skipped. The GitLab origin has a separate proposed CI configuration in MR !22, but pipelines #152 and #153 were blocked by `ci_quota_exceeded` before the job started.
- Keep privileged Incus integration tests in a separately protected runner stage. Do not grant the baseline Go job deployment credentials or write permissions.
- Establish an end-to-end mirror health check that compares commit ancestry and tree content across GitHub and GitLab. Report lag, divergence, missing objects/submodules/LFS objects, and failed authentication without exposing tokens.
- Investigate the historical failed GitLab pipelines and verify why the last returned pipeline (151) failed before relying on the runner setup.

### P1 — Security and supply-chain controls

- Review runner isolation, privileged container/VM boundaries, job-token scope, pipeline-variable permissions, protected refs, webhook validation, outbound network access, and secret handling.
- Generate an SBOM; pin and verify build inputs; reconcile `vendor/modules.txt` with `go.mod` (the first CI attempt found many explicitly required modules missing from the vendor manifest); audit vendored source, Go module checksums, licenses, and release provenance.
- Keep rewards, payout keys, bandwidth proxying, and any user-fund or metering feature disabled by default. Require explicit opt-in, strict authorization, secret-manager injection, auditable accounting, rate limits, and independent security review.
- Add secret scanning and artifact provenance before enabling automated releases or deployment jobs.

### P1 — Reliability and operations

- Define supported deployment profiles (developer workstation, single-node self-hosted, and any future HA profile). A single Incus-hosted Omnibus instance is not automatically an HA or horizontally scalable deployment.
- Document backup coverage for the database, Git repositories, LFS, uploads, packages, registry data, configuration, secrets references, and encryption keys. Perform restore drills and measure recovery objectives.
- Pin GitLab package versions for managed installations; use staged upgrades, compatibility checks, health gates, backup verification, and tested rollback. Avoid silently installing whatever package version happens to be current.
- Add monitoring for storage growth, artifact retention, runner capacity, queue depth, service health, and backup freshness.

### P2 — Product and upstream parity

- Build a versioned upstream feature inventory and release-diff process.
- Provide edition/tier-aware feature discovery so GitLab Free/CE users are not promised Premium/Ultimate capabilities.
- Prefer upstream APIs and supported extension points. Implement local alternatives only when they add measurable value or preserve functionality unavailable in the chosen deployment tier.
- Add contract tests for GitLab REST/GraphQL APIs and compatibility tests against the minimum and current supported GitLab versions.

## Recommended architecture

Keep four boundaries explicit:

1. **Upstream GitLab** — authoritative source for core repository, issue, review, CI/CD, registry, and security features.
2. **Compatibility and discovery layer** — release inventory, API/version adapters, edition/tier detection, deprecation tracking, and migration checks.
3. **GitLab-Enhanced extensions** — Incus, BDFS, FSA, IPFS, local-first storage, workspaces, packaging, and additional automation.
4. **Execution and operations layer** — runners, deployment profiles, observability, backups, recovery, and federation.

This avoids duplicating upstream capabilities while keeping the project's differentiators in modular extension layers.

## Proposed engine backlog

| Priority | Engine | Minimum outcome |
|---|---|---|
| P0 | Upstream Compatibility & Release Tracking Engine | Track releases, deprecations, API changes, edition/tier gates, and supported-version matrix. |
| P0 | GitLab CI Recovery & Validation Engine | Restore CI, test unprivileged code paths, and isolate protected integration jobs. |
| P0 | Mirror Integrity & Provenance Engine | Verify GitHub/GitLab ancestry, tree parity, LFS/submodule state, signatures, and provenance. |
| P1 | Security & Supply-Chain Engine | SBOM, dependency/license audit, secret checks, runner boundary review, and artifact provenance. |
| P1 | Upgrade, Backup & Recovery Engine | Version-pinned staged upgrades, rollback, backup completeness, and restore drills. |
| P1 | Production Readiness & Observability Engine | Deployment profile validation, resource sizing, metrics/logs/traces, and health gates. |
| P2 | GitLab Feature Discovery Engine | Discover native, enhanced, alternative, planned, and tier-blocked capabilities. |
| P2 | AI & MCP Governance Engine | Permission-aware agent integrations, tool approval boundaries, and audit trails. |
| P3 | Federation & Distributed Storage Engine | Multi-instance synchronization, replication, and storage backends with explicit consistency guarantees. |

## Suggested implementation sequence

1. Establish a known-good baseline: current GitHub/GitLab refs, repository integrity, Go build/test/vet, and CI state.
2. Keep the new GitHub Go validation workflow green; restore GitLab CI quota, run MR !22's pipeline successfully, then merge/propagate the GitLab pipeline only after review.
3. Reconcile README, architecture docs, configuration docs, and actual command/API surfaces.
4. Produce the detailed upstream 19.6 parity matrix and maintain it on every upstream release.
5. Complete runner, credential, supply-chain, and data-protection audits.
6. Add staged upgrade/restore automation and verify it in disposable environments.
7. Integrate upstream AI/MCP and higher-tier capabilities behind explicit feature detection.
8. Only then expand production deployments, federation, and automated release/payout features.

## Validation limits

This pass inspected repository metadata, root tree entries, selected documentation, `go.mod`, the Makefile, GitLab project settings, recent commits, pipeline metadata, and CI job logs. It did **not** run the Go test suite locally, build containers, execute Incus deployments, inspect every source file, test credentials, validate live GitLab upgrades, or perform a restore. The new GitHub Actions job now passes module verification, tests, and vet in module mode. It reports formatting drift as a non-blocking warning. The checked-in vendor metadata remains inconsistent with the module graph, and the GitLab pipeline has not yet run on the origin project. Findings about security and production readiness are audit priorities, not claims that a specific exploit or data-loss defect has been demonstrated.

## Upstream references

- [GitLab 19.6 release](https://about.gitlab.com/releases/2026/11/19/gitlab-19-6-released/)
- [GitLab What's New](https://about.gitlab.com/whats-new/)
- [CI/CD components](https://docs.gitlab.com/ci/components/)
- [CI/CD inputs](https://docs.gitlab.com/ci/inputs/)
- [GitLab reference architectures](https://docs.gitlab.com/administration/reference_architectures/)
- [GitLab backup and restore](https://docs.gitlab.com/administration/backup_restore/)
- [GitLab Geo](https://docs.gitlab.com/administration/geo/)
- [GitLab Duo Agent Platform](https://docs.gitlab.com/user/duo_agent_platform/)


## Provider parity checkpoint — 2026-12-22

This dated checkpoint supersedes earlier status statements in this audit where provider state has since changed. Historical observations above are retained as the 2026-11-29 audit baseline.

### Current GitHub state

- GitHub PR [#7](https://github.com/Interested-Deving-1896/gitlab-enhanced/pull/7) remains open on branch `audit/upstream-gitlab-19-6-2026-11`. Its previously recorded head was `e78b8f1d35faa09f0b4523e010425f773a1d6c27`; the three exact-head pull-request workflows (Go CI, Validate Config, and PR Automation) completed successfully on that SHA.
- That validation evidence applies to the recorded SHA only. Any subsequent documentation commit requires its own applicable checks; do not treat the prior results as validation of a later head.
- No submitted reviews or inline review threads were present at the checkpoint. Independent review and project acceptance remain outstanding.

### Current GitLab state

- GitLab MR [!22](https://gitlab.com/openos-project/git-management_deving/gitlab-enhanced/-/merge_requests/22) is merged into `main` at `aecae5eabbaeaa655b6e158a831ebef77c9111d6`.
- Its source-head pipeline #154 succeeded on `359b73a47241865d3b6e48f0ccd22e06c0c90da3`. The post-merge `main` pipeline #155 on the merge commit failed immediately with `ci_quota_exceeded`; the `go-validate` job did not start and no runner was allocated. Thus the MR source-head validation passed, but post-merge main validation remains unavailable.
- GitLab `main` now contains the root `.gitlab-ci.yml`. The earlier statement that the file was absent describes the pre-merge audit state, not the current state.
- The GitLab MR was a one-file CI adapter change. It did not propagate the broader GitHub PR changes (README, GitHub Actions workflows, and this compatibility audit) to GitLab.

### Cross-provider parity and outstanding work

- The root `.gitlab-ci.yml` at the recorded GitHub PR head and GitLab `main` at `aecae5eabbaeaa655b6e158a831ebef77c9111d6` were compared and found byte-for-byte identical.
- GitHub `main` does not yet contain `.gitlab-ci.yml`; the file exists on the PR branch and GitLab `main`.
- The README files on the GitHub PR branch and GitLab `main` are not byte-for-byte identical. The GitLab README still reflects the older architecture/CI description. The GitLab MR !22 did not establish whole-repository parity.
- GitLab issue [#1](https://gitlab.com/openos-project/git-management_deving/gitlab-enhanced/-/work_items/1) remains open: the current GitLab tree has 31 `.gitmodules` declarations but only 2 matching mode-160000 gitlinks; 29 declarations remain unmatched.
- GitLab issue [#2](https://gitlab.com/openos-project/git-management_deving/gitlab-enhanced/-/work_items/2) remains open. The requested project-scoped CI freeze has not been implemented. Read-only pipeline queries showed no running or pending pipelines; no project settings, runner configuration, schedules, quota, or pipeline history were changed.

### Safety and acceptance boundary

No provider settings, credentials, protected workflows, deployments, releases, merges, or mirror propagation were changed as part of this checkpoint. The GitHub PR remains open for independent review. Cross-provider synchronization, submodule repair, quota/freeze remediation, and post-merge GitLab validation remain separate gated work items.
