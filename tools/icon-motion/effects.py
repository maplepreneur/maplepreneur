"""Pixel movement and light cues from the Maplepreneur motion masters."""

import math

import numpy as np
import performers

seconds = 4
tau = math.tau
Y, X = np.mgrid[:32, :32]


def monogram(n):
    """Alternate letter tiles for the two app animations."""
    green = n == "Duolingo"
    colors = (
        ["1B1524", "175939", "298940", "4AB532", "58C700", "88E529", "B0F34D", "D7FF8B"]
        if green
        else ["1B1524", "272339", "36324E", "434168", "554C79", "706599", "9B91CA", "C4C4E5"]
    )
    cols = [list(bytes.fromhex(c)) + [255] for c in colors]
    tile = np.zeros((32, 32, 4), dtype=np.uint8)
    for y in range(1, 31):
        start = [8, 5, 4, 3, 2, 2, 2, 1][min(7, y - 1, 30 - y)]
        for x in range(start, 32 - start):
            d = min(x - start, 31 - start - x, y - 1, 30 - y)
            shade = 0 if not d else (4 if y < 20 else 3)
            if 0 < d < 3:
                shade = (7 if d == 1 else 6) if x + y < 28 else (1 if d == 1 else 2)
            elif d and x + y < 21:
                shade = 5
            tile[y, x] = cols[shade]
    glyph = [
        "        ",
        "     ###",
        "     ###",
        "     ###",
        "  ######",
        " #######",
        "###  ###",
        "###  ###",
        "###  ###",
        "###  ###",
        "###  ###",
        " #######",
        "  ##### ",
    ]
    if not green:
        glyph = [
            " ###  #  #",
            "#   # #  #",
            "#     #  #",
            "#  ## ####",
            "#   # #  #",
            "#   # #  #",
            " ###  #  #",
        ]
    z = 2
    pos = (16 - len(glyph[0]), 14 - len(glyph) if green else 15 - len(glyph))
    for ox, oy, fill in [
        (0, 2, cols[1]),
        (0, 1, [191, 203, 233, 255]),
        (0, 0, [255, 252, 242, 255]),
    ]:
        for j, line in enumerate(glyph):
            for i, c in enumerate(line):
                if c == "#":
                    x, y = pos[0] + ox + i * z, pos[1] + oy + j * z
                    tile[y : y + z, x : x + z] = fill
    return tile


def field_motion(n, art, a, t):
    if n in ("Duolingo", "GitHub"):
        a[:] = monogram(n)
    if n in ("Moose", "Beaver", "Dog") and abs(t - 2.68) < 0.095:
        eyes = {
            "Moose": [(11, 17, 2, 3, "B86146"), (20, 17, 2, 3, "B86146")],
            "Beaver": [(6, 11, 2, 3, "B86146"), (14, 11, 2, 3, "B86146")],
            "Dog": [(10, 12, 3, 4, "FFD866"), (20, 12, 3, 4, "FFBC64")],
        }
        for x, y, wd, ht, color in eyes[n]:
            a[y : y + ht, x : x + wd] = list(bytes.fromhex(color)) + [255]
            a[y + ht // 2, x : x + wd] = [27, 21, 36, 255]
    if n == "Bug" and abs(t - 2.65) < 0.09:
        for x in (12, 18):
            a[9, x : x + 2] = art[8, 15]
            a[10, x : x + 2] = [27, 21, 36, 255]
    if n == "Kali" and abs(t - 2.7) < 0.19:
        a[12, 25:27] = [255, 247, 217, 255]
    if n == "AmorFati":
        for y in range(10):
            a[y, 8:24] = np.roll(
                art[y, 8:24], round((10 - y) * 0.13 * math.sin(t * tau * 1.5 + 0.64 * y)), axis=0
            )
    if n == "ChefsKiss":
        a[8:20, 23:] = np.roll(art[8:20, 23:], -round(3 * math.sin(0.5 * math.pi * t) ** 4), axis=0)
    if n in ("Bread", "Skillet"):
        left, right = (5, 23) if n == "Bread" else (9, 21)
        for y in range(8):
            a[y, left:right] = np.roll(
                art[y, left:right], round((8 - y) * 0.22 * math.sin(math.pi * t - 0.58 * y)), axis=0
            )
    if n in ("Canada", "Quebec", "England", "Ottawa", "TorontoFlag"):
        # A crease travels through the fly of the flag. Keep the leaf intact.
        for x in range(2, 31):
            height = (x / 30) ** 1.1 * 1.45
            a[:, x] = np.roll(art[:, x], round(height * math.sin(t * math.pi - 0.21 * x)), axis=0)
    if n in (
        "CanadaGoose",
        "Loon",
        "Otter",
        "HighlandCastle",
        "IslandFerry",
        "TorontoSkyline",
        "TorontoSign",
    ):
        for y in range(
            {
                "CanadaGoose": 26,
                "Loon": 25,
                "Otter": 26,
                "HighlandCastle": 27,
                "IslandFerry": 27,
                "TorontoSkyline": 26,
                "TorontoSign": 24,
            }[n],
            30,
        ):
            line = art[y]
            cols = np.where(line[:, 3] > 0)[0]
            if len(cols) and cols.min() >= 2 and cols.max() <= 29:
                a[y] = np.roll(line, round(math.sin(t * math.pi - 0.46 * y)), axis=0)
    if n == "SnowyOwl" and abs(t - 2.8) < 0.14:
        for x in (7, 18):
            a[8:15, x : x + 7] = [255, 247, 217, 255]
            a[11, x + 1 : x + 6] = [27, 21, 36, 255]
            a[10, x] = a[10, x + 6] = [67, 65, 104, 255]
    if n == "Meditation":
        a[:9, 12:20] = np.roll(art[:9, 12:20], round(math.sin(t * math.pi)), axis=0)
    if n == "Evie" and abs(t - 2.68) < 0.095:
        for x, y in ((8, 13), (18, 11)):
            a[y : y + 5, x : x + 5] = [243, 173, 92, 255]
            a[y + 2, x : x + 5] = [69, 34, 57, 255]
            a[y + 2, x] = a[y + 2, x + 4] = [220, 142, 77, 255]
            a[y + 1, x] = a[y + 1, x + 4] = [69, 34, 57, 255]
    if n == "Kimi" and abs(t - 2.54) < 0.29:
        dot = (X >= 21) & (X <= 25) & (Y >= 5) & (Y <= 9) & (art[:, :, 2] > 200)
        a[dot] = [23, 23, 37, 255]
        a[np.roll(dot, -1, axis=0)] = art[dot]
    if n == "Cider":
        for y in range(1, 8):
            a[y, :17] = np.roll(art[y, :17], round(math.sin(math.pi * t - 0.58 * y)), axis=0)
    if n in ("Santa", "Elf", "ElfMaker", "Reindeer") and abs(t - 2.68) < 0.09:
        eyes = {
            "Santa": (9, 17, 16, "FFCB8C"),
            "Elf": (9, 18, 19, "FFCB8C"),
            "ElfMaker": (9, 18, 18, "B86146"),
            "Reindeer": (9, 17, 17, "ED9A57"),
        }
        left, right, y, tone = eyes[n]
        for x in (left, right):
            a[y : y + 3, x : x + 3] = list(bytes.fromhex(tone)) + [255]
            a[y + 1, x : x + 3] = [44, 26, 42, 255]
    if n in ("CNTower", "TorontoSkyline") and abs((t % 2) - 0.42) < 0.15:
        x = 16 if n == "CNTower" else 13
        a[2, x] = [255, 247, 217, 255]
    if n == "Nativity" and abs(t - 2.4) < 0.54:
        a[3:6, 15] = [255, 253, 248, 255]
        a[4, 14:17] = [255, 253, 248, 255]
        if abs(t - 2.4) < 0.24:
            a[4, 13:18] = [255, 247, 217, 255]
    if n == "Church" and 2 < t < 3.3:
        light = (X < 9) | (X > 22)
        light = light & (Y >= 22) & (Y < 26) & (art[:, :, 0] > 235) & (art[:, :, 2] < 175)
        a[light] = [255, 247, 217, 255]
    if n == "ChristmasTree":
        for j, (x, y) in enumerate(
            ((13, 8), (18, 12), (10, 16), (20, 18), (13, 21), (23, 21), (8, 23))
        ):
            shine = round(3 * max(0, math.cos(t * math.pi - j * 2.35)) ** 3) / 3
            a[y : y + 2, x : x + 2] = np.rint(
                art[y : y + 2, x : x + 2] * (1 - shine) + np.array([255, 243, 141, 255]) * shine
            )
    if n == "Florida":
        a[22:28, 2:17] = np.roll(art[22:28, 2:17], round(math.sin(math.pi * t)), axis=1)


def web_glint(art, t):
    """Sweep across the cyan star, flare, then leave a small trailing sparkle."""
    result = art.copy()
    star = (art[:, :, 1] > 200) & (X >= 12) & (X <= 19) & (Y <= 10)
    distance = abs(X + (Y - 6) * 0.5 - (9 + 14 * (t - 0.6)))
    result[star & (distance < 2)] = [190, 246, 255, 255]
    result[star & (distance < 1)] = [255, 255, 255, 255]
    pulse = max(0, 1 - abs(t - 1.08) / 0.32)
    if pulse:
        radius = round(6 * pulse)
        result[6, 15-radius:17+radius] = [204, 252, 255, 255]
        result[6-round(5*pulse):7+round(4*pulse), 15:17] = [255, 255, 255, 255]
    if 1.24 <= t < 1.76:
        radius = round(1.5 - 5 * abs(t - 1.48))
        result[3, 21-radius:22+radius] = [116, 217, 246, 255]
        result[3-radius:4+radius, 21] = [255, 255, 255, 255]
    return result


def badge_glint(art, t):
    """Light the two studs in sequence and flash the star inside the crest."""
    result = art.copy()
    t %= seconds
    for x, moment in ((4, 0.72), (26, 1.68)):
        if abs(t - moment) < 0.2:
            result[15:17, x:x+2] = [255, 247, 217, 255]
    flare = max(0, 1 - abs(t - 1.20) / 0.40)
    if flare:
        radius = round(4 * flare)
        result[9, 15-radius:17+radius] = [190, 246, 255, 255]
        result[9-radius:10+radius, 15:17] = [255, 255, 255, 255]
    if 2.72 <= t < 3.08:
        result[21, (7, 24)] = [255, 247, 217, 255]
        result[22, 15:17] = [255, 179, 178, 255]
    return result


# Six in-flight wing poses and an extended glide, drawn from the left rim
# to the centre line. Mirror each half across the spine. Dots reveal the sky.
CLOUD_WINGS = (
    (
        "eeikkoooossd", "ook..koooosd", "ok....koooos", "ok.....koooo",
        "vok.....kooo", "vook.....koo", "ovookk....ko", "vvveeek....k",
        "vvvvooek....", "uvvvooek....", "buvvvvvek.kk", "kkbuvvvvekee",
    ),
    (
        "eeioooooossd", "oooooooooosd", "okkkkkooooos", "k.....kkoooo",
        "k.......kkoo", "vk........ko", "ovk........k", "vvvkkkk.....",
        "vvvvooek....", "uvvvooeok.kk", "buvvvvveekee", "kkbuvvvveeee",
    ),
    (
        "eeioooooossd", "oooooooooosd", "ooooooooooos", "okkkkkkkoooo",
        "k.......kkoo", "k.........ko", "ok.........k", "vvkk........",
        "vvvvkkkk....", "uvvvooeok.kk", "buvvvvveekee", "kkbuvvvveeee",
    ),
    (
        "eeioooooossd", "oooooooooosd", "ooooooooooos", "oooooooooooo",
        "voookkkkkkoo", "vokk......ko", "ok.........k", "vk..........",
        "vk...kk.....", "uvk.koekk.kk", "buvkvvveekee", "kkbuvvvveeee",
    ),
    (
        "eeioooooossd", "oooooooooosd", "ooooooooooos", "oooooooooooo",
        "voooookkkkoo", "voookk....ko", "ovok.......k", "vvk.........",
        "vvk.........", "uvk..kkk....", "buvk.kvek.kk", "kkbukvvvekee",
    ),
    (
        "eeioooooossd", "oooooooooosd", "ooooooooooos", "ooookkkkoooo",
        "vook....kkoo", "vok.......ko", "ovk........k", "vvvk........",
        "vvvvk.......", "uvvvokkk....", "buvvvvvek.kk", "kkbuvvvvekee",
    ),
    (
        "eeioooooossd", "oooooooooosd", "okkkkkooooos", "k.....kkkooo",
        "k........koo", "vk........ko", "ovkkk......k", "vvveekk.....",
        "vvvvooek....", "uvvvooeok.kk", "buvvvvveekee", "kkbuvvvveeee",
    ),
)


def cloud_flight(art, t):
    """Three wingbeats lift the bat into a glide. End on the original silhouette."""
    t %= seconds
    if 0.16 <= t < 2.32:
        pose = (1, 1, 0, 2, 3, 4, 5, 5, 6, 6, 2, 0)[int((t - 0.16) / 0.06) % 12]
    elif 2.32 <= t < 3.68:
        pose = 2 if t < 2.44 or t >= 3.56 else 7
    else:
        pose = 0
    result = art.copy()
    if pose:
        palette = {
            "e": art[2, 15], "k": art[1, 15], "v": art[14, 4], "o": art[14, 14],
            "s": art[11, 14], "d": art[11, 15], "b": art[21, 6], "u": art[21, 7],
            "i": art[10, 6], ".": (0, 0, 0, 0),
        }
        half = [[palette[cell] for cell in row] for row in CLOUD_WINGS[pose - 1]]
        result[10:22, 4:16] = half
        result[10:22, 16:28] = result[10:22, 4:16][:, ::-1]
    phase = t / seconds
    if 0.03 <= phase < 0.32:
        # A quarter turn compresses the star. The diagonal poses on either
        # side keep the four points readable on a 32-pixel grid.
        diagonal = (0.055 <= phase < 0.12) or (0.21 <= phase < 0.285)
        small = 0.12 <= phase < 0.21
        rows = ((".#....#.", "..#..#..", "...##...", "..#..#..", ".#....#.") if diagonal else
                ("...##...", "..####..", "...##...") if small else
                ("...##...", "...##...", ".######.", "...##...", "...##..."))
        result[5:12, 11:21][np.all(art[5:12, 11:21] == art[5, 15], axis=2)] = art[4, 15]
        result[8, 15:17] = art[4, 15]
        top = 8 - len(rows) // 2
        for y, row in enumerate(rows, top):
            for x, pixel in enumerate(row, 12):
                if pixel == "#":
                    result[y, x] = [139, 233, 253, 255]
        result[8, 15:17] = [220, 247, 255, 255]
    if 0.12 <= phase < 0.85:
        result[:22] = result[1:23].copy()
        result[22] = 0
        result[22, 15:17] = art[22, 15:17]
    if 0.28 <= phase < 0.46:
        result[24:32] = art[23:31]
        result[23] = 0
        result[23, 15:17] = art[22, 15:17]
        if phase < 0.40:
            result[22] = 0
    return result


def sky_glint(art, t):
    """Let the dark star catch light, then carry the reflection down to the drop."""
    result = art.copy()
    t %= seconds
    pulse = max(0, 1 - abs(t - 1.12) / 0.48)
    if pulse:
        radius = round(3 * pulse)
        result[8, 15-radius:17+radius] = [139, 233, 253, 255]
        result[8-radius:9+radius, 15:17] = [255, 247, 217, 255]
    if 1.44 <= t < 2.24:
        x = 6 + int(10 * (t - 1.44) / 0.80)
        y = 13 + (x - 6) // 3
        result[y, (x, 31 - x)] = [255, 247, 217, 255]
    if 2.36 < t < 3.20:
        result[24:32] = art[23:31]
        result[23] = art[22]
        if 2.64 < t < 2.92:
            result[26:28, 14:16] = [255, 247, 217, 255]
    return result


def cli_glint(art, t):
    """Wake up, wink, bite, then let the ruby pendant fall and bounce."""
    a = art.copy()
    t %= seconds
    screen, rose, coral, cream = art[12, 15], art[12, 8], art[11, 7], art[5, 4]
    if 0.32 <= t < 0.92:
        pulse = 1 - abs(t - 0.62) / 0.30
        x, y = int(6 * pulse), int(5 * pulse)
        a[5, 15-x:17+x] = [190, 246, 255, 255]
        a[5-y:6+y, 15:17] = cream
        if pulse > 0.6:
            a[3, (12, 19)] = a[7, (12, 19)] = cream
    if 0.74 <= t < 1.52:
        a[12, 8:10] = a[12, 22:24] = coral
        a[12, 8] = a[12, 23] = cream
    if 0.98 <= t < 1.38:
        # Close only the right eye, into an upturned crescent.
        a[11:15, 19:25] = screen
        a[13, 19:25] = rose
        if 1.06 <= t < 1.30:
            a[12, (19, 24)] = coral
        else:
            a[12, 19:25] = rose
            a[14, 19:21] = art[14, 11]
    if 1.64 <= t < 2.16:
        # Lift the fangs, snap down, then settle back on the original row.
        y = 15 if t < 1.88 else 17 if t < 2.04 else 16
        a[15:20, 11:21] = screen
        a[y:y+3, 11:21] = art[16:19, 11:21]
        if t < 1.88:
            a[17:19, 13:19] = art[29, 16]
            a[18, 14:18] = rose
            a[19, 13:19] = cream
        elif t < 2.04:
            a[15, (8, 23)] = a[17, (9, 22)] = cream
    if 2.04 <= t < 2.96:
        # A one-pixel thread stretches, then breaks above the falling drop.
        a[23:] = 0
        if t < 2.48:
            offset = 1 if t < 2.24 else 2
            a[23+offset:32, 12:20] = art[24:33-offset, 12:20]
            if t < 2.32:
                a[23:24+offset, 15:17] = art[23, 15:17]
        elif t < 2.72:
            a[28:32, 11:21] = art[27:31, 11:21]
            a[28:30, 11:21] = art[27, 15]
            a[28, 12:16] = coral
            a[27, (9, 22)] = a[26, (10, 21)] = rose
        else:
            a[23:30] = art[24:31]
            a[23, 15:17] = art[23, 15:17]
    return a


# Half stars, mirrored with a half-turn. Dark rim, cyan face and cream core.
TIDEPOOL_STARS = (
    ("............", ".....dd.....", "....dccd....", "....dccd....", "...ddccdd...", "..ddccccdd.."),
    ("............", "............", ".....dd.....", "....dccd....", "...ddccdd...", "..dccccccd.."),
    ("............", "............", "......dd....", "..dddccd....", "..dccccd....", "...dcccdd..."),
    ("............", "............", "..dd....dd..", "..dccddccd..", "...dccccd...", "...dccccd..."),
    ("............", "............", "....dd......", "....dccddd..", "....dccccd..", "...ddcccd..."),
    ("............", ".....dd.....", "....dccd....", "....dccd....", "...ddccdd...", ".ddccwwccdd."),
    ("............", ".....dd.....", "....dccd....", "....dccd....", "..ddcwwcdd..", ".dccwwwwccd."),
    (".....dd.....", "....dccd....", "....dccd....", "...ddccdd...", ".ddccwwccdd.", "ddccwwwwccdd"),
)

# Time (centiseconds), three lateral shifts, three lifts, star pose, drip row, sparks.
TIDEPOOL_BEATS = (
    (0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
    (12, 0, 0, 0, 0, 0, 0, 1, 0, 0),
    (24, 0, 0, 0, 1, 0, 0, 2, 0, 0),
    (32, -1, 0, 0, 2, 0, 0, 3, 0, 0),
    (40, -2, 1, 0, 3, 1, 0, 4, 0, 0),
    (52, -2, 2, -1, 4, 2, 0, 2, 0, 0),
    (64, -1, 2, -1, 4, 2, 0, 3, 0, 0),
    (72, 0, 1, 0, 4, 2, 0, 4, 0, 0),
    (84, 1, 0, 0, 4, 1, 0, 5, 0, 0),
    (96, 2, -1, 1, 4, 1, 0, 6, 0, 0),
    (108, 2, -2, 1, 4, 1, 0, 7, 0, 1),
    (120, 1, -2, 0, 4, 0, 0, 6, 0, 2),
    (132, 0, -1, 0, 4, 0, 0, 5, 0, 0),
    (144, 0, 0, 0, 4, 0, 0, 1, 12, 0),
    (152, 0, 0, 0, 4, 0, 0, 2, 13, 0),
    (164, 0, 0, 0, 4, 0, 0, 3, 14, 0),
    (176, 0, 0, 0, 4, 0, 0, 4, 15, 0),
    (184, 0, 0, 0, 4, 0, 0, 5, 16, 0),
    (192, 0, 0, 0, 4, 0, 0, 1, 17, 0),
    (200, 0, 0, 0, 4, 0, 0, 1, 18, 0),
    (208, 0, 0, 0, 4, 1, 0, 5, 0, 3),
    (216, 0, 0, 0, 4, 2, 0, 6, 0, 4),
    (228, 0, 0, 0, 4, 3, 1, 7, 0, 5),
    (236, 0, 0, 0, 3, 2, 2, 6, 0, 6),
    (248, 0, 0, 0, 2, 1, 1, 5, 0, 7),
    (256, 0, 0, 0, 1, 0, 0, 1, 0, 8),
    (264, 0, 0, 0, 0, 0, 0, 0, 0, 9),
    (272, 0, 0, 0, 1, 0, 0, 1, 0, 10),
    (280, 1, 0, 0, 2, 0, 0, 2, 0, 0),
    (288, 1, -1, 0, 3, 1, 0, 3, 0, 0),
    (296, 1, -1, 1, 4, 2, 0, 4, 0, 0),
    (308, 0, -1, 1, 4, 2, 1, 5, 0, 0),
    (316, -1, 0, 0, 3, 2, 1, 6, 0, 0),
    (328, -1, 1, 0, 3, 1, 0, 7, 0, 1),
    (336, 0, 1, 0, 2, 0, 0, 6, 0, 2),
    (348, 0, 0, 0, 1, 0, 0, 5, 0, 0),
    (356, 0, 0, 0, 0, 0, 0, 1, 0, 0),
    (364, 0, 0, 0, 1, 0, 0, 5, 0, 0),
    (376, 0, 0, 0, 0, 0, 0, 0, 0, 0),
)


def tidepool_pulse(art, t):
    """Wind up the star, drop a bead into the stack and rebound one tier at a time."""
    tick = round(t % seconds * 100, 6)
    _, a, b, c, up, mid, low, star, drop, flash = next(
        beat for beat in reversed(TIDEPOOL_BEATS) if beat[0] <= tick
    )
    result = np.zeros_like(art)
    ink, cyan, white, pink = art[1, 15], art[7, 15], art[2, 15], art[28, 15]
    colors = {"d": art[6, 15], "c": cyan, "w": white}
    # Follow the curved seams, keeping the outer tips on the tier below.
    for y, x in zip(*np.nonzero(art[:, :, 3])):
        waist = y > 17 or (y == 17 and not 12 <= x < 20)
        base = y > 24 or (y == 24 and not 10 <= x < 22)
        if base:
            result[y - low, x + c] = art[y, x]
        elif waist:
            result[y - mid, x + b] = art[y, x]
        else:
            # Shorten the crown as it springs up so the tip never clips.
            if y in (5, 8, 11, 14)[:up]:
                continue
            dy = y - min(up, (y - 2) // 3 if y > 2 else 0)
            color = art[y, x]
            if star and color[0] in (55, 139):
                color = art[5, 15]
            result[dy, x + a] = color
    if star:
        half = TIDEPOOL_STARS[star]
        for j, row in enumerate(half + half[::-1]):
            for i, cell in enumerate(row if j < 6 else row[::-1]):
                if cell != ".":
                    result[5 - (up + 1) // 2 + j, 10 + a + i] = colors[cell]
    if drop:
        # The bead grows at the tip of the star, then breaks the waterline.
        for dy, w, color in [(-2, 1, ink), (-1, 2, ink), (0, 3, ink), (1, 3, ink),
                             (2, 2, ink), (-1, 1, pink), (0, 2, pink), (1, 2, pink)]:
            if drop + dy < 19:
                result[drop + dy, 16 - w : 16 + w] = color
        if drop < 18:
            result[drop, 15] = white
    if flash:
        # Paired glints and an impact ripple travel from the waist to the base.
        for x in (5, 26):
            if flash <= 2:
                y = 7 - flash
                result[y - 1 : y + 2, x] = cyan
                result[y, x - 1 : x + 2] = cyan
                result[y, x] = white
            else:
                i = flash - 3
                u = 11 - i if x == 5 else 20 + i
                v = (16, 14, 12, 11, 11, 12, 14, 16)[i]
                result[v : v + 2, u : u + 2] = pink if i < 5 else cyan
                result[v, u] = white
        if flash >= 3:
            d = np.abs(2 * X - 31)
            ripple = (np.abs(d - (flash - 3) * 4) < 4) & (result[:, :, 0] > 60)
            result[ripple & (Y >= 18 - mid) & (Y < 25 - low)] = cyan
            result[ripple & (Y >= 25 - low)] = white
    return result


def site_pulse(art, t):
    """Open the brackets, then lower the star and drop in two pixel steps."""
    tick = t % seconds / seconds
    spread = int(0.14 <= tick < 0.24)
    shine = int(0.08 <= tick < 0.28) + int(0.16 <= tick < 0.28)
    drip = int(0.295 <= tick < 0.56) + int(0.37 <= tick < 0.465)
    a = np.zeros_like(art)
    a[:, 1 - spread : 13 - spread] = art[:, 1:13]
    a[:, 19 + spread : 31 + spread] = art[:, 19:31]
    # The tip of each bracket shares a column with the outer rim of the star.
    a[7:10, 12-spread] = a[7:10, 19+spread] = art[1, 15]
    a[21:24, 12-spread] = a[21:24, 19+spread] = art[1, 15]
    if not spread:
        a[7:10, (12,19)] = 0
        a[22:24, (12,19)] = 0
    for top, bottom, dy in ((1,16,shine),(17,28,drip)):
        layer = art[top:bottom, 12:20].copy()
        if top == 17:
            layer[3:5, (0,7)] = 0
        block = a[top+dy:bottom+dy, 12:20]
        mask = layer[:, :, 3] > 0
        block[mask] = layer[mask]
    return a


def cloud_site_flight(art, t):
    """Keep the coral cursor fixed over the flapping bat, including the cutout."""
    # Reconstruct the hidden wing from the symmetric left side before moving it.
    source = art.copy()
    source[16:23, 18:] = art[16:23, :14][:, ::-1]
    a = cloud_flight(source, t)
    foreground = (Y >= 23) | ((Y >= 16) & (X >= 18) & (2 * (Y - 15) >= X - 18))
    a[foreground] = art[foreground]
    return a


def frame(n, art, t):
    if n == "VampiricSite":
        return site_pulse(art, t)
    if n == "VampiricCloudSite":
        return cloud_site_flight(art, t)
    if n == "Hemocortex":
        from keep import keep

        return keep(t)
    if n == "OriginalHemocortexSkim":
        from skim import skim

        return skim(t)
    if n == "OriginalHemocortexTidepool":
        return tidepool_pulse(art, t)
    if n == "OriginalVampiricCloudSky":
        return sky_glint(art, t)
    if n == "VampiricCloud":
        return cloud_flight(art, t)
    if n == "VampiricCLI":
        return cli_glint(art, t)
    if n in ("Vampiric", "OriginalVampiricTech"):
        return web_glint(art, t)
    if n == "VampiricTech":
        return badge_glint(art, t)
    if n in performers.NAMES:
        return performers.frame(n, t)
    t = t % seconds
    a = art.copy()
    field_motion(n, art, a, t)
    if n in ("Mug", "Coffee"):
        for y in range(7):
            a[y, :22] = np.roll(
                a[y, :22], round((7 - y) * 0.21 * math.sin(math.pi * t - 0.58 * y)), axis=0
            )
    if n == "Terminal" and t % 1 > 0.68:
        a[12:14, 14:18] = art[12, 18]
    if n == "Dots" and abs(t - 2.8) < 0.12:
        for x in (14, 20):
            a[15:20, x : x + 2] = art[16, 17]
            a[18, x - 1 : x + 2] = art[17, 14]
            if abs(t - 2.8) > 0.06:
                a[17, x : x + 2] = art[17, 14]
    if n == "McLaren":
        for sl, dt in [((slice(8, 13), slice(0, 14)), 0), ((slice(6, 11), slice(20, 32)), 0.16)]:
            a[sl] = np.roll(art[sl], int((t + dt) * 8) % 4 - 1, axis=1)
        for x in (9, 25):
            for i in range(4):
                r = i * tau / 4 - 4 * tau * t
                a[21 + round(math.sin(r) * 2), x + round(math.cos(r) * 2)] = art[7, 23]
    if n == "Campfire":
        for y in range(9):
            a[y] = np.roll(
                art[y], round((9 - y) * 0.16 * math.sin(t * tau * 1.5 + 0.51 * y)), axis=0
            )
    rgb = a[:, :, :3]
    active = (a[:, :, 3] > 0) & (rgb.max(axis=2) > 92)
    # A warm reflection moves through lit planes. Leave the outline intact.
    phase = (t - 0.62) / 1.18
    distance = abs(X + 0.49 * Y - (62 * phase - 8))
    shine = 0.46 * np.maximum(0, 1 - distance / 6.4) ** 1.45 + 0.09 * np.maximum(
        0, 1 - distance / 12
    )
    if n in (
        "Ruby",
        "Ethereum",
        "Bitcoin",
        "BitcoinStack",
        "BitcoinMark",
        "Sunglasses",
        "MapleSyrup",
        "ChefKnife",
        "Capsule",
        "SC2",
        "Crypto",
        "Obsidian",
        "Elixir",
        "Gemini",
        "Solana",
        "IcedCoffee",
    ):
        shine = np.maximum(
            shine,
            0.78
            * np.maximum(0, 1 - abs(X + 0.45 * Y - 21) / 3.2)
            * max(0, 1 - abs(t - 2.61) / 0.32),
        )
    if n in ("Campfire", "Rocket", "MTG"):
        region = {"Rocket": (X < 13) & (Y > 20), "Campfire": Y < 21, "MTG": Y < 25}[n]
        glow = (rgb[:, :, 0] > 185) & (rgb[:, :, 1] < 210) & region
        shine = np.maximum(shine, glow * (0.14 + 0.14 * np.sin(tau * t * 2 + 0.62 * Y + 0.3 * X)))
    if n in ("Radio", "Broadcast", "Headphones", "Cassette", "Microphone", "Mixer", "Vinyl"):
        bright = (rgb[:, :, 1] > 146) & (rgb[:, :, 0] < 183)
        shine = np.maximum(shine, bright * (0.12 + 0.12 * np.sin(tau * 2 * t + X * 0.62)))
    if n in ("BrainFM", "YouTubeMusic", "JetBrainsAir"):
        shine = np.maximum(
            shine, 0.28 * np.maximum(0, 1 - abs(X + 0.25 * Y - (t - 2.1) * 26) / 5.5)
        )
    if n in ("JetBrains", "RubyMine", "IntelliJ") and 2.15 < t < 3.45:
        # Sweep a caret along the underline, leaving the initials legible.
        y = 21 if n == "JetBrains" else 20
        x = (8 if n == "JetBrains" else 9) + round(6 * (t - 2.15) / 1.3)
        a[y : y + 2, x : x + 2] = [120, 220, 232, 255]
    if n in ("Idea", "WarningSign", "AmorFati", "StoicBust", "StoicScales", "Firefox", "OCSP"):
        gold = (rgb[:, :, 0] > 188) & (rgb[:, :, 1] > 108) & (rgb[:, :, 2] < 160)
        if n == "OCSP":
            gold = (rgb[:, :, 1] > 175) & (X >= 17) & (Y >= 17)
        shine = np.maximum(shine, 0.46 * max(0, 1 - abs(t - 2.65) / 0.53) * gold)
    if n in (
        "PremierLeague",
        "BibleLight",
        "OpenBible",
        "WoodenCross",
        "CelticCross",
        "Calvary",
        "PocketBible",
        "StudyBible",
        "FloralCross",
    ):
        gold = (rgb[:, :, 0] > 181) & (rgb[:, :, 1] > 114) & (rgb[:, :, 2] < 190)
        if n == "WoodenCross":
            gold = (Y >= 10) & (Y <= 11) & (((X >= 7) & (X <= 8)) | ((X >= 21) & (X <= 22)))
        if n == "PremierLeague":
            gold = gold & (Y < 8)
        if n == "Calvary":
            gold = (Y <= 18) & (rgb[:, :, 1] > 129)
        shine = np.maximum(shine, 0.52 * max(0, 1 - abs(t - 2.65) / 0.65) * gold)
    if n == "BubbleTea" and 1.9 < t < 3.7:
        for j, x in enumerate((10, 16, 13)):
            y = 21 - round(((t - 1.9 + j * 0.45) % 1.8) * 4.4)
            if art[y, x, 0] > 155:
                a[y, x] = [255, 248, 250, 255]
    if n in (
        "FolderDownloads",
        "GoogleTasks",
        "TaskList",
        "Cycle",
        "Bases",
        "Desktop",
        "FlashDrive",
        "Printer",
        "KeeperSave",
        "GoalieMask",
    ):
        bright = (rgb[:, :, 1] > 144) & (rgb[:, :, 0] < 190)
        shine = np.maximum(shine, bright * (0.16 + 0.16 * np.sin(tau * t + X * 0.41)))
    power = (np.rint(shine * 10.0) / 10.0) * active
    rgb[:] = np.rint(rgb + (np.array([255, 251, 224]) - rgb) * power[:, :, None]).clip(0, 255)
    # Small accents are timed after the main reflection.
    if n == "GrokBot":
        # The two slanted white capsules tuck in briefly.
        for xlo, xhi, ylo, yhi in [(13, 19, 9, 17), (20, 25, 6, 13)]:
            mask = (X >= xlo) & (X < xhi) & (Y >= ylo) & (Y < yhi) & (a[:, :, 0] > 175)
            if abs(t - 2.68) < 0.14:
                a[mask] = art[13, 12]
                bend = 1 if abs(t - 2.68) < 0.07 else 2
                a[mask & (abs(Y - ((ylo + yhi - 1) * 0.5)) <= bend - 0.4)] = art[10, 15]
    if n == "Shakepay" and min(abs(t - 2.45), abs(t - 2.73)) < 0.065:
        a[19:23, 13:19] = art[20:24, 13:19]
        a[22, 14:18] = art[19, 15]
    stars = {
        "Ruby": [(4, 4, 3)],
        "IcedCoffee": [(3, 14, 2), (28, 21, 2)],
        "Ethereum": [(5, 8, 2), (26, 24, 2)],
        "Peloton": [(5, 5, 3)],
        "MTG": [(27, 5, 3)],
    }
    stars.update(
        BitcoinMark=[(3, 4, 2), (27, 27, 3)],
        BitcoinStack=[(25, 5, 3)],
        MapleSyrup=[(5, 6, 2)],
        HearthstoneH=[(4, 3, 2)],
        StandMixer=[(28, 4, 2)],
        Bread=[(26, 6, 2)],
        Pie=[(3, 3, 2), (28, 3, 2)],
        ChefKnife=[(7, 10, 2), (23, 24, 2)],
        Skillet=[(5, 6, 2)],
        ChessCom=[(6, 8, 2)],
        League=[(27, 5, 2)],
        PalmTree=[(3, 18, 2)],
        Blizzard=[(11, 4, 2), (18, 27, 2)],
        Capsule=[(5, 6, 2)],
    )
    stars.update(
        SpursShield=[(27, 27, 2)],
        Football=[(6, 6, 2)],
        Flex=[(24, 5, 2)],
        Kettlebell=[(27, 7, 2)],
        Sceptres=[(7, 5, 2), (27, 27, 2)],
        CanadaGoose=[(21, 9, 2)],
        Loon=[(9, 9, 2)],
        Cardinal=[(24, 9, 2)],
    )
    stars.update(
        Stocking=[(5, 12, 2)],
        CandyCane=[(26, 7, 2)],
        Pumpkin=[(5, 5, 2)],
        FallLeaf=[(7, 5, 2)],
        Cider=[(27, 8, 2)],
        Scarf=[(28, 4, 2)],
        Tulip=[(26, 10, 2)],
        RainBoots=[(7, 4, 2)],
        Butterfly=[(26, 25, 2)],
        Watermelon=[(6, 9, 2)],
        IceCream=[(5, 6, 2), (25, 21, 2)],
        Sandcastle=[(6, 7, 2), (26, 7, 2)],
        Lemonade=[(27, 21, 2)],
    )
    stars.update(
        Avocado=[(6, 6, 2)],
        Taco=[(26, 6, 2)],
        Pizza=[(6, 23, 2)],
        Sushi=[(6, 5, 2)],
        Pancakes=[(26, 5, 2)],
        Strawberry=[(28, 3, 2)],
        Ramen=[(6, 5, 2)],
    )
    stars.update(
        Hatchbox=[(10, 4, 2)],
        Moonshot=[(26, 5, 2)],
        Frontenac=[(26, 8, 2)],
        OlympicStadium=[(6, 6, 2)],
    )
    stars.update(
        BigBen=[(5, 9, 2), (26, 13, 2)],
        Storytime=[(5, 8, 2), (21, 4, 2)],
        Blocks=[(5, 6, 2), (26, 10, 2)],
    )
    stars.update(Married=[(23, 5, 3), (6, 25, 2)], BullMarket=[(7, 8, 3)], BearMarket=[(22, 7, 3)])
    stars.update(
        Sleigh=[(23, 6, 2)],
        CNTower=[(6, 8, 2), (24, 21, 2)],
        TorontoSign=[(5, 7, 2), (24, 6, 2)],
        BethlehemStar=[(4, 3, 2), (27, 26, 2)],
        Cross=[(5, 5, 2), (26, 21, 2)],
        Prayer=[(5, 9, 2), (26, 9, 2)],
        Ichthys=[(23, 6, 2), (7, 26, 2)],
    )
    stars.update(AmorFati=[(3, 6, 2), (27, 8, 2)], Figma=[(22, 25, 2)], GreenCheck=[(8, 6, 2)])
    for j, (cx, cy, radius) in enumerate(stars.get(n, [])):
        size = max(0, 1 - abs(t - 2.68 - j * 0.51) / 0.46)
        if size:
            d = abs(X - cx) + abs(Y - cy)
            # Scale the glint in steps while retaining the dark rim.
            ring = radius - round(size * (radius - 1))
            a[(d > ring) & (d <= radius)] = 0
            if ring < radius:
                a[d == ring] = [27, 21, 36, 255]
    if n == "Crypto":
        for k, (x, y) in enumerate([(7, 12), (7, 14), (15, 22), (16, 22), (24, 14), (24, 12)]):
            if abs(t - 2.05 - k * 0.2) < 0.17:
                a[y - 1 : y + 2, x] = [255, 255, 233, 255]
    if n in ("Bitkey", "GrokBot", "WPT"):
        dark = (rgb[:, :, 0] < 86) & (rgb[:, :, 2] > 25) & (a[:, :, 3] != 0) & (rgb[:, :, 0] != 27)
        shimmer = np.maximum(0, 1 - distance / 6.5) * dark
        rgb[:] = np.rint(rgb + shimmer[:, :, None].round(1) * [23, 22, 37]).clip(0, 255)

    return a


def offset(n, t, s):
    if n in ("OriginalVampiricTech", "OriginalVampiricCloudSky"):
        return 0
    if n in ("Vampiric", "VampiricTech", "VampiricCLI", "VampiricCloud", "Hemocortex", "OriginalHemocortexSkim", "OriginalHemocortexTidepool", "VampiricSite", "VampiricCloudSite"):
        return 0
    if n in performers.NAMES:
        return 0
    return round(s * 0.029 * math.sin(math.pi * t)) + (-s // 32 if n == "Mug" else 0)
