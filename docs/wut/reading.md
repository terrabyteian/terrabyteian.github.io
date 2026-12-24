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
| CPU | How much of all cores is in use, then a small bar per core. Fast and slow cores are grouped where the machine has both. |
| Memory | What is in use and what makes it up. File cache counts as available, because the system gives it back when asked. |
| GPU | Load and memory in use. Left out where the system doesn't publish it. |
| Disk | Reads and writes on physical drives, and free space. |
| Network | Traffic on physical interfaces. |

## The apps

One row per app, with `×19` for the number of processes in it. 100% CPU is one
core kept busy, so an app can go well beyond that. The bar's scale is above it.

- Rows below 1% CPU count as idle, and are ordered by memory.
- Memory and disk have their own rankings beside the table, or below it in a
  narrow window, so you don't have to re-sort to see them.
- The order is refreshed once a second, and not at all while you are choosing a
  row.

| Mark | Meaning |
|---|---|
| `–` | The system won't say. It is never shown as 0. |
| `~` | Estimated. |
| short-lived processes | CPU time that no visible process used: programs that started and finished between two refreshes, as in a build. |
| hidden processes | The same in a container, where it is mostly the rest of the machine. |

## Keys

| Key | Does |
|---|---|
| ++arrow-up++ ++arrow-down++ | Select a row, and hold the rows still |
| ++enter++ | Open or close an app |
| ++x++ | Stop the selection, after asking |
| ++slash++ | Filter by name, arguments, user or pid |
| ++c++ ++m++ ++d++ | Rank by CPU, memory or disk |
| ++a++ | One row per app, or per process |
| ++space++ | Pause |
| ++plus++ ++minus++ | Refresh faster or slower |
| ++esc++ | Drop the selection, then the filter |
| ++question++ | Help |
| ++q++ | Quit |

Only ++y++ confirms stopping something. Any other key cancels.
