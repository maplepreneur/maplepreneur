"""Maplepreneur's Dusk, Voxel North and Noir families. Each cell is opaque or empty.
The regular drawing grid is 24 logical pixels with a separately hinted arrow."""

from math import atan2, floor, pi, sqrt

COLOURS = {
    ".": "00000000",
    "#": "1B1524",
    "C": "FFF7D9",
    "W": "FCFCFA",
    "S": "682650",
    "s": "DC436D",
    "r": "FF6188",
    "p": "FFAF94",
    "h": "FF9C84",
    "y": "FFD866",
    "o": "FC9867",
    "b": "B86146",
    "a": "C7FFEF",
    "l": "78DCE8",
    "t": "34A4B8",
    "d": "246078",
    "g": "A9DC76",
    "G": "438568",
    "v": "AB9DF2",
    "V": "6F5AA1",
    "u": "C1C0C0",
    "m": "85768D",
    "q": "403545",
    "f": "F3C193",
}


class Grid(dict):
    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self[x, y] = c
        return self

    def stamp(self, x, y, pic):
        self.update({(x + i, y + j): c for (i, j), c in pic.items()})
        return self

    def art(self, x, y, rows):
        self.update(
            {
                (x + i, y + j): c
                for j, row in enumerate(rows.strip().split())
                for i, c in enumerate(row)
                if c != "."
            }
        )
        return self

    def turn(self, turns=1):
        g = self
        for _ in range(turns % 4):
            g = Grid({(23 - y, x): c for (x, y), c in g.items()})
        return g

    def flip(self):
        return Grid({(23 - x, y): c for (x, y), c in self.items()})

    def edge(self):
        out = Grid()
        for x, y in self:
            for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                out[x + dx, y + dy] = "#"
        out.update(self)
        return out

    def sample(self, dim, base=24):
        return [
            [
                self.get(
                    (int((x + 0.5) * base / dim), int((y + 0.5) * base / dim)), "."
                )
                for x in range(dim)
            ]
            for y in range(dim)
        ]


def kite(size=24, small=False):
    # A vertical back, one-cell diagonal and a folded heel. Anchor at the nib.
    unit = size / 24
    px = lambda a: floor(a * unit + 0.5)
    x0 = y0 = px(2)
    span = px(9 if small else 12)
    lower = px(11 if small else 15)
    height = px(15 if small else 20)
    heel = px(7 if small else 9)
    g = Grid()
    for y in range(height):
        lo = 0 if y <= lower else round(heel * (y - lower) / (height - lower))
        hi = (
            y
            if y <= span
            else span - round((y - span) * (span - heel) / (height - span))
        )
        for x in range(lo, hi + 1):
            c = "r"
            if x >= y * 0.50 and x > 0:
                c = "s"
            if x >= span - 1 or y >= lower + 1 + x * 0.47:
                c = "S"
            if y > lower - 2 + x * 0.48:
                c = "s"
            if y > lower - 1 + x * 0.53:
                c = "S"
            if y - x <= 1:
                c = "h"
            if x == 0 and y < lower:
                c = "p"
            if (x == 0 and y < px(8)) or (x == y and y < px(5)):
                c = "C"
            if y == x and y >= px(5):
                c = "p"
            g[x + x0, y + y0] = c
    return g.edge()


# Black uses the Voxel North compass point. Leaning it left by its half-angle
# gives a vertical back and puts the click at exactly the same tip as Dusk.
# Row lengths are hinted for 24 px, 32 px and the smaller status pointers.
BLACK_COLOURS = {
    **COLOURS,
    "#": "FCFCFA",
    "k": "000000",
    "j": "131217",
    "i": "29272E",
    "w": "35333A",
    "u": "49464E",
    "m": "65616A",
    "c": "807C85",
}


def north(size=24, small=False):
    if small:
        widths = [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 3, 3, 2, 1]
        x0 = y0 = 2
    elif size == 32:
        widths = [
            1,
            2,
            3,
            4,
            6,
            7,
            8,
            9,
            10,
            11,
            13,
            14,
            15,
            16,
            17,
            18,
            20,
            21,
            6,
            6,
            5,
            4,
            3,
            3,
            2,
            1,
            1,
        ]
        x0 = y0 = 3
    else:
        widths = [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 13, 14, 15, 16, 4, 4, 3, 2, 2, 1]
        x0 = y0 = 2
    # Remove a wedge from the trailing edge. The openings stay transparent.
    notch = {9: (4, 8)} if small else {17: (7, 16)} if size == 32 else {13: (5, 12)}
    g = Grid()
    for y, width in enumerate(widths):
        start, end = notch.get(y, (0, 0))
        for x in range(width):
            if start <= x < end:
                continue
            g[x0 + x, y0 + y] = (
                "i"
                if x == 0 and 1 < y < len(widths) - 2
                else "j"
                if x < 0.45 * y
                else "k"
            )
    return g.edge()


def hand(mode):
    if mode == "pointer":
        g = Grid().art(
            3,
            2,
            """
        .....CC
        ....CWWu
        ....CWWu
        ....CWWu
        ....CWWu
        ....CWWu
        ....CWWuCC
        ....CWWuWWuCC
        ....CWWWWWuWWuC
        .CC.CWWWWWWWWuWu
        CWWuCWWWWWWWWWWu
        .CWWuWWWWWWWWWWu
        ..CWWWWWWWWWWWum
        ...uWWWWWWWWWWum
        ....uWWWWWWWWum
        .....uWWWWWWuum
        ......ummmmmmm
        """,
        )
        g.art(9, 19, "phrrrrs\nrrrsssS")
    elif mode == "grab":
        g = Grid().art(
            2,
            2,
            """
        .........CC
        .....CC.CWWu.CC
        ....CWWuCWWuCWWu
        ....CWWuCWWuCWWu.CC
        ....CWWuCWWuCWWuCWu
        ....CWWuCWWuCWWuCWu
        ....CWWuCWWuCWWuCWu
        .CC.CWWuuWWuuWWuCWu
        CWWuCWWWWWWWWWWWWWu
        .CWWuWWWWWWWWWWWWWu
        ..CWWWWWWWWWWWWWWum
        ...uWWWWWWWWWWWWWum
        ....uWWWWWWWWWWWum
        .....uWWWWWWWWWuum
        ......uWWWWWWWuum
        .......ummmmmmmm
        """,
        )
        g.art(9, 18, "phrrrrrsS\nrrrssssSS")
    else:
        g = Grid().art(
            4,
            5,
            """
        ......CC.CC
        ...CCCWWuWWuCC
        ..CWWuWWuWWuWWu
        ..CWWuWWuWWuWWu
        .CCWWuWWuWWuWWu
        CWWWummmummummm
        CWWWWWummuWWWWu
        CWWWWummWWWWWWu
        .uWWWWWWWWWWWum
        ..uWWWWWWWWWuum
        ...uWWWWWWWuum
        ....ummmmmmmm
        """,
        )
        g.art(8, 17, "phrrrrrsS\nrrrssssSS")
    return g.edge()


def text():
    g = Grid().rect(11, 3, 12, 20, "C")
    for y in (3, 19):
        g.rect(8, y, 15, y, "C").rect(8, y + 1, 15, y + 1, "r")
    g.rect(12, 5, 12, 18, "r")
    return g.edge()


def spinner(small, i):
    g = Grid()
    radius = 5.0 if small else 9.5
    for y in range(int(radius * 2)):
        for x in range(int(radius * 2)):
            u, v = x + 0.5 - radius, y + 0.5 - radius
            if radius * (0.52 if small else 0.59) < sqrt(u * u + v * v) <= radius:
                segment = int((atan2(v, u) / (2 * pi) * 12 - i) % 12) // 2
                g[x, y] = "royglv"[segment]
    return g.edge()


def badge(kind, ink="#"):
    tone, shade, sign = {
        "help": ("y", "o", ".###.\n#...#\n....#\n..##.\n..#..\n.....\n..#.."),
        "copy": ("g", "G", "..#..\n..#..\n#####\n..#..\n..#.."),
        "menu": ("l", "t", "#####\n.....\n#####\n.....\n#####"),
        "alias": ("v", "V", "..####\n....##\n...#.#\n.##..#\n.#....\n.#...."),
    }[kind]
    g = Grid()
    for y in range(11):
        for x in range(11):
            if (x - 5) ** 2 + (y - 5) ** 2 <= 30:
                g[x, y] = "C" if x + y < 4 else shade if x + y > 14 else tone
    return g.art(
        2 if kind == "alias" else 3,
        2 if kind in ("alias", "help") else 3,
        sign.replace("#", ink),
    ).edge()


def ban(small=False):
    g = Grid()
    radius = 5.5 if small else 9.5
    for y in range(int(radius * 2)):
        for x in range(int(radius * 2)):
            u, v = x + 0.5 - radius, y + 0.5 - radius
            d = sqrt(u * u + v * v)
            if d <= radius and (
                d >= radius * (0.60 if small else 0.72)
                or abs(u + v) <= (1.1 if small else 2.1)
            ):
                g[x, y] = (
                    "p"
                    if u + v < -radius * 0.9
                    else "s"
                    if u + v > radius * 0.75
                    else "r"
                )
    return g.edge()


def axis(style="arrow"):
    g = Grid()
    if style == "arrow":
        g.art(
            8, 2, "...CC...\n..CWWu..\n..CWWu..\n.CWWWWu.\n.CWWWWu.\nCWWWWWWu\n.uuuumm."
        )
    if style == "diagonal":
        g.art(4, 4, "CCCCCC.\nCWWWWWu\nCWWWWu.\nCWWWu..\nCWWu...\nCWu....\n.u.....")
    if style == "move":
        g.art(9, 2, "..CC..\n.CWWu.\nCWWWWu\n.uuum.")
    return g.edge()


def hub():
    return Grid().art(10, 10, ".Cp.\nprrr\nrrrs\n.ss.").edge()


def zoom(plus):
    g = Grid()
    for i in range(6):
        g.rect(14 + i, 14 + i, 16 + i, 16 + i, "s").rect(
            14 + i, 14 + i, 15 + i, 15 + i, "p"
        )
    for y in range(2, 17):
        for x in range(2, 17):
            d = (x - 9) ** 2 + (y - 9) ** 2
            if d <= 54:
                g[x, y] = (
                    ("a" if x + y < 15 else "t" if x + y > 22 else "l")
                    if d > 28
                    else "q"
                )
    g.rect(6, 9, 12, 9, "C")
    if plus:
        g.rect(9, 6, 9, 12, "C")
    return g.edge()


# A silver bevel and a stepped reflection on the lit face. Keep the right
# plane nearly black so the centre fold stays legible at laptop scale.
NOIR_COLOURS = {
    **BLACK_COLOURS,
    "H": "D5CCD7",
    "P": "847F90",
    "M": "45404B",
    "F": "32303A",
    "D": "0B0B10",
    "B": "000000",
    "L": "51505F",
    "X": "1A1923",
    "Z": "757481",
    "i": "53505F",
    "j": "19181F",
    "u": "46434F",
    "m": "726D7E",
    "w": "393644",
}


def noir(grid, size):
    # Map the six facets of the Dusk drawing without changing its silhouette.
    tones = {"C": "H", "p": "P", "h": "M", "r": "F", "s": "D", "S": "B"}
    result = Grid()
    for (x, y), c in grid.items():
        u, v = round(x * 24 / size) - 2, round(y * 24 / size) - 2
        band = u + v
        shade = tones.get(c, c)
        if c == "r":
            if band < 9:
                shade = "L"
            if band in (7, 10):
                shade = "Z"
            if band > 19 or (band == 19 and u % 2):
                shade = "X"
        elif c == "s" and 10 <= band <= 16:
            shade = "X"
        elif c == "p" and u == v and v in (5, 6):
            shade = "H"
        elif c == "h" and u + 1 == v and v > 9:
            shade = "F"
        result[x, y] = shade
    return result


def pointer(variant, size=24, small=False):
    if variant == "voxel":
        return north(size, small)
    grid = kite(size, small)
    return noir(grid, size) if variant == "noir" else grid


def palette(variant):
    return {"dusk": COLOURS, "voxel": BLACK_COLOURS, "noir": NOIR_COLOURS}[variant]


def family(variant):
    black = variant != "dusk"

    def arrow(small=False):
        return pointer(variant, small=small)

    shapes = {}

    def add(name, g, x=12, y=12):
        frames = g if isinstance(g, list) else [g]
        for frame in frames:
            assert all(0 <= x < 24 and 0 <= y < 24 for x, y in frame), name
        shapes[name] = (frames, (x, y))

    add("left_ptr", arrow(), 2, 2)
    add("right_ptr", arrow().flip(), 21, 2)
    add(
        "center_ptr",
        Grid()
        .art(
            7,
            2,
            """
    ....CC....
    ....pr....
    ...pprs...
    ...prrs...
    ..pprrss..
    ..prrrss..
    .pprrrsss.
    .prrrrsss.
    pprrrrssss
    prrrrrsssS
    .rrrrsssS.
    .rrrrsssS.
    ..rrrssS..
    ..rrrssS..
    ...rrsS...
    ...rsSS...
    ....sS....
    """,
        )
        .edge(),
        12,
        2,
    )
    for kind in ["pointer", "grab", "grabbing"]:
        add(
            kind,
            hand(kind),
            9 if kind == "pointer" else 12,
            2 if kind == "pointer" else 12,
        )
    add("text", text())
    add("vertical-text", text().turn())
    add("wait", [Grid().stamp(2, 2, spinner(False, i)) for i in range(12)])

    def tagged(badge, x=12, y=12):
        return arrow(small=True).stamp(x, y, badge)

    add("progress", [tagged(spinner(True, i), 13, 13) for i in range(12)], 2, 2)
    add("not-allowed", Grid().stamp(2, 2, ban()))
    add("no-drop", tagged(ban(True)), 2, 2)
    for name, symbol in [
        ("context-menu", "menu"),
        ("help", "help"),
        ("copy", "copy"),
        ("alias", "alias"),
    ]:
        add(name, tagged(badge(symbol, "k" if black else "#")), 2, 2)
    for k, name in enumerate(["n", "e", "s", "w"]):
        g = Grid().rect(4, 3, 19, 4, "C").rect(4, 4, 19, 4, "u").edge()
        g.stamp(
            8,
            7,
            Grid()
            .art(
                0,
                0,
                "...pp...\n..prrr..\n.prrrrs.\nprrrrrrs\n.rrrrrs.\n.rrrrrs.\n..rrrs..\n..rrrs..\n...rs...\n...rs...",
            )
            .edge(),
        )
        add(name + "-resize", g.turn(k), *[(12, 4), (20, 12), (12, 20), (4, 12)][k])
        g = Grid().rect(4, 4, 15, 5, "C").rect(4, 4, 5, 15, "C").edge()
        g.stamp(
            8,
            8,
            Grid()
            .art(
                0,
                0,
                "ppp......\nprrrr....\nprrrrrr..\n.rrrrrrrs\n.rrrrrrs.\n..rrrrs..\n..rrrs...\n...rs....\n...s.....",
            )
            .edge(),
        )
        add(
            ["nw", "ne", "se", "sw"][k] + "-resize",
            g.turn(k),
            *[(4, 4), (20, 4), (20, 20), (4, 20)][k],
        )
    for k, style in enumerate(["arrow", "diagonal"]):
        g = axis(style)
        g.update(g.turn(2))
        g.update(hub())
        for turn in (0, 1):
            add((("ns", "ew"), ("nwse", "nesw"))[k][turn] + "-resize", g.turn(turn))
    g = Grid()
    for t in range(4):
        g.update(axis("move").turn(t))
    g.update(hub())
    add("move", g)
    g = Grid().rect(3, 11, 20, 12, "r").rect(3, 11, 20, 11, "p").edge()
    g.update(axis("arrow"))
    g.update(axis("arrow").turn(2))
    add("row-resize", g)
    add("col-resize", g.turn())
    for name in ("crosshair", "cell"):
        g = Grid()
        for t in range(4):
            g.update(
                Grid().rect(11, 2, 12, 8 if name == "crosshair" else 11, "C").turn(t)
            )
        if name == "cell":
            g.rect(10, 10, 13, 13, "l")
        else:
            g.rect(11, 11, 12, 12, "r")
        add(name, g.edge())
    add("zoom-in", zoom(True), 9, 9)
    add("zoom-out", zoom(False), 9, 9)
    g = Grid()
    for i in range(14):
        g.rect(4 + i, 4 + i, 6 + i, 6 + i, "p").rect(17 - i, 4 + i, 19 - i, 6 + i, "r")
    add("X_cursor", g.edge())
    if black:
        # Keep coloured status and action badges legible against the dark pointer.
        for name, (frames, _) in shapes.items():
            if name in (
                "wait",
                "progress",
                "copy",
                "help",
                "alias",
                "context-menu",
                "not-allowed",
                "no-drop",
                "zoom-in",
                "zoom-out",
            ):
                continue
            for frame in frames:
                for pos, c in frame.items():
                    if c in "CWrpsSh":
                        frame[pos] = {
                            "C": "i",
                            "W": "k",
                            "r": "k",
                            "p": "w",
                            "s": "j",
                            "S": "i",
                            "h": "c",
                        }[c]
        if variant == "voxel":
            g = Grid()
            for y in range(20):
                half = round(0.45 * y)
                for x in range(-half, half + 1):
                    if y <= 14 + abs(x) * 0.58:
                        g[12 + x, 2 + y] = "j" if x < 0 else "k"
            add("center_ptr", g.edge(), 12, 2)
    return shapes
