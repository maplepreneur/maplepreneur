"""Maplepreneur · bar miniatures, 16 x 16 source pixels. Requires Pillow."""
from pathlib import Path
from PIL import Image
from sys import argv

here = Path(__file__).resolve().parent
palette = dict(k='1B1524', w='FFF7D9', W='FCFCFA', e='F7FCFF', l='C7FFEF',
               c='78DCE8', t='34A4B8', u='246078', b='3D8BE5', B='30529A',
               v='AB9DF2', V='7463B5', m='413965', d='A4C8E4', a='D7E4F7',
               p='FF6188', P='DC436D', r='9F3654', s='FFAF94', o='FC9867',
               O='B86146', y='FFD866', Y='FFED9D', g='A9DC76', G='509559', h='387359')
colours = {n:bytes.fromhex(v+'ff') for n,v in palette.items()}
icons = {}
im = Image.new('RGBA', (16,16))

def layer(x,y,grid,outline=True):
    pixels = {(x+i,y+j):v for j,line in enumerate(grid.strip('\n').splitlines())
              for i,v in enumerate(line.rstrip()) if v not in ' .'}
    if outline:
        for u,v in pixels:
            for a,b in [(u-1,v),(u+1,v),(u,v-1),(u,v+1)]:
                if 0<=a<16 and 0<=b<16:
                    im.putpixel((a,b), tuple(colours['k']))
    for (u,v),c in pixels.items():
        assert 0<u<15 and 0<v<15,(u,v,c)
        im.putpixel((u,v),tuple(colours[c]))

def save(name):
    icons[name] = im.copy()
    im.save(here/(name+'.png'))
    im.paste((0,0,0,0),(0,0,16,16))

def cloud(y=2,shade=False):
    g = """
.....WWWW
....WWaaee
...WWaeeeea
..WWaeeeeeaed
.Weeeeeeeeaded
Weeeeeeeeeaaad
Waeeaaaadddddt
.aaadddddtttt
"""
    if shade:
        g=g.translate(str.maketrans('Weadt','addvV'))
    layer(1,y,g)

layer(1,1,"""
......YY
..y...yo...y
..Yo......yo
.....wYYY
....wYyyyo
...wYyyyyyo
Yy.wYyyyyyo.yo
yo.Yyyyyyyo.oo
...Yyyyyyoo
....oyyyoo
.....oooo
..yo......yo
..o...yo...o
......oo
""")
save('clear')
layer(1,2,"""
....wwwYY
...wwYYy
..wwYYy
.wYYyy
.wYYyy
wYYyyyo
Yyyyyyo
Yyyyyyyo
.yyyyyyyoo..Y
.oyyyyyyyyyyo
..oyyyyyyyyo
...ooyyyyoo
.....oooo
""")
layer(11,1,".w\nwyY\n.y")
layer(14,6,"w")
save('night')
for n in ('partly','partly-night'):
    if n=='partly':
        layer(1,1,"""
....w
.y..y..y
..oYYYy
..YwYyy
wyYyyyo.y
..yyyyy
..oyyyo
.y..o..y
""")
    else:
        layer(1,1,"""
...wYY
..wYY
.wYY
wYYy
Yyyyo
YyyyyooYY
.yyyyyoy
..oyyyo
""")
        layer(10,1,".w\nwyY\n.y")
    layer(3,6 if n=='partly' else 7,"""
.....WWW
....Weeee
...Weeeeed
.WWeeeeeedd
Weeeeeeeeeed
Waeaeeeeaadd
.aadddddddtt
..ddttttttt
""")
    save(n)
cloud(4)
save('cloudy')
cloud(1)
layer(2,10,'llcccccc...ct')
layer(4,13,'aaadddddt')
save('fog')
for n in ('drizzle','rain','storm','snow','sleet'):
    cloud(1,n in ('storm','rain'))
    if n=='drizzle':
        layer(3,10,'c...c...c\nt...t...t')
        layer(5,13,'c...c')
    elif n=='rain':
        for x in (2,6,10):
            layer(x,10,'..l\n.cc\n.c\ntt\nb')
    elif n=='storm':
        layer(5,6,'...wyy\n..wyy\n.yyy\nyyyyyy\n..yyy\n..yo\n.yo\n.o\no')
        layer(2,10,'.c\nt')
        layer(12,10,'.c\nt')
    else:
        layer(2,10,'.e.\necW\n.c')
        layer(10,10,'.e.\necW\n.c')
        if n=='snow':
            layer(6,12,'.e.\necW\n.c')
        else:
            layer(6,11,'.c\n.cc\ntt\nb')
    save(n)
layer(1,1,"""
......lll
.....lc..c
.........c
..llllllct
..ccccctt
...........ll
..........l..c
llllccccccccct
ccctttttttttt

...llccccc
..........c
.......t..t
........tt
""")
save('wind')
cloud(4)
layer(6,5,'wyyy\no..Y\n..yy\n.yy\n.y\n..\n.o')
save('unknown')

# Geography miniaturised to a 14-pixel disc. The Americas face the wearer.
layer(1,1,"""
.....llcc
...lllgccgc
..llggggccgc
.lgggggggggcc
.lgggggggcccc
lccggggGcgcctb
ccbbGgGccccctb
ccbbbGGgcccbbb
tcbbbbggggcbbB
.cbbbgggggGbB
.tbbbbggggGBB
..tbbbgGggBB
...bbbbGGBB
.....bbGB
""")
save('globe')
layer(1,2,"""
.wwwwwwwww
wvvvvvvvvaV
wvavvvvvvvV
wvvvvvvvvvV
wvvvvvvVVVV
wVVVVVVVVVV
waddddddddV
.VVVVVVVVV
....VVV
..aaaaaa
""")
layer(5,5,"""
wwwwwwwwwa
wllccccccd
wlcclccctd
wccccctttd
wccctttttd
wtttttttud
addddddddV
....VV
...addd
""")
save('monitor')

for i in (3,6,9,12):
    layer(i,1,'y\no\n.\n.\n.\n.\n.\n.\n.\n.\n.\n.\ny\no')
    layer(1,i,'yo..........yo')
layer(3,3,"""
llllllllll
lcccccccct
lcttttttct
lctllcctct
lctlgcctct
lctcccctct
lctcccttct
lcttttttct
lcccccccct
cttttttttu
""")
save('cpu')
layer(1,4,"""
lggggggggggggg
gggggggggggggG
gammGammGammgG
gVmmGVmmGVmmgG
gmmmGmmmGmmmgG
gmmmGmmmGmmmgG
gGGGGGGGGGGGGh
yyoyyo.yyoyyoy
""")
save('memory')
layer(4,1,"""
..wwww
.waeeed
.waeied
.waeied
.waeied
.waeped
.waeped
.waeped
.waeped
waeppped
wappppPd
wappPPPd
.adPPPd
..addd
""".replace('i','s'))
for i in (3,6,9):
    layer(12,i,'do' if i==6 else 'aa')
save('temp')
layer(2,1,"""
.....ww
....wggg
...wggggg
..wggggggg
.wggggggggG
wgggggggggGG
ggGGggggGGGG
....lggG
....lggG
....lggG
....ggGG

lgggggggggGG
ggGGGGGGGGhh
""")
save('update')
layer(1,3,"""
.wwwwwwwwwwww
wVVVVVVVVVVVVv
wllmllmllmllmv
wmVVVVVVVVVVmv
wllmllmllmllmv
wmVVVVVVVVVVmv
wllmyyyyyyllmv
wmmVVVVVVVVmmv
avvvvvvvvvvvvV
.VVVVVVVVVVVV
""")
save('keyboard')
layer(2,3,"""
.spppppppps
sppppppppppP
sppppppppppP
PPPPPPPPPPPr
wwwwwwwwwwwa
wwddwddwddwa
wwddwddwddwa
wwwwwwwwwwwa
wwddwddwppwa
wwddwddwPPwa
wwwwwwwwwwwa
.adddddddda
""")
for i in (4,10):
    layer(i,1,'ww\nwd\ndV')
save('calendar')
layer(1,1,"""
.....wwww
...wwyyyyyy
..wyywwwwyyo
.wyywwkkwwyyo
.wywwwkkwwwyo
wywwwwkkwwwwyo
wywwwwkkwwwwyo
wywwwwkkkkkwyo
wywwwwwwkkkwyo
.yywwwwwwwwyo
.oyywwwwwwyoo
..oyywwwwyoo
...oyyyyyoo
.....oooo
""")
save('clock')
assert len(icons)==22
if '--preview' in argv:
    out = Image.new('RGB',(11*20,2*20*2))
    for row,bg in enumerate(('#221f22','#fcfaf6')):
        out.paste(bg,(0,row*40,220,row*40+40))
        for i,icon in enumerate(icons.values()):
            out.paste(icon,((i%11)*20+2,(i//11)*20+2+40*row),icon)
    big=Image.new('RGB',(1100,480),'#221f22')
    big.paste(out.resize((1100,400),Image.Resampling.NEAREST))
    big.paste(out,(440,400))
    big.save(here/'preview.webp',lossless=True)
