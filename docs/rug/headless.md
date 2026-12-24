---
render_macros: true
---

# Headless mode

The same engine without the UI: output streams with a per-module prefix, and
the exit code tells CI what happened.

<figure class="tb-demo">
  <video controls muted loop playsinline preload="none" data-text="/assets/rug/demo-headless.json" data-poster="0.92" poster="/assets/rug/demo-headless.jpg" aria-label="rug list, then a filtered headless plan streaming per-module output">
    <source src="/assets/rug/demo-headless.mp4" type="video/mp4">
  </video>
</figure>

!!! note

    `--dir` must come **before** the subcommand.

## Subcommands

| Subcommand | What it runs | Notes |
|---|---|---|
| `init` | `terraform init` | |
| `plan` | `terraform plan` | |
| `apply` | `terraform apply -auto-approve` | prompts for confirmation unless `-y` |
| `destroy` | `terraform destroy -auto-approve` | prompts for confirmation unless `-y` |
| `exec <cmd> [args...]` | arbitrary subcommand | |
| `list` | prints the config file in use and discovered modules, then exits | |

`exec` runs anything the binary supports — `rug exec validate --all`, for
example.

## Flags

For `init`, `plan`, `apply`, `destroy` and `exec`:

| Flag | Description |
|---|---|
| `--filter <string>` | Only run on modules whose path, as shown by `rug list`, contains this substring. An empty value is an error, so an unset variable in a script cannot select everything |
| `--all` | Run on all discovered root modules — also what happens when `--filter` is omitted |
| `-y` / `--yes` | Skip confirmation prompt (apply and destroy; not accepted by `exec`) |

## Examples

```sh
rug --dir infra/ plan --all
rug --dir infra/ apply --filter vpc -y
rug --dir infra/ exec validate --all
rug --dir infra/ list
```

To pass arguments through to the subcommand, see
[`rug exec`](reference/cli.md#rug-exec).

## Output

stdout carries only the `[module] …` lines of terraform's own output, so it is
safe to pipe or parse. rug's own messages go to stderr: when every task has
finished it prints a summary, one row per module in the order they were
listed — status, duration and, for `plan`, `apply` and `destroy`, the resource
counts — and a one-line total:

```
rug: summary
  platform/dns                 success  0.2s  +1 ~0 -0
  platform/networking          success  0.2s  +1 ~0 -0
  platform/networking/subnets  failed   0.1s
rug: 3 modules: 2 succeeded, 1 failed in 0.3s, +2 ~0 -0
```

A run of a single module gets that total as one line
(`rug: platform/dns: success in 0.2s, +1 ~0 -0`). The summary is also printed
when a signal stops the run, and `rug list` prints none.

### Colour

terraform and tofu colour their output even when it is piped. rug removes those
escape codes unless stdout is a terminal, so `rug plan --all > plan.log` and
`| grep` get plain text. Set `NO_COLOR` to any non-empty value to strip them on
a terminal too. The summary on stderr follows the same rule for stderr. The TUI
always shows colour.

## Exit codes

| Code | Meaning |
|---|---|
| `0` | Every task succeeded |
| `1` | A task failed, or no modules matched the filter — a failed plan fails the pipeline |
| `2` | Invalid command line |
| `130` / `143` / `129` | rug was stopped by SIGINT (++ctrl+c++) / SIGTERM / SIGHUP: `128` plus the signal number |

## In CI

A GitHub Actions job that plans every module on each pull request, and fails
if any plan fails:

```yaml
name: plan
on: pull_request

jobs:
  plan:
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4

      - uses: opentofu/setup-opentofu@v1
        with:
          tofu_wrapper: false

      - name: Install rug
        run: |
          curl -fsSL https://raw.githubusercontent.com/terrabyteian/rug/master/install.sh | RUG_VERSION={{ rug_version }} sh
          echo "$HOME/.local/bin" >> "$GITHUB_PATH"

      - run: rug --dir infra/ init --all
      - run: rug --dir infra/ plan --all
```

Give the job whatever credentials your backends and providers need; tasks
inherit the job's environment.

The plan output is on stdout with a `[module]` prefix on every line, and the
summary is on stderr, so both show in the job log. To keep the plans as an
artifact, redirect stdout: `rug --dir infra/ plan --all > plan.log`.

## Stopping a headless run

++ctrl+c++, a CI job cancel or timeout (SIGTERM) or a closed terminal (SIGHUP)
does not abandon terraform mid-run. rug sends every running task a single
interrupt — what one ++ctrl+c++ does to terraform run by hand — so it stops
gracefully and releases its state lock. rug keeps streaming output until every
task has exited, prints how many were cancelled, and exits with the signal's
code from the table above. Tasks that had not started yet never start.

!!! warning "A second signal is a hard kill"

    Send the signal a second time to kill whatever is still running. terraform
    gets no chance to clean up and can leave a state lock behind.

rug never escalates by itself in headless mode, so if your CI kills a cancelled
job after a grace period, make that period long enough for terraform to finish
the operation it is in the middle of.

`nohup rug …` survives a closed terminal: rug leaves SIGHUP ignored when it was
started that way.
