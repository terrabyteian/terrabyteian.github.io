---
description: Install rug, discover Terraform or OpenTofu root modules, and run commands across them in parallel from one terminal.
---

# rug

Run Terraform or OpenTofu across multiple modules in parallel. rug finds root
modules in your repo and shows the progress, output, and resource changes for
each one. Use the terminal interface to review plans or [run headless](headless.md)
in scripts and CI.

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
  <video data-autoplay muted loop playsinline controls poster="/assets/rug/demo-hero.jpg" aria-label="Eighteen terraform modules planned in parallel on the rug status board">
    <source src="/assets/rug/demo-hero.mp4" type="video/mp4">
  </video>
</figure>

<span id="highlights"></span>

## Guides

| Task | Guide |
| --- | --- |
| Decide whether rug fits your workflow | [Why rug](why.md) |
| Filter a large repo and mark modules | [Selecting modules](tui/selecting.md) |
| Read live output and review resource counts | [Running commands](tui/running.md) |
| Apply the exact plan you reviewed | [Cached plans](tui/cached-plans.md) |
| Inspect individual resources and target a plan | [State explorer](tui/state-explorer.md) |
| Let a coding agent plan, and approve what it applies | [Coding agents](agents.md) |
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
