---
description: Let a coding agent plan modules on your rug board and ask you to apply them, with rug skill and rug ctl.
---

# Working with coding agents

Ask a coding agent to "open rug and plan the networking modules". The plans run
on your own board, where you can watch them, and the agent tells you what they
would change. When you say "apply the first one", rug asks you to confirm before
anything happens.

<figure class="tb-demo">
  <video data-autoplay muted loop playsinline controls poster="/assets/rug/demo-agent.jpg" aria-label="A coding agent opens rug, plans three modules, and asks to apply one, which runs once the user approves it in rug">
    <source src="/assets/rug/demo-agent.mp4" type="video/mp4">
  </video>
</figure>

*A real Claude Code session, with the skill from `rug skill install`. The agent
opens rug in a tmux pane, plans, reports, and asks to apply. The `o` and `y` that
approve it are the user's keys, which the recording script presses here.*

Agents work through `rug ctl`, a command that talks to a rug that is open in
another terminal. Any agent that can run shell commands can use it, with no plugin
or MCP server, and so can your scripts.

## Works in any terminal

It doesn't matter where rug runs. `rug ctl` finds it by project, not by window or
pane, so the agent and rug can be side by side in a multiplexer or in two separate
terminal windows.

| Your setup | What happens |
|---|---|
| rug is already open, in any terminal | The agent uses that one |
| The agent runs in tmux, herdr or Rex | It opens rug in a pane beside itself |
| The agent runs in another multiplexer or a scriptable terminal, such as Zellij, screen, WezTerm or kitty | It is told to do the same with that program's own command |
| The agent runs in a plain terminal | It asks you to run `rug` in another window or tab, and carries on when it is open |

The agent and rug have to run on the same machine, as the same user.

## Set up your agent

```sh
rug skill install
```

This writes a short skill, `rug/SKILL.md`, in `~/.agents/skills`, and in Claude
Code's skills directory (`~/.claude/skills`, or under `CLAUDE_CONFIG_DIR`) if you
use Claude Code. It never overwrites a file that rug didn't write.

The skill tells the agent to run `rug skill show`, which prints the full guide
from the rug you have installed, so upgrading rug upgrades the guide too. For an
agent that reads neither directory, tell it to run `rug skill show`. To remove the
skill, delete those `rug` directories.

## Approve what an agent asks for

`apply`, `destroy`, `init --upgrade` and `unlock` run nothing.
Each makes a request with an id such as `r3`, and rug's header shows
`1 request · o to review`. Nothing pops up over your work.

1. On Select or Run, `o` opens the oldest request in the usual confirm dialog.
   For an apply it shows each plan's id and what the plan would change, and
   warns if files have changed since.
2. `y` runs it, `n` declines it, and any other key closes the dialog and leaves
   the request open.

A request is for the plan it named. If that plan is no longer the cached one
when you press `o` or `y`, the request ends, nothing runs, and both you and the
agent are told. The same goes for an unlock whose lock is gone or is another
one. A request stays open when the command that made it stops or times out;
asking for the same thing again returns the open request. Resetting the session
(`R`) or leaving rug ends open requests.

!!! note "A guardrail, not a security boundary"

    An agent that uses rug as intended can't change infrastructure without you.
    An agent with a shell can still run `tofu apply` itself, so keep limiting its
    credentials and permissions as you do now.

## What stays yours

<figure class="tb-demo">
  <video controls muted loop playsinline preload="none" data-text="/assets/rug/demo-ctl.json" data-poster="0.74" poster="/assets/rug/demo-ctl.jpg" aria-label="rug ctl adds a module to the user's board, is refused a plan the user made, and asks for a destroy that the user declines">
    <source src="/assets/rug/demo-ctl.mp4" type="video/mp4">
  </video>
</figure>

*`rug ctl` on the left, your rug on the right. The new module joins your board as
a guest row, marked `+`. Replacing a plan you made is refused. The destroy waits
for you, and declining it exits `4`.*

- **Approval.** Only a key you press in rug approves a request. `rug ctl` has no
  way to skip that.
- **Your plans.** `plan` refuses a module whose cached plan you made, or whose
  plan you are still running, unless it is given `--replace`.
- **Your tasks.** `cancel` only interrupts tasks started through `rug ctl`. It
  never kills: cancelling a task twice does nothing the second time.
- **Your screen.** `show` and `--show` leave it alone if you pressed a key in
  the last two seconds, or have a dialog, a filter, the search field, selected
  output text, fullscreen output or the state explorer open. `plan --show` and
  `init --show` still start their tasks. `refresh` keeps your marks and cursor where they are,
  and is refused if it would remove a module you have a dialog or the state
  explorer open on.
- **Your session.** Tasks started through `rug ctl` appear on the Run board,
  tagged `·ctl`. With no session yet, their modules become one. Otherwise a
  module your session lacks joins as a *guest row*, marked `+`: the `Shift`
  keys and `C` work on it, but lowercase keys skip it unless you mark it, and it
  doesn't stop `Enter` from resuming your session.

## Commands

```sh
rug ctl modules                      # module names, latest tasks, cached plans
rug ctl plan platform/networking platform/networking/subnets --show --wait
rug ctl output platform/networking   # what the module's task printed
rug ctl apply 1 --wait               # ask you to apply plan 1, and wait for it
```

| Command | What it does |
|---|---|
| `ready` | Wait until a rug for this project is open (`--timeout`, 10 seconds by default) |
| `status` | Show the active tasks, cached plans and open requests, with their ids |
| `modules` | List the modules, each with the task running there or else the last one that ran, the task queued behind it, an earlier one that failed, and the cached plan |
| `refresh` | Look for modules again, as `r` does, and print which were added or removed |
| `output <module or task id>` | Print a task's output: the last 200 lines, or `--tail N` / `--all`. Write a module whose name is a number as `./123` |
| `wait <id>…` | Wait for tasks to finish, or for you to answer requests and for what they start. `--timeout` stops the waiting, nothing else |
| `plan <module>…` | Plan, caching each plan for a later apply. `--replace` is needed to replace a plan you made |
| `init <module>…` | Run `init` |
| `apply <plan id>…` | Ask you to apply exactly these cached plans |
| `destroy <module>…` | Ask you to destroy |
| `init --upgrade <module>…` | Ask you to run `init -upgrade` |
| `unlock <module>…` | Ask you to force-unlock. Refused if rug knows of no lock (`no_lock`), or if the lock is on local state (`local_lock`) or in the `pg` backend (`postgres_lock`): [those can't be force-unlocked](tui/running.md#force-unlock) |
| `cancel <id>…` | Interrupt tasks that `rug ctl` started, or take back requests |
| `show <module>` | Put the module's output on your screen |

`plan` and `init` print the new task ids and return at once. `--wait` waits for
the tasks as `wait` would, and `--show` also shows the first module's output.
One unknown module name, or one module that already has a task queued behind
a running one, refuses the whole command and starts nothing.

Module names are exactly as `rug ctl modules` prints them. `--json` prints the
answer as one JSON value, with a code such as `postgres_lock` if rug refused, and escape
codes are always removed from task output.

### Which rug it talks to

`rug ctl` uses the rug started in the current directory (or `--dir`, which goes
before `ctl`), otherwise one started above or below it. If several match,
`rug ctl` lists them and you choose with `--pid`.

### Exit codes

| Code | Meaning |
|---|---|
| `0` | Done, and for `wait` or `--wait` every task succeeded and every request was approved |
| `1` | A task failed or was cancelled, a request ended without an answer, or rug refused the command |
| `2` | Invalid command line |
| `3` | No rug is open for this project, several are, or it can't be reached |
| `4` | You declined the request |
| `5` | The wait timed out; tasks are still running and requests still open |

## Turn it off

rug listens on a socket in `/tmp/rug-<uid>/` that only your user can open. The
help overlay (`?`) shows whether agent control is on. Set `control = false` in
`rug.toml` to turn it off.

## Sandboxed agents

An agent whose shell is sandboxed may not be allowed to use Unix sockets.
`rug ctl` then says it can't connect. For Claude Code's sandbox, allow the
directory in its `settings.json`, with your own user id (`id -u`):

```json
{ "sandbox": { "network": { "allowUnixSockets": ["/tmp/rug-501"] } } }
```
