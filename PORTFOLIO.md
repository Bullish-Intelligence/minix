Your home folder holds your shell, editor, desktop, and background services, and few people can rebuild it from memory. Minix lets you describe it in one typed Python file, `home.py`. It compiles that file and applies it as a standalone Home Manager configuration. It is the home layer of Basix v2, and it also works without Basix.

## Highlights

- `minix init`, `apply`, `compile`, `undo`, and `update` make a small command set, so the whole workflow fits in one short list.
- `minix compile` regenerates `home.json`, `flake.nix`, and `flake.lock` without building or switching, so you can prepare a change in a separate workspace and leave the live home untouched.
- `minix apply` builds the home, switches to it, checks the units, and saves the generated files in one commit.
- A guard stops evaluation when `home.json` does not match `home.py`, so stale generated files fail loudly.
- It runs on any Linux host with Nix and a systemd user manager, and the docs describe how a home falls back cleanly when a Basix system feature is missing.

## Who it is for

People who already use Nix and want their account setup in typed Python instead of hand-written Nix. It also suits Basix users who want one place for their account settings.
