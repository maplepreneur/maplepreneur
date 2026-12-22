"""Pocket maple and Toasty s'more. Transparent 32-pixel drawings with four-second loops."""
from math import cos, pi, sin
from PIL import Image, ImageDraw

ITEMS = [('MapleHandheld', 'Pocket maple'), ('ToastySmores', 'Toasty s’more')]

INK = '#1B1524'
CREAM = '#FFF7D9'
CORAL = '#FF6188'
PETAL = '#FFAF94'
BERRY = '#DC436D'
PLUM = '#682650'
GOLD = '#FFD866'


def shine(d, x, y, color, size):
    if size == 1:
        d.point((x, y), color)
    if size == 2:
        d.line((x-1, y, x+1, y), color)
        d.line((x, y-1, x, y+1), color)
        d.point((x, y), CREAM)


def handheld(im, t):
    # A chunky cartridge console with a sunlit left edge.
    d = ImageDraw.Draw(im)
    box, pt, line = d.rectangle, d.point, d.line
    lavender, lilac, rim, purple, shadow = '#AB9DF2', '#D7C7FF', '#8364BE', '#513D86', '#3C2D60'
    mint, blue, teal, deep = '#C7FFEF', '#78DCE8', '#34A4B8', '#246078'
    box((5, 2, 24, 29), INK)
    line((6, 30, 21, 30), INK)
    box((4, 3, 25, 28), INK)
    box((24, 4, 27, 26), INK)
    box((6, 29, 25, 29), INK)
    box((23, 27, 26, 27), INK)
    box((6, 3, 24, 28), purple)
    box((5, 4, 25, 27), purple)
    box((25, 5, 26, 25), purple)
    box((6, 3, 23, 28), rim)
    box((5, 4, 24, 26), rim)
    box((6, 3, 23, 26), lavender)
    box((5, 4, 24, 24), lavender)
    box((6, 25, 21, 27), lavender)
    line((5, 4, 5, 23), lilac)
    line((6, 3, 23, 3), lilac)
    line((6, 3, 13, 3), CREAM)
    line((5, 4, 5, 8), CREAM)
    line((25, 4, 25, 10), rim)
    line((6, 28, 19, 28), rim)
    line((6, 29, 19, 29), purple)
    line((6, 27, 11, 27), lilac)

    # Bezel and recessed display.
    box((7, 5, 22, 18), shadow)
    box((6, 6, 23, 17), shadow)
    line((7, 18, 21, 18), purple)
    line((7, 19, 21, 19), lilac)
    line((8, 5, 15, 5), purple)
    box((8, 6, 21, 17), blue)
    box((9, 7, 20, 15), mint)
    line((10, 16, 19, 16), mint)
    line((9, 7, 11, 7), CREAM)
    pt((9, 8), CREAM)
    line((23, 8, 23, 9), CORAL if t % 1 < .8 else BERRY)
    pt((23, 8), PETAL)

    # A parabolic jump for each tap. The tiny reflected pixels stay on the LCD.
    bounce = (t+.33) % 1
    high = round(2*(1 - 4*(bounce-.5)**2))
    x = 14 + round(sin(pi*t))
    y = 9 - high
    for row, run in enumerate([
        '     r     ',
        '  r prr r  ',
        '  rrpprbr  ',
        '  rrrrbbr  ',
        'prrprrrrrrb',
        ' rrrrbbbbbb',
        '  bbbbbbb  ',
        '     b     ',
    ]):
        for col, mark in enumerate(run):
            if mark != ' ':
                pt((x+col-5, y+row), {'b': BERRY, 'p': PETAL, 'r': CORAL}[mark])
    shine(d, 20 if x < 15 else 9, 9, CREAM, 2 if .26 < bounce < .65 else 1)
    if high >= 2:
        line((x-2, 16, x+2, 16), teal)
    elif high == 0:
        pt((x-4, 16), CREAM)
        pt((x+4, 16), CREAM)

    # D-pad, beveled buttons, slanted speaker vents.
    box((9, 20, 11, 26), shadow)
    box((7, 22, 13, 24), shadow)
    line((9, 20, 11, 20), deep)
    line((7, 22, 8, 22), teal)
    line((12, 22, 13, 22), teal)
    pt((10, 23), rim)
    pt((8 if t >= 2 else 12, 22), mint if bounce < .25 else blue)
    for i,(cx,cy) in enumerate([(17, 23), (21, 21)]):
        down = int(round(t+.33)%2 == i and (bounce < .12 or bounce > .90))
        box((cx-1, cy-2, cx+1, cy+2), PLUM)
        box((cx-2, cy-1, cx+2, cy+1), PLUM)
        box((cx-1, cy-2+down, cx+1, cy+1), BERRY)
        box((cx-2, cy-1+down, cx+1, cy), BERRY)
        box((cx-1, cy-1+down, cx+1, cy), CORAL)
        line((cx-1, cy-2+down, cx, cy-2+down), PETAL)
        pt((cx-1, cy-1+down), CREAM)
    pt((19, 22), lavender)
    for n in range(3):
        line((19+n*2, 26-n, 20+n*2, 27-n), purple)


def smores(im, t):
    d = ImageDraw.Draw(im)
    box, pt, line = d.rectangle, d.point, d.line
    vanilla, toast, tan = '#FFE4AE', '#FFB649', '#E08744'
    caramel, pecan, fudge, cocoa = '#B86146', '#7F3942', '#502637', '#3B2033'
    steam, light = '#AB9DF2', '#D7C7FF'
    # The lower biscuit, deep crumb and chocolate peeking out on the right.
    box((4, 22, 27, 27), INK)
    box((3, 23, 28, 26), INK)
    box((5, 27, 26, 28), INK)
    box((5, 24, 26, 27), caramel)
    box((4, 23, 27, 25), tan)
    line((5, 26, 23, 26), toast)
    line((6, 26, 10, 26), GOLD)
    line((5, 23, 26, 23), cocoa)
    line((7, 24, 24, 24), pecan)
    line((26, 24, 26, 26), caramel)
    for x in [7, 14, 15, 21, 25]:
        pt((x, 26), caramel)
    # Gently squish and spring back as the filling smiles.
    squash = round(.78*cos(pi*t))
    y = 12+squash
    box((4, y, 27, 22), INK)
    box((5, y, 26, 23), INK)
    box((3, y+2, 28, 20), INK)
    box((5, y+1, 26, 21), PETAL)
    box((6, y+1, 25, 22), vanilla)
    box((4, y+2, 27, 20), vanilla)
    box((5, y+1, 24, 20), CREAM)
    box((6, y+1, 22, 21), CREAM)
    box((24, y+1, 26, 15), PETAL)
    line((6, y+2, 23, y+2), vanilla)
    # Blush, blinking eyes and a tiny open-mouthed grin.
    eye = 17 + int(squash == 1)
    for x in [10, 20]:
        line((x-3 if x==10 else x+1, eye+2, x-1 if x==10 else x+3, eye+2), PETAL)
        if 1.52 < t < 1.69:
            line((x-1, eye+1, x+1, eye+1), INK)
        elif 2.64 < t < 3.42:
            pt((x-1, eye+1), INK)
            pt((x+1, eye+1), INK)
            pt((x, eye), INK)
        else:
            box((x-1, eye-1, x+1, eye+1), INK)
            pt((x-1, eye-1), CREAM)
            pt((x+1, eye+1), PLUM)
    pt((13, eye+1), INK)
    pt((17, eye+1), INK)
    line((14, eye+2, 16, eye+2), INK)
    if 2.62 < t < 3.46:
        box((14, eye+1, 16, eye+3), INK)
        line((14, eye+3, 15, eye+3), CORAL)

    # Hot chocolate, with small waves following the biscuit.
    box((3, y-1, 28, y+2), INK)
    box((4, y, 27, y+1), fudge)
    line((4, y, 26, y), pecan)
    for x,h in [(5,2),(11,0),(15,1),(24,2),(26,1)]:
        drip = y + 2 + h + int(h > 0 and sin((t+x)*pi) > .8)
        box((x-1, y+1, x+1, drip), cocoa)
        if h:
            pt((x, drip+1), cocoa)
        line((x-1, y+1, x-1, drip-1), pecan)
        pt((x, drip), fudge)
    # Graham cracker with a toasted edge, dimples and a score line.
    box((3, y-4, 28, y-1), INK)
    box((2, y-3, 29, y-2), INK)
    box((4, y-5, 27, y-2), INK)
    box((5, y-6, 26, y-3), INK)
    box((3, y-3, 28, y-2), caramel)
    box((4, y-4, 27, y-2), tan)
    box((5, y-4, 25, y-3), GOLD)
    line((6, y-5, 25, y-5), toast)
    line((6, y-5, 15, y-5), vanilla)
    line((4, y-3, 13, y-3), toast)
    line((5, y-4, 8, y-4), CREAM)
    for x in [10, 14, 18, 22]:
        pt((x, y-4), tan)
        pt((x, y-3), caramel)
    for x in [6, 12, 21, 24]:
        pt((x, y-2), tan)
    # Wisps rise out of phase and turn into little glints at the tips.
    for i,x in enumerate([9,16,22]):
        u = (t*.5+i*.33+.28)%1
        y0 = y - 7
        for j in range(5):
            if j > y0-1 or not 0 < u - .1*j < .52:
                continue
            xx = x + round(sin(2*pi*(u+.12*j)))
            pt((xx, y0-j), steam if j<2 or u>.72 else light)
            if j in (1,3):
                pt((xx+1, y0-j), CREAM)
    for x,y1,k in [(3,6,0),(28,4,1)]:
        u = (t+k+.32)%2
        shine(d, x, y1, GOLD if not k else CORAL,
              2 if .16<u<.54 else 1 if u<.86 else 0)


def draw(name, seconds):
    im = Image.new('RGBA', (32, 32))
    t = seconds % 4
    if name == 'MapleHandheld':
        handheld(im, t)
    elif name == 'ToastySmores':
        smores(im, t)
    else:
        raise KeyError(name)
    return im
