---
render_macros: true
---

# Installation

Use either Homebrew or the install script, not both: the script's copy in
`~/.local/bin` usually comes first on `PATH` and hides the Homebrew one.

=== "Homebrew"

    For macOS on Apple Silicon, and Linux:

    ```sh
    brew install terrabyteian/tap/rug
    ```

    Upgrade with `brew upgrade rug`.

=== "Install script"

    ```sh
    curl -fsSL https://raw.githubusercontent.com/terrabyteian/rug/master/install.sh | sh
    ```

    Pin a specific version (the [changelog](changelog.md) lists them):

    ```sh
    curl -fsSL https://raw.githubusercontent.com/terrabyteian/rug/master/install.sh | RUG_VERSION={{ rug_version }} sh
    ```

    The installer places the `rug` binary in `~/.local/bin` (override with
    `RUG_INSTALL_DIR`) — make sure that directory is on your `PATH`.

    The installer checks the download against the release's published SHA-256
    checksums and aborts on a mismatch. It needs `sha256sum` or `shasum`.
    Releases up to v0.13.3 predate published checksums, so pinning one of them
    installs with a warning that the download was not verified.

=== "From source"

    Requires Rust. From a checkout of the
    [repository](https://github.com/terrabyteian/rug):

    ```sh
    cargo install --locked --path .
    ```

## Supported platforms

| OS | Architecture |
|---|---|
| macOS | arm64 (Apple Silicon) |
| Linux | x86_64 |
| Linux | arm64 |

The Linux builds need glibc 2.30 or newer, so Alpine (musl) is not supported.
There is no Intel Mac build.

## First run

```sh
rug                    # discover modules under the current directory
rug --dir infra/       # start from a specific root
```

rug finds the terraform or tofu binary by itself; see
[Configuration](configuration.md#binary-detection) to choose one.
