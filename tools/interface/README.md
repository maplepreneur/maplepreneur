# Build the Maplepreneur web kit

The [web kit](../../icons/web/) includes every entry in the [gallery](../../icons/). The 292 [interface controls](../../icons/gallery/interface-controls.md) also have drawing sources here. Run these commands from this directory in a full checkout with Python 3.11 or later and Pillow.

```sh
uv run --with pillow python build.py ./output --full
```

Choose a fresh output directory. The build redraws the controls, copies the remaining SVG and PNG pairs unchanged and generates the picker, CSS files, SVG sprite and JSON index under `output/web/`. The optional `--full` flag adds native and high-resolution control PNGs. To preview animation, keep the standard GIFs under `../Motion/` relative to the generated stylesheets.

## Add an illustration

1. Add the PNG, SVG, optional standard motion GIF and corresponding gallery row under `icons/`. Make sure the category is in the Browse table.
2. [library.py](library.py) reads the label and group from that row. It converts the stem into a class, reserves the existing controls and prefixes a conflicting illustration with `art-`. Use `SPECIAL` to preserve a spelling or add migration aliases. Keep existing names stable.
3. Check the build against the published name index and review the native sprite grid. Confirm both the CSS and sprite render like the PNG. Check the still version with reduced motion enabled.

Update the [filename map](../../icons/editor/files.json) when adding a file type. Run the picker tests and rebuild the [editor packages](../../icons/editor/) together so both use the same associations.

## Draw a control

[grid.py](grid.py) draws the contour and steps between the face, upper-left edge and lower-right shadow. The masks live in [controls.py](controls.py), [social.py](social.py), [editor.py](editor.py) and [model_badges.py](model_badges.py). Add the same stem to [catalog.py](catalog.py) and the matching gallery table. Choose one primary class, check aliases and leave a one-pixel transparent margin.

Model controls use [models.json](models.json) for their stable names, CSS slugs, captions, contact sheets and choice of glyph. Reuse a family drawing for a related model. Check the corner detail at 16 px beside the other variants before adding the corresponding gallery row.

For a proof, run `python grid.py controls social editor model_badges` with Pillow installed. Review native, double-size and enlarged drawings. The [sheet renderer](sheets.py) uses your licensed Dank Mono installation. It takes a font directory, a leaf PNG and an output directory.

## Package and verify

Copy the reviewed web files and any changed control artwork into the corresponding repository folders. Update the web guide, then build the full and controls-only downloads and run the regression tests.

```sh
python3 pack.py ../../icons --pages ../../docs
python3 test_library.py
```

The public downloads contain PNG and SVG pairs and an offline picker. The full kit includes an optional motion stylesheet and download links for individual GIFs. To include every loop for offline playback, pass `--offline /path/to/Maplepreneur-UI-Motion.zip` to the pack command, choosing a location outside the checkout. Keep that large archive private. Refresh the icon checksums after reviewing the staged files.

## Live picker

GitHub Pages serves only `docs/` on the main branch. The [Obsidian picker](https://publish.obsidian.md/maplepreneur/notes/icon-picker) embeds that page and links to its full-screen version. Stage the updated `docs/index.html` with each library release. Only the selected preview requests a GIF. Check autoplay on first load and after a selection, **Stop loop** across searches and manual playback when reduced motion is enabled. The embedded view starts with the Obsidian snippet. Test copying in a frame and verify that a still-only icon clears the animation controls.

The topic selector follows every group in the gallery. A curated collection can also span multiple groups. Check deep links such as `?set=web-controls`, `?group=canadian-trees` and `?q=mp-nyc` after a rebuild. The interactive menu snippets use embedded 13-frame PNG strips. Run `python tools/icon-motion/performers/web_controls.py` with Pillow from the repository root to redraw [the strips](menu-strips.json) before packing.

Run `node tools/interface/test-picker.cjs` with Playwright Core available to Node and set `CHROMIUM` to the browser executable if needed. This checks every topic against the index, plus class searches, embedded filenames, filter recovery and both menus with a keyboard, touch and reduced motion.
