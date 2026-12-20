#!/bin/bash
# Rebuild from the two original PNGs in Lakeside. Always write to a new directory.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
art="$(cd "$here/../.." && pwd)"
dest="${1:-$here/../Rebuilt}"
mkdir -- "$dest"
cd "$dest"
work="$(mktemp -d)"
trap 'rm -f "$work/renderer" && rmdir "$work"' EXIT
g++ -std=c++20 -Ofast -march=native -fopenmp "$here/animation.cpp" -lpng -o "$work/renderer"
for mode in Desktop Portrait; do
  if [ "$mode" = Desktop ]; then size=3840x2160; else size=2160x3840; fi
  "$work/renderer" "$art/Lakeside-$mode-$size.png" video | ffmpeg -nostdin -n -v warning -f rawvideo -pix_fmt rgb24 -s "$size" -r 24 -i pipe:0 -an \
    -vf "scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,format=yuv420p" \
    -colorspace bt709 -color_trc bt709 -color_primaries bt709 -color_range tv \
    -c:v libx264 -profile:v high -preset medium -crf 14 -threads 12 -g 480 -sc_threshold 0 \
    -x264-params "aq-mode=3:deblock=-1,-1" -metadata title="Maplepreneur | Lakeside at Dusk" \
    -movflags +faststart "Lakeside-Loop-$size.mp4"
done

ffmpeg -n -nostdin -v warning -i Lakeside-Loop-3840x2160.mp4 \
  -filter_complex "fps=10,scale=768:432:flags=lanczos,split[pal][base];[pal]palettegen=stats_mode=full[p];[base][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle" -loop 0 Lakeside-Preview.gif
