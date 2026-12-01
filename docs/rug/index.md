# rug

**Run terraform/tofu across every module in your repo — in parallel, from one terminal.**

rug discovers the root modules under a directory tree and multiplexes commands
across them: an interactive TUI by default, a headless CLI for scripts and CI.

<figure class="tb-demo">
  <video autoplay muted loop playsinline controls poster="/assets/rug/demo-hero.jpg" aria-label="Eighteen terraform modules planned in parallel on the rug status board">
    <source src="/assets/rug/demo-hero.mp4" type="video/mp4">
  </video>
</figure>

## Highlights

- **Pick modules fast** — filter as you type, multi-select, and fold the tree
  by depth. See [Selecting modules](tui/selecting.md).
- **Watch every run, live** — one board with status, timing and resource
  changes per module, and the output streaming underneath. See
  [Running commands](tui/running.md).
- **Apply the exact plan you reviewed** — a successful plan is saved in memory
  and consumed by the next apply. See [Cached plans](tui/cached-plans.md).
- **Browse and target state** — inspect resources, then plan, apply, taint or
  remove exactly the ones you select. See [State explorer](tui/state-explorer.md).
- **The same engine in CI** — per-module prefixed output and meaningful exit
  codes. See [Headless mode](headless.md).
- **Clean shutdown** — quitting, ++ctrl+c++, a `kill`, a CI cancel or a dropped
  ssh session interrupts running tasks so terraform can release its state locks
  before rug exits.

New here? [Why rug](why.md) says when it is the right tool, and
[Your first session](getting-started.md) walks through one from start to
finish.

## Quick start

Install with Homebrew:

```sh
brew install terrabyteian/tap/rug
```

Then point it at your infrastructure:

```sh
rug                    # discover modules under the current directory
rug --dir infra/       # start from a specific root
```

Other ways to install are on the [Installation](installation.md) page.

## License

rug is licensed under either of the
[Apache License, Version 2.0](https://github.com/terrabyteian/rug/blob/master/LICENSE-APACHE)
or the [MIT license](https://github.com/terrabyteian/rug/blob/master/LICENSE-MIT),
at your option. The source is on
[GitHub](https://github.com/terrabyteian/rug).
