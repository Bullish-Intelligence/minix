---
title: "Checks before the switch"
description: "Declare commands that must pass on the built home before minix apply switches to it."
weight: 35
---

A check is a command that must pass before `minix apply` switches to the new home. Declare each check with `Check(name, command)` in the `checks` field of `Home`.

```python
home = Home(
    user="learner",
    state_version="26.11",
    checks=[Check("config-readable", ["sh", "-c", 'test -s "$MINIX_BUILT/home-files/.config/demo/demo.conf"'])],
)
```

## When the checks run

`minix apply` builds the home, runs the checks in the order of the list, and then switches. The checks run only when the apply switches. They do not run when the built home is the running home. `minix undo` runs them. `minix compile` does not.

## What a check gets

- The command is a list of words. No shell runs. To run a script, write `["sh", "-c", "..."]`.
- The command starts in the workspace folder.
- `MINIX_BUILT` holds the path of the built home generation. `$MINIX_BUILT/home-files` holds its files, for example `home-files/.config/...`.
- `$MINIX_BUILT/home-path/bin` holds its programs, and it comes first in `PATH`. A bare program name, such as `projectman`, runs the program of the built home, not the program of the running home.

## When a check fails

A check that exits with a code other than 0 stops the apply with exit code 2. Minix prints the name of the check, its exit code, and the last 20 lines of its output. It switches nothing and saves nothing. The running home does not change.

Minix stops at the first failed check. There is no option to skip a check. To remove a check, edit `home.py`.
