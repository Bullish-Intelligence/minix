"""The checks of a home: commands that `home.py` declares and `minix apply` runs before it switches (decision 058a).

A check is `Check(name, command)` in `home.py`. The compiler writes the list to `checks` in `home.json`. After the build
and before the switch, minix runs each command in order, with the built home generation in `$MINIX_BUILT`. The first
command that exits with a code other than 0 stops the apply with exit code 2. Nothing is switched or saved.

The command starts in the workspace folder. `$MINIX_BUILT/home-path/bin` comes first in `PATH`, so a bare program name
runs the program of the built home, not the program of the running home. `$MINIX_BUILT/home-files` holds the files
(for example `home-files/.config/...`).
"""

from pydantic import BaseModel, ConfigDict, ValidationError
from pynix_engine import EXIT_STOPPED, Fail, Session, steps

from minix_config import Check

BUILT_VARIABLE = "MINIX_BUILT"
# Put the programs of the built home first in `PATH`, then run the command: `$@` holds the words of the check.
WITH_BUILT_PATH = 'PATH="$MINIX_BUILT/home-path/bin:$PATH" exec "$@"'
DETAIL_LINES = 20  # the most lines of a failed check that minix prints


class Compiled(BaseModel):
    """The part of `home.json` that minix reads: the checks. Every other key belongs to Nix."""

    model_config = ConfigDict(extra="ignore")

    checks: list[Check] = []


def declared(session: Session) -> list[Check]:
    """The checks of the compiled home, in the order of `home.py`."""
    layer = session.layer
    try:
        return Compiled.model_validate_json((session.ws / layer.json_file).read_text()).checks
    except (OSError, ValidationError) as error:
        raise Fail(session.word("checks_unreadable", json=layer.json_file, detail=str(error)), EXIT_STOPPED) from error


def run(session: Session, built: str) -> None:
    """Run each check on the built home `built`. Stop at the first failure."""
    for check in declared(session):
        session.say(session.word("check_running", check=check.name))
        result = session.run(["env", f"{BUILT_VARIABLE}={built}", "sh", "-c", WITH_BUILT_PATH, "check", *check.command])
        if result.code != 0:
            lines = steps.plain(result.out).strip().splitlines()[-DETAIL_LINES:]
            raise Fail(
                session.word("check_failed", check=check.name, code=result.code, detail="\n".join(lines)), EXIT_STOPPED
            )
