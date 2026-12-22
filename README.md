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

1. Add its pages under `docs/<project>/`.
2. Add a section for it under `nav:` in `mkdocs.yml`.
3. Link to it from `docs/index.md`. The Documentation link in
   `overrides/partials/header.html` currently goes straight to rug. Point it
   to a project index when a second set of docs is available.

## rug's version

`{{ rug_version }}` is the newest entry in `docs/rug/changelog.md`, read by
`main.py` when the site is built. Pages that use it have `render_macros: true` in
their front matter. Don't write the version out by hand.

## rug's demo videos

The recordings under `docs/assets/rug/` come from the rug repo. After
re-recording there (`scripts/record-demos.sh`), bring them over with:

```sh
scripts/sync-rug-demos.sh ../rug
```
