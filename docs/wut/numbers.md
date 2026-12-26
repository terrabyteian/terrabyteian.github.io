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

A process's memory is what would come back if it quit:

- **macOS**: the physical footprint, which is what Activity Monitor shows.
- **Linux**: resident memory minus the shared part.

Neither is the RSS that most tools show. RSS counts a shared library once for
every process that uses it, so an app with thirty processes looks far bigger
than it is.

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
    GPU use. Both are shown as `–`.
    GPU load is shown for AMD cards, whose driver publishes it in `/sys`, and for
    NVIDIA cards, through the library that comes with their driver.

Run `sudo wut` to see everything.

In a container, wut can only see the container's own processes, while the CPU
and memory figures at the top are those of the whole machine.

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
