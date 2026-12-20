#!/bin/bash
# Render the wider, 3:1 web header. No changes are made to the published site.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
art="$(cd "$here/../.." && pwd)"
dest="${1:-$here/../maplepreneur-lakeside-rebuilt.avif}"
work="$(mktemp -d)"
trap 'rm -f "$work/renderer" "$work/wide-in.png" && rmdir "$work"' EXIT
g++ -std=c++20 -Ofast -march=native -fopenmp "$here/animation.cpp" -lpng -o "$work/renderer"
ffmpeg -v error -i "$art/Lakeside-Upscayl-Master-8688x2896.png" \
  -vf 'scale=6496:2166:flags=lanczos,crop=6496:2160:0:2,format=rgb24' -frames:v 1 "$work/wide-in.png"
"$work/renderer" "$work/wide-in.png" video | \
  ffmpeg -loglevel error -f rawvideo -pix_fmt rgb24 -s 6496x2160 -r 12 -i pipe:0 \
    -vf 'scale=1920:640:out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd,setsar=1,format=yuv420p' \
    -f yuv4mpegpipe - | \
  avifenc --no-overwrite --stdin --timescale 12 --repetition-count infinite --cicp 1/13/1 -s 6 -q 54 -j 8 "$dest"
