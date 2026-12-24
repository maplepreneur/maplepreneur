#!/usr/bin/env bash
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -f "$tmp/weather"; rmdir "$tmp"' EXIT
g++ -O3 -std=c++20 weather.cpp -lpng -o "$tmp/weather"
options=(-an -c:v libx264 -pix_fmt yuv420p -crf 16 -preset veryfast -threads 8 -g 288 -sc_threshold 0 -colorspace bt709 -color_trc bt709 -color_primaries bt709 -color_range tv -movflags +faststart)
for k in "$@"; do
 p="kit/$k/Maple-$k"
 echo "$(date) $k"
 "$tmp/weather" "$k" "$p-Desktop.png" | ffmpeg -loglevel error -nostdin -n -f rawvideo -pix_fmt rgb24 -video_size 3840x2160 -framerate 24 -i pipe:0 -filter_complex_threads 4 -filter_complex '[0:v]split=2[x][y];[x]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[desk];[y]crop=1215:2160:2130:0,scale=2160:3840:flags=bicubic:out_color_matrix=bt709:out_range=tv,format=yuv420p[port]' -map '[desk]' "${options[@]}" "$p-Loop.mp4" -map '[port]' "${options[@]}" "$p-Portrait-Loop.mp4"
 echo "Finished $k at $(date)"
done
