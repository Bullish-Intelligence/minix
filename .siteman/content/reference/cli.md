---
title: "Command reference"
description: "Review the Minix commands and their options."
weight: 10
---

Minix provides five commands: `init`, `apply`, `compile`, `undo`, and `update`.

## Commands

| Command | Purpose |
| --- | --- |
| `minix init` | Create a workspace with a stub, lock, `home.py`, and first save. |
| `minix apply` | Compile, build, switch, check services, and save the home. |
| `minix compile` | Regenerate `home.json`, `flake.nix`, and `flake.lock`. |
| `minix undo` | Drop unapplied edits or restore and apply the previous save. |
| `minix update [NAME]` | Update the Minix pin or a named home input. |

## Options

`--dir PATH` selects a workspace folder. Without it, Minix uses the current folder, `MINIX_WORKSPACE`, or `~/minix`, in that order.

`--verbose` shows each command and its output for `apply`, `compile`, `undo`, and `update`.

`minix init --url URL` sets the Minix source URL in the new workspace stub. `minix --version` prints the package version. `minix --help` lists the commands.
