---
title: "Workspace files"
description: "Identify the source, generated files, and local links in a Minix workspace."
weight: 30
---

| Path | Purpose |
| --- | --- |
| `home.py` | Typed source for the home configuration. |
| `home.json` | Generated configuration read by the flake. |
| `flake.nix` | Workspace flake that evaluates the home. |
| `flake.lock` | Locked revisions for Minix and declared inputs. |
| `.gitignore` | Ignores `.basix/` and `result`. |
| `.basix/` | Local compiler and input links. |

Run `minix compile` to regenerate the three generated files. Run `minix apply` to build and activate the generated home.
