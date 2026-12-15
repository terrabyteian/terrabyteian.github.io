# Changelog

Notable changes in each release. Binaries and the full commit history are on
the [GitHub releases page](https://github.com/terrabyteian/rug/releases).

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
