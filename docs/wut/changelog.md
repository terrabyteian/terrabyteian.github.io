# Changelog

Notable changes in each release. Binaries and the full commit history are on
the [GitHub releases page](https://github.com/terrabyteian/wut/releases).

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
