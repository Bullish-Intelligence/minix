"""The release script refuses a wrong call before it changes anything. These tests run no Nix."""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "release.sh"
# The Testee checkout has no persona, so the tests that run Git set their own.
IDENTITY = {
    "GIT_AUTHOR_NAME": "scratch",
    "GIT_AUTHOR_EMAIL": "scratch@example.invalid",
    "GIT_COMMITTER_NAME": "scratch",
    "GIT_COMMITTER_EMAIL": "scratch@example.invalid",
}


def run(*args: str, script: Path = SCRIPT, log: Path | None = None) -> subprocess.CompletedProcess[str]:
    env = {**os.environ, **IDENTITY}
    if log is not None:
        env["MINIX_RELEASE_LOG"] = str(log)
    return subprocess.run(["bash", str(script), *args], capture_output=True, text=True, check=False, env=env)


def git(repo: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, text=True, check=True, env={**os.environ, **IDENTITY}
    )
    return done.stdout


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A small repository with a copy of the script and a `pyproject.toml` at version 0.1.0."""
    root = tmp_path / "repo"
    (root / "scripts").mkdir(parents=True)
    shutil.copy2(SCRIPT, root / "scripts" / "release.sh")
    (root / "pyproject.toml").write_text(
        '[project]\nname = "demo"\nversion = "0.1.0"\n\n[tool.other]\nversion = "9.9.9"\n'
    )
    git(root, "init", "-q", "-b", "main")
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", "First commit")
    return root


@pytest.mark.parametrize(
    "tag",
    [
        "pynix-v0.1.0",
        "0.1.0",
        "v0.1",
        "v0.1.0-beta.1",
        "v0.1.0-manifests",
        "manifests/v0.1.0",
        "v1.0.0-rc.",
        "v1.0.0-rc.1.2",
    ],
)
def test_wrong_tag_name_exits_2(tag: str) -> None:
    done = run(tag)
    assert done.returncode == 2
    assert "vX.Y.Z" in done.stderr


def test_no_tag_prints_the_usage_line_and_exits_2() -> None:
    for args in ([], ["--skip-status"]):
        done = run(*args)
        assert done.returncode == 2
        assert done.stderr.startswith("# Usage: scripts/release.sh [--skip-status] TAG")


def test_unknown_option_exits_2() -> None:
    done = run("--force", "v0.1.0")
    assert done.returncode == 2
    assert "unknown option" in done.stderr


def test_two_tags_exit_2() -> None:
    done = run("v0.1.0", "v0.1.1")
    assert done.returncode == 2
    assert "one TAG only" in done.stderr


@pytest.mark.parametrize("tag", ["v0.2.0", "v0.2.0-rc.1", "v1.0.0"])
def test_tag_with_another_version_exits_2(repo: Path, tag: str, tmp_path: Path) -> None:
    done = run("--skip-status", tag, script=repo / "scripts" / "release.sh", log=tmp_path / "log")
    assert done.returncode == 2
    assert "pyproject.toml has version 0.1.0" in done.stderr
    assert git(repo, "tag", "-l") == ""


def test_the_version_comes_from_the_project_table(repo: Path, tmp_path: Path) -> None:
    # `[tool.other]` holds version 9.9.9. The tag for it must fail on the version of `[project]`, not pass.
    done = run("--skip-status", "v9.9.9", script=repo / "scripts" / "release.sh", log=tmp_path / "log")
    assert done.returncode == 2
    assert "pyproject.toml has version 0.1.0" in done.stderr


def test_existing_tag_exits_2(repo: Path, tmp_path: Path) -> None:
    git(repo, "tag", "-a", "-m", "old", "v0.1.0-rc.1")
    done = run("--skip-status", "v0.1.0-rc.1", script=repo / "scripts" / "release.sh", log=tmp_path / "log")
    assert done.returncode == 2
    assert "v0.1.0-rc.1 exists" in done.stderr


def test_dirty_tree_exits_2(repo: Path, tmp_path: Path) -> None:
    (repo / "extra.txt").write_text("not committed\n")
    done = run("--skip-status", "v0.1.0-rc.1", script=repo / "scripts" / "release.sh", log=tmp_path / "log")
    assert done.returncode == 2
    assert "not clean" in done.stderr
    assert git(repo, "tag", "-l") == ""


FOLD = SCRIPT.parent / "fold_changelog.sh"
ENTRY = "minix 0.2.0 (demo)\nInitial release.\n"


def fold(tmp_path: Path, changelog: str | None) -> str:
    entry = tmp_path / "entry.txt"
    entry.write_text(ENTRY)
    path = tmp_path / "CHANGELOG.md"
    if changelog is not None:
        path.write_text(changelog)
    done = subprocess.run(
        ["bash", str(FOLD), "v0.2.0", str(entry), str(path)], capture_output=True, text=True, check=True
    )
    return done.stdout


def test_fold_moves_the_unreleased_body_into_the_new_section(tmp_path: Path) -> None:
    old = "# Changelog\n\n## Unreleased\n\n- Add a thing.\n- Fix a thing.\n\n## v0.1.0\n\n```text\nold\n```\n"
    assert fold(tmp_path, old) == (
        "# Changelog\n\n## v0.2.0\n\n```text\n" + ENTRY + "```\n\n- Add a thing.\n- Fix a thing.\n\n"
        "## v0.1.0\n\n```text\nold\n```\n"
    )


def test_fold_keeps_the_older_sections_when_unreleased_is_absent(tmp_path: Path) -> None:
    old = "# Changelog\n\n## v0.1.0\n\n```text\nold\n```\n"
    assert (
        fold(tmp_path, old)
        == "# Changelog\n\n## v0.2.0\n\n```text\n" + ENTRY + "```\n\n## v0.1.0\n\n```text\nold\n```\n"
    )


def test_fold_drops_an_empty_unreleased_section(tmp_path: Path) -> None:
    out = fold(tmp_path, "# Changelog\n\n## Unreleased\n\n## v0.1.0\n\nold\n")
    assert "Unreleased" not in out
    assert out.endswith("```\n\n## v0.1.0\n\nold\n")


def test_fold_works_when_unreleased_is_the_last_section(tmp_path: Path) -> None:
    out = fold(tmp_path, "# Changelog\n\n## Unreleased\n\n- Add a thing.\n")
    assert out == "# Changelog\n\n## v0.2.0\n\n```text\n" + ENTRY + "```\n\n- Add a thing.\n"


def test_fold_works_without_a_changelog(tmp_path: Path) -> None:
    assert fold(tmp_path, None) == "# Changelog\n\n## v0.2.0\n\n```text\n" + ENTRY + "```\n"
