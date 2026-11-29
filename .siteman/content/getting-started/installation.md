---
title: "Install Minix"
description: "Install the Minix command from a tagged Nix flake release."
weight: 10
---

Minix requires Nix and a systemd user manager. It runs on Linux with or without Basix.

## Install a release

Install the package from a release tag with Nix:

```sh
nix profile install github:Bullish-Intelligence/minix?ref=refs/tags/v0.6.2#minix
```

The flake also exposes `minix` as its default package. The repository README documents a local build:

```sh
nix build .#minix
./result/bin/minix --help
```

## Check the command

Print the installed version and command list:

```sh
minix --version
minix --help
```

Create a workspace with `minix init`. Minix creates the default `~/minix` folder when `MINIX_WORKSPACE` is unset.
