# Lakeside at dusk

![A canoe rests at the dock below a lit cabin](maplepreneur-dusk.webp)

Smoke rises from the chimney and the canoe rocks with the water. The shore stays still. Each movie is a silent 20-second loop at 24 fps. Join copies with straight cuts, or enable **Loop** on a media source in OBS.

| Crop | Still | Motion |
| --- | --- | --- |
| Desktop · 16∶9 | [3840 × 2160](Lakeside-Desktop-3840x2160.png) | [4K MP4](animation/Lakeside-Loop-3840x2160.mp4) |
| Portrait · 9∶16 | [2160 × 3840](Lakeside-Portrait-2160x3840.png) | [4K MP4](animation/Lakeside-Loop-2160x3840.mp4) |
| Website · 3∶1 | [3840 × 1280](Lakeside-Wide-3840x1280.png) · [WebP poster](maplepreneur-dusk.webp) | [1920 × 640 AVIF](animation/maplepreneur-lakeside.avif) |
| Profile · 3∶1 | [1500 × 500](Lakeside-X-Header-1500x500.png) | [Desktop motion preview](animation/Lakeside-Preview.gif) |

[Original artwork](Lakeside-Original-2172x724.png) · [Upscayl master](Lakeside-Upscayl-Master-8688x2896.png) · [Omarchy installation](../../omarchy/)

## Rebuild the loops

The [renderer](animation/source/animation.cpp) works from the PNGs in this directory. Run from here with Bash, a C++20 compiler, OpenMP, libpng and FFmpeg with libx264. The panorama also needs avifenc. Supply new destinations to keep the shipped files intact.

```sh
./animation/source/export.sh "$HOME/Maple-Lake-4K"
./animation/source/export-web.sh "$HOME/Maple-Lake-Web.avif"
```
