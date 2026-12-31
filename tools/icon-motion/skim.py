"""Hemocortex Skim. A four-second orbit scan on the original 32-cell grid."""

from math import cos, radians, sin
import numpy as np

# Centisecond, ring centre, ring radius, tilt, star centre, star pose, visible bands.
POSES = (
    (0, 19, 15, -20, 13, 0, 0),
    (22, 20, 15, -22, 14, 0, 0),
    (40, 21, 14, -24, 14, 1, 0),
    (56, 20, 14, -22, 13, 1, 0),
    (66, 19, 14, -20, 12, 0, 0),
    (76, 18, 14, -18, 12, 2, 0),
    (84, 17, 14, -17, 11, 2, 1),
    (92, 16, 14, -16, 11, 1, 1),
    (100, 15, 14, -15, 10, 1, 1),
    (108, 14, 13, -14, 10, 2, 1),
    (116, 14, 13, -12, 9, 0, 1),
    (124, 13, 13, -11, 9, 0, 2),
    (132, 12, 13, -10, 8, 1, 2),
    (144, 11, 12, -9, 8, 2, 2),
    (156, 10, 12, -7, 7, 2, 2),
    (164, 9, 11, -5, 7, 1, 3),
    (176, 9, 10, -3, 6, 1, 3),
    (188, 8, 10, -2, 6, 0, 3),
    (200, 8, 10, 0, 6, 3, 3),
    (216, 9, 10, 0, 6, 0, 3),
    (224, 9, 10, -1, 7, 1, 3),
    (232, 10, 11, -2, 7, 2, 3),
    (240, 11, 11, -3, 8, 2, 3),
    (248, 12, 12, -4, 8, 1, 2),
    (256, 13, 12, -5, 9, 0, 2),
    (264, 14, 12, -6, 9, 0, 2),
    (272, 15, 13, -8, 10, 1, 2),
    (280, 16, 13, -11, 11, 2, 1),
    (288, 17, 14, -15, 12, 2, 1),
    (296, 18, 14, -20, 13, 1, 1),
    (304, 19, 15, -23, 14, 0, 0),
    (316, 20, 15, -26, 14, 3, 0),
    (328, 20, 15, -25, 14, 0, 0),
    (340, 19, 15, -22, 13, 1, 0),
    (352, 19, 15, -19, 13, 1, 0),
    (364, 19, 15, -18, 13, 0, 0),
    (376, 19, 15, -20, 13, 0, 0),
)
# From the tip to the belly. Keep each highlight independent of the moving ring.
WIDTHS = (1,1,2,2,3,4,4,5,6,7,7,8,8,9,9,9,9,9,9,9,9,8,8,7,6,5,4,2)
STARS = (
    (".....dd.....",".....dd.....","....dccd....","....dccd....","..ddccccdd..","ddcccwwcccdd"),
    ("............",".....dd.....",".....dd.....","....dccd....","...dccccd...",".ddccwwccdd."),
    ("............","............","...dd.......","...dcd..dd..","...ddccdd...","..ddccwwd..."),
    (".....dd.....","....dccd....","....dccd....","...ddccdd...","..ddcwwcdd..","ddccwwwwccdd"),
)
PALETTE = dict(k="1B1524",d="372B55",p="FF79C6",q="FFB8E2",m="C34C9D",
               v="9063D4",l="BD93F9",i="DCC2FF",c="8BE9FD",w="FFF7D9")
INK = {key: tuple(bytes.fromhex(rgb+"FF")) for key, rgb in PALETTE.items()}


def skim(t):
    tick = round(t * 100) % 400
    _, cy, radius, tilt, sy, pose, layers = max(row for row in POSES if row[0] <= tick)
    cells = {}
    def lay(points):
        for x, y in points:
            for i, j in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                cells[i,j] = "k"
        cells.update(points)

    # Split a tilted ellipse into near and far halves so the drop hides the rear arc.
    rear, front, body = {}, {}, {}
    c, s = cos(radians(tilt)), sin(radians(tilt))
    for x in range(1, 31):
        for y in range(1, 31):
            dx, dy = x - 15.5, y - cy
            u, v = dx*c + dy*s, dy*c - dx*s
            if (u/radius)**2 + (v/5.4)**2 > 1 or (u/(radius-3.1))**2 + (v/2.4)**2 < 1:
                continue
            if v < 0:
                rear[x,y] = "v"
            else:
                highlight = (u/(radius-1.9))**2 + (v/3.7)**2 < 1
                front[x,y] = ("c" if 72 <= tick < 300 else "i") if highlight else "l"
    lay(rear)
    for y, w in enumerate(WIDTHS, 2):
        for x in range(16-w, 16+w):
            key = "m" if x >= 20 - max(0, y-16)**2 // 16 else "p"
            if x == 16-w and y <= 17 or x == 17-w and 9 <= y <= 13:
                key = "q"
            for tier in range(layers):
                j = y - (24 - 5*tier - (x-16)**2//30)
                if j in (-2,1):
                    key = "d"
                elif j in (-1,0):
                    key = "v" if tier == 1 else "l"
                    if x in (12,14) and j == -1:
                        key = "c"
            body[x,y] = key
    lay(body)
    lay(front)
    half = STARS[pose]
    for j, line in enumerate(half + tuple(row[::-1] for row in half[::-1])):
        for i, key in enumerate(line):
            if key != ".":
                cells[10+i,sy-5+j] = key
    if 168 <= tick < 236:
        for x, y in ((5, 5), (26, 4)):
            cells[x,y] = "w"
            if abs(tick - (212 if x == 5 else 192)) <= 12:
                for dx,dy in ((-1,0),(1,0),(0,1),(0,-1)):
                    cells[x+dx,y+dy] = "c"
    art = np.zeros((32,32,4), dtype=np.uint8)
    for (x,y), key in cells.items():
        art[y,x] = INK[key]
    return art
