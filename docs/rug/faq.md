# FAQ

## Does rug order runs by dependency?

No. rug does not read how modules relate to each other. It runs the modules
you select in parallel, up to [`parallelism`](configuration.md#rugtoml) at a
time.

When order matters, stage the runs yourself. In the TUI, apply one row at a
time with `A`, or mark a subset and apply that. Headless, chain the commands:

```sh
rug apply --filter network -y && rug apply --filter cluster -y
```

## How do I pass extra arguments, such as `-var-file`?

There are two ways.

**Environment variables.** Tasks inherit rug's environment, so terraform's own
`TF_CLI_ARGS_<command>` variables work in the TUI and headless alike:

```sh
TF_CLI_ARGS_plan="-var-file=prod.tfvars" rug
```

Each task runs in its module's directory, so a relative path is resolved
there. Use an absolute path to share one file between modules.

Scope the variable to the command, as above. A plain `TF_CLI_ARGS`, or
`TF_CLI_ARGS_apply`, would also reach the apply of a
[cached plan](tui/cached-plans.md), and terraform refuses variables when it is
applying a saved plan.

`TF_VAR_<name>` variables work the same way and have no such catch.

**After `--`.** Headless only. Every command that runs terraform passes on what
follows `--`:

```sh
rug plan --filter vpc -- -var-file=prod.tfvars -lock=false
```

rug's own flags (`--filter`, `--all`) must come before the `--`. See
[Extra arguments](headless.md#extra-arguments) for what `apply` and `destroy` do
with them.

## Can my coding agent use rug?

Yes. Run `rug skill install` once, then ask it to plan something. It works on the
rug you have open, through `rug ctl`. See [Coding agents](agents.md).

## Do I need tmux or another multiplexer to use rug with an agent?

No. The agent can use a rug that is open in any terminal on the same machine. A
multiplexer only lets it open rug beside itself. See
[Works in any terminal](agents.md#works-in-any-terminal).

## Can an agent apply without asking me?

Not through `rug ctl`. An apply, destroy, `init -upgrade` or force-unlock waits
until you press `y` in rug, and no flag or setting skips that. It is a guardrail,
not a security boundary: an agent with a shell can still run `tofu apply` itself,
so keep limiting its credentials and permissions.

## Does rug support workspaces?

There is no workspace picker in rug. Because tasks inherit the environment,
you can select a workspace for a whole run with terraform's `TF_WORKSPACE`:

```sh
TF_WORKSPACE=staging rug plan --all
```

The [state explorer](tui/state-explorer.md) shows the same workspace: the one
in `TF_WORKSPACE`, or else the one last chosen with `workspace select`.

## Why doesn't rug find my modules?

Run `rug list` in the directory you start rug from. There are two common reasons:

- **They are library modules.** rug runs a module once it has a `backend` or
  `cloud` block, a lock file or local state. See
  [What counts as a module](reference/modules.md#what-counts-as-a-module).
- **They are in a git worktree.** rug doesn't look inside linked worktrees below
  the start directory. Start it in the worktree instead. See
  [Git worktrees](reference/modules.md#git-worktrees).

## Does rug work with terragrunt?

No. rug discovers directories that contain terraform configuration files and
runs the terraform or tofu binary in them. A directory holding only a
`terragrunt.hcl` is not found, and rug has not been built for or tested with
terragrunt as its binary.

## How does rug get my cloud credentials?

From the environment it is started in. rug does not manage credentials; tasks
see the same variables, profiles and agent sockets your shell does.

## Why did a task fail instead of asking me for input?

Tasks never get access to your terminal, so nothing can prompt. A variable
with no value, or an ssh key that needs a passphrase during `init`, fails with
an error in the task's output. Set the variable, or load the key into
`ssh-agent`, and run it again. See
[Never waits on a prompt](tui/running.md#never-waits-on-a-prompt).

## A run left a state lock behind. How do I clear it?

On the Select screen, clear any marks, highlight the module and press `U`. On
the Run screen, `U` covers the marked rows, or all of them if none are marked. rug
shows who holds the lock, for which operation and since when, and clears it after
you confirm.

rug learns of a lock from a task that failed on it. If `U` says it has seen none,
run a plan: if there is a lock, that plan fails on it and `U` can then clear it.

A lock on local state or in the `pg` backend can't be force-unlocked. It goes away when
the process that holds it ends; then run the command again. `U` shows who holds a local
one, but Postgres doesn't say. See [Force-unlock](tui/running.md#force-unlock).

Locks are left behind only by a hard kill: a second cancel, a third `q`, or a
second signal to a headless run. A single cancel or quit lets terraform
release the lock itself.

## Are saved plans written to disk?

No. Plans can contain secrets, so rug keeps them in memory and they are gone
when rug exits. See
[Plans never touch disk](tui/cached-plans.md#plans-never-touch-disk).

## How many tasks run at once?

Four by default, across all modules. Change it with
[`parallelism`](configuration.md#rugtoml) in `rug.toml`, or with `--parallelism`
for one headless run. A single module never runs two tasks at the same time.

## Which platforms are supported?

macOS on Apple Silicon, and Linux on x86_64 and arm64. There is no Windows
support and no prebuilt Intel Mac binary. See
[Installation](installation.md#supported-platforms).
