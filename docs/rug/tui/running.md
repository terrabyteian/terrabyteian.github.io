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
Press `?` to see all shortcuts, including any that don’t fit in the footer.

++esc++ returns to Select while tasks keep running; ++tab++ jumps back into the
running session.

## Confirming and cancelling

Only `y` confirms a dialog; any other key, ++enter++ included, backs out. Keys
that arrive before a dialog has been on screen for a moment are dropped, and
pasted text only goes into a filter, so neither a paste nor a fast burst of
keys can confirm something you have not seen.

`C` interrupts the tasks in scope that have not been interrupted yet. When all
of them have been, it offers to kill them instead, which can leave a state lock
behind.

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
(`set -g set-clipboard on`) or zellij, provided your terminal supports OSC 52.
To use the terminal emulator's native selection instead, hold ++shift++ while
dragging. A plain click (no drag) never starts a selection — it only clears the
current one.

`w` toggles output wrap, which breaks lines at character boundaries.

## Force-unlock

`U` reads the lock's holder and id from the module's state lock and clears it
after a confirm.

The full list of keys is in the
[key bindings reference](../reference/key-bindings.md#run-screen).
