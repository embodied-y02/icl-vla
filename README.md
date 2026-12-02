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

## Animated context cards

The context explorer uses 18 compact H.264 MP4 clips and JPEG posters in
`static/videos/`. Five ketchup demonstrations supply the four shots and query;
four drawer demonstrations supply the wrong-task shots. Both camera views use
matching source frames. Clips loop silently at 2x speed, pause outside the viewport
or when the tab is hidden, and start paused for reduced-motion preferences.
The Play/Pause videos button controls all ten visible camera tiles.

Source attribution and license are in `static/videos/NOTICE.txt`; exact dataset
revisions and episode IDs are in `static/videos/sources.json`. These are illustrative
clips, not actual retrieval outputs. Keep the large source HDF5 files outside Git.
To regenerate using Python with h5py, pillow, imageio, and imageio-ffmpeg:

```sh
python tools/export_context_videos.py /path/to/ketchup_demo.hdf5 /path/to/drawer_demo.hdf5
```
