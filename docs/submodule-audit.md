# Submodule reconciliation audit — 2026-12-31

## Cross-provider baseline

GitLab project `openos-project/git-management_deving/gitlab-enhanced`
(project ID `81560812`) merged the reconciliation in MR !23 on 2026-12-30.
Its `main` tree contains exactly two active `.gitmodules` declarations and
two matching mode-160000 gitlinks:

- `tools/linux2ipfs` → `a533b21d1167e3aae4c3cc0a0ab45abe95b76227`
- `utils/adblock-rust` → `7bbf8c1b3ddecd9dd23f672a71cc3ae82e3db590`

The other 29 previously declared upstream references are preserved as
unmaterialized candidates in [subtrees.md](subtrees.md). No source directories,
gitlinks, pins, or upstream repositories were deleted or changed by the
GitLab reconciliation.

This GitHub change ports the active declaration set and candidate inventory.
GitHub-side structural parity is not asserted until the branch validator
runs against the GitHub tree in CI.

## Active pin limitations

### `tools/linux2ipfs`

The recorded gitlink is
`a533b21d1167e3aae4c3cc0a0ab45abe95b76227`. The previous upstream lookup
could not resolve this commit from
`https://github.com/Jorropo/linux2ipfs.git`. The current upstream `main`
tip was observed as `e99b1919ce179957c00eec7221ec7eef47776f08`, but that is
not evidence that it is a compatible replacement. Keep the pointer unchanged
until the canonical remote and a build/test result are established.

### `utils/adblock-rust`

The recorded gitlink is
`7bbf8c1b3ddecd9dd23f672a71cc3ae82e3db590` and was found in the configured
upstream. The upstream `master` head was previously observed 179 commits
ahead. This is a freshness signal, not a reason to update without
compatibility/build tests. Keep the pointer unchanged.

## Structural validation

`scripts/validate-submodules.sh` compares paths in `.gitmodules` with the
recursive Git tree's mode-160000 entries. It fails if a declaration has zero
or multiple matching gitlinks, or if a gitlink has zero or multiple
declarations. This is a structural parity check only: it does not prove
remote pin fetchability, upstream branch correctness, or build compatibility.

The script was exercised locally against synthetic Git repositories during
the GitLab work: a valid two-entry case passed and an unmatched declaration
was rejected. Those synthetic tests are not GitHub CI evidence. GitLab
runner-backed validation remains blocked by `ci_quota_exceeded`; the
reconciliation MR's source-head pipeline could not start a runner.

## Preservation and scope

No upstream pointer is advanced in this change. The 29 candidate references
remain catalogue-only. This GitHub PR is documentation/configuration and
structural-validation work; it does not merge itself, dispatch or rerun
workflows, alter repository settings or credentials, or propagate mirrors.
