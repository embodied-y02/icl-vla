# Project page

Static homepage for "What Makes Good In-Context Examples for Vision-Language-Action Models?".
No build step: `index.html` + `static/`.

## Before going public
- `index.html`: set the arXiv link (`id="arxiv-link"`) and code link (`id="code-link"`) hrefs, and delete their `aria-disabled="true"` and `<small>soon</small>`.
- `index.html`: replace `arXiv:XXXX.XXXXX` in the BibTeX block.
- `static/paper.pdf` is the current arXiv PDF; swap it or point the Paper button at arXiv.

## Deploy on GitHub Pages
Live URL: https://embodied-y02.github.io/icl-vla/ (repo `embodied-y02/icl-vla`).
Upload this folder's contents to the repo root, then Settings → Pages → Deploy from a branch → `main` / `(root)`.
If the org or repo name changes, update `og:url`, `og:image` and `canonical` in `index.html`.

## Local preview
`python3 -m http.server 8000` inside this folder, then open http://localhost:8000.
