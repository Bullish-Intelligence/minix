---
title: "Release process"
description: "Understand how Minix releases a version."
weight: 20
---

A release is one command. It sets the version, writes the changelog section, verifies, lands on `main`, and pushes a tag.

## Run the release

Land all work on `main` first. `CHANGELOG.md` needs text under `## Unreleased`. Then run, from the main checkout:

```sh
devenv shell -- pm-stack cycle minix VERSION
```

`VERSION` has no `v`, and it is above the current version. The command pushes the tag `vVERSION`. A tag never moves.

## Where the version lives

The version lives only in `pyproject.toml` and `CHANGELOG.md`. The `minix` command and `minix.__version__` read it from
the package metadata. No document and no test names the current version.

## The pair check

Every commit proves the pair of `pynix_hm` with the pinned Home Manager and nixpkgs. The checks `pair` and `lockpair` of
`scripts/check_nix.py` run in the Testee task `test:full`. A release needs a green verify, so it needs this proof.
