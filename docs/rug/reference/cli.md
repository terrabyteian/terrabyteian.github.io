# CLI

```
rug [OPTIONS] [COMMAND]
```

With no command, rug opens the [TUI](../tui/selecting.md). With one, it runs
[headless](../headless.md).

## Global options

These come **before** the command.

| Option | Description |
|---|---|
| `-d`, `--dir <DIR>` | Root directory to discover modules from. Defaults to the current directory |
| `--show-library` | Also list library modules in `rug list` |
| `-h`, `--help` | Print help |
| `-V`, `--version` | Print the version |

## Commands

### `rug init`

Runs `init` on the matching modules.

### `rug plan`

Runs `plan` on the matching modules.

### `rug apply`

Plans the matching modules, shows what would change, asks once, and applies exactly
those plans. With `-y`, runs `apply -auto-approve` instead, without planning first or
asking. See [Reviewing before an apply](../headless.md#reviewing-before-an-apply).

### `rug destroy`

The same for a destroy: plans it, shows what would go, asks once, and applies those
plans. With `-y`, runs `destroy -auto-approve` instead.

### Options for `init`, `plan`, `apply` and `destroy`

| Option | Description |
|---|---|
| `--filter <STRING>` | Only run on modules whose path, as shown by `rug list`, contains this substring. Repeat it to add modules that contain another. An empty value is an error, so an unset variable in a script cannot select everything |
| `--exclude <STRING>` | Leave out modules whose path contains this substring, even if `--filter` matches them. Can be repeated. An empty value is an error, and so is one that matches no module |
| `--all` | Run on all discovered root modules. This is also what happens when `--filter` is omitted |
| `--parallelism <N>` | How many modules to run at once, at least 1, instead of [`parallelism`](../configuration.md#rugtoml) in `rug.toml` |
| `-y`, `--yes` | Don't plan first and don't ask (`apply` and `destroy`) |

Arguments for terraform go after `--`, and rug's own options before it:

```sh
rug plan --all -- -lock=false -var-file=prod.tfvars
```

See [Extra arguments](../headless.md#extra-arguments).

### `rug exec`

```
rug exec [OPTIONS] <SUBCOMMAND> [ARGS]...
```

Runs any subcommand the binary supports on the matching modules. It takes
`--filter`, `--exclude`, `--all` and `--parallelism` like the commands above.

Arguments for the subcommand go after `--`. You can leave the `--` out if the first one
is not a flag:

```sh
rug exec validate --all
rug exec plan --filter vpc -- -var-file=prod.tfvars
rug exec --filter vpc state list
```

rug's own options go before those arguments. After them they are an error, because
terraform would get the filter and every module would run:

```
$ rug exec state list --filter vpc
Error: --filter is after the arguments for `state`, where rug doesn't read it; put it before `state`, or put `--` before `state` to pass it to terraform
```

If terraform has an option of the same name and you mean that one, put `--` before the
subcommand.

!!! warning

    `exec` never asks for confirmation. `rug exec apply -- -auto-approve` runs
    at once on every matching module.

### `rug list`

Prints the config file in use and the discovered modules, then exits. With
`--show-library`, library modules are listed too, marked `(library)`. `--filter` and
`--exclude` preview what they select. Any skipped
[git worktrees](modules.md#git-worktrees) are named on stderr.

```sh
rug --dir infra/ list
rug --dir infra/ --show-library list
rug --dir infra/ list --filter network --exclude prod
```

### `rug ctl`

```
rug ctl [--json] [--pid <PID>] <COMMAND>
```

Talks to a rug that is open in another terminal. The commands, and the exit codes
they use in place of the ones below, are in
[Working with coding agents](../agents.md#commands).

### `rug skill`

`rug skill install` teaches your coding agents to use rug, and `rug skill show`
prints the guide they follow. See
[Set up your agent](../agents.md#set-up-your-agent).

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Every task succeeded, or there was nothing to apply |
| `1` | A task failed, you declined, no modules were selected, or rug hit an error |
| `2` | Invalid command line |
| `130` / `143` / `129` | rug was stopped by SIGINT / SIGTERM / SIGHUP |

See [Headless mode](../headless.md#exit-codes) for details.

## Environment variables

| Variable | Effect |
|---|---|
| `TF_BINARY` | Name on PATH, or absolute path, of the terraform/tofu binary; overrides `binary` in `rug.toml` |
| `TF_DATA_DIR` | rug looks there instead of in `.terraform`, relative to each module as terraform does |
| `TF_INPUT` | Tasks run with `TF_INPUT=0` unless you set this yourself |
| `NO_COLOR` | Any non-empty value strips colour from headless output on a terminal too |

Tasks inherit the rest of rug's environment, so terraform's own variables
(`TF_VAR_*`, `TF_CLI_ARGS_*`, `TF_WORKSPACE`) and your cloud credentials reach
every task. The one thing rug overrides is
[`-detailed-exitcode`](../headless.md#extra-arguments) in `TF_CLI_ARGS_plan` or
`TF_CLI_ARGS`.
