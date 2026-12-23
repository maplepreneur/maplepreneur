"""Render the cursor families on the desktop and paper backgrounds."""

from pathlib import Path

import cairo

from build import TITLES, cells
from sprites import family, palette

HERE = Path(__file__).parent
examples = [
    "left_ptr",
    "pointer",
    "text",
    "progress",
    "ew-resize",
    "zoom-in",
    "grab",
    "wait",
]


def block(ctx, x, y, width, height, colour):
    ctx.set_source_rgb(*(v / 255 for v in bytes.fromhex(colour)))
    ctx.rectangle(x, y, width, height)
    ctx.fill()


def draw(ctx, shapes, name, x, y, size, variant):
    colours = palette(variant)
    for j, row in enumerate(cells(name, shapes[name][0][0], size, variant)):
        for i, c in enumerate(row):
            if c != ".":
                block(ctx, x + i, y + j, 1, 1, colours[c])


def preview():
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 940, 504)
    ctx = cairo.Context(sheet)
    for row, (variant, label) in enumerate(TITLES.items()):
        shapes = family(variant)
        y = row * 168
        for bg, colour in enumerate(["2D2A2E", "FCFAF6"]):
            left = bg * 470
            block(ctx, left, y, 470, 168, colour)
            ctx.set_source_rgb(*((0.99, 0.98, 0.96) if not bg else (0.14, 0.12, 0.14)))
            ctx.select_font_face(
                "Dank Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD
            )
            ctx.set_font_size(19)
            ctx.move_to(left + 124, y + 53)
            ctx.show_text(label)
            draw(ctx, shapes, "left_ptr", left + 24, y + 39, 96, variant)
            for i, name in enumerate(examples):
                draw(ctx, shapes, name, left + 122 + i * 41, y + 90, 32, variant)
    sheet.write_to_png(str(HERE / "preview.png"))


def gallery(variant, path):
    shapes = family(variant)
    sheet = cairo.ImageSurface(cairo.FORMAT_RGB24, 960, 720)
    ctx = cairo.Context(sheet)
    for k, c in enumerate(["2D2A2E", "FCFAF6"]):
        block(ctx, 0, k * 360, 960, 360, c)
        for index, name in enumerate(shapes):
            draw(
                ctx,
                shapes,
                name,
                23 + index % 9 * 102,
                k * 360 + index // 9 * 86 + 12,
                72,
                variant,
            )
    sheet.write_to_png(str(path))


if __name__ == "__main__":
    preview()
    for variant in TITLES:
        gallery(variant, HERE / (variant + ".png"))
