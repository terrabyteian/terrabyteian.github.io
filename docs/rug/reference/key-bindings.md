# Key bindings

`?` lists the keys of the view you are in. If they don't all fit, `j` / `k`, `PgUp` /
`PgDn`, `g` / `G` or the mouse wheel scroll the list; any other key closes it. The hints
at the bottom of a view show fewer keys in a narrow terminal.

## Select screen

| Key | Action |
|---|---|
| `j` / `k` / `↑` / `↓` | Move cursor |
| `PgUp` / `PgDn` | Page up / down |
| `g` / `G` | Jump to first / last |
| `Space` | Toggle multi-select |
| `Ctrl+Space` | Range-select |
| `*` / `c` | Select all visible (again to unselect them) / clear selection and reset depth |
| `/` | Filter modules by name (`Enter` keep, `Esc` clear) |
| `Esc` | Clear the applied filter |
| `[` / `]` | Decrease / increase depth |
| Mouse wheel / click | Move cursor |
| `Enter` | Run the current selection |
| `Tab` | Resume the existing run session |
| `i` / `u` | Init / init `-upgrade` |
| `p` / `a` | Plan / apply |
| `d` / `U` | Destroy / force-unlock |
| `s` | State explorer for the highlighted module |
| `o` | Review the oldest request from [`rug ctl`](../agents.md#approve-what-an-agent-asks-for) |
| `r` / `R` | Refresh modules / reset session |
| `?` | Help |
| `q` / `Ctrl-C` | Quit — asks first while tasks are running ([Quitting](../tui/quitting.md)) |

## Run screen

| Key | Action |
|---|---|
| `j` / `k` / `↑` / `↓` | Move board cursor |
| `g` / `G` | Jump to first / last |
| `PgUp` / `PgDn` | Scroll output pane; it stays there while a task prints, and follows again once you scroll to the end |
| `Space` | Toggle row in the board subset |
| `Ctrl+Space` | Range-select rows |
| `*` / `c` | Select all rows / clear subset |
| `!` | Make the failed rows the subset, so `p` or `a` retries just those (again to unmark them) |
| `f` / `F` | Jump to the next / previous failed row |
| `e` | Show the output of the failed task marked `✗` on the row, or go back |
| `i` / `p` / `a` / `d` | Init / plan / apply / destroy (subset, or all if none marked; a `+` [guest row](../agents.md#what-stays-yours) only if marked) |
| `I` / `P` / `A` / `D` | Same, highlighted row only |
| `u` / `U` | Init `-upgrade` / force-unlock |
| `C` | Cancel the running and queued tasks in scope (subset, or all if none marked; with none marked on a `+` [guest row](../agents.md#what-stays-yours), just that row); once all are cancelling, offer to kill them |
| `o` | Review the oldest request from [`rug ctl`](../agents.md#approve-what-an-agent-asks-for) |
| `x` | Clear completed task history |
| Mouse drag | Select output text (copied to clipboard on release) |
| Mouse click | Move the board cursor to that row / clear the current text selection |
| Mouse wheel | Move the board cursor / scroll the output |
| `y` | Re-copy current text selection |
| `Y` | Copy the whole output of the highlighted task |
| `Enter` | Fullscreen output |
| `w` | Toggle output wrap |
| `/` | [Search the output](../tui/running.md#searching-the-output) (`Enter` keep, `Esc` clear) |
| `n` / `N` | Next / previous match |
| `s` | State explorer for the highlighted module |
| `Esc` | Clear the search, then an active selection, then back to Select / exit fullscreen |
| `?` | Help |
| `q` / `Ctrl-C` | Quit — asks first while tasks are running ([Quitting](../tui/quitting.md)) |

## State explorer

| Key | Action |
|---|---|
| `j` / `k` / `↑` / `↓` | Move cursor |
| `PgUp` / `PgDn` | Page up / down |
| `g` / `G` | Jump to first / last |
| `Enter` | Inspect resource attributes (no-op on header rows) |
| `v` | In the attribute view: show / hide sensitive values |
| `Space` | Select resource — or the whole module on a header row |
| `c` | Clear selection |
| `/` | Filter resources by address |
| `p` | Targeted plan (`plan -target=…`) |
| `a` | Targeted apply (`apply -target=…`, with confirmation) |
| `d` | Targeted destroy (`destroy -target=…`, with confirmation) |
| `t` | Taint (module selections expand to member resources; data sources skipped) |
| `D` | Remove from state (`state rm`, accepts module addresses) |
| `r` | Refresh state |
| `?` | Help |
| `Esc` | Clear the applied filter, then close |
| `q` | Close |

While a targeted apply or destroy, a taint or a `state rm`
[is running](../tui/state-explorer.md#while-an-operation-runs):

| Key | Action |
|---|---|
| `Tab` | Leave the explorer and watch it on the Run screen, where `C` cancels it |
| `Esc` / `q` | Leave the explorer; it runs on |
| `C` | Taint and remove from state: stop after the current resource |
