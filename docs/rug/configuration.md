# Configuration

rug reads `rug.toml` from the start directory (`--dir`, defaulting to the
current directory) or the nearest ancestor that has one, stopping at the
repository root (the directory holding `.git`) or your home directory — so one
`rug.toml` at the top of the repo applies at any depth, and an unrelated
project's config further up is never picked up.

`rug list` prints which file was used. A `rug.toml` that exists but can't be
parsed is an error rather than being ignored.

## `rug.toml`

All fields are optional:

```toml
# Path to the terraform/tofu binary.
# Overridden by TF_BINARY env var; auto-detected if omitted.
binary = "tofu"

# Maximum number of concurrent terraform processes (default: 4, minimum: 1).
parallelism = 4

# Directories to skip during module discovery.
ignore_dirs = [".terraform", ".git", "node_modules", ".terragrunt-cache"]

# Also list library modules (no backend/cloud/lock signals) in `rug list`,
# like --show-library (default: false).
show_library_modules = false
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
| `TF_BINARY` | Path to the terraform/tofu binary; overrides `binary` in `rug.toml` |
| `TF_INPUT` | Tasks run with `TF_INPUT=0` unless you set this yourself |
| `NO_COLOR` | Any non-empty value strips colour from [headless output](headless.md#colour) on a terminal too |
