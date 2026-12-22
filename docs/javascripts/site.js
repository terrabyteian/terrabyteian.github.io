const player = document.querySelector(".tb-player");
const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");

if (player) {
  const video = player.querySelector("video");
  const [toggle, expand] = player.querySelectorAll(".tb-controls button");
  const demos = player.querySelector(".tb-demos");
  const setPlayback = () => {
    toggle.setAttribute("aria-label", video.paused ? "Play demo" : "Pause demo");
    toggle.querySelector("path").setAttribute("d", video.paused
      ? "M3 1 14 8 3 15Z" : "M3 2h3v12H3zm7 0h3v12h-3z");
  };
  const play = () => video.play().catch(() => { video.controls = true; });
  video.controls = false;
  if (document.fullscreenEnabled) {
    expand.hidden = false;
    expand.onclick = () => video.requestFullscreen().catch(() => { video.controls = true; });
    video.onfullscreenchange = () => { video.controls = document.fullscreenElement === video; };
  } else if (video.webkitEnterFullscreen) {
    expand.hidden = false;
    expand.onclick = () => video.webkitEnterFullscreen();
  }
  toggle.hidden = demos.hidden = false;
  toggle.onclick = () => video.paused ? play() : video.pause();
  video.onclick = () => { if (!video.controls) toggle.click(); };
  video.onplay = video.onpause = setPlayback;
  setPlayback();
  if (!reducedMotion.matches) play();

  for (const button of demos.children) {
    button.onclick = () => {
      demos.querySelector('[aria-pressed="true"]').setAttribute("aria-pressed", "false");
      button.setAttribute("aria-pressed", "true");
      const path = "assets/rug/demo-" + button.dataset.demo;
      video.poster = path + ".jpg";
      video.src = path + ".mp4";
      video.setAttribute("aria-label", "rug demo — " + button.textContent);
      play();
    };
  }
}
if (!reducedMotion.matches) {
  document.querySelector(".tb-demo video[data-autoplay]")?.play().catch(() => {});
}

// The build takes rug's version from the changelog. This covers the time between
// a release and the next deploy.
const version = document.querySelector(".tb-version");
if (version) {
  fetch("https://api.github.com/repos/terrabyteian/rug/releases/latest")
    .then((response) => response.ok ? response.json() : {})
    .then(({ tag_name }) => {
      if (/^v\d+\.\d+\.\d+$/.test(tag_name)) version.textContent = tag_name;
    })
    .catch(() => {});
}
