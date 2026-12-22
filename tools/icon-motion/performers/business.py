"""Membase and Voxel North article illustrations. Native poses at 32 px.
Run with Pillow in an empty directory. Each animation has a four-second cycle.
"""
import json
from math import pi, sin, cos, tau
from PIL import Image, ImageDraw, ImageColor

CATALOGUE = {
    'Membase': {
        'Welcome':'Welcome', 'Badge':'Member card', 'Directory':'Directory',
        'Event':'Event tickets', 'Billing':'Dues and billing', 'Vote':'Board vote',
        'Inbox':'Member mail','Website':'Community site'
    },
    'Voxel North': {
        'Compass':'North compass', 'Studio':'Web studio', 'Code':'Development',
        'Shop':'Online shop', 'Server':'Hosting', 'Launch':'Launch',
        'Blueprint':'Blueprint', 'Build':'Voxel build'
    },
}
items = [[brand.replace(' ','')+key,brand+' · '+label]
         for brand,scenes in CATALOGUE.items() for key,label in scenes.items()]
INK = dict(zip('kndmvhwWiabtoyelfrRsxpgG', (
    '1B1524 29223A 484163 706797 AB9DF2 D9D5F3 FFF7D9 FCFCFA '
    'C7FFEF 78DCE8 34A4B8 246078 FC9867 FFD866 B86146 FFBC94 '
    'F58020 FF4D59 ED1C24 9F2546 66213C FF6188 A9DC76 438469'
).split(), strict=True))
INK = {k:ImageColor.getcolor('#'+v,'RGBA') for k,v in INK.items()}


class Sprite:
    def __init__(self):
        self.img=Image.new('RGBA',(32,32))
        self.d=ImageDraw.Draw(self.img)

    def box(self,x,y,X,Y,c):
        self.d.rectangle((x,y,X,Y),INK[c])

    def block(self,x,y,X,Y,c,r=1):
        self.d.rounded_rectangle((x,y,X,Y),radius=r,fill=INK[c])

    def circle(self,x,y,r,c):
        self.d.ellipse((x-r,y-r,x+r,y+r),fill=INK[c])

    def line(self,c,*xy):
        self.d.line(xy,fill=INK[c])

    def poly(self,c,*xy):
        self.d.polygon(xy,fill=INK[c])

    def stamp(self,x,y,art):
        for j,line in enumerate(art.split('/')):
            for i,c in enumerate(line):
                if c!='.':
                    self.d.point((x+i,y+j),INK[c])

    def add(self,sprite,x=0,y=0):
        # A four-connected, single-cell outline follows all articulated pieces.
        layer=sprite.img
        silhouette=layer.getchannel('A')
        for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
            self.img.paste(INK['k'],(x+dx,y+dy,x+dx+32,y+dy+32),silhouette)
        self.img.alpha_composite(layer,(x,y))

    def spark(self,x,y,phase):
        if phase>.52:self.stamp(x-1,y-1,'.y./ywy/.y.')
        elif phase>-.5:self.stamp(x,y,'w')


def profile(g,x,y):
    """A small version of the red mascot profile and cream muzzle."""
    g.stamp(x,y,'..rrrr..../.RfRRRrr../RwwRRwRRRr/RwRRwwwwRR/RRRwwRRww./sRRwwwRww./.sRRwwwR../..ssRRww..')


def north(g,x,y):
    g.stamp(x,y,'...y.../...y.../..yff../..yff../.yffff./.fffef./yf...fe')


def shell(g,business=False):
    g.block(3,5,28,26,'d',2)
    g.block(3,5,27,24,'h',2)
    g.box(4,6,26,22,'n' if business else 'w')
    g.block(3,5,27,10,'m' if business else 's')
    g.box(4,5,26,8,'v' if business else 'R')
    g.stamp(5,6,'ww.yy.ii/ww.yy.ii')


def pose(t,mid,width):
    return max(0,1-abs(t-mid)/width)


def member(name,t,a):
    s=Sprite()
    g=Sprite()
    blink=1.31<t<1.53 or 3.57<t<3.69
    if name=='Welcome':
        # Raised snout and paws over the rim of a welcome sign.
        g.circle(13,14,10,'s')
        g.circle(13,13,10,'R')
        g.circle(7,8,4,'R')
        g.circle(7,8,3,'w')
        g.circle(8,9,2,'s')
        g.stamp(8,4,'..fffrrr/.rr....../r........')
        g.poly('l',9,16,13,11,20,9,24,10,21,17,17,22,10,20)
        g.poly('w',10,15,14,11,20,9,24,10,21,16,16,20,11,18)
        g.stamp(18,9,'..www/wwnnnw/wnkkk./.wkk..')
        g.stamp(14,7, 'www/wkk' if blink else '.ww./wkkw/wwkw/.ww.')
        g.stamp(11,13,'..RR./RR.../...RR/.RR..')
        g.stamp(16,13,'....s/...s./.ss..')
        g.stamp(16,16,'ww/Ww')
        g.block(5,20,22,28,'x',2)
        g.block(6,20,21,26,'r',2)
        g.box(8,20,19,21,'f')
        g.stamp(11,22,'w..w..w/wwwwwww/.wwwww./..www../...w...')
        s.add(g,0,round(-pose(t,2.7,.6)))
        h=Sprite()
        h.block(20,17,26,23,'s',3)
        h.block(20,16,26,21,'R',2)
        h.stamp(21,16,'f.rf./f.rf./..rr.')
        s.add(h,round(1+sin(a*4)),round(1.4*sin(a*2)))
        s.spark(26,5,sin(a*3))
    elif name=='Badge':
        g.block(3,9,28,27,'m',2)
        g.block(3,8,27,25,'h',2)
        g.block(3,8,26,23,'w',2)
        g.block(3,7,27,11,'s')
        g.box(4,7,26,9,'R')
        g.box(13,7,17,9,'n')
        g.box(14,3,16,8,'y')
        g.box(14,4,14,7,'w')
        g.box(16,3,16,8,'o')
        profile(g,5,13)
        g.box(17,14,24,15,'d')
        g.box(17,17,22,17,'m')
        g.box(17,19,20,19,'m')
        s.add(g,0,round(sin(a*2)))
        h=Sprite()
        h.circle(24,23,5,'G');h.circle(24,22,4,'g')
        h.stamp(21,20,'.....W/....WW/W..WW./WWWW../.WW...')
        s.add(h,0,round(-2*pose(t,1.2,.4)))
        s.spark(6,6,cos(2*a))
    elif name=='Directory':
        g.block(7,5,26,28,'s',2)
        for j,c in enumerate('yav'):
            g.block(24,7+j*7,29,12+j*7,c)
        g.block(5,4,25,27,'h',2)
        g.block(5,3,25,25,'w',2)
        g.block(5,3,24,24,'R',2)
        g.box(5,4,8,24,'s')
        for j in [6,13,20]:
            g.block(2,j,7,j+2,'d');g.box(2,j,6,j+1,'h');g.box(3,j,5,j,'W')
        g.circle(16,13,7,'w')
        profile(g,11,9)
        g.box(13,21,20,21,'f')
        s.add(g)
        h=Sprite()
        h.circle(24,22,5,'t');h.circle(24,21,4,'a')
        h.stamp(21,18,'..ww../..ww../wwwwww/wwwwww/..ww../..ww..')
        s.add(h,-round(pose(t,1.6,.4)),round(sin(2*a)))
        s.spark(21,5,cos(2*a))
    elif name=='Event':
        # Two overlapping admission tickets with perforations and a barcode.
        g.block(5,5,25,23,'s',2)
        g.block(5,4,24,20,'R',2)
        g.box(7,5,22,5,'f')
        g.box(7,6,13,6,'o')
        g.stamp(8,7,'ww..ww..ww/ww..ww..ww')
        s.add(g,round(2*cos(a)),round(sin(a*2)))
        h=Sprite()
        h.block(3,11,28,27,'m',2)
        h.block(3,10,28,25,'h',2)
        h.block(3,10,27,24,'w',2)
        h.box(4,11,17,12,'r')
        h.box(4,22,17,23,'s')
        profile(h,6,13)
        for y in range(11,25,3):h.box(19,y,19,y+1,'m')
        for x in [21,22,24,26]:h.box(x,13,x,21,'n')
        h.d.rectangle((2,16,4,18),fill=(0,0,0,0))
        h.d.rectangle((27,16,29,18),fill=(0,0,0,0))
        s.add(h)
        y=12+round(5-5*cos(2*a))
        s.box(20,y,27,y,'R');s.box(21,y,23,y,'f')
        s.spark(27,5,sin(2*a))
    elif name=='Billing':
        g.block(5,3,22,26,'m')
        g.block(5,3,21,24,'w')
        g.box(6,3,20,4,'W')
        profile(g,7,5)
        g.box(7,15,18,15,'d')
        g.box(7,17,16,17,'m')
        g.box(7,20,19,21,'s')
        for x in (6,10,14,18):g.box(x,23,x+1,26,'h')
        s.add(g)
        h=Sprite()
        h.circle(22,21,7,'e');h.circle(22,20,7,'o')
        h.circle(21,19,6,'y');h.circle(21,19,5,'f')
        h.circle(21,19,4,'y')
        h.stamp(19,15,'..e../.eee./e..../ee.../.eee./...e./eee../..e..')
        h.stamp(16,15,'.ww/w..')
        s.add(h,round(1-cos(2*a))-2,-round(5*abs(sin(a*2))))
        s.spark(17+round(4*sin(2*a)),14-round(4*abs(sin(2*a))),cos(4*a))
        s.spark(26,6,cos(a*4))
    elif name=='Vote':
        g.block(4,16,27,28,'s')
        g.box(4,17,23,27,'R')
        g.box(5,17,6,25,'r')
        g.box(5,17,5,19,'l')
        g.poly('f',4,16,8,11,24,11,27,16)
        g.box(8,14,23,15,'n')
        g.block(10,17,21,26,'w')
        profile(g,11,18)
        s.add(g)
        dropped=round(11*(1-cos(a))*.5)
        h=Sprite()
        h.block(10,3+dropped,21,16+dropped,'h')
        h.box(10,3+dropped,20,15+dropped,'W')
        h.stamp(12,5+dropped,'......G/.....GG/....GG./G..GG../GGGG.../.GG....')
        h.d.rectangle((0,15,31,31),fill=(0,0,0,0))
        s.add(h)
        s.spark(25,7,-cos(a))
    elif name=='Inbox':
        g.poly('s',3,13,15,4,28,13,28,25,3,25)
        g.poly('r',4,13,15,5,26,13,15,22)
        s.add(g)
        h=Sprite()
        h.block(6,4,25,23,'h',2)
        h.block(6,4,24,22,'w',2)
        profile(h,10,6)
        h.box(10,15,20,15,'d')
        h.box(7,5,7,14,'W')
        h.box(22,5,23,5,'y')
        s.add(h,0,round(4*(1-cos(a*2))*.5))
        front=Sprite()
        front.poly('s',3,14,15,21,28,14,28,27,3,27)
        front.poly('R',3,14,14,21,3,26)
        front.poly('r',4,26,15,19,26,26)
        front.line('f',5,26,15,19,25,25)
        front.stamp(13,21,'ww.ww/wwwww/.www./..w..')
        s.add(front)
        x=round(8+8*cos(2*a))
        s.box(x+7,19+abs(8-x)*3//5,x+8,19+abs(8-x)*3//5,'l')
        s.spark(27,6,cos(2*a))
    elif name=='Website':
        shell(g)
        profile(g,6,12)
        g.box(17,12,24,12,'n')
        g.box(17,15,22,15,'m')
        g.box(17,18,24,20,'R' if .7<t<3.2 else 'r')
        g.box(17,18,17+round(3-3*cos(2*a)),18,'f')
        g.box(13,25,18,28,'m')
        g.block(9,28,22,29,'h')
        s.add(g)
        h=Sprite()
        h.stamp(20,16,'W....../WW...../WhW..../WhhW.../WhhhW../WhhhhW./WWhWWWW/W..hh../...hh..')
        s.add(h,round(2*pose(t,2,1.4)),round(3*pose(t,2,1.4)))
        s.spark(25,14,cos(2*a))
    return s.img
def voxel(name,t,a):
    s=Sprite()
    g=Sprite()
    if name=='Compass':
        # Separate a brass ring and a freely settling needle.
        g.block(12,2,19,7,'e',2);g.block(12,2,18,6,'y',2)
        g.box(14,3,16,4,'n')
        g.circle(16,17,12,'d');g.circle(15,16,12,'m')
        g.circle(15,16,11,'h');g.circle(15,16,10,'W')
        g.circle(15,16,9,'n')
        for i in range(8):
            x=round(8*cos(pi*i/4));y=round(8*sin(pi*i/4))
            g.box(15+x,16+y,15+x,16+y,'a' if i%2 else 'w')
        # Turns right, swings back past north, then settles.
        theta=.76*pose(t,.8,.75)-.39*pose(t,1.9,.6)+.18*pose(t,2.75,.45)
        x=15+round(7*sin(theta));y=16-round(7*cos(theta))
        g.poly('d',11,20,15,17,19,20,15,23)
        g.poly('f',x,y,20,21,15,18,10,21)
        g.line('y',10,21,x,y)
        g.line('o',11,21,15,18,19,21)
        g.stamp(4,11,'..ww/.w../w.../w...')
        s.add(g)
        s.spark(25,6,cos(2*a))
    elif name=='Studio':
        shell(g,True)
        g.box(5,12,14,21,'d')
        north(g,6,13)
        g.box(17,12,24,13,'W')
        g.box(17,15,23,15,'h')
        g.box(17,17,21,17,'m')
        g.box(17,20,22,21,'f')
        g.box(17,20,17+round(2+2*sin(a*2)),20,'y')
        g.box(13,25,18,28,'m');g.block(9,28,22,29,'h')
        s.add(g)
        h=Sprite()
        h.stamp(18,13,'........nn./.......nhhn/......nWWn./.....yffn../....yffn.../...yffn..../..yffn...../.yffn....../.lln......./wnn......../k..........')
        s.add(h,round(sin(a*2)),round(1+2*sin(a*2)))
        s.spark(27,5,sin(2*a))
    elif name=='Code':
        g.block(4,6,27,24,'m',2)
        g.block(4,5,26,23,'h',2)
        g.box(6,7,25,22,'n')
        g.box(7,8,11,8,'a')
        g.box(13,8,17,8,'v')
        g.stamp(7,12,'..i.............i../.aa.............aa./aa...............aa/.aa.............aa./..i.............i..')
        north(g,12,11)
        g.box(8,20,12,20,'v')
        l=round(3-3*cos(2*a))
        g.box(14,20,14+l,20,'w')
        if sin(5*a)>=0:g.box(16+l,19,16+l,21,'g')
        g.block(2,24,29,27,'d')
        g.box(2,24,29,25,'h')
        g.box(4,24,12,24,'W')
        g.box(13,24,18,25,'m')
        g.box(23,25,25,25,'f')
        s.add(g)
    elif name=='Shop':
        g.box(5,11,26,27,'m')
        g.box(5,12,25,26,'h')
        g.box(7,13,16,25,'n')
        g.box(18,14,24,25,'d')
        g.box(19,15,23,21,'t')
        g.stamp(19,15,'..aa./.aa../aa.../a....')
        g.box(19,22,20,22,'y')
        g.block(3,27,28,29,'d')
        g.box(4,27,25,27,'W')
        north(g,8,17)
        s.add(g)
        h=Sprite()
        for j in range(5):
            x=3+j*5
            h.block(x,10,x+4,13+(j%2),'e' if j%2==0 else 'm',2)
            h.box(x,9,x+4,11,'o' if j%2==0 else 'h')
            h.poly('f' if j%2==0 else 'W',x,9,x+4,9,9+j*4,4,6+j*4,4)
            h.box(x,10,x+2,10,'y' if j%2==0 else 'w')
        h.box(6,4,25,5,'d')
        h.box(7,4,23,4,'h')
        s.add(h,0,round(sin(a*2)))
        s.spark(21,17,cos(a*3))
        s.box(19,15,20+round(1.5+1.5*sin(a*2)),15,'i')
    elif name=='Server':
        # Chasing status lamps and a shield on the front of the rack.
        for j in range(3):
            y=6+8*j
            g.block(4,y-1,27,y+5,'d')
            g.block(4,y-1,26,y+4,'m')
            g.box(5,y-1,25,y,'h')
            g.box(6,y+1,24,y+3,'n')
            g.box(7,y+2,10,y+2,'v')
            for i in range(3):
                x=17+3*i
                g.box(x,y+1,x+1,y+2,'g' if int(t*6+j)%3==i else 'b')
        g.box(6,28,10,29,'m');g.box(21,28,25,29,'m')
        s.add(g)
        h=Sprite()
        h.poly('h',3,14,9,11,16,14,16,21,9,26,3,21)
        h.poly('W',3,14,9,11,15,14,15,20,9,24,3,20)
        h.poly('n',5,15,9,13,14,15,14,20,9,23,5,20)
        north(h,6,14)
        s.add(h)
        s.spark(5,13,cos(2*a))
    elif name=='Launch':
        for j in range(3):
            x=3+j*5
            y=21+round(2+2*cos(5*a+j))+j
            s.line('y',x,y+2,x+4,y-2)
            s.line('f',x+1,y+3,x+5,y-1)
            s.line('w',x+3,y,x+6,y-3)
        g.poly('e',5,18,4,13,9,10,16,10,22,17,22,22,17,27,14,26)
        g.poly('f',4,16,4,13,11,10,13,11,7,17)
        g.poly('f',15,25,20,16,21,22,18,25)
        g.poly('m',7,16,17,6,26,5,26,14,16,24,10,21)
        g.poly('h',7,16,16,7,26,4,25,13,15,23)
        g.poly('W',7,16,16,7,26,4,23,10,12,21)
        g.poly('f',17,6,26,4,25,13)
        g.line('y',17,6,25,4)
        g.circle(16,14,5,'n')
        north(g,13,10)
        g.line('d',7,18,13,24)
        g.line('a',6,19,12,25)
        thrust=round(sin(a*3))
        s.add(g,thrust,-thrust)
        s.spark(7,5,cos(a*2));s.spark(26,21,sin(a*3))
    elif name=='Blueprint':
        g.block(6,6,26,25,'t')
        g.box(6,6,25,23,'b')
        for j in range(4):
            g.box(7,8+4*j,24,8+4*j,'a')
            g.box(10+4*j,7,10+4*j,22,'a')
        g.poly('W',8,11,15,7,22,11,22,18,15,22,8,18)
        g.poly('n',10,12,15,9,20,12,20,17,15,20,10,17)
        north(g,12,11)
        for x in (3,24):
            g.block(x,4,x+4,27,'d')
            g.block(x,4,x+3,26,'a')
            g.box(x,5,x+1,24,'i')
            g.box(x+1,25,x+2,26,'t')
        s.add(g)
        h=Sprite()
        h.stamp(12,21,'..yyyyyyyyyyyhhrr/.wooooooooooohhrr/kllffffffffffmmss/..eeeeeeeeeeemmss')
        s.add(h,round(sin(2*a)),round(2+2*sin(2*a)))
        s.spark(21,8,cos(2*a))
    elif name=='Build':
        # Isometric modules drop into place in order, then lift off.
        for j,(x,y,light,mid,shade) in enumerate([
            (9,21,'W','h','m'),(22,21,'i','a','t'),(15,11,'y','o','e')
        ]):
            h=Sprite()
            h.poly(mid,x-6,y-3,x,y,x,y+8,x-6,y+5)
            h.poly(shade,x,y,x+6,y-3,x+6,y+5,x,y+8)
            h.poly(light,x-6,y-3,x,y-6,x+6,y-3,x,y)
            h.line('w',x-6,y-3,x,y-6)
            if j==2:
                h.line('f',x,y+1,x,y+7)
                h.stamp(x-3,y-4,'...n.../..nnn../.nn.nn.')
            lift=round(3*pose(t,.9+j*.7,.7))
            s.add(h,0,-lift)
        s.spark(25,6,cos(2*a));s.spark(5,8,sin(3*a))
    return s.img


def draw(name,t):
    t=t%4
    angle=t*tau/4
    if name.startswith('Membase'):
        return member(name[7:],t,angle)
    return voxel(name[10:],t,angle)


if __name__=='__main__':
    from pathlib import Path
    Path('items.json').write_text(json.dumps(items,indent=2,ensure_ascii=False)+'\n')
    for name,label in items:
        draw(name,0).save(name+'.png',optimize=True)
