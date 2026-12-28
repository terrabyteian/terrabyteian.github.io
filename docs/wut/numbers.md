# Where the numbers come from

## CPU

The kernel's own counters of CPU time per process, read at every refresh and
averaged over the last second. A faster refresh makes the screen fresher, not
noisier.

Processes that have been idle for a few seconds are read twice a second, or up to four
times when something is using CPU time that the others don't explain.

What the cores were busy with is compared with what all visible processes used.
The difference is shown as **short-lived processes** instead of being dropped.

## GPU

How long the GPU worked for each process, as a share of the last second.

=== "macOS"

    The graphics driver keeps an account for every program that uses the GPU, which
    anyone may read. The GPU line at the top is the sum of them. The driver has a figure
    for the whole GPU too, but it starts over whenever any program reads it, so two
    monitors running side by side would spoil it for each other.

=== "Linux"

    For AMD, Intel with the `i915` driver and the Raspberry Pi, the kernel keeps an
    account for every program that has the card open. Where a card has several engines,
    such as one for drawing and one for video, the busiest one counts. NVIDIA cards are
    asked through the library that comes with their driver. Intel's newer `xe` driver
    isn't covered yet.

    The GPU line at the top is the driver's own figure, which can differ from what the
    apps add up to.

## Memory

A process's memory is what it holds itself:

- **macOS**: the physical footprint, which is what Activity Monitor shows.
- **Linux**: resident memory without files and shared memory.

Neither is the RSS that most tools show. RSS counts a shared library once for
every process that uses it, so an app with thirty processes looks far bigger
than it is.

### Forked processes on Linux

The workers of gunicorn or php-fpm, or Redis while it saves, share memory with the
process they were forked from until one of them changes it. wut divides that between
them, so that an app's total is what the app takes. If you stop one worker, less than
its figure comes back, because the others still use what it shared.

How much is shared is read every 3 seconds while they are at work, or less often if they
are many or very large. In between you see what was read last.

| Mark | Meaning |
|---|---|
| `~` before a memory figure | Not known exactly. Either the app is changing: since the last reading processes came, went, grew or shrank by 16 MB or more. The mark goes when a reading finds the app steady. Or the system doesn't tell how much is shared, as it does only to the owner of a process and to root. Then what is shared is counted in each process, and the figure is too high. |
| `–` | The process was forked and what it holds hasn't been read yet. That takes up to 3 seconds, or longer with very large processes. |

Where the forked processes hold less than 16 MB together, what they share isn't divided
but counted in each. An app made of many such small groups can be shown with a good deal
too much.

In the table of `wut --once`, `~` and `>=` are directly before the number, so a script
that reads numbers has to take them off first.

## Disk

What each process read and wrote, as the kernel counts it, averaged over the last second.

On Linux, when a process collects a child that has ended, the kernel adds the child's
disk use to the parent's own. wut takes it off again, so that a shell isn't shown with
what its `cp` did. What wut never saw a child do stays with the parent: all of it for
commands that come and go between two refreshes.

Free space is that of the volume with your home directory. On Linux it reads `– free`
when that volume doesn't answer, as on a network volume whose server is gone.

## Temperatures

=== "macOS"

    Read from the Mac's own sensor controller, which any user may ask. Apple
    doesn't document its sensors, nor say which core one sits on, so they are
    listed under the names the hardware gives them. Which ones belong to the CPU
    and which to the GPU was found by loading one at a time on an M5 Pro.

    Apple doesn't publish limits, so there are none.

=== "Linux"

    What the drivers publish in `/sys/class/hwmon`, or the thermal zones where
    there is no such driver. NVIDIA cards are asked through the library that comes
    with their driver.

    What the CPU draws is only shown to root. Spinning disks are only asked while
    the temperatures are on screen, because asking can keep them from spinning
    down. A virtual machine or container usually has no sensors.

## Without root

=== "macOS"

    macOS doesn't give a normal user the usage of other users' processes,
    WindowServer included, the usual way. The kernel also keeps an account of what
    each process uses, which anyone may read. wut gets their CPU time and memory from
    there, as live as those of your own processes.

    Disk use is only known per service. Where a few hidden processes share one (the
    kernel and `launchd`, for example), it is shown as `–`.

=== "Linux"

    The disk use of other users' processes is hidden, and on AMD and Intel cards their
    GPU use. Both are shown as `–`, and an app that is only partly hidden has `≥` before
    the sum of the rest. How much memory other users' forked processes share is hidden
    too, so [their memory has a `~`](#memory).
    GPU load is shown for AMD cards, whose driver publishes it in `/sys`, and for
    NVIDIA cards, through the library that comes with their driver.

Run `sudo wut` to see everything.

In a container, wut can only see the container's own processes, while the CPU
and memory figures at the top are those of the whole machine. There root may not
see what is hidden on Linux either, unless the container has the `SYS_PTRACE`
capability.

## Cost

Measured on an M5 Pro under macOS with about a thousand processes, as a share of
one core:

| | About 4–5 refreshes per second | 1 per second |
|---|---|---|
| wut | 1.9% | 0.6% |
| htop | 1.8% | 0.4% |
| top | | 7.7% |

htop is a little lighter. It shows less about processes it isn't allowed to read, and
doesn't say which of them use the GPU.

On Linux, reading how much memory forked processes share takes up to 1% of a core more
for each app that forks and is at work. With many of them it adds up: 20 groups of eight
busy processes took 2.4% more.
