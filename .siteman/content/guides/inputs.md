---
title: "Manage flake inputs"
description: "Declare and update the inputs that provide packages or Python code."
weight: 20
---

Declare flake inputs in the `inputs` field of `Home`. Minix writes them into the workspace flake and lock file.

## Use a package from an input

An input can provide packages to a service or step. The package name is `pynix_` plus the input name. Hyphens become underscores.

```python
from minix_config import *
from pynix_nix_demo.pkgs import nix_demo_pkgs

home = Home(
    user="learner",
    inputs=[Input("nix-demo", "github:example/nix-demo")],
    services=[Service("daemon", program=nix_demo_pkgs.daemon)],
)
```

The generated input package exists after the first `minix apply` or `minix update` that reads the input.

## Update a pin

Run `minix update` to move the Minix release pin. Give an input name to update a workspace input.

```sh
minix update
minix update nix-demo
```

Run `minix apply` to use the new release. The lock keeps an input at its current revision until you update it.

An `Input` can also expose Python code with its `python` field. Minix adds folders with `__init__.py` and non-private Python files to the import path.
