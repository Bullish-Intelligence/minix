"""`minix apply` with checks: each command of `checks` runs on the built home, after the build and before the switch."""

import subprocess
from pathlib import Path

import pytest
from pydantic import ValidationError
from pynix_engine import Result
from test_cmd_support import Setup, initialized

from minix import commands
from minix.checks import WITH_BUILT_PATH
from minix_config import Check, Home

ONE = {"name": "one", "command": ["sh", "-c", "true"]}
TWO = {"name": "two", "command": ["python3", "check.py"]}


@pytest.fixture
def setup(tmp_path: Path) -> Setup:
    return initialized(tmp_path)


def check_calls(setup: Setup) -> list[tuple[str, ...]]:
    return [call for call in setup.fake.calls if call[:1] == ("env",)]


def run_apply(setup: Setup) -> int:
    return commands.apply(setup.ctx)


# --- the run ----------------------------------------------------------------------------------------
def test_a_home_with_no_checks_runs_none(setup: Setup) -> None:
    assert run_apply(setup) == 0, setup.lines
    assert not check_calls(setup)
    assert not any(line.startswith("running check") for line in setup.lines)


def test_each_check_runs_on_the_built_home_before_the_switch(setup: Setup) -> None:
    setup.world.compiled_checks = [ONE, TWO]
    built = setup.world.store(setup.world.next_home)
    setup.fake.on(("env",), Result(0))
    assert run_apply(setup) == 0, setup.lines
    assert check_calls(setup) == [
        ("env", f"MINIX_BUILT={built}", "sh", "-c", WITH_BUILT_PATH, "check", "sh", "-c", "true"),
        ("env", f"MINIX_BUILT={built}", "sh", "-c", WITH_BUILT_PATH, "check", "python3", "check.py"),
    ]
    first, second, switched = (
        setup.fake.index(*check_calls(setup)[0]),
        setup.fake.index(*check_calls(setup)[1]),
        setup.fake.index(str(built / "activate")),
    )
    assert first is not None and second is not None and switched is not None
    assert first < second < switched
    assert setup.lines == [
        "checked: home.py",
        "building the home",
        "built the home",
        "running check one",
        "running check two",
        "checking the units for 8 s",
        "applied: the home runs, and its units are healthy",
        "saved: home.json",
    ]


def test_a_failed_check_stops_the_switch_with_exit_2(setup: Setup) -> None:
    setup.world.compiled_checks = [ONE, TWO]
    setup.fake.on(("env",), Result(1, "boom: the kind cannot be imported\n"))
    assert run_apply(setup) == 2
    assert setup.lines[-1] == (
        "The check one failed (exit 1). Nothing was switched or saved. The home did not change.\n"
        "boom: the kind cannot be imported"
    )
    assert len(check_calls(setup)) == 1  # the second check does not run
    assert not [t for t in setup.trace() if t.startswith("activate")]
    assert setup.world.running() is None
    assert setup.commits() == ["minix init"]  # nothing saved


def test_a_failed_check_leaves_no_unsettled_mark(setup: Setup) -> None:
    setup.world.compiled_checks = [ONE]
    setup.fake.on(("env",), Result(3))
    assert run_apply(setup) == 2
    assert not list(setup.world.profiles.glob("*.unsettled"))


def test_a_failed_check_prints_only_the_end_of_a_long_output(setup: Setup) -> None:
    setup.world.compiled_checks = [ONE]
    setup.fake.on(("env",), Result(1, "".join(f"line {n}\n" for n in range(100))))
    assert run_apply(setup) == 2
    shown = setup.lines[-1].splitlines()
    assert shown[1] == "line 80"
    assert shown[-1] == "line 99"
    assert len(shown) == 21


def test_a_failed_check_names_no_store_path(setup: Setup) -> None:
    setup.world.compiled_checks = [ONE]
    hash_ = "a" * 32
    setup.fake.on(("env",), Result(1, f"/nix/store/{hash_}-projectman/bin/projectman: error\n"))
    assert run_apply(setup) == 2
    assert hash_ not in setup.lines[-1]


def test_a_check_does_not_run_when_the_home_does_not_change(setup: Setup) -> None:
    setup.world.compiled_checks = [ONE]
    setup.fake.on(("env",), Result(0))
    assert run_apply(setup) == 0
    setup.lines.clear()
    setup.fake.calls.clear()
    setup.world.next_home = "home-1"
    assert run_apply(setup) == 0
    assert setup.lines[-1] == "nothing to change"
    assert not check_calls(setup)


def test_undo_runs_the_checks_too(setup: Setup) -> None:
    setup.world.compiled_checks = [ONE]
    setup.fake.on(("env",), Result(0))
    assert run_apply(setup) == 0
    setup.fake.on(("env",), Result(1, "bad\n"))
    setup.world.next_home = "home-2"
    (setup.ws / "home.py").write_text((setup.ws / "home.py").read_text() + "# an edit\n")
    assert commands.undo(setup.ctx) == 2
    assert setup.lines[-1].startswith("The check one failed")


def test_a_list_of_checks_that_minix_cannot_read_stops_with_exit_2(setup: Setup) -> None:
    setup.world.compiled_checks = [{"name": "one"}]
    assert run_apply(setup) == 2
    assert setup.lines[-1].startswith("home.json holds checks that minix cannot read. Nothing was switched or saved.")
    assert not check_calls(setup)


def test_compile_runs_no_check(setup: Setup) -> None:
    setup.world.compiled_checks = [ONE]
    assert commands.compile_home(setup.ctx) == 0
    assert not check_calls(setup)


def test_the_wrapper_runs_the_program_of_the_built_home_first(tmp_path: Path) -> None:
    built = tmp_path / "built"
    (built / "home-path" / "bin").mkdir(parents=True)
    tool = built / "home-path" / "bin" / "demo-tool"
    tool.write_text('#!/bin/sh\necho built "$MINIX_BUILT" "$1"\n')
    tool.chmod(0o755)
    done = subprocess.run(
        ["env", f"MINIX_BUILT={built}", "sh", "-c", WITH_BUILT_PATH, "check", "demo-tool", "arg"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert done.returncode == 0, done.stderr
    assert done.stdout == f"built {built} arg\n"


# --- the declaration --------------------------------------------------------------------------------
def test_check_takes_its_name_and_command_as_positional_arguments() -> None:
    check = Check("one", ["true"])
    assert (check.name, check.command) == ("one", ["true"])


def test_home_compiles_the_checks_in_order() -> None:
    home = Home(user="ada", checks=[Check("one", ["true"]), Check("two", ["sh", "-c", "exit 0"])])
    assert home.compile()["checks"] == [
        {"name": "one", "command": ["true"]},
        {"name": "two", "command": ["sh", "-c", "exit 0"]},
    ]


def test_home_without_checks_writes_no_key() -> None:
    assert "checks" not in Home(user="ada").compile()


def test_an_empty_command_is_refused() -> None:
    with pytest.raises(ValidationError):
        Check("one", [])


def test_an_empty_name_is_refused() -> None:
    with pytest.raises(ValidationError):
        Check("", ["true"])


def test_two_checks_with_one_name_are_refused() -> None:
    with pytest.raises(ValidationError, match="twice"):
        Home(user="ada", checks=[Check("one", ["true"]), Check("one", ["false"])])
