---
title: "The home.py API"
description: "List the Home fields and the public components for a Minix workspace."
weight: 20
---

Import the public names from `minix_config`. Create one `Home` object in `home.py`.

```python
from minix_config import *

home = Home(
    user="learner",
    state_version="26.11",
    programs=[Git(name="Ada Lovelace", email="ada@example.org")],
    files=[File(".config/demo/demo.conf", "greeting = hello\n")],
    services=[Service("web", program=pkgs.python3, args="-m http.server 8080")],
)
```

## Home fields

| Field | Use |
| --- | --- |
| `user` | The lower-case account name. |
| `state_version` | The Home Manager state version. `minix init` writes this value. |
| `programs` | Programs and desktop capabilities for the account. |
| `files` | Files in the home folder. |
| `services` | User services and timers. |
| `checks` | Commands that must pass before `minix apply` switches. See the guide "Checks before the switch". |
| `options` | Home Manager values that no capability covers. |
| `native_modules` | Native module files in the workspace. |
| `inputs` | Additional flake inputs. |
| `values` | Values for a native module to read as `home.values.NAME`. |

## Public components

The public API exports `File`, `Files`, `Git`, `Neovim`, `Program`, `TerminalWorkspace`, and `Zsh` for programs and files.

It also exports `Service`, `Step`, `Timer`, and `Bind` for user units. It exports `Check` for the checks before a switch. `Hyprland`, `Noctalia`, `Foot`, `Theme`, and `Colours` configure desktop tools.

Use `pkgs.NAME` for packages from nixpkgs. Use `Native` for a package from a Nix file. Use `Input` and `NixpkgsPin` for pinned sources.

The model rejects unknown fields and duplicate names that Home Manager would merge. Keep `state_version` in place after setup because it protects program data.
