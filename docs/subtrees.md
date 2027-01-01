# Upstream components: submodules, subtrees, and candidates

This document distinguishes materialized Git submodules from upstream projects
that are only planned or catalogued. A path is an active submodule only when
it has both a `.gitmodules` declaration and exactly one mode-160000 gitlink
in the repository tree.

## Active submodules

These are the only active submodules on `main` at the time of the GitLab
reconciliation audit. The GitHub branch must pass the structural validator
before this inventory is considered verified on GitHub.

| Path | Upstream | Purpose | Pin status |
|---|---|---|---|
| `tools/linux2ipfs` | [Jorropo/linux2ipfs](https://github.com/Jorropo/linux2ipfs) | Bulk-seed Linux files to IPFS via CAR | Current gitlink SHA is not resolvable from the configured upstream; do not update until the canonical remote and compatible pin are verified. |
| `utils/adblock-rust` | [brave/adblock-rust](https://github.com/brave/adblock-rust) | Rust ad-blocking engine embedded by `utils/adblock-proxy` | Existing pin is fetchable; upstream has advanced substantially, so retain until compatibility/build tests validate an update. |

The structural check validates declaration-to-gitlink parity. It does not
prove that a remote can serve a pin or that an upstream update is API/build
compatible. See [submodule-audit.md](submodule-audit.md).

## Unmaterialized upstream candidates

The following entries were previously declared in `.gitmodules` on GitLab,
but no matching gitlink exists in the reconciled GitLab tree. They are
therefore **not active submodules** and are not fetched by
`git submodule update`. Their upstream references are preserved here for
review and future selection. Before promoting any candidate to an active
submodule, verify its canonical upstream and pin, add the gitlink, and add
build/compatibility coverage.

| Candidate path | Upstream URL | Branch hint | Current disposition |
|---|---|---|---|
| `dev-tools/kdevelop` | https://invent.kde.org/kdevelop/kdevelop.git | master | Unmaterialized candidate |
| `dev-tools/kdesrc-build` | https://invent.kde.org/sdk/kdesrc-build.git | master | Unmaterialized candidate |
| `dev-tools/kdiff3` | https://invent.kde.org/sdk/kdiff3.git | master | Unmaterialized candidate |
| `dev-tools/kommit` | https://invent.kde.org/sdk/kommit.git | master | Unmaterialized candidate |
| `dev-tools/clazy` | https://invent.kde.org/sdk/clazy.git | master | Unmaterialized candidate |
| `dev-tools/heaptrack` | https://invent.kde.org/sdk/heaptrack.git | master | Unmaterialized candidate |
| `dev-tools/kcachegrind` | https://invent.kde.org/sdk/kcachegrind.git | master | Unmaterialized candidate |
| `dev-tools/massif-visualizer` | https://invent.kde.org/sdk/massif-visualizer.git | master | Unmaterialized candidate |
| `dev-tools/elf-dissector` | https://invent.kde.org/sdk/elf-dissector.git | master | Unmaterialized candidate |
| `dev-tools/codevis` | https://invent.kde.org/sdk/codevis.git | master | Unmaterialized candidate |
| `dev-tools/kompare` | https://invent.kde.org/sdk/kompare.git | master | Unmaterialized candidate |
| `dev-tools/umbrello` | https://invent.kde.org/sdk/umbrello.git | master | Unmaterialized candidate |
| `dev-tools/kapptemplate` | https://invent.kde.org/sdk/kapptemplate.git | master | Unmaterialized candidate |
| `dev-tools/rust-qt-binding-generator` | https://invent.kde.org/sdk/rust-qt-binding-generator.git | master | Unmaterialized candidate |
| `dev-tools/kirigami-gallery` | https://invent.kde.org/sdk/kirigami-gallery.git | master | Unmaterialized candidate |
| `dev-tools/kde-dev-utils` | https://invent.kde.org/sdk/kde-dev-utils.git | master | Unmaterialized candidate |
| `dev-tools/kdesvn` | https://invent.kde.org/sdk/kdesvn.git | master | Unmaterialized candidate |
| `dev-tools/kdebugsettings` | https://invent.kde.org/utilities/kdebugsettings.git | master | Unmaterialized candidate |
| `dev-tools/licentia` | https://invent.kde.org/sdk/licentia.git | master | Unmaterialized candidate |
| `dev-tools/fielding` | https://invent.kde.org/utilities/fielding.git | master | Unmaterialized candidate |
| `dev-tools/accessibility-inspector` | https://invent.kde.org/accessibility/accessibility-inspector.git | master | Unmaterialized candidate |
| `dev-tools/cervisia` | https://invent.kde.org/sdk/cervisia.git | master | Unmaterialized candidate |
| `ipfs/helia/verified-fetch` | https://github.com/ipfs/helia-verified-fetch.git | main | Unmaterialized candidate |
| `ipfs/helia/remote-pinning` | https://github.com/ipfs/helia-remote-pinning.git | main | Unmaterialized candidate |
| `ipfs/service-worker-gateway` | https://github.com/ipfs/service-worker-gateway.git | main | Unmaterialized candidate |
| `ci/graphite/cli` | https://github.com/withgraphite/graphite-cli.git | main | Unmaterialized candidate; configured upstream was unavailable in the audit lookup. |
| `environments/openvscode-server` | https://github.com/gitpod-io/openvscode-server.git | main | Unmaterialized candidate |
| `environments/browser-extension` | https://github.com/gitpod-io/browser-extension.git | main | Unmaterialized candidate |
| `utils/mirrord` | https://github.com/metalbear-co/mirrord.git | main | Unmaterialized candidate |

These are preserved as candidate metadata rather than active Git
configuration. Their future disposition (promote, retain as catalogue-only,
or retire) should be decided individually when a consumer/build requirement
is established.

## Subtrees (upstream, may be patched)

Subtrees are upstream projects embedded directly in the repository tree. They
can be patched locally and changes can be pushed back upstream. Update with:

```bash
git subtree pull --prefix <path> <remote> <branch> --squash
```

| Path | Upstream | Purpose |
|---|---|---|
| `core/omnibus` | GitLab | GitLab Omnibus packaging |
| `core/environment-toolkit` | GitLab | GitLab Environment Toolkit (Ansible/Terraform) |
| `lfs/server/rudolfs` | jasonwhite | Rust LFS server |
| `lfs/server/giftless` | datopian | Python LFS server |
| `lfs/server/lfs-test-server` | git-lfs | Go LFS server (dev only) |
| `lfs/transfer/git-lfs` | git-lfs | Official Git LFS client |
| `lfs/transfer/git-lfs-transfer` | git-lfs | SSH-based LFS transfer |
| `lfs/adapters/lfs-folderstore` | sinbad | LFS folder storage agent |
| `lfs/adapters/lfscache` | sinbad | LFS caching proxy |
| `ipfs/brig` | sahib | Encrypted IPFS filesystem |
| `ipfs/git-lfs-ipfs` | sameer | LFS transfer agent for IPFS |
| `ipfs/ipfs-sync` | TheDiscordian | Directory sync to IPFS |
| `ipfs/ipgit` | ipfs-shipyard | Git repos on IPFS |
| `hosting/soft-serve` | charmbracelet | Self-hosted Git server |
| `hosting/soft-serve-action` | charmbracelet | CI action for Soft Serve mirroring |
| `environments/supervisor` | Gitpod | Workspace supervisor binary |
| `environments/content-service` | Gitpod | Workspace content initialisation |
| `environments/workspace-images` | Gitpod | Base workspace Dockerfiles |
| `runtime/blincus` | gmacario | Incus wrapper for dev containers |
| `utils/gitpack` | nicholasgasior | Git-based package manager |
| `utils/github-parser` | nicholasgasior | GitHub API response parser |
| `utils/github-directory-downloader` | nicholasgasior | Download GitHub subdirectories |

## Pulling all subtrees

To initialise all subtrees on a fresh clone (after the subtree remotes are added):

```bash
# Add remotes (one-time setup)
git remote add subtree-rudolfs https://github.com/jasonwhite/rudolfs.git
git remote add subtree-giftless https://github.com/datopian/giftless.git
# ... etc

# Pull each subtree
git subtree pull --prefix lfs/server/rudolfs subtree-rudolfs master --squash
git subtree pull --prefix lfs/server/giftless subtree-giftless master --squash
# ... etc
```

A helper script for this is planned at `deploy/local/pull-subtrees.sh`.

## Initialising active submodules

```bash
git submodule update --init --recursive --depth 1
```

The devcontainer `on-create.sh` runs this automatically.
