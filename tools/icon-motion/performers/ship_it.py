"""Nightliner at cruising speed, with a pair of pink plasma jets."""
from math import pi, sin
from PIL import Image, ImageColor

ITEMS = [('ShipIt', 'Ship it!')]

# Brass ribs, twilight cloth, lilac fins and the Web emblem.
INK = {
    'k': '#1B1524', 't': '#291B44', 's': '#402357', 'b': '#61338D',
    'v': '#9063D4', 'l': '#BD93F9', 'e': '#DECAFF', 'w': '#FFF7D9',
    'g': '#FFD866', 'o': '#FC9867', 'r': '#B86146', 'm': '#762E55',
    'c': '#78DCE8', 'd': '#C7FFEF', 'p': '#FF79C6', 'h': '#FFBCDF',
    'f': '#DD427F',
}
COLOURS = {key: ImageColor.getcolor(hexcode, 'RGBA') for key, hexcode in INK.items()}

# Rows start at y=4. Leave the rigging open to the background.
SHIP = (
    '.kkk........kkkkkkkkkkk.........',
    '.kwekkkk..kkgweeeeeelggkk.......',
    '..keleekkkewgvvvvbvvvbglvkk.....',
    '...kelckwevgbbbbbcbbbbbogvlk....',
    '...kvvkwevgbsssscwcssssbogvvk...',
    '....kvkelvgswsssscssssesoelvk...',
    '....kkvlvbgseeessssseeesovlvbk..',
    '...kkgelsbdssleessseelssdsllogk.',
    '...kkovlsbcttvelltllevttctvlogk.',
    '....kkbvbsottttvlelvttttotvbsk..',
    '...kllkvvboottttvlvttttobvvbk...',
    '...kevkblvboottttvttttobvbbsk...',
    '..kelvbksbbbottttpttttobbssk....',
    '.kelvkk.kkbsrotthpfttorsbkk.....',
    '.klkk....krkkrtttptttrkkok......',
    '.kk......kgk..kkkkkkk..kgk......',
    '.........krk...........krk..kkk.',
    '........kkggggggggggggggkkkgok..',
    '......kkogvlllvvvbbbbbbvbogok...',
    '......kogkkgkkkgkkkgkkkgkkokk...',
    '......kmokgwgkgwgkgwgkgwgok.....',
    '......krgkowokowokowokowork.....',
    '......krokkkkkkkkkkkkkkmkk......',
    '.......kkgggggggggggggork.......',
    '.........kkmmmmmmmmmmmkk........',
    '...........kkkkkkkkkkk..........',
)


def draw(name, seconds):
    t = seconds % 4
    image = Image.new('RGBA', (32, 32))
    lift = round(1.45 * sin(pi * t))

    def put(x, y, key):
        image.putpixel((x, y - lift), COLOURS[key])

    for y, row in enumerate(SHIP, 4):
        for x, key in enumerate(row):
            if key != '.':
                put(x, y, key)

    # Offset the burners so the tips never disappear at the same time.
    flicker = (4, 3, 4, 5, 4, 3, 2, 3)
    for engine, y in enumerate((23, 27)):
        length = flicker[(int(t * 16) + engine * 3) % len(flicker)]
        for dx in range(1, length + 1):
            put(7 - dx, y, 'w' if dx == 1 else 'h' if dx == 2 else 'p')
        for dy in (-1, 1):
            put(5, y + dy, 'f')
            put(6, y + dy, 'k')

    # A warm light travels through four cabin windows before the star glints.
    for i, x in enumerate((11, 15, 19, 23)):
        if 0.12 < t - i * 0.2 < 0.44:
            put(x, 23, 'w')
            put(x - 1, 24, 'w')
            put(x + 1, 24, 'w')
    if 1.28 < t < 1.6:
        for x, y in ((16, 8), (18, 8), (17, 7), (17, 9)):
            put(x, y, 'd')
        if 1.36 < t < 1.52:
            put(17, 6, 'c')
            put(17, 10, 'c')
    return image
