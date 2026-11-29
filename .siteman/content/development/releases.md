---
title: "Release process"
description: "Understand how Minix checks, records, and tags a release."
weight: 20
---

The release job checks the package version, Python lock, Nix lock, and the pinned Home Manager pair. It writes provenance and a changelog entry, then makes a release commit and an annotated tag.

## Run the release job

Use a clean checkout whose `pyproject.toml` version matches the tag:

```sh
devenv shell -- scripts/release.sh v0.6.2
```

The job requires a green Testee status. It does not push. Verify the release commit, then push the tag and release branch as the job instructs.

The version also appears in `src/minix/__init__.py`. Keep it aligned with `pyproject.toml` and `uv.lock`.
