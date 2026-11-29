---
title: "Contribute"
description: "Set up Minix and run the repository checks before a change."
weight: 10
---

The Minix repository is a Python package with a Nix flake. It uses `uv` for Python dependencies and Testee for checks.

## Set up the environment

Enter the development shell and sync the Python environment:

```sh
devenv shell
uv sync
```

Run the required checks from the repository root:

```sh
testee verify
```

The repository task list includes lint, format, type, and full test checks. `testee verify --profile quick` runs the quick profile.

Pull requests are welcome. The project does not promise a review.
