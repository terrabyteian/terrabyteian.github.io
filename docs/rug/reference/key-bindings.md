# Key bindings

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
| `PgUp` / `PgDn` | Scroll output pane |
| `Space` | Toggle row in the board subset |
| `Ctrl+Space` | Range-select rows |
| `*` / `c` | Select all rows / clear subset |
| `i` / `p` / `a` / `d` | Init / plan / apply / destroy (subset, or all if none marked) |
| `I` / `P` / `A` / `D` | Same, highlighted row only |
| `u` / `U` | Init `-upgrade` / force-unlock |
| `C` | Cancel active tasks in scope; once all are cancelling, offer to kill them |
| `o` | Review the oldest request from [`rug ctl`](../agents.md#approve-what-an-agent-asks-for) |
| `x` | Clear completed task history |
| Mouse drag | Select output text (copied to clipboard on release) |
| Mouse click | Move the board cursor to that row / clear the current text selection |
| Mouse wheel | Move the board cursor / scroll the output |
| `y` | Re-copy current text selection |
| `Y` | Copy the whole output of the highlighted task |
| `Enter` | Fullscreen output |
| `w` | Toggle output wrap |
| `s` | State explorer for the highlighted module |
| `Esc` | Clear an active selection, then back to Select / exit fullscreen |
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
| `Esc` | Clear the applied filter, then close |
| `q` | Close |
