"""Game night and Toronto sports. Original Maplepreneur 32 px pixel illustrations.

Pillow only. draw(stem, seconds) returns a transparent still or one frame
of a four-second loop. Run in an empty directory to save all native stills.
"""
from math import pi, sin, cos, hypot
import json
from PIL import Image, ImageDraw, ImageColor, ImageChops

HEX = {
    'k':'1B1524','n':'13101F','b':'26233D','d':'44416B','m':'7168AA',
    'v':'AB9DF2','h':'DBC3FF','a':'78DCE8','j':'C7FFEF','w':'FFF7D9',
    'f':'FFD866','o':'FC9867','r':'DC436D','p':'FF6188','u':'FFAF94',
    't':'34A4B8','g':'448B6E','l':'A9DC76',
    'B':'2588FF','C':'429CFF','D':'66B2FF','E':'9AD5FF','F':'2351BC',
    'N':'202F80','U':'FCFCFA','G':'F13B4F','R':'AB2342','T':'702443',
    'X':'BEC2E8','L':'2453A3','M':'153675','S':'163672','A':'B86146',
}
P={k:ImageColor.getrgb('#'+h)+(255,) for k,h in HEX.items()}
THEMES={'Poker':'Poker','Chess':'Chess','MagicCards':'Magic the Gathering',
        'Hearthstone':'Hearthstone','Beer':'Beer','Wine':'Wine',
        'Sceptres':'Toronto Sceptres','BlueJays':'Toronto Blue Jays',
        'Spurs':'Tottenham Hotspur','Raptors':'Toronto Raptors','TorontoFC':'Toronto FC'}
ITEMS=[[prefix+key, label+' · '+topic] for prefix,label in (('Kimi','Kimi'),('GrokBot','Grok Bot'))
       for key,topic in THEMES.items()]

class Tile:
    """Layer with a one-cell plum contour and transparent apertures."""
    def __init__(self):
        self.img=Image.new('RGBA',(32,32))
        self.pen=ImageDraw.Draw(self.img)
    def rect(self,x,y,X,Y,c):
        self.pen.rectangle((x,y,X,Y),fill=P[c])
    def box(self,x,y,X,Y,c):
        self.rect(x+1,y,X-1,Y,c)
        if Y>y+1:self.rect(x,y+1,X,Y-1,c)
    def dot(self,x,y,c):
        self.img.putpixel((x,y),P[c])
    def circle(self,x,y,r,c):
        self.pen.ellipse((x-r,y-r,x+r,y+r),fill=P[c])
    def line(self,c,*pts):
        self.pen.line(pts,fill=P[c])
    def stamp(self,x,y,rows):
        for j,row in enumerate(rows.split()):
            for i,c in enumerate(row):
                if c!='.':self.dot(x+i,y+j,c)
    def add(self,part):
        alpha=part.img.getchannel('A')
        mask=alpha
        for x,y in ((0,1),(1,0),(0,-1),(-1,0)):
            mask=ImageChops.lighter(mask,ImageChops.offset(alpha,x,y))
        self.img.paste(P['k'],(0,0,32,32),mask)
        self.img.alpha_composite(part.img)
    def sparkle(self,x,y,c='f',size=1):
        if size>0:
            self.rect(x-size,y,x+size,y,c)
            self.rect(x,y-size,x,y+size,c)
        self.dot(x,y,'w')

def wave(t):
    return sin(pi*t)

def once(t,start,duration):
    u=(t-start)%4
    return sin(pi*u/duration)**2 if u<duration else 0

def face(scene,kimi,t,cx,cy,r,dx=0,dy=0,tilt=0,smile=False):
    # Separate the sky-blue luminous rim from the dark polished Grok glass.
    head=Tile()
    for y in range(-r,r+1):
        for x in range(-r,r+1):
            edge=r+.44-hypot(x,y)
            if edge<0:continue
            if kimi:
                q=hypot(x-.5*dx,y+.21*r)
                c=('E' if q>r*1.11 else 'D' if q>r*.88 else 'C' if q>r*.64 else 'B')
                if edge<1:
                    c='F' if x+y>.24*r else 'D'
                    if x+y<-.89*r:c='E'
                    if x+y>1.24*r:c='N'
                elif edge<1.8 and x+y>r*.6:c='D'
                elif edge<1.72 and x+y<-1.15*r:c='E'
            else:
                c='n'
                if edge<1.05:
                    c='v' if x+y<=-.7*r else 'm' if x+y<0 else 'd'
                    if x+y< -1.15*r:c='h'
                    if x+y>0 and x>-.43*r and y>=.50*r:c='a'
                    if x>.15*r and y>=.60*r:c='j'
                elif edge<2:c='v' if x+y>.84*r else 'd' if x<0 or y<0 else 'm'
                elif hypot(x-1,y+1)>r-3.8:c='b'
            head.dot(cx+x,cy+y,c)
    k=int(.7*r)
    for x,y in ((-k,-k),(-k+1,-k-1)):
        head.dot(cx+x,cy+y,'j' if kimi else 'w')
    for i in (-1,1):
        x=cx+dx+3*i-1
        y=cy+dy-1+tilt*i
        if abs(t-2.68)<.08:
            head.rect(x,y,x+2,y,'U' if kimi else 'w')
        elif smile:
            head.stamp(x-1,y-1,'.UU. UUUU U..U' if kimi else '.ww. wwww j..j')
        elif kimi:
            head.stamp(x,y-2,'.U. UUU UUU UUU .U.' if r>=9 else 'UU UU UU UU')
        elif r<9:
            head.stamp(x,y-1,'ww. .ww .jj')
        else:
            head.stamp(x-1,y-2,'ww. ww. .ww .ww .jj')
    scene.add(head)

def poker(scene,k,t):
    # A heart and spade fan apart while a tossed chip rotates edge-on.
    fan=round(2*once(t,.38,1.7))
    face(scene,k,t,13,12+round(once(t,.3,1.5)),10,-1-fan//2,-1,-1)
    spade=Tile()
    x=11-fan
    spade.box(x,14,x+10,27,'h')
    spade.box(x,14,x+9,26,'w')
    spade.stamp(x+1,15,'..n.. .nnn. nnnnn nn.nn ..n..')
    scene.add(spade)
    heart=Tile()
    x,y=18+fan,12-fan
    heart.box(x,y,x+9,y+15,'v')
    heart.box(x,y,x+8,y+14,'w')
    heart.stamp(x+1,y+4,'.pp.pp. ppppppp ppppppp .prrrr. ..rrr.. ...r...')
    heart.rect(x+1,y+1,x+2,y+2,'r')
    heart.rect(x+6,y+12,x+7,y+13,'p')
    scene.add(heart)
    chips=Tile()
    for z in (26,23):
        chips.stamp(3,z,'.pwwppwp. pprrwwprr rwwrrrwwr .rrrrrrr.')
    scene.add(chips)
    flip=once(t,1.7,1.92)
    disc=Tile()
    y=20-round(6*flip)
    width=round(3*abs(cos(8*pi*(t-1.7)/1.92))) if flip>.01 else 3
    disc.rect(7-width,y,8+width,y+1,'o')
    disc.rect(7-width,y-1,8+width,y,'f')
    disc.dot(7-width,y-1,'w')
    scene.add(disc)

def chess(scene,k,t):
    # The knight jumps two squares and lands in the next rank.
    jump=once(t,.2,1.36)+once(t,2.04,1.65)
    side=round(1.5*(1-cos(2*pi*min(1,max(0,(t-.2)/3.49)))))
    face(scene,k,t,12,13+round(wave(t)),10,-1-side//3,-round(jump*2),-1)
    board=Tile()
    board.box(3,23,28,28,'m')
    for j in range(2):
        for i in range(6):
            x,y=4+4*i,23+2*j
            board.rect(x,y,x+3,y+1,('v','w')[(i+j)%2])
    board.rect(5,27,26,27,'h')
    scene.add(board)
    knight=Tile()
    x,y=18-side,9-round(6*jump)
    knight.stamp(x,y,'...w..w.... ...wwwwwo.. ..wwwwwwfo. ..wnwwwffo. .wwwwwwfffo wwwwoowwffo wwfo.wwfffo .oo..wwfffo .....wwffoo ....wwfffo. ...wwffffo. ..wwwwfffoo .foooooooof wwwwwwwwwff .foooooooo.')
    scene.add(knight)

def magic(scene,k,t):
    # Original fantasy card. A seed-shaped mana crystal rises out of the frame.
    lift=round(6*once(t,.46,2.88))
    face(scene,k,t,12,14+round(wave(t)),10,-2,-1-lift//4,-1)
    binding=Tile()
    binding.box(14,12,25,28,'m')
    binding.box(14,12,24,27,'v')
    binding.rect(15,14,15,24,'h')
    scene.add(binding)
    card=Tile()
    card.box(17,10,29,28,'o')
    card.box(17,10,28,27,'f')
    card.box(18,11,27,26,'d')
    card.box(19,12,26,23,'b')
    card.rect(19,25,24,25,'h');card.dot(26,25,'w')
    card.rect(18,10,25,10,'w')
    card.stamp(19,19,'l......l .gl..lg. ..glgg.. ...gg...')
    scene.add(card)
    jewel=Tile()
    jewel.stamp(20,13-lift,'..j. ..jj. .jllg jllggg .llgg ..gg')
    scene.add(jewel)
    sparks=Tile()
    sparks.sparkle(21,5,'f',round(1+wave(t)))
    sparks.sparkle(27,6,'l',round(1+wave(t+.85)))
    if lift>1:sparks.sparkle(16,10-lift,'l',1)
    scene.add(sparks)

def hearth(scene,k,t):
    # A faceted standing stone. Light travels outwards along the rune.
    rise=round(2*once(t,.28,2.5))
    face(scene,k,t,13,14+round(wave(t)),11,-2,-2-rise,-1)
    stone=Tile()
    y=12-rise
    stone.stamp(13,y,'.....fffffo.... ...fwwwwwooo... ..fwvvvvvhhoo.. .fwvdddddvvho.. .fvddbbbddvvoo. fovdbbbbbbdvvoo ofvdbbbbbbdvvoo ofvdbbbbbbdvvoo ovvdbbbbbbdvvoo ovvdbbbbbbdvvoo .ovddbbbddvvoo. .ovvddddddvvoo. ..ovvvvvvvvoo.. ..oohhhhhhhoo.. ...foooooooo... .....oooooo....')
    path=[(7,8),(6,8),(6,7),(6,6),(7,6),(8,6),(9,6),(9,7),(9,8),(9,9),(8,10),(7,10),(6,10),(5,10),(4,9),(4,8),(4,7),(4,6),(4,5),(5,4),(6,4),(7,4),(8,4),(9,4),(10,4),(11,5)]
    for i,(x,dy) in enumerate(path):
        phase=(i-round(t*len(path)/4))%len(path)
        stone.dot(13+x,y+dy,'w' if phase<3 else 'j' if phase<8 else 'a')
    scene.add(stone)
    highlights=Tile()
    highlights.sparkle(26,7-rise,'a',round(1+wave(t)))
    highlights.sparkle(9,25,'f',round(1+wave(t+.8)))
    scene.add(highlights)

def beer(scene,k,t):
    # A toast, travelling bubbles, and foam spilling over the rim.
    lift=round(3*once(t,.37,2.38))
    face(scene,k,t,11,12+round(wave(t)),9,-1,-1,-1,lift>=3)
    mug=Tile()
    y=13-lift
    # Keep negative space through the glass handle.
    mug.box(24,y+3,29,y+11,'v')
    mug.box(24,y+4,28,y+10,'w')
    mug.pen.rectangle((25,y+5,27,y+9),fill=(0,0,0,0))
    mug.box(14,y,25,y+15,'v')
    mug.rect(15,y+1,24,y+14,'w')
    mug.rect(15,y+3,23,y+12,'o');mug.rect(15,y+3,21,y+11,'f')
    for i in (15,18,22):mug.rect(i,y+5,i,y+10,'w')
    for i,x in enumerate((16,19,23)):
        mug.dot(x,y+11-int((3*t+i*2)%6),'w')
    mug.rect(15,y+14,22,y+14,'h')
    for x,d in ((16,2),(20,1),(23,2)):
        mug.circle(x,y+d,2,'h')
        mug.circle(x,y+d-1,2,'w')
    mug.rect(17,y+2,18,y+5+round(wave(t)),'w')
    scene.add(mug)
    bubbles=Tile()
    for j,x in enumerate((23,27)):
        phase=(t*.5+j*.42)%1
        if phase<.86:
            bubbles.sparkle(x,8-round(phase*5),'f',int(phase<.58))
    scene.add(bubbles)

def wine(scene,k,t):
    # The cup describes a small ellipse while the surface tilts against it.
    x=21+round(2*wave(t))
    y=11-round(2*once(t,.37,2.56))+round(.75*wave(t+.4))
    face(scene,k,t,11,13+round(wave(t)),9,-1+round(wave(t)),-1,-1)
    glass=Tile()
    glass.rect(x-1,y+9,x+1,y+15,'v');glass.rect(x-1,y+9,x,y+14,'w')
    glass.box(x-5,y+14,x+5,y+16,'v');glass.rect(x-4,y+14,x+3,y+15,'h')
    glass.rect(x-3,y+14,x,y+14,'w')
    for j,d in enumerate((5,5,5,6,6,6,6,6,5,4,3,1)):
        glass.rect(x-d,y+j,x+d,y+j,'v')
        glass.rect(x-d,y+j,x+d-1,y+j,'w' if j<=8 else 'h')
        if 1<=j<8:glass.rect(x-d+1,y+j,x+d-2,y+j,'h')
        for i in range(-d+1,d):
            surface=4+round(i*.30*wave(t+.33))
            if surface<=j<=9:
                glass.dot(x+i,y+j,'p' if j==surface else 'r' if i<0 else 'T')
    glass.rect(x-4,y+2,x-4,y+6,'w')
    scene.add(glass)
    sheen=Tile();sheen.sparkle(x+4,y-1,'f',round(1+wave(t)));scene.add(sheen)

def kit(scene,k,t,team):
    # Hockey sweaters, button-front baseball uniforms and basketball vests
    # use different shoulder widths, collars and hems.
    crest=Tile()
    headx={'Sceptres':13,'BlueJays':14,'Spurs':14,'Raptors':13,'TorontoFC':16}[team]
    rise=round(once(t,.13,1.72)+once(t,2.1,1.7))
    gaze=1 if team in ('BlueJays','Spurs','Raptors') else 0
    face(scene,k,t,headx,11-rise,8,gaze,2 if team=='BlueJays' else 0,
         0 if team in ('TorontoFC','BlueJays') or (k and team=='Sceptres') else -1,
         (team=='Sceptres' and k) or (team=='Raptors' and not k) or once(t,1.24,.93)>.83)
    x=headx
    y=15
    light,base,shade,trim = {
       'Sceptres':('D','L','M','f'),
       'BlueJays':('j','U','X','L'),
       'Spurs':('U','w','X','M'),
       'Raptors':('p','G','R','k'),
       'TorontoFC':('p','G','R','X')
    }[team]
    if team!='Raptors':
        # Vertical sleeve planes with coloured cuffs.
        long=team=='Sceptres'
        for j,width in enumerate([6,8,9,10,11,11,11,11,11] if long else [6,8,9,10,11,11,10]):
            crest.rect(x-width,y+j,x+width,y+j,base)
            crest.rect(x-width,y+j,x-width+1,y+j,light)
            crest.rect(x+width-2,y+j,x+width,y+j,shade)
        for side in (-1,1):
            a=x-11 if side<0 else x+7
            bar=y+6 if long else y+4
            crest.rect(a,bar,a+4,bar+1,trim)
            crest.rect(a,bar+2,a+4,bar+2,shade)
        crest.rect(x-7,19,x+7,25 if long else 22,'k')
    else:
        crest.box(x-6,15,x+6,28,trim)
        crest.rect(x-5,15,x+5,25,shade)
        crest.rect(x-4,15,x+4,25,base)
    crest.rect(x-6,18,x+6,28,shade)
    crest.rect(x-6,17,x+4,27,base)
    crest.rect(x-6,18,x-6,25,light)
    crest.rect(x-5,29,x+5,29,shade)
    crest.stamp(x-3,15,'TkkkkkT .TTkTT. ...T...'.replace('T',trim))
    if team=='Sceptres':
        crest.rect(x-6,26,x+6,27,trim)
        crest.stamp(x-4,18,'...ww.... ffffffffo f...f...o ..fffff.. .ff.f.... ..fffff.. ....f.ff. ..fffff..')
    elif team=='BlueJays':
        crest.rect(x-1,18,x-1,27,'X')
        crest.stamp(x-5,18,'.....LLLL. ...LLDDL.. .LLjLLLGG. LwwLwLGGGG ..wwwLGGG. ...LwwL.G. ....LL.... ....L.....')
        crest.rect(x-6,27,x+5,27,trim)
    elif team=='Spurs':
        crest.stamp(x-1,18,'...MM. ...M.o M..M.. MMMM.. .MM... ..M... .MMM.. .MLM.. ..M...')
        crest.rect(x-6,26,x+5,26,'j')
    elif team=='Raptors':
        crest.rect(x-6,26,x+6,27,'n')
        crest.stamp(x-4,18,'...w..w.w ..ww.ww.w ..w..w.ww .ww.ww.w. .w..w.ww. ww.ww.w.. w..w..w..')
        for edge in (x-6,x+5):crest.rect(edge,19,edge,25,'n')
    else:
        crest.rect(x-6,20,x+6,23,'R')
        crest.stamp(x-4,18,'XXXXXXXXX .LwwwwwL. .L..w..L. .L..w..L. ..L.w.L.. ..LLwLL.. ...XLX... ....X....')
        crest.rect(x-6,26,x+5,26,trim)
    scene.add(crest)
    if team=='Sceptres':
        # The stick taps the ice and the blade catches a streak of gold light.
        stick=Tile()
        swing=round(2*wave(t))
        for j in range(18):
            x1=26-round((5+swing)*j/17)
            stick.rect(x1,10+j,x1+1,10+j,'o')
            stick.dot(x1,10+j,'f')
        stick.rect(26,9,27,12,'h')
        stick.box(x1,26,x1+6,28,'m')
        stick.rect(x1+2,26,x1+6,27,'w')
        stick.rect(x1+4,26,x1+4,28,'m')
        stick.box(21,17+rise,26,21+rise,'M')
        stick.rect(22,18+rise,25,19+rise,'L')
        stick.rect(22,20+rise,25,20+rise,'f')
        scene.add(stick)
    elif team=='BlueJays':
        # A royal-blue baseball bill. Ball rotates on the throw.
        cap=Tile()
        x=headx;y=4-rise
        cap.box(x-5,y,x+5,y+2,'M')
        cap.box(x-3,y-1,x+3,y+2,'L')
        cap.rect(x-5,y+1,x+9,y+2,'L')
        cap.rect(x-3,y+1,x+7,y+1,'D')
        cap.rect(x,y,x+1,y+1,'w')
        scene.add(cap)
        ball=Tile()
        toss=1-abs(((t+.65)%2)-1)
        height=round(12*(1-(1-toss)**2))
        x,y=26,20-height
        ball.circle(x,y,3,'v');ball.circle(x,y-1,2,'w')
        if (height//3)%2:ball.stamp(x-2,y-2,'p...p .p.p. p...p')
        else:ball.stamp(x-1,y-3,'p.p ... p.p ... p.p')
        scene.add(ball)
    elif team in ('Spurs','Raptors'):
        # Short, snappy floor contact and a slower arc for the rebound.
        phase=((t+.20)%2)-1
        h=round((1-phase**2)*10)
        ball=Tile()
        x,y=25,25-h
        if team=='Spurs':
            ball.circle(x,y,4,'v');ball.circle(x,y-1,3,'U')
            ball.stamp(x-3,y-3,'..M.... .....MM M..MM.. ...MM.. ......M .MM.... ...M...' if h%5<3 else '...MM.. .M....M ..MM... ..MM... .....M. M...... ..MM...')
        else:
            ball.circle(x,y,4,'R');ball.circle(x,y-1,3,'o')
            ball.rect(x-3,y,x+3,y,'k')
            for i in range(-3,4):
                ball.dot(x+round(sin(pi*t)*.6*i),y+i,'k')
            ball.rect(x-2,y-2,x-1,y-2,'f')
        scene.add(ball)
    elif team=='TorontoFC':
        # A corner pennant streaming in the breeze.
        flag=Tile()
        flag.rect(8,4,9,21,'d');flag.rect(8,4,8,20,'w')
        for j in range(6):
            height=round(1.3*wave(t-j*.12))
            flag.rect(7-j,5+height,7-j,11+height,'G')
            flag.rect(7-j,7+height,7-j,8+height,'X')
        flag.box(6,18,10,21,'R');flag.rect(7,18,9,19,'G')
        scene.add(flag)

def draw(name,t):
    """Render one independent frame. The endpoints are identical."""
    t=t%4
    scene=Tile()
    kimi=name.startswith('Kimi')
    key=name[4:] if kimi else name[7:]
    if (not kimi and not name.startswith('GrokBot')) or key not in THEMES:
        raise ValueError(name)
    f={'Poker':poker,'Chess':chess,'MagicCards':magic,'Hearthstone':hearth,
       'Beer':beer,'Wine':wine}.get(key)
    if f:f(scene,kimi,t)
    else:kit(scene,kimi,t,key)
    return scene.img

def export():
    sheet=Image.new('RGB',(6*160,4*184),'#2d2a2e')
    pen=ImageDraw.Draw(sheet)
    for i,(name,label) in enumerate(ITEMS):
        art=draw(name,0)
        x,y,X,Y=art.getbbox()
        assert min(x,y,32-X,32-Y)>0,name
        assert set(art.getchannel('A').tobytes())=={0,255},name
        assert 10<=len(art.getcolors())-1<=18,name
        art.save(name+'.png',optimize=True)
        row=(i//11)*2+(i%11)//6
        x,y=160*((i%11)%6),184*row
        for offset,bg in [(0,'#221F22'),(80,'#FFF7D9')]:
            pen.rectangle((x+offset,y+144,x+offset+79,y+183),fill=bg)
            sheet.paste(art,(x+offset+24,y+148),art)
        large=art.resize((128,128),Image.Resampling.NEAREST)
        sheet.paste(large,(x+16,y),large)
        pen.text((x+80,y+134),name,fill='#FFD866',anchor='mm')
    sheet.crop((0,0,960,736)).save('preview.png')
    with open('items.json','w',encoding='utf8') as f:json.dump(ITEMS,f,ensure_ascii=False,indent=2)

if __name__=='__main__':export()
