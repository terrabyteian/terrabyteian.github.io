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

Runs `apply -auto-approve` on the matching modules. rug lists the modules and
asks for confirmation first, unless `-y` is given.

### `rug destroy`

Runs `destroy -auto-approve` on the matching modules. rug lists the modules and
asks for confirmation first, unless `-y` is given.

### Options for `init`, `plan`, `apply` and `destroy`

| Option | Description |
|---|---|
| `--filter <FILTER>` | Only run on modules whose path, as shown by `rug list`, contains this substring. An empty value is an error, so an unset variable in a script cannot select everything |
| `--all` | Run on all discovered root modules. This is also what happens when `--filter` is omitted |
| `-y`, `--yes` | Skip the confirmation prompt (`apply` and `destroy`) |

### `rug exec`

```
rug exec [OPTIONS] <SUBCOMMAND> [-- <ARGS>...]
```

Runs any subcommand the binary supports on the matching modules. It takes
`--filter` and `--all` like the commands above.

Arguments for the subcommand go after `--`:

```sh
rug exec validate --all
rug exec plan --filter vpc -- -var-file=prod.tfvars
rug exec state --all -- list
```

!!! warning

    `exec` never asks for confirmation. `rug exec apply -- -auto-approve` runs
    at once on every matching module.

### `rug list`

Prints the config file in use and the discovered modules, then exits. With
`--show-library`, library modules are listed too, marked `(library)`.

```sh
rug --dir infra/ list
rug --dir infra/ --show-library list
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
| `0` | Every task succeeded |
| `1` | A task failed, no modules matched, or rug hit an error |
| `2` | Invalid command line |
| `130` / `143` / `129` | rug was stopped by SIGINT / SIGTERM / SIGHUP |

See [Headless mode](../headless.md#exit-codes) for details.

## Environment variables

| Variable | Effect |
|---|---|
| `TF_BINARY` | Name on PATH, or absolute path, of the terraform/tofu binary; overrides `binary` in `rug.toml` |
| `TF_INPUT` | Tasks run with `TF_INPUT=0` unless you set this yourself |
| `NO_COLOR` | Any non-empty value strips colour from headless output on a terminal too |

Tasks inherit the rest of rug's environment, so terraform's own variables
(`TF_VAR_*`, `TF_CLI_ARGS_*`, `TF_WORKSPACE`) and your cloud credentials reach
every task.
