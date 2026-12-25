# Changelog

Notable changes in each release. Binaries and the full commit history are on
the [GitHub releases page](https://github.com/terrabyteian/wut/releases).

## 0.3.0 { #v0.3.0 }

*December 25, 2026*

wut fits [a phone or a small pane](reading.md#small-screens). On an ordinary terminal
it looks the same as before.

- App names stay readable in a narrow window. At about 40 columns they used to shrink
  to nothing.
- The top line continues on a second line where it used to be cut off.
- A window with more height than width has the full memory and disk rankings under
  the table. On a phone held upright, the details of the machine, of what you select
  and of each temperature get lines of their own.
- A short window still shows GPU, disk and network, in one line.
- The help scrolls with ++arrow-up++ ++arrow-down++ where it doesn't fit, and the
  question before stopping an app is never cut off.
- You can see that wut is paused at every size.
- The smallest size is 30×6. It used to be 40×8.
- In a short window, “Most disk” no longer says “nobody right now” when it only has no
  room to show who.

## 0.2.1 { #v0.2.1 }

*December 24, 2026*

wut finds processes it used to miss, keeps private data off the screen, and costs
half as much on macOS. The screen and the keys are the same.

**macOS**

- Memory of system processes such as WindowServer is live. It used to be up to ten
  seconds old, because it came from a `top` in the background. wut no longer starts
  any other program.
- wut uses 1.5% of one core instead of 2.9%, at four refreshes a second with a
  thousand processes.
- `kernel_task` and `launchd` have CPU figures of their own instead of an estimated
  split.
- A program that was started with an empty name no longer has an environment variable
  shown among its arguments.

**Linux**

- A process whose name isn't valid text is no longer missing from the list. The system
  cuts long names, so this could happen to any name with accents or in Japanese.
- Unplugging the only network interface no longer looks like a burst of traffic.

**Both**

- The name or path of a program can no longer send control sequences to your terminal.
- Disk, network and GPU figures that can't be read are shown as `–`. They used to be 0,
  or stay at the last value.
- `wut --once` reports real rates with a long `--interval` too.
- Java, Python, Node, PHP and shell programs that are started with options are named
  after what they run, not after one of the options.
- If measuring fails, wut ends and leaves your terminal as it was.
- The download is a quarter smaller on Linux, and more than a third on macOS.

## 0.2.0 { #v0.2.0 }

*December 24, 2026*

A second screen for [temperatures](reading.md#temperatures), fans and power. Press ++t++ to
swap to it and back.

- Every part that has a sensor gets a row: temperature now, lowest and highest,
  and the last four minutes. Its limit and what it draws are there where the
  system reports them. ++enter++ shows each sensor of a part.
- The usage screen shows the CPU and GPU temperature, and the top line names a
  part that is near its limit.
- NVIDIA cards on Linux now have a GPU line, with load and memory.
- `wut --temperatures` (or `-t`) starts on the new screen, and `wut --once` prints
  temperatures, fans and power too.

The Linux sensors and NVIDIA cards have only been tested against simulated
hardware so far. If a reading looks wrong, [open an issue](https://github.com/terrabyteian/wut/issues).

## 0.1.1 { #v0.1.1 }

*December 24, 2026*

wut costs less to run. The screen and the keys are the same.

- On macOS it uses about a third less CPU: 2% of one core instead of 3%, at four
  refreshes a second with a thousand processes.
- On Linux a refresh takes less than half the CPU time it did.
- A program that starts working after being idle no longer shows more CPU than it
  uses for a moment.
- wut no longer crashes in a terminal that reports a size of zero.

## 0.1.0 { #v0.1.0 }

*December 23, 2026*

The first release, for macOS on Apple Silicon and Linux on x86_64 and arm64.
