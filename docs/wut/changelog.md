# Changelog

Notable changes in each release. Binaries and the full commit history are on
the [GitHub releases page](https://github.com/terrabyteian/wut/releases).

## 0.5.0 { #v0.5.0 }

*December 27, 2026*

wut says so where a figure is only part of the answer, and is harder to make stop the
wrong thing. The new [marks](reading.md#the-apps) are `≥` and `≠`.

**Figures**

- `≥` before an app's figure means at least that much. Where the system tells what some
  of an app's processes use and not what the others do, the row used to show the sum of
  the known ones as if it were everything. On Linux without root, an app that wrote
  450 MB/s could read `0`.
- The memory bar is as long as its percentage says. It used to fall short as memory
  filled: at 94%, only 76% of it was drawn.
- `wut --once` has `>=` directly before such a number, and its CPU, GPU, memory and disk
  columns are each one character wider. A script that reads the table by position, or
  takes every field for a number, needs a change.

**Stopping an app**

- `≠` after the number of processes means that programs of the same name in different
  places share the row, such as two copies of an app. In a wide window the user column
  says how many other users a row has, as in `root +2`.
- The question before stopping says when it is about several places or users, and lists
  them where there is room.
- An answer counts once the question has been up for half a second. Text that was pasted
  or typed ahead into the wrong pane used to answer it before it was drawn, so a paste
  with `x` and `y` in it could stop the busiest app.
- Pasted text goes into the filter while you are typing one, and is ignored otherwise.

**The terminal**

- Closing the window, losing the ssh session or killing the tmux pane ends wut as if you
  had pressed ++q++. It used to leave a crash report on macOS, and a core dump on Linux
  where those are enabled.
- A terminal that stays open but stops reading, as when the network under an ssh
  connection dies, no longer makes wut grow by 25 to 30 MB a minute. `kill` and
  ++ctrl+c++ end it within a few seconds. They used to be ignored until the terminal
  read again.

**Linux**

- An app that forks is no longer shown with a multiple of its memory. A Python program
  with 400 MB and eight forked workers read 3.5 GB, and now reads 404 MB. This goes for
  gunicorn, php-fpm, Apache, and Redis while it saves. Where the figure isn't known
  exactly it has a `~`: [what that means](numbers.md#memory).
- A shell or `make` is no longer shown with all that a `cp`, `tar` or compiler read and
  wrote, in the moment that one ends. It put every shell and build at the top of the
  disk ranking for no reason.
- Free disk space is that of the volume with your home directory, not of `/`. With
  `/home` on a volume of its own, a full one was never mentioned. On Fedora Atomic and
  CoreOS the top line said “disk nearly full” for good.
- A home directory on a network volume whose server is gone no longer holds up every
  other number. Free space reads `– free` until it answers again.
- Memory that isn't known is `–`. It used to be `0 B`.

**macOS**

- A service (`.xpc`) outside `/System` that isn't inside an app has a row of its own. It
  used to count for the app that started it.

## 0.4.0 { #v0.4.0 }

*December 26, 2026*

wut shows [who is using the GPU](reading.md#the-apps). Press ++g++ to rank by it.

- Every app and process has a GPU column. 100% is a whole graphics processor. On macOS
  it needs no `sudo`.
- On Linux it covers AMD, NVIDIA with its own driver, Intel with the `i915` driver, and
  the Raspberry Pi. It hasn't been tried on real cards yet, so please
  [report](https://github.com/terrabyteian/wut/issues) what looks wrong. Where the system
  doesn't say who uses the GPU, there is no such column.
- On macOS the GPU line at the top is right when several monitors are open. They used to
  take readings from each other, so it could be far too low. It is now what the apps add
  up to.
- An idle process that wakes up shows sooner.
- `wut --once` has a GPU column as well, second after CPU. A script that reads the table
  by position needs a change.
- wut uses a little more CPU for this: about 1.9% of one core instead of 1.6%, at four
  refreshes a second.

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
