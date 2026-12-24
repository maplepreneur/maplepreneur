"""Check seasonal PNG geometry and decode real alpha from the ten VP9 lower thirds."""

import json
import subprocess as sp
from argparse import ArgumentParser
from pathlib import Path

from PIL import Image, ImageChops

from render import COLOURS, SIZE

OPAQUE = ["Title", "Title-Blank", "End-Screen", "Starting-Soon"]
LAYERS = ["Title-Layer", "End-Screen-Layer", "Starting-Soon-Layer"]
CAMERAS = {"Screen-Share": (1400, 700, 448, 252), "Just-Chatting": (72, 288, 1280, 720)}
CARDS = ["Name", "Name-Blank"]


def alpha_frames(movie):
    """Force libvpx because some default VP9 decoders discard the alpha plane."""
    probe = sp.check_output(["ffprobe", "-v", "error", "-of", "json", "-show_format", "-show_streams", movie])
    data = json.loads(probe)
    assert len(data["streams"]) == 1
    track = data["streams"][0]
    assert track["codec_name"] == "vp9" and track["tags"]["alpha_mode"] == "1"
    assert (track["width"], track["height"]) == SIZE
    assert track["r_frame_rate"] == "30/1" and float(data["format"]["duration"]) == 6
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-c:v",
        "libvpx-vp9",
        "-threads",
        "2",
        "-i",
        movie,
        "-vf",
        "select='eq(n,0)+eq(n,75)+eq(n,179)',alphaextract",
        "-fps_mode",
        "passthrough",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "gray",
        "-",
    ]
    buf = sp.check_output(cmd)
    n = SIZE[0] * SIZE[1]
    assert len(buf) == n * 3
    return tuple(Image.frombytes("L", SIZE, buf[i : i + n]) for i in (0, n, 2 * n))


def verify_extras(folder, season):
    prefix = "Maple-" + season + "-"
    if (folder / "Thumbnails").is_dir():
        thumb = folder / "Thumbnails" / (prefix + "Thumbnail.png")
        assert 0 < thumb.stat().st_size < 2_000_000
        with Image.open(thumb) as image:
            assert image.size == (1280, 720)
            image.verify()
    if not (folder / "Scenes").is_dir():
        return
    for layer in LAYERS:
        movie = folder / "Scenes" / (prefix + layer.removesuffix("-Layer") + ".mp4")
        assert 0 < movie.stat().st_size < 12_000_000
        probe = json.loads(sp.check_output(["ffprobe", "-v", "error", "-of", "json", "-show_streams", movie]))
        assert len(probe["streams"]) == 1
        track = probe["streams"][0]
        assert track["codec_name"] == "h264" and (track["width"], track["height"]) == SIZE
        assert track["r_frame_rate"] == "24/1" and int(track["nb_frames"]) == 288
        assert track["color_space"] == "bt709"
        frames = sp.check_output(
            [
                "ffmpeg",
                "-v",
                "error",
                "-xerror",
                "-threads",
                "2",
                "-i",
                movie,
                "-vf",
                "select='eq(n,0)+eq(n,111)+eq(n,287)',scale=480:270",
                "-fps_mode",
                "passthrough",
                "-pix_fmt",
                "rgb24",
                "-f",
                "rawvideo",
                "-",
            ]
        )
        length = 480 * 270 * 3
        assert len(frames) == 3 * length and frames[:length] != frames[length : 2 * length]
    print(f"{season}: three silent 12-second MP4s decoded.", flush=True)


def verify(folder, season):
    name = "Maple-" + season + "-"

    def path(stem, ext="png"):
        return folder / season / (name + stem + "." + ext)

    for key in OPAQUE + LAYERS + list(CAMERAS) + CARDS:
        item = path(key)
        assert 0 < item.stat().st_size < 12_000_000, item
        with Image.open(item) as art:
            assert art.size == SIZE and art.format == "PNG"
            art.load()
            if key in OPAQUE:
                assert art.convert("RGBA").getchannel("A").getextrema() == (255, 255)
                continue
            alpha = art.getchannel("A")
            assert alpha.getextrema() == (0, 255)
            if key in CAMERAS:
                x, y, w, h = CAMERAS[key]
                assert not alpha.crop((x, y, x + w, y + h)).getbbox()
                assert (
                    min(
                        alpha.getpixel(p)
                        for p in ((x - 1, y), (x, y - 1), (x + w, y + h - 1), (x + w - 1, y + h))
                    )
                    == 255
                )
            if key in CARDS:
                movie = path(key, "webm")
                assert 0 < movie.stat().st_size < 12_000_000
                first, held, last = alpha_frames(movie)
                assert not first.getbbox() and not last.getbbox()
                assert held.getpixel((255, 876)) == 255
                assert ImageChops.difference(held, alpha).getextrema()[1] <= 8
                assert held.crop((0, 0, 1920, 790)).getbbox() is None
    print(
        f"{season}: 11 PNGs, both camera openings and two six-second transparent WebMs verified.", flush=True
    )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--season", action="append", choices=COLOURS)
    options = parser.parse_args()
    for name in options.season or COLOURS:
        verify(options.folder, name)
        verify_extras(options.folder, name)
