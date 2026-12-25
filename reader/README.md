# Reading edition

Run from the repository root with Python 3.11 or later in a virtual environment.

```sh
python -m pip install Markdown==3.8
python reader/build.py
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

Open http://127.0.0.1:8000/. You can also open `_site/index.html` directly. The search index is local. Mermaid diagrams request the renderer from jsDelivr. When unavailable the lesson includes the diagram source. Use a fresh output folder for publication so obsolete files cannot carry over.

The build reads the handbook Markdown, copies its examples and illustrations, creates a starter ZIP with its license and checks local links. Keep the lesson text in the source guides. The homepage layout, navigation and styling live here. The homepage takes its welcome, ground rules and page directory from the main README, so edit those there. Checklist ticks are kept in the reader's own browser.

For GitHub Pages, choose GitHub Actions as the Pages source under Settings → Pages. After merging, run the Reader workflow on main with the publish option checked. Review a build first by downloading its reader artifact. No paid account, analytics or backend is needed by a reader.

The build also creates `park-workshop.epub` from selected lessons and the original workbook exercise. To generate only the sample, run `python reader/book.py` from the repository root. The EPUB can be read offline. Link and XML checks run during generation.


For a visual review, open the Reader workflow run and download `reader-proofs` within seven days. Compare the home page, first chapter and first project at 390 and 1360 pixels wide. These Chrome captures stay separate from the published site. Use the `reader` download to try navigation and search.
