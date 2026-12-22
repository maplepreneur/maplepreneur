"""Lakeside arcade. Each artist works on a 32-cell integer grid."""
from math import sin, cos, tau
from PIL import Image, ImageDraw
from . import critters, toys

ITEMS = [*critters.ITEMS, *toys.ITEMS, ('FireflyJar','Firefly lantern'),
         ('CabinGlobe','Aurora snow globe'), ('MapleThousand','Maple 1K trophy')]
INK, LIGHT, GOLD, PEACH, FIRE = '#1B1524','#FFF7D9','#FFD866','#FC9867','#CD563C'
MINT, CYAN, ICE, BLUE = '#97F5BD','#78DCE8','#D4FBF7','#529CCE'
VIOLET, LILAC, INDIGO, NIGHT = '#7156A3','#AB9DF2','#47366C','#2B2343'
PINK, WINE, BERRY = '#FF6188','#7F304A','#CE365D'


def star(d, x, y, col, large):
    d.point((x,y), LIGHT)
    if large:
        d.point([(x-1,y),(x+1,y),(x,y+1),(x,y-1)], col)


def jar(d, a):
    r = d.rectangle
    # Shoulders, curved heel and tinted edge of the glass.
    for top,bot,left,right in [(8,10,9,22),(10,10,8,23),(11,11,6,25),
                                (12,26,5,26),(27,27,6,25),(28,28,7,24),(29,29,9,22)]:
        r((left,top,right,bot),INK)
        if top<29:
            r((left+1,top,right-1,bot),BLUE)
            r((left+1,top,left+2,bot),CYAN)
    r((8,12,23,26),NIGHT)
    r((10,10,21,26),NIGHT)
    r((12,11,19,11),INDIGO)
    r((8,24,23,26),INDIGO)
    r((11,27,21,27),VIOLET)
    r((9,28,14,28),ICE)
    r((6,15,6,20),LIGHT)
    r((7,13,7,14),ICE)
    r((6,22,6,23),ICE)
    r((24,18,24,24),LILAC)
    r((24,14,24,16),ICE)
    # A cork stopper wrapped in a scarf of coral thread.
    r((9,2,22,7),INK)
    r((10,3,21,6),FIRE)
    r((10,3,18,5),PEACH)
    r((10,3,15,3),LIGHT)
    d.point([(12,5),(16,4),(19,5)],WINE)
    r((7,6,24,9),INK)
    r((8,7,23,8),WINE)
    r((8,7,19,8),PINK)
    r((9,7,13,7),LIGHT)
    d.line([(22,8),(25,10),(27,9),(27,8)],INK,3)
    d.line([(22,8),(25,10),(27,9),(27,8)],PINK)
    # Three fireflies follow separate paths, pulsing out of phase.
    for x,y,phase in ((12,15,.35),(19,16,2.2),(16,23,4.6)):
        t=a+phase
        x+=round(2*sin(t))
        y+=round(2*cos(t)+sin(2*t)/2)
        hot=cos(2*a+phase)>.05
        d.point([(x-1,y-1),(x+1,y-1)],ICE if hot else CYAN)
        d.point((x,y-1),VIOLET)
        d.point([(x-1,y),(x+1,y),(x,y+1)],GOLD if hot else PEACH)
        d.point((x,y),LIGHT if hot else GOLD)
    for x,y in [(9,25),(20,23),(22,12),(13,13),(10,21)]:
        d.point((x,y), MINT if sin(a+x)>0 else VIOLET)
    if sin(a)>.05:star(d,3,9,GOLD,sin(a)>.7)
    if cos(a)>.05:star(d,29,20,GOLD,cos(a)>.7)


def globe(d, a):
    # Polar lights run along the inside of the dome, behind the pines.
    r=d.rectangle
    spans=[6,8,10,11,12,13,13,14,14,14,14,14,14,14,13,13,12,11,10,9,7,5]
    for i,half in enumerate(spans):
        y=i+2
        r((16-half,y,15+half,y),INK)
        if 0<i<21:
            h=min(half-1,spans[i-1],spans[i+1])
            r((16-h,y,15+h,y),BLUE)
            r((16-h,y,16-h,y),ICE)
            if i>1:r((17-h,y,14+h,y),NIGHT if i<10 else INDIGO)
    for x in range(7,25):
        y=round(8+1.4*sin(.48*x+a)+.65*sin(.75*x-2*a))
        y=max(6 if x in (7,24) else 5,y)
        r((x,y-1,x,y+2),VIOLET)
        r((x,y,x,y+1),CYAN)
        d.point((x,y+1),MINT)
    for x,y in [(11,6),(20,5),(17,10),(24,12),(9,11)]:
        d.point((x,y), LIGHT if sin(a+x)>.2 else LILAC)
    for x,y,h in [(9,18,7),(23,18,8),(6,17,4)]:
        for i in range(h):
            w=(0,0,1,0,1,2,1,2,3)[i]
            r((x-w,y-h+i,x+w,y-h+i),INK)
            if w and i in (2,5,8):d.point((x-w,y-h+i),CYAN)
    r((5,18,26,19),ICE)
    r((7,20,24,21),CYAN)
    r((9,22,22,22),BLUE)
    r((11,14,20,19),INK)
    r((12,15,19,18),FIRE)
    r((18,10,19,13),INK)
    for i in range(7):
        r((15-i,10+i,16+i,10+i),INK)
        if i>1:r((17-i,10+i,14+i,10+i),FIRE)
        d.point([(15-i,10+i),(16+i,10+i)],LIGHT)
    r((14,15,17,18),INK)
    r((15,16,16,18),GOLD if sin(3*a)>0 else LIGHT)
    r((12,17,12,17),GOLD)
    for j in range(10):
        y=7+int(((a/tau)+j*.39)%1*14)
        x=7+(j*7%18)+round(sin(2*a+j))
        if not 11<=x<=20 or y<11: d.point((x,y),LIGHT)
    d.line([(6,9),(5,11),(5,13)],LIGHT)
    r((4,14,4,15),ICE)
    r((26,10,26,12),CYAN)
    # Lacquered red base with gold piping and a jewel.
    r((7,22,24,25),INK)
    r((8,23,23,24),WINE)
    r((6,25,25,26),INK)
    r((5,26,26,29),INK)
    r((6,27,25,28),WINE)
    r((7,26,24,27),BERRY)
    r((8,26,14,26),PINK)
    r((8,24,23,24),GOLD)
    r((14,25,17,28),GOLD)
    r((15,25,16,26),LIGHT)


def trophy(d, a):
    r=d.rectangle
    # Confetti rises at either edge of the cup, then drifts back down.
    for j,col in enumerate([PINK,CYAN,LILAC,MINT,GOLD,PEACH]*2):
        t=(a/tau+j*.382)%1
        x=round(3+j%5+1.4*sin(a+j))
        if j%2:x=31-x
        y=round(2+23*t*t)
        if .08<t<.97:d.line((x,y,x+int(cos(3*a+j)>.1),y+1),col)
    for mirror in (False, True):
        for x,y,u,v,col in [(2,7,9,13,INK),(3,8,9,14,INK),(4,12,10,15,INK),
            (3,8,9,12,GOLD),(4,12,9,13,PEACH),(5,13,9,14,GOLD),
            (4,9,9,11,INK),(5,10,8,11,None),(3,8,6,8,LIGHT)]:
            r((31-u,y,31-x,v) if mirror else (x,y,u,v),col or (0,0,0,0))
    r((13,17,18,24),INK)
    r((14,19,17,23),PEACH)
    r((15,19,15,23),LIGHT)
    for i,half in enumerate([10,10,10,9,9,9,9,9,9,9,8,8,7,6,4,3]):
        y=4+i
        r((16-half,y,15+half,y),INK)
        if not i:continue
        l,h=17-half,14+half
        r((l,y,h,y),FIRE)
        r((l,y,h-1,y),PEACH)
        if i<14:
            r((l,y,h-2,y),GOLD)
            d.point((l+1,y),LIGHT)
    r((7,5,24,5),LIGHT)
    r((8,7,23,7),PEACH)
    # Engraved 1K and a moving glint on the gold rim.
    for y,row in enumerate(['01001001','11001010','01001100','01001010','11101001']):
        for x,pix in enumerate(row):
            if pix=='1': d.point((12+x,9+y),WINE)
    r((11,22,20,24),INK)
    r((12,23,19,23),GOLD)
    r((8,24,23,29),INK)
    r((9,25,22,28),INDIGO)
    r((9,25,22,25),VIOLET)
    r((10,25,11,25),LILAC)
    r((7,28,24,29),INK)
    r((8,28,23,28),WINE)
    for y,row in enumerate(['00100','10101','11111','01110','00100']):
        for x,px in enumerate(row):
            if px=='1':d.point((14+x,24+y),PINK if y<3 else BERRY)
    d.point((16,25),LIGHT)
    for x,y,phase in [(24,5,0),(8,15,2.4),(4,19,4.5)]:
        if cos(a+phase)>.64:star(d,x,y,LIGHT,cos(a+phase)>.89)


def draw(name, seconds):
    for module in (critters,toys):
        if name in dict(module.ITEMS):return module.draw(name, seconds)
    im=Image.new('RGBA',(32,32))
    {'FireflyJar':jar,'CabinGlobe':globe,'MapleThousand':trophy}[name](ImageDraw.Draw(im),seconds*tau/4)
    return im
