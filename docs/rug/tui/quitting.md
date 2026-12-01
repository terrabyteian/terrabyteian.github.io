# Quitting

With nothing running, `q` or ++ctrl+c++ exits at once. With tasks running,
quitting is as careful as `C`:

1. The first `q` asks. The tasks keep running, and ++esc++ goes back to them.
2. A second `q` interrupts every task and waits: the dialog lists what is
   still shutting down, and rug exits by itself when the last task stops.
3. A third `q` kills what is left without waiting, which can leave a state
   lock behind.

## Signals

A `kill` (SIGTERM) or a lost terminal (SIGHUP: a dropped ssh connection, a
closed multiplexer pane) goes straight to step 2 — tasks are interrupted, the
terminal is restored, and rug exits with the signal's
[exit code](../headless.md#exit-codes). Nobody may be there to press `q` again,
so tasks still running 30 seconds later are killed.
