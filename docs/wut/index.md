---
title: wut, a process monitor you can read at a glance
description: wut shows what your machine is doing and who is responsible, on one screen. One row per app, live rankings for CPU, memory and disk, and no invented numbers. For macOS and Linux.
render_macros: true
hide:
  - navigation
  - toc
  - footer
---

<div class="tb-home" markdown>
<div class="tb-hero" markdown>

# What is my machine doing, and who is responsible?

wut is a process monitor for the terminal that you can read at a glance. The top line says it in words, every app is one row, and CPU, memory and disk are ranked side by side, so there is nothing to switch between.

<div class="tb-start" markdown>
<div class="tb-install" markdown>

```sh
brew install terrabyteian/tap/wut
```

</div>

[Other installs](installation.md) [Docs](reading.md) [What’s new in <span class="tb-version" data-repo="wut">{{ wut_version }}</span>](changelog.md)

</div>
</div>

<video data-autoplay data-text="/assets/wut/demo.json" data-poster="0.31" class="tb-stage" controls muted playsinline preload="none" poster="/assets/wut/demo.jpg" aria-label="A wut session on a small server: a build and a video encode start and the top line names them, nginx is opened to show its processes, and ffmpeg is stopped after a question"></video>

<ol class="tb-chapters" style="--n: 4">
  <li><button type="button" disabled><b>All is well</b> The top line says so, and you can stop reading there.</button></li>
  <li><button type="button" disabled><b>Something isn’t</b> A build and a video encode start. The line names who is behind it.</button></li>
  <li><button type="button" disabled><b>Look inside</b> Nineteen nginx processes are one row, until you open it.</button></li>
  <li><button type="button" disabled><b>Stop it</b> Press <kbd>x</kbd>. wut says what it is about to stop, and asks first.</button></li>
</ol>

<section markdown>

## Numbers you can believe

<dl class="tb-care">
  <div><dt>Unknown is never zero</dt><dd>What the system won’t say is shown as –. Estimates carry a ~, and a total with a part missing a ≥.</dd></div>
  <div><dt>Nothing goes missing</dt><dd>Programs that come and go between two refreshes, as in a build, get a row of their own.</dd></div>
  <div><dt>Fresh, not jumpy</dt><dd>The screen updates four times a second. Rates are averages over the last second, however fast you refresh.</dd></div>
  <div><dt>Rows hold still</dt><dd>While you move through the list its order is frozen, so you stop the process you meant.</dd></div>
  <div><dt>Names you recognise</dt><dd>Browser helpers count towards their browser, and a script is called by its name, not “node”.</dd></div>
  <div><dt>Why the fan is on</dt><dd>Press <kbd>t</kbd> for the temperature of every part, the fans, and the apps keeping the CPU busy.</dd></div>
  <div><dt>Light on its feet</dt><dd>About 2% of one core with a thousand processes. The title line shows what it uses right now.</dd></div>
</dl>
</section>

<section class="tb-pair" markdown>
<div markdown>

## Without root

wut runs as you. On macOS it still shows live CPU and memory use for system processes such as WindowServer, which most tools can only read with <code>sudo</code>.

[Where the numbers come from](numbers.md)

</div>
<div markdown>

## In a script

One plain-text report, with the same names and the same ranking.

<div class="tb-install" markdown>

```sh
wut --once
```

</div>
</div>
</section>

<p class="tb-not" markdown>wut has no tree view, no per-thread view and no history to scroll back through, and it doesn’t run on Windows or Intel Macs. If you need those, htop and btop are good at them.</p>
</div>
