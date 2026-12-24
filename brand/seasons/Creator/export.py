"""Export compact thumbnails and optionally composite the transparent layers over the seasonal loops."""

import subprocess as sp
from argparse import ArgumentParser
from pathlib import Path

from PIL import Image

from render import COLOURS, SIZE


def preview(home, artwork, target):
    """Show all five colourways together with a close-up of each lower third."""
    spacing = 14
    width, height = 480, 270
    board = Image.new("RGB", (width * 3 + 4 * spacing, height * 5 + spacing * 6), "#17121F")
    for row, season in enumerate(COLOURS):
        prefix = "Maple-" + season + "-"

        def read(stem, name=prefix, folder=home / season):
            return Image.open(folder / (name + stem + ".png")).convert("RGBA")

        lake = Image.open(artwork / season / (prefix + "Desktop.png")).convert("RGBA")
        crop = lake.crop((1950, 925, 3740, 1931)).resize((1000, 562), Image.Resampling.LANCZOS)
        layer = read("Name").crop((98, 792, 827, 1001))
        crop.alpha_composite(layer, (97, 286))
        for col, im in enumerate([read("Title"), read("End-Screen"), crop]):
            board.paste(
                im.resize((width, height), Image.Resampling.LANCZOS),
                (spacing + col * (width + spacing), spacing + row * (height + spacing)),
            )
    board.save(target / "Preview.png")


def export(season, source, target, loops):
    folder = source / season
    dest = target / "Thumbnails"
    dest.mkdir(parents=True, exist_ok=True)
    prefix = "Maple-" + season + "-"
    thumb = dest / (prefix + "Thumbnail.png")
    with Image.open(folder / (prefix + "Title.png")) as title:
        assert title.size == SIZE
        title.resize((1280, 720), Image.Resampling.LANCZOS).save(thumb, compress_level=8)
    if thumb.stat().st_size > 2_000_000:
        raise ValueError("Thumbnail exceeds the 2 MB target")
    print(thumb, flush=True)
    if loops is None:
        return
    dest = target / "Scenes"
    dest.mkdir(parents=True, exist_ok=True)
    video = loops / season / (prefix + "Loop.mp4")
    layers = ["Starting-Soon", "End-Screen", "Title"]
    cmd = ["ffmpeg", "-v", "error", "-y", "-filter_complex_threads", "3", "-threads", "3", "-i", str(video)]
    for name in layers:
        cmd += ["-i", str(folder / (prefix + name + "-Layer.png"))]
    # The still image repeats while the scene plays. Audio is deliberately omitted.
    graph = ["[0:v]scale=1920:1080:flags=lanczos,setsar=1,split=3[base1][base2][base3]"]
    for i in range(1, len(layers) + 1):
        graph.append(f"[{i}:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[art{i}]")
        graph.append(f"[base{i}][art{i}]overlay=0:0:format=yuv420[out{i}]")
    cmd += ["-filter_complex", ";".join(graph)]
    for i, name in enumerate(layers, 1):
        cmd += [
            "-map",
            f"[out{i}]",
            "-an",
            "-c:v",
            "libx264",
            "-threads",
            "3",
            "-preset",
            "veryfast",
            "-pix_fmt",
            "yuv420p",
            "-colorspace",
            "bt709",
            "-color_primaries",
            "bt709",
            "-color_trc",
            "bt709",
            "-color_range",
            "tv",
            "-crf",
            "17",
            "-maxrate",
            "5600k",
            "-bufsize",
            "5600k",
            "-movflags",
            "+faststart",
            str(dest / (prefix + name + ".mp4")),
        ]
    sp.run(cmd, check=True)
    for name in layers:
        clip = dest / (prefix + name + ".mp4")
        if not 0 < clip.stat().st_size < 12_000_000:
            raise ValueError(f"Check video size for {clip}")
        print(clip, flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path, help="Folder containing the five video kit subfolders")
    parser.add_argument("dest", type=Path)
    parser.add_argument(
        "--loops", type=Path, help="Folder containing each season’s Loop.mp4 under its season name"
    )
    parser.add_argument("--season", action="append", choices=COLOURS)
    args = parser.parse_args()
    for season in args.season or COLOURS:
        export(season, args.video, args.dest, args.loops)
    if args.loops and not args.season:
        preview(args.video, args.loops, args.dest)
