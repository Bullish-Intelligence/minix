---
title: "Compile without applying"
description: "Regenerate the files from home.py without building or switching the home."
weight: 10
---

Run `minix compile` when you need fresh generated files but cannot change the live home. The command writes `home.json`, `flake.nix`, and `flake.lock` from `home.py`.

## Compile in a lane

Run compile in the workspace that contains your change:

```sh
minix compile
```

Minix locks an input when its URL changes or when no lock file exists. A new or changed input needs network access. An unchanged input keeps its locked revision.

The compiler checks that `home.json` matches the current `home.py`. The flake guard stops evaluation when those files do not match.

## Apply after landing

Commit the generated files with `home.py`. Then run `minix apply` in the main checkout. Apply compiles again before it builds and switches the home.
