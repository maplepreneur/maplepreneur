"""The original PB letter tile used in the social loop."""

import numpy as np

GLYPH = [
    "####  #### ",
    "#   # #   #",
    "#   # #   #",
    "####  #### ",
    "#     #   #",
    "#     #   #",
    "#     #### ",
]


def rgba(colour):
    return list(bytes.fromhex(colour)) + [255]


def draw():
    """Draw a square coral enamel pin with cream block lettering and gold corners."""
    art = np.zeros((32, 32, 4), dtype=np.uint8)
    for y in range(1, 31):
        for x in range(1, 31):
            a, b = min(x, 31 - x), min(y, 31 - y)
            depth = min(a - 1, b - 1, a + b - 7)
            if depth < 0:
                continue
            if depth == 0:
                colour = "1B1524"
            elif depth == 1:
                colour = "FFDFAD" if x + y < 28 else "682650"
            elif depth == 2:
                colour = "FF9290" if x + y < 29 else "A0315D"
            elif x + y < 22:
                colour = "FF7683"
            else:
                colour = "F34167" if y < 20 else "D73361"
            art[y, x] = rgba(colour)
    for dy, shade in [(2, "682650"), (1, "B24A56"), (0, "FFF7D9")]:
        for j, row in enumerate(GLYPH):
            for i, cell in enumerate(row):
                if cell == "#":
                    x, y = 5 + 2 * i, 8 + 2 * j + dy
                    art[y : y + 2, x : x + 2] = rgba(shade)
    for x, y in [(7, 5), (24, 26)]:
        art[y, x - 1 : x + 2] = art[y - 1 : y + 2, x] = rgba("FFD866")
        art[y, x] = rgba("FFF7D9")
    return art
