"""Grok Bot at the lake. Four little stories on a 32 × 32 grid, timed in seconds."""
from math import cos, pi, sin
from .grok_lab import INK, LIGHT, PAINT, Scene, shell

ITEMS = [
    ('GrokBotCanoe', 'Grok Bot · Canoe crew'),
    ('GrokBotBugFishing', 'Grok Bot · Bug fishing'),
    ('GrokBotMarshmallow', 'Grok Bot · Marshmallow roast'),
    ('GrokBotMapleCup', 'Grok Bot · Maple Cup'),
]

CREAM, GOLD, HONEY, WOOD, BARK = LIGHT, '#FFD866', '#FC9867', '#B55736', '#682F44'
CORAL, RED, RUBY = '#FF6188', '#EF3856', '#982949'
FOAM, AQUA, LAKE = '#BCFFFF', '#78DCE8', '#367899'
MILK, PEARL, VIOLET = '#FFFFFF', '#DBD7F2', '#A098C6'
JADE, MINT, LEAF = '#28897C', '#4FDAA6', '#ADFFC1'
IRIS, LILAC, MAUVE = '#7553B5', '#AB84F7', '#D5BCFF'


def pulse(t, start, stop):
    return sin(pi * (t-start)/(stop-start))**2 if start < t < stop else 0


def step(t, start, stop):
    return (1-cos(pi*max(0, min(1, (t-start)/(stop-start)))))/2


class Lake(Scene):
    def stamp(self, x, y, rows, colors):
        for j, row in enumerate(rows):
            for i, key in enumerate(row):
                if key != '.':
                    self.rect(x+i, y+j, 1, 1, colors[key])

    def star(self, x, y, color, amount):
        if amount < .20:
            return
        if amount > .56:
            self.rect(x-1,y,3,1,color)
            self.rect(x,y-1,1,3,color)
        if amount > .90:
            self.rect(x,y-2,1,5,color)
        self.rect(x,y,1,1,CREAM if amount > .56 else color)

    def face(self, cx, cy, n, form, tints, ox, oy, blink):
        # Reuse the portrait contours with a shorter ramp for the lake palette.
        tones = dict(zip(PAINT['pearl'], tints))
        pixels = {tuple(bytes.fromhex(a[1:])): b for a,b in tones.items()}
        plate = shell(form,n,'pearl')
        for y in range(n):
            for x in range(n):
                p = plate.getpixel((x,y))
                if p[3]:
                    self.rect(cx+x-n//2,cy+y-n//2,1,1,pixels.get(p[:3],CREAM if p[0]==255 else INK))
        h = 4 if n <= 18 else 5
        for i in (0,1):
            x = cx - (3 if n<16 else 4) + ox + (4 if n<16 else 5 if n<=18 else 6)*i
            y = cy - h//2 + oy - i
            if blink:
                self.rect(x,y+2,3,1,INK)
                self.rect(x,y+1,1,1,INK)
            else:
                for j in range(h):
                    self.rect(x+int(j>=2),y+j,2,1,INK)

    def twig(self, a, b, color):
        for dx,dy in ((0,1),(1,0),(-1,0),(0,-1)):
            self.line(INK,(a[0]+dx,a[1]+dy),(b[0]+dx,b[1]+dy))
        self.line(color,a,b)

    def hand(self,x,y,body,shade):
        self.rect(x-2,y-2,5,5,INK,None,2)
        self.rect(x-1,y-1,3,3,shade,None,1)
        self.rect(x-1,y-1,3,2,body)
        self.rect(x-1,y-1,1,1,CREAM)

    def ripple(self,x,y,length):
        self.rect(x,y,length,1,LAKE)
        self.rect(x+1,y-1,length-2,1,AQUA)
        self.rect(x+2,y-1,max(1,length//3),1,FOAM)

    def canoe(self):
        t=self.t
        h=round(.8*sin(t*pi))
        self.star(4,6,GOLD,.6+.4*cos(t*pi))
        self.star(15,4,FOAM,.65+.35*sin(t*pi))
        self.star(28,8,GOLD,.5+.5*sin(t*pi+.1))
        for x,y,n in ((2,26,11),(11,29,7),(17,26,13),(23,29,5)):
            self.ripple(x+round(sin(pi*t+x)),y,n)
        # The two paddlers lean into the stroke a fraction of a beat apart.
        for i,(cx,shape,ramp) in enumerate((
            (9,0,(LAKE,'#51B9D2',AQUA,FOAM,CREAM)),
            (22,4,(WOOD,HONEY,GOLD,'#FFE99D',CREAM)))):
            p=pi*(t-i*.10)
            self.face(cx+round(.7*sin(p)),12+h+int(i==0),14,shape,ramp,-i,-(1-i),
                      abs(t-(1.13+i*1.2))<.08)
        self.stamp(1,15+h,(
            '###........................###',
            '#cc##....................##rc#',
            '.#wcc####################rrr#.',
            '.#rcwwcccccccccccccccccccrrb#.',
            '..#rccrrrrrrrrrrrrrrrrrrrbb#..',
            '...#rrrrrrrrrrrrrrrrrrrbbb#...',
            '....##bbbbbbbbbbbbbbbbbb##....',
            '......##################......',
        ),{'#':INK,'w':CREAM,'c':CORAL,'r':RED,'b':RUBY})
        for i,cx in enumerate((10,22)):
            p=pi*(t-i*.10)
            x=cx-4+round(2.1*sin(p+0.7))
            y=23+h+round(1.7*cos(p+0.7))
            a,b=cx+2-round(sin(p)),15+h
            self.twig((a,b),(x,y),HONEY)
            self.rect(a-1,b-1,3,1,INK)
            self.stamp(x-3,y-2,('...##.','..#wg#','.#wgo#','#wgo#.','#go#..','.##...'),
                       {'#':INK,'w':CREAM,'g':GOLD,'o':WOOD})
            self.hand(a-1,b+2,AQUA if i==0 else GOLD,LAKE if i==0 else HONEY)
            if y>=24:
                self.ripple(x-3,min(28,y+2),7)
            if .35<(p%(2*pi))<1.25:
                self.rect(x-4,y-1,1,2,AQUA)
                self.rect(x-5,y-2,1,1,FOAM)

    def fishing(self):
        t=self.t
        # Dip the catch, wait for a bite, then lift it with a little spring.
        dip=step(t,.12,.94)-step(t,1.65,2.44)
        pop=pulse(t,2.2,2.96)
        tip=round(3*dip-1.4*pop)
        catch=round(11*dip-3*pop)
        h=round(1.5*dip-1.3*pop)
        self.face(10,17+h,18,0,('#19536A',JADE,MINT,LEAF,CREAM),-1,int(dip>.5),
                  abs(t-1.76)<.1 or abs(t-3.07)<.09)
        self.stamp(1,4+h,(
            '.....########....',
            '....#wggggggg#...',
            '....#gggggggo#...',
            '...#wgggggggoo#..',
            '...#rrrccccrrr#..',
            '.##oooooooooooo##',
            '#wwggggggggggggoo',
            '##ooooooooooooo##',
            '..#############..'
        ),{'#':INK,'r':RUBY,'c':CORAL,'o':WOOD,'w':CREAM,'g':GOLD})
        self.rect(17,10+h,1,1,INK)
        self.line(INK,(6,9+h),(4,5+h),(3,4+h))
        self.line(CORAL,(5,7+h),(3,5+h))
        self.rect(3,5+h,1,2,RED)
        for p,q in zip(((12,25+h),(18,9+tip),(21,5+tip)),((18,9+tip),(21,5+tip),(26,5+tip))):
            self.twig(p,q,GOLD)
        self.hand(14,21+h,MINT,JADE)
        self.rect(10,23+h,4,4,INK,None,1)
        self.rect(11,24+h,2,2,CORAL)
        x=25+round(1.2*sin(2*pi*t))
        y=15+catch
        self.line(AQUA,(26,5+tip),(x,y-1))
        self.rect(x-1,y-5,3,4,INK,None,1)
        self.rect(x,y-4,1,1,CREAM)
        self.rect(x,y-3,1,1,RED)
        if catch>=10:
            self.rect(x-1,y-4,3,1,CREAM)
            self.rect(x-1,y-3,3,1,RED)
        self.stamp(x-4,y-2,(
            '..#...#..',
            '...###...',
            '..#w#w#..',
            '#.#r#c#.#',
            '.#wc#cr#.',
            '##cc#cr##',
            '.#rr#rr#.',
            '#.#####.#',
        ),{'#':INK,'w':CREAM,'c':CORAL,'r':RED})
        if catch>3:
            for j in range(24,32):
                for i in range(18,31):
                    self.img.putpixel((i,j),(0,0,0,0))
        self.ripple(17,26,14)
        self.ripple(20+round(sin(t*pi)),29,8)
        self.ripple(3+round(cos(t*pi)),29,8)
        for a in (.63,1.96):
            q=(t-a)/.53
            if 0<q<1:
                for side in (-1,1):
                    self.rect(24+side*round(3+3*q),24-round(5*sin(pi*q)),1,2,AQUA)
        self.star(29,10,GOLD,.75-.74*dip)
        self.star(21,16,FOAM,pulse(t,2.32,3.15))

    def roast(self):
        t=self.t
        wait=step(t,.16,1.05)-step(t,2.12,2.9)
        delight=pulse(t,2.52,3.45)
        h=round(wait-delight)
        self.face(11,16+h,20,6,('#613F90',IRIS,LILAC,MAUVE,CREAM),-1,-1,
                  abs(t-.62)<.08 or 2.79<t<3.12)
        self.rect(6,19+h,2,1,CORAL)
        self.rect(14,18+h,2,1,CORAL)
        self.star(4,6,GOLD,.75+.22*sin(t*pi))
        self.star(15,3,CORAL,.67+.33*sin(t*pi))
        # Cross the logs, keeping both cut ends clear of the flames.
        self.stamp(15,24,(
            '.###......####.',
            '#ggb######roog#',
            '#oroooooooroog#',
            '.##bbbbbbbb###.',
            '#woogooooooo#..',
            '#grog####boog#.',
            '.###.....####..',
        ),{'#':INK,'b':BARK,'r':BARK,'w':CREAM,'o':WOOD,'g':HONEY})
        flicker=round(sin(4*pi*t))
        sway=round(cos(3*pi*t))
        self.poly(INK,(16,23),(17,18),(20,20),(22+sway,15+flicker),
                  (25,19),(27,17-sway),(28,23),(26,26),(19,26))
        self.poly(RED,(17,23),(18,20),(20,21),(22+sway,16+flicker),
                  (25,21),(26,19-sway),(27,23),(25,25),(19,25))
        self.poly(HONEY,(18,23),(19,21),(21,22),(22+sway,18+flicker),
                  (24,22),(26,21),(25,24),(24,25),(20,25))
        self.poly(GOLD,(20,24),(22-sway,20+flicker),(23,23),(25,22),(24,25),(20,25))
        self.rect(21,24,3,2,CREAM)
        self.rect(22,23,1,1,CREAM)
        for i,x in enumerate((19,27,24)):
            q=(t*.75+i*.34)%1
            if q<.82:
                self.rect(x+round(1.4*sin(q*7)),18-round(13*q),1,2-int(q>.4),
                          HONEY if i==1 else GOLD)
        x,y=23+round(wait),9+round(3*wait-2*delight)
        self.twig((10,23+h),(x+2,y-1),HONEY)
        self.hand(13,21+h,LILAC,IRIS)
        toasted=1.5<t<3.6
        self.stamp(x-4,y-4,(
            '...####..',
            '.##wwww#.',
            '#wwwwww#.',
            '#wwwwwww#',
            '.#wwwwww#',
            '.#wwwwwt#',
            '..#wwtt#.',
            '..#tt##..',
            '...##....',
        ),{'#':INK,'w':CREAM,'t':HONEY if toasted else PEARL})
        if toasted:
            self.rect(x,y+1,2,1,GOLD)
            self.rect(x+2,y,1,1,GOLD)
        self.star(29,6,GOLD,delight)

    def cup(self):
        t=self.t
        # The Chief ducks behind the rim, pops up and lands with a small bounce.
        duck=pulse(t,.5,1.45)
        jump=pulse(t,1.23,2.30)
        h=round(4*duck-2*jump+1.1*pulse(t,2.22,2.77))
        self.face(16,11+h,16,0,(VIOLET,PEARL,MILK,MILK,CREAM),1,-1,
                  abs(t-1.08)<.16 or abs(t-2.65)<.08)
        for i,(x,y,col) in enumerate(((4,9,CORAL),(8,4,AQUA),(25,5,GOLD),(28,11,AQUA),
                                      (6,12,GOLD),(22,3,CORAL),(3,5,GOLD),(27,7,CORAL))):
            phase=((t-1.48)*.25+i*.04)%1
            if phase<.8:
                side=-1 if x<16 else 1
                x+=side*round(1.1*sin(phase*10))
                y+=round(4.5*(phase-.58))
                if i in (0,2,5):
                    self.star(x,max(3,y),col,.78+.22*cos(phase*18))
                else:
                    self.rect(x,y,1,1,col)
                    self.rect(x+round(sin(12*phase)),y+1,1,1,col)
        # Matching engraved handles.
        for side in (-1,1):
            x=2 if side<0 else 22
            self.rect(x,14,8,9,INK,None,2)
            self.rect(x+1,15,6,7,HONEY,None,1)
            self.rect(x+1,15,6,2,GOLD)
            self.rect(x+1,16,1,2,CREAM)
            self.rect(x+2,17,4,4,INK,None,1)
            self.rect(x+3,18,2,2,(0,0,0,0))
        self.stamp(6,13,(
            '.##################.',
            '#wwwwwwwwwwggggggoo#',
            '#gggggggggggggggggo#',
            '.#ooooooooooooooob#.',
            '.#gwggggggggggggob#.',
            '.#gwggggggggggggob#.',
            '..#wgggggggggggoo#..',
            '..#ggggggggggggob#..',
            '...#ggggggggggob#...',
            '....#ogggggggoo#....',
            '.....##ooooob##.....',
            '.......#gggo#.......',
            '.......#wggo#.......',
            '......#wggggo#......',
            '....##oooooobb##....',
            '...#wwgggggggggo#...',
            '...#oooooooobbbb#...',
            '....############....',
        ),{'#':INK,'b':WOOD,'o':HONEY,'g':GOLD,'w':CREAM})
        self.stamp(11,16,(
            '....r....',
            '..r.c.r..',
            'r.rcrrr.r',
            'crrrrrrrr',
            '.rrrrrrr.',
            '..bbrbb..',
            '....b....',
        ),{'r':RED,'c':CORAL,'b':RUBY})
        for x in (10,21):
            self.hand(x,14-round(4*jump),MILK,VIOLET)
        self.star(6,23,GOLD,pulse(t,2.2,2.9))
        self.star(25,24,CREAM,pulse(t,2.64,3.7))


def draw(name, seconds):
    scene=Lake(seconds%4)
    index=next(i for i,(key,_) in enumerate(ITEMS) if key==name)
    (scene.canoe,scene.fishing,scene.roast,scene.cup)[index]()
    return scene.img
