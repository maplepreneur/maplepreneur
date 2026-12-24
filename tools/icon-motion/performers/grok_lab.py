"""Grok Bot studio. All poses and timing live on a transparent 32-cell grid."""
from functools import lru_cache
from math import pi, cos, sin, radians
from PIL import Image, ImageDraw

ITEMS = [
    ('GrokBotOrbit', 'Grok Bot · Orbit'),
    ('GrokBotPuff', 'Grok Bot · Puff'),
    ('GrokBotTilt', 'Grok Bot · Tilt'),
    ('GrokBotSpark', 'Grok Bot · Spark'),
    ('GrokBotClover', 'Grok Bot · Clover'),
    ('GrokBotPebble', 'Grok Bot · Pebble'),
    ('GrokBotBloom', 'Grok Bot · Bloom'),
    ('GrokBotDroplet', 'Grok Bot · Droplet'),
    ('GrokBotCapsule', 'Grok Bot · Capsule'),
    ('GrokBotWedge', 'Grok Bot · Wedge'),
    ('GrokBotGem', 'Grok Bot · Gem'),
    ('GrokBotNova', 'Grok Bot · Nova'),
    ('GrokBotHexagon', 'Grok Bot · Hexagon'),
    ('GrokBotFrost', 'Grok Bot · Frost'),
    ('GrokBotDuo', 'Grok Bot · Bot pair'),
    ('GrokBotTrio', 'Grok Bot · Three bots'),
    ('GrokBotSwarm', 'Grok Bot · Swarm'),
    ('GrokBotHuddle', 'Grok Bot · Team huddle'),
    ('GrokBotHandoff', 'Grok Bot · Task handoff'),
    ('GrokBotRelay', 'Grok Bot · Relay'),
    ('GrokBotDebate', 'Grok Bot · Debate'),
    ('GrokBotConsensus', 'Grok Bot · Consensus'),
    ('GrokBotOrchestrator', 'Grok Bot · Orchestrator'),
    ('GrokBotPairing', 'Grok Bot · Pair programming'),
    ('GrokBotPrompt', 'Grok Bot · Prompt editor'),
    ('GrokBotResearch', 'Grok Bot · Reading sources'),
    ('GrokBotNotebook', 'Grok Bot · Taking notes'),
    ('GrokBotPlanner', 'Grok Bot · Planning board'),
    ('GrokBotAnalyst', 'Grok Bot · Data analysis'),
    ('GrokBotSorter', 'Grok Bot · Sorting files'),
    ('GrokBotTranslate', 'Grok Bot · Translation'),
    ('GrokBotTranscribe', 'Grok Bot · Transcription'),
    ('GrokBotIllustrate', 'Grok Bot · Illustration'),
    ('GrokBotTerminal', 'Grok Bot · Terminal'),
    ('GrokBotConnect', 'Grok Bot · Tool calls'),
    ('GrokBotReview', 'Grok Bot · Code review'),
    ('GrokBotTune', 'Grok Bot · Fine-tuning'),
    ('GrokBotBenchmark', 'Grok Bot · Benchmark'),
    ('GrokBotLatency', 'Grok Bot · Latency'),
    ('GrokBotBudget', 'Grok Bot · Token budget'),
    ('GrokBotContext', 'Grok Bot · Context window'),
    ('GrokBotMemory', 'Grok Bot · Memory'),
    ('GrokBotCache', 'Grok Bot · Cache hit'),
    ('GrokBotExperiment', 'Grok Bot · A/B test'),
    ('GrokBotParallel', 'Grok Bot · Parallel runs'),
    ('GrokBotRetry', 'Grok Bot · Retry loop'),
    ('GrokBotEval', 'Grok Bot · Evaluation'),
    ('GrokBotDistill', 'Grok Bot · Summarize'),
    ('GrokBuild', 'Grok Build app'),
]

INK, LIGHT, WHITE = '#1B1524', '#FFF7D9', '#FCFCFA'
# shadow, half tone, base, rim and glint
PAINT = {
    'plum': ('#352848','#53416C','#8C73C8','#AB9DF2','#DACFFF'),
    'pearl': ('#777199','#ADAACA','#D9DDF2','#F5F4FF','#FFFFFF'),
    'rose': ('#822545','#C13860','#FF6188','#FF9AAF','#FFDAC8'),
    'ocean': ('#214D70','#318DAB','#61C9DE','#88ECF4','#CEFFFF'),
    'amber': ('#8F393E','#D46939','#FC9867','#FFD866','#FFE89E'),
    'fern': ('#225454','#379874','#7AD694','#A9DC76','#DAFFAE'),
    'blue': ('#33366D','#415DC1','#519EFF','#82D9FF','#CCF8FF'),
    'lilac': ('#543686','#8953BF','#AB84F7','#CEB3FF','#F4DEFF'),
    'pink': ('#792665','#BB418E','#F669AF','#FF94CD','#FFD4E6'),
    'cocoa': ('#682F44','#955039','#C77949','#EBA260','#FFDB9C'),
    'ice': ('#354273','#5B76AE','#92BADA','#B8E5F4','#DAFFFF'),
    'classic': ('#252039','#3F375F','#8371B9','#AB9DF2','#78DCE8')
}
D,P,V,L,H = PAINT['plum']
B,T,C,A,F = PAINT['ocean']
R,S,M,N,U = PAINT['rose']
W,O,G,Y,Z = PAINT['amber']
J,Q,E,K,I = PAINT['fern']
ADVENT = ('pearl','ocean','rose','amber','fern','cocoa','pearl',
          'blue','pink','amber','lilac','rose','amber','ice')
TAU = 2*pi

@lru_cache(maxsize=None)
def silhouette(form, size):
    """Rasterize a small silhouette with hard edges and a one-pixel ink keyline."""
    f=Image.new('1',(size,size))
    pen=ImageDraw.Draw(f)
    r=(size-1)/2
    def point(x,y):
        return round(r*(1+x)),round(r*(1+y))
    def oval(x,y,a,b):
        pen.ellipse((*point(x-a,y-b),*point(x+a,y+b)),1)
    def poly(*coords):
        pen.polygon([point(*p) for p in coords],1)
    def ray(a,length):
        return cos(a)*length,sin(a)*length
    if form==0:
        oval(0,0,1,1)
    elif form==1:
        oval(-.32,.04,.68,.8)
        oval(.25,-.19,.62,.68)
        oval(.34,.04,.66,.58)
        oval(-.47,.38,.49,.44)
    elif form==2:
        poly((-.98,-.54),(.5,-1),(.64,-.96),(1,.52),(.95,.66),(-.5,1),(-.64,.96),(-1,-.45))
    elif form==3:
        for x,y in ((-.44,.10),(.44,-.10),(.10,.44),(-.10,-.44)):
            oval(x,y,.47,.47)
        poly((-1,.14),(-.43,-.3),(-.16,-1),(.38,-.37),(1,-.13),(.41,.35),(.16,1),(-.31,.42))
    elif form in (4,6):
        count=4 if form==4 else 6
        for i in range(count):
            a=TAU*i/count+(.51 if count==4 else .29)
            x,y=ray(a,.588)
            s=.505 if count==4 else .405
            oval(x,y,s,s)
        oval(0,0,.65,.65)
    elif form==5:
        oval(-.27,-.02,.73,.69)
        oval(.30,-.18,.65,.69)
        oval(.18,.27,.48,.53)
        poly((-.72,.5),(0,-.8),(.92,-.04),(.54,.63),(0,.78))
    elif form==7:
        oval(0,.15,.90,.85)
        poly((-.88,-.02),(-.72,-.49),(-.48,-.94),(-.35,-1),(-.16,-.96),(.64,-.36),(.9,.12))
    elif form==8:
        oval(-.32,.1,.69,.69)
        oval(.32,-.1,.69,.69)
        poly((-.47,-.58),(.17,-.79),(.47,.58),(-.17,.79))
    elif form==9:
        poly((-.8,.7),(-.63,-.77),(-.46,-.95),(-.28,-.9),(.92,-.02),(.95,.14),(.83,.31),(-.45,.94),(-.64,.93))
    elif form==10:
        poly((-1,-.13),(-.53,-.97),(-.37,-.98),(.54,-.61),(.95,.37),(.89,.56),(-.38,.93),(-.54,.89))
    elif form==11:
        poly(*[ray(i*TAU/14-.2,1.08 if i%2==0 else .68) for i in range(14)])
        for i in range(7):
            x,y=ray(i*TAU/7-.2,.85)
            oval(x,y,.16,.16)
    elif form==12:
        poly(*[ray(i*TAU/6+.17,1.04) for i in range(6)])
    else:
        oval(0,0,.605,.605)
        for i in range(6):
            a=i*TAU/6+.1
            def limb(x,y):
                return point(x*cos(a)-y*sin(a),x*sin(a)+y*cos(a))
            for side in (1,-1):
                pen.line([limb(.39,.0),limb(.995,0)],1,width=max(2,round(size*.15)))
                pen.line([limb(.65,0),limb(.81,.255*side)],1,width=max(2,round(size*.115)))
    pixels={(x,y) for x in range(size) for y in range(size) if f.getpixel((x,y))}
    return frozenset(pixels)


@lru_cache(maxsize=None)
def shell(form,size,colour):
    cells=silhouette(form,size)
    shell=Image.new('RGBA',(size,size))
    shade,mid,body,high,glint=PAINT[colour]
    for x,y in cells:
        def close(dx,dy):
            return (x+dx,y+dy) in cells
        top=not close(0,-1) or not close(-1,0)
        bottom=not close(1,0) or not close(0,1)
        if top or bottom:
            pixel=INK
        elif colour=='classic':
            pixel='#110D20'
            if not close(-3,-3) or not close(3,3):
                pixel=shade
            if not close(2,2) or not close(-2,-2):
                pixel=mid
            if not close(0,-2) and x<size*.69:
                pixel=high
            if not close(0,2) and size*.33<x<size*.78:
                pixel=glint
            if not close(-1,-1) and x<size*.45:
                pixel=WHITE
        else:
            pixel=body
            if not close(-3,-4) and x+y<size*.75:
                pixel=high
            if not close(3,4) and x+y>size:
                pixel=mid
            if not close(0,3) or not close(3,0):
                pixel=mid
            if not close(1,1) or not close(0,2) or not close(2,0):
                pixel=shade
            if (not close(-1,-2) or not close(-2,-1)) and x+y<size*.99:
                pixel=high
            if not close(-1,-1) and x+y<size*.74:
                pixel=glint
            if not close(-3,-3) and close(-1,-1) and .22*size<x<.42*size and y<size*.45:
                pixel=LIGHT
            if not close(-2,-2) and .24*size<x<.52*size and y<size*.42:
                pixel=glint
        if size<=19:
            if pixel in (glint,WHITE):
                pixel=LIGHT
            elif pixel==high and colour not in ('classic','pearl'):
                pixel=body
            elif size<=15 and pixel in (shade,mid) and pixel!=INK:
                pixel=mid
        shell.putpixel((x,y),_rgba(pixel))
    return shell


@lru_cache(None)
def _rgba(color):
    return tuple(bytes.fromhex(color[1:]))+(255,)


class Scene:
    def __init__(self,t):
        self.t=t
        self.img=Image.new('RGBA',(32,32))
        self.d=ImageDraw.Draw(self.img)
        self.tick=int(t*8)
        self.beat=round(sin(t*pi))
        self.phase=sin(t*pi/2)

    def rect(self,x,y,w,h,color,edge=None,r=0):
        if not r:
            self.d.rectangle((x,y,x+w-1,y+h-1),color,edge)
        else:
            self.d.rounded_rectangle((x,y,x+w-1,y+h-1),r,color,edge)

    def line(self,color,*points,w=1):
        self.d.line(points,fill=color,width=w)

    def poly(self,color,*points,edge=None):
        self.d.polygon(points,fill=color,outline=edge)

    def light(self,x,y,color=Y,delay=0):
        t=(self.t+delay)%4
        if .55<t<3.5:
            return
        self.rect(x,y,1,1,color)
        if t<.27 or t>3.82:
            self.rect(x-1,y,3,1,color)
            self.rect(x,y-1,1,3,color)
            self.rect(x,y+1,1,1,O if color==Y else T)
            self.rect(x,y,1,1,LIGHT if color==Y else WHITE)

    def bot(self,cx,cy,s,form=0,color='classic',look=0,phase=0,focus=False):
        tick=(self.t+phase)%4
        blink=1.22<=tick<1.36 or 3.34<=tick<3.45
        dx=round(sin(tick*pi/2)) if look is None else look
        dy=int(2<tick<2.86 and focus)
        x,y=cx-s//2,cy-s//2
        self.img.alpha_composite(shell(form,s,color),(x,y))
        wide=s>=22
        large=s>=17
        cy-=int(large)
        if form in (5,8):cy-=1
        if form==9:cy+=1; dx=min(dx,0)-1
        space=4 if wide else 3 if large else 2
        for i,side in enumerate((-1,1)):
            px=cx+dx+side*space-1
            py=cy+dy-(2 if large else 1)-int(side==1 and large)
            accent=LIGHT if color=='classic' else INK
            if blink:
                self.rect(px,cy+dy,3 if large else 2,1,accent)
            else:
                length=7 if wide else 5 if large else 3
                for j in range(length):
                    shift=(j//3-1) if wide else int(j>=3) if large else 0
                    self.rect(px+shift,py+j,3 if wide else 2,1,accent)
                if large:
                    self.rect(px+(-1 if wide else 0),py,1,1,WHITE if color=='classic' else '#49344D')
                    self.rect(px+(1 if wide else 2),py+length-1,1,1,F if color=='classic' else '#49344D')

    def avatar(self,i):
        lift=round(sin(pi*self.t))
        size=27 if i not in (1,2,3,5,8,9,10,12) else 28
        self.bot(16,16+lift,size,i,ADVENT[i],None,0,True)
        for side in (-1,1):
            x=16+side*8+round(self.phase)
            y=18+lift-(1 if i in (5,8) else 0)
            if self.img.getpixel((x,y))[3] and self.img.getpixel((x+side,y))[:3] not in (_rgba(INK)[:3],(0,0,0)):
                self.rect(x-int(side==-1),y,2,1,'#FFB997' if i in (2,3,5,9,11,12) else '#F5909D')
        self.light(4,5,Y)
        self.light(27,26,A,.13)
        self.light(28,4,Y,2)
        self.light(5,26,LIGHT,2.17)

    def check(self,x,y,scale=1):
        pts=[(x,y),(x+2*scale,y+2*scale),(x+6*scale,y-2*scale)]
        for u,v in [(1,0),(-1,0),(0,1),(0,-1)]:
            self.line(INK,*[(a+u,b+v) for a,b in pts],w=2)
        self.line(LIGHT,*pts,w=2)
        self.line(LIGHT,*pts)
        self.rect(x,y,1,1,LIGHT)

    def panel(self,x,y,w,h,color=P):
        self.rect(x,y,w,h,color,INK,2)
        self.rect(x+1,y+1,w-2,h-3,L,None,1)
        self.rect(x+2,y+2,w-4,h-5,INK)
        self.rect(x+2,y+1,3,1,LIGHT)
        self.rect(x+w-3,y+2,1,h-5,D)

    def team(self,i):
        a=self.beat
        b=round(cos(pi*self.t))
        rx=round(self.phase*3)
        ry=round(cos(pi*self.t/2)*2)
        if i==14:   # Greeting through the gap between two faces.
            self.bot(11,13+a,19,0,'classic',1)
            self.bot(22,20-a,18,6,'pearl',-1,.36)
            for x in (20,24):
                self.line(Y,(x,7+b),(x+(x-19)//2,4+b))
            self.light(7,25,A)
        elif i==15:
            self.bot(16,10+a,16,6,'pearl',0,.2,True)
            self.bot(9,21-a,16,0,'blue',1,.51)
            self.bot(22,21+b,16,2,'rose',-1)
            self.light(5,8,Y)
        elif i==16:
            for j,(f,color) in enumerate([(0,'classic'),(4,'fern'),(6,'pearl'),(12,'amber')]):
                angle=j*pi/2+pi*.25+sin(pi*self.t/2)*.125
                self.bot(16+round(9.7*cos(angle)),16+round(9.7*sin(angle)),14,
                         f,color,0,.4*j)
            self.light(16,16,LIGHT)
        elif i==17:
            self.bot(15,9+a,15,2,'ocean',0,.55,True)
            self.bot(8,17+b,14,6,'pearl',1)
            self.bot(24,17-b,14,0,'classic',-1,.19)
            self.poly(O,(7,20),(24,20),(29,26),(26,29),(6,29),(3,26),edge=INK)
            self.poly(Y,(8,20),(23,20),(28,26),(4,26),edge=INK)
            self.rect(11,21,10,5,LIGHT)
            self.line(B,(12,24),(15,22),(17,24),(19,22))
            self.rect(16+rx,22+b,2,2,M)
        elif i==18:
            self.bot(9,13+a,16,0,'classic',1,0,True)
            self.bot(23,13-a,16,4,'ocean',-1,.4,True)
            x=16+round(6*self.phase)
            y=21+round(2*abs(self.phase))
            self.rect(x-7,y-4,14,10,O,INK,1)
            self.rect(x-6,y-3,12,7,Y)
            self.poly(LIGHT,(x-6,y-3),(x+5,y-3),(x,y+1),edge=W)
            self.rect(x-1,y,3,3,M,R,1)
            self.light(16,8,Y)
        elif i==19:
            for j,(col,f) in enumerate([('blue',0),('pearl',6),('rose',0)]):
                self.bot(7+9*j,22-6*j+round(sin(pi*self.t-j)),12,f,col,0,.53*j)
            self.line(INK,(4,14),(5,8),(12,5),w=3)
            self.line(A,(4,14),(5,8),(12,5))
            self.poly(A,(9,3),(15,4),(12,9),edge=INK)
            self.line(INK,(17,28),(25,25),(28,17),w=3)
            self.line(Y,(17,28),(25,25),(28,17))
            self.poly(Y,(24,19),(29,15),(30,21),edge=INK)
            self.light(6,8,A)
            self.light(25,25,Y,2)
        elif i==20:
            self.bot(9,20+a,16,0,'classic',1)
            self.bot(23,21-a,16,6,'pearl',-1,.47)
            for j,(x,y,c) in enumerate(((3,3, A),(17,5,Y))):
                y+=int(((self.t+.2)%4<2)==bool(j))
                self.rect(x,y,12,8,c,INK,2)
                u=x+4+3*j
                self.poly(c,(u-2,y+6),(u,y+9),(u+2,y+6))
                for k in range(3):
                    if int((self.t+.2)%4*7.5)%3==k and ((self.t+.2)%4<2)!=bool(j):
                        self.rect(x+3+k*2,y+2,1,2,INK)
                    else:self.rect(x+3+k*2,y+4,1,1,INK)
        elif i==21:
            self.bot(9,13+a,15,0,'blue',1)
            self.bot(23,13-a,15,4,'pearl',-1,.22)
            self.rect(9,15+b,14,14,J,INK,6)
            self.rect(10,16+b,12,11,E,None,5)
            self.check(13,21+b)
            self.light(7,24,Y)
            self.light(25,23,LIGHT,.12)
        elif i==22:
            self.line(INK,(7,20),(7,15),(25,15),(25,20),w=3)
            self.line(A,(7,20),(7,15),(25,15),(25,20))
            self.bot(16,9+a,15,0,'classic',0,0,True)
            self.bot(8,23-a,14,2,'rose',0,.45)
            self.bot(24,23-a,14,12,'amber',0,.95)
            self.rect(15+round(self.phase*8),14,3,3,Y)
            self.light(4,9,Y)
        elif i==23:
            self.bot(10,12+a,17,0,'classic',1,0,True)
            self.bot(23,12-a,16,6,'pearl',-1,.49,True)
            self.panel(6,16,20,13)
            self.line(A,(12,20),(10,22),(12,24))
            self.line(M,(19,20),(21,22),(19,24))
            self.line(Y,(17,19),(14,25))
            self.rect(3,27,26,3,D,INK,1)
            self.rect(5,28,22,1,L)
            self.rect(14,28,4,1,LIGHT if a else V)
        else:
            raise ValueError(i)


    def pencil(self,x,y):
        self.poly(INK,(x-1,y+1),(x,y-4),(x+7,y-11),(x+9,y-11),(x+11,y-9),
                  (x+11,y-7),(x+4,y),(x-1,y+1))
        self.poly(G,(x+1,y-3),(x+6,y-8),(x+8,y-6),(x+3,y-1))
        self.line(Y,(x+1,y-3),(x+6,y-8))
        self.poly(LIGHT,(x,y-1),(x+1,y-3),(x+3,y-1))
        self.line(M,(x+8,y-10),(x+10,y-8),w=2)
        self.line(WHITE,(x+7,y-9),(x+9,y-7))

    def coin(self,x,y):
        self.rect(x,y,10,5,O,INK,1)
        self.rect(x+1,y+1,8,2,Y)
        self.rect(x+2,y+1,3,1,LIGHT)
        self.rect(x+6,y+3,1,1,Z)

    def disk(self,x,y):
        self.rect(x,y,15,7,T,INK,2)
        self.rect(x+1,y+1,13,3,C)
        self.rect(x+2,y+1,10,1,F)
        self.rect(x+2,y+4,2,1,LIGHT)

    def work(self,i):
        # The eyes follow the tool. Props use their own timing instead of
        # translating the entire scene, keeping screens and desks still.
        t=self.t
        beat=self.beat
        swing=round(self.phase*3)
        cycle=round(2*cos(t*pi))
        q=(t+.22)%4
        step=int(q*4)
        z=int(q*2)
        frame=(i-24)%6
        form,colour=[(0,'classic'),(6,'pearl'),(0,'classic'),(4,'ocean'),(0,'classic'),(2,'rose')][frame]
        cx=13
        if i in (25,27,33,40,44):cx=16
        self.bot(cx,12+beat,20,form,colour,1 if i not in (25,33,44) else 0,0,True)
        if i==24:
            self.rect(4,15,21,15,P,INK,2)
            self.rect(5,16,19,12,L,None,1)
            self.rect(6,17,17,10,INK)
            self.line(K,(8,19),(10,21),(8,23))
            self.rect(12,22,min(6,2+step%7),1,A)
            self.pencil(16+cycle,26-abs(beat))
        elif i==25:
            self.poly(S,(2,16),(13,17),(16,19),(20,17),(29,16),(29,28),
                      (19,29),(16,30),(12,29),(2,28),edge=INK)
            self.poly(Z,(4,15),(11,15),(16,17),(16,28),(11,26),(4,26),edge=INK)
            self.poly(LIGHT,(16,17),(21,15),(27,15),(27,26),(20,26),(16,28),edge=INK)
            for y in (18,21,24):
                self.line(O if y!=21 else W,(6,y),(11,y),(13,y+1))
                self.line(T if y!=21 else B,(19,y+1),(21,y),(25,y))
            if 1.22<t<1.88 or 3.22<t<3.88:
                top=round(16+9*cos((t-.22)*pi*1.5))
                self.poly(LIGHT,(16,17),(top,13),(top,24),(16,28),edge=INK)
            self.rect(22,15,3,6,M)
        elif i==26:
            self.rect(5,15,18,15,T,INK,1)
            self.rect(7,16,15,12,LIGHT)
            for y in range(17,27,3):self.rect(4,y,5,2,P,INK)
            self.rect(10,18,9,1,T)
            self.rect(10,21,8,1,T)
            self.rect(10,24,5+swing,1,M)
            self.pencil(15+swing,24+beat)
        elif i==27:
            self.rect(3,15,26,15,P,INK,2)
            self.rect(4,16,24,12,D)
            for j,col in enumerate([M,Y,K]):
                x=5+8*j
                self.rect(x,17,6,2,col)
                self.rect(x,20,6,3,LIGHT)
            x=5+8*((z//2)%3)
            self.rect(x,24,6,3,Y)
            self.rect(x+1,25,3,1,O)
            self.light(27,11,Y)
        elif i==28:
            self.line(INK,(6,16),(6,29),(29,29),w=3)
            self.line(H,(6,16),(6,29),(29,29))
            for j,(shade,colour) in enumerate([(S,M),(O,Y),(T,A)]):
                x=8+7*j
                height=5+j*4+round(1.5*sin(t*pi-j*.85))
                self.rect(x,29-height,6,height,shade,INK)
                self.rect(x+1,30-height,3,height-2,colour)
                self.rect(x+1,30-height,3,1,LIGHT)
            self.light(26,10+beat,Y)
        elif i==29:
            self.rect(5,15,10,8,G,INK,1)
            self.rect(5,17,21,12,O,INK)
            x=12+swing
            y=13+cycle
            self.rect(x,y,11,10,LIGHT,INK,1)
            self.rect(x+2,y+2,6,1,T)
            self.rect(x+2,y+4,5,1,T)
            self.poly(Y,(4,20),(15,20),(17,18),(28,18),(26,29),(6,29),edge=INK)
            self.line(Z,(7,21),(15,21),(18,19),(26,19))
            self.rect(18,24,6,2,O)
        elif i==30:
            for j,(x,y,col) in enumerate([(2,14+beat,A),(15,15-beat,Y)]):
                self.rect(x,y,15,12,col,INK,2)
                self.poly(col,(x+3,y+10),(x+3,y+14),(x+7,y+10))
                if j==0:
                    self.line(INK,(x+4,y+8),(x+6,y+3),(x+8,y+3),(x+10,y+8))
                    self.rect(x+5,y+6,4,1,INK)
                else:
                    self.rect(x+3,y+4,9,1,INK)
                    self.rect(x+7,y+2,1,2,INK)
                    self.line(INK,(x+5,y+5),(x+9,y+9))
                    self.line(INK,(x+9,y+5),(x+5,y+9))
        elif i==31:
            self.rect(3,16,26,13,P,INK,3)
            self.rect(4,17,24,10,INK,None,3)
            for j in range(10):
                amp=round(3*abs(sin(pi*round(t*10)/10+j*.96))*abs(sin(.4+j*.27)))
                self.rect(6+j*2,21-amp,1,1+2*amp,M if j in (3,4,5) else A)
            self.rect(8,25,3+step,1,LIGHT)
        elif i==32:
            self.d.ellipse((6,16,26,29),G,INK)
            self.d.ellipse((7,16,25,27),Z)
            self.d.ellipse((10,20,13,23),INK)
            for x,y,c in [(11,17,M),(16,18,T),(20,21,K),(15,24,O)]:
                self.rect(x,y,3,3,c,None,1)
            x=16+swing
            self.line(INK,(x,23),(x+10,11),w=4)
            self.line(S,(x,23),(x+10,11),w=2)
            self.line(LIGHT,(x+3,18),(x+5,20))
            self.poly(T,(x-2,25),(x-1,21),(x+2,20),(x+2,23),edge=INK)
        elif i==33:
            self.panel(3,15,26,15)
            self.line(K,(7,19),(10,22),(7,25))
            self.rect(12,22,3+step%6,2,A)
            if step%4!=2:self.rect(16+step%6,24,3,1,Y)
        elif i==34:
            # Two plug ends meet and signal a successful connection.
            gap=max(0,round(3*self.phase))
            self.line(INK,(3,25),(10,25),w=4)
            self.line(C,(3,25),(10,25),w=2)
            self.line(INK,(23,25),(29,25),w=4)
            self.line(M,(23,25),(29,25),w=2)
            for y in (22,26):
                self.rect(13-gap,y,7,2,Y)
            for x,col in [(8-gap,C),(17+gap,M)]:
                self.rect(x,20,7,10,col,INK,2)
                self.rect(x+1,21,4,1,LIGHT)
            if not gap:
                self.light(16,17,Y)
                self.light(16,17,Y,1.2)
        elif i==35:
            self.panel(5,14,22,16)
            self.rect(8,18,4,1,M)
            self.rect(14,18,8,1,M)
            self.rect(8,23,4,1,K)
            self.rect(9,22,1,3,K)
            self.rect(14,23,6,1,K)
            self.check(21,23+cycle)
        elif i==36:
            self.panel(4,14,24,17)
            for j,col in enumerate([M,A,Y]):
                y=18+j*4
                x=[11+swing,20+cycle,15-swing][j]
                self.rect(8,y,16,1,H)
                self.rect(x-2,y-1,5,3,col,None,1)
                self.rect(x-1,y-1,2,1,LIGHT)
        elif i==37:
            self.d.pieslice((6,13,29,35),180,360,INK,INK)
            for j,col in enumerate((K,A,Y,M)):
                self.d.pieslice((7,14,28,34),180+j*45,224+j*45,col,INK)
            self.d.pieslice((11,18,24,30),180,360,D)
            r=round((self.phase+1)*5)
            angle=(r-5)*.25+.42
            self.line(WHITE,(17,24),(17+round(9*sin(angle)),24-round(9*cos(angle))),w=2)
            self.rect(5,24,25,4,P,INK,1)
            self.rect(15,22,5,5,LIGHT,INK,2)
        elif i==38:
            self.rect(18,10,6,5,Y,INK,1)
            self.d.ellipse((12,12,29,29),T,INK)
            self.d.ellipse((14,14,27,27),LIGHT,B)
            for x,y in [(20,15),(20,25),(15,20),(25,20)]:
                self.rect(x,y,1,1,D)
            a=TAU*(int(q*6)%12)/12+.65
            self.line(S,(20,20),(20+round(5*sin(a)),20-round(5*cos(a))),w=2)
            self.rect(19,19,3,3,M,INK,1)
            self.rect(7,22,4,1,A)
            self.rect(4,25,7,1,LIGHT)
        elif i==39:
            for x,n in ((7,2),(18,3)):
                for j in range(n): self.coin(x,25-3*j)
            self.coin(18,13+cycle)
            self.light(26,9,Y)
        elif i==40:
            self.panel(4,15,24,15)
            for x,k in [(8,1),(23,-1)]:
                self.line(A,(x+2*k,19),(x,19),(x,25),(x+2*k,25))
            for y,width in [(20,9),(22,7),(24,6)]:
                self.rect(11,y,width,1,H)
            self.rect(13+swing,22,4,1,Y)
        elif i==41:
            for x in range(14,27,4):
                self.rect(x,13,2,17,Y)
            for y in range(16,27,4):self.rect(11,y,18,2,Y)
            self.rect(12,14,16,15,P,INK,2)
            self.rect(14,16,12,11,INK)
            for k in range(3):
                for j in range(3):
                    self.rect(16+j*3,18+k*3,2,2,A if (j+k+z)%3 else L)
        elif i==42:
            for y in [23,19,15]:self.disk(6,y)
            x=18+beat
            self.poly(Y,(x+5,13),(x+10,13),(x+6,19),(x+11,19),(x,29),(x+3,22),
                      (x-2,22),edge=INK)
            self.line(LIGHT,(x+6,14),(x+1,20))
            self.light(26,10,Y)
        elif i==43:
            for j,col in enumerate([M,A]):
                x=3+13*j
                y=15+2*int(((t+.3)%4<2)==j)
                self.rect(x,y,13,13,col,INK,2)
                for r,mask in enumerate((['010','101','111','101','101'],['110','101','110','101','110'])[j]):
                    for k,mark in enumerate(mask):
                        if mark=='1':self.rect(x+4+k*2,y+2+2*r,2,2,INK)
                self.rect(x+2,y+1,4,1,LIGHT)
        elif i==44:
            self.rect(4,16,24,14,D,INK,2)
            for j,col in enumerate((M,Y,K)):
                x=10+(int((t+.15)*6)+j*3)%12
                y=19+j*4
                self.rect(7,y,18,1,V)
                self.rect(x-2,y-1,6,3,col)
                self.rect(x+3,y,2,1,LIGHT)
        elif i==45:
            self.d.ellipse((10,13,28,30),INK,INK)
            self.rect(18,20,3,3,H,None,1)
            for j,color in enumerate((C,Y)):
                a=round(q*4)*22.5+180*j
                self.d.arc((11,14,27,29),a,a+132,fill=color,width=3)
                r=radians(a+135)
                x=round(19+6*cos(r))
                y=round(21+6*sin(r))
                self.poly(color,(x+round(3*cos(r)),y+round(3*sin(r))),
                          (x-round(3*cos(r)),y-round(3*sin(r))),
                          (x-round(4*sin(r)),y+round(4*cos(r))))
        elif i==46:
            for j,col in enumerate((INK,M,LIGHT,S,LIGHT,M)):
                self.d.ellipse((9+2*j,10+2*j,29-2*j,30-2*j),col)
            x=max(0,round(2*sin(pi*t)))
            self.line(INK,(19+x,20-x),(27+x,12-x),w=3)
            self.line(Y,(19+x,20-x),(27+x,12-x))
            self.rect(26+x,11-x,2,3,A)
            self.rect(25+x,12-x,3,2,A)
        elif i==47:
            self.poly(T,(6,16),(28,16),(20,24),(20,27),(15,28),(15,24),edge=INK)
            self.poly(A,(9,17),(25,17),(20,21),(15,21))
            self.rect(5,14,25,4,B,INK,1)
            self.rect(6,15,23,1,F)
            self.rect(16,27+(z%2),3,2,Y)
            for j in range(3):
                self.rect(20+3*j,10+((j+z)%4),2,2,Y if j!=1 else M)


def folded_cube(t):
    """Grok Build. Dark cube, single light paper fold and a moving rim light."""
    sc=Scene(t)
    sc.poly(INK,(15,1),(17,1),(29,8),(29,23),(17,30),(14,30),(2,23),(2,8))
    sc.poly(V,(15,2),(16,2),(28,9),(3,9))
    sc.poly(P,(15,4),(16,4),(26,9),(6,9))
    sc.poly('#332D49',(3,9),(16,16),(16,29),(3,22))
    sc.poly('#221D34',(16,16),(28,9),(28,22),(16,29))
    sc.line(L,(3,9),(3,22),(15,29))
    sc.line(C,(17,29),(28,22),(28,9))
    sc.line(H,(4,8),(15,2),(16,2),(27,8))
    sc.line(LIGHT,(5,8),(13,4))
    sc.poly('#BEC3EA',(4,9),(27,9),(16,28),(16,16))
    sc.poly(WHITE,(4,9),(26,9),(17,24),(17,15))
    sc.line(F,(16,16),(16,27))
    sc.line(V,(4,10),(15,16))
    scan=round(42*((t+.3)%4)/4)-6
    for y in range(2,30):
        for x in range(3,29):
            if 0<=x+y//2-scan<=2:
                color=sc.img.getpixel((x,y))
                for src,dest in [(P,V),('#332D49',P),('#221D34','#393150'),(L,LIGHT),(C,F)]:
                    if color==_rgba(src):
                        sc.rect(x,y,1,1,dest)
    return sc.img
def draw(name,seconds):
    if name=="GrokBuild":return folded_cube(seconds%4)
    sc=Scene(seconds%4)
    i=next(j for j,(stem,_) in enumerate(ITEMS) if stem==name)
    if i<14:sc.avatar(i)
    elif i<24:sc.team(i)
    else:sc.work(i)
    return sc.img
