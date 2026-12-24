---
description: Install rug, discover Terraform or OpenTofu root modules, and run commands across them in parallel from one terminal, by hand or with a coding agent.
---

# rug docs

rug puts every Terraform or OpenTofu root module in your repo on one board. Plan
them together, read each one's output, apply exactly the plans you read, and
[work on state](tui/state-explorer.md) without leaving the terminal. A
[coding agent](agents.md) can work on the same board beside you, and only you can
approve what it wants to apply. In scripts and CI, [run it headless](headless.md).

## Quick start

With Homebrew on Apple Silicon or Linux, install rug and list the modules
under your current directory.

```sh
brew install terrabyteian/tap/rug
rug list
```

Run `rug` to open the module picker. Press ++space++ to mark a module and
`p` to plan the selection. If you need to initialize the modules first,
press `i` and wait for initialization to finish before planning.

[Your first session :material-arrow-right:](getting-started.md){ .md-button .md-button--primary }
[Other install options](installation.md){ .md-button }

<figure class="tb-demo">
  <video data-autoplay muted loop playsinline controls preload="none" data-text="/assets/rug/demo-hero.json" data-poster="0.6" poster="/assets/rug/demo-hero.jpg" aria-label="Eighteen terraform modules planned in parallel on the rug status board">
    <source src="/assets/rug/demo-hero.mp4" type="video/mp4">
  </video>
</figure>

## Work with your coding agent

Tell your agent "open rug and plan the networking modules". The plans run on a
board you can watch, and the agent reports what they would change. Say "apply the
first one" and rug asks *you*: nothing changes until you press `y`. It works side
by side in tmux, herdr, Rex or any other multiplexer, or with a rug you already
have open in another terminal.

<figure class="tb-demo">
  <video controls muted loop playsinline preload="none" poster="/assets/rug/demo-agent.jpg" aria-label="A coding agent opens rug, plans three modules, and asks to apply one, which runs once the user approves it in rug">
    <source src="/assets/rug/demo-agent.mp4" type="video/mp4">
  </video>
</figure>

```sh
rug skill install
```

Run that once to teach your agents to use rug.
[Working with coding agents](agents.md) covers what they can do and what stays
yours.

<span id="highlights"></span>

## Guides

| Task | Guide |
| --- | --- |
| Decide whether rug fits your workflow | [Why rug](why.md) |
| Let a coding agent plan, and approve what it applies | [Coding agents](agents.md) |
| Filter a large repo and mark modules | [Selecting modules](tui/selecting.md) |
| Read live output and review resource counts | [Running commands](tui/running.md) |
| Apply the exact plan you reviewed | [Cached plans](tui/cached-plans.md) |
| Inspect individual resources and target a plan | [State explorer](tui/state-explorer.md) |
| Stop running tasks and release locks | [Quitting](tui/quitting.md) |
| Set concurrency or choose a binary | [Configuration](configuration.md) |

## Reference

- [CLI commands and flags](reference/cli.md)
- [Keyboard shortcuts](reference/key-bindings.md)
- [Module discovery rules](reference/modules.md)
- [Frequently asked questions](faq.md)
- [Changelog](changelog.md)

## License

rug is licensed under either of the
[Apache License, Version 2.0](https://github.com/terrabyteian/rug/blob/master/LICENSE-APACHE)
or the [MIT license](https://github.com/terrabyteian/rug/blob/master/LICENSE-MIT),
at your option. The source is on
[GitHub](https://github.com/terrabyteian/rug).
