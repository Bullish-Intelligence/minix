---
title: "Generated files and the guard"
description: "Learn what Minix generates and how it detects stale output."
weight: 20
---

Minix generates `home.json`, `flake.nix`, and `flake.lock` from `home.py`. The workspace flake evaluates these files to build the home.

## Keep the files in sync

The flake guard checks that `home.json` matches the digest of `home.py`. Evaluation stops when the JSON is stale.

`minix apply` generates the files before it builds the home. `minix compile` generates them without a build or switch. Commit generated files with the source file.

Minix keeps the compiler link under `.basix/`. The workspace `.gitignore` ignores that link and the `result` output.
