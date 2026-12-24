"""Six Grok Bot role portraits on a 32 px grid. Draw frames in seconds."""
from math import cos, pi, sin
from .grok_lab import INK, LIGHT, WHITE, Scene, shell

ITEMS = [
    ('GrokBotBusinessAdmin', 'Grok Bot · Business admin'),
    ('GrokBotVoxelStudio', 'Grok Bot · Voxel North studio'),
    ('GrokBotMapleEditor', 'Grok Bot · Maplepreneur editor'),
    ('GrokBotMembaseCare', 'Grok Bot · Membase customer success'),
    ('GrokBotClientDesk', 'Grok Bot · Voxel North client desk'),
    ('GrokBotChiefOfStaff', 'Grok Bot · Chief of staff'),
]

# The six base silhouettes mirror the avatars. Keep the tilted eye pair
# visible above the action and ink the accessories with the same keyline.
DARK, PLUM, LILAC, PEARL = '#392D4E', '#62507B', '#AB9DF2', '#D6D2F9'
ICE, CYAN, TEAL = '#C6FFFF', '#78DCE8', '#367899'
GOLD, PEACH, ORANGE = '#FFD866', '#FC9867', '#E67038'
PINK, RED = '#FF6188', '#B72C57'


def arc(t, start, end):
    """A single eased excursion with a still pose at both ends."""
    return sin(pi*(t-start)/(end-start))**2 if start < t < end else 0


class Portrait(Scene):
    def face(self, form, color, size, cx, cy, eye, look, blink):
        x,y = cx-size//2, cy-size//2
        # Strong app colours make the crew easy to identify at 32 px.
        flat = shell(form, size, color)
        tint = {'fern':('#7AD694','#2BC883'),'amber':('#FC9867','#FF8538'),
                'rose':('#FF6188','#FF495D'),'lilac':('#AB84F7','#A079FF'),
                'blue':('#519EFF','#359BFF'),'pearl':('#D9DDF2','#FCFCFA')}
        paint,ink = tint[color]
        mask = flat.convert("RGB")
        from_rgb = tuple(bytes.fromhex(paint[1:]))
        pixels = mask.load()
        self.img.alpha_composite(flat, (x,y))
        for u in range(size):
            for v in range(size):
                if pixels[u,v] == from_rgb:
                    self.rect(x+u,y+v,1,1,ink)
        for side in (-1,1):
            u = eye[0]+side*(3 if form == 0 else 4)+look[0] - int(side == 1 and form in (2, 9, 12))
            v = eye[1]+look[1] - (side == 1)
            if blink:
                self.rect(u-1,v+3,4,1,INK)
                self.rect(u+2,v+2,1,1,INK)
                continue
            for j,offset in enumerate((-1,-1,0,0,1,1)):
                self.rect(u+offset-1,v+j,3,1,INK)
            self.rect(u-2,v,1,1,DARK)
            self.rect(u+2,v+5,1,1,DARK)
            self.rect(u-1,v+1,1,1,LIGHT)

    def admin(self):
        # Watch the keypad, enter two numbers and turn the display into a tick.
        t=self.t
        enter = 0.42<t<1.92
        blink=1.95<t<2.10 or 3.46<t<3.59
        h = -round(sin(pi*t))
        self.face(2,'fern',24,14,15+h,(14,10+h),(-int(enter and t<1.05),-int(t>1.2 and t<2.1)),blink)
        self.light(7,5,GOLD)
        self.light(26,7,CYAN,1.9)
        lift=round(arc(t,2.03,3.2))
        x,y=15,16-lift
        self.rect(x,y,12,14,PLUM,INK,2)
        self.rect(x+1,y+1,10,11,LILAC,None,1)
        self.rect(x+2,y+2,8,4,INK)
        self.rect(x+3,y+3,6,2,CYAN)
        if 2.02<t<3.36:
            self.rect(x+3,y+2,6,3,'#A9DC76')
            self.line(INK,(x+4,y+3),(x+5,y+4),(x+7,y+2))
        else:
            self.rect(x+8,y+3,1,2,TEAL)
            if .65<t<2:self.rect(x+6,y+3,1,2,TEAL)
            if 1.42<t<2:self.rect(x+4,y+3,1,2,TEAL)
        for j in range(6):
            col=LIGHT if j<5 else GOLD
            down=(j==0 and .55<t<.75) or (j==4 and 1.3<t<1.54) or (j==5 and 1.74<t<1.92)
            u,v=x+2+j%3*3,y+7+j//3*3
            self.rect(u,v,2,3,DARK)
            self.rect(u,v+int(down),2,2,PINK if down else col)
        # A gold coin rolls through the light on the other side.
        cx=8
        cy=22-round(arc(t,.55,1.49)*2)
        r=round(3*abs(cos(pi*arc(t,.55,1.49))))
        self.d.ellipse((cx-r-1,cy-4,cx+r+1,cy+4),ORANGE,INK)
        self.d.ellipse((cx-r,cy-3,cx+r,cy+2),GOLD)
        if r>1:
            self.rect(cx-1,cy-3,2,1,LIGHT)
            self.rect(cx,cy-1,1,3,ORANGE)

    def studio(self):
        # A shop opens inside a browser. A pixel cursor picks the front window.
        t=self.t
        h=-round(arc(t,.25,1.8)+arc(t,2.55,3.65))
        blink=1.68<t<1.82 or 3.14<t<3.27
        self.face(8,'blue',27,15,15+h,(14,10+h),(int(.45<t<2.9),0),blink)
        self.light(6,6,GOLD)
        self.light(25,5,CYAN,2.8)
        self.light(6,24,CYAN,1.65)
        x,y=11,16
        self.rect(x,y,17,14,DARK,INK,2)
        self.rect(x+1,y+1,15,2,LILAC)
        self.rect(x+2,y+1,1,1,LIGHT)
        self.rect(x+4,y+1,1,1,PEARL)
        self.rect(x+7,y+1,7,1,PLUM)
        self.rect(x+2,y+5,13,8,PEARL)
        self.rect(x+3,y+7,6,5,INK)
        lit=1.51<t<3.44
        self.rect(x+4,y+8,4,3,GOLD if lit else CYAN)
        self.rect(x+4,y+8,2,1,LIGHT)
        self.rect(x+4,y+9,1,1,LIGHT)
        self.rect(x+10,y+8,3,5,PLUM)
        self.rect(x+10,y+9,1,1,LIGHT)
        drop=round(arc(t,1.55,2.1))
        self.rect(x,y+3,17,5+drop,INK)
        for i in range(5):
            u=x+1+i*3
            self.rect(u,y+4,3,2+drop,PINK if i%2==0 else LIGHT)
            self.rect(u,y+6+drop,3,1,RED if i%2==0 else LILAC)
            self.rect(u+1,y+7+drop,1,1,RED if i%2==0 else LILAC)
        # Hover, click and return to the corner.
        r=arc(t,.4,2.8)
        u,v=23-round(5*r),23-round(1*r)
        for j,row in enumerate(('XX.....','XOX....','XOOX...','XOOOX..','XOOOOX.','XOOOXXX','XOXXOX.','XX..X..')):
            for i,ch in enumerate(row):
                if ch!='.':self.rect(u+i-1,v+j-1,1,1,LIGHT if ch=='O' else INK)
        self.light(28,14,GOLD,2.34)

    def editor(self):
        t=self.t
        h=-round(sin(t*pi))
        blink=1.54<t<1.68 or 3.5<t<3.64
        stroke = .08<t<3.13
        self.face(12,'lilac',25,14,14+h,(14,9+h),(int(.65<t<1.44 or 2.26<t<3.08),int(stroke)),blink)
        self.light(5,4,GOLD)
        self.light(27,8,CYAN,2.12)
        # Folded stationery, a coral leaf seal and two lines of copy.
        self.rect(5,18,18,11,LILAC,INK,1)
        self.rect(6,19,16,8,LIGHT)
        self.rect(7,27,13,1,PEARL)
        self.line(PLUM,(20,27),(21,26),(21,27),(20,27))
        for j,row in enumerate(('...p...','.p.p.r.','.ppprr.','ppprrrr','.pprrr.','...r...','...r...')):
            for i,char in enumerate(row):
                if char!='.':self.rect(7+i,20+j,1,1,PINK if char=='p' or i+j<6 else RED)
        sweep=0
        lift=0
        if .18<t<3.36:
            sweep=round(3*((t-.18)%1.59)/1.59)
            lift=2+round(arc(t,1.4,1.8)*2) if t<1.77 else 0
        self.rect(15,21,2+sweep if .18<t<1.77 else 5,1,PLUM)
        self.rect(15,23,2+sweep if 1.77<=t<3.36 else 2,1,LILAC)
        x,y=15+sweep,25-lift
        # The pencil rises on the return stroke.
        self.poly(INK,(x-1,y+1),(x,y-4),(x+8,y-12),(x+10,y-12),(x+12,y-10),(x+12,y-8),(x+4,y))
        self.line(PEACH,(x+2,y-2),(x+9,y-9),w=3)
        self.line(GOLD,(x+1,y-3),(x+7,y-9),w=2)
        self.rect(x+1,y-2,2,2,LIGHT)
        self.line(INK,(x+6,y-9),(x+9,y-6))
        self.line(PEARL,(x+7,y-10),(x+10,y-7))
        self.line(PINK,(x+8,y-10),(x+10,y-8),w=2)
        self.rect(x+9,y-11,1,1,LIGHT)

    def care(self):
        t=self.t
        h=-round(arc(t,.4,1.35)+arc(t,1.5,2.5)+arc(t,2.7,3.75))
        # The heart leans into a pair of headphones.
        self.d.ellipse((3,3+h,28,28+h),None,INK,4)
        self.d.ellipse((4,4+h,27,27+h),None,PLUM,2)
        self.line(LILAC,(10,6+h),(12,5+h),(19,5+h),(21,6+h))
        self.rect(13,4+h,5,1,PEARL)
        self.rect(3,18,26,12,(0,0,0,0))
        self.face(5,'rose',24,16,16+h,(16,11+h),(-int(.5<t<1.35),0),1.21<t<1.37 or 3.2<t<3.33)
        for x in (3,24):
            self.rect(x,12+h,5,10,PLUM,INK,2)
            self.rect(x+1,13+h,3,6,CYAN,None,1)
            self.rect(x+1,14+h,1,3,ICE)
            self.rect(x+2,18+h,2,2,TEAL)
        self.line(INK,(5,20+h),(7,24+h),(11,26+h),(15,26+h),w=3)
        self.line(LILAC,(5,20+h),(7,24+h),(11,26+h),(15,26+h))
        self.rect(13,24+h,6,5,DARK,INK,2)
        self.rect(14,25+h,4,2,CYAN,None,1)
        self.rect(15,25+h,2,1,ICE)
        # A small heart pops out of the headset after each reply.
        phase=(t+.95)%2
        if .26<phase<1.66:
            y=9-round(phase*4)
            for j,row in enumerate(('0110110','1222221','1222221','0122210','0012100','0001000')):
                for i,ch in enumerate(row):
                    if ch!='0':self.rect(23+i,y+j,1,1,INK if ch=='1' else PINK)
            self.rect(24,y+1,1,1,LIGHT)
            self.light(22,26,GOLD,2.1)

    def desk(self):
        t=self.t
        h=-round(arc(t,.2,1.24)+arc(t,2,3.5))
        self.face(9,'amber',26,14,14+h,(13,11+h),(0,-int(1.22<t<2.75)),1.25<t<1.4 or 3.3<t<3.47)
        self.light(24,7,CYAN)
        self.light(5,9,GOLD,2.4)
        # White collar, ready for a client call.
        self.poly(LIGHT,(5,18+h),(12,21+h),(18,18+h),(17,23+h),(9,25+h),(6,22+h),edge=INK)
        self.poly(CYAN,(9,21+h),(12,21+h),(14,23+h),(13,25+h),(15,27+h),(12,29+h),(9,27+h),(10,24+h),edge=INK)
        # Briefcase handle lags the bob. Undo the clasp and lift out a note.
        u=round(arc(t,2.18,3.64))
        x,y=15,20-u
        self.rect(x+3,y-3,7,5,PLUM,INK,1)
        self.rect(x+5,y-1,3,2,INK)
        self.rect(x,y,13,9,PLUM,INK,2)
        rise=round(4*arc(t,.4,2.4))
        if rise:
            self.rect(x+2,y-rise,10,7,LIGHT,INK,1)
            self.rect(x+3,y-rise+2,5,1,TEAL)
            self.rect(x+3,y-rise+4,3,1,LILAC)
        self.rect(x,y,13,5,LILAC,INK,1)
        self.rect(x+1,y+1,11,1,PEARL)
        self.rect(x+2,y+5,9,1,DARK)
        self.rect(x+4,y+3,5,4,GOLD,INK,1)
        self.rect(x+5,y+4,3,1,LIGHT)
        self.light(27,15,GOLD,1.85)


    def chief(self):
        # The original pearl avatar, still apart from a single soft blink.
        self.d.ellipse((1,1,30,30),INK)
        self.d.ellipse((2,2,29,29),'#B6ADDA')
        self.d.arc((2,2,29,29),5,54,'#C4BCE5')
        self.d.ellipse((2,2,29,28),'#D8D3F0')
        self.d.ellipse((2,2,28,27),'#ECEAFB')
        self.d.ellipse((2,2,28,26),'#FFFFFF')
        self.d.arc((2,2,29,29),195,278,'#FFF7D9')
        self.d.arc((3,3,28,28),210,264,'#FFFCED')
        # Both eyes keep the original rightward lean and stagger.
        opening = abs(self.t-2.34)
        for x,y in ((16,9),(23,7)):
            if opening < .06:
                self.rect(x-1,y+3,4,1,INK)
                continue
            height = 3 if opening < .10 else 5 if opening < .14 else 7
            for j in range(height):
                k=j+(7-height)//2
                dx=x+(-1 if k<2 else 1 if k>3 else 0)
                self.rect(dx-1,y+k,3,1,INK)
                if not j:
                    self.rect(dx-1,y+k,1,1,'#575162')
                if j==height-1:
                    self.rect(dx+1,y+k,1,1,'#393343')


def draw(name,seconds):
    scene=Portrait(seconds%4)
    index=next(i for i,(key,_) in enumerate(ITEMS) if key==name)
    (scene.admin,scene.studio,scene.editor,scene.care,scene.desk,scene.chief)[index]()
    return scene.img
