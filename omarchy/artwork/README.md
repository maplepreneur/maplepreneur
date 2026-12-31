# Maplepreneur bar artwork

The theme already ships with [ready-to-use PNGs](../theme/bar/art/). Run this
Blood package when editing sprites or checking a recovery copy. It never
installs files or talks to the desktop.

## Rebuild in a fresh directory

Use Blood 0.0.28, libpng and FFmpeg with the libwebp encoder. From the
repository root, run

```bash
cd omarchy/artwork
out="$(mktemp -d)"
blood run --offline --release -- --output "$out"
printf 'Inspect the result in %s\n' "$out"
```

The destination must be empty or new. The combined `art/` directory contains
122 transparent 16 × 16 sprites and, with a full checkout, 58 app thumbnails
at 32 × 32. App artwork comes from [the PNG masters](../../icons/PNG/).
Append `--icons DIRECTORY` to read a different set of `Maple-*.png` files.
Unavailable marks are skipped. The command reports how many were rendered.

The three source families also have their own output directories. Check
`sky/preview.webp`, the dark and light sheets in `radio/preview/` and the
native and enlarged sheets in `status/review/`.

## Edit the drawings

| Source | What to change |
| --- | --- |
| [sky.blood](sky.blood) | Weather, calendar and hardware layers |
| [radio.blood](radio.blood) | Network, audio and power levels |
| [status.blood](status.blood) | Indicators, locks, arrows and the maple leaf |
| [extras.blood](extras.blood) | Layouts, badges, alerts and derived states |
| [apps.blood](apps.blood) | App names and nearest-neighbour thumbnail sampling |
| [palette.blood](palette.blood) | RGBA colours for each family |

Each string in a stamp is a row. A dot leaves the layer below visible.
Rectangles include both end coordinates. [The grid](grid.blood) adds an
outline only to the four direct neighbours of a coloured pixel.

## Verify a full checkout

```bash
blood test --offline --release
```

The tests render into a temporary directory and check every output against
the original generator digests. They also compare all 180 bar images with
the shipped artwork. Some shipped app thumbnails use a different PNG
compression level, so those comparisons use decoded RGBA pixels. The 122
status sprites match the shipped files byte for byte.
