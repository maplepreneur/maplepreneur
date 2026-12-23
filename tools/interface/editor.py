"""Small file, typesetting and developer controls for Maplepreneur."""
from grid import *


def tile(name, motif):
    """Stamp a twelve-cell drawing inside the common rim and safety margin."""
    rows = motif.split()
    assert len(rows) <= 12 and all(len(row) == 12 for row in rows), (name, rows)
    a = Icon(name)
    a.stamp(2, 2, rows)
    return a


# Editing and files
tile("UiPencil", """
.........rr.
........rrhr
.......skrrr
......ysskrr
.....yyyssk.
....yyoyys..
...yyoyyy...
..yyoyyy....
.kyoyyy.....
.wwkyy......
.aaak.......
saa.........
""")
tile("UiEraser", """
.......rr...
......rrrr..
.....rrrrrr.
....rrrrrrrr
...krrrrrrrr
..vvkrrrrrr.
.vvvvkrrrr..
wvvvvvkrr...
wwvvvvvk....
.wwvvvv.....
..wwvv...ss.
...ww..sssss
""")
tile("UiScissors", """
.ss......ss.
.sss....sss.
..sss..sss..
...ssssss...
....ssss....
.....yy.....
....ssss....
.rrrssssrrr.
rr.rr..rr.rr
r...r..r...r
rr.rr..rr.rr
.rrr....rrr.
""")
tile("UiCopy", """
vvvvvvvv....
vvvvvvvv....
vvkkkkkkkkk.
vvkwwwwwwwww
vvkwwwwwwwww
vvkwwbbbbwww
vvkwwwwwwwww
vvkwwbbbbwww
vvkwwwwwwwww
..kwwbbbwwww
...wwwwwwwww
....wwwwwww.
""")
tile("UiPaste", """
....yyyy....
.ooyyyyyyoo.
.ooyyyyyyoo.
.okkkkkkkko.
.okwwwwwwko.
.okwcccwwko.
.okwwwwwwko.
.okwccwwwko.
.okwwwwwwko.
.okwccccwko.
.okwwwwwwko.
.oooooooooo.
""")
tile("UiSave", """
vvwwwwwwwv..
vvwwwwkkwvv.
vvwwwwkkwvvv
vvwwwwwwwvvv
vvkkkkkkkkvv
vvvvvvvvvvvv
vvvvvvvvvvvv
vvkkkkkkkkvv
vvwccccccwvv
vvwwwwwwwwvv
vvwwwwwwwwvv
vvwwwwwwwwvv
""")
tile("UiTrash", """
....rrrr....
....rkkr....
rrrrrrrrrrrr
rrrrrrrrrrrr
.kkkkkkkkkk.
.rrrrrrrrrr.
.rrkrrrrkrr.
.rrkrrrrkrr.
.rrkrrrrkrr.
.rrkrrrrkrr.
.rrrrrrrrrr.
..rrrrrrrr..
""")
tile("UiArchive", """
............
yyyyyyyyyyyy
yyyyyyyyyyyy
yyyyyyyyyyyy
.kkkkkkkkkk.
.oooooooooo.
.ookkkkkkoo.
.ookwwwwkoo.
.ookkkkkkoo.
.oooooooooo.
.oooooooooo.
............
""")


def paper(name):
    a = Icon(name)
    a.poly([(3, 2), (9, 2), (12, 5), (12, 13), (3, 13)], "w")
    a.line([(9, 2), (9, 5), (12, 5)], "k")
    a.poly([(10, 3), (10, 4), (11, 4)], "c")
    return a


a = paper("UiFile")
a.rect(5, 7, 10, 7, "b")
a.rect(5, 9, 10, 9, "b")
a.rect(5, 11, 8, 11, "b")


def add_badge(a):
    a.stamp(7, 7, [
        '  kkkk ',
        '  kggk ',
        'kkkggkk',
        'kgggggg',
        'kgggggg',
        'kkkgg  ',
        '  kgg  ',
    ])


a = paper("UiFilePlus")
a.rect(5, 6, 7, 6, "b")
a.rect(5, 8, 6, 8, "b")
add_badge(a)


def folder(name):
    a = Icon(name)
    a.rect(2, 3, 6, 6, "o")
    a.rect(2, 5, 13, 12, "o")
    a.rect(8, 5, 12, 5, "c")
    a.line([(2, 6), (7, 6), (8, 7), (13, 7)], "k")
    a.poly([(2, 7), (7, 7), (8, 8), (13, 8), (13, 12), (2, 12)], "y")
    return a


folder("UiFolder")
add_badge(folder("UiFolderPlus"))

tile("UiPaperclip", """
...cccc.....
..cccccc....
..cc..cc....
..cc..cc....
..cc..cc.cc.
..cc..cc.cc.
..cc..cc.cc.
..cc..cc.cc.
..cc.....cc.
..cc.....cc.
...ccccccc..
....ccccc...
""")
tile("UiLink", """
.......cccc.
......cccccc
.....cc...cc
....cc....cc
....c..yy.cc
......yy.cc.
.gg..yy.....
gg..yy..g...
gg.....gg...
gg....gg....
ggggggg.....
.ggggg......
""")
tile("UiUnlink", """
..rr...cccc.
r.rr..cccccc
rr...ccc..cc
......c...cc
rr.......ccc
........ccc.
.ggg........
ggg.......rr
gg...g......
gg..ggg...rr
gggggg..rr.r
.gggg...rr..
""")
tile("UiPrint", """
..wwwwwwww..
..wwwwwwww..
..wwwwwwww..
.kkkkkkkkkk.
vvvvvvvvvvvv
vvvvvvvvvggv
vvvvvvvvvggv
vvkkkkkkkkvv
vvwwwwwwwwvv
..wwkkkkww..
..wwwwwwww..
..wwwwwwww..
""")


# Type and layout
tile("UiBold", """
............
.vvvvvvvv...
.vvvvvvvvv..
..vvv...vvv.
..vvv...vvv.
..vvvvvvvv..
..vvvvvvvv..
..vvv...vvv.
..vvv...vvv.
.vvvvvvvvv..
.vvvvvvvv...
............
""")
tile("UiItalic", """
............
.....vvvvvv.
.....vvvvvv.
.......vv...
......vvv...
......vv....
.....vv.....
....vvv.....
....vv......
.vvvvvv.....
.vvvvvv.....
............
""")
tile("UiUnderline", """
.vv......vv.
.vv......vv.
.vv......vv.
.vv......vv.
.vv......vv.
.vv......vv.
.vvv....vvv.
..vvvvvvvv..
...vvvvvv...
............
yyyyyyyyyyyy
yyyyyyyyyyyy
""")
tile("UiStrikethrough", """
...vvvvvv...
..vvvvvvvv..
..vv.....v..
..vvv.......
...vvv......
rrrrrrrrrrrr
rrrrrrrrrrrr
......vvv...
.......vvv..
..v.....vv..
..vvvvvvvv..
...vvvvvv...
""")
tile("UiHeading", """
............
vvvv....vvvv
vvvv....vvvv
.vv......vv.
.vv......vv.
.vvvvvvvvvv.
.vvvvvvvvvv.
.vv......vv.
.vv......vv.
vvvv....vvvv
vvvv....vvvv
............
""")


def aligned(name, side):
    a = Icon(name)
    for j, width in enumerate((12, 8, 12, 8)):
        if side == "both":
            width = 12
        x = 2 + {"left": 0, "center": (12 - width) // 2,
                 "right": 12 - width, "both": 0}[side]
        a.rect(x, 2 + 3*j, x + width - 1, 3 + 3*j, "c")


aligned("UiAlignLeft", "left")
aligned("UiAlignCenter", "center")
aligned("UiAlignRight", "right")
aligned("UiJustify", "both")


def list_rows(name, ordered):
    a = Icon(name)
    if ordered:
        a.stamp(2, 2, [
            " y ", "yy ", " y ", " y ", "yyy", "   ",
            "yyy", "  y", "yyy", "y  ", "yyy",
        ])
        for y in (3, 9):
            a.rect(6, y, 13, y+1, "c")
    else:
        for j, width in enumerate((8, 7, 8)):
            a.rect(6, 3 + j*4, 5 + width, 4 + j*4, "c")
        for j in range(3):
            a.rect(2, 3 + j*4, 3, 4 + j*4, "y")


list_rows("UiList", False)
list_rows("UiListOrdered", True)


def indent(name, reverse):
    a = Icon(name)
    for y in (2, 11):
        a.rect(2, y, 13, y+1, "c")
    for y in (5, 8):
        a.rect(8, y, 13, y+1, "c")
    arrow = ["y   ", "yy  ", "yyy ", "yyyy", "yyy ", "yy  ", "y   "]
    a.stamp(2, 4, [row[::-1] if reverse else row for row in arrow])


indent("UiIndent", False)
indent("UiOutdent", True)


def panes(name, splits, table=False):
    a = Icon(name)
    a.rect(2, 3, 13, 12, "w")
    a.rect(2, 3, 13, 4, "c")
    a.rect(2, 5, 13, 5, "k")
    for x in splits:
        a.rect(x, 6, x, 12, "k")
    if table:
        a.rect(2, 9, 13, 9, "k")
        a.rect(2, 6, 4, 8, "y")
    elif len(splits)==1:
        a.rect(2, 6, 5, 12, "v")
        a.rect(7, 7, 11, 7, "s")
        a.rect(7, 9, 10, 9, "s")
    else:
        a.rect(6, 6, 8, 12, "v")


panes("UiTable", (5, 9), True)
panes("UiColumns", (5, 9))
panes("UiSidebar", (6,))


# Building and sharing
tile("UiCode", """
.......oo...
.......oo...
......oo....
..cc.oo.cc..
.cc..oo..cc.
cc...oo...cc
cc...oo...cc
.cc..oo..cc.
..cc.oo.cc..
....oo......
...oo.......
...oo.......
""")
tile("UiBraces", """
..vvv..vvv..
.vvvv..vvvv.
.vv......vv.
.vv......vv.
.vv......vv.
vv........vv
vv........vv
.vv......vv.
.vv......vv.
.vv......vv.
.vvvv..vvvv.
..vvv..vvv..
""")
tile("UiTerminal", """
............
vvvvvvvvvvvv
vyyyyvvvvvvv
vkkkkkkkkkkv
vkggkkkkkkkv
vkkggkkkkkkv
vkkkggkkkkkv
vkkggkkkkkkv
vkggkkcccckv
vkkkkkkkkkkv
vvvvvvvvvvvv
............
""")


def node(a, x, y, c):
    a.oval(x, y, x+3, y+3, c)
    a.rect(x+1, y+1, x+2, y+2, "k")


a = Icon("UiBranch")
a.rect(3, 4, 4, 11, "v")
a.line([(4,10),(6,8),(10,8),(12,6),(12,4)], "c", 2)
node(a, 2, 2, "v")
node(a, 2, 10, "v")
node(a, 10, 2, "c")

a = Icon("UiMerge")
a.rect(3, 4, 4, 11, "v")
a.line([(4,5),(9,5),(12,8),(12,11)], "g", 2)
node(a, 2, 2, "v")
node(a, 2, 10, "v")
node(a, 10, 10, "g")

a = Icon("UiCommit")
a.rect(2, 7, 13, 8, "v")
a.oval(4, 4, 11, 11, "g")
a.oval(6, 6, 9, 9, ".")

a = Icon("UiPullRequest")
a.rect(3, 4, 4, 11, "v")
a.stamp(6, 2, """
  g
 gg
gggggg
ggggggg
 gg  gg
  g  gg
     gg
     gg
""")
node(a, 2, 2, "v")
node(a, 2, 10, "v")
node(a, 10, 10, "g")

tile("UiDatabase", """
...cccccc...
.cccccccccc.
.cccccccccc.
.bkcccccckb.
.bbkkkkkkbb.
.bbbbbbbbyb.
.bbbbbbbbbb.
.vkbbbbbbkv.
.vvkkkkkkvv.
.vvvvvvvvyv.
.vvvvvvvvvv.
...vvvvvv...
""")
tile("UiServer", """
.ssssssssss.
sssssssssggs
skkkkkkssggs
ssssssssssss
kkkkkkkkkkkk
sssssssssyys
skkkkkkssyys
ssssssssssss
kkkkkkkkkkkk
sssssssssggs
skkkkkkssggs
.ssssssssss.
""")
cloud = """
............
....cccc....
...cccccc...
...cccccc...
..cccccccc..
.cccccccccc.
cccccccccccc
cccccccccccc
cccccccccccc
.cccccccccc.
............
............
"""
tile("UiCloud", cloud)
a = tile("UiCloudUpload", cloud)
a.stamp(4, 5, [
    "   kk   ",
    "  kyyk  ",
    " kyyyyk ",
    "kyyyyyyk",
    "kkkyykkk",
    "  kyyk  ",
    "  kyyk  ",
    "  kyyk  ",
    "  kyyk  ",
])
a = tile("UiCloudDownload", cloud)
a.stamp(4, 5, [
    "  kkkk  ",
    "  kggk  ",
    "  kggk  ",
    "  kggk  ",
    "  kggk  ",
    "kkkggkkk",
    "kggggggk",
    " kggggk ",
    "  kggk  ",
])

a = Icon("UiShare")
a.line([(11,3), (4,7), (11,12)], "c", 2)
for x, y, color in ((2, 5, "y"), (9, 2, "c"), (9, 9, "c")):
    a.oval(x, y, x + 4, y + 4, color)

tile("UiQrCode", """
ccccc.hccccc
c...c..c...c
c.h.c.hc.h.c
c...c..c...c
ccccc.hccccc
......h.....
hh.hh.hh..hh
ccccc...hh..
c...c.h.hhhh
c.h.c.hhh..h
c...c...hh..
ccccc.h..hhh
""")
tile("UiImage", """
............
wwwwwwwwwwww
wccccccccccw
wcccyycccccw
wcccyyccggcw
wccccccggggw
wcggccgggggw
wggggggggggw
wggggggggggw
wggggggggggw
wwwwwwwwwwww
............
""")
tile("UiCamera", """
............
....ssss....
...ssssss...
ssssssssssss
svvvkkkkvvys
svvkcccckvvs
svvkcibbkvvs
svvkcbbbkvvs
svvvkkkkvvvs
svvvvvvvvvvs
ssssssssssss
............
""")


# OpenCode Desktop. Keep the title bar and the violet pane from UiSidebar.
for name in ("UiPanelRight", "UiPanelBottom"):
    a = Icon(name)
    a.rect(2, 3, 13, 12, "w")
    a.rect(2, 3, 13, 4, "c")
    a.rect(2, 5, 13, 5, "k")
    if name == "UiPanelRight":
        a.rect(9, 6, 9, 12, "k")
        a.rect(10, 6, 13, 12, "v")
        a.rect(3, 9, 6, 9, "s")
    else:
        a.rect(2, 9, 13, 9, "k")
        a.rect(2, 10, 13, 12, "v")
    a.rect(3, 7, 7, 7, "s")

tile("UiNewSession", """
.........rr.
ccccccc.rhrr
cc.....kkrrr
cc....kyykk.
cc...kyyyk..
cc..kyyyk.cc
cc..wyyk..cc
cc..aak...cc
cc........cc
cc........cc
cccccccccccc
cccccccccccc
""")
tile("UiExtensions", """
....yy......
...yyyy.....
....yy......
ggggggggg...
ggggggggg...
ggggggggg.g.
..gggggggggg
..gggggggggg
ggggggggg.g.
ggg..gggg...
gg....ggg...
ggg..gggg...
""")
tile("UiFileTree", """
yyy.........
yyyyyy......
yyyyyy......
yyyyyy......
.c....ccccc.
.cccckccccc.
.c....ccccc.
.c..........
.c..........
.c....vvvvv.
.cccckvvvvv.
......vvvvv.
""")
tile("UiWorktree", """
.vv.........
vkkv..yyy...
vkkv..yyyyyy
.vv...yyyyyy
.vv...yyyyyy
.vv.....c...
.vv....cc...
.vvccccc....
.vv.........
vkkv........
vkkv........
.vv.........
""")
