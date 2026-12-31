# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.5.5", "Pillow==13.0.0"]
# ///
"""Export existing Maplepreneur icon loops with transparency."""

import argparse
import re
import shutil
import subprocess as sp
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import performers
from PIL import Image

from effects import frame, offset, seconds
from social_monogram import draw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ICONS = ROOT / "icons"
FORMATS = {
    "site": ("Website", "gif"),
    "social": ("Social", "gif"),
    "webm": ("WebM", "webm"),
    "mov": ("ProRes", "mov"),
}


def published_loops():
    """Use the checked-in motion inventory, never the larger stills directory."""
    inventory = (ICONS / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    return {
        match[1]
        for line in inventory
        if (match := re.fullmatch(r"[0-9a-f]{64}  Motion/Maple-([A-Za-z0-9]+)-Motion\.gif", line))
        and match[1].lower() != "grinch"
    }


def load(name):
    if name == "PokeBall":
        return draw()
    if name == "Eggy":
        with Image.open(HERE / "VarsityR.png") as source:
            return np.array(source.convert("RGBA"))
    with Image.open(ICONS / "PNG" / f"Maple-{name}.png") as source:
        png = source.convert("RGBA")
    # The stills repeat each cell exactly eight times in both dimensions.
    small = png.resize((32, 32), Image.Resampling.NEAREST)
    if png.size != (256, 256) or small.resize(png.size, Image.Resampling.NEAREST) != png:
        raise ValueError(f"{name} does not match the original 32 px grid")
    art = np.array(small)
    if set(np.unique(art[:, :, 3])) != {0, 255}:
        raise ValueError(f"{name} needs a transparent background and opaque pixels")
    art[art[:, :, 3] == 0] = 0
    return art


def indices(frames):
    dat = np.stack(frames).copy().view("<u4").reshape(-1, 32, 32)
    colors, pix = np.unique(dat, return_inverse=True)
    if colors[0] != 0 or len(colors) > 256:
        raise ValueError("GIF frames must share 256 or fewer colours including transparency")
    return colors.view(np.uint8).reshape(-1, 4)[:, :3].tobytes(), pix.astype("uint8").reshape(
        -1, 32, 32
    )


def gif(n, frames, s, path):
    pal, idx = indices(frames)
    poses = []
    times = []
    last = None
    for i, data in enumerate(idx):
        off = offset(n, i / 25, s)
        key = (off, data.tobytes())
        if key == last:
            times[-1] += 40
            continue
        last = key
        src = Image.frombytes("P", (32, 32), key[1])
        src.putpalette(pal)
        src = src.resize((s, s), Image.Resampling.NEAREST)
        f = Image.new("P", (s, s))
        f.putpalette(pal)
        f.paste(src, (0, -off))
        poses.append(f)
        times.append(40)
    poses[0].save(
        path,
        format="GIF",
        save_all=True,
        append_images=poses[1:],
        loop=0,
        disposal=2,
        transparency=0,
        background=0,
        optimize=False,
        duration=times,
    )


def video(n, frames, paths):
    extra = 32 if n == "Mug" else 0
    vf = f"scale=1024:1024:flags=neighbor,format=rgba,pad=1024:1152:0:64:color=black@0,crop=1024:1024:0:64+round(29.696*sin(PI*t))-{extra}"
    # The cloud and database already lift inside their own 32-pixel frames.
    if n in performers.NAMES or n in ("VampiricCloud", "Hemocortex", "OriginalHemocortexSkim", "OriginalHemocortexTidepool", "VampiricSite", "VampiricCloudSite"):
        vf = "scale=1024:1024:flags=neighbor,format=rgba"
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-nostdin",
        "-n",
        "-filter_threads",
        "1",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgba",
        "-s",
        "32x32",
        "-framerate",
        "30",
        "-i",
        "pipe:0",
    ]
    for ext, p in paths.items():
        cmd += ["-an", "-vf", vf, "-threads", "2"]
        if ext == "webm":
            cmd += [
                "-c:v",
                "libvpx-vp9",
                "-pix_fmt",
                "yuva420p",
                "-lossless",
                "1",
                "-deadline",
                "realtime",
                "-cpu-used",
                "6",
                "-g",
                "120",
                "-auto-alt-ref",
                "0",
                "-metadata:s:v:0",
                "alpha_mode=1",
            ]
        else:
            cmd += [
                "-c:v",
                "prores_ks",
                "-profile:v",
                "4",
                "-vendor",
                "apl0",
                "-pix_fmt",
                "yuva444p10le",
                "-alpha_bits",
                "16",
                "-qscale:v",
                "9",
                "-movflags",
                "+faststart",
            ]
        cmd += [str(p)]
    sp.run(cmd, input=b"".join(f.tobytes() for f in frames), check=True)


def render(job):
    name, formats, out = job
    art = load(name)
    paths = {
        key: out / folder / f"Maple-{name}-Loop.{ext}"
        for key, (folder, ext) in FORMATS.items()
        if key in formats
    }
    if "site" in paths or "social" in paths:
        poses = [frame(name, art, i / 25) for i in range(25 * seconds)]
        for key, size in [("site", 256), ("social", 1024)]:
            if key in paths:
                gif(name, poses, size, paths[key])
    videos = {k: p for k, p in paths.items() if k in ("webm", "mov")}
    if videos:
        video(name, [frame(name, art, i / 30) for i in range(30 * seconds)], videos)
    return name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help="Published icon names such as Leaf Ruby Evie")
    parser.add_argument("--all", action="store_true", help="Export all published loops")
    parser.add_argument("--list", action="store_true", help="Print the available names and exit")
    parser.add_argument(
        "--formats",
        default="site,social,webm,mov",
        help="Comma-separated list of site,social,webm,mov",
    )
    parser.add_argument(
        "--jobs", type=int, default=1, help="Number of icons to process in parallel"
    )
    parser.add_argument("--output", type=Path, help="New output directory outside the repository")
    args = parser.parse_args()
    available = published_loops()
    if not available:
        parser.error("No published animations found in icons/SHA256SUMS")
    if args.list:
        print(*sorted(available), sep="\n")
        return
    if bool(args.names) == args.all:
        parser.error("Choose one or more names or pass --all")
    if not args.output:
        parser.error("Choose a new export directory with --output")
    names = sorted(available) if args.all else list(dict.fromkeys(args.names))
    unsupported = set(names) - available
    if unsupported:
        parser.error("No published loop for " + ", ".join(sorted(unsupported)) + ". See --list.")
    if args.jobs < 1:
        parser.error("--jobs must be a positive integer")
    formats = set(args.formats.split(","))
    if not formats <= FORMATS.keys():
        parser.error("Use a comma-separated selection from site,social,webm,mov")
    if formats & {"webm", "mov"} and not shutil.which("ffmpeg"):
        parser.error("Install FFmpeg for video or select --formats site,social")
    out = args.output.expanduser().resolve()
    if out.is_relative_to(ROOT):
        parser.error("Choose an output directory outside this repository")
    try:
        out.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        parser.error(f"{out} already exists. Choose a new directory.")
    for key in formats:
        (out / FORMATS[key][0]).mkdir()
    jobs = [(name, formats, out) for name in names]
    with ProcessPoolExecutor(max_workers=min(args.jobs, len(names))) as pool:
        for i, name in enumerate(pool.map(render, jobs), 1):
            print(f"[{i}/{len(names)}] {name}", flush=True)


if __name__ == "__main__":
    main()
