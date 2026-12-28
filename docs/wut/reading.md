# Reading the screen

wut is meant to be read from the top, and you can stop as soon as you have your
answer.

## The top line

What is under strain, in words, and because of whom: “CPU busy, mostly ffmpeg ·
memory fine”. An app that keeps a core busy for a while is named even when the
machine as a whole has room. On the right is what wut itself is using.

## The machine

| Line | Shows |
|---|---|
| CPU | How much of all cores is in use, then a small bar per core. Fast and slow cores are grouped where the machine has both. The temperature is that of the CPU. |
| Memory | What is in use and what makes it up. File cache counts as available, because the system gives it back when asked. |
| GPU | Load, memory in use and temperature. On macOS the load is what the apps below add up to. Left out where the system doesn't publish it. |
| Disk | Reads and writes on physical drives, and free space on the volume with your home directory. |
| Network | Traffic on physical interfaces. |

## The apps

One row per app, with `×19` for the number of processes in it. 100% CPU is one
core kept busy, so an app can go well beyond that. The bar's scale is above it.

- 100% GPU is a whole graphics processor. The column is left out where the system
  doesn't say [who uses it](numbers.md#gpu).
- Rows below 1% CPU count as idle, and are ordered by memory.
- A row stands for everything with the same name. `≠` after the number of processes
  means that these are programs in different places, such as two copies of an app or two
  versions side by side. An app and its helpers are in one place. A script is where its
  interpreter is, so two `node server.js` are not told apart.
- A wide window has a column for the user: that of the busiest process in the row, and
  `+2` after it means two more.
- Memory and disk have their own rankings beside the table, or below it in a
  narrow window, so you don't have to re-sort to see them.
- The order is refreshed once a second, and not at all while you are choosing a
  row.

| Mark | Meaning |
|---|---|
| `–` | The system won't say. It is never shown as 0. |
| `~` | Estimated. Before a memory figure on Linux: [not known exactly](numbers.md#memory). |
| `≥` | At least that much. The system won't say what some of the app's processes use, and this is the sum of the others. |
| `≠` | Programs of the same name in different places share the row. |
| short-lived processes | CPU time that no visible process used: programs that started and finished between two refreshes, as in a build. |
| hidden processes | The same in a container, where it is mostly the rest of the machine. |

## Temperatures

++t++ swaps the list of apps for a list of parts: CPU, graphics card, drives,
battery and whatever else the machine reports.

| Column | Shows |
|---|---|
| Now | The sensor closest to its own limit, or where none has a limit, the hottest. Read every two seconds. |
| Low, High | Since wut started, or since you pressed ++r++. |
| Limit | Where the part slows down or shuts off, if it says so itself. |
| Power | What the part draws, if it says so. |
| Last 4 minutes | The same temperature as a graph. |

++enter++ opens a part and shows each of its sensors. Fans are listed beside the
parts, and so are the apps that keep the CPU busy, since that is usually why it
is warm.

The colors show how close a part is to its limit. Where it doesn't name one, they
go by what is usual for that kind of part. [Which sensors are read](numbers.md#temperatures)
depends on the system.

## Small screens

wut fits a phone held upright, or a small pane, from 30 columns by 6 rows.

- **Narrow:** below 80 columns the table keeps the names, CPU and what the rows are
  ranked by. Disk, GPU, PID and the bar come back as there is room for them. Select a row
  to see the rest of it at the bottom.
- **More height than width:** the memory and disk rankings go under the table in full.
  On a phone, details move to a second line, also those of each temperature.
- **Short:** GPU, disk and network share one line. The disk figure is reads and writes
  together, and the network figure is both directions.

Not every key fits at the bottom of a narrow screen. ++question++ lists them all, and
++arrow-up++ ++arrow-down++ scroll the list where it is longer than the screen.

## Keys

| Key | Does |
|---|---|
| ++arrow-up++ ++arrow-down++ | Select a row, and hold the rows still |
| ++enter++ | Open or close an app |
| ++x++ | Stop the selection, after asking. If that is several users or places, the question says so |
| ++slash++ | Filter by name, arguments, user or pid |
| ++c++ ++g++ ++m++ ++d++ | Rank by CPU, GPU, memory or disk |
| ++a++ | One row per app, or per process |
| ++t++ | Temperatures, and back |
| ++space++ | Pause |
| ++plus++ ++minus++ | Refresh faster or slower |
| ++esc++ | Drop the selection, then the filter |
| ++question++ | Help |
| ++q++ | Quit |

Before stopping something wut asks: ++y++ asks it to quit, ++f++ forces it, which loses
unsaved work, and any other key leaves it running. The answer counts once the question
has been up for half a second, so that text typed ahead can't answer it.

Most terminals mark pasted text as such. Then it goes into the filter while you are
typing one, and is ignored otherwise. In a terminal that doesn't, a paste is as many key
presses: `q` in it quits, `t` swaps to the temperatures, and only stopping is guarded, by
that half second.

## When the terminal goes away

Closing the window or losing the ssh session ends wut, as ++q++ does.

A terminal can also stay open and yet stop reading, as when the network under an ssh
connection dies. wut waits for it, and shows a fresh reading as soon as it reads again.
Asked to end, with `kill` or ++ctrl+c++, it does so after three or four seconds.
