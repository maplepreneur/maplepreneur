"""Original 16 px Maplepreneur status sprites. Rebuild with Python and Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
PAL = dict(
    k='1B1524', k2='302636', m='483D56', n='635574', l='877BA2',
    w='FCFCFA', i='FFF7D9', yw='FFF3B1', y='FFD866', o='FC9867', d='BC5D4C',
    r='FF6188', h='FFBCD3', v='B6315B', j='782747',
    g='A9DC76', gl='E2FF9C', gd='5BB975', gs='245D58',
    c='78DCE8', cl='CDFFFF', cd='3CABC9', cs='226285',
    b='5786FF', bl='92C2FF', bd='3F55BB', bs='2F3B70',
    a='AB9DF2', al='E5DFFF', ad='8461CB', ash='534889',
    s='C8C1DE', sl='F0EFFF', sd='857AA1',
)
pal={k:'#'+v for k,v in PAL.items()}
gallery={}


def blank():
    global sprite, draw
    sprite=Image.new('RGBA',(16,16))
    draw=ImageDraw.Draw(sprite)


def rect(col,x,y,x2=None,y2=None):
    draw.rectangle((x,y,x2 if x2 is not None else x,y2 if y2 is not None else y),fill=pal[col])


def line(col,*coords):
    draw.line(coords,fill=pal[col],width=1)


def path(col,*pts):
    for x,y in pts:
        rect(col,x,y)


def outline(im):
    # A four-neighbour expansion preserves the pixel grid's diagonal corners.
    m=im.getchannel('A')
    layer=Image.new('RGBA',im.size)
    for dx,dy in ((0,-1),(0,1),(-1,0),(1,0)):
        layer.paste(pal['k'],(dx,dy,16+dx,16+dy),m)
    return Image.alpha_composite(layer,im)


def badge(painter):
    global sprite,draw
    base=outline(sprite)
    blank()
    painter()
    sprite=Image.alpha_composite(base,outline(sprite))
    draw=ImageDraw.Draw(sprite)


def save(name,ink=True):
    im=outline(sprite) if ink else sprite.copy()
    gallery[name]=im
    im.save(ROOT/(name+'.png'),optimize=True)


def wifi(strength):
    blank()
    # Arc tips sit on 45° diagonals, converging at the small square lamp.
    for level,arcs in (
        (4,((1,5,2,5),(2,4,4,4),(4,3,6,3),(6,2,7,2))),
        (3,((3,8,4,8),(4,7,5,7),(5,6,7,6))),
        (2,((5,11,6,11),(6,10,7,10))),
        (1,((7,13,7,13),)),
    ):
        on=level<=strength
        for x,y,x2,_ in arcs:
            for lo,hi in ((x,x2),(15-x2,15-x)):
                rect('cd' if on else 'm',lo,y+1,hi,y+1)
                rect('c' if on else 'l',lo,y,hi,y)
        if on:
            x,y,_,_=arcs[-1]
            rect('cl',x,y,7,y)
    if not strength:
        def slash():
            line('v',3,3,13,13)
            line('r',3,2,13,12)
            line('h',3,2,5,4)
        badge(slash)
    save('wifi'+str(strength),ink=bool(strength))


def wired(active):
    blank()
    # Metallic connector, amber contacts and a seated network cable.
    rect('cs' if active else 'n',1,2,14,12)
    rect('c' if active else 's',2,1,13,11)
    rect('cl' if active else 'sl',2,1,11,1)
    rect('cd' if active else 'sd',1,2,1,11)
    rect('cd' if active else 'sd',13,3,13,11)
    rect('k',3,3,12,8)
    rect('k',5,8,10,10)
    for x in (4,6,8,10):
        rect('o',x,3,x,5)
        rect('y',x,3)
    rect('m',4,7,11,8)
    rect('s',5,7,10,7)
    rect('sl',6,7,7,7)
    rect('m',6,8,9,14)
    rect('l',6,9,8,14)
    rect('s',6,9,6,14)
    rect('gl' if active else 'r',2,10,3,11)
    if not active:
        badge(cross)
    save('ethernet' if active else 'network-off',ink=active)


def cross():
    # A cherry red X with an upper-left glint.
    line('v',9,9,14,14)
    line('v',14,9,9,14)
    line('r',9,8,14,13)
    line('r',14,8,9,13)
    line('r',10,9,13,12)
    path('h',(9,8),(14,8),(13,9))


def bluetooth(state):
    blank()
    hi,lit,shadow = {
        '':('cl','bl','b'),'-connected':('gl','g','gd'),
        '-off':('s','sd','n'),'-search':('cl','c','cd')
    }[state]
    # Nordic bind rune. Tiny paired diamonds indicate an active device.
    line(shadow,4,5,11,12,8,14)
    line(shadow,4,12,11,5,8,2)
    line(lit,4,4,11,11,8,14)
    line(lit,4,11,11,4,8,1)
    rect(shadow,8,1,8,14)
    rect(lit,7,1,7,14)
    rect(hi,7,1,7,6)
    rect(hi,4,4)
    rect(hi,4,11)
    if state=='-connected':
        for x in (2,13):
            rect(hi,x,7,x,8)
            rect(lit,x+1 if x==2 else x-1,7,x+1 if x==2 else x-1,8)
    if state=='-search':
        for x,y in ((1,8),(2,7),(13,7),(14,8)):
            rect(lit,x,y,x,y+1)
    if state=='-off':
        badge(cross)
    save('bluetooth'+state,ink=state!='-off')


def audio(level):
    blank()
    lit,mid,shade,hi=('s','sd','n','sl') if not level else ('a','ad','ash','al')
    # Speaker cabinet and a bevelled lavender cone.
    rect(shade,1,6,4,10)
    rect(lit,1,5,4,9)
    rect(hi,1,5,3,5)
    rect(shade,4,5,5,10)
    rect(mid,5,4,6,11)
    rect(lit,6,3,7,12)
    rect(hi,7,2,7,9)
    rect(lit,4,5,5,8)
    rect(hi,5,4,5,7)
    rect(hi,6,3)
    rect(mid,7,12)
    if level:
        lit='r' if level>3 else 'y'
        shade='v' if level>3 else 'o'
        rect(shade,9,6,9,9)
        rect(lit,9,6,9,8)
        if level>=2:
            rect(lit,10,4)
            rect(lit,11,5,11,9)
            rect(shade,10,10)
        if level>=3:
            rect('h' if level>3 else 'yw',12,2)
            rect(lit,13,3,13,4)
            rect(lit,14,5,14,9)
            rect(shade,13,10,13,11)
            rect(shade,12,12)
        save('volume'+str(level) if level<4 else 'volume-boost')
    else:
        line('v',10,6,14,10);line('v',14,6,10,10)
        line('r',10,5,14,9);line('r',14,5,10,9)
        path('h',(10,5),(14,5))
        save('volume0')


def cans(muted):
    blank()
    rect('s',4,2,11,3)
    rect('sl',5,1,10,1)
    rect('n',5,3,10,3)
    for x in (0,1):
        def band(col,x1,y1,x2,y2):
            if x:x1,x2=15-x2,15-x1
            rect(col,x1,y1,x2,y2)
        band('s',3,3,4,4)
        band('s',2,4,3,8)
        band('sl' if not x else 'sd',2,4,2,7)
        band('ash',1,8,4,13)
        band('ad',1,8,3,12)
        band('a',2,8,3,12)
        band('al',2,8,3,8)
        band('a',4,7,5,13)
        band('ad',5,8,5,13)
        band('ash',4,14,5,14)
        band('al',4,7,4,8)
    if muted:
        badge(cross)
    save('headphones-muted' if muted else 'headphones',ink=not muted)


def mic(state):
    blank()
    muted=state=='-muted'
    hi,lit,shadow=('sl','s','l') if muted else ('yw','y','o')
    # Gold capsule, two grill slots, U-shaped shock mount.
    rect(shadow,5,2,10,8)
    rect(shadow,6,1,9,9)
    rect(lit,5,2,9,7)
    rect(lit,6,1,8,8)
    rect(hi,6,1,8,1)
    rect(hi,5,2,5,6)
    rect('m',8,3,10,3);rect('m',8,5,10,5)
    for x in (3,12):
        rect('s',x,6,x,9)
        rect('sl',x,6)
    path('s',(4,10),(11,10))
    rect('s',5,11,10,11)
    rect('l',7,12,8,13)
    rect('s',5,14,10,14)
    if muted:badge(cross)
    if state in ('-high','-low'):
        rect('g',14,8,14,11)
        if state=='-high':
            rect('y',14,5,14,7);rect('r',14,3,14,4)
    save('mic'+state,ink=not muted)


def bolt():
    # Raised above the battery nose so all ten intervals stay readable.
    line('yw',13,1,9,6)
    line('y',13,2,10,6)
    rect('y',9,5,14,6)
    line('o',14,6,11,9)
    line('y',13,6,11,9)
    rect('yw',9,5,11,5)
    rect('i',13,1)


def battery(level,charging):
    blank()
    # Exactly ten horizontal pixels for ten battery intervals.
    hi,lit,shadow=('gl','g','gd') if level>3 else ('yw','y','o') if level>1 else ('h','r','v')
    frame='s' if level>1 or charging else 'r'
    rect('m',1,4,12,11)
    rect(frame,1,4,12,4)
    rect(frame,1,5,1,10)
    rect(frame,12,5,12,10)
    rect('l' if level>1 or charging else 'v',1,11,12,11)
    rect(frame,13,6,14,9)
    rect('l',14,8,14,9)
    rect('sl',1,4,5,4)
    rect('sl',1,5,1,6)
    rect('k2',2,5,11,10)
    if level:
        rect(lit,2,5,1+level,10)
        rect(hi,2,5,1+level,5)
        rect(shadow,2,9,1+level,10)
    if charging:
        shifted=Image.new('RGBA',sprite.size)
        shifted.paste(sprite,(0,2))
        sprite.paste(shifted,(0,0))
        badge(bolt)
    save(('charge' if charging else 'battery')+str(level),ink=not charging)


def extras():
    blank()
    for x in (4,10):
        rect('sl',x,1,x+1,5)
        rect('l',x+1,2,x+1,5)
    rect('o',2,5,13,8)
    rect('d',3,9,12,9)
    rect('o',4,9,11,10)
    rect('y',2,5,13,6)
    rect('yw',2,5,8,5)
    rect('y',3,7,5,8)
    rect('d',6,11,9,11)
    rect('s',7,12,8,14)
    rect('l',8,12,8,14)
    save('plug')
    blank()
    # Light catches the top of the coral ceramic ring.
    for right in (0,1):
        def pt(col,x1,y1,x2,y2):
            if right:x1,x2=15-x2,15-x1
            rect(col,x1,y1,x2,y2)
        pt('r',4,3,4,5);pt('r',3,4,3,6)
        pt('r',2,5,2,11);pt('r',1,6,1,10)
        pt('r',3,10,3,12);pt('r',4,11,4,13)
        pt('v',4,13,7,13);pt('v',6,14,7,14)
        pt('r',5,12,7,12)
        if not right:
            pt('h',4,3,4,4);pt('h',3,4,3,5);pt('h',2,6,2,7)
    rect('r',7,1,8,8)
    rect('h',7,1,7,6)
    save('power')
    blank()
    # A single leaf curves out from its stem.
    rect('g',4,6,13,10);rect('g',5,5,13,11)
    rect('g',7,4,13,4);rect('g',10,3,13,3)
    rect('g',12,2,14,6);rect('gl',14,1)
    rect('gl',3,8,4,11)
    rect('gl',5,5,7,5);rect('gl',7,4,10,4);rect('gl',10,3,12,3)
    rect('gd',5,11,11,12);rect('gd',6,13,9,13);rect('gd',11,10,12,11)
    rect('gd',13,7,13,9)
    line('gs',3,13,11,5);line('y',1,14,4,11)
    save('saver')
    blank()
    # A lantern flame with a cream centre.
    rect('v',2,9,13,11)
    rect('r',3,7,12,12)
    rect('r',4,8,11,13)
    rect('r',5,6,9,9)
    rect('r',6,4,9,8)
    rect('r',7,2,8,6)
    rect('r',7,1);rect('r',12,5,12,6)
    rect('o',6,6,8,8);rect('o',7,4,7,7)
    rect('o',4,9,11,12)
    rect('o',5,12,10,13)
    rect('y',5,10,9,13);rect('y',7,7,8,10)
    rect('yw',6,12,9,14);rect('i',7,11,8,13)
    save('performance')


def make():
    for i in range(5):wifi(i)
    for i in (True,False):wired(i)
    for i in ('','-connected','-off','-search'):bluetooth(i)
    for i in range(5):audio(i)
    for i in (False,True):cans(i)
    for i in ('','-muted','-low','-high'):mic(i)
    for i in (False,True):
        for level in range(11):battery(level,i)
    extras()


def preview():
    dest=ROOT/'preview'
    dest.mkdir(exist_ok=True)
    names=list(gallery.keys())
    order=[names[:11],names[11:22],names[-4:],names[22:33],names[33:44]]
    for suffix,bg in [('charcoal','#221f22'),('light','#e6dfcc')]:
        grid=Image.new('RGB',(22*11,22*5),bg)
        for row,batch in enumerate(order):
            for col,name in enumerate(batch):
                pic=gallery[name]
                grid.paste(pic,(col*22+3,row*22+3),pic)
        grid.save(dest/f'{suffix}-actual.png')
        grid.resize((grid.width*5,grid.height*5),Image.Resampling.NEAREST).save(dest/f'{suffix}.png')
    assert len({im.tobytes() for im in gallery.values()})==len(gallery)
    assert all(im.size==(16,16) and set(im.getchannel('A').tobytes())=={0,255} for im in gallery.values())
    print(len(names), 'unique opaque-grid sprites on transparent backgrounds.')


if __name__=='__main__':
    make()
    preview()
