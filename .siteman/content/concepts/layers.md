---
title: "Configuration layers"
description: "See how Minix, Home Manager, and Basix divide home and system configuration."
weight: 10
---

Minix is the home layer of Basix v2. A person writes one typed `home.py` file with generated Home Manager classes.

Minix compiles that file to `home.json`. The workspace flake evaluates the JSON as a standalone Home Manager configuration.

Basix configures the system with NixOS. Minix configures the account with Home Manager. The layers build independently. A home uses a system feature only when it can skip or fall back when that feature is absent.

## Capabilities and options

Use Minix capabilities for common programs, files, services, and desktop tools. Use `options` for Home Manager settings that no capability covers.

Use `native_modules` when the workspace needs a native Home Manager module. Use `inputs` for additional flake inputs. See the [Python API reference](../../reference/home-python/).
