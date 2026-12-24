# terrabyteian.github.io

Home page and project docs for terrabyteian, built with
[Zensical](https://zensical.org/) and served
by GitHub Pages.

```sh
uv run zensical serve    # preview at http://localhost:8000
uv run zensical build
```

Pushing to `main` deploys the site.

## Adding a project

1. Add its pages under `docs/<project>/`. `index.md` is the project's own front
   page, as `docs/rug/index.md` is rug's.
2. In `mkdocs.yml`, add a section for it under `nav:`, and an entry under
   `extra.projects` for its links in the header.
3. Add an `<article class="tb-project">` for it to `docs/index.md`.

## Versions

`{{ rug_version }}` and `{{ wut_version }}` are the newest entries in
`docs/rug/changelog.md` and `docs/wut/changelog.md`, read by
`main.py` when the site is built. Pages that use it have `render_macros: true` in
their front matter. Don't write the version out by hand.

## rug's demos

Demos play as text, not video, so they are sharp at any size. The recordings
are `docs/assets/rug/demo-*.json`, made by playing rug's own tapes against a
real rug:

```sh
uv run scripts/record-text-demos.py ../rug              # all of them
uv run scripts/record-text-demos.py ../rug demo-home    # one
```

Build rug and initialise its fixtures first; `scripts/record-demos.sh` in the
rug repo does both. The longer session on the home page and rug's front page is
`demos/demo-home.tape`, here.

The MP4s are the fallback for a browser without JavaScript. `demo-agent` is only
a video, because it is a real Claude Code session. After re-recording those in
the rug repo, bring them over with:

```sh
scripts/sync-rug-demos.sh ../rug
```

## wut's demo

`docs/assets/wut/demo.json` is recorded in a container with a workload of its own
(`demos/wut/`), because wut shows everything that runs on the machine:

```sh
uv run scripts/record-wut-demo.py ../wut
```

`demo.jpg` is a still of it, for browsers without JavaScript.

The GIF in wut's README is the same recording. Remake it after re-recording:

```sh
vhs demos/wut/demo-gif.tape && mv demo.gif ../wut/docs/demo.gif
```
