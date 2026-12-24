"""Native 16 px lab marks and model badges for the model selector.

Most designs use the 12-cell drawing area and the shared grid.Icon light
and contour. The Kimi expressions include their own contour and highlights.
"""
from grid import Icon
from catalog import MODEL_SHEETS

# Original pixel interpretations of each lab's symbol or a related object.
# The small model badges use the same palette, with a separate corner glyph.
MARKS = {
    "Alibaba": """
............
............
.oooo..oooo.
ooooo..ooooo
oo........oo
oo..yyyy..oo
oo..yyyy..oo
oo........oo
ooooo..ooooo
.oooo..oooo.
............
............
""",
    "Amazon": """
.....yy.....
...yyhhyy...
.yyyyhhyyyy.
oyyyhyyhyyyo
oooyyyyyyaaa
oooooyyaaaaa
oooooyyaaaaa
aooooyyaaaaa
.aaookkkkaa.
..aaaaaaaa..
...yyyyyy...
.....oo.....
""",
    "Anthropic": """
...oo..oo...
...oo..oo...
..oooo..oo..
..oooo..oo..
.oo..oo.oo..
.oo..oo..oo.
.oo..oo..oo.
ooyyyyoo.oo.
oooooooo..oo
oo....oo..oo
oo....oo..oo
aa....aa..aa
""",
    "DeepSeek": """
............
.........c.c
........cbbc
.........bb.
..bbbbbb.bb.
.bccbbbbbcb.
bbbwkbbbbbb.
bbbkbbbbbb..
bwwwwbbbb...
.bccccccbb..
..bbbbbb.b..
............
""",
    "Google": """
...rrrrrr...
..rrrrrrrr..
.rrr....rr..
.rr.........
yy..........
gg....bbbbbb
gg....bbbbbb
ggg......bbb
.gg......bb.
.ggg....bbb.
..ggggggbb..
...gggggg...
""",
    "Meituan": """
..yy....yy..
..yy...yyy..
..oyyyyyo...
.yyyyyyyy...
.yykyykyy...
.yyyyyyyy.yy
.wwkkkww..yy
..wwwww..yy.
...oooooyyy.
..yyyyyyoy..
..yy..yy....
.yyy..yyy...
""",
    "Meta": """
............
............
..bbb..ccc..
.bbbb.bcccc.
bb..bbb..cc.
bb..bbb...cc
bb..bbbb..cc
bb.bbb.bb.cc
.bbbb..bbcc.
.bbb....bc..
............
............
""",
    "MiniMax": """
............
............
...rr....cc.
..rrrr..cccc
..r.rr..c.cc
.rr..vv.v..c
.rr..vvvv..c
rr....vv...c
rr....vv...c
r...........
............
............
""",
    "Mistral": """
............
yyy......yyy
yyyy....yyyy
yyyyy..yyyyy
ooyyyyyyyyoo
oo.oooooo.oo
oo..oooo..oo
oo...oo...oo
rr........rr
rr........rr
rrr......rrr
............
""",
    "MoonshotAI": """
....www..yy.
..wwwwwwwyy.
.vv...vvvww.
.....ww...w.
wwwww..ww...
.vvvvww..www
.....vvvv..v
wwwwww..www.
.vv...ww....
..wwww..vv..
...vvvww....
....vvv.....
""",
    "NVIDIA": """
............
......gggggg
...gggyyyggg
..gggggggggg
.gg...gg...g
gg..gg..gg.g
gg.gyyg..g.g
.gg.yy..gg.g
..gg..ggg..g
...ggggg..gg
......gggggg
............
""",
    "OpenAI": """
....cccc....
..cccccggg..
.ccc...g.gg.
.c..ccc..gg.
.c.cc..cg.gg
ccc....cc.gg
cc.gc....ggg
cc.gg..cg.g.
.cc..ggg..g.
.cc.g...ggg.
..cccggggg..
....gggg....
""",
    "Recursive": """
.yyyyyyyyyy.
yyyyyyyyyyyy
yy........yy
yy.cccccc.yy
yy.cccccc.yy
yy.cc...c.yy
yy.cc.vv..yy
yy.cc.vv..yy
yy.cc....cyy
yy.cccccccyy
yyyyyyyyyyyy
.yyyyyyyyyy.
""",
    "Reflection": """
.....ww.....
.....ww.....
....wccw....
....wccw....
...wccccw...
...wccccwrrr
rrrccccccwrr
..wccccccwrr
.wccvvvvvvwc
.wvvvvvvvvwc
wwwwwwwwwwww
............
""",
    "StepFun": """
............
............
........bbbb
........bbbb
.....cccbbbb
.....cccbbbb
.....cccbbbb
..vvvcccbbbb
..vvvcccbbbb
..vvvcccbbbb
.vvvvcccbbbb
............
""",
    "Subquadratic": """
............
.vvvv..cccc.
.vvvv..cccc.
.vvvv..cccc.
.vvvv..cccc.
............
............
.cccc..vv.vv
.cccc..vv.vv
.cccc.......
.cccc..vv.vv
.......vv.vv
""",
    "Tencent": """
....ssss....
...skkkks...
..skkkkkks..
..kkwwwwkk..
..kwkkwkwk..
..kwoooowk..
.rrrrrrrrrr.
.kkwwwwwwkk.
kkkwwwwwwkkk
..kwwwwwwk..
...kkkkkk...
..ooo..ooo..
""",
    "Typesafe": """
.cccccccccc.
.cccccccccc.
.ccbbbbbbbc.
.ccbbbbbbbc.
.ccbbbbybbc.
.ccbbbyybbc.
.ccyyyybbbc.
..bbyybbbb..
..cbbbbbbc..
...cbbbbc...
....cbbc....
.....cc.....
""",
    "xAI": """
..........ww
...ssss..ww.
..ss....ww..
.ss....ww...
cc....ww..ss
cc...ww...ss
cc..ww....ss
ss.ww.....ss
..ww.....ss.
.ww.....ss..
ww..ssss....
w...........
""",
    "Xiaomi": """
..oooooooo..
.oooooooooo.
oooooooooooo
oowwwwwwowwo
oowwwwwwowwo
oowoooowowwo
oowowwowowwo
oowowwowowwo
oowowwowowwo
oooooooooooo
.oooooooooo.
..oooooooo..
""",
    "ZhipuAI": """
............
.bbbbbbbbbbb
bbbbbbbbbbb.
........bb..
.......bb...
....ccccc...
...ccccc....
...bb.......
..bb........
.bbbbbbbbbbb
bbbbbbbbbbb.
............
""",
}


def draw_mark(name, mask):
    rows = mask.split()
    assert len(rows) == 12 and all(len(row) == 12 for row in rows), name
    icon = Icon('UiLab' + name)
    icon.stamp(2, 2, rows)


for lab, pattern in MARKS.items():
    draw_mark(lab, pattern)


# Model silhouettes occupy the top left ten cells. A corner glyph marks
# the variant, with a one-pixel dark keyline where it meets the silhouette.
FAMILIES = {
    "whale": """
........cc
.......bbc
.bbbb...bb
bcccbb..bb
bbkbbbbbb.
bwwwwbbb..
.bcccccbb.
..bbbb..b.
""",
    "glm": """
.bbbbbbbbb
bbbbbbbbb.
.......bb.
......bb..
....ccc...
...ccc....
..bb......
.bb.......
.bbbbbbbbb
bbbbbbbbb.
""",
    "wave": """
..rr...vv.
.rrrr.vvvv
.r..r.v..v
rr..rvv..v
rr..rvv..v
r....v....
""",
    "kimi": """
....bbb...
...bccbb..
..bbbbbbb.
..bcwbwbb.
.bbcwbwbbb
bb.bbbbb..
..bbbbb...
...bbbb...
..bb..bb..
.bb...bb..
""",
    "gpt": """
...ccccc..
..cc..ggg.
.cc..cc.g.
cc.cc..ggg
c.cc...g.g
c.g...gg.g
ccg..gg.gg
.g.cc..gg.
.ccc..gg..
..ccccg...
""",
    "grok": """
........ww
..ssss.ww.
.ss...ww..
ss...ww.ss
ss..ww..ss
ss.ww...ss
..ww...ss.
.ww...ss..
ww.ssss...
w.........
""",
    "claude": """
....oo....
.o..oo..o.
.oo.oo.oo.
..oooooo..
oooooooooo
oooooooooo
..oooooo..
.oo.oo.oo.
.o..oo..o.
....oo....
""",
    "gemini": """
....vv....
....vv....
...bbvv...
..bbbbvv..
bbbbbbbvvv
bbbbbbbbbb
..bbbbbb..
...bbbb...
....bb....
....bb....
""",
    "mimo": """
.oooooooo.
oooooooooo
owwwwwowwo
owooowowwo
owowowowwo
owowowowwo
owowowowwo
oooooooooo
.oooooooo.
""",
    "qwen": """
....vv....
...vvvv...
.vvvvvvvvv
vvvvv...vv
.vv....vv.
.vv....vv.
vv...vvvvv
vvvvvvvvv.
...vvvv...
....vv....
""",
    "hy": """
....bb....
..bbbbbb..
.bc....cb.
bc.cccc.cb
b.cc..cc.b
b.cc..cc.b
bc.cccc.cb
.bc....cb.
..bbbbbb..
....bb....
""",
    "cat": """
yy.....yy.
yyy...yyy.
yyyyyyyyy.
yykyyykyy.
yyywwwyyy.
.yyykyyy..
..yyyyy...
..yyyyy...
..yyyyy...
.yy...yy..
""",
    "step": """
.......bbb
.......bbb
.......bbb
....cccbbb
....cccbbb
....cccbbb
.ccccccbbb
.ccccccbbb
.ccccccbbb
""",
    "ember": """
....o.....
....oo....
...oooo...
.o.ooyoo..
.oooyyooo.
oooyyyyoo.
ooyyyyyyoo
ooyyhhyyoo
.oyyyyyoo.
..oooooo..
""",
    "ice": """
...wwww...
..wccccw..
.wcbbbbcw.
.cbwbbwbc.
.cbbbbbbc.
.wcbbbbcw.
..wccccw..
.wwwwwwww.
.ccc..ccc.
.bb....bb.
""",
    "beam": """
....cc....
....cc....
...cccc...
...cccc...
..cccccc..
..ccvvcc..
.ccvvvvcc.
.ccvvvvcc.
ccvvvvvvcc
cccccccccc
""",
    "subq": """
..vvvvv...
.vvvvvvv..
vv.....vv.
vv.....vv.
vv.....vv.
vv..vv.vv.
vv...vvv..
.vvvvvvvv.
..vvvvv.vv
.........v
""",
    "jev": """
....ccccc.
....ccccc.
......cc..
......cc..
......cc..
......cc..
.cc...cc..
.cc...cc..
..ccccc...
...ccc....
""",
    "codex": """
..bbbbbb..
.bbbbbbbb.
bbwbbbbbbb
bbwwbbbbbb
bbbwwbbbbb
bbwwbbbbbb
bbwbwwwwwb
.bbbbbbbb.
..bbbbbb..
""",
    "pickle": """
.....gggg.
....gghggg
...ggghggg
..gghggggg
.gghggggg.
gghggghgg.
gggghggg..
gghgggg...
gggggg....
.gggg.....
""",
    "ergo": """
..oooooo..
.oo....oo.
oo......oo
oooooooooo
oooooooooo
oo........
.oo....oo.
..oooooo..
""",
    "flint": """
....sss...
...sssss..
..ssvssss.
.ssvvvssss
ssvvvvvsss
ssvvvvvvs.
.ssvvvvs..
..ssvvs...
...sss....
""",
    "mistral": """
yy......yy
yyy....yyy
yyyy..yyyy
ooyyyyyyoo
oo.oooo.oo
oo..oo..oo
oo......oo
oo......oo
ooo....ooo
""",
    "meta": """
..bb..cc..
.bbb.bccc.
bb..bbb.cc
bb..bbb.cc
bb.bbbb.cc
bb.bb.bbcc
.bbb..bbc.
..b....c..
""",
    "nemotron": """
.....ggggg
..gggyyygg
.ggg..yggg
gg..gg..gg
g.ggyyg..g
gg..gg..gg
.gg....ggg
..gggggggg
.....ggggg
""",
}

# Lettering is reserved for established marks. Numeral shapes distinguish
# adjacent releases whose names share the same model and tier.
DETAILS = {
    'flash': '..yyy. .yyy.. yyyyy. ..yy.. .yy... .y....',
    'fast': 'y..y.. yy.yy. .yy.yy .yy.yy yy.yy. y..y..',
    'ultra': 'oo.oo. .oo.oo ..o..o .oo.oo oo.oo.',
    'pro': 'y....y yy..yy yyyyyy .yyyy. .yyyy.',
    'free': '....gg ..gggg .ggg.g ggg.g. gg.g.. g.....',
    'three': 'yyyyy. ...yy. .yyy.. ...yy. ...yy. yyyy..',
    'four': '...yy. ..yyy. .y.yy. yyyyyy ...yy. ...yy.',
    'six': '.yyy.. yy.... yyyy.. yy.yy. yy.yy. .yyy..',
    'moon': '.vvv.. vvv... vv.... vv.... vvv..v .vvvv.',
    'luna': '..yyy. .yy... yy.... yy.... .yy..y ..yyy.',
    'build': '...oo. ..oooo .o.ooo oo..o. o.....',
    'planet': '..vvv. .vvvvv vvv.vv vv.vvv vvvvv. .vvv..',
    'max': '.yyyy. yyyyyy .yyyy. ..yy..',
    'plus': '..gg.. ..gg.. gggggg gggggg ..gg.. ..gg..',
    'star': '..yy.. ..yy.. yyyyyy .yyyy. .y..y.',
    'fastPro': 'r.r..r rrr.rr .rrrrr .rrrr. .rrr..',
    'eye': '..ww.. .wwww. ww..ww ww..ww .wwww. ..ww..',
    'grid': 'yy.yy. yy.yy. ...... yy.yy. yy.yy.',
    'left': 'gg...g ggg.gg .gggg. ..gg.. ..gg.. ..gg..',
    'right': 'y...yy yy.yyy .yyyy. ..yy.. ..yy.. ..yy..',
    'choice': '....yy ...yy. y.yy.. yyy... .y....',
    'spark': '..yy.. .yyy.. yyyyyy .yyy.. ..yy.. ..y...',
    'note': '..vvvv ..v..v ..v..v vvv.vv vvv.vv',
    'book': 'rr..rr rrrrrr rr.rrr rr.rrr rr..rr',
    'quill': '...ccc ..cccc .cccc. cccc.. cc.... c.....',
    'mini': '..... ..vvv ..vvv ..vvv',
    'nano': '....c. ...ccc ....c.',
    'lite': '...gg. ..gg.. .gggg. ..gg.. .g....',
    'sun': 'y.yy.y .yyyy. yyyyyy yyyyyy .yyyy. y.yy.y',
    'earth': '.bbbb. bbbggb bbgggb bbbgbb .bbbb.',
    'night': '..vv.. vvvvvv .vvvv. .v..v.',
    'code': 'c...c. cc.cc. .ccc.. cc.cc. c...c.',
    'dot': '.rr. rrrr rrrr .rr.',
    'super': '..yy.. yyyyyy yyyy.. ..yyyy yyyyyy ..yy..',
    'leaf': '...cc. .cccc. cccc.. ccc... c.....',
    'coral': '...rr. ..rr.. rrrrr. ..rr.. .r....',
    'flame': '..o... .ooo.. .oooo. ooooo. ooooo. .ooo..',
    'vector': '..ggg. ...gg. ..g.g. .g.... g.....',
    'dill': '..yy.. y.yy.y .yyyy. ..yy.. ..yy..',
    'smile': '....yy ....yy ...yy. yyyyy. .yyy..',
}

# Kimi's blue mascot needs its own highlights. Drawing the expressive faces
# directly keeps the eyes, reflections and lightning legible at toolbar size.
KIMI_INKS = {
    'k': '1B1524', 'w': 'FCFCFA', 'h': 'FFF7D9', 'a': 'C7FFEF', 'l': '80DEFF',
    'b': '429CFF', 'B': '2588FF', 's': '2375F0', 'd': '2351BC', 'n': '202F80',
    'g': 'A9DC76', 'G': 'CCF68F', 'y': 'FFD866', 'o': 'FC9867', 'r': 'FF6188',
}
KIMI_FACES = {
    'pro': """
.....kkkk.....
...kkhaalkk...
..kallbbbBBk..
.kalbbbbBBBsk.
kkkkkkkkkkkkkk
kknnwnkknnwnkk
kknlnnkknlnnkk
kbknnkBBknnksk
kbBkkBBBBkksdk
.ksBBBBBkssdk.
.ksBBkkkssddk.
..kdsssssdnk..
...kkddnnkk...
.....kkkk.....
""",
    'fastPro': """
.....kkkk.....
...kkhaalkk...
..kallbbbBBk..
.kakGkbbkGksk.
.kkGGGkkGGGkk.
klkgkkkkgkkkdk
klkGggkkGggkdk
kbkkkgkkkkgkdk
kbkgggkkgggkdk
.kskgkBBkgkdk.
.ksBBkkkksddk.
..kdskrrkdnk..
...kkddnnkk...
.....kkkk.....
""",
    'flash': """
.....kkkk..kk.
...kkhaalkkhyk
..kallbbbkhyyk
.kalbbbbBkyyk.
.klbbbBBkhykk.
klwwBBwwyyyyyk
klwwBBwwkkyyok
kbwwBBwwBkyok.
kbaaBBaakyokdk
.ksBBBBkyokdk.
.ksBBBkyokddk.
..kdskokddnk..
...kkddnnkk...
.....kkkk.....
""",
}


class KimiFace(Icon):
    def __init__(self, name, detail):
        super().__init__(name)
        self.detail = detail

    def image(self):
        from PIL import Image, ImageColor

        rows = KIMI_FACES[self.detail].split()
        assert len(rows) == 14 and all(len(row) == 14 for row in rows)
        palette = {key: ImageColor.getrgb('#' + value) + (255,) for key, value in KIMI_INKS.items()}
        image = Image.new('RGBA', (16, 16))
        for y, row in enumerate(rows, 1):
            for x, key in enumerate(row, 1):
                if key != '.':
                    image.putpixel((x, y), palette[key])
        return image


class BuildCube(Icon):
    """Grok Build has its own folded cube, separate from the Grok chat mark."""
    def image(self):
        from PIL import Image, ImageColor
        rows = [
            '......kk......',
            '....kkhlkk....',
            '..kkhlvvvlkk..',
            'kkhlvvvvvvvlkk',
            'klwwwwwwwwwwck',
            'kpllhwwwwwwtck',
            'kpsslvhwwwtdck',
            'kpsssskwwtddck',
            'kpsssskwtdddck',
            'kpsssskwddddck',
            'kkvssskcdddtkk',
            '..kkvskcdtkk..',
            '....kkctkk....',
            '......kk......',
        ]
        inks = dict(k='1B1524', h='FFF7D9', l='D7CCFF', v='8475D1', w='FCFCFA',
                    c='78DCE8', p='AB9DF2', s='393150', t='3688A3', d='221D34')
        image = Image.new('RGBA', (16, 16))
        for y, row in enumerate(rows, 1):
            for x, key in enumerate(row, 1):
                if key != '.':
                    image.putpixel((x, y), ImageColor.getrgb('#' + inks[key]) + (255,))
        return image


def draw_badge(stem, family, detail):
    if stem == "UiZenGrokBuild":
        BuildCube(stem)
        return
    if family == "kimi" and detail in KIMI_FACES:
        KimiFace(stem, detail)
        return
    a = Icon(stem)
    rows = FAMILIES[family].split()
    assert len(rows) <= 10 and all(len(r) == 10 for r in rows), family
    a.stamp(2, 2 + (10 - len(rows)) // 2, rows)
    glyph = DETAILS[detail].split()
    assert all(len(row) == len(glyph[0]) for row in glyph), detail
    x, y = 14 - len(glyph[0]), 14 - len(glyph)
    for j, row in enumerate(glyph):
        for i, c in enumerate(row):
            if c != '.':
                a.rect(x+i-1, y+j-1, x+i+1, y+j+1, '.')
    a.stamp(x, y, [line.replace('.', ' ') for line in glyph])


for sheet in MODEL_SHEETS:
    for entry in sheet['badges']:
        if 'family' in entry:
            draw_badge(entry['name'], entry['family'], entry['detail'])
