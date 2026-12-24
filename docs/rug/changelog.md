# Changelog

Notable changes in each release. Binaries and the full commit history are on
the [GitHub releases page](https://github.com/terrabyteian/rug/releases).

## 0.19.1 { #v0.19.1 }

*December 24, 2026*

Fixes only. Upgrade if you use `rug apply` or `rug destroy` without `-y`: they could
skip a module that had changes.

- A plan with changes is no longer read as having none. If an output value or a
  warning had a line like `No changes.` in it, rug could take that for the plan's
  result, and `rug apply` then [skipped the module](headless.md#reviewing-before-an-apply).
  It took an unusual value, with a carriage return in it, or a warning printed with
  `-no-color`.
- The counts after an apply are what terraform reports. A multi-line output value
  that looked like a summary could replace them, on the board and in the headless
  summary.
- `-detailed-exitcode` in `TF_CLI_ARGS_plan` or `TF_CLI_ARGS`
  [no longer makes a plan with changes fail](headless.md#extra-arguments). `rug apply`
  stopped before its question, and the TUI kept no plan to apply.
- [`U`](tui/running.md#force-unlock) no longer offers to clear locks it can't clear, or
  names the wrong holder:
    - A lock in the `pg` backend can't be force-unlocked. rug said that it had worked
      while the state stayed locked. `rug ctl unlock` now refuses with `postgres_lock`.
    - With the `http` backend, a lock that someone else held could show as your own plan
      from seconds ago. It now says `holder unknown` if terraform doesn't say who has it.
    - A lock on local state that is already gone is no longer offered. Run the command
      again.
- `rug exec state list --filter vpc` is [an error](reference/cli.md#rug-exec). The filter
  went to terraform, and the command ran in every module. Put rug's flags before the
  subcommand.
- `C` on a `+` row, one that [an agent](agents.md#what-stays-yours) added to your board,
  cancels that row. It used to offer to cancel all the others.
- [Copying](tui/running.md#copying-output) works inside tmux with only
  `set-clipboard on`, and on an X11 desktop without a clipboard manager.
- In a small window the help scrolls, and key hints that don't fit are left out whole
  instead of being cut off. The [state explorer](tui/state-explorer.md) has its own help
  on `?`.
- `PgUp` and `PgDn` in the state explorer no longer skip lines, in a resource's
  attributes or in a filtered list.
- Closing the terminal while `rug apply` or `rug destroy` waits for your answer
  [exits `129`](headless.md#exit-codes), not `1`. As before, nothing is applied.

## 0.19.0 { #v0.19.0 }

*December 24, 2026*

`rug apply` and `rug destroy` show you what they will change before they ask, and
the TUI's apply dialog does too. Three things behave differently after you upgrade,
so check your scripts.

**Different after upgrading**

- `rug apply` and `rug destroy` without `-y` now
  [plan first](headless.md#reviewing-before-an-apply). They list what every plan
  changes, ask once, and apply exactly those plans. If a plan fails, nothing is
  applied. If nothing would change, rug doesn't ask and exits `0`. With `-y`
  nothing is different.
- A key in `rug.toml` that rug doesn't know [is an error](configuration.md). A
  misspelt `parallelism` used to be ignored.
- Modules inside linked git worktrees below the start directory
  [are skipped](reference/modules.md#git-worktrees). Each is another branch's copy,
  usually with the same remote state, so `rug apply --all -y` could apply an old
  branch over what is live. If you keep a bare repository with its worktrees beside
  each other, rug started above them now finds no modules and says which worktrees
  it skipped. Start it in one of them.

**New**

- The [apply dialog](tui/cached-plans.md) shows what each plan changes, with
  destroys in red, and warns if you have edited files since the plan was made.
- `/` [searches the output](tui/running.md#searching-the-output) on the Run screen,
  and `n` / `N` go from match to match.
- `f` / `F` jump between failed modules, and `!` marks them all, so `p` or `a`
  [retries just those](tui/running.md#retrying-what-failed).
- Headless runs take [`--exclude`, a repeated `--filter`, `--parallelism`](headless.md#flags),
  and [arguments for terraform after `--`](headless.md#extra-arguments), such as
  `rug plan --all -- -lock=false`. An `--exclude` that matches no module is an error,
  so a typo can't run the module you meant to protect. So is a `--filter` that
  selects nothing, as before.
- You can [leave the state explorer](tui/state-explorer.md#while-an-operation-runs)
  while a targeted apply or destroy runs, with ++tab++ to watch it or ++esc++, and
  stop a taint or `state rm` of several resources with `C`. The result gives the
  error for each one that failed.
- `U` shows which operation took the lock and how long ago, and answers when rug
  knows of no lock. A lock on local state can't be force-unlocked, so `U` and
  `rug ctl unlock` say who holds it instead.
- A plan that only changes outputs says `outputs only`. It used to show nothing.
- If rug finds only library modules, it says so and how to make one a root module.

**Fixed**

- A module with a task queued behind the running one shows the running one, as
  `apply +plan`. `C` cancels both. It used to hide the running apply and cancel
  only the queued task.
- A failed task stays in sight when another takes over its row. The row keeps a red
  `✗destroy`, and `e` shows what that task printed.
- A saved plan is dropped once an apply, a destroy, a taint or a `state rm` has
  changed the module's state. rug used to offer it, and the apply failed as stale.
- With `TF_DATA_DIR` set, the state explorer reads the workspace and backend that
  terraform uses. It could show the default workspace while a destroy ran against
  another. Modules that `init` downloaded there are no longer listed.
- The state explorer reads state that OpenTofu encrypted. It used to say there was
  none.
- Resources whose `for_each` key holds `${`, `%{` or a line break can be targeted.
- Output you have scrolled up to stays still while the task prints.
- Progress that redraws its line shows only its last state, not `10%20%100%`.
- An apply or destroy that failed no longer shows the counts it had planned.
- If a module's directory or the terraform binary is missing, the error says which.
- On macOS, a finished task could in rare cases show as running until another one
  ended.
- Task times are exact, also for tasks that take a fraction of a second.
- The first key after resizing the terminal works.

## 0.18.0 { #v0.18.0 }

*December 22, 2026*

- [Coding agents](agents.md#commands) can pick up modules they just added or
  removed, with `rug ctl refresh`. Until now they had to ask you to press `r`.
- `r` keeps the modules you marked, and the cursor stays on its module when the
  list shifts.
- A start directory that can't be read is an error. It used to look like a
  project with no modules.

Restart any rug that is still open after upgrading, or `rug ctl refresh` won't
work with it.

## 0.17.2 { #v0.17.2 }

*December 22, 2026*

**Upgrade if you use Terraform 1.14 actions.** When a plan invoked actions, rug
showed `-0` for what it would destroy, also in the dialog that asks you to
approve an agent's apply. It now shows the real count.

- Quitting no longer waits for a `state pull` that is still running.
- `U` no longer offers a lock that was already force-unlocked, or that an apply
  or destroy has taken since.
- The state explorer shows one row, not two, for a resource with an object left
  over from a failed replacement.
- ++esc++ in the state explorer clears an applied filter before it closes.
- The directory you start rug in is searched even if `ignore_dirs` names it.
- A cached plan's counts stay on the Select screen after `x` clears its task.

## 0.17.1 { #v0.17.1 }

*December 22, 2026*

- [Coding agents](agents.md#works-in-any-terminal) can open rug beside themselves
  in herdr, as they already could in tmux and Rex. In any other multiplexer or
  scriptable terminal, they are told to use its own command. If you ran
  `rug skill install` before, you don't need to run it again.

## 0.17.0 { #v0.17.0 }

*December 22, 2026*

rug works with [coding agents](agents.md). Ask one to plan some modules, watch
the plans on your own board, and approve what it wants to apply.

- `rug skill install` teaches your agents to use rug. `rug skill show` prints the
  guide they follow.
- `rug ctl` talks to a rug that is open in another terminal. It lists modules,
  tasks and cached plans, prints task output, starts `plan` and `init`, and waits
  for tasks. `--json` prints machine-readable answers.
- `rug ctl apply`, `destroy`, `unlock` and `init --upgrade` only ask. The header
  shows that a request is waiting, `o` opens it, and nothing runs until you press
  `y`.
- `rug ctl` can't cancel tasks you started or move your screen while you are
  using it, and it replaces a plan you made only with `--replace`. Tasks started through `rug ctl` are tagged
  `·ctl`, and modules it adds to your session are marked `+`.
- `control = false` in [`rug.toml`](configuration.md#rugtoml) turns this off.

## 0.16.0 { #v0.16.0 }

*December 22, 2026*

A security and reliability release. Upgrading is recommended.

**Security**

- Pasted text or a fast burst of keys can no longer confirm a destroy or apply
  before its dialog is on screen. Only `y` confirms now; ++enter++ backs out.
- Apply runs exactly the plan the dialog showed. If another plan finishes while
  the dialog is open, rug asks again.
- Terminal escape sequences in task output, directory names, resource keys and
  lock holders no longer reach your terminal. Colours in task output still do.
- rug refuses a `rug.toml` owned by another user, which could have chosen the
  binary it runs on a shared machine.
- Sensitive values are masked when an object has keys named `value` or `type`.
- Updated `serde_json`, which fixes a stack overflow when parsing hostile state
  files, and dropped 26 unused transitive dependencies.

**Fixed**

- The state explorer shows the active workspace, and reads a remote backend
  even when an old local state file is still there.
- Confirming an operation on a whole module shows how many resources it
  covers, and long dialogs keep their warnings visible.
- Pressing `C` again interrupts only what is still running, and asks
  separately before killing a task that is shutting down.
- A library module with a `terraform_remote_state` data source is no longer
  treated as a root module. Symlinked configuration files are found.
- Tasks could not always be cancelled when they left a background process
  running. `nohup rug …` survives a closed terminal.
- An empty `--filter` is an error instead of matching every module, and so is
  a `--dir` that does not exist.
- The state explorer stays fast with hundreds of child modules.
- The installer checks that the new binary runs before replacing the old one.

## 0.15.1 { #v0.15.1 }

*December 15, 2026*

- Select and Run highlight the last part of each module path in bold.
  A darker cursor row makes marks, elapsed times and resource counts easier to read.
- Run emphasizes session totals and labels the output pane with a mint badge.
- Help separates shortcut columns with a divider. Dialogs have rounded
  borders and bold titles. The layout and key bindings are unchanged.

## 0.15.0 { #v0.15.0 }

*December 11, 2026*

- Select shows how many marked modules a filter or depth limit hides.
  Folding the tree keeps the cursor on a visible module when one is available.
- Run shows the marked subset separately from session results. The output
  divider names the highlighted module, and the idle pane shows which keys
  plan the selection or just that module.
- Long paths keep their final component visible. Wide characters align with
  the board columns, and selection marks and help stay visible at 40 columns.

## 0.14.0 { #v0.14.0 }

*December 1, 2026*

- Headless runs end with a per-module summary on stderr, and colour codes are
  stripped when stdout is not a terminal.
- Quitting, SIGINT, SIGTERM and SIGHUP now shut terraform down gracefully so
  it releases its state locks. Tasks can no longer prompt on the terminal.
- The state explorer masks sensitive values in the resource view until you
  press `v`.
- Discovery finds `*.tf.json`, `*.tofu` and `*.tofu.json` modules, and treats
  a `cloud` block as a root module signal.
- The install script verifies downloads against published SHA-256 checksums.

## 0.13.3 { #v0.13.3 }

*October 1, 2026*

- Fixed targeting of resources whose `for_each` keys contain quotes or
  backslashes.
- Fixed a crash on ++ctrl+space++ with no visible modules.
- Tasks keep streaming when a command prints invalid UTF-8.
- `TF_BINARY` now overrides `rug.toml`, and `parallelism = 0` is rejected.
- The installer reports the path it actually installed to.

## 0.13.1 { #v0.13.1 }

*July 22, 2026*

- Fixed run board columns that did not line up with their header.

## 0.13.0 { #v0.13.0 }

*July 19, 2026*

- Saved plans are held in memory instead of in plan files on disk.

## 0.12.0 { #v0.12.0 }

*July 17, 2026*

- ++esc++ is reliable inside tmux and zellij.
- Output selection starts only on a drag; a plain click no longer starts one.
- The install script installs to `~/.local/bin`, with no sudo.

## 0.11.0 { #v0.11.0 }

*July 15, 2026*

- Text in the output pane can be selected and copied.
- Fixed output being cut off after a terminal resize.
- 0.11.1 fixed unreadable text on highlighted rows.

## 0.10.0 { #v0.10.0 }

*July 15, 2026*

- `rug.toml` is found by walking up the directory tree, so one file at the
  repo root applies at any depth.

## 0.9.0 { #v0.9.0 }

*July 14, 2026*

- Targeted operations from the state explorer: select a whole child module as
  one target, and run a targeted apply.
- Applying a targeted cached plan warns you and lists what it covers.

## 0.8.0 { #v0.8.0 }

*July 13, 2026*

- The TUI was redesigned around two screens: Select, then Run.

## 0.7.0 { #v0.7.0 }

*May 6, 2026*

- Added session reset, and refined the quit confirmation.

## 0.6.0 { #v0.6.0 }

*April 29, 2026*

- Successful plans are cached and applied as-is, and modules with a ready plan
  are marked.
- Completed tasks can be cleared from the list.
- 0.6.1 fixed stale plan markers.

## 0.5.0 { #v0.5.0 }

*March 3, 2026*

- Added the output wrap toggle (`w`).

## 0.4.0 { #v0.4.0 }

*March 3, 2026*

- Added the `curl | sh` install script.
- ++enter++ fullscreens a task's output.
- Fixed cancellation in headless mode.

## 0.3.0 { #v0.3.0 }

*March 3, 2026*

- Added `--version`.
- Dialogs size themselves to their content.

## 0.2.0 { #v0.2.0 }

*March 3, 2026*

- Added remote state support and paging with ++page-up++ and ++page-down++.

## 0.1.0 { #v0.1.0 }

*March 2, 2026*

- First release: parallel runs across discovered modules, multi-select, the
  state explorer with taint and `state rm`, targeted plan and destroy,
  force-unlock, and graceful cancellation.
