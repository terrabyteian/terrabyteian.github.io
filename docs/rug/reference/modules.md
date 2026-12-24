# Module discovery

rug walks the tree under the start directory (`--dir`, defaulting to the
current directory) and lists the modules it finds.

## What counts as a module

Any directory holding `*.tf`, `*.tf.json`, `*.tofu` or `*.tofu.json` files.

It is a **root module** (runnable) when it has a lock file, local state, or a
`backend` or `cloud` block inside its `terraform` block; otherwise it is a
**library module**. Symlinked configuration files count, symlinked directories
are not followed.

rug does not run library modules. A new module becomes a root module once you add a
`backend` or `cloud` block, or run `init` in it if it uses a provider, because that
writes the lock file. If rug finds only library modules, it says how many.

## Library modules

Library modules are hidden by default. `--show-library`, or
`show_library_modules = true` in [`rug.toml`](../configuration.md), also lists
modules with no backend/cloud/state signals.

## Skipped directories

Directories named in `ignore_dirs` in [`rug.toml`](../configuration.md) are
skipped during discovery. `.gitignore` has no effect.

If you set `TF_DATA_DIR`, the modules that `init` downloaded into it are not listed
either.

## Git worktrees

A linked worktree (`git worktree add`) below the start directory holds another
branch's copy of the same modules, so rug does not look inside it. `rug list` names
the ones it skipped. Submodules are searched.

To work on a worktree, start rug in it or point `--dir` at it. This includes a bare
repository with its worktrees beside each other: started above them, rug finds no
modules and says which worktrees it skipped.

```
$ rug list
rug: skipped 2 linked git worktrees: feature, main
config: (defaults)
No modules found under /home/you/infra
```

## After adding or removing a module

rug looks for modules when it starts. In an open rug, press `r` on the Select
screen to look again; `rug ctl refresh` does the same from
[another terminal](../agents.md#commands). Your marks and cursor stay on their
modules.

## Listing what was found

`rug list` prints the config file in use and the discovered modules, then
exits. It takes `--filter` and `--exclude`, to preview what a
[headless run](../headless.md#flags) would select.
