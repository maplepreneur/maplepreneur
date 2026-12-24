"""The Superwhisper ribbon and five small dictation actions on a 32-cell grid.

No downloaded imagery. The contact sheet, SVG and static library use pose zero.
The motion renderer calls draw(name, time_in_seconds) at either 25 or 30 fps.
"""
from math import pi, sin, tau

from PIL import Image, ImageDraw

ITEMS = [
    ("Superwhisper", "Superwhisper"),
    ("SuperwhisperRecord", "Superwhisper · Record"),
    ("SuperwhisperWave", "Superwhisper · Waveform"),
    ("SuperwhisperTranscript", "Superwhisper · Transcript"),
    ("SuperwhisperShortcut", "Superwhisper · Push to talk"),
    ("SuperwhisperLocal", "Superwhisper · On device"),
]

INK, DARK, DEEP, SHADE = "#1B1524", "#29243D", "#423459", "#655297"
PLUM, LILAC, PEARL, ICE = "#8874C7", "#AB9DF2", "#D6C9FF", "#EDF3FF"
LIGHT, WHITE = "#FFF7D9", "#FCFCFA"
GLASS, AQUA, TEAL, BLUE, SEA = "#CBFFF9", "#78DCE8", "#3299B7", "#266381", "#173D58"
PINK, ROSE, PEACH, GOLD = "#FF6188", "#B9376C", "#FFBCA0", "#FFD866"


class Art:
    def __init__(self, t):
        self.im = Image.new("RGBA", (32, 32))
        self.d = ImageDraw.Draw(self.im)
        self.t = t % 4

    def box(self, x, y, w, h, col, edge=None, radius=0):
        r = (x, y, x + w - 1, y + h - 1)
        if radius:
            self.d.rounded_rectangle(r, radius, fill=col, outline=edge)
        else:
            self.d.rectangle(r, fill=col, outline=edge)

    def line(self, col, *points):
        self.d.line(points, fill=col)

    def poly(self, col, *points):
        self.d.polygon(points, fill=col)

    def glint(self, x, y, i, colour=LIGHT):
        if i:
            self.box(x-i, y, 2*i+1, 1, colour)
            self.box(x, y-i, 1, 2*i+1, colour)
            self.box(x, y, 1, 1, WHITE)

    def stamp(self, x, y):
        # The folded corners still read on a twelve-cell keycap or screen.
        rows = [
            ".....pp.....",
            "....pwws....",
            "...pw..ps...",
            "...w...ps...",
            "..pw....ps..",
            ".pw.....pss.",
            ".w.......ps.",
            "ww........pp",
            "wgggppppppps",
            ".ppppssssss.",
        ]
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch != ".":
                    self.d.point((x+i, y+j), {"p":PEARL, "g":AQUA, "s":LILAC, "w":WHITE}[ch])

    def ribbon(self):
        # Each stroke rolls over the last. Give the opening its own dark keyline.
        self.poly(INK,(2,22),(11,6),(14,3),(17,3),(20,6),(29,22),
                  (29,25),(26,28),(5,28),(2,25))
        self.poly(SHADE,(3,22),(12,6),(14,4),(17,4),(19,6),(28,22),
                  (28,25),(26,27),(5,27),(3,25))
        self.poly(PLUM,(3,22),(12,6),(14,4),(17,4),(19,6),(28,22),
                  (28,24),(26,25),(20,24),(9,22),(5,24))
        self.poly(LILAC,(14,4),(17,4),(19,6),(28,22),(28,24),(25,24),
                  (24,21),(19,13),(15,9),(11,10))
        self.poly(PEARL,(14,4),(17,4),(19,7),(26,19),(26,22),(24,19),(18,10),(12,9))
        self.poly(ICE,(14,4),(16,4),(18,7),(20,12),(15,7),(12,10))
        self.poly(PLUM,(15,8),(17,8),(20,11),(24,19),(23,21),(19,14))
        self.poly(LILAC,(17,8),(21,13),(25,20),(24,22))
        self.line(ICE,(18,6),(20,10),(23,14),(24,17))
        # The left face catches the light, turns under at the lower corner.
        self.poly(AQUA,(3,22),(12,6),(14,4),(15,4),(13,10),(10,16),(4,24),(3,24))
        self.poly(GLASS,(6,17),(12,6),(14,4),(15,4),(12,11))
        self.poly(WHITE,(14,4),(16,4),(15,7),(11,12),(7,17))
        self.line(LIGHT,(12,7),(14,5),(15,5))
        self.poly(AQUA,(8,16),(12,11),(15,5),(16,8),(14,11))
        self.poly(TEAL,(4,23),(9,15),(14,10),(8,21))
        self.poly(BLUE,(4,24),(7,19),(10,16),(9,21),(6,23))
        self.poly(DEEP,(5,25),(8,21),(14,22),(22,24),(26,25),(24,26),(14,25))
        self.poly(PLUM,(6,25),(9,23),(12,22),(20,26),(16,26))
        self.poly(LILAC,(6,24),(8,22),(16,22),(22,24),(27,25),(25,26),(15,25))
        self.poly(PEARL,(7,23),(9,22),(16,22),(21,24),(26,25),(22,25),(13,24))
        self.line(ICE,(9,22),(15,23),(19,23),(21,24))
        self.line(WHITE,(8,23),(10,22),(13,22))
        self.line(PLUM,(27,24),(25,26),(21,26))
        # Clear the central counter after all three folds have been laid down.
        self.poly(INK,(8,20),(10,16),(13,11),(15,9),(16,9),(19,12),(23,19),
                  (23,21),(19,22),(13,22),(8,21))
        self.poly((0,0,0,0),(9,20),(11,16),(14,11),(16,10),(18,12),(22,19),
                  (22,20),(19,21),(13,21))
        k = self.t
        if 0.52 < k < 2.12:
            # A narrow, stair-stepped sweep follows the three folded faces.
            front = round(-12 + (k-.52)*29)
            pix = self.im.load()
            for y in range(4,28):
                for x in range(3,29):
                    if not pix[x,y][3] or pix[x,y][:3] == (27,21,36):
                        continue
                    delta = x - y//2 - front
                    if 0 <= delta < 3:
                        pix[x,y] = (255,255,248,255) if delta==1 else (199,247,255,255)
        self.glint(12,8,round(1.45*max(0,1-abs(k-1.21)*4)))
        self.glint(25,24,round(2*max(0,1-abs(k-1.43)*4)))
        self.im = self.im.crop((0, round(sin(pi*k)), 32, 32+round(sin(pi*k))))

    def record(self):
        # A live coral level lamp in a studio suspension cradle.
        beat = sin(self.t*tau)**2
        self.box(13,21,6,7,PLUM,INK)
        self.box(14,23,2,4,PEARL)
        self.box(7,26,18,4,SHADE,INK,2)
        self.box(9,27,13,1,LILAC)
        self.box(10,27,5,1,LIGHT)
        self.box(5,12,22,13,PLUM,INK,6)
        self.box(7,13,18,10,PEARL,None,5)
        self.box(8,10,16,12,INK,None,4)
        self.box(8,11,16,10,(0,0,0,0),None,4)
        self.box(9,2,14,19,BLUE,INK,6)
        self.box(10,3,11,16,TEAL,None,5)
        self.box(10,3,9,14,AQUA,None,4)
        self.box(11,5,2,10,GLASS)
        self.box(13,4,5,1,LIGHT)
        for y in (7,10,13):
            self.box(10,y,4,1,SEA)
            self.box(17,y,5,1,SEA)
            self.box(10,y+1,4,1,TEAL)
            self.box(17,y+1,5,1,BLUE)
        self.box(14,15,4,4,ROSE,INK,1)
        self.box(15,16,2,2,PEACH if beat>.62 else PINK)
        for x in (4,24):
            self.box(x,12,4,5,SHADE,INK,1)
            self.box(x+1,13,2,2,LILAC)
        for x in (2,5,26,29):
            h = round((1.6+1.4*sin(tau*self.t*2+0.8*x))*(.75 if x in (2,29) else 1))
            self.box(x,7-h,1,2*h+1,PINK if h>1 else ROSE)

    def wave(self):
        # The meter lives on a horizontal glass recorder with a speech tail.
        self.poly(INK,(6,22),(16,22),(7,29),(6,29))
        self.poly(SHADE,(7,22),(14,22),(7,28))
        self.box(1,5,30,20,SHADE,INK,5)
        self.box(2,6,28,16,LILAC,None,4)
        self.box(3,7,26,15,INK,None,3)
        self.box(4,8,24,13,DARK,None,2)
        self.poly(DEEP,(4,10),(6,8),(17,8),(6,19),(4,19))
        self.box(6,6,12,1,PEARL)
        self.box(7,6,5,1,LIGHT)
        self.box(7,23,6,2,SHADE)
        self.line(PLUM,(7,26),(10,23))
        self.box(21,22,5,1,PLUM)
        self.box(22,22,2,1,PINK)
        for j in range(8):
            x = 5+3*j
            phase = tau*self.t
            a = (sin(phase*1.5-j*1.25)+sin(phase*2.5+j*.8)+2)/4
            h = round((1,3,5,4,5,4,3,1)[j]*(.24+.94*a))
            col = [TEAL,AQUA,GLASS,AQUA,PINK,PEACH,PINK,ROSE][j]
            self.box(x,14-h,2,2*h+2,col)
            self.box(x,14-h,1,h+1,LIGHT if j>=4 else WHITE)
            self.box(x,15+h,2,1,ROSE if j>=4 else TEAL)

    def transcript(self):
        self.box(4,4,18,26,SHADE,INK,2)
        self.box(6,4,16,24,PLUM,INK,2)
        self.poly(INK,(6,2),(20,2),(27,9),(27,27),(6,27))
        self.poly(PEARL,(7,3),(20,3),(26,9),(26,26),(7,26))
        self.poly(ICE,(7,3),(20,3),(24,9),(24,22),(21,25),(7,25))
        self.box(7,3,2,22,LIGHT)
        self.poly(LILAC,(19,4),(25,10),(19,10))
        self.poly(INK,(19,2),(26,9),(19,9))
        self.poly(AQUA,(20,4),(24,8),(20,8))
        self.box(20,5,1,3,GLASS)
        # Each line enters with its own pause. The insertion caret resets on the loop.
        k = (self.t+2.65)%4
        count = round(min(1,k/2.75,(4-k)/.62)*40)
        for y,w in ((13,14),(16,10),(19,13),(22,9)):
            n = min(w, max(count,0))
            if n:
                self.box(10,y,n,1,BLUE if y==13 else DEEP)
            if 0<=count<w:
                self.box(10+n,y-1,1,3,PINK)
            count -= w
        for j in range(5):
            h = round((1,2,3,2,1)[j]*(.78+.33*sin(tau*1.5*k+j)))
            self.box(9+j*2,8-h,1,2*h+1,TEAL if j!=2 else BLUE)
        self.box(19,20,11,10,BLUE,INK,3)
        self.box(20,21,9,7,AQUA,None,2)
        self.box(21,22,3,1,GLASS)
        self.line(SEA,(22,24),(24,26),(27,23))
        self.line(SEA,(22,25),(24,27),(27,24))

    def shortcut(self):
        k = self.t % 2
        pressed = .58 <= k < 1.46
        down = round(3*max(0,min(1,(k-.44)*6,(1.58-k)*6)))
        self.box(3,17,26,12,SHADE,INK,3)
        self.box(4,19,24,8,PLUM,None,2)
        self.box(6,23,19,4,DEEP)
        self.box(8,25,16,1,SHADE)
        self.box(8,25,11,1,AQUA if pressed else LILAC)
        self.box(22,25,2,1,PINK if pressed else GOLD)
        self.box(4,19,2,7,LILAC)
        self.box(26,22,2,4,SHADE)
        self.box(3,4+down,26,18,PLUM,INK,4)
        self.box(4,5+down,24,16,PEARL,None,3)
        self.box(5,6+down,22,14,INK,None,3)
        self.box(6,7+down,20,12,SEA if pressed else DARK,None,2)
        self.box(7,5+down,10,1,LIGHT)
        self.stamp(10,8+down)
        if pressed:
            for x in (6,24):
                self.box(x,4,2,2,PINK)
                self.box(x+1,5,1,2,ROSE)
            self.box(15,2,2,4,PEACH)
            self.box(16,3,1,3,PINK)

    def local(self):
        self.box(3,4,25,21,SHADE,INK,3)
        self.box(4,5,23,18,LILAC,None,2)
        self.box(5,6,21,16,DARK,INK,2)
        self.poly(DEEP,(6,8),(7,7),(20,7),(6,20))
        self.box(6,5,7,1,PEARL)
        self.box(6,5,3,1,LIGHT)
        self.box(15,5,2,1,SHADE)
        self.stamp(9,9)
        self.box(1,23,29,5,PLUM,INK,2)
        self.box(2,24,26,2,PEARL)
        self.box(2,24,7,1,LIGHT)
        self.box(11,24,7,2,SHADE)
        # Keep the lock closed throughout. A confirmation ticks through the metal.
        self.box(20,14,9,12,GLASS,INK,4)
        self.box(22,16,5,9,DARK,INK,2)
        self.box(18,19,13,11,ROSE,INK,2)
        self.box(19,20,11,8,GOLD,None,1)
        self.box(20,20,6,1,LIGHT)
        self.box(19,26,11,2,PEACH)
        if 1.03<self.t<2.99:
            n = round(min(1,(self.t-1.03)*3.2,(2.99-self.t)*4)*6)
            for j in range(n+1):
                self.box(21+j,25-abs(j-2),2,2,SEA)
        else:
            self.box(23,22,3,3,DEEP,None,1)
            self.box(24,24,1,3,DEEP)
        self.glint(21,17,round(2*max(0,1-abs(self.t-2.12)*3)))


def draw(name, t):
    art = Art(t)
    methods = (art.ribbon, art.record, art.wave, art.transcript, art.shortcut, art.local)
    methods[[key for key, _ in ITEMS].index(name)]()
    return art.im
