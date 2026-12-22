# Module discovery

rug walks the tree under the start directory (`--dir`, defaulting to the
current directory) and lists the modules it finds.

## What counts as a module

Any directory holding `*.tf`, `*.tf.json`, `*.tofu` or `*.tofu.json` files.

It is a **root module** (runnable) when it has a lock file, local state, or a
`backend` or `cloud` block inside its `terraform` block; otherwise it is a
**library module**. Symlinked configuration files count, symlinked directories
are not followed.

## Library modules

Library modules are hidden by default. `--show-library`, or
`show_library_modules = true` in [`rug.toml`](../configuration.md), also lists
modules with no backend/cloud/state signals.

## Skipped directories

Directories named in `ignore_dirs` in [`rug.toml`](../configuration.md) are
skipped during discovery.

## After adding or removing a module

rug looks for modules when it starts. In an open rug, press `r` on the Select
screen to look again; `rug ctl refresh` does the same from
[another terminal](../agents.md#commands). Your marks and cursor stay on their
modules.

## Listing what was found

`rug list` prints the config file in use and the discovered modules, then
exits.
