"""Maplepreneur · Kimi and Grok Bot reaction sprites.

Pass a complete stem and time in seconds to draw(name, t). Each four-second
sequence is drawn directly on the 32-cell grid, including all facial changes.
Run this file with Pillow in a clean directory to save the native stills and
items.json. The renderer needs no external art, fonts or configuration.
"""
from functools import lru_cache
from math import cos, sin, hypot, tau
from PIL import Image, ImageDraw, ImageColor

COLOURS = dict(
    k="1B1524", n="13101F", b="26233D", d="44416B", m="7168AA",
    v="AB9DF2", h="DBC3FF", a="78DCE8", i="C7FFEF", w="FFF7D9",
    y="FFD866", o="FC9867", p="FF6188", r="DC436D", s="FFAF94",
    j="8F2548", R="FC374B", g="75B354", l="A9DC76", u="FCFCFA",
    B="2588FF", C="429CFF", D="66B2FF", E="9AD5FF", F="2351BC", N="202F80",
    t="34A4B8", z="5C417E", L="EEFBAB",
)
INK={key:ImageColor.getrgb('#'+value)+(255,) for key,value in COLOURS.items()}
LABELS=[
    ('Baking','baking'),('HeartEyes','heart eyes'),('Angry','angry'),
    ('Joy','joy'),('Laugh','laughing'),('Sick','sick'),('Sad','sad'),
    ('Sweat','nervous smile'),('LaughCry','laughing to tears'),
    ('Shock','shocked'),('Wink','wink'),('Mischief','mischief'),
]
items=[[prefix+stem,display+' '+label]
       for prefix,display in [('Kimi','Kimi'),('GrokBot','Grok Bot')]
       for stem,label in LABELS]


class Grid:
    def __init__(self):
        self.im=Image.new('RGBA',(32,32))
        self.pen=ImageDraw.Draw(self.im)

    def dot(self,x,y,c):
        self.im.putpixel((x,y),INK[c])

    def rect(self,x,y,X,Y,c):
        self.pen.rectangle((x,y,X,Y),INK[c])

    def block(self,x,y,X,Y,c):
        self.rect(x+1,y,X-1,Y,c)
        self.rect(x,y+1,X,Y-1,c)

    def circle(self,x,y,r,c):
        self.pen.ellipse((x-r,y-r,x+r,y+r),INK[c])

    def stamp(self,x,y,rows,mirror=False):
        for dy,row in enumerate(rows.split('/')):
            if mirror: row=row[::-1]
            for dx,c in enumerate(row):
                if c!='.': self.dot(x+dx,y+dy,c)

    def add(self,layer):
        self.im.alpha_composite(layer.frame())

    def frame(self):
        result=Image.new('RGBA',(32,32))
        x0,y0,X,Y=self.im.getbbox()
        for x in range(x0,X):
            for y in range(y0,Y):
                if self.im.getpixel((x,y))[3]:
                    for dx,dy in ((1,0),(0,1),(-1,0),(0,-1)):
                        result.putpixel((x+dx,y+dy),INK['k'])
        result.alpha_composite(self.im)
        return result


@lru_cache(maxsize=24)
def shell(bot,r):
    """Glass-blue fruit or obsidian core, with hand-stepped bands of light."""
    g=Grid()
    for y in range(-r,r+1):
        for x in range(-r,r+1):
            edge=r+.44-hypot(x,y)
            if edge<0: continue
            if bot:
                if edge<1.05:
                    tone='v' if x+y<=-.70*r else 'm' if x+y<0 else 'd'
                    if x+y< -r*1.15: tone='h'
                    if x> -r*.43 and y>=r*.5 and x+y>0: tone='a'
                    if y>=r*.6 and x>r*.15: tone='i'
                elif edge<2:
                    tone='d' if y<0 or x<0 else 'm'
                    if x+y>.84*r: tone='v'
                else: tone='b' if hypot(x-1,y+1)>r-3.8 else 'n'
            else:
                dist=hypot(x,y+.21*r)
                tone='B' if dist<=r*.64 else 'C' if dist<=r*.88 else 'D' if dist<=r*1.11 else 'E'
                if edge<.96:
                    tone='F' if x+y>r*.24 else 'D'
                    if x+y<-.90*r: tone='E'
                    if x+y>1.26*r: tone='N'
                elif edge<1.9 and x+y>r*.60: tone='D'
                if edge<1.65 and x+y< -r*1.14: tone='E'
            g.dot(15+x,15+y,tone)
    i=round(r*.68)
    for j in range(3):
        if hypot(i-j,i+j)<r+.3:
            g.dot(15-i+j,15-i-j,'w' if bot else 'i')
    return g.frame()


def pulse(t,mid,width):
    """Raised cosine envelope, periodic at the four-second seam."""
    d=abs((t-mid+2)%4-2)
    return (1+cos(d*tau/(2*width)))/2 if d<width else 0


def star(g,x,y,strength,hue='y'):
    if strength<.08: return
    if strength<.3:
        g.dot(x,y,hue)
    elif strength<.69:
        g.stamp(x-1,y-1,'.X./XwX/.X.'.replace('X',hue))
    else:
        g.stamp(x-2,y-2,'..X../..w../XwwwX/..w../..X..'.replace('X',hue))


def heart(g,x,y,r=3):
    if r==1: g.stamp(x-1,y-1,'p.p/prr/.r.')
    if r==2: g.stamp(x-2,y-2,'ss.pp/wpprr/pprrr/.rrr./..r..')
    if r==3: g.stamp(x-3,y-3,'.ss.pp./swppppr/ppppprr/pppprrr/.pprrr./..rrr../...r...')
    if r==4: g.stamp(x-4,y-4,'.sss.ppp./swwpppppr/swppppppr/ppppppprr/pppppprrr/.ppprrrr./..prrrr../...rrr.../....r....')


def droplet(g,x,y,size=2):
    if size==1: g.stamp(x-1,y-1,'.i./iat/.tt')
    if size==2: g.stamp(x-2,y-3,'..i../.iaa./.uaa./iuaat/iaaat/.att.')
    if size==3: g.stamp(x-3,y-4,'...i.../..iaa../..iaa../.iuaat./iuaaatt/iuaaatt/.aaatt./..ttt..')


def eyes(g,x,y,bot,attitude,tilt=0,blink=False):
    white='w' if bot else 'u'
    for side in (-1,1):
        X=x+side*4
        Y=y+side*tilt
        mirror=side==1
        if blink:
            g.stamp(X-2,Y,'.www./i...i'.replace('w',white))
            continue
        if attitude=='sweet':
            art='ww./ww./.ww/.ww/.ii' if bot else '.u./uuu/uuu/uuu/.i.'
            g.stamp(X-1,Y-2,art)
        if attitude=='joy':
            g.stamp(X-2,Y-1,'.www./ww.ww/i...i'.replace('w',white))
        if attitude=='laugh':
            g.stamp(X-2,Y-2,'ww.../.www./...ww/.www./ii...'.replace('w',white),mirror)
        if attitude=='tired':
            g.stamp(X-2,Y-1,'...ww/.www./ii...'.replace('w',white),mirror)
        if attitude=='sad':
            g.stamp(X-2,Y-3,'...ww/.www./w..../.wwi./.www./.iaa.'.replace('w',white),mirror)
        if attitude=='angry':
            g.stamp(X-3,Y-3,'rr...../.rrr.../..rrr../.ww.rrr/.wwi.../..ii...'.replace('w',white),mirror)
        if attitude=='shock':
            g.stamp(X-2,Y-3,'.www./wwwww/wwkww/wwkww/iiiii/.iii.'.replace('w',white))
        if attitude=='sly':
            g.stamp(X-3,Y-2,'hh...../.hh..../..www../..iww../...ii..'.replace('w',white),mirror)


def mouth(g,x,y,openness=0):
    # Teeth and tongue remain visible against both the dark and bright faces.
    if openness==0:
        g.stamp(x-3,y,'w.....w/.wwwww./..ppp..')
        return
    upper=y
    width=3 if openness<3 else 4
    lower=y+2+openness
    g.block(x-width-1,upper,x+width+1,lower,'j')
    g.block(x-width,upper,x+width,lower-1,'k')
    g.rect(x-width+1,upper,x+width-1,upper,'w')
    g.rect(x-2,lower-1,x+2,lower-1,'p')
    g.rect(x-1,lower,x+1,lower,'r')
    if openness>=3: g.rect(x-2,lower-2,x+1,lower-2,'s')


def baking(g,bot,t,p):
    # Kimi stirs a bowl. Grok pulls out a tray and flips a chocolate chip cookie.
    cy=15+round(sin(p*2))
    cx=15+round(.85*sin(p*2))
    g.im.alpha_composite(shell(bot,10),(cx-15,cy-15))
    eyes(g,cx+round(1.2*cos(2*p)),cy,bot,'sweet',-1 if bot else 0,pulse(t,2.7,.17)>.4)
    cap=Grid()
    x=cx-1 if bot else cx+1
    y=cy-10
    cap.block(x-6,y+3,x+6,y+6,'i')
    cap.rect(x-6,y+6,x+6,y+6,'u')
    for dx,dy in [(-5,2),(5,2),(0,1)]:
        cap.circle(x+dx,y+dy+1,3,'i')
        cap.circle(x+dx,y+dy,3,'u')
    cap.rect(x-4,y+5,x+5,y+5,'a')
    cap.rect(x-6,y+5,x+6,y+5,'a')
    cap.rect(x-3,y+2,x-3,y+4,'i')
    cap.rect(x+3,y+2,x+3,y+4,'i')
    g.add(cap)
    obj=Grid()
    if bot:
        dx=round(1.4*sin(2*p))
        obj.block(4+dx,24,26+dx,28,'d')
        obj.rect(5+dx,25,25+dx,26,'v')
        for j in (-1,0,1):
            x=15+dx+7*j
            y=23-(round(5*pulse(t,1.1,1)) if j==1 else round(4*pulse(t,3.0,.9)) if j==-1 else 0)
            obj.block(x-3,y-2,x+3,y+2,'o')
            obj.block(x-3,y-3,x+2,y+1,'y')
            obj.stamp(x-2,y-2,'w.o../...b./b...b/..b..',cos(2*p)<0)
        star(g,27,14,pulse(t,1.05,.58))
        star(g,4,14,pulse(t,3,.58))
    else:
        x=15+round(3*cos(3*p))
        tip=25+round(2*cos(3*p))
        for j in range(8):
            a=x+round((tip-x)*j/7)
            obj.rect(a,23-j,a+1,23-j,'o')
            obj.dot(a,23-j,'y')
        obj.block(tip-1,14,tip+2,17,'o')
        obj.rect(tip,14,tip+1,16,'y')
        for j in range(7):
            cut=[0,0,1,1,2,3,4][j]
            obj.rect(6+cut,22+j,24-cut,22+j,'r')
            obj.rect(6+cut,22+j,20-cut,22+j,'p')
        obj.block(5,20,25,22,'w')
        obj.rect(8,20,22,20,'y')
        obj.rect(x-2,20,x+1,20,'w')
        obj.rect(9,23,11,24,'s')
        obj.rect(10,25,12,25,'s')
        star(g,4,16,.5+.5*sin(3*p))
    g.add(obj)


def draw(name,t):
    """Render one frame, using absolute loop time so any frame can be sought."""
    bot=name.startswith('GrokBot')
    suffix=name[7:] if bot else name[4:] if name.startswith('Kimi') else ''
    # End on the starting pose even at 12 fps. Leave a two-frame rest at
    # normal website playback speed, with the same beat for every export.
    t=(t%4)*4/3.91
    if t>=4: t=0.
    p=t*tau/4
    # A slightly different rhythm, gaze and lean for each character.
    mirror=-1 if bot else 1
    a=p+(0.23 if bot else 0)
    g=Grid()
    if suffix=='Baking':
        baking(g,bot,t,p)
        return g.im
    x,y=15,16
    r=11
    tilt=0
    if suffix=='HeartEyes':
        love=max(pulse(t,0,.43),pulse(t,.59,.23),pulse(t,2,.45),pulse(t,2.59,.23))
        y+=1-round(2*love)
        x+=round(sin(a))
        r=11+int(love>.73)
    elif suffix=='Angry':
        rage=max(pulse(t,.55,.68),pulse(t,2.7,.90))
        x+=round(1.4*sin(14*p)*rage)
        y+=1-round(2*rage)
        r=11+int(rage>.72)
    elif suffix=='Joy':
        leap=max(pulse(t,.6,.52),.67*pulse(t,1.43,.35),pulse(t,2.91,.71))
        y=18-round(5*leap)
        x+=round(1.55*sin(2*a))
        tilt=round(.65*sin(2*a))
    elif suffix=='Laugh':
        bounce=(1+cos((5 if bot else 6)*p))*.5
        x+=round(1.3*sin(2*a))
        y=17-round(3*bounce)
        tilt=round(sin(2*a))
    elif suffix=='Sick':
        cough=max(pulse(t,1.32,.30),pulse(t,1.86,.28),pulse(t,3.23,.42))
        x=13+int(sin(a)>.3)
        y=16+round(2*cough)
        tilt=-1 if bot else 0
    elif suffix=='Sad':
        y+=round(1.45*sin(a))
        x+=round(.67*cos(a))
    elif suffix=='Sweat':
        x=14+round(sin(7*a)*(.5+.48*cos(2*p)))
        y+=round(sin(2*a))
    elif suffix=='LaughCry':
        tears=pulse(t,2.4,1.34)
        bounce=.5+.5*cos(7*p)
        x+=round(1.4*sin(3*a))
        y=16-round(2*bounce)+round(2*tears)
        tilt=round(1.2*sin(3*a))
    elif suffix=='Shock':
        jump=max(pulse(t,0,.65),pulse(t,2.25,.62))
        y=18-round(4*jump)
        r=11+int(jump>.6)
        x+=round(sin(2*a))
    elif suffix=='Wink':
        wink=max(pulse(t,0,.68),pulse(t,2.25,.41),pulse(t,2.81,.38))
        x+=round(1.4*sin(a))
        y+=round(1.1*sin(2*a))
        tilt=round(wink)*mirror
    elif suffix=='Mischief':
        grin=.5+.5*cos(2*a)
        x+=round(1.4*sin(a))
        y+=1+round(sin(2*a))
        tilt=round(sin(a))
    else: raise KeyError(name)
    g.im.alpha_composite(shell(bot,r),(x-15,y-15))
    x=max(13,min(18,x+round(.65*sin(a))*mirror))
    y-=1
    if suffix=='HeartEyes':
        for side in (-1,1):
            h=Grid()
            heart(h,x+side*5,y-2+side*bot*mirror,3+int(love>.41))
            g.add(h)
        mouth(g,x,y+3,round(love*2))
        for side in (-1,1):
            drift=(t/2+(.53 if side>0 else 0)+.19)%1
            if drift<.93:
                heart(g,4 if side<0 else 27,12-round(drift*10),1+int(drift<.65))
    elif suffix=='Angry':
        eyes(g,x,y-1,bot,'angry',-int(bot))
        g.stamp(x-4,y+3,'..wwwww../.wwjwjww./wwjwjwjww/.rr...rr.')
        # A pulsing anime anger mark, then a pair of little steam puffs.
        X=22 if not bot else 3
        h=Grid()
        h.stamp(X,3,'.R...R./.R...R./RR...RR/......./RR...RR/.R...R./.R...R.')
        if rage>.45:
            h.rect(X+1,5,X+2,5,'p')
            h.rect(X+4,7,X+5,7,'p')
        g.add(h)
        for side in (-1,1):
            f=(t/2+.2*side)%1
            if f<.56:
                xx=15+side*(8+round(6*f))
                yy=20-round(13*f)
                g.circle(xx,yy,1+int(f<.3),'i')
                g.circle(xx,yy-1,1,'w')
    elif suffix=='Joy':
        eyes(g,x,y-1,bot,'joy',tilt)
        mouth(g,x,y+1,1+round(2*leap))
        for side in (-1,1):
            g.rect(x+side*7-1,y+1,x+side*7+1,y+2,'p')
        for j,(X,Y) in enumerate([(4,7),(26,5),(27,21),(5,24)]):
            star(g,X,Y,.55+.45*cos(2*a-j*1.5),'y' if j<2 else 'p')
    elif suffix=='Laugh':
        eyes(g,x,y-2,bot,'laugh',tilt)
        mouth(g,x,y+1,1+round(3*bounce))
        for side in (-1,1):
            X=3 if side<0 else 26
            Y=7-round(3*bounce)+side*tilt
            g.stamp(X,Y,'y.../yo../.yo./..o./..../.yy./...y',side>0)
    elif suffix=='Sick':
        eyes(g,x,y-1,bot,'tired',tilt,cough>.52)
        for side in (-1,1):
            g.stamp(x+side*5-1,y+1,'ppp/.r.')
        g.stamp(x-3,y+4,'.w..ww./w.ww..w')
        h=Grid()
        h.block(x-6,y-11,x+6,y-7,'a')
        h.block(x-5,y-11,x+5,y-8,'i')
        h.rect(x-3,y-10,x+3,y-10,'a')
        g.add(h)
        h=Grid()
        for j in range(12):
            Y=y+4+round(j*(.27-.27*cough))
            h.rect(x+1+j,Y,x+1+j,Y+1,'w')
            if j>=6-round(4*cough):h.dot(x+1+j,Y+1,'r')
        h.circle(x+11,Y+1,2,'r')
        h.rect(x+10,Y,x+11,Y,'s')
        g.add(h)
        star(g,25,5,.5+.5*cos(3*a),'l')
    elif suffix=='Sad':
        eyes(g,x,y-2,bot,'sad',0,pulse(t,1.75,.22)>.45)
        g.stamp(x-3,y+4,'..www../.w...w./w.....w')
        for side in (-1,1):
            phase=(t*.5+.22+side*.19)%1
            if phase<.82:
                yy=y+1+round(13*phase**1.8)
                droplet(g,x+side*5,yy,1+int(phase>.2))
            else:
                g.stamp(x+side*5-2,27,'i...i/.aaa.')
    elif suffix=='Sweat':
        eyes(g,x-1,y-1,bot,'joy',int(bot),pulse(t,1.22,.18)>.5)
        g.stamp(x-5,y+1,'w......w/.w....w./..wwww..')
        if sin(5*a)>.22: g.rect(x-3,y+4,x,y+4,'p')
        phase=(t*.5+.31)%1
        if phase<.86:
            h=Grid()
            droplet(h,24+round(2*phase),8+round(15*phase**2),2+int(phase>.2))
            g.add(h)
        else:
            g.stamp(25,21,'i..i/.aa./.t..')
        g.stamp(4,5+round(sin(4*a)),'LL../..LL/..../LL../..LL')
    elif suffix=='LaughCry':
        # Start with a belly laugh. The eyes crumple and tears arc out,
        # then the sobs subside and the smile returns before the loop closes.
        if tears<.55:
            eyes(g,x,y-2,bot,'laugh',tilt)
            mouth(g,x,y+1,2+round(bounce*2))
        else:
            eyes(g,x,y-2,bot,'sad',tilt)
            g.stamp(x-4,y+2,'..wwwww../.wjjjjjw./wjkkkkkjw/.jpppppj./..sppps..')
        for side in (-1,1):
            phase=(t*1.5+.33+side*.07)%1
            if tears<.25:
                droplet(g,x+side*7,y-1+round(3*phase)+side*tilt,2)
                if bounce>.5: star(g,4 if side<0 else 27,6,bounce)
            else:
                for j in range(10):
                    X=x+side*(5+round(.65*j))
                    Y=y-2+side*tilt+round(.14*(j-3)**2)
                    g.rect(X-1,Y,X+1,Y+1+int(tears>.6),'a')
                    g.dot(X,Y,'i' if (j+round(phase*5))%3 else 'w')
                droplet(g,x+side*10,min(28,y+3+round(7*phase)),1+int(tears>.5))
    elif suffix=='Shock':
        eyes(g,x,y-2,bot,'shock',0,pulse(t,1.29,.2)>.5)
        h=round(2*jump)
        g.block(x-2,y+2,x+2,y+5+h,'w')
        g.rect(x-1,y+3,x+1,y+4+h,'k')
        for side in (-1,1):
            if jump>.09:
                X=2 if side<0 else 25
                g.stamp(X,4,'yy.../.yy../..yo./...o./...../....y',side>0)
                if jump>.6: g.stamp(X,11,'yyy./..oo',side>0)
    elif suffix=='Wink':
        if wink>.25:
            X=x-4*mirror
            g.stamp(X-1,y-4,'.w./www/www/www/.ii')
            X=x+4*mirror
            g.stamp(X-2,y-3,'ww.../.www./...ww/.iii.',bot)
            g.stamp(X-1,y+1,'sss/.p.')
        else:
            eyes(g,x,y-1,bot,'sweet',-int(bot))
        g.stamp(x-3,y+2,'......w/w....w./.wwww..',bot)
        star(g,27 if not bot else 4,8,wink)
        star(g,24 if not bot else 7,4,pulse(t,.36,.39)+pulse(t,2.77,.55),'p')
    elif suffix=='Mischief':
        # Horns grow with the grin, and the eyes glance sidelong.
        for side in (-1,1):
            h=Grid()
            X=x-11 if side<0 else x+5
            Y=y-11-round(2*grin)
            h.stamp(X,Y,'v....../vv...../vhv..../vhvv.../vhvvvm./vvvvvmm/.vvvmm./..mmm..',side>0)
            g.add(h)
        eyes(g,x,y-1,bot,'sly',tilt)
        g.stamp(x-4,y+2,'........w/w.....ww./.wwwwww..',bot)
        if grin>.3:
            g.stamp(x-3 if bot else x+1,y+4,'www/.w.')
        star(g,4 if bot else 26,21,.5+.5*cos(3*a),'v')
    return g.im


if __name__=='__main__':
    import json
    from pathlib import Path
    Path('items.json').write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
    for name,label in items:
        draw(name,0).save(name+'.png',optimize=True)
