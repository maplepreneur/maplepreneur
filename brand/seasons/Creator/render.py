"""Rebuild the seasonal Maplepreneur video graphics with local, licensed Dank Mono."""

import os
import subprocess as sp
from argparse import ArgumentParser
from functools import lru_cache
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

SIZE = (1920, 1080)
INK, PLUM, PANEL, TEXT, CREAM = "#17121F", "#221F27", "#2D2A2E", "#FCFCFA", "#FFF7D9"
COLOURS = {
    "Christmas": "#FF6188",
    "Winter": "#78DCE8",
    "Spring": "#AB9DF2",
    "Summer": "#A9DC76",
    "Autumn": "#FC9867",
}
SWATCHES = ["#FF6188", "#FC9867", "#FFD866", "#A9DC76", "#78DCE8", "#AB9DF2"]
BOLD, PLAIN, ITALIC = "Bold", "Regular", "Italic"
NEAREST = Image.Resampling.NEAREST
FPS = 30


def new(size=SIZE):
    return Image.new("RGBA", size)


def rgba(colour, opacity=255):
    return (*bytes.fromhex(colour[1:]), opacity)


def clamp(n):
    return max(0, min(1, n))


def smooth(n):
    n = clamp(n)
    return n * n * (3 - 2 * n)


def box(draw, x, y, width, height, colour, radius=0):
    """Square sides, at most two steps at each corner."""
    right, bottom = x + width - 1, y + height - 1
    if not radius:
        draw.rectangle((x, y, right, bottom), colour)
        return
    draw.rectangle((x + radius, y, right - radius, bottom), colour)
    draw.rectangle((x, y + radius, right, bottom - radius), colour)
    r = radius // 2
    draw.rectangle((x + r, y + r, right - r, bottom - r), colour)


def fade(size, start, end, opacity=245, colour=INK):
    """A quiet strip of plum on the type side. No changes to the artwork."""
    layer = Image.new("RGBA", size, colour)
    row = Image.new("L", (size[0], 1))
    row.putdata([round(opacity * (1 - smooth((x - start) / (end - start)))) for x in range(size[0])])
    layer.putalpha(row.resize(size, NEAREST))
    return layer


@lru_cache(maxsize=64)
def font(size, style):
    return ImageFont.truetype(str(fonts / ("DankMono-" + style + ".ttf")), size * 2)


@lru_cache(maxsize=100)
def label(text, px, style, colour):
    f = font(px, style)
    x0, y0, x1, y1 = f.getbbox(text, anchor="ls")
    # Keep the same baseline even when the text has descenders.
    x0, y0 = x0 // 2 - 3, y0 // 2 - 3
    x1, y1 = (x1 + 1) // 2 + 3, (y1 + 1) // 2 + 3
    layer = new(((x1 - x0) * 2, (y1 - y0) * 2))
    ImageDraw.Draw(layer).text((-x0 * 2, -y0 * 2), text, font=f, fill=colour, anchor="ls")
    return layer.resize((x1 - x0, y1 - y0), Image.Resampling.LANCZOS), (x0, y0), round(f.getlength(text) / 2)


def lettering(im, x, y, text, px, style=BOLD, colour=TEXT, limit=None):
    while limit and px > 16 and font(px, style).getlength(text) / 2 > limit:
        px -= 1
    layer, (dx, dy), advance = label(text, px, style, colour)
    if limit and advance > limit:
        raise ValueError(f"Text too long for this layout: {text!r}")
    im.alpha_composite(layer, (x + dx, y + dy))
    return x + advance


def spark(d, x, y, r, colour):
    if r < 2:
        return
    s = max(1, r // 5)
    box(d, x - r, y - s, 2 * r, 2 * s, colour)
    box(d, x - s, y - r, 2 * s, 2 * r, colour)
    if r >= 8:
        box(d, x - 2 * s, y - 2 * s, 4 * s, 4 * s, colour)


def palette(img, x, y, size, accent):
    """Mark this season by extending its colour in the six-swatch signature."""
    d = ImageDraw.Draw(img)
    for c in SWATCHES:
        width = size * (3 if c == accent else 1)
        box(d, x, y, width, size, c)
        x += width + size


def lockup(img, leaf, x=112, y=90, side=80, size=45):
    img.alpha_composite(leaf.resize((side, side), NEAREST), (x, y))
    lettering(img, x + side + 15, y + side // 2 + round(size * 0.26), "Maplepreneur", size)


def corners(d, x, y, w, h, c, length=42, t=8):
    for a, b in ((x, y), (x + w - t, y + h - t)):
        box(d, a if a == x else a + t - length, b, length, t, c)
        box(d, a, b if b == y else b + t - length, t, length, c)


def key(img, x, y, text, c, scale=34):
    # A compact pixel arrow beside a label.
    d = ImageDraw.Draw(img)
    unit = round(scale / 7)
    for i, width in enumerate([3, 2, 2, 2, 2, 2, 3]):
        box(d, x + abs(i - 3) * unit, y + (i - 3) * unit, width * unit, unit, c)
    box(d, x + unit, y, 7 * unit, unit, c)
    lettering(img, x + 11 * unit, y + round(scale * 0.31), text, scale, BOLD, TEXT)


class Season:
    def __init__(self, name, items, dest):
        self.name = name
        self.c = COLOURS[name]
        self.dest = dest / name
        self.dest.mkdir(parents=True, exist_ok=True)
        self.prefix = "Maple-" + name + "-"
        self.input = items / name
        self.back = Image.open(self.input / (self.prefix + "Desktop.png")).convert("RGBA")
        self.leaf = Image.open(self.input / (self.prefix + "Leaf.png")).convert("RGBA")
        if abs(self.back.width / self.back.height - 16 / 9) > 0.002 or self.leaf.width != self.leaf.height:
            raise ValueError("Expected a 16:9 landscape and square logo")
        self.screen = ImageOps.fit(self.back, SIZE, method=Image.Resampling.LANCZOS)
        self.strip = ImageOps.fit(self.back, (640, 360), method=Image.Resampling.LANCZOS)
        self.panel = self.card_background()

    def save(self, im, stem):
        if im.size != SIZE:
            raise ValueError(im.size)
        target = self.dest / (self.prefix + stem + ".png")
        if im.getchannel("A").getextrema() == (255, 255):
            im = im.convert("RGB")
        im.save(target, compress_level=6)
        if target.stat().st_size > 12_000_000:
            raise ValueError(f"Oversize {target}")

    def title(self, headline, subhead, stem, blank=False):
        layer = fade(SIZE, 625, 1250, 225)
        lockup(layer, self.leaf)
        palette(layer, 121, 942, 16, self.c)
        if not blank:
            x = 115
            lettering(layer, x, 511, headline, 162, BOLD, TEXT, 805)
            end = lettering(layer, x, 664, subhead, 139, ITALIC, self.c, 755)
            box(ImageDraw.Draw(layer), end + 24, 650, 63, 14, CREAM)
        self.save(Image.alpha_composite(self.screen, layer), stem)
        if not blank:
            self.save(layer, stem + "-Layer")

    def end(self):
        layer = fade(SIZE, 650, 1210, 227)
        lockup(layer, self.leaf)
        lettering(layer, 114, 374, "Thanks for", 121, BOLD)
        end = lettering(layer, 114, 503, "watching", 141, ITALIC, self.c)
        d = ImageDraw.Draw(layer)
        box(d, end + 22, 490, 57, 13, CREAM)
        # Keep the Creator Kit targets exact. The frame sits outside both.
        x, y, w, h = 1104, 126, 640, 360
        box(d, x - 14, y - 14, w + 28, h + 28, rgba(INK, 196), 6)
        box(d, x - 11, y - 11, w + 22, h + 22, rgba(CREAM, 230), 4)
        box(d, x - 8, y - 8, w + 16, h + 16, rgba(INK, 182), 2)
        corners(d, x - 15, y - 15, w + 30, h + 30, self.c, 52, 10)
        d.ellipse((116, 617, 447, 948), fill=rgba(INK, 215))
        d.ellipse((119, 620, 444, 945), fill=rgba(CREAM, 230))
        d.ellipse((122, 623, 441, 942), fill=rgba(INK, 210))
        key(layer, 489, 731, "Subscribe", self.c)
        lettering(layer, 487, 816, "@Maplepreneur", 40, BOLD)
        palette(layer, 491, 855, 13, self.c)
        self.save(layer, "End-Screen-Layer")
        self.save(Image.alpha_composite(self.screen, layer), "End-Screen")

    def obs(self):
        img = Image.new("RGBA", SIZE, PLUM)
        # Horizontal crop of the lit cabin above the camera.
        crop = self.back.resize((1512, 851), Image.Resampling.LANCZOS).crop((0, 332, 1512, 625))
        img.alpha_composite(crop, (408, 0))
        img.alpha_composite(fade((1920, 293), 520, 1500, 255, PLUM))
        lockup(img, self.leaf, 68, 40, 64, 36)
        end = lettering(img, 70, 215, "Just chatting", 94, BOLD)
        d = ImageDraw.Draw(img)
        box(d, end + 15, 205, 45, 10, self.c)
        box(d, 0, 274, 1920, 806, PLUM)
        # Camera opening. Its lower edge lines up with the chat panel.
        x, y, w, h = 72, 288, 1280, 720
        box(d, x - 10, y - 10, w + 20, h + 20, INK, 8)
        box(d, x - 7, y - 7, w + 14, h + 14, "#756A7D", 4)
        corners(d, x - 9, y - 9, w + 18, h + 18, self.c, 56, 8)
        box(d, x - 4, y - 4, w + 8, h + 8, INK)
        box(d, x, y, w, h, (0, 0, 0, 0))
        box(d, 1392, 279, 468, 738, "#564F5B", 10)
        box(d, 1395, 282, 462, 732, "#19161D", 8)
        box(d, 1395, 282, 462, 78, PANEL, 8)
        box(d, 1395, 318, 462, 42, PANEL)
        # Speech bubble drawn on a four-pixel grid.
        box(d, 1421, 307, 40, 28, self.c, 4)
        box(d, 1429, 331, 8, 12, self.c)
        box(d, 1437, 331, 4, 8, self.c)
        for i in range(3):
            box(d, 1429 + 10 * i, 319, 4, 4, INK)
        lettering(img, 1479, 330, "Chat", 34)
        palette(img, 1717, 317, 9, self.c)
        self.save(img, "Just-Chatting")
        img = new()
        d = ImageDraw.Draw(img)
        x, y, w, h = 1400, 700, 448, 252
        box(d, x - 12, y - 12, w + 24, h + 80, INK, 10)
        box(d, x - 8, y - 8, w + 16, h + 16, "#776782", 4)
        corners(d, x - 10, y - 10, w + 20, h + 20, self.c, 42, 7)
        box(d, x - 4, y - 4, w + 8, h + 8, PLUM)
        box(d, x, y, w, h, (0, 0, 0, 0))
        badge = self.strip.crop((176, 154, 640, 210))
        badge.alpha_composite(fade((464, 56), 200, 440, 255, INK))
        img.alpha_composite(badge, (1392, 960))
        lockup(img, self.leaf, 1402, 965, 46, 24)
        self.save(img, "Screen-Share")

    def card_background(self):
        p = new((700, 188))
        d = ImageDraw.Draw(p)
        box(d, 4, 13, 688, 166, rgba(INK, 144), 16)
        box(d, 0, 0, 688, 166, INK, 16)
        box(d, 4, 4, 680, 158, "#76687E", 12)
        box(d, 7, 7, 674, 152, PLUM, 10)
        # Subtle scenic ribbon at the far right of the label.
        view = self.strip.crop((374, 117, 640, 269))
        view.alpha_composite(fade(view.size, 142, 320, 255, PLUM))
        mask = new(view.size)
        box(ImageDraw.Draw(mask), 0, 0, 266, 152, "white", 10)
        view.putalpha(mask.getchannel("A"))
        p.alpha_composite(view, (415, 7))
        box(d, 7, 7, 151, 152, PANEL, 10)
        box(d, 146, 7, 15, 152, PANEL)
        box(d, 160, 7, 4, 152, INK)
        corners(d, 4, 4, 680, 158, self.c, 62, 5)
        return p

    def card(self, t, blank):
        tile = new((736, 220))
        enter = smooth((t - 0.045) / 0.245)
        leave = 1 - smooth((t - 5.63) / 0.305)
        scale = min(enter, leave)
        if scale < 0.01:
            return tile
        progress = min(1 - (1 - clamp((t - 0.29) / 0.63)) ** 3, 1 - smooth((t - 5.06) / 0.57))
        x, y = 18, 12
        if progress > 0:
            width = round(166 + 522 * progress)
            tile.alpha_composite(self.panel.crop((0, 0, width - 30, 180)), (x, y))
            tile.alpha_composite(self.panel.crop((658, 0, 700, 180)), (x + width - 30, y))
        else:
            size = round(166 * scale)
            cap = self.panel.crop((0, 0, 136, 180))
            square = new((178, 180))
            square.alpha_composite(cap)
            square.alpha_composite(self.panel.crop((658, 0, 700, 180)), (136, 0))
            tile.alpha_composite(
                square.resize((size + 8, size + 10), NEAREST), (x + 83 - size // 2, y + 83 - size // 2)
            )
        # Keep both text layers separate for a staggered reveal.
        if not blank:
            for text, size, col, style, baseline, start in [
                (args.name, 57, TEXT, BOLD, 74, 0.46),
                (args.handle, 37, self.c, PLAIN, 124, 0.64),
            ]:
                n = min(smooth((t - start) / 0.38), 1 - smooth((t - 4.95) / 0.33))
                if n <= 0:
                    continue
                line = new((421, 88))
                right = lettering(line, 0, 60, text, size, style, col, 410)
                length = min(round(n * right), round(522 * progress) - 46)
                if length > 0:
                    tile.alpha_composite(
                        line.crop((0, 0, length + 2, 88)), (x + 189, y + baseline - 60 + round(4 * (1 - n)))
                    )
                    if style == BOLD and (n < 1 or (t < 1.6 or 3.15 < t < 3.65)):
                        box(ImageDraw.Draw(tile), x + 194 + length, y + baseline - 5, 21, 5, self.c)
        # The logo rises, settles and holds. Only the tiny glints keep moving.
        amt = min(
            1 - (1 - clamp((t - 0.12) / 0.63)) ** 3 * cos(2 * pi * clamp((t - 0.12) / 0.63)),
            leave,
            scale * 1.2,
        )
        size = round(112 * amt)
        if size > 0:
            tile.alpha_composite(
                self.leaf.resize((size, size), NEAREST), (x + 83 - size // 2, y + 84 - size // 2)
            )
        for dx, dy, delay, r in [(134, 39, 0.47, 10), (33, 130, 0.63, 7), (134, 39, 3.14, 10)]:
            spark(ImageDraw.Draw(tile), x + dx, y + dy, round(r * sin(pi * clamp((t - delay) / 0.44))), CREAM)
        return tile

    def lower_third(self, blank, video):
        geom = (100, 800)
        stem = "Name-Blank" if blank else "Name"
        still = new()
        still.alpha_composite(self.card(2.5, blank), geom)
        self.save(still, stem)
        if not video:
            return
        dest = self.dest / (self.prefix + stem + ".webm")
        cmd = [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "rawvideo",
            "-pixel_format",
            "rgba",
            "-video_size",
            "736x220",
            "-framerate",
            str(FPS),
            "-i",
            "pipe:0",
            "-vf",
            "pad=1920:1080:100:800:color=black@0,format=yuva420p",
            "-an",
            "-c:v",
            "libvpx-vp9",
            "-auto-alt-ref",
            "0",
            "-row-mt",
            "1",
            "-threads",
            "4",
            "-b:v",
            "0",
            "-crf",
            "12",
            "-deadline",
            "good",
            "-cpu-used",
            "5",
            str(dest),
        ]
        with sp.Popen(cmd, stdin=sp.PIPE) as proc:
            for i in range(FPS * 6):
                proc.stdin.write(self.card(i / FPS, blank).tobytes())
        if proc.returncode:
            raise RuntimeError(f"Encoding failed for {dest}")

    def stills(self):
        self.title(args.title or self.name, args.subtitle, "Title")
        self.title("", "", "Title-Blank", True)
        self.title("Starting", "soon", "Starting-Soon")
        self.end()
        self.obs()
        for blank in (False, True):
            self.lower_third(blank, args.webm)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Parent of the five seasonal wallpaper folders")
    parser.add_argument("dest", type=Path, help="Output folder for the new video kit")
    parser.add_argument(
        "--fonts", type=Path, default=os.getenv("DANK_MONO_DIR"), help="Folder with licensed Dank Mono TTFs"
    )
    parser.add_argument("--season", action="append", choices=COLOURS)
    parser.add_argument("--name", default="Maplepreneur")
    parser.add_argument("--handle", default="@Maplepreneur")
    parser.add_argument("--title")
    parser.add_argument("--subtitle", default="at the lake")
    parser.add_argument("--webm", action="store_true", help="Also export the two six-second overlays")
    args = parser.parse_args()
    fonts = args.fonts
    if fonts is None:
        parser.error("Use --fonts or DANK_MONO_DIR to choose the licensed local typefaces")
    for season in args.season or COLOURS:
        print(season, flush=True)
        scene = Season(season, args.source, args.dest)
        scene.stills()
