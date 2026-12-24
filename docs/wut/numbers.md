# Where the numbers come from

## CPU

The kernel's own counters of CPU time per process, read at every refresh and
averaged over the last second. A faster refresh makes the screen fresher, not
noisier.

Processes that have been idle for a few seconds are read once a second, or twice
when something is using CPU time that the others don't explain.

What the cores were busy with is compared with what all visible processes used.
The difference is shown as **short-lived processes** instead of being dropped.

## Memory

A process's memory is what would come back if it quit:

- **macOS**: the physical footprint, which is what Activity Monitor shows.
- **Linux**: resident memory minus the shared part.

Neither is the RSS that most tools show. RSS counts a shared library once for
every process that uses it, so an app with thirty processes looks far bigger
than it is.

## Without root

=== "macOS"

    macOS doesn't let a normal user read the usage of other users' processes,
    WindowServer included. The kernel does keep totals per service that anyone
    may read, and wut gets live CPU and disk use from those.

    Where a few hidden processes share one total (the kernel and `launchd`, for
    example), it is split in the proportions `top` last saw, and their disk use
    is shown as `–`. Their memory comes from a `top` in the background, every ten
    seconds.

=== "Linux"

    Only the disk use of other users' processes is hidden. It is shown as `–`.
    GPU load is shown for AMD cards, whose driver publishes it in `/sys`.

Run `sudo wut` to see everything.

In a container, wut can only see the container's own processes, while the CPU
and memory figures at the top are those of the whole machine.

## Cost

Measured on an M5 Pro under macOS with about a thousand processes, as a share of
one core:

| | About 4–5 refreshes per second | 1 per second |
|---|---|---|
| wut | 2.0% | 1.1% |
| htop | 2.3% | 0.5% |
| top | | 7.9% |

htop is lighter at one refresh a second. It shows less about processes it isn't allowed to read.
