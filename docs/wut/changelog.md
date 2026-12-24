# Changelog

Notable changes in each release. Binaries and the full commit history are on
the [GitHub releases page](https://github.com/terrabyteian/wut/releases).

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
