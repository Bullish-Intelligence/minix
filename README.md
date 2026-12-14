# minix

minix is the home layer of Basix v2. One person writes a `home.py` file in typed Python, on
generated Home Manager classes. minix compiles it to `home.json` and applies it as a standalone
Home Manager configuration. The `minix` command has five verbs: `init`, `apply`, `compile`, `undo`,
and `update`. minix runs on any Linux host with Nix and a systemd user manager, with or without Basix.
The workspace is `~/minix` by default. If you keep it elsewhere, set `MINIX_WORKSPACE` to its folder. `minix init` makes that folder (and its parents) too.

A workspace can be a git linked worktree, for example a gitman workspace. `apply`, `compile`, `undo`, and `update` work in it.
Each worktree keeps its own log and build links in its git folder. All worktrees of one repository share one lock,
because they change one home. A save commit goes to the HEAD of the worktree that runs the command.

## Compile without applying

`minix apply` makes the generated files `home.json`, `flake.nix`, and `flake.lock` from `home.py`. Then it builds the
home, switches to it, checks the units, and saves the files in one commit. The flake guard (`lib/guard.nix`) stops an
evaluation when `home.json` does not match `home.py`. So a check that evaluates the home fails after an edit of
`home.py` until the generated files are new.

To make one flake input use a root input, add `minix-follows.json` beside `home.py`:

```json
{"nix-agent-config": {"pytuin": "pytuin"}}
```

The keys name the root input, its child input, and the root input to follow. Both root inputs must be declared in
`home.py`. Minix validates the child input and writes the follows line when it compiles.

`minix compile` makes the generated files and stops there. Use it where you must not change the live home, for example
in a gitman lane:

```bash
minix compile            # in the lane: regenerate home.json, flake.nix, and flake.lock
testee verify            # the evaluation passes: the guard finds fresh files
# commit the lane, land it on main
minix apply              # in the main checkout: build, switch, check, save
```

`minix compile` runs the compile step of `apply`, with the same refusals:

- It finds the workspace like `apply`: `--dir`, else the current folder, else `$MINIX_WORKSPACE`, else `~/minix`.
- It takes the same lock as `apply`. Only one `minix` command runs at a time for all worktrees of one repository.
- It writes the stub `flake.nix` when the `Input` calls changed. It runs `nix flake lock` when the stub changed or no
  `flake.lock` exists. So a new input, or an input whose URL moved, gets a new lock entry. An input that did not change
  keeps its locked revision. A new or moved input needs the network. `minix update NAME` moves a locked revision.
- It makes the input packages that the compiler reads, builds the compiler, and runs it.
- It checks that `home.json` holds the digest of the current `home.py`. When it does not, `minix compile` exits with 2.
- It never builds the activation package, never switches, never checks the units, and never runs `systemctl`.
- It makes no commit. `apply` saves a home that runs, and `compile` has not run it. The new files stay in the working
  copy, and `git add -A` has staged them (Nix reads tracked files only). Commit them with `home.py`.
- It prints the generated files that changed, or says that they are current.
- It exits with 0 when the files are new. A failure exits with 1 (another command holds the lock, or the folder is not a
  workspace) or 2 (the compile, the lock, or a refusal stopped it). `--verbose` shows every command and its output.

`minix apply` in the main checkout runs the whole sequence again, so it never trusts the files of a lane.

This repository holds only the empty scaffold. The `minix` command prints its help and its version.

## Checks before the switch

A home can declare checks. A check is a command that must pass before `minix apply` switches to the new home.
Declare each one with `Check(name, command)` in the `checks` field of `Home`:

```python
home = Home(
    user="learner",
    state_version="26.11",
    checks=[Check("config-readable", ["sh", "-c", 'test -s "$MINIX_BUILT/home-files/.config/demo/demo.conf"'])],
)
```

`minix apply` runs the checks after the build and before the switch, in the order of the list:

- The command is a list of words. No shell runs. To run a script, write `["sh", "-c", "..."]`.
- The command starts in the workspace folder.
- `MINIX_BUILT` holds the path of the built home generation. `$MINIX_BUILT/home-path/bin` holds its programs.
  `$MINIX_BUILT/home-files` holds its files, for example `home-files/.config/...`.
- A check that exits with a code other than 0 stops the apply with exit code 2. minix prints the name of the
  check, its exit code, and the last 20 lines of its output. It switches nothing and saves nothing.
- minix stops at the first failed check. A later check does not run.
- minix runs the checks only when the apply switches. It skips them when the built home is the running home.
  `minix undo` runs them too. `minix compile` never runs them.
- There is no option to skip a check. To remove a check, edit `home.py`.

## Run-time contracts with a Basix host

minix emits Home Manager only. Basix emits NixOS only. Neither layer needs the other to build.
At run time, a home may use a thing of a Basix host only when it skips or falls back cleanly without it.

- **Linger.** The Basix core turns linger on for the account. With linger, user services and user timers run with
  no login. Without it, they run only while the person is logged in. When linger is off, `minix apply` prints a
  warning and names `loginctl enable-linger USER`. It still applies the home.
- **Login shell.** `Zsh()` sets up zsh and its completion in the home. The system sets the login shell, not
  minix. `minix apply` prints a warning when the login shell is not zsh. A Basix host also runs a system
  `compinit`, unless `enableGlobalCompInit` is off in `system.py`.
- **Defaults in `/etc/xdg`.** The Basix desktop profile puts a default Hyprland file and a default Noctalia file
  there. A file in your home wins. `Hyprland` loads `/etc/xdg/hypr/hyprland.lua` when it exists, then your settings.
  Without it, `Hyprland` loads the base look of minix. `Noctalia` writes only the settings that you set.
- **Firewall rules for user ports.** A home service may listen on a port. Only the system layer opens the
  firewall for it: write a port in `system.py`. minix opens no port. Without that rule, only the machine itself
  reaches the port. On a host with no firewall, any host may reach it.

A home unit uses a system thing only behind a condition or a fallback. A failed `only_if_exists` condition skips the
unit. It does not fail the unit.

```python
home = Home(
    user="learner",
    state_version="26.11",
    services=[
        Service(
            "report",
            program=pkgs.python3,
            args="report.py",
            only_if_exists=["/run/postgresql"],  # a system folder: the unit is skipped without it
        ),
    ],
)
```

`after` and `wants` work for user units only. The user manager does not see system units. To wait for a system thing,
use a condition or a `pre_start` step that waits with a bound.

## More unit settings

`Service` has three more settings. Each writes one systemd key.

- `description="Text"` writes `Description=`. The default is `minix service NAME`. Write one line.
- `requires=["db"]` writes `Requires=`, like `wants`. A required unit that fails to start stops this service from
  starting. `requires` does not set the order, so add the same names to `after`.
- `environment_file="~/.config/app/env"` writes `EnvironmentFile=`. A leading `-` means the service also starts when the
  file is missing.

A socket unit goes in `options=[...]`. A `Service` orders itself after it with `after` and `requires`:

```python
from pynix_hm.systemd.user import User, User_Automounts_Value

home = Home(
    user="learner",
    services=[Service("daemon", program=pkgs.python3, args="serve.py", after=["daemon.socket"], requires=["daemon.socket"])],
    options=[User(sockets={"daemon": User_Automounts_Value(Socket={"ListenStream": "%t/daemon.sock"})})],
)
```

For a key that `Service` has no setting for, write a second piece for the same unit name in `options=[...]`. Home Manager
joins the two pieces. For example, `User(services={"daemon": User_Services_Value(Unit_X_SwitchMethod="keep-old")})` adds
`X-SwitchMethod=keep-old` to the `[Unit]` section of `daemon`. A key that both pieces set is an error.

## A package from a Nix file

`program` takes a package of the package list (`pkgs.NAME`) or a `Native` package. A `Native` package comes from a Nix file
in the workspace. Nix finds the main program of the package from its `meta.mainProgram`, so `file=` is optional.

```python
Service("daemon", program=Native("pkg.nix", ["daemon"]))
```

The file `pkg.nix` gives the package:

```nix
{ pkgs, ... }: { daemon = pkgs.writeShellScriptBin "daemon" "true"; }
```

Give `file=` when the package has no `meta.mainProgram`. Without `meta.mainProgram`, Nix warns and guesses the name of
the program from the name of the package. `file="NAME"` runs `bin/NAME` of the package and avoids the guess:

```python
Service("daemon", program=Native("pkg.nix", ["daemon"]), file="daemon")
```

## A service from a flake input

An `Input` can offer packages. `minix apply` and `minix update` make a Python package for each input. Its name is
`pynix_` plus the input name, with `_` for `-`. The module `pkgs` of that package holds one object, named after the input
with `_pkgs` at the end. For the input `nix-demo`, the package is `pynix_nix_demo` and the object is `nix_demo_pkgs`:

```python
from minix_config import *
from pynix_nix_demo.pkgs import nix_demo_pkgs

home = Home(
    user="learner",
    inputs=[Input("nix-demo", "github:example/nix-demo")],
    services=[Service("daemon", program=nix_demo_pkgs.daemon)],
)
```

The service runs the main program of the package `daemon` of the input `nix-demo`. It never runs a package of the same
name from `pkgs`. A package of a pinned nixpkgs (`NixpkgsPin`) works the same way. `Step` and `Bind` take the same
packages. The Python package of an input exists after the first `minix apply` or `minix update` that sees the `Input`.
Before that run, your editor cannot find the import.

## Python code from a flake input

`python="DIR"` makes the Python code of an input importable in `home.py`. `DIR` is a folder of the input, for example
`"src"`. Use `"."` for the root of the input. The input can be a flake or not (`flake=False`).

```python
from minix_config import *
from comps import motd

home = Home(
    user="learner",
    inputs=[Input("comps", "github:me/comps", python="src")],
    files=[motd("Welcome back")],
)
```

Every folder of `DIR` with an `__init__.py` is a package. Every file `NAME.py` is a module. The name must not start with
`_`. Two inputs must not give the same name. The name must not be one of `minix_config`, `pynix_NAME`, `pydantic`, or
`nixdantic`, and must not be in the standard library.

`flake.lock` pins the code. It changes only after `minix update comps`. The code can import the standard library,
`pydantic`, `nixdantic`, `pynix_pkgs`, `pynix_native`, `minix_config`, and `pynix_hm`. It cannot import other packages.
Write a package for both layers (minix and Basix) in two parts. Keep the shared part free of `minix_config` and
`basix_config`.

The code exists after the first `minix apply` or `minix update` that sees the `Input`. Before that run, your editor
cannot find the import.

### The two layers pin one input at different revisions

A Basix machine and a minix home can both pin the same input with `python=`. The pins can sit at different revisions. Then
`minix apply`, `minix undo`, and `minix update` print one line for each such input:

```text
warning: the input `comps` is at 1a2b3c4 in your home, but the system has 5d6e7f8. The Python code of the two pins can differ. To make them the same, update the side that is behind.
```

The line is a warning only. The command goes on and its exit code does not change. Two pins name the same input when the
repository is the same. The input name can differ.

To make the pins the same, run `minix update NAME` for the home, or `basix update NAME` for the system, on the side that is
behind. Then apply on that side. You can also leave the pins as they are when the two parts of the code do not share data.

minix reads the file `/run/current-system/etc/basix/python-pins.json` of the system that runs now. It never reads a Basix
workspace. It prints nothing when the file is missing or damaged (a host that does not run Basix, or a Basix that did not
apply since it learned to publish the file).

## Develop

```bash
devenv shell          # enter the project environment
uv sync               # fill the virtual environment
testee verify         # run every check from the repository root
```

Run `testee verify` outside `devenv shell`. The `setup:sync` task runs `uv lock --check`.

## Build

```bash
nix build .#minix
./result/bin/minix --help
```

The flake builds the package from `uv.lock` with uv2nix.

## Zellij

`TerminalWorkspace` installs the Zellij of the `pyllij` flake input (`packages.<system>.zellij`), not the Zellij of
nixpkgs. pyllij defines and measures that package, so minix installs exactly the Zellij that pyllij tests against.
`lib/home.nix` fills the option `minix.zellijPackage` from the input, and the capability reads that option. To move
Zellij, change the package in pyllij first. Then bump the `pyllij` tag in `flake.nix` and run `nix flake update pyllij`.
The Nix check `zellij` in `scripts/check_nix.py` and `tests/test_zellij_source.py` guard the pin.

## Release

```bash
devenv shell -- scripts/release.sh v0.1.0-rc.1
```

The job needs a GREEN `testee status` for the commit at HEAD. It checks the locks and the pair of `pynix_hm` with
Home Manager and nixpkgs, writes `provenance/` and `CHANGELOG.md`, makes one release commit, and makes the annotated
tag. It never pushes. It prints the two push commands. The release commit needs a GREEN `testee verify` before you
push it.

## Contributing

Pull requests are welcome, but the author does not promise a review.

## Author

Bullish-Intelligence <242310653+Bullish-Intelligence@users.noreply.github.com>
