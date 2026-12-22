"""Twelve little observations of Evie, hand drawn in honey, cream and plum."""
from math import cos, sin, tau

from .critters import Sprite, CURLS


# Fur markings remain in the same place even when the ear perks or her chin drops.
HEAD = (
    '.......yffwyy',
    '....ffyfwyfyayff',
    '...fyfyyaaaaaayfy',
    '..fyyaaaaaaaaacayf',
    '.yaaaaaaaaaaaaccayy',
    'fyaaaaaaaaaaaaaccay',
    'yaaaaaaaaaaaaaaaccac',
    'yaaaaayaayaaaaaaaccc',
    'caaccccaaaaaaccacddd',
    'dcaaaaaaayffyaacccdh',
    'hcaaaaaayfwwfyaaacdh',
    'hcaaaaayfwwwffyaacdh',
    'hdcaacyfwfffffyyacdh',
    'hdccaafwfffffffyacdh',
    'hddcaaffffffffyyacdh',
    '.hdcayfffffffffacdh',
    '.hddcaaffffffyyacdh',
    '..hdcaayyyyyyyaadh',
    '...hddcayyyyyaach',
    '....bhhacffffcdb',
    '.....bhdyffyadh',
    '.......hcccch',
)
LEFT = ('.....ya','....fyac','...fyaac','..fyaccd','..yaccdh','.fyacadh',
        '.facdadh','.yacdcdh','fyacacdh','yyadach','facdacd','yacadhd',
        'ycdcadh','acdacdh','cdacdh','dcdhbh','.dhb.h')
EYES = {
    'open': ('.hbbh','bwkkb','bkkkb','.hbh.'),
    'closed': ('aacca','hbbbh','.hdh.'),
    'happy': ('.hbh.','bbabb','ha.a.'),
    'wide': ('.bbb.','bwkkb','bkkkb','bhkkb','.bwb.'),
    'beg': ('.bbbb.','bwwkkb','bwwkkb','bkkkkb','bkkwhb','.hddh.'),
    'left': ('.bbbb.','bwkkwf','bkkkwf','.hhbw.'),
    'right': ('.bbbb.','fwkkwb','fwkkkb','.wbhh.'),
    'wink': ('...bh','.bb..','bbbbb','...bh'),
    'heart': ('.pp.pp.','psppppr','ppppppr','.ppppr.','..ppr..','...r...'),
}


def muzzle(put, x, y, mouth, amount):
    # y is the top of her rose-brown nose.
    put(x-5,y-2,'...fwwwff','..fwfffyyf','.fwdssddhy','.ffhbhbhhf','.fffhhhhhfy','..fyfhbfyy')
    lip = y+4
    if mouth=='grin':
        put(x-4,lip-1, 'b...b...b','hbbbbbbbh','.bkkkkkb.','..brppb..','...prr')
    elif mouth=='pant':
        put(x-4,lip,'b..b.b..b','.bbbpbbb.','..bprrb')
        put(x-2,lip+2,'bsppr','bsprr','.prr' if amount else '.rr.')
        if amount:put(x-1,lip+5,'rr')
    elif mouth=='oh':
        put(x-2,lip,'.bbb','bkkkb','bkkkb','.brb.')
    elif mouth=='yawn':
        put(x-4,lip, '.bbbbbbb','bkkkkkkkb','bkkkkkkkb')
        for i in range(amount):put(x-4,lip+3+i,'bkkkkkkkb')
        put(x-4,lip+3+amount,'ybkrrrkby','.fbpppbf.','..hrrrh..','...ddd')
        put(x-3,lip+6+amount,'.dyfyd','..yy.',edge=True)
    elif mouth=='tongue':
        put(x-3,lip,'bbbhbbb','..spp..')
        if amount:put(x-1,lip+2,'prr')
    elif mouth=='frown':
        put(x-4,lip, '..hhbhh..','.bb...bb.','h.......h')
    elif mouth=='smile':
        put(x-4,lip-1,'b...b...b','.bbbhbbb.','...rrr')
    else:
        put(x-3,lip,'hhbbbhd','..hcd..')


def head(s, top, tilt, perk):
    s.stamp(6,top,*HEAD,edge=True)
    y=top+4+tilt-perk
    s.stamp(2,y,*LEFT,edge=True)
    s.stamp(9,y+1,'ac','cc','d')
    y=top+3-tilt
    s.stamp(23,y,*CURLS,edge=True)
    s.stamp(21,y,'aa','aca','acc','cc','cc','cd','dc','dc','hc','hd','hd','hd','hd','dd')
    s.stamp(10,top+10+tilt,'ac','ca','ca','da')
    s.stamp(21,top+10-tilt,'cc','ca','da')


def eyes(s, name, y, tilt, shift, mode, blink):
    put=s.stamp
    for i,x in enumerate((8,18)):
        x+=shift
        cy=y+(tilt if i==0 else -tilt)
        kind='closed' if blink else mode
        if name=='Wink' and not i and not blink and mode=='open':
            kind='wink'
        if name=='Grumpy':
            put(x,cy-2,*(['hb','..bb','....b'] if not i else ['...bh','.bb','b']))
        if name=='PuppyEyes':
            put(x,cy-2,*(['...dh','..d'] if not i else ['hd','..d']))
        if kind=='heart':
            put(x-1,cy-1,*EYES[kind],edge=True)
        else:
            put(x,cy-int(kind=='beg'),*EYES[kind])


def sparkle(put, x, y, big, shade='y'):
    if big:put(x-1,y-1,'.'+shade,shade+'w'+shade,'.'+shade)
    else:put(x,y,'w')


def draw(name, seconds):
    s=Sprite()
    put=s.stamp
    t=seconds%4
    a=t*tau/4
    n=name.removeprefix('Evie')
    blink=1.27<t<1.4 or 3.51<t<3.63
    shift=tilt=perk=amount=0
    top=5+round(.62*sin(2*a))
    mode,mouth='open','neutral'
    if n=='SideEye':
        top=7+int(1.85<t<2.7)-int(.68<t<1.32)
        perk=int(.46<t<.82 or 2.85<t<3.32)
        shift=-1
        mode='right' if t<1.33 or t>3.35 else 'left' if 1.52<t<3.12 else 'open'
    elif n=='HeadTilt':
        tilt=round(2.1*cos(a))
        perk=int(abs(tilt)==2)
        mode='wide'
        shift= -1 if tilt>0 else 1
        mouth='tongue'
    elif n=='HeartEyes':
        top=6-round(cos(2*a))
        perk=int(cos(4*a)>.5)
        blink=False
        mode,mouth='heart','smile'
        amount=int(cos(a*4)>.1)
    elif n=='LaughCry':
        top=5-round(1.35*cos(6*a)) if t<2.5 or t>3.45 else 6
        perk=int(cos(6*a-.6)>.45)
        mode,mouth='happy','grin'
        if 2.55<t<3.28:mode,mouth='closed','smile'
        blink=False
    elif n=='PuppyEyes':
        top=5+int(1.1<t<2.2)
        tilt=int(2.6<t<3.5)
        mode,mouth='beg','frown'
    elif n=='Grumpy':
        top=6+int(.55<t<.98 or 2.6<t<3.15)
        shift=round(.7*sin(8*a)) if t<.65 or 2<t<2.65 else 0
        mode,mouth='open','frown'
        perk=int(1<t<1.33 or 3.2<t<3.5)
    elif n=='Shock':
        startled=t<1.6 or t>3.32
        top=3+int(.8<t<1.6)+int(1.48<t<1.6) if startled else 5+int(1.95<t<3.13)
        perk=2-int(.2<t<1.6) if startled else 0
        mode,mouth=('wide','oh') if startled else ('open','neutral')
    elif n=='Sweat':
        top=6+round(.67*sin(4*a))
        mode,mouth='happy','grin'
        if 1.2<t<2.1:mode,mouth='left','smile'
    elif n=='Shades':
        mouth='smile'
        top=5+round(sin(a*3))
        tilt=1
    elif n=='Wink':
        mode,mouth='open','smile'
        tilt=1
        blink=1.46<t<1.58 or 3.65<t<3.79
        if .65<t<2 or 2.7<t<3.6:
            mode='wide'
            tilt=0
        else:
            perk=1
    elif n=='Blep':
        top=5+round(.65*sin(3*a))
        mode='happy' if cos(a)>.4 else 'open'
        mouth='pant' if cos(a)>-.7 else 'tongue'
        amount=int(cos(a*6)>0)
        perk=amount
    elif n=='Yawn':
        big=cos(a)>.02
        amount=round(max(0,2*cos(a)))
        top=3 if big else 5+int(cos(a)<-.35)
        mode,mouth=('closed','yawn') if big else ('closed' if cos(a)<-.45 else 'open','neutral')
        blink=False
    else:raise KeyError(name)
    head(s,top,tilt,perk)
    eyes(s,n,top+8,tilt,shift,mode,blink)
    muzzle(put,16+(1 if tilt>1 else -1 if tilt<0 else 0)+shift,top+13,mouth,amount)
    if n=='SideEye':
        # Chin on the blue cushion, just like the reference photo.
        put(3,26,'...eeeeeggggggggggeeeee','eengnnnnnnnnnnnnnnnnnnnggx',
            'nnnnnnnngggggggggggggggxxx','ggggggxxxxxxxoooxxxxxxxxxx',edge=True)
        put(4,24,'.yfff','fyaayc','ayadcc','cdddh',edge=True)
        put(22,24,'.yfy.','fyaac','ayadc','cddh',edge=True)
        put(8,top+6-int(.6<t<1.3),'..hhd')
    if n=='HeadTilt':
        x=24 if tilt>=0 else 3
        put(x,2+int(not perk),'.iiii','iw..ii','...ii','..i','..i','..','..i',edge=True)
    if n=='HeartEyes':
        for x,phase in [(3,0),(24,.6)]:
            f=(t/2+phase+.36)%1
            if f<.86:
                y=7-round(f*6)
                if f<.5:put(x,y,'.p.p','ppppr','.ppr','..r',edge=True)
                else:put(x+1,y,'p.p','ppr','.r',edge=True)
        if amount:put(14,top+18,'bsprb','.prr')
    if n=='LaughCry':
        for x,phase in [(6,.1),(23,.55)]:
            d=(t+.25+phase)%1
            y=top+10+round(8*d*d)
            put(x,y,'.e.','eii','iiv','.v.',edge=True)
            if d<.43:put(x-2 if x<10 else x+4,y-2,'i','e')
    if n=='PuppyEyes':
        for j,x in enumerate((9,19)):
            put(x,top+12+(tilt if not j else -tilt),'ewii')
            if not blink and cos(3*a+j)>.35:put(x+2,top+9+(tilt if not j else -tilt),'w')
        d=(t+.45)%2
        if d<1.25:put(9,top+13+round(4*d*d),'i','ei','i')
        dy=int(cos(a*6)>.2)
        put(10,24-dy,'.fyy..fyy','fwyyaffyac','fayacfyacd','ayacdyaacd','.cddhcdhd',edge=True)
    if n=='Grumpy':
        put(22,3,'rr.rr','.r.r.','.....','.r.r.','rr.rr',edge=True)
        for x in [2,25]:
            f=(t+.15)%2
            if f<.75:
                y=21-round(f*6)
                put(x,y,'.ww.','weeew','eene','.n' if x==2 else '..n',edge=True)
    if n=='Shock':
        if startled:
            put(3,3+int(.7<t<1.6),'yy','yw','yy','.y','..','.y',edge=True)
            put(25,2+int(.5<t<1.6),'..pp','.sp','.p','pp','..','p',edge=True)
    if n=='Sweat':
        f=(t+.37)%2
        if f<1.72:
            y=3+round(f*f*5)
            put(23,y,'..i','..ii','.eii','.wiii','iwiiiv','iiiiv','.vvv',edge=True)
    if n=='Shades':
        y=top+7+(4 if 1.6<t<2.48 else 0)
        put(6,y,'kkkkkkkkkkkkkkkkkkkk','kttxxttokkkkttxxttok','.ttxtoook..kttxtooo.',
            '.kttoook....kttoook.','..koook......koook..','...kkk........kkk...',edge=True)
        off=round(2*cos(2*a))
        for x in (10,21):
            put(x+off,y+1,'.vi','vi')
        if cos(a*2)>.57:sparkle(put,24,y,cos(a*2)>.86,'i')
        put(9,top+20,'rpppppppppprr','.rrrrrrrrrr.','.....yy','.....yw',edge=True)
    if n=='Wink':
        if mode=='open':
            put(3,4+round(sin(4*a)),'.p..p','pspppr','pppppr','.pppr','..pr',edge=True)
            sparkle(put,26,6,cos(4*a)>.3)
        put(8,top+13,'sps')
        put(21,top+12,'sps')
    if n=='Yawn':
        put(23,3,'llll','..v','.v','vvvv',edge=True)
        if cos(a)>.05:put(27,8-round(3*cos(a)),'vvv','.v','vvv',edge=True)
    return s.im


ITEMS = [('EvieSideEye', 'Evie · Side-eye'),
         ('EvieHeadTilt', 'Evie · Head tilt'),
         ('EvieHeartEyes', 'Evie · Heart eyes'),
         ('EvieLaughCry', 'Evie · Laughing tears'),
         ('EviePuppyEyes', 'Evie · Puppy eyes'),
         ('EvieGrumpy', 'Evie · Grumpy'),
         ('EvieShock', 'Evie · Big surprise'),
         ('EvieSweat', 'Evie · Nervous grin'),
         ('EvieShades', 'Evie · Too cool'),
         ('EvieWink', 'Evie · Wink'),
         ('EvieBlep', 'Evie · Tongue out'),
         ('EvieYawn', 'Evie · Big yawn')]
