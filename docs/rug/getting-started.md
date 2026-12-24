# Your first session

This walks through one full pass with rug: find the modules, initialise them,
plan, review, apply. It assumes rug is [installed](installation.md) and that
`tofu` or `terraform` is on your `PATH`.

The examples use a repo that looks like this:

```
infra/
├── apps/
│   ├── api/
│   └── web/
├── cluster/
└── network/
```

## 1. See what rug finds

```sh
rug --dir infra/ list
```

```
config: (defaults)
apps/api
apps/web
cluster
network
```

`list` prints the config file in use and every root module under the
directory. If a module you expected is missing, see
[Module discovery](reference/modules.md) for what makes a directory a root
module.

## 2. Open the TUI

```sh
rug --dir infra/
```

You land on the **Select** screen, a list of the same modules. Move with `j`
and `k`, and mark modules with ++space++. `*` marks everything visible, and
`/` filters the list as you type.

Press `*` to mark all four. Check that the footer says `4 selected`.

## 3. Initialise

Press `i`. rug switches to the **Run** screen and starts `init` in every marked
module, four at a time by default.

The top half is the board: one row per module, with what it is running, its
status and how long it has taken. The bottom half is the output of the
highlighted row. Move the highlight with `j` and `k` to read another module's
output, and press ++enter++ to give the output the full window.

## 4. Plan

When the header shows `✓4 done`, press `p`. With no subset marked on the
board, this plans all four modules in the session.

As each plan finishes, its row shows the resource counts: what the plan would
add, change and destroy.

## 5. Review

Highlight a module and press ++enter++ to read its plan in full. `/` searches it,
and ++esc++ returns to the board.

If a plan failed, `f` jumps to it. Once you have fixed the cause, `P` plans that
module again.

Each successful plan is saved, and its module is badged `P:` followed by the
plan's age. That saved plan is what an apply will use.

## 6. Apply

rug does not know which modules depend on which, so apply in the order your
infrastructure needs. Here the network comes first.

Highlight `network` and press `A`. The capital letter means "this row only";
lowercase `a` would apply the whole session. A dialog shows what the plan
will change and how old it is, and warns if you have edited files since. Press `y`
to confirm.

When it finishes, do the same for `cluster`, then mark both apps with
++space++. Check that the Run header says `2/4 selected`, then press `a`
to apply the two together.

!!! tip

    If a plan has gone stale while you were applying something else, press `P`
    on its row to plan it again before you apply.

## 7. Quit

Press `q`. If nothing is running, rug exits at once. If tasks are still
running it asks first, and then shuts them down
[without leaving locks behind](tui/quitting.md).

## The same thing without the TUI

Every step above has a headless equivalent, for scripts and CI:

```sh
rug --dir infra/ init --all
rug --dir infra/ plan --all
rug --dir infra/ apply --filter network
```

`apply` plans first, shows what would change and asks. In CI, where nobody can
answer, add `-y` to apply without asking.

See [Headless mode](headless.md) for the output format and exit codes.

## Where to go next

- [Coding agents](agents.md) covers having an agent do the planning while you
  watch and approve.
- [Selecting modules](tui/selecting.md) covers filtering and folding a large
  tree.
- [State explorer](tui/state-explorer.md) covers browsing state and running
  targeted operations.
- [Configuration](configuration.md) covers choosing the binary and changing
  how many tasks run at once.
