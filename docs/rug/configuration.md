# Configuration

rug reads `rug.toml` from the start directory (`--dir`, defaulting to the
current directory) or the nearest ancestor that has one, stopping at the
repository root (the directory holding `.git`) or your home directory — so one
`rug.toml` at the top of the repo applies at any depth, and an unrelated
project's config further up is never picked up. If none is found there, rug
looks the same way from the current directory.

`rug list` prints which file was used. A `rug.toml` that exists but can't be
parsed is an error rather than being ignored. So is a key rug doesn't know: a
misspelt `parallelism` stops rug, with the line and the valid keys, instead of
leaving you with the default.

Because `binary` names a program to run, rug refuses a `rug.toml` owned by
another user. It accepts your own, root's, and one owned by whoever owns the
directory you started from, so a repo mounted into a container works.

## `rug.toml`

All fields are optional:

```toml
# Name on PATH, or absolute path, of the terraform/tofu binary.
# Overridden by TF_BINARY env var; auto-detected if omitted.
binary = "tofu"

# Maximum number of concurrent terraform processes (default: 4, minimum: 1).
# --parallelism overrides it for one headless run.
parallelism = 4

# Directories to skip during module discovery.
# The start directory itself is always searched, whatever its name.
# Git worktrees below it are always skipped.
ignore_dirs = [".terraform", ".git", "node_modules", ".terragrunt-cache"]

# Also list library modules (no backend/cloud/lock signals) in `rug list`,
# like --show-library (default: false).
show_library_modules = false

# Let `rug ctl` talk to an open rug (default: true).
control = true
```

## Binary detection

rug picks the binary to run in this order:

1. `TF_BINARY` environment variable
2. `binary` field in `rug.toml`
3. `tofu` on PATH
4. `terraform` on PATH

## Environment variables

| Variable | Effect |
|---|---|
| `TF_BINARY` | Name on PATH, or absolute path, of the terraform/tofu binary; overrides `binary` in `rug.toml` |
| `TF_DATA_DIR` | rug looks there instead of in `.terraform`, relative to each module as terraform does |
| `TF_INPUT` | Tasks run with `TF_INPUT=0` unless you set this yourself |
| `NO_COLOR` | Any non-empty value strips colour from [headless output](headless.md#colour) on a terminal too |
