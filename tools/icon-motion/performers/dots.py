"""Crowned Dot in the Maplepreneur reaction and game night sets.

Use draw('DotLaughCry', t) for a 32 × 32 transparent frame at t seconds.
Run with Python and Pillow in a working directory to write the native stills.
"""
from functools import lru_cache
from math import sin, cos, pi, tau
from pathlib import Path
import json

from PIL import Image, ImageDraw

ITEMS = [
    ('DotBaking','Dot baking'), ('DotHeartEyes','Dot heart eyes'),
    ('DotAngry','Dot angry'), ('DotJoy','Dot joy'),
    ('DotLaugh','Dot laughing'), ('DotSick','Dot sick'),
    ('DotSad','Dot sad'), ('DotSweat','Dot nervous smile'),
    ('DotLaughCry','Dot laughing to tears'), ('DotShock','Dot shocked'),
    ('DotWink','Dot wink'), ('DotMischief','Dot mischief'),
    ('DotPoker','Dot · Poker'), ('DotChess','Dot · Chess'),
    ('DotMagicCards','Dot · Magic the Gathering'), ('DotHearthstone','Dot · Hearthstone'),
    ('DotBeer','Dot · Beer'), ('DotWine','Dot · Wine'),
]

# The original Crowned Dot palette. Each tile uses a subset.
COLOURS = {
    '#':'1B1524', 'k':'332C43', 'v':'635C86', 'm':'9A99C3',
    'l':'D4D7F2', 'w':'FCFCFA', 'i':'FFF7D9', 'p':'FFAF94',
    'r':'FF6188', 'R':'DC436D', 'H':'682650',
    'y':'FFD866', 'o':'FC9867', 'O':'B86146',
    'a':'C7FFEF', 'c':'78DCE8', 'b':'34A4B8', 'B':'246078',
    'u':'AB9DF2', 'U':'7964B8', 'V':'4F3980',
    'g':'A9DC76', 'G':'4AAB75', 'T':'1C6A61',
}
INK = {k:tuple(bytes.fromhex(v))+(255,) for k,v in COLOURS.items()}


def pulse(t, center, width):
    q = abs(t-center)/width
    return 0 if q >= 1 else .5+.5*cos(pi*q)


class Tile:
    def __init__(self):
        self.im=Image.new('RGBA',(32,32))

    def dot(self,x,y,c):
        self.im.putpixel((x,y),INK[c])

    def place(self,x,y,stamp,border=False,mirror=False):
        rows=stamp.split()
        cells={(x+i,y+j):c for j,row in enumerate(rows)
               for i,c in enumerate(row[::-1] if mirror else row) if c!='.'}
        if border:
            for a,b in cells:
                for dx,dy in ((0,1),(1,0),(0,-1),(-1,0)):
                    if (a+dx,b+dy) not in cells:
                        self.dot(a+dx,b+dy,'#')
        for (a,b),c in cells.items():
            self.dot(a,b,c)

    def paw(self,x,y):
        self.place(x,y,'.iw. iwww lwwl .llm',True)

    def spark(self,x,y,amount,c='y'):
        if amount<.15:return
        if amount>.45:
            self.place(x-1,y-1,'.X. XiX .X.'.replace('X',c),True)
        else:self.dot(x,y,c)

    def blush(self,x,y):
        self.place(x-8,y,'ppp..'+'........ppp')

    def eyes(self,x,y,mood='open',tilt=0):
        for j in (0,1):
            a=x-5+6*j
            b=y-2+tilt*j
            face=mood if isinstance(mood,str) else mood[j]
            if face=='open':
                self.place(a,b,'.##. #kk# #wk# #kk# .##.')
            elif face=='joy':
                self.place(a-1+j,b+1,'.###. ##.## #...#')
            elif face=='laugh':
                self.place(a-1+j,b,'##... .###. ...## .###. ##...',mirror=bool(j))
            elif face=='wink':
                self.place(a,b+1,'...# .### ####',mirror=bool(j))
            elif face=='sleep':
                self.place(a,b+2,'#..# .##.')
            elif face=='angry':
                self.place(a-1+j,b,'##... .###. .#### .#k#. ..##.',mirror=bool(j))
            elif face=='sly':
                self.place(a-1+j,b,'##... .#### .#wk# ..##.',mirror=bool(j))
            elif face=='sick':
                self.place(a-1+j,b,'.#### ...#. .###. ##... ####.',mirror=bool(j))
            elif face=='big':
                self.place(a-1+j,b-1,'.###. ##### #wwk# #kkk# #kkk# .###.')
            elif face=='sad':
                self.place(a-1+j,b-1,'...## ###.. .###. #wwk# #kkk# .###.',mirror=bool(j))
            elif face=='sob':
                self.place(a-1+j,b,'...## ###.. ..##. ##### .ccc.',mirror=bool(j))
            else:
                raise ValueError(face)

    def smile(self,x,y,wide=False):
        if wide:
            self.place(x-4,y,'######## #iiiiii# #H####H# .#rrrr#. ..####..')
        else:
            self.place(x-3,y,'#....# .####.')

    def laugh(self,x,y,depth):
        self.place(x-5,y,'########## #iiiiiiii# #H######H#'+' #H######H#'*depth+' .#rrrrrr#. ..#rppR#.. ...####...')

    def drop(self,x,y,size=1):
        self.place(x-2,y-2,'.aa.. aacb. accb. cccb. .bb..' if size else '.ac. ccb. .b..',True)


@lru_cache(maxsize=8)
def cloud(small,squash):
    """Layered soft lobes and a lilac lower-right edge, drawn one cell at a time."""
    spans = ([(6,12),(4,14),(4,16),(2,16),(1,16),(0,16),(0,17),(0,18),
              (0,18),(1,18),(1,17),(0,16),(1,15),(2,14),(4,13),(7,13),(9,12)]
             if small else
             [(8,13),(6,17),(5,19),(5,20),(2,20),(1,20),(0,20),
              (0,20),(0,21),(0,22),(0,22),(1,22),(2,22),(1,21),
              (1,20),(1,19),(2,17),(3,17),(5,16),(10,16),(12,14)])
    if squash:spans=spans[:7]+spans[7+squash:]
    cells={(i,j) for j,(a,b) in enumerate(spans) for i in range(a,b+1)}
    tile=Tile()
    for i,j in cells:
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            if (i+dx,j+dy) not in cells:tile.dot(i+dx+1,j+dy+1,'#')
        c='w'
        if (i+2,j+3) not in cells:c='l'
        if (i+1,j+1) not in cells and i>=6:c='m'
        if (i-1,j-1) not in cells and j<12 and i<18:c='i'
        if (i+1,j+2) in cells and (i,j+4) not in cells and i<=6:c='w'
        if i==1 and j in (9,10,12):c='l'
        if i in (8,9) and j>=len(spans)-3:c='m'
        tile.dot(i+1,j+1,c)
    return tile.im


def puff(g,x,y,squash=0,small=False):
    g.im.alpha_composite(cloud(small,squash),(x-1,y-1))


def crown(g,x,y,glint=0):
    g.place(x-5,y,'''
        ....iy.....
        iy..yo...iy
        yo.iyyo..yo
        .yoyicyoyo.
        .iyyyyyyyo.
        ..oOOOOOo..
        ..iyyyyyo..
    ''',True)
    if glint:
        g.dot(x-4+glint,y+4,'i')


def heart(g,x,y,large=False):
    if large:
        g.place(x-4,y-3,'.prr.rrr. pirrrprrr rrrrrrrrR rrrrrrrRR .rrrrrRR. ..rrrRR.. ...rRR... ....R....',True)
    else:
        g.place(x-3,y-2,'.pr.rr. pirrrrR rrrrrRR .rrrRR. ..rRR.. ...R...',True)


def baking(g,t):
    # A rolling pin shapes speckled dough as small puffs of flour settle.
    p=t*tau/4
    x=15+round(sin(2*p))
    y=7+round(sin(4*p))
    puff(g,x-11,y)
    g.eyes(x,y+8,'joy' if pulse(t,2.8,.56)>.25 else 'open')
    g.place(x-9,y-4,'''
        .......iiiww......
        .iiiwwiwwwwwwiww..
        iwwwwwwwwwwwwwwwl.
        iwwwwwwwwwwwwwwwll
        iwwwwwwwwwwwwwwwll
        .llwwlwwwwwwlwwlm.
        ...llllwwwwllll...
        ...iwwwwwwwwwwm...
        ...iwwwwwwwwwwm...
        ...lllllllllllm...
    ''',True)
    g.place(x-3,y-3,'.y.y.y. .yyyyy. ..ooo..')
    g.place(x-3,y+11,'.#..#. ..##..')
    bounce=round(2*sin(4*p))
    g.place(7,23,'.iyyyyyyyyyyyyoo. iyyOyyyOyyyyOyyoo yyyyyyyyyOyyyyyoo yoOyyyyyyyyyyyyOO .oooOoyoOyyoyooo. ..OOOOOOOOOOOOO..',True)
    pin=20+bounce
    g.place(3,pin,'....iprrrrrrrrrrRR.... ..o.iprrrrrrrrrrRR.o.. OOOOOORRRRRRRRRRRROOOO .OO.HHHHHHHHHHHHHH.OO.',True)
    g.place(9+round(1.6*cos(4*p)),pin,'iiii.')
    g.paw(4,pin-1)
    g.paw(23,pin-1)
    for j in range(3):
        u=(t+j*.13)%1
        if u<.6:
            px=(3+j*2 if t%2<1 else 27-j*2)
            g.dot(px,18-round(6*sin(u*pi/.6))-j,'i')


def reaction(g,key,t):
    p=t*tau/4
    bob=round(sin(2*p))
    x,y=15,8+bob
    squash=0
    if key=='Joy':
        y=8+round(1.8*cos(2*p))
        squash=max(0,y-8)
    elif key in ('Laugh','LaughCry'):
        x+=round(sin(4*p))
        y=8+round(cos(8*p))
        squash=max(0,y-8)
    elif key=='Angry':
        x+=round(sin(16*p)*pulse(t,1.9,1.65))
    elif key=='Shock':
        y=8-round(2*pulse(t,1.5,.66))
    elif key=='Sad':
        y=8+round(.8*sin(p))
        squash=round(2*pulse(t,2.5,1.25))
    elif key=='Sick':
        x+=round(sin(4*p)*pulse(t,2,.75))
    if key=='Mischief':
        for side in (-1,1):
            g.place(x-11 if side<0 else x+6,y-3+round(side*sin(2*p)),'''
                u.....
                ul....
                ulv...
                uluuv.
                uuuuUv
                .uUUUv
                ..Uvv.
            ''',True,side>0)
    puff(g,x-11,y,squash)
    # The crown follows the head a fraction of a beat later.
    cy=max(2,y-5+round(.78*sin(2*p-.5)))
    if key=='Shock':cy=max(2,cy-round(2*pulse(t,1.9,.42)))
    if key=='Sick':
        g.place(x-7,cy+3,'.iaaaaaaaaaacc. iawwwwwwwwwaacc iaaaaaaaacccccb .ccccccccccbbb.',True)
        g.place(x-5,cy+1,'...ccccccc. .ccccbbbbbb.',True)
    else:
        crown(g,x-1+round(.7*sin(2*p)),cy,int(t*4)%8)
    y+=8-squash
    if key=='HeartEyes':
        beat=sin(4*p+.7)>.44
        for i in (-1,1):
            heart(g,x+i*5,y,beat)
            u=(t*.5+i*.22)%1
            if .05<u<.85:
                g.place(2 if i<0 else 25,11-round(9*u),'pr.rr rrrrR .rrR. ..R..',True)
        if beat:g.place(x-3,y+5,'###### #HrrH# .#pp#. ..##..')
        else:g.smile(x,y+5)
    elif key=='Angry':
        g.eyes(x,y,'angry')
        g.place(x-4,y+4,'..####.. .#i#ii#. #ii#ii## ########')
        g.place(x-9,y+3,'rrp...........prr')
        g.place(24,4+round(sin(4*p)),'.r.r. rr.rr ..... rr.rr .R.R.',True)
        for j in range(2):
            u=(t+j*.5)%1
            if u<.84:
                px=x+(7+round(4*u))*(1 if j else -1)
                py=y+3-round(5*u)
                g.place(px-1,py,'.i. iww .ll' if u<.62 else 'w.. ..l',u<.62)
    elif key=='Joy':
        g.eyes(x,y,'joy')
        g.blush(x,y+2)
        g.smile(x,y+3,True)
        for i in (-1,1):
            g.paw(x-2+11*i,y-1+round(3*cos(2*p+.36*i)))
            g.spark(4 if i<0 else 27,6+round(i*sin(3*p)),.76+.23*i*sin(3*p))
            g.spark(6 if i<0 else 25,26+round(i*sin(3*p)),.4+.55*i*cos(3*p),'r')
    elif key in ('Laugh','LaughCry'):
        tears = pulse(t,2.24,1.36) if key=='LaughCry' else 0
        if tears>.42:
            g.eyes(x,y-1,'sob')
            g.place(x-5,y+3,'..######.. .##iiii##. ##H####H## #H#####HH# #HrrrrrrH# .########.')
        else:
            g.eyes(x,y-1,'laugh')
            g.laugh(x,y+2,int(cos(8*p)>.2))
        for i in (-1,1):
            if key=='Laugh':
                g.place(x-12 if i<0 else x+9,y-7-round(2*sin(4*p)), 'y... .yy. .... .yyy',True,i>0)
                g.place(x-10 if i<0 else x+6,y+2,'rppp')
            else:
                u=(t*1.5+.3+i*.08)%1
                if tears>.26:
                    for j in range(9):
                        a=x+i*(4+j)
                        b=y+2+round(.14*(j-3)**2)
                        g.place(a,b,'a c b' if (j+int(6*u))%4 else 'i a c')
                    g.place(x-13 if i<0 else x+11,min(28,y+7+round(6*u)),'.a. acb')
                else:
                    g.drop(x+8*i,y+1+round(u*4),1)
                g.spark(4 if i<0 else 27,6+round(sin(2*p)),.54+.45*cos(3*p),'c')
    elif key=='Sick':
        g.eyes(x,y,'sleep' if pulse(t,2,.39)<.7 else 'sick')
        g.place(x-9,y+4,'rrpp..........pprr')
        g.place(x-3,y+5,'#.#.#. .#.#.#')
        g.place(x+2,y+6+round(.8*sin(4*p)),'''ii........ .llii..... ....llii.. ......irr. .......rrR ........R.''',True)
        for j in range(3):
            if sin(2*p+j)>.15:
                g.place(25+j*2,8+round(1.1*sin(2*p+j)),'c b . c')
    elif key=='Sad':
        g.eyes(x,y,'sad' if pulse(t,2.7,.85)<.69 else 'sob')
        g.place(x-3,y+5,'..##.. .####. #....#')
        for i in (-1,1):
            u=(t*.5+.25*i+.82)%1
            g.place(x-6 if i<0 else x+2,y+2,'accc .bb.')
            if u<.89:
                g.drop(x+5*i,y+3+round(8*u*u))
            else:
                g.place(x+5*i-2,27,'a...a .ccc.')
    elif key=='Sweat':
        g.eyes(x-1,y,'joy' if sin(2*p)<.95 else 'sleep')
        g.smile(x-1,y+3,True)
        u=(t*.5+.24)%1
        if u<.84:
            g.place(21+round(2*u),6+round(17*u*u),'''
                ...a...
                ..aca..
                .aacca.
                acccccb
                awacccb
                accccbb
                .ccbbb.
                ..bbb..
            ''',True)
        else:g.place(23,21,'a...a .ccc. ..b..')
        g.place(x-11,y-6+round(sin(4*p)),'c.c c.c .b. .b.')
    elif key=='Shock':
        g.eyes(x,y-1,'big')
        g.place(x-3,y+3,'..##.. .####. ##HH## ##HH## .####. ..##..')
        for i in (-1,1):
            g.paw(x-2+i*9,y+2+round(2*cos(4*p)))
            g.place(3 if i<0 else 25,5+round(i*sin(3*p)),'.yy. iyyo iyyo .yo. .... .oo.',True)
    elif key=='Wink':
        g.eyes(x,y,('open','wink' if cos(2*p)>.12 else 'open'))
        g.blush(x,y+3)
        g.smile(x,y+4)
        g.spark(26,11+round(sin(2*p)),.47+.53*cos(2*p))
        g.spark(28,7,.44+.55*cos(2*p-.8))
        g.paw(x-11,y+4+round(2*sin(4*p)))
        if cos(2*p)>.35:
            g.place(x+6,y+5-round(3*sin(2*p)),'.rr.rr. rrrrrrR .rrrRR. ..rRR.. ...R...',True)
    elif key=='Mischief':
        g.eyes(x+round(1.5*sin(p)),y,'sly')
        g.place(x-5,y+3,'#........# .########. .#iiiiii#. ..######..')
        g.place(x-4 if cos(2*p)>0 else x+2,y+5,'ii .i')
        g.spark(27,21+round(sin(2*p)),.65+.35*cos(4*p),'u')
        g.paw(x-7+round(cos(4*p)),y+6)
    else:
        raise ValueError(key)


def hobby_dot(g,t,key,rise=0):
    # The crown, eyes and paws have their own beats. Dot follows each moving prop.
    bob=round(sin(pi*t))
    lean=round(5*sin(pi*pulse(t,2.53,1.52)/2)) if key=='Poker' else 0
    cx=9+lean
    y=8+bob
    puff(g,2+lean,y,small=True)
    mood='open'
    tip=0
    glance=0
    if key=='Poker':
        tip=-1 if not lean else -2
        glance=-round(2*rise)
    elif key=='Chess':
        tip=-1
        glance=-round(2*rise)
    elif key in ('MagicCards','Hearthstone'):
        tip=-1
        glance=-round(rise)
    elif key in ('Beer','Wine') and rise>.61:
        mood='sleep'
    if pulse(t,3.41,.14)>.3:
        mood='sleep'
    for j in (0,1):
        g.place(cx-4+5*j, y+5+glance+tip*j,
                '.#. ### #wk ### .#.' if mood=='open' else '... ... #.# .#.')

    if mood=='sleep' and rise>.61:
        g.place(cx-3,y+10,'pp..#..p ..##.')
    elif key=='Poker':
        g.place(cx-2,y+11,'.####.')
    elif key in ('MagicCards','Hearthstone'):
        g.place(cx-1,y+10,'.##. #kk# .##.')
    else:
        g.place(cx-2,y+10,'#...# .###.')
    crown(g,10+lean,max(2,3+round(sin(pi*t-.5))),round((1-cos(pi*t))*3))


def poker(g,t):
    # Make a poker face, peek over the cards and toss a spinning chip.
    toss=pulse(t,2.53,.86)
    fan=round(2*pulse(t,1.05,.72))
    hobby_dot(g,t,'Poker',toss)
    g.place(13-fan,16-fan,'''
        .iiiiiiil.
        iiiiiiiill
        ii##iiiill
        i####iiill
        ######iill
        ##ii##iill
        ii##iiiill
        iiiiiiiill
        iiiiiiiill
        iiiiiiiill
        iiiiiiiill
        iiiiiiiill
        .llllllll.
    ''',True)
    g.place(18+fan,13,'''
        .iiiiiiil.
        irriiiiiil
        iriiiiiill
        iiiiiiiill
        irrirriill
        rrrrrrriil
        rrrrrrRiil
        irrrrRiill
        iirrRiilil
        iiiriiiill
        iiiiiiiill
        iiiiiiirll
        iiiiiirrll
        .llllllll.
    ''',True)
    g.paw(22+fan,24)
    for y in (26,23):
        g.place(3,y,'.prippri. rrRiirRri iiRRrRiiR .RRiiRRR.',True)
    w=round((3-toss)*abs(cos(3*pi*toss)))
    y=20-round(9*toss)
    x=max(2+w,7-round(5*toss))
    g.place(x-w,y-1,'i'+'y'*(w*2+1)+' '+'o'*(w*2+2)+' '+'O'*(w*2+2),True)


def chess(g,t):
    # The ivory knight vaults between two files. The board stays put.
    jump=pulse(t,.88,.78)+pulse(t,2.83,.85)
    hobby_dot(g,t,'Chess',jump)
    g.place(3,23,'''
        iiiiUUUUiiiiUUUUiiiiUUUUii
        iiiiUUUUiiiiUUUUiiiiUUUUii
        UUUUiiiiUUUUiiiiUUUUiiiiUU
        UUUUiiiiUUUUiiiiUUUUiiiiUU
        llllllllllllllllllllllllll
        .vvvvvvvvvvvvvvvvvvvvvvvv.
    ''',True)
    x=18-round(1.5*(1-cos(t*pi/2)))
    y=9-round(6*jump)
    g.place(x,y,'''
        ...i..i....
        ...iiiiio..
        ..iiiiiyyo.
        ..i#iiyyyoo
        .iiiiyyyyoo
        iiiiooiyyoo
        iiyo.iiyyoo
        .oo..iyyyo.
        .....iyyyo.
        ....iiyyo..
        ...iiyyyo..
        ..iiyyyyoo.
        .oooooooooo
        iiiiiiiiiyy
        .ooooooooo.
    ''',True)
    g.paw(4,20-round(jump*3))
    if jump>.4:g.spark(x+1,20,.3+jump*.6,'y')


def magic(g,t):
    # A faceted green mana crystal emerges from a fantasy card.
    rise=pulse(t,1.87,1.45)
    hobby_dot(g,t,'MagicCards',rise)
    g.place(14,13,'.llllll '+'lmUUUUV '*14+'.mmmmmV',True)
    g.place(17,10,'''
        .iiiiiyyyo...
        yyyyyyyyyyyyo
        yykkkkkkkkkoo
        yk#########ko
        yk#########ko
        yk#########ko
        yk#########ko
        yk#########ko
        yk#########ko
        ykg#######gko
        ykGg#####gGko
        yk#Ggg#ggG#ko
        yk##GGgGG##ko
        ykkkkkkkkkkko
        yyyyyyyyyyyyo
        yoiiiiiiooiyo
        yyyyyyyyyyyyo
        .ooooooooooo.
    ''',True)
    g.place(20,13-round(7*rise),'''
        ...a...
        ..agg..
        .aaggG.
        aagggGG
        .gggGG.
        ..gGG..
        ...G...
    ''',True)
    g.spark(26,4+round(sin(pi*t)),.67+.31*sin(pi*t),'g')
    g.spark(20,6-round(2*rise),.65+.35*cos(pi*t),'y')
    g.paw(12,23-round(3*rise))


def hearth(g,t):
    # A carved, brass-rimmed token opens its spiral of light from the centre.
    floating=pulse(t,2,1.53)
    hobby_dot(g,t,'Hearthstone',floating)
    y=13-round(3*floating)
    g.place(15,y,'''
        .....yyyyy.....
        ...iiiiiiyyo...
        ..iyyUUUUyyo...
        .iyUUVVVVUUyo..
        iyUVVkkkkkVUyo.
        iyUVkkkkkkkVyo.
        yyUVkkkkkkkVyo.
        oyUVkkkkkkkVyo.
        oyUVkkkkkkkVyo.
        oyUVkkkkkkkVyo.
        .oyUVkkkkkVyo..
        .ooyUVVVVVUyo..
        ..ooyUUUUUyo...
        ...ooyyyyyo....
        .....ooooo.....
    ''',True)
    path=[(7,7),(7,8),(6,8),(6,7),(6,6),(7,6),(8,6),(9,6),(9,7),
          (9,8),(9,9),(8,10),(7,10),(6,10),(5,10),(4,9),(4,8),
          (4,7),(4,6),(4,5),(5,4),(6,4),(7,4),(8,4),(9,4),(10,4),(11,5)]
    for j,(a,b) in enumerate(path):
        beat=(j-round(t*len(path)/2))%len(path)
        g.dot(15+a,y+b,'w' if beat<4 else 'a' if beat<8 else 'c')
    g.paw(11,y+9)
    g.spark(26,6-round(2*floating),.55+.45*cos(pi*t),'c')
    g.spark(19,9-round(3*floating),.6+.4*sin(pi*t),'y')


def beer(g,t):
    # The mug rises to the cheek. Foam travels down its side as bubbles rise.
    lift=pulse(t,1.75,1.36)
    hobby_dot(g,t,'Beer',lift)
    x=15-round(3*lift)
    y=14-round(3*lift)
    g.place(x+9,y+2,'''
        iiiii.
        iiiiil
        ....il
        ....il
        ....il
        ....il
        ....il
        iiiill
        lllll.
    ''',True)
    g.place(x,y,'''
        iiiiiiiiiii
        iiiiiiiiiil
        iiyyyyyyoil
        iiyiyiyyoil
        iiyiyiyooil
        iiyiyiyooil
        iiyiyiyooil
        iiyiyiyooil
        iiyiyiyooil
        iiyiyiyooil
        iiyiyiyooil
        ioooooooOil
        iiiiiiiiiil
        illlllllllm
        .mmmmmmmmm.
    ''',True)
    for j in range(3):
        g.dot(x+2+j*3, y+10-int((t*4+j*3)%8),'i')
    g.place(x-1,y-2,'''
        ...iii...ii.
        .iwwwwiiwwil
        iwwwwwwwwwwl
        iwwwlwwwwlll
        .llliilll...
    ''',True)
    g.place(x+2,y+2,'wi wi '+'wi '*round(1+sin(pi*t))+'.l')
    g.paw(x-3,y+6)
    for j in range(2):
        u=(t*.5+j*.43)%1
        if u<.83:g.spark(22+j*5,9-round(6*u),1-u,'y')


def wine(g,t):
    # Swirl the glass with a gentle counter-movement at the surface of the wine.
    sip=pulse(t,1.67,1.05)
    hobby_dot(g,t,'Wine',sip)
    x=22-round(5*sip)+round(sin(pi*t))
    y=11-round(2*sip)+round(sin(pi*t+.2))
    g.place(x-5,y+9,'''
        ....ilv....
        ....ilv....
        ....ilv....
        ....ilv....
        ....ilv....
        .iiilllllm.
        illlllmmmmm
        .mmmmmmmmm.
    ''',True)
    for j,r in enumerate((5,5,5,6,6,6,6,6,5,4,3,2)):
        for dx in range(-r,r+1):
            c='l'
            surface=4+round(dx*.28*sin(pi*t+1.14)+2*sip)
            if abs(dx)==r:c='i' if dx<0 else 'm'
            elif j==0:c='i'
            elif j>=surface:
                c='r' if j==surface else 'R' if dx<1 else 'H'
                if dx==-3 and j<7:c='p'
            g.dot(x+dx,y+j,c)
        for edge in (-1,1):g.dot(x+edge*(r+1),y+j,'#')
    for dx in range(-5,6):g.dot(x+dx,y-1,'#')
    g.place(x-5,y+2,'i i i i')
    if sip>.72:g.place(x-7,y+3,'rR .r')
    g.paw(x-5,y+10)
    g.spark(x+4,y-3,.6+.4*cos(pi*t),'y')


HOBBIES={'Poker':poker,'Chess':chess,'MagicCards':magic,'Hearthstone':hearth,
         'Beer':beer,'Wine':wine}


def draw(name,t):
    """Draw Dot at a point on its looping four-second timeline."""
    g=Tile()
    t=t%4
    if not name.startswith('Dot'):
        raise ValueError(name)
    key=name[3:]
    if key=='Baking':
        baking(g,t)
    elif key in HOBBIES:
        HOBBIES[key](g,t)
    else:
        reaction(g,key,t)
    return g.im


def export():
    out=Image.new('RGB',(6*160,3*184),'#2d2a2e')
    pen=ImageDraw.Draw(out)
    for i,(name,label) in enumerate(ITEMS):
        im=draw(name,0)
        im.save(name+'.png',optimize=True)
        x,y=i%6*160,i//6*184
        large=im.resize((128,128),Image.Resampling.NEAREST)
        out.paste(large,(x+16,y+3),large)
        pen.text((x+80,y+134),name,fill='#FFD866',anchor='mm')
        for j,bg in enumerate(('#221F22','#FFF7D9')):
            pen.rectangle((x+80*j,y+144,x+80*j+79,y+183),fill=bg)
            out.paste(im,(x+24+80*j,y+148),im)
    out.save('preview.png')
    Path('items.json').write_text(json.dumps(ITEMS,ensure_ascii=False,indent=2)+'\n')


if __name__=='__main__':
    export()
