"""Maplepreneur coffee breaks. Use draw(stem, seconds) to render any frame.

Drawn on a native 32-cell grid. Export stills by running this file in a blank
directory with Python and Pillow. No font or external artwork is required.
"""
from functools import lru_cache
from math import cos, sin, hypot, pi
from pathlib import Path
import json

from PIL import Image, ImageDraw, ImageColor, ImageChops


COLOURS = {
    'k':'1B1524', 'n':'13101F', 'b':'26233D', 'd':'44416B', 'm':'7168AA',
    'v':'AB9DF2', 'h':'DBC3FF', 'a':'78DCE8', 'i':'C7FFEF', 'w':'FFF7D9',
    'y':'FFD866', 'o':'FC9867', 'e':'B86146', 'r':'FF6188', 'R':'DC436D',
    's':'FFAF94', 'j':'682650', 'u':'FCFCFA', 'B':'2588FF', 'C':'429CFF',
    'D':'66B2FF', 'E':'9AD5FF', 'F':'2351BC', 'N':'202F80', 't':'34A4B8',
    'T':'246078', 'l':'D4D7F2', 'A':'9A99C3', 'f':'332C43', 'G':'1C6A61',
    'g':'169F72', 'L':'75DCA1', 'V':'7964B8', 'p':'EAC4FF', 'P':'4F3980',
}
INK = {k:ImageColor.getcolor('#'+v,'RGBA') for k,v in COLOURS.items()}
NAMES = [('Kimi','Kimi'),('GrokBot','Grok Bot'),('Dot','Dot')]
DRINKS = [('CoffeeSip','Coffee sip'),('Starbucks','Starbucks'),('BubbleTea','Bubble tea')]
ITEMS = [[name+drink, label+' · '+text] for name,label in NAMES for drink,text in DRINKS]


class Art:
    def __init__(self):
        self.im=Image.new('RGBA',(32,32))
        self.pen=ImageDraw.Draw(self.im)

    def dot(self,x,y,ink):
        self.pen.point((x,y),fill=INK[ink])

    def rect(self,x,y,X,Y,ink):
        self.pen.rectangle((x,y,X,Y),fill=INK[ink])

    def stamp(self,x,y,rows):
        for dy,line in enumerate(rows.split()):
            for dx,key in enumerate(line):
                if key!='.':
                    self.dot(x+dx,y+dy,key)

    def add(self,layer):
        alpha=layer.im.getchannel('A')
        mask=alpha
        for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)):
            mask=ImageChops.lighter(mask,ImageChops.offset(alpha,dx,dy))
        self.im.paste(INK['k'],(0,0,32,32),mask)
        self.im.alpha_composite(layer.im)


def pulse(t,peak,width):
    phase=abs((t-peak+2)%4-2)
    return (1+cos(pi*phase/width))/2 if phase<width else 0


def smooth(t,begin,end):
    return (1-cos(pi*max(0,min(1,(t-begin)/(end-begin)))))/2


@lru_cache(maxsize=12)
def shell(who,rad):
    part=Art()
    if who=='Dot':
        # Dot's asymmetric outline, reduced one step to fit the crown.
        edges=[(6,12),(4,15),(4,16),(2,17),(1,17),(0,17),(0,18),(0,19),
               (0,19),(1,19),(2,19),(1,18),(1,17),(2,16),(3,14),(6,13),(9,12)]
        cells={(x,y) for y,(left,right) in enumerate(edges) for x in range(left,right+1)}
        for x,y in cells:
            key='u'
            if (x+2,y+3) not in cells:key='l'
            if (x+1,y+1) not in cells and x>4:key='A'
            if (x-1,y-1) not in cells and y<=9 and x<16:key='w'
            part.dot(x+6,y+8,key)
    else:
        for y in range(-rad,rad+1):
            for x in range(-rad,rad+1):
                edge=rad+.44-hypot(x,y)
                if edge<0:continue
                if who=='GrokBot':
                    if edge<1.05:
                        key='v' if x+y<=-.7*rad else 'm' if x+y<0 else 'd'
                        if x+y< -1.15*rad:key='h'
                        if x>-.43*rad and y>=rad*.5 and x+y>0:key='a'
                        if y>=rad*.6 and x>rad*.15:key='i'
                    elif edge<2:key='v' if x+y>.84*rad else 'd' if y<0 or x<0 else 'm'
                    else:key='b' if hypot(x-1,y+1)>rad-3.8 else 'n'
                else:
                    u=hypot(x,y+.21*rad)
                    key='B' if u<=rad*.64 else 'C' if u<=rad*.88 else 'D' if u<=rad*1.11 else 'E'
                    if edge<.96:
                        key='F' if x+y>rad*.24 else 'D'
                        if x+y<-.90*rad:key='E'
                        if x+y>1.26*rad:key='N'
                    elif edge<1.9 and x+y>rad*.6:key='D'
                    if edge<1.65 and x+y< -rad*1.14:key='E'
                part.dot(15+x,15+y,key)
        k=round(rad*.68)
        for j in range(3):
            if hypot(k-j,k+j)<rad+.3:
                part.dot(15-k+j,15-k-j,'w' if who=='GrokBot' else 'i')
    tile=Art()
    tile.add(part)
    return tile.im


def head(scene,who,cx,cy,t,sipping,smiling,side=False,tea=False):
    dot=who=='Dot'
    grok=who=='GrokBot'
    rad=9 if side else 10
    scene.im.alpha_composite(shell(who,rad),(cx-15,cy-15))
    if dot:
        cap=Art()
        cap.stamp(cx-6,cy-12,"""
            ....wy.....
            wy..yy...wy
            yo.yyyyo.yo
            .yyyiayyyyo
            .wyyyyyyyo.
            ..ooooooo..
            ..wyyyyyo..
        """)
        scene.add(cap)
    for index in (-1,1):
        x=cx+3*index-1
        y=cy-1+(index*(-1 if grok else 0))
        if dot:y-=1
        if not side and sipping:y-=1
        if side:
            x-=int(dot or (who!='Dot' and not tea))
            if not dot:y-=1
        color='k' if dot else 'w' if grok else 'u'
        if sipping:
            shape='c..c .cc.'
        elif smiling:
            shape='.cc. cccc c..c'
        elif abs(t-3.57)<.08:
            shape='ccc'
        else:
            shape='.kk. kffk kufk kffk .kk.' if dot else 'ww. ww. .ww .ww .ii' if grok else '.u. uuu uuu uuu .u.'
            y-=2
        scene.stamp(x-int(dot),y,shape.replace('c',color))
    if smiling:
        scene.stamp(cx-1,cy+2,'k.k .k.' if dot else 'w.w .w.')
    elif tea:
        scene.stamp(cx+1,cy+2,'.kk. k..k .kk.')
    if sipping and not tea:
        scene.rect(cx-6,cy+1,cx-5,cy+1,'r')


def paw(scene,who,x,y):
    mitten=Art()
    if who=='Dot':
        rows='.wu. wuuu luul .lA.'
    elif who=='Kimi':
        rows='.ED. DCCB CBBF .FF.'
    else:
        rows='.hv. vbbd mbbd .dd.'
    mitten.stamp(x,y,rows)
    scene.add(mitten)


def glint(scene,x,y,tone,intensity):
    if intensity<.2:return
    if intensity>.42:
        scene.rect(x-1,y,x+1,y,tone)
        scene.rect(x,y-1,x,y+1,tone)
    scene.dot(x,y,'w')


def steam(scene,x,y,t,length=9):
    # Two offset curls taper at different heights.
    wrap=smooth(t,0,.25)*(1-smooth(t,3.77,4))
    t=4+t-4 if t<3.77 else 4-(4-t)*wrap
    if t<.25:t*=wrap
    for j in range(2):
        phase=pi*(t+j*.14)
        for i in range(length):
            xx=x+4*j+round(1.2*sin(phase-i*.88))
            yy=y-i
            if yy>1 and (i+round(t*6)+j*3)%12!=0:
                scene.dot(xx,yy,'w' if (i+j)%4 else 'i')


def hot(scene,who,t):
    lift=smooth(t,.37,1.19)-smooth(t,1.92,2.62)
    sip=pulse(t,1.49,.76)
    grin=pulse(t,2.92,.56)
    cx=13+round(lift)
    cy=(14 if who=='Dot' else 12)+round(lift)
    head(scene,who,cx,cy,t,sip>.13,grin>.32)
    x=5
    y=18-round(2*lift)
    steam(scene,22,y-2,t,10)
    cup=Art()
    # A teal diner mug with an open handle and a cream heart poured into the foam.
    cup.stamp(x+16,y+2,"""
        .aaaaaa..
        aiiiiiat.
        aa....att
        aa....att
        aa....atT
        aa..aatT.
        aattttT..
        .TTTTT...
    """)
    cup.stamp(x,y+1,"""
        .aaaaaaaaaaaaaaat.
        aaaaaaaaaaaaaaaatt
        aaaaaaaaaaaaaaaatt
        iaaaaaaaaaaaaatttT
        iaaaaaaaaaaaattttT
        iiaaaaaaaaattttttT
        .iaaaaaaaattttttT.
        .ttttttttttttttTT.
        ..tttttttttttTTT..
        ...TTTTTTTTTTTT...
        .....tttttttt.....
    """)
    cup.stamp(x,y,"""
        ...wwwwwwwwwwww...
        .wwoyyeeeeeeeeoww.
        wwoeeewweewweeeeow
        woeeewwwwwwwweeeow
        wwoeeewwwwwweeeoow
        .wwoeeeewweeeeoww.
        ...wwwwwwwwwwww...
    """)
    scene.add(cup)
    paw(scene,who,3,y+4)
    if 2.42<t<3.67:
        s=Art()
        s.stamp(23,6-round(2*grin),'.rr.rr. rrrrrrR rrrrrRR .rrrRR. ..rRR.. ...R...')
        scene.add(s)


def takeout(scene,who,t):
    lift=smooth(t,.49,1.22)-smooth(t,1.94,2.68)
    sip=pulse(t,1.58,.65)
    grin=pulse(t,2.89,.62)
    cx=11+round(lift)
    cy=(14 if who=='Dot' else 12)
    head(scene,who,cx,cy,t,sip>.06,grin>.34,True)
    x=15-round(2*lift)
    y=14-round(lift)
    steam(scene,x+8,y-2,t,7)
    cup=Art()
    # Black commuter lid, a white tapered body, and a round two-tone green seal.
    cup.stamp(x,y,"""
        ...bbbbbbbbb...
        ..bdmmmdbbbnb..
        .bbbbbbbbbbbbb.
        ddddbbbbbbbbbbn
        .wuuuuuuuuullA.
        .wuuuuuuuuullA.
        .wuuuuuuuuullA.
        ..wuuuuuuullA..
        ..wuuuuuuullA..
        ..wuuuuuuullA..
        ..wuuuuuuullA..
        ..wuuuuuuullA..
        ...wuuuuullA...
        ...wuuuuullA...
        ...wwwwwlllA...
        ....llAAAAA....
    """)
    cup.stamp(x+3,y+5,"""
        ..ggggg..
        .gggwggg.
        gggwwwggG
        ggwuuuwgG
        gwgguggwG
        gwggwggwG
        ggwwwwwGG
        .gGwGwGG.
        ..GGGGG..
    """)
    scene.add(cup)
    paw(scene,who,x-2,y+8)
    glint(scene,26,5,'g',grin)
    glint(scene,4,24,'g',pulse(t,3.16,.4))


def tea(scene,who,t):
    lift=smooth(t,.32,.74)-smooth(t,2.37,2.93)
    grin=pulse(t,3.07,.6)
    sipping=.93<t<1.49 or 1.88<t<2.51
    cx=11+round(lift)
    cy=14 if who=='Dot' else 12
    head(scene,who,cx,cy,t,sipping,grin>.3,True,True)
    x=15-round(lift)
    y=15-round(lift)
    cup=Art()
    # A clear tumbler, lavender milk tea and inky pearls.
    cup.stamp(x,y,"""
        .iiiiiiiiiiiia.
        aaaaaaaaaaaaaat
        .ttttttttttttT.
        .wppppppppppvV.
        .wppppppppppvV.
        .wppppppppppvV.
        .wppppppppppvV.
        ..wppppppppvV..
        ..wppppppppvV..
        ..wppppppppvV..
        ..wvvvvvvvvvV..
        ...vvvvvvvvV...
        ...vvvvvvvvV...
        ...wwwwvvvvV...
        ....vvvvvvV....
    """)
    for i in range(3,3+round(2*pulse(t,1.75,1.43))):
        cup.rect(x+2,y+i,x+11,y+i,'h')
    for i,(xx,yy) in enumerate(((4,10),(7,11),(10,10),(5,7),(9,7))):
        phase=(t-1.03-(i-3)*1.04)%4
        step=round(5*smooth(phase,0,.36)) if 0<=phase<.36 and i>=3 else 0
        if i>=3 and .36<=phase<.8:continue
        cup.stamp(x+xx,y+yy-step,'kk kk')
    scene.add(cup)
    paw(scene,who,x-2,y+8)
    # A striped bendy straw joins the mouth to the tea.
    straw=Art()
    xx=x+7
    start=cx+3
    top=cy+2
    stop=top-3
    if grin>.21:
        start+=round(4*grin)
    for i in range(3):
        straw.rect(start+i,top-i,start+i+1,top-i+1,'r' if i<2 else 'w')
    straw.rect(min(start+2,xx),stop,xx+1,stop+1,'r')
    if start+4<xx:straw.rect(start+3,stop,start+4,stop+1,'w')
    for i in range(y-stop):
        straw.rect(xx,stop+i,xx+1,stop+i,'w' if i%4>=2 else 'r')
    for peak in [1.39,2.43]:
        frac=(t-peak)/.28
        if 0<frac<1:
            straw.dot(round(xx-(xx-start)*frac),stop+1,'k')
    scene.add(straw)
    glint(scene,27,8,'a',grin)


def draw(name,t):
    """Return a transparent 32 × 32 frame at a time in seconds."""
    prefix=next(p for p,_ in NAMES if name.startswith(p))
    kind=name[len(prefix):]
    scene=Art()
    action={'CoffeeSip':hot,'Starbucks':takeout,'BubbleTea':tea}[kind]
    action(scene,prefix,t%4)
    return scene.im


def export():
    sheet=Image.new('RGB',(3*222,3*272),'#2D2A2E')
    pen=ImageDraw.Draw(sheet)
    for i,(key,label) in enumerate(ITEMS):
        frame=draw(key,0)
        print(key,len(frame.getcolors())-1,frame.getbbox())
        frame.save(key+'.png',optimize=True)
        x=222*(i%3)
        y=272*(i//3)
        for s,xx,yy in [(192,x+15,y),(32,x+8,y+212),(64,x+51,y+192),(32,x+120,y+212),(64,x+158,y+192)]:
            image=frame.resize((s,s),Image.Resampling.NEAREST)
            if s==32 and xx>x+111:pen.rectangle((x+111,y+192,x+221,y+256),fill='#FFF7D9')
            sheet.paste(image,(xx,yy),image)
        pen.text((x+111,y+264),key,anchor='mm',fill='#FFD866')
    sheet.save('preview.png')
    Path('items.json').write_text(json.dumps(ITEMS,ensure_ascii=False,indent=2)+'\n')


if __name__=='__main__':
    export()
