"""Keep and Beacon. Thirty-two cells with room for a one-cell ink outline."""

import numpy as np

PALETTE = dict(k="1B1524", d="372B55", p="FF79C6", q="FFB8E2", m="C34C9D",
               v="9063D4", l="BD93F9", i="DCC2FF", c="8BE9FD", w="FFF7D9")
INK = {key: tuple(bytes.fromhex(rgb+"FF")) for key, rgb in PALETTE.items()}

# One flank of the keep, read from the left edge to the centre line.
# The opposite flank faces away from the light.
WALL = (
    "................",
    "................",
    "...............q",
    "...............q",
    "..............qp",
    "..............qp",
    ".............qpp",
    ".............qpp",
    "............qp..",
    "............qp..",
    ".......i...qp...",
    "......il...qp...",
    "......il...qp...",
    ".....ill...qp...",
    "....illlv..qp...",
    "....llllv..qp...",
    "...........qpmmm",
    ".....illlv.qpppp",
    ".....ilklv.qpppp",
    ".....idkdv.qppp.",
    ".....idkdv.qpp..",
    ".....illlv.qp...",
    ".....illv.qpp...",
    ".....ill.qpp....",
    "....vilv.qpp....",
    "...lvilv.qpp....",
    "...lvilv.qpp....",
    "...lvilv.qpp....",
    "...lvilv.qpp....",
    "..llvilv.qpp....",
    "................",
    "................",
)
# Star glints above the gate. The drop stretches, falls, compresses and lifts.
STARS = (("..cc..", "..cc..", ".cccc.", "ccwwcc", ".cccc.", "..cc..", "..cc.."),
         ("......", "..cc..", "..cc..", "ccwwcc", "..cc..", "..cc..", "......"),
         ("..cc..", "..ww..", ".cwwc.", "cwwwwc", ".cwwc.", "..ww..", "..cc.."))
DROPS = ((".pp.", ".pp.", "qppm", "qppm", ".pm."),
         (".pp.", ".pp.", ".pp.", "qppm", "qppm", ".pm."),
         (".pp.", "qppm", ".pm."))
# Centisecond, star shape, drop top, drop shape, window light, wave height.
POSES = (
    (0, 0, 23, 0, 0, -1), (20, 1, 22, 0, 0, -1), (36, 0, 22, 1, 0, -1),
    (52, 0, 23, 1, 0, -1), (60, 0, 24, 1, 0, -1), (68, 1, 27, 2, 0, 29),
    (76, 1, 26, 2, 0, 27), (84, 1, 24, 0, 0, 25), (92, 0, 23, 0, 0, 23),
    (100, 0, 22, 0, 1, 21), (108, 0, 22, 0, 2, 19), (116, 0, 22, 0, 3, 17),
    (124, 0, 23, 0, 3, 15), (132, 0, 23, 0, 3, 13), (140, 2, 23, 0, 3, 11),
    (148, 2, 23, 0, 3, 9), (156, 2, 23, 0, 3, 7), (164, 2, 23, 0, 3, 5),
    (172, 2, 23, 0, 3, 3), (184, 2, 23, 0, 3, -1), (204, 0, 23, 0, 3, -1),
    (228, 1, 24, 0, 3, -1), (244, 0, 23, 0, 3, -1), (260, 2, 22, 0, 3, -1),
    (284, 0, 22, 0, 3, -1), (308, 0, 23, 0, 2, -1), (320, 0, 23, 0, 1, -1),
    (332, 0, 24, 0, 0, -1), (344, 1, 24, 0, 0, -1), (364, 0, 23, 0, 0, -1),
)


def keep(t):
    tick = round(t * 100) % 400
    _, star, top, drop, windows, wave = max(row for row in POSES if row[0] <= tick)
    cells = {}
    for y, row in enumerate(WALL):
        for x, key in enumerate(row):
            if key == ".":
                continue
            shadow = {"q": "m", "i": "v"}.get(key, key)
            if x == 7 and 21 - windows <= y <= 20:
                key = shadow = "c" if y < 20 else "w"
            if y == wave and key in "ilvpqm":
                key = shadow = "w" if x >= 11 else "c"
            cells[x, y] = key
            cells[31 - x, y] = shadow
    for x0, y0, sprite in [(13, 9, STARS[star]), (14, top, DROPS[drop])]:
        for j, row in enumerate(sprite):
            for i, key in enumerate(row):
                if key != ".":
                    cells[x0 + i, y0 + j] = key
    for x, y, peak in [(7, 6, 168), (24, 5, 192), (26, 8, 256)]:
        if abs(tick - peak) <= 20:
            cells[x, y] = "w"
            if abs(tick - peak) <= 8:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    cells[x + dx, y + dy] = "c"
    art = np.zeros((32, 32, 4), dtype=np.uint8)
    for x, y in cells:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            art[y + dy, x + dx] = INK["k"]
    for (x, y), key in cells.items():
        art[y, x] = INK[key]
    return art
