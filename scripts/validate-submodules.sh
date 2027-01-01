#!/usr/bin/env bash
set -euo pipefail

repo_root="$(git rev-parse --show-toplevel)"
cd "$repo_root"

declared_file="$(mktemp)"
declared_sorted_file="$(mktemp)"
gitlinks_file="$(mktemp)"
trap 'rm -f "$declared_file" "$declared_sorted_file" "$gitlinks_file"' EXIT

if ! git config -f .gitmodules --get-regexp '^submodule\..*\.path$' >"$declared_file"; then
  : >"$declared_file"
fi

sed 's/^[^ ]* //' "$declared_file" | sort >"$declared_sorted_file"
git ls-tree -r --full-tree HEAD | awk -F '\t' '$1 ~ /^160000 / {print $2}' | sort >"$gitlinks_file"

while IFS= read -r path; do
  [[ -n "$path" ]] || continue
  count="$(grep -Fxc -- "$path" "$gitlinks_file" || true)"
  if [[ "$count" != "1" ]]; then
    printf 'ERROR: .gitmodules path %s has %s matching gitlinks (expected 1)\n' "$path" "$count" >&2
    exit 1
  fi
done <"$declared_sorted_file"

while IFS= read -r path; do
  [[ -n "$path" ]] || continue
  count="$(grep -Fxc -- "$path" "$declared_sorted_file" || true)"
  if [[ "$count" != "1" ]]; then
    printf 'ERROR: gitlink %s has %s matching .gitmodules paths (expected 1)\n' "$path" "$count" >&2
    exit 1
  fi
done <"$gitlinks_file"

printf 'Submodule structure OK: %s declarations match %s gitlinks.\n' \
  "$(wc -l <"$declared_sorted_file" | tr -d ' ')" \
  "$(wc -l <"$gitlinks_file" | tr -d ' ')"
