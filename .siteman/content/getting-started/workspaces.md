---
title: "Workspaces"
description: "Understand how Minix finds and stores a home configuration workspace."
weight: 30
---

Minix runs commands against one workspace folder. Pass `--dir` to select it. Otherwise, Minix uses the current folder, then `MINIX_WORKSPACE`, then `~/minix`.

## Create a workspace

Run `minix init` in an empty target folder. Minix creates missing parent folders. It refuses to replace a non-empty folder.

```sh
minix init --dir ~/minix
```

`minix init` writes `home.py`, `.gitignore`, a flake stub, and `flake.lock`. It makes the first Git commit when the folder is a new repository.

## Use a Git worktree

Minix supports Git linked worktrees. Each worktree keeps its own log and build links in the shared Git folder. The worktrees share one lock because they manage one home.

```sh
minix compile --dir ~/work/minix-feature
```

The save from `minix apply` goes to the `HEAD` of the worktree that runs the command.
