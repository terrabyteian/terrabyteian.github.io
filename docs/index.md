---
title: Tools I’ve built
render_macros: true
hide:
  - navigation
  - toc
  - footer
---

<div class="tb-home" markdown>
<div class="tb-hero" id="terrabyteian" markdown>
<div markdown>

# Tools I’ve <span>built.</span>

My open-source projects, demos, and documentation.

</div>
<img src="assets/toolbox.svg" alt="" width="440" height="250">
</div>

<div class="tb-heading">Featured project</div>

<div class="tb-project" markdown>
<div markdown>
<div class="tb-name" markdown>

## [rug](rug/index.md)

[{{ rug_version }}](rug/changelog.md){ .tb-version }
<span class="tb-lang">Rust</span>

</div>

### Terraform & OpenTofu multiplexer

Run commands across modules in parallel from one terminal. Watch each plan in the interactive TUI, or run headless in CI.

[Your coding agent](rug/agents.md) can work in it too: it plans on your board, and nothing is applied until you press `y`.

<div class="tb-install" markdown>

```sh
brew install terrabyteian/tap/rug
```

</div>
<div class="tb-actions" markdown>

[Read the docs :material-arrow-right:](rug/index.md){ .md-button .md-button--primary }
[:fontawesome-brands-github: GitHub](https://github.com/terrabyteian/rug){ .md-button }

</div>
</div>
<div class="tb-player">
  <div class="tb-bar">
    <span class="tb-lights"></span>
    <span>rug — demo</span>
    <div class="tb-controls">
      <button type="button" aria-label="Pause demo" hidden>
        <svg width="16" height="16" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M3 2h3v12H3zm7 0h3v12h-3z"/></svg>
      </button>
      <button type="button" aria-label="View demo fullscreen" hidden>
        <svg width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M2 6V2h4m4 0h4v4m0 4v4h-4m-4 0H2v-4"/></svg>
      </button>
    </div>
  </div>
  <video controls muted loop playsinline poster="assets/rug/demo-hero.jpg" aria-label="Planning 18 modules in parallel" src="assets/rug/demo-hero.mp4"></video>
  <div class="tb-demos" role="group" aria-label="Choose a recording" hidden>
    <button type="button" data-demo="hero" aria-pressed="true">Parallel plans</button>
    <button type="button" data-demo="agent" aria-pressed="false">Coding agent</button>
    <button type="button" data-demo="explorer" aria-pressed="false">State explorer</button>
    <button type="button" data-demo="headless" aria-pressed="false">Headless</button>
  </div>
</div>
</div>

<div class="tb-heading">Documentation</div>
<div class="tb-links" markdown>

- [:material-download-outline: **Installation** Get rug running on macOS or Linux.](rug/installation.md)
- [:material-console-line: **Your first session** Select modules, plan, and apply.](rug/getting-started.md)
- [:material-robot-outline: **Coding agents** Let an agent plan, and approve what it applies.](rug/agents.md)

</div>
</div>
