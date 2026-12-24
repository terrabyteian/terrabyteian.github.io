---
title: rug, one board for a whole Terraform repo
description: rug gives you one board for every Terraform or OpenTofu module in your repo. Plan, read, apply exactly what you read, and work on state. Coding agents can use it too, but only you approve.
render_macros: true
hide:
  - navigation
  - toc
  - footer
---

<div class="tb-home" markdown>
<div class="tb-hero" markdown>

# Your whole Terraform repo on one board

rug is a terminal app for Terraform and OpenTofu. Plan every module together, apply exactly the plans you read, and work on state without leaving the board. Your coding agent can use it too, but changes to your infrastructure wait for your <kbd>y</kbd>.

<div class="tb-start" markdown>
<div class="tb-install" markdown>

```sh
brew install terrabyteian/tap/rug
```

</div>

[Other installs](installation.md) [Docs](overview.md) [What’s new in <span class="tb-version" data-repo="rug">{{ rug_version }}</span>](changelog.md)

</div>
</div>

<video data-autoplay data-text="/assets/rug/demo-home.json" data-poster="0.86" class="tb-stage" controls muted playsinline preload="none" poster="/assets/rug/demo-hero.jpg" src="/assets/rug/demo-hero.mp4" aria-label="A rug session: eighteen modules are planned, one plan is read in full, a child module is targeted from the state explorer, and an apply requested through rug ctl is approved"></video>

<ol class="tb-chapters">
  <li><button type="button" disabled><b>Plan the repo</b> Every module gets a row with its status and what would change.</button></li>
  <li><button type="button" disabled><b>Read any of it</b> Each plan has its own output, never interleaved.</button></li>
  <li><button type="button" disabled><b>Work on state</b> Browse resources, then target, taint or remove them.</button></li>
  <li><button type="button" disabled><b>Let an agent ask</b> Its request waits in the header until you open it.</button></li>
  <li><button type="button" disabled><b>Apply that plan</b> The one you were shown, not a new one.</button></li>
</ol>

<section markdown>

## Built for the part that can go wrong

<dl class="tb-care">
  <div><dt>What you read is what runs</dt><dd>Apply uses the saved plan. If a newer one lands while the dialog is open, rug shows it and asks again.</dd></div>
  <div><dt>Plans aren’t left on disk</dt><dd>They can hold secrets. rug’s never get a path on your filesystem, and they’re gone when it exits, even after a crash.</dd></div>
  <div><dt>Cancelling releases the lock</dt><dd>Cancel, quit or lose your ssh session, and Terraform gets an interrupt and time to shut down.</dd></div>
  <div><dt>You can’t approve by accident</dt><dd>Only <kbd>y</kbd> confirms. Enter backs out, and pasted text or a burst of early keys is ignored.</dd></div>
  <div><dt>Secrets stay masked</dt><dd>The state explorer hides sensitive values until you ask for them, one resource at a time.</dd></div>
  <div><dt>Nothing to set up</dt><dd>It works on the directories you already have. No wrapper files, and no config needed.</dd></div>
</dl>
</section>

<section class="tb-pair" markdown>
<div markdown>

## With your agent

Install the skill once, then say “open rug and plan the networking modules”. The agent’s plans show up on your board, and it leaves your own plans and tasks alone.

<div class="tb-install" markdown>

```sh
rug skill install
```

</div>

[How agents work in rug](agents.md)

</div>
<div markdown>

## In CI

The same engine runs without the interface. Output is prefixed by module, the summary goes to stderr, and a failed plan fails the job.

<div class="tb-install" markdown>

```sh
rug --dir infra/ plan --all
```

</div>

[Headless mode](headless.md)

</div>
</section>

<p class="tb-not" markdown>rug doesn’t order modules by dependency, comment on pull requests or run on Windows. If you need those, [here’s when to use something else](why.md#when-rug-is-the-wrong-tool).</p>
</div>
