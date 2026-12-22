# Build the interface controls

Run from this directory using Python 3.11 or later and Pillow. Choose a fresh output directory. For example, with uv installed, use the following command.

```sh
uv run --with pillow python build.py ./output --full
```

The build writes public PNG and SVG pairs, a standalone CSS file, an SVG sprite, an offline picker and a JSON name index. The optional `--full` flag adds 16 px originals and larger PNG exports. The build refuses to replace a nonempty output directory.

[grid.py](grid.py) draws the contour and steps between the face, upper-left edge and lower-right shadow. The masks live in [controls.py](controls.py), [social.py](social.py) and [editor.py](editor.py). Add the same stem to [catalog.py](catalog.py), choose one primary class and check aliases for conflicts. Keep an empty margin of one pixel around each finished drawing.

For a proof, run `python grid.py controls social editor` with Pillow installed. Review the native, double-size and enlarged drawings. The [sheet renderer](sheets.py) uses your own licensed Dank Mono installation. It takes a font directory, a leaf PNG and an output directory.

Copy the reviewed output into the matching repository folders. Run `python pack.py ../../icons` after updating the web guide and artwork. This creates the portable archive from an explicit list of public files. Refresh the icon checksums last.

[Web kit](../../icons/web/) · [Interface gallery](../../icons/gallery/interface-controls.md)
