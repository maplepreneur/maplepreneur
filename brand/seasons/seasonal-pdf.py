"""Build the six-page seasonal companion from the five artwork directories.

Usage: python3 seasonal-pdf.py . --fonts "$DANK_MONO_DIR"
Requires Pillow, reportlab and the licensed local Dank Mono TTFs.
"""

import os
from argparse import ArgumentParser
from datetime import UTC, datetime
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps
from reportlab import rl_config
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

GUIDE = "https://publish.obsidian.md/maplepreneur/notes/maplepreneur-seasons"
REPO = "https://github.com/maplepreneur/maplepreneur/tree/main/brand/seasons/"
INK, PAPER, TEXT, MUTED, RULE = "#221F22", "#FCFCFA", "#D6D3DA", "#A9A5AC", "#514B53"
PINK, ORANGE, GOLD, LIME, CYAN, VIOLET = "#FF6188", "#FC9867", "#FFD866", "#A9DC76", "#78DCE8", "#AB9DF2"
PALETTE = [PINK, ORANGE, GOLD, LIME, CYAN, VIOLET]
SEASONS = {
    "Christmas": (
        (PINK, "#DA355F", "#FF9C84", "#231B2C"),
        "The first lights",
        "A star tops the leaf. Its garland echoes the lights blinking along the cabin roof.",
        "Use the square profile for a holiday stream. Leave room above the star in a circular crop.",
    ),
    "Winter": (
        (CYAN, "#539ECA", "#C8F9FA", "#181D36"),
        "Under the aurora",
        "Snow settles on the cyan leaf. Beyond the cabin, a ribbon of green light shifts over the ridge.",
        "Use the winter name card on screen shares. Place captions below the northern lights.",
    ),
    "Spring": (
        ("#B6A3F7", "#8568C6", "#E2CCFF", "#2B2036"),
        "First blossoms",
        "Three blossoms open on the lilac leaf. A few petals drift past the porch and down to the lake.",
        "For a launch video, use #AB9DF2 for the italic title and keep the lighter lilac on the mark.",
    ),
    "Summer": (
        (LIME, "#4CAC80", "#E1F896", "#142C2B"),
        "Fireflies at dusk",
        "A small sun glints above the green leaf. Fireflies move between the trees and the water.",
        "Loop Starting Soon while viewers arrive. Leave the sunlit shoreline free of text.",
    ),
    "Autumn": (
        (ORANGE, "#EB545E", GOLD, "#311D2A"),
        "The last paddle",
        "The tip of the orange leaf turns gold. Red and amber leaves tumble past the canoe.",
        "Use the wide header for a field note. Place the headline on the dark slope left of the cabin.",
    ),
}


def block(x, top, w, h, colour):
    pdf.setFillColor(HexColor(colour))
    pdf.rect(x, 630 - top - h, w, h, fill=1, stroke=0)


def line(x, top, end, colour=RULE, weight=0.8):
    block(x, top, end - x, weight, colour)


def hotspot(x, y, w, h, target):
    bounds = (x, 630 - y - h, x + w, 630 - y)
    if target.startswith("https://"):
        pdf.linkURL(target, bounds, thickness=0)
    else:
        pdf.linkRect("", target, Rect=bounds, thickness=0)


def text(x, top, s, size=14, colour=PAPER, style="Regular", align=0, tracking=0, target=None):
    w = pdfmetrics.stringWidth(s, style, size) + max(0, len(s) - 1) * tracking
    x -= w * align
    assert x >= 42 and x + w <= 854, (s, x, w)
    t = pdf.beginText(x, 630 - top)
    t.setCharSpace(tracking)
    t.setFillColor(HexColor(colour))
    t.setFont(style, size)
    t.textOut(s)
    pdf.drawText(t)
    if target:
        line(x, top + 4, x + w, colour, 0.6)
        hotspot(x, top - size - 2, w, size + 10, target)
    return w


def image(season, kind, x, top, width, height):
    path = args.art / season / f"Maple-{season}-{kind}.png"
    with Image.open(path) as raw:
        if kind in ("Leaf", "Profile"):
            art = raw.convert("RGBA").resize((480, 480), Image.Resampling.NEAREST)
            source = ImageReader(art)
        else:
            # Keep landscape colour detail without chroma subsampling.
            im = ImageOps.fit(
                raw.convert("RGB"),
                (round(width * 3), round(height * 3)),
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.56),
            )
            stream = BytesIO()
            im.save(stream, "JPEG", quality=93, subsampling=0, optimize=True)
            stream.seek(0)
            source = ImageReader(stream)
        pdf.drawImage(source, x, 630 - top - height, width, height, mask="auto")


def start(name, chapter):
    pdf.bookmarkPage(name)
    pdf.addOutlineEntry("A year at the lake" if name == "Cover" else name, name)
    block(0, 0, 900, 630, INK)
    text(48, 44, "//  " + chapter, 11.8, GOLD, "Bold", tracking=0.88)
    text(852, 44, "MAPLEPRENEUR   /   SEASONS", 11, MUTED, align=1, tracking=0.62)


def footer(n):
    line(48, 577, 852)
    image("Christmas" if n == 1 else list(SEASONS)[n - 2], "Leaf", 46, 586, 22, 22)
    text(74, 602, "Maplepreneur", 12, TEXT)
    hotspot(46, 584, 118, 27, GUIDE)
    text(450, 602, "© 2026 Maplepreneur™", 11, MUTED, align=0.5)
    for i, col in enumerate(PALETTE):
        block(720 + i * 10, 594, 6, 6, col)
    text(852, 602, f"{n:02}  /  06", 11.5, MUTED, align=1)
    pdf.showPage()


def cover():
    start("Cover", "FIELD GUIDE")
    w = text(46, 105, "A year at the ", 48, PAPER, "Bold")
    text(46 + w, 105, "lake", 50, GOLD, "Italic")
    text(852, 101, "Open the online guide", 14, CYAN, "Bold", align=1, target=GUIDE)
    text(48, 142, "Choose a leaf for the matching wallpaper, colours and video graphics.", 15, TEXT)
    for i, (season, (colours, *rest)) in enumerate(SEASONS.items()):
        x = 48 + i * 162
        image(season, "Portrait", x, 171, 156, 229)
        block(x + 31, 351, 94, 94, INK)
        image(season, "Profile", x + 34, 354, 88, 88)
        text(x + 78, 474, season, 17, colours[0], "Bold", align=0.5)
        hotspot(x, 171, 156, 317, season)
    line(48, 507, 852)
    text(
        48,
        540,
        "4K WALLPAPERS   /   12-SECOND LOOPS   /   PROFILE MARKS   /   VIDEO KIT",
        11.5,
        TEXT,
        "Bold",
        tracking=0.48,
    )
    text(852, 540, "All artwork", 13, CYAN, "Bold", align=1, target=REPO)
    footer(1)


def season_page(i, name, colours, caption, observation, use):
    start(name, f"{i:02}   /   LAKESIDE")
    text(46, 101, name, 42, PAPER, "Bold")
    text(852, 97, caption, 23, colours[0], "Italic", align=1)
    image(name, "Desktop", 48, 126, 560, 315)
    base = REPO.replace("/tree/", "/blob/") + name + "/Maple-" + name + "-"
    hotspot(48, 126, 560, 315, base + "Desktop.png")
    hotspot(669, 120, 144, 144, base + "Leaf.svg")
    image(name, "Leaf", 669, 120, 144, 144)
    text(638, 298, "LEAF PALETTE", 11.6, MUTED, "Bold", tracking=0.75)
    line(638, 311, 852)
    for j, (label, col) in enumerate(zip(("Leaf", "Shade", "Light", "Backdrop"), colours)):
        y = 337 + j * 32
        block(638, y - 14, 17, 17, "#746D77" if j == 3 else col)
        block(639, y - 13, 15, 15, col)
        text(668, y, label, 14, TEXT)
        text(852, y, col, 14, PAPER, "Bold", align=1)
    text(48, 478, observation, 14.7, PAPER)
    text(48, 504, use, 14.7, TEXT)
    text(48, 552, "Wallpaper and leaf", 14, CYAN, "Bold", target=REPO + name + "/")
    text(248, 552, "Video graphics", 14, CYAN, "Bold", target=REPO + "Creator/" + name + "/")
    text(416, 552, "Animated scenes", 14, CYAN, "Bold", target=REPO + "Creator/Scenes/")
    text(852, 552, "All seasons", 14, CYAN, "Bold", align=1, target="Cover")
    footer(i + 1)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("art", type=Path, help="Parent of the five seasonal artwork folders")
    parser.add_argument("--out", type=Path, default=Path("Maplepreneur-Seasons.pdf"))
    parser.add_argument("--fonts", type=Path, default=os.environ.get("DANK_MONO_DIR"))
    args = parser.parse_args()
    if not args.fonts:
        parser.error("Supply --fonts or set DANK_MONO_DIR")
    for face in ("Regular", "Italic", "Bold"):
        pdfmetrics.registerFont(TTFont(face, str(args.fonts / f"DankMono-{face}.ttf")))
    # Stable release metadata. An explicit SOURCE_DATE_EPOCH overrides this default.
    stamp = datetime(2026, 12, 24, 17, tzinfo=UTC)
    os.environ.setdefault("SOURCE_DATE_EPOCH", str(int(stamp.timestamp())))
    rl_config.useA85 = False
    pdf = canvas.Canvas(
        str(args.out), pagesize=(900, 630), invariant=True, pageCompression=1, initialFontName="Regular"
    )
    pdf.setTitle("Maplepreneur Seasons | A year at the lake")
    pdf.setAuthor("Maplepreneur")
    pdf.setCreator("Maplepreneur")
    pdf.setSubject("Seasonal maple leaves, colours, lakeside wallpapers and video graphics")
    cover()
    for i, (name, content) in enumerate(SEASONS.items(), start=1):
        season_page(i, name, *content)
    pdf.save()
