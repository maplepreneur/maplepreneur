# Maplepreneur cursors for Omarchy

![Dusk, Voxel North and Noir pointers, hands, text cursors and busy indicators on dark and light backgrounds](preview.png)

| Pack | Shape | Select after installation |
| --- | --- | --- |
| [Maplepreneur Noir](noir.png) | Dusk’s silhouette with a silver rim, graphite highlights and a folded black edge. | `maple-cursor noir` |
| [Voxel North](voxel.png) | The notched Voxel North compass point, tilted up and left. | `maple-cursor voxel` |
| [Maplepreneur Dusk](dusk.png) | The original coral pointer with a cream tip and a plum edge. | `maple-cursor dusk` |

The black pointers keep the coloured action badges and six-colour busy ring. Each pack has 36 shapes, 190 cursor names and nine sizes from 24 to 96 px. At 2× scale the 24 px setting uses the 48 px drawing. The click point stays at the tip when changing packs.

## Install or recover

From the repository root, run this in your Omarchy desktop session as your normal user.

```bash
omarchy/cursors/install noir
```

This installs all three packs and selects **Maplepreneur Noir** for the [Maplepreneur desktop theme](../). You can also pass `voxel` or `dusk`. With no argument a fresh install uses Dusk, and a repeat install keeps your selection.

Run `maple-cursor status` to see the saved pack and GTK selection. Use the commands in the table to switch instantly. Changing to a different Omarchy theme brings back the previous cursor. Returning to Maplepreneur reapplies the saved pack. Run `maple-cursor restore` to keep the previous cursor even on Maplepreneur. Selecting a pack enables it again. Some open applications cache their cursor until you reopen them.

The checkout wrappers use Bash and Blood 0.0.28 with zlib and Cairo. The installed command is a native executable. It uses the standard Omarchy session tools and runs without a compiler. It expands the [native Hyprcursor and Xcursor files](packs/) into the user icon directory, adds legacy aliases and installs a user command, a theme hook and a UWSM login file. It keeps the current cursor size. It recognises and backs up the original Dusk hook and login file and the previous shell command under `~/.local/state/omarchy/backups/`. Run `omarchy/cursors/install --check` before an upgrade to check the installation without writing desktop files. Conflicting edits stop installation. The selected pack and prior desktop settings live in the user's local state directory.

## Artwork and checks

[Noir SVG](artwork/Maplepreneur-Noir-Pointer.svg) · [Voxel North SVG](artwork/Voxel-North-Pointer.svg) · [Dusk SVG](artwork/Maple-Dusk-Pointer.svg)

Edit the [pixel stencils](art.txt), [pointer shapes and animated rings](sprites.blood), [colours](palette.blood) and [cursor names and click points](shapes.txt) to change the designs. The slender Dusk and Noir silhouettes take their cue from [Vimix](https://github.com/vinceliuice/Vimix-cursors). The Voxel North pointer follows the arrow in the [studio emblem](../../icons/SVG/Maple-VoxelNorth.svg).

Run `omarchy/cursors/test.sh` for an isolated installation test. Add `--native` to compare rendered pixels, frame timing and click points through libhyprcursor and libXcursor. The full test needs GCC, pkg-config, unzip and the development files for Cairo, libhyprcursor and libXcursor.

To rebuild the three packs, standalone SVGs, seven PNG sizes per pointer and all four previews, use a fresh output folder. Only the combined preview needs Dank Mono to reproduce its original label typography.

```bash
omarchy/cursors/maple-cursor build /tmp/maple-cursors
omarchy/cursors/maple-cursor preview /tmp/maple-previews
```

The second command generates previews alone. The [Blood compiler for the packs](pack.blood) expands alternative names as symlinks. The repository stores each shape once per pack. Installation uses the published archives, preserving their original timestamps. Rebuilt archives have deterministic timestamps. The native test compares all extracted files, including the metadata and every frame.

© 2026 Maplepreneur™. Please [ask before reusing the artwork](https://x.com/Maplepreneur).
