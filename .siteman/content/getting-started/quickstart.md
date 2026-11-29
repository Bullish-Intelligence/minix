---
title: "Quickstart"
description: "Create and apply a first typed home configuration with Minix."
weight: 20
---

Create a new workspace. Minix writes `home.py`, a flake stub, a lock file, and the first save.

```sh
minix init
```

Edit `~/minix/home.py`. The file starts with a `Home` object for your account.

```python
from minix_config import *

home = Home(
    user="learner",
    state_version="26.11",
    programs=[Program(pkgs.ripgrep)],
    files=[File(".config/demo/demo.conf", "greeting = hello\n")],
)
```

Run `minix apply` from the workspace. Minix compiles the file, builds the home, switches to it, checks services, and saves the result.

```sh
cd ~/minix
minix apply
```

`minix apply` needs Nix and an active systemd user manager. Review the [command reference](../../reference/cli/) before using `minix undo` or changing pinned inputs.
