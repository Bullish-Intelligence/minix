# Changelog

## Unreleased

## 0.8.0 (2026-12-14)

### Changed

- `minix init` and the stub pin the release tag of the running minix, `?ref=refs/tags/vX.Y.Z`. The `release` branch
  channel is gone: the branch stays on the remote at v0.7.0 and moves no more. To move to a new release, change the tag
  in `flake.nix` and run `minix update`.
- `minix --version` and `__version__` read the version from the package metadata. The version lives only in
  `pyproject.toml` and `CHANGELOG.md` (decision 056).
- `minix update` names a release by the tag of the lock. A pin that follows a branch has no tag, so minix names it by
  the short revision. It no longer reads the `version` of the source, or `provenance/inputs.json`.
- The pair check (the Home Manager and the nixpkgs that `pynix_hm` records against `flake.lock`) is the check `lockpair` of
  `scripts/check_nix.py`, which the required Testee task `test:full` runs. Every commit proves it.
- The changelog headings follow the form of `pm-stack cycle`: `## VERSION (YYYY-MM-DD)`.

### Removed

- `scripts/release.sh`, `scripts/fold_changelog.sh`, and `provenance/`. Release with `pm-stack cycle minix VERSION`.

## 0.7.0 (2026-12-14)

```text
minix 0.7.0 (pynix pynix-v0.8.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.6.3. Commits since then: 3.
- Bump version to 0.7.0
- Run checks with the built home first in PATH; fold Unreleased into a release
- Run the checks of home.py before the switch
```

- Add `Check(name, command)` and the `checks` field of `Home`. `minix apply` runs each check on the built home, after
  the build and before the switch, with `MINIX_BUILT` set to the built home. A failed check stops the apply with exit
  code 2 and prints the name of the check. No option skips a check. The programs of the built home
  (`$MINIX_BUILT/home-path/bin`) come first in `PATH`, so a check tests the built home, not the running home.
- Fold the `## Unreleased` section into the new section of a release. `scripts/release.sh` calls
  `scripts/fold_changelog.sh`. The `## Unreleased` heading no longer stays below the new release heading.

## 0.6.3 (2026-12-04)

```text
minix 0.6.3 (pynix pynix-v0.8.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.6.2. Commits since then: 2.
- Pass the old store path to the engine plan; pin pynix v0.8.0; bump to 0.6.3
- Add the portfolio showcase text
```

## 0.6.2 (2026-11-29)

```text
minix 0.6.2 (pynix pynix-v0.7.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.6.1. Commits since then: 5.
- Update version test expectation
- Add Minix documentation site
- Bump version to 0.6.2
- Configure GitHub Pages deployment
- Pin siteman v0.3.0
```

## 0.6.1 (2026-11-28)

```text
minix 0.6.1 (pynix pynix-v0.7.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.6.0. Commits since then: 3.
- Add explicit flake input follows
- Use the CopyRoom 0.9 marker name
- Ignore projectman workspaces
```

## 0.6.0 (2026-11-15)

```text
minix 0.6.0 (pynix pynix-v0.7.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.5.2. Commits since then: 3.
- Version 0.6.0
- Add minix compile: regenerate the generated files without a build or a switch
- gitignore: ignore the link plane symlinks
```

- Add `minix compile`. It regenerates `home.json`, `flake.nix`, and `flake.lock` from `home.py`, and locks the inputs
  that changed. It builds no home, switches nothing, checks no service, and makes no commit. Use it in a gitman lane,
  then run `minix apply` in the main checkout.

## 0.5.2 (2026-10-31)

```text
minix 0.5.2 (pynix pynix-v0.7.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.5.1. Commits since then: 2.
- Version 0.5.2
- Verify the Hyprland config against the built home
```

## 0.5.1 (2026-10-30)

```text
minix 0.5.1 (pynix pynix-v0.7.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.5.0. Commits since then: 4.
- Version 0.5.1
- Warn when the home and the system pin a Python input at different revisions
- Pin pynix-v0.7.0
- Test the helper NameError and failing import text
```

## 0.5.0 (2026-10-30)

```text
minix 0.5.0 (pynix pynix-v0.6.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.4.2. Commits since then: 9.
- Version 0.5.0
- Document the python field of Input
- Build the Python code of an input into the input packages
- Pin pynix-v0.6.0
- Test that the programs error names every program
- Name the file of an error in a helper module
- Refuse an Input that discovery did not read from home.py
- Clear NIX_PYTHONPATH in the compiler wrapper
- Check the input packages again at evaluation
```

## 0.4.2 (2026-10-30)

```text
minix 0.4.2 (pynix pynix-v0.5.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.4.1. Commits since then: 9.
- Version 0.4.2
- Fix the VM checks: copy the lock sources without a signature check
- Let a Native program omit file=
- Run the package of an input or a pin, not the nixpkgs package of the same name
- Let minix update, apply, and undo run in a git worktree
- Pin pynix-v0.5.0
- Document Native, the unit fields, sockets, and the second piece of a unit
- Prove that a second piece of a unit merges, and that Native runs
- Let Service and Step run a Native package, and add three unit fields
```

## 0.4.1 (2026-10-30)

```text
minix 0.4.1 (pynix pynix-v0.4.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.4.0. Commits since then: 3.
- Version 0.4.1
- Pin pynix-v0.4.0
- Let ~/ in args name a path in the home
```

## 0.4.0 (2026-10-29)

```text
minix 0.4.0 (pynix pynix-v0.3.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.3.2. Commits since then: 6.
- Version 0.4.0
- Add Zsh: the home owns zsh completion
- Add Timer: a Service can start on a calendar
- README: list the run-time contracts with a Basix host
- Add typed unit fields and Step to Service
- Emit one Home Manager value for each user unit
```

## 0.3.2 (2026-10-28)

```text
minix 0.3.2 (pynix pynix-v0.3.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.3.0. Commits since then: 8.
- Version 0.3.2
- Let minix init make the folder of MINIX_WORKSPACE
- Release v0.3.1: provenance and changelog
- Version 0.3.1
- Let MINIX_WORKSPACE name the default workspace folder
- Test the stub fallback with a hash that no failed fetch leaves in the store
- Install the Zellij of the pyllij input through TerminalWorkspace
- README: say that pull requests are welcome and review is not promised
```

## 0.3.1 (2026-10-28)

```text
minix 0.3.1 (pynix pynix-v0.3.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Previous: v0.3.0. Commits since then: 5.
- Version 0.3.1
- Let MINIX_WORKSPACE name the default workspace folder
- Test the stub fallback with a hash that no failed fetch leaves in the store
- Install the Zellij of the pyllij input through TerminalWorkspace
- README: say that pull requests are welcome and review is not promised
```

## 0.3.0 (2026-10-25)

```text
minix 0.3.0 (pynix pynix-v0.3.0; nixpkgs e7439b6, 2026-10-08; Home Manager fae6e9e)
Initial release.
```
