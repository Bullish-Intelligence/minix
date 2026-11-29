---
title: "Minix"
description: "Minix builds a typed Python home configuration as a standalone Home Manager setup."
weight: 1
---

Minix turns one typed `home.py` file into a standalone Home Manager configuration for your Linux account. It runs with Nix and a systemd user manager, with or without a Basix system.

{{< cards >}}
{{< card title="Quickstart" href="getting-started/quickstart/" >}}
Install Minix, create a workspace, and apply your first home configuration.
{{< /card >}}
{{< card title="Workspace basics" href="getting-started/workspaces/" >}}
Learn how Minix finds a workspace and stores its generated files.
{{< /card >}}
{{< card title="Compile without applying" href="guides/compile/" >}}
Regenerate the Home Manager files without building or switching your home.
{{< /card >}}
{{< card title="Python API" href="reference/home-python/" >}}
Review the fields and components available in `home.py`.
{{< /card >}}
{{< card title="Runtime contracts" href="guides/runtime-contracts/" >}}
See how a Minix home uses services provided by a Basix system.
{{< /card >}}
{{< /cards >}}
