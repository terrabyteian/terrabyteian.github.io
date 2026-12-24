// Plays the demos. Each demo-*.json is what a terminal showed, recorded by
// scripts/record-*-demo*.py, so it is drawn as text and is sharp at any size.
// A <video> with the same name stands in for it until then, or if it can't load.
const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
const ICONS = {
  play: '<path d="M4 2.5 13.5 8 4 13.5z"/>',
  pause: '<path d="M3.5 2.5h3v11h-3zm6 0h3v11h-3z"/>',
};

function terminal(video, demo) {
  const box = document.createElement("div");
  box.className = "tb-term";
  box.style.setProperty("--cols", demo.cols);
  box.innerHTML = `<pre role="img"></pre><div class="tb-term-bar">
    <button type="button"><svg width="14" height="14" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"></svg></button>
    <input type="range" min="0" step="0.1" aria-label="Position in the recording">
    <span class="tb-key" aria-hidden="true"></span></div>`;
  const [screen, bar] = box.children;
  const [button, range, key] = bar.children;
  screen.setAttribute("aria-label", video.getAttribute("aria-label"));
  range.max = demo.duration;
  const rows = Array.from({ length: demo.rows }, () => screen.appendChild(document.createElement("div")));

  // The browser's fallback for a missing glyph can be wider than a cell, so
  // anything but ASCII gets a box of exactly its own width.
  const paint = (row, runs) => row.replaceChildren(...runs.flatMap(([text, style]) => {
    const [fg, bg, bold] = demo.styles[style];
    return (text.match(/[\x20-\x7e]+|[^\x20-\x7e]+/g) ?? []).map((part) => {
      const span = document.createElement("span");
      span.textContent = part;
      if (fg) span.style.color = "#" + fg;
      if (bg) span.style.background = "#" + bg;
      if (bold) span.style.fontWeight = 700;
      if (part.charCodeAt(0) > 126) {
        span.className = /^[│┃]$/.test(part) ? "tb-cell tb-rule" : "tb-cell";
        span.style.width = `calc(var(--cell) * ${[...part].length})`;
      }
      return span;
    });
  }));

  let time = 0, next = 0, playing = false, last;
  const seek = (to) => {
    if (to < time) next = 0;
    time = to;
    const changed = new Map();
    for (; next < demo.frames.length && demo.frames[next][0] <= time; next++) {
      for (const [y, runs] of demo.frames[next][1]) changed.set(y, runs);
    }
    for (const [y, runs] of changed) paint(rows[y], runs);
    range.value = time;
    range.style.setProperty("--at", `${(time / demo.duration) * 100}%`);
    const pressed = demo.keys.findLast(([at]) => at <= time && time - at < 0.9);
    key.textContent = pressed ? pressed[1].replace(" ", "space") : "";
    box.dispatchEvent(new CustomEvent("seek", { detail: time }));
  };
  const tick = (now) => {
    if (!playing) return;
    const to = time + Math.min(now - last, 250) / 1000;
    last = now;
    seek(to > demo.duration + 1.5 ? 0 : to);
    requestAnimationFrame(tick);
  };
  const setPlaying = (on) => {
    button.setAttribute("aria-label", on ? "Pause" : "Play");
    button.firstElementChild.innerHTML = on ? ICONS.pause : ICONS.play;
    if (on && !playing) requestAnimationFrame((now) => { last = now; tick(now); });
    playing = on;
  };
  button.onclick = () => setPlaying(!playing);
  screen.onclick = () => { if (!String(getSelection())) setPlaying(!playing); };
  range.oninput = () => { setPlaying(false); seek(Number(range.value)); };

  // At rest, show the moment the demo is about.
  seek(demo.duration * Number(video.dataset.poster ?? 0.6));
  setPlaying(false);
  video.replaceWith(box);
  return { box, seek, setPlaying };
}

function whenVisible(element, run) {
  // Once only, so a reader's pause sticks.
  new IntersectionObserver((entries, observer) => {
    if (!entries.some((entry) => entry.isIntersecting)) return;
    observer.disconnect();
    run();
  }, { threshold: 0.35 }).observe(element);
}

for (const video of document.querySelectorAll("video[data-autoplay], .tb-demo video")) {
  const autoplay = "autoplay" in video.dataset && !reducedMotion.matches;
  const source = video.dataset.text;
  if (!source) {
    if (autoplay) whenVisible(video, () => video.play().catch(() => {}));
    continue;
  }
  fetch(source).then((response) => response.ok ? response.json() : Promise.reject()).then((demo) => {
    const player = terminal(video, demo);
    const chapters = document.querySelectorAll(".tb-chapters button");
    if (demo.chapters.length && chapters.length) {
      const starts = demo.chapters.map(([at]) => at);
      player.box.addEventListener("seek", ({ detail }) => {
        const current = starts.findLastIndex((at) => at <= detail);
        chapters.forEach((button, i) => i === current
          ? button.setAttribute("aria-current", "step") : button.removeAttribute("aria-current"));
      });
      chapters.forEach((button, i) => {
        button.disabled = false;
        button.onclick = () => { player.seek(starts[i]); player.setPlaying(!reducedMotion.matches); };
      });
      player.seek(demo.duration * Number(video.dataset.poster ?? 0.6));
    }
    if (autoplay) whenVisible(player.box, () => { player.seek(0); player.setPlaying(true); });
  }).catch(() => {});
}

// The build takes versions from the changelogs. This covers the time between a
// release and the next deploy.
for (const version of document.querySelectorAll(".tb-version[data-repo]")) {
  fetch(`https://api.github.com/repos/terrabyteian/${version.dataset.repo}/releases/latest`)
    .then((response) => response.ok ? response.json() : {})
    .then(({ tag_name }) => {
      if (/^v\d+\.\d+\.\d+$/.test(tag_name)) version.textContent = tag_name;
    })
    .catch(() => {});
}
