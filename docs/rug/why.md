# Why rug

A repo with more than a handful of terraform root modules gets tedious in a
specific way. A provider bump means `init -upgrade` in thirty directories. A
shared module change means thirty plans, and reading thirty outputs. The usual
answers are a shell loop, a wall of terminal tabs, or waiting for CI.

rug is for that job: run one command across many modules, watch them all at
once, and act on the results without leaving the terminal.

## What it gives you

- **No setup.** rug works on plain terraform or tofu directories. There are no
  wrapper files to add and nothing to declare; it finds the root modules by
  looking at what is already there. See
  [Module discovery](reference/modules.md).
- **Parallel runs you can read.** Each module gets a row with its status,
  timing and resource counts, and its own output. Nothing is interleaved.
- **Review, then apply that plan.** A plan you have looked at is the plan that
  gets applied, not a fresh one made a minute later. `rug apply` on the command
  line works the same way: it plans, shows the changes and asks. See
  [Cached plans](tui/cached-plans.md) and
  [Reviewing before an apply](headless.md#reviewing-before-an-apply).
- **Safe to stop.** Cancelling, quitting, a CI timeout or a dropped ssh session
  interrupts terraform the way one ++ctrl+c++ would, so it releases its state
  locks. See [Quitting](tui/quitting.md).
- **Your coding agent works where you can see it.** An agent plans on your own
  board and reports back. Applying, destroying and unlocking wait for a key only
  you press. See [Coding agents](agents.md).
- **The same thing in CI.** The headless commands run on the same engine as the
  TUI, with output you can pipe and exit codes a pipeline can act on. See
  [Headless mode](headless.md).

## Compared with the alternatives

| | Shell loop | terragrunt `run --all` | rug |
|---|---|---|---|
| Works on plain terraform directories | Yes | Needs a `terragrunt.hcl` per unit | Yes |
| Runs modules in parallel | If you write it | Yes | Yes |
| Orders runs by dependency | No | Yes | No |
| Per-module status and output | No | Prefixed log | Board, plus prefixed log when headless |
| Interactive selection and state browsing | No | No | Yes |
| Applies the plan you reviewed | If you write it | With plan files on disk | Yes, held in memory |
| Lets a coding agent work beside you | It runs the commands itself | It runs the commands itself | On your board, with your approval |

## When rug is the wrong tool

- **Your modules must be applied in dependency order.** rug does not know how
  modules relate, and runs whatever you select in parallel. You can stage runs
  yourself (see the [FAQ](faq.md#does-rug-order-runs-by-dependency)), but if
  ordering is the main problem, a tool that models dependencies is a better
  fit.
- **You want plans and applies driven from pull requests.** rug is a tool you
  run, in a terminal or a CI job. It is not a service that comments on PRs or
  holds approvals.
- **You are on Windows.** rug runs on macOS and Linux only.
