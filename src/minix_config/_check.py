"""`Check`: a command that `minix apply` runs on the built home, before it switches to it."""

from __future__ import annotations

from typing import TYPE_CHECKING, Annotated

from annotated_types import Len
from nixdantic import Expect
from pydantic import StringConstraints

from ._base import Component

__all__ = ["Check"]

CheckName = Annotated[str, StringConstraints(min_length=1), Expect("a name for the check, for example 'projectman'")]
CheckCommand = Annotated[
    list[str],
    Len(min_length=1),
    Expect('the words of one command, for example ["sh", "-c", "projectman lanes"]'),
]


class Check(Component):
    """A command that must pass before the home switches. `minix apply` runs it on the built home."""

    _positional = ("name", "command")
    name: CheckName
    """The name of the check. A failed check prints it."""
    command: CheckCommand
    """The words of the command. No shell runs: write `["sh", "-c", "..."]` for a script. It starts in the workspace folder, with `$MINIX_BUILT` set to the built home. The programs of the built home come first in `PATH`."""

    if TYPE_CHECKING:

        def __init__(self, name: CheckName, command: CheckCommand, /) -> None:
            """A command that must pass before the home switches. `minix apply` runs it on the built home.

            Args:
                name: The name of the check. A failed check prints it.
                command: The words of the command. No shell runs. It starts in the workspace folder, with `$MINIX_BUILT` set to the built home. The programs of the built home come first in `PATH`.
            """
            ...
