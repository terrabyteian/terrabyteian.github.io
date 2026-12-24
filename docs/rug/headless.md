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
| `apply` | `terraform plan`, then `terraform apply` of that plan | [shows what the plans change and asks](#reviewing-before-an-apply) in between. With `-y`: `terraform apply -auto-approve` |
| `destroy` | `terraform plan -destroy`, then `terraform apply` of that plan | the same. With `-y`: `terraform destroy -auto-approve` |
| `exec <cmd> [-- args...]` | arbitrary subcommand | never prompts for confirmation |
| `list` | prints the config file in use and discovered modules, then exits | takes `--filter` and `--exclude`, to preview what they select; names any skipped [git worktrees](reference/modules.md#git-worktrees) on stderr |

`exec` runs anything the binary supports — `rug exec validate --all`, for
example. Put rug's own flags before the subcommand's arguments: see
[`rug exec`](reference/cli.md#rug-exec).

## Flags

For `init`, `plan`, `apply`, `destroy` and `exec`:

| Flag | Description |
|---|---|
| `--filter <string>` | Only run on modules whose path, as shown by `rug list`, contains this substring. Repeat it to add modules: one that contains any of the values is selected. An empty value is an error, so an unset variable in a script cannot select everything |
| `--exclude <string>` | Leave out modules whose path contains this substring, whatever `--filter` or `--all` selects. Can be repeated. An empty value is an error, and so is one that matches no module: a typo stops the run instead of running the module you meant to protect |
| `--all` | Run on all discovered root modules — also what happens when `--filter` is omitted |
| `--parallelism <N>` | How many modules to run at once, at least 1. Overrides `parallelism` in `rug.toml` for this run |
| `-y` / `--yes` | Don't plan first and don't ask (apply and destroy; not accepted by `exec`) |

## Examples

```sh
rug --dir infra/ plan --all
rug --dir infra/ apply --filter vpc        # plan, review, then apply that plan
rug --dir infra/ apply --filter vpc -y     # for CI: apply without asking
rug --dir infra/ plan --filter network --filter dns --exclude prod
rug --dir infra/ plan --all --parallelism 8 -- -lock=false -var-file=prod.tfvars
rug --dir infra/ exec validate --all
rug --dir infra/ list --exclude prod
```

## Reviewing before an apply

Without `-y`, `apply` and `destroy` plan every selected module first, list what
the plans change, and ask once:

```
About to run APPLY on 2 of 3 modules:
  • platform/dns                 +1 ~0 -2
  • platform/networking          no changes, skipped
  • platform/networking/subnets  outputs only

Total: +1 ~0 -2

Continue? [y/N]
```

`y` applies exactly those plans, whatever you edit in the meantime. Any other
answer, or a closed stdin, applies nothing and exits `1`.

- If any plan fails, rug applies nothing and exits `1` without asking.
- If no module has changes, it says so and exits `0` without asking.
- `changes unknown` means that rug found no counts in the output, as with `-json`.
  The plan is applied if you say `y`.
- If something else changed the state before you answered, the apply fails with
  terraform's own message about a stale plan.

Sometimes rug can't plan first. It then says why, asks with only the module names,
and runs `apply -auto-approve` or `destroy -auto-approve` on all of them. This
happens if:

- a selected module uses the `remote` backend, which can't save a plan that runs
  remotely. A `cloud` block can, with OpenTofu or with Terraform 1.6 or later;
- an [extra argument](#extra-arguments) can't be combined with a saved plan.

## Extra arguments

Every command that runs terraform passes on what follows `--`, after the arguments
rug adds itself. rug's own flags go before it:

```sh
rug plan --all -- -lock=false -var-file=prod.tfvars
rug init --filter vpc -- -upgrade
```

Each task runs in its module's directory, so a relative path is resolved there.

Before `--`, `--parallelism` and `--exclude` are about modules. After it,
`-parallelism=N` limits the resources each terraform works on at once, and
OpenTofu's `-exclude=ADDRESS` leaves out a resource.

`rug plan` refuses `-detailed-exitcode`. It makes terraform exit `2` when a plan has
changes, which rug would report as a failure. If the flag is in `TF_CLI_ARGS_plan` or
`TF_CLI_ARGS`, rug turns it off for every plan it runs, in the TUI too. `-json` works,
but leaves the resource counts out of the summary.

### With `apply` and `destroy`

The confirmation prompt shows the extra arguments, because they can change what you
approve: `rug apply -- -destroy` destroys. Without `-y`, rug passes each one to the
step it is for:

| Arguments | Go to |
|---|---|
| `-var`, `-var-file`, `-target`, `-target-file`, `-exclude`, `-exclude-file`, `-replace`, `-refresh`, `-refresh-only`, `-destroy` | the plan |
| `-lock`, `-lock-timeout`, `-parallelism`, `-input`, `-json`, `-no-color`, `-compact-warnings`, `-concise`, `-show-sensitive`, `-deprecation`, `-consolidate-warnings`, `-consolidate-errors` | the plan and the apply |
| `-auto-approve`, `-suppress-forget-errors` | the apply |
| anything else, such as a saved plan (`rug apply -- tfplan`) | no plan first: rug asks without showing changes |

An ephemeral variable is needed in both steps: set it with `TF_VAR_<name>`.

The two steps read `TF_CLI_ARGS_plan` and `TF_CLI_ARGS_apply`, for a destroy as
well. With `-y` there is one step, which reads `TF_CLI_ARGS_apply` for `apply` and
`TF_CLI_ARGS_destroy` for `destroy`. So that none of your arguments gets lost, rug
doesn't plan first either if:

- `TF_CLI_ARGS_apply` or `TF_CLI_ARGS` has an argument that is not for the apply of a
  saved plan, such as `-var-file` or `-target`. Put it in `TF_CLI_ARGS_plan` instead.
- `TF_CLI_ARGS_destroy` is set and you run `rug destroy`.

## Output

stdout carries only the `[module] …` lines of terraform's own output, so it is
safe to pipe or parse. rug's own messages go to stderr: when every task has
finished it prints a summary, one row per module in the order they were
listed — status, duration and, for `plan`, `apply` and `destroy`, the resource
counts (`outputs only` for a plan that only saves new output values) — and a
one-line total:

```
rug: summary
  platform/dns                 success  0.2s  +1 ~0 -0
  platform/networking          success  0.2s  +1 ~0 -0
  platform/networking/subnets  failed   0.1s
rug: 3 modules: 2 succeeded, 1 failed in 0.3s, +2 ~0 -0
```

After a [review](#reviewing-before-an-apply) the summary is about the apply, and
leaves out the modules that were skipped. An `apply` or `destroy` that fails has no
counts, because terraform doesn't say how far it got.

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
| `0` | Every task succeeded, or there was nothing to apply |
| `1` | A task failed, you declined, no modules were selected, or a `--filter` or `--exclude` value was refused — a failed plan fails the pipeline |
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

To apply in CI, use `rug apply -y`: without `-y` it waits for an answer, and applies
nothing if stdin is closed.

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

The same goes for the plans that `apply` and `destroy` make first: after a signal
nothing is applied. At the confirmation prompt a signal ends rug at once, with the
same exit code. Closing the terminal there exits `129`, even if you had typed `y` but not
pressed ++enter++.

!!! warning "A second signal is a hard kill"

    Send the signal a second time to kill whatever is still running. terraform
    gets no chance to clean up and can leave a state lock behind.

rug never escalates by itself in headless mode, so if your CI kills a cancelled
job after a grace period, make that period long enough for terraform to finish
the operation it is in the middle of.

`nohup rug …` survives a closed terminal: rug leaves SIGHUP ignored when it was
started that way.
