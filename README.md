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
2. Add a tab for it under `nav:` in `mkdocs.yml`.
3. Add a card for it to `docs/index.md`.

## rug's demo videos

The recordings under `docs/assets/rug/` come from the rug repo. After
re-recording there (`scripts/record-demos.sh`), bring them over with:

```sh
scripts/sync-rug-demos.sh ../rug
```
