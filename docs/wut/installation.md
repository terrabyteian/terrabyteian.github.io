---
render_macros: true
---

# Installation

Use either Homebrew or the install script, not both: the script's copy in
`~/.local/bin` usually comes first on `PATH` and hides the Homebrew one.

=== "Homebrew"

    For macOS on Apple Silicon, and Linux:

    ```sh
    brew install terrabyteian/tap/wut
    ```

    Upgrade with `brew upgrade wut`.

=== "Install script"

    ```sh
    curl -fsSL https://raw.githubusercontent.com/terrabyteian/wut/master/install.sh | sh
    ```

    Pin a specific version (the [changelog](changelog.md) lists them):

    ```sh
    curl -fsSL https://raw.githubusercontent.com/terrabyteian/wut/master/install.sh | WUT_VERSION={{ wut_version }} sh
    ```

    The script puts `wut` in `~/.local/bin` (override with `WUT_INSTALL_DIR`);
    make sure that directory is on your `PATH`. It checks the download against
    the release's SHA-256 checksums and stops on a mismatch.

=== "From source"

    Requires Rust:

    ```sh
    cargo install --locked --git https://github.com/terrabyteian/wut
    ```

## Supported platforms

| OS | Architecture |
|---|---|
| macOS | arm64 (Apple Silicon) |
| Linux | x86_64 |
| Linux | arm64 |

The Linux builds need glibc, so they don't run on Alpine (musl). There is no
Intel Mac build.

## First run

```sh
wut                    # live, 4 refreshes per second
wut --interval 1000    # once per second
wut --once             # one plain-text report, then exit
wut --temperatures     # start with the temperatures
```

`--interval` is in milliseconds, from 50 to 10000. Press ++question++ for the
keys and ++q++ to quit.
