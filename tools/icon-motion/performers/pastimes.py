"""Coffee breaks and rink action, using layers from the original drawings."""
from math import sin, cos, pi, tau
from pathlib import Path

from PIL import Image, ImageDraw

ROWS = ['KimiCoffee', 'GrokBotMorning', 'KimiTims', 'GrokBotTims',
        'KimiHockey', 'GrokBotHockey', 'KimiSkates', 'GrokBotGoalie']
with Image.open(Path(__file__).with_name('pastimes.png')) as atlas:
    TILES = [[atlas.crop((32*x, 32*y, 32*x+32, 32*y+32)) for x in range(6)] for y in range(8)]


def ease(t, start, end):
    u = max(0, min(1, (t-start)/(end-start)))
    return (1-cos(pi*u))/2


def beat(t, peak, width):
    return ease(abs(t-peak), width, 0)


def draw(name, t):
    row = ROWS.index(name)
    t %= 4
    result = Image.new('RGBA', (32, 32))
    pen = ImageDraw.Draw(result)
    def place(layer, x=0, y=0):
        result.alpha_composite(TILES[row][layer], (round(x), round(y)))

    def gleam(x,y,size):
        x,y=round(x),round(y)
        for dx,dy in [(0,1),(1,0),(0,-1),(-1,0)][:4 if size>0.5 else 0]:
            pen.point((x+dx,y+dy),'#FFD866')
        pen.point((x,y),'#FFF7D9')

    if row < 4:
        # Inhale, lift the cup, hold for the sip and smile with eyes closed.
        phase = (t + [0,0.16,0.04,0.25][row]) % 4
        sip = ease(phase,0.56,1.28) - ease(phase,2.04,2.75)
        blink = (1.14 < phase < 2.32 or 3.52 < phase < 3.68)
        place((5 if row%2 else 4) if blink else 0, round(sip), round(beat(phase,1.48,.7)-beat(phase,2.68,.45)*(row!=1)))
        dx,dy = -round((3 if row==2 else 4)*sip), -round((4 if row in (0,1) else 2)*sip)
        place(1,dx,dy)
        if row==3:
            place(2,dx,dy)
        if row==2:
            for i,line in enumerate(['.qq.','qhhB','hBBD','.DD.']):
                for j,c in enumerate(line):
                    if c!='.':
                        pen.point((13+j+dx,20+i+dy),{'q':'#9AD5FF','h':'#429CFF','B':'#2588FF','D':'#2351BC'}[c])
        # Ripples of steam roll upward in staggered columns from the far rim.
        for j in range(2):
            if row>=2 and j:continue
            for k in range(7 if row<2 else 5):
                wave=pi*phase - k*.94 + j*1.6
                x = (23 if row<2 else 25)+dx+4*j+round(1.1*sin(wave))
                y = [13,10,7,6][row]+dy-k
                if y>=1 and (k+round(phase*6)+j*3)%9!=0:
                    pen.point((x,y),'#C7FFEF' if (k+j)%3 else '#FFF7D9')
        if 2.56 < phase < 3.45:
            gleam(6,6-round(3*(phase-2.56)),beat(phase,2.96,.43))
    elif row in (4,5):
        # Draw back, tap the puck across the blade, then follow through.
        u = t%2
        wind = beat(u,.48,.47)
        tap = beat(u,.94,.35)
        chase = ease(u,.67,1.36)-ease(u,1.36,1.98)
        place(0,tap-(row==4)*wind,wind+tap)
        if row==4:
            place(1,tap,wind-2*tap)
            place(2,tap,wind-2*tap)
            place(3,-4*wind-2*tap,4*wind+3*tap-7*chase)
            if .92<u<1.55:
                for i in range(3):
                    pen.point((23+i*2,round(24-8*chase)+i),'#C7FFEF')
        else:
            place(1,0,-wind)
            place(2,wind-2*tap,wind-tap)
            place(3,wind-2*tap,wind-tap)
            place(4,-3*wind-5*tap-15*chase,0)
            if .93<u<1.62:
                x=round(25-9*chase)
                pen.line((x,26,x+3,26),'#78DCE8')
                pen.line((x+3,28,x+5,28),'#C7FFEF')
    elif row==6:
        # Alternating pushes with the free blade off the ice.
        u=t%2
        a=beat(u,.48,.47)
        b=beat(u,1.48,.47)
        place(4 if 1.84<t<2.01 else 0,b-a,a+b)
        place(1,2*a,-3*a)
        place(2,-2*b,-3*b)
        for j in range(3):
            x=round(9-(t*6+j*2)%6)-j//2
            y=12+j*2
            pen.line((x-1,y,x+1,y),'#C7FFEF')
        if a>.3 or b>.3:
            x=round(12 if a>.3 else 23)
            pen.line((x-5,30,x,30),'#78DCE8')
    else:
        # The glove reaches up as the puck arcs in, then drops under the catch.
        u=t%2
        reach=beat(u,.79,.52)
        impact=beat(u,1.10,.24)
        crouch=beat(u,1.12,.47)
        for layer in (0,1,2):
            place(layer,-crouch,crouch)
        place(3)
        place(4,-reach,-3*reach+2*impact)
        if .12<u<1.16:
            q=ease(u,.12,1.08)
            x=round(18+8*q)
            y=round(4+12*q-4*sin(pi*q))
            pen.rounded_rectangle((x-3,y-2,x+2,y+1),1,fill='#26233D',outline='#1B1524')
            pen.line((x-1,y-1,x+1,y-1),'#AB9DF2')
        if 1.02<u<1.55:
            gleam(28,round(10-4*(u-1)),beat(u,1.25,.23))
    return result
