"""Regression tests for the repository's submodule structure validator."""
from __future__ import annotations

import subprocess
from pathlib import Path

VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "validate-submodules.sh"
GITLINK_SHA = "0123456789abcdef0123456789abcdef01234567"


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True)


def make_repo(tmp_path: Path, declarations: list[tuple[str, str]], gitlinks: list[str]) -> Path:
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "config", "user.name", "Validator Tests")
    git(repo, "config", "user.email", "validator-tests@example.invalid")

    if declarations:
        (repo / ".gitmodules").write_text("", encoding="utf-8")
        for name, path in declarations:
            git(repo, "config", "-f", ".gitmodules", "--add", f"submodule.{name}.path", path)
        git(repo, "add", ".gitmodules")

    for path in gitlinks:
        git(repo, "update-index", "--add", "--cacheinfo", f"160000,{GITLINK_SHA},{path}")

    git(repo, "commit", "-qm", "fixture")
    return repo


def run_validator(repo: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(["bash", str(VALIDATOR)], cwd=repo, capture_output=True, text=True)


def test_matching_declarations_and_gitlinks_pass(tmp_path: Path) -> None:
    repo = make_repo(
        tmp_path,
        [("linux2ipfs", "tools/linux2ipfs"), ("adblock-rust", "utils/adblock-rust")],
        ["tools/linux2ipfs", "utils/adblock-rust"],
    )
    result = run_validator(repo)
    assert result.returncode == 0, result.stderr
    assert "2 declarations match 2 gitlinks" in result.stdout


def test_declaration_without_gitlink_fails(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, [("missing", "vendor/missing")], [])
    result = run_validator(repo)
    assert result.returncode != 0
    assert "has 0 matching gitlinks" in result.stderr


def test_gitlink_without_declaration_fails(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, [], ["vendor/orphan"])
    result = run_validator(repo)
    assert result.returncode != 0
    assert "has 0 matching .gitmodules paths" in result.stderr


def test_duplicate_declarations_for_one_gitlink_fail(tmp_path: Path) -> None:
    repo = make_repo(
        tmp_path,
        [("first", "vendor/shared"), ("second", "vendor/shared")],
        ["vendor/shared"],
    )
    result = run_validator(repo)
    assert result.returncode != 0
    assert "has 2 matching .gitmodules paths" in result.stderr


def test_nested_gitlink_is_checked_recursively(tmp_path: Path) -> None:
    repo = make_repo(tmp_path, [("nested", "vendor/group/nested")], ["vendor/group/nested"])
    result = run_validator(repo)
    assert result.returncode == 0, result.stderr
