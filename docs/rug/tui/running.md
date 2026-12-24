# Running commands

One board for the whole run: command, status, timing, and resource changes per
module, with the highlighted module's output streaming underneath. ++enter++
fullscreens the output. `C` cancels — an interrupt first, not a hard kill, so
terraform shuts down gracefully and releases its state lock.

<figure class="tb-demo">
  <video controls muted loop playsinline preload="none" data-text="/assets/rug/demo-run.json" data-poster="0.3" poster="/assets/rug/demo-run.jpg" aria-label="Three plans running in parallel with live output, fullscreen, and a clean cancel">
    <source src="/assets/rug/demo-run.mp4" type="video/mp4">
  </video>
</figure>

*Cancelling only the marked task: the other two run to completion.*

## Scope

Actions on the Run screen apply to the whole session or a marked subset; the
++shift++ variant targets just the highlighted row. So `p` plans every module
in the session (or the rows you marked with ++space++), and `P` plans only the
highlighted one.

For example, `1/3 selected` means your next `p` plans one marked module.
Moving the cursor changes the output pane without changing that mark.
Press `c` to clear the subset and plan all three with `p`.

The bold totals in the header count active, failed and successful tasks
across the session. Follow the shaded row down to the **Output** divider
to check the module, command and status for the output you’re reading.
Press `?` to see all shortcuts, including any that don’t fit in the footer. In a small
window that list scrolls with `j` and `k`.

++esc++ returns to Select while tasks keep running; ++tab++ jumps back into the
running session.

## One task per module

One task runs per module at a time, and one more can wait behind it. The row shows
the running one until it is done, with what comes next beside it: `apply +plan`
(just `+` in a narrow terminal).

## Retrying what failed

`f` and `F` jump to the next and previous failed module. `!` marks all of them, so
your next `p` or `a` retries just those. Press `!` again to unmark them.

If a task fails and another one takes over its row, one you had queued or
[a coding agent](../agents.md)'s, the row keeps a red `✗destroy`, and `e` shows what
the failed task printed. The mark goes away when the same command finishes there, or
when you start something else in that module yourself.

## Searching the output

`/` searches the highlighted module's output, in the output pane and in fullscreen.
It ignores case. ++enter++ keeps the search, `n` and `N` go to the next and previous
match, and ++esc++ clears it.

The count (`3/17`) grows while output streams in, and the pane stays on the match
instead of following: scroll down to the end to follow again. With wrap off, a line
whose match is past the right edge is shifted to show it.

A kept search stays on when you move to another module, so you can look for the same
resource in each; press `n` to go to its first match there. In a terminal too short
for the output pane (under 15 rows), searching opens fullscreen output.

## Confirming and cancelling

Only `y` confirms a dialog; any other key, ++enter++ included, backs out. Keys
that arrive before a dialog has been on screen for a moment are dropped, and
pasted text only goes into a filter or search, so neither a paste nor a fast burst of
keys can confirm something you have not seen.

`C` cancels the tasks in scope, running and queued, that are not being cancelled yet.
When all of them are, it offers to kill them instead, which can leave a state lock
behind. With the cursor on a `+` [guest row](../agents.md#what-stays-yours) and nothing
marked, it acts on that row alone.

## Never waits on a prompt

Tasks run without access to your terminal, and with `TF_INPUT=0` unless you set
`TF_INPUT` yourself. A variable with no value is an error in the task's output,
not a prompt nobody can see, and anything terraform launches that would ask on
the terminal (an ssh key passphrase during `init`, say) fails instead of
hanging — load keys into `ssh-agent` first.

## Copying output

Drag to select in the output pane; the text is copied on release. `y` re-copies
the current selection and `Y` copies the whole output of the highlighted task.

Selected text is copied two ways at once: to the system clipboard, and as an
OSC 52 escape so the copy also works over SSH and inside tmux
(`set -g set-clipboard on`, or `set -g allow-passthrough on`) or zellij, provided your
terminal supports OSC 52. On an X11 desktop without a clipboard manager, what you copied
is gone once you quit rug, as with any other program there. To use the terminal emulator's native selection instead, hold ++shift++ while
dragging. A plain click (no drag) never starts a selection — it only clears the
current one.

While text is selected the pane holds still; ++esc++ or a click lets it follow the
output again. It also stays put once you have scrolled up, until you scroll back to
the end.

`w` toggles output wrap, which breaks lines at character boundaries.

## Force-unlock

`U` shows who holds the state lock, for which operation and since when, and clears it
after a confirm. rug learns of a lock from a task that failed on it, so if `U` says it
has seen none, run a plan to be sure.

Two kinds of lock can't be force-unlocked. They go away when the process that holds them
ends, and then you can just run the command again:

- **On local state.** `U` shows who holds it.
- **In the `pg` backend.** Postgres doesn't say who holds it, so `U` shows
  `holder unknown`.

`holder unknown` can also show for an `http` backend, because terraform doesn't always
print who holds the lock. You can force-unlock that one, but first make sure that nobody
is still using it.

The full list of keys is in the
[key bindings reference](../reference/key-bindings.md#run-screen).
