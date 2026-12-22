"""Pixel controls. Each transition also provides native frames for a reversible web button."""
from math import cos, sin, tau, pi
from PIL import Image, ImageDraw, ImageColor, ImageFilter

ITEMS = [('WebMenu', 'Three-line menu'), ('WebMenuClose', 'Close menu'),
         ('BurgerMenu', 'Hamburger menu'), ('BurgerMenuOpen', 'Open hamburger'),
         ('SearchLens', 'Magnifying glass'), ('SearchActive', 'Search in progress'),
         ('SearchClear', 'Clear search'), ('FilterSliders', 'Filter sliders'),
         ('NotificationBell', 'Notification bell'), ('LoadingRing', 'Loading ring'),
         ('BookmarkRibbon', 'Save bookmark'), ('ShareLink', 'Share link')]

PALETTE = dict(zip('kwfygobdphrzmalvuticexnsq', (
    '1B1524 FFF7D9 FFAF94 FFD866 FC9867 DC703C 954337 5C2E3B FF6188 8C294C D83962 '
    '302339 65517A AB9DF2 E0CBFF 8363BF 4F3877 306484 78DCE8 D1F9FF 499FC4 356750 '
    'A9DC76 45B783 FFF1AD').split()))
INK = {k: ImageColor.getcolor('#'+v,'RGBA') for k,v in PALETTE.items()}


def smooth(p):
    p = max(0, min(1, p))
    return p*p*(3-2*p)


def motion(phase):
    return smooth((phase-.55)/.48) - smooth((phase-2.35)/.48)


def draw(name, seconds, progress=None):
    t = seconds % 4
    a = motion(t) if progress is None else progress
    pic = Image.new('RGBA', (32,32))
    pen = ImageDraw.Draw(pic)
    def r(key,x,y,x2,y2):
        pen.rectangle((x,y,x2,y2), INK[key])
    def e(key,x,y,x2,y2):
        pen.ellipse((x,y,x2,y2), INK[key])
    def line(key,x,y,x2,y2,width=1):
        pen.line((x,y,x2,y2), INK[key], width)
    def poly(key,*args):
        pen.polygon(args, INK[key])
    def stamp(x,y,*rows):
        for j,row in enumerate(rows):
            for i,k in enumerate(row):
                if k!='.':
                    pic.putpixel((x+i,y+j),INK[k])
    def glint(x,y):
        stamp(x,y-1,'.y.','ywy','.y.')
    if name.startswith('WebMenu'):
        if name=='WebMenuClose':a=1-a
        # Three rails. The centre retracts as the outer pair turn into an X.
        if a<.95:
            end=round(11*(1-a))
            r('o',15-end,14,16+end,17)
            r('g',14-end,14,17+end,16)
            r('y',15-end,14,16+end,14)
            r('w',15-end,14,16-end,14)
        for sign,col in ((1,'c'),(-1,'p')):
            y=15.5+sign*8*(1-a)
            slope=-sign*sin(pi*a/4)
            reach=cos(pi*a/4)
            for offset,colour,thickness in ((1,'t' if sign==1 else 'h',5),
                                            (0,'e' if sign==1 else 'r',5),
                                            (-1,col,3),(-2,'i' if sign==1 else 'f',1)):
                line(colour,round(15.5-11*reach),round(y+offset-11*slope),
                     round(15.5+11*reach),round(y+offset+11*slope),thickness)
            x0=round(15.5-10*reach);y0=round(y-1-10*slope)
            line('w',x0,y0,x0+3,y0+round(3*slope))
    elif name.startswith('BurgerMenu'):
        if name=='BurgerMenuOpen':a=1-a
        # Toasted bun, pickle crinkles, then cheese and a charred patty.
        top=8-round(6*a)
        bottom=20+round(3*a)
        stamp(5,bottom,
              'bbbbbbbbbbbbbbbbbbbbbb',
              'bbbbggggggggggggggbbbb',
              '.gwffyyyyyyyyyyyyyggo.',
              '.gggggggggggggggggoo..',
              '..ooooooooooooooobb...',
              '....bbbbbbbbbbbbb.....')
        stamp(4,17+round(4*a),
              '.dddbbbbbbbbbbbbbbbbddd.',
              'dbgoogbbobbobbbbbbbobbbd',
              'dobbobbbbbbbbbbbbbbbdbbd',
              '.bddddddddddddddddddddb.')
        stamp(4,16+round(2*a),
              '.wyyyyyyyyyyyyyyyyyyyg..',
              '..ggggggggggyyggyyyyg...',
              '...............gyyyg....',
              '................gyg.....')
        stamp(4,14-round(a),
              '..hrrrrrrrrrrrrrrrrrrh..',
              '.pfppprrrppprrrrrrprrrh.',
              '..rrrhhhhhhrrrhhhhhhrr..')
        stamp(3,12-round(2*a),
              '....sssssssssssssssss.....',
              '.wnnwnnnnnnnnnnnnnnnsnnss.',
              'nnnsnsnnnsnnnnnnsnnnnnsssx',
              '.sxx..ssxs...sssxx..sxsxx.')
        stamp(4,top,
              '.......yyyyyyyyyy.......',
              '.....yywqqyyyyyyygg.....',
              '...yywwyyyygggyyggggg...',
              '..yyqggyqggygggggqgogo..',
              '.gyyggyggggggqgggggggoo.',
              '.gggggggggggggggggggooo.',
              '..oooooooooooooooooobb..')
    elif name.startswith('Search'):
        dx,dy=0,0
        if name=='SearchActive':
            dx=round(1.45*sin(t*tau/2));dy=round(-1.4*cos(t*tau/2))
        if name=='SearchLens':dx=round(-1.4*a);dy=round(-1.3*sin(t*tau/2))
        def circle(k,radius,cx=13,cy=13):
            e(k,cx-radius+dx,cy-radius+dy,cx+radius+dx,cy+radius+dy)
        x,y=dx+18,dy+18
        for color,x1,y1,x2,y2,thick in [('t',0,0,8,8,6),('v',1,0,8,7,5),('l',2,0,8,6,2),('y',1,0,3,2,4)]:
            line(color,x+x1,y+y1,x+x2,y+y2,thick)
        circle('t',9,13,14);circle('v',9);circle('l',8,12,12);circle('z',7)
        circle('u',6);circle('e',5,13,12);circle('c',4,12,11)
        if name=='SearchClear':
            circle('h',6)
            for sx in (-1,1):
                line('p',13+dx-3,14+sx*3,16+dx,14-sx*3,3)
            for sx in (-1,1):
                line('w',13+dx-3,13+sx*3,16+dx,13-sx*3,2)
            if a>.5:glint(23,6)
            if .12<a<.85:glint(22,17)
        else:
            stamp(9+dx,8+dy,'..wwc','.wwcc','wwcc.','wc...')
            r('i',14+dx,15+dy,16+dx,16+dy)
            if name=='SearchActive' or a>.4:glint(23,6)
    elif name=='FilterSliders':
        for j,(first,last,fills) in enumerate([(10,20,'fprh'),(22,13,'wygb'),(12,18,'ciet')]):
            q=motion((t-j*.14)%4);x=round(first+q*(last-first));y=7+8*j
            r('t',4,y-1,27,y+2);r('m',3,y,28,y+1);r('v',4,y-1,27,y)
            r('w',4,y-1,7,y-1)
            for delta,key in enumerate(fills[::-1]):
                e(key,x-4+delta,y-4+delta,x+4-delta,y+4-delta)
            r('w',x-2,y-2,x-1,y-1)
    elif name=='NotificationBell':
        x=round(2*sin(t*tau*2.5)*max(0,1-abs(t-1.45)))
        e('b',13-x,22,19-x,28);e('g',13-x,22,18-x,26)
        r('o',14,4,17,8);r('y',14,3,16,5)
        e('o',7+x,6,24+x,22);e('y',7+x,6,22+x,21)
        poly('o',8+x,13,23+x,13,27+x,23,4+x,23)
        poly('y',8+x,13,21+x,13,23+x,21,6+x,21)
        r('b',5+x,24,26+x,24);r('g',5+x,22,26+x,23)
        line('w',10+x,15,12+x,10,2);r('q',13+x,8,16+x,9)
        r('f',13+x,21,21+x,21);r('p',13-x,25,17-x,25);r('h',14-x,28,17-x,28)
        if abs(t-1.45)<.8 or t<.4 or t>3.6:
            e('h',20,3,29,12);e('p',20,3,28,11);r('f',22,4,24,5);r('w',23,4,24,4)
    elif name=='LoadingRing':
        colours=['w','q','y','g','p','r','h','t','v','e','i','c']
        for j in range(12):
            x=round(15.5+10*sin(tau*j/12));y=round(15.5-10*cos(tau*j/12))
            r(colours[(j-int(12*t))%12],x-1,y-1,x+2,y+2)
    elif name=='BookmarkRibbon':
        y=4+round(2*a)
        poly('h',7,y,24,y,24,y+23,16,y+18,7,y+23)
        poly('r',7,y,23,y,23,y+21,16,y+16,7,y+21)
        poly('p',7,y,21,y,21,y+19,16,y+15,7,y+21)
        r('f',7,y,21,y);r('w',8,y+1,9,y+5)
        r('d',22,y+4,22,y+12);r('b',22,y+13,22,y+16);r('o',8,y+7,8,y+13)
        if a<.5:stamp(11,y+5,'....c....','...cyc...','wyyyyyyyy','.cyyyyyg.','..yyyyg..','..yygyg..','..yg..g..')
        else:stamp(11,y+6,'.......ww','......ww.','ww...ww..','.ww.ww...','..www....','...n.....')
    elif name=='ShareLink':
        for j in range(2):
            x=3+j*10+round((1-2*j)*a*2);y=13-j*10-round((1-2*j)*a*2)
            stamp(x,y,'......ttttttt..','.....tllllllvt.','....tlwwvvvvvvt','...tlwvtttttevt','..tlwvtt...tevt',
                  '.tlwvtt....tevt','tlwvtt....tevt.','tlvtt....tevt..','tlvt....tevt...','tvvt...tevt....',
                  'tvvettttivt....','.tviiiiivt.....','..ttttttt......')
        line('y',12,19,19,12,3);line('w',12,18,18,12)
        if a>.4:glint(4,5);glint(24,24)
        r('c',9,14,10,15);r('u',22,10,23,11)
    else:
        raise ValueError(name)
    alpha=pic.getchannel('A').filter(ImageFilter.MaxFilter(3))
    out=Image.new('RGBA',pic.size)
    out.paste(INK['k'],(0,0,32,32),alpha)
    out.alpha_composite(pic)
    return out


def strip_data(name):
    """Inline PNG strip with a closed pose, 11 in-betweens and the open pose."""
    import base64
    from io import BytesIO
    image = Image.new('RGBA', (32 * 13, 32))
    for i in range(13):
        image.paste(draw(name, 0, i / 12), (32 * i, 0))
    buffer = BytesIO()
    image.save(buffer, 'PNG', optimize=True)
    return base64.b64encode(buffer.getvalue()).decode('ascii')


if __name__ == '__main__':
    import json
    from pathlib import Path
    strips = {name: strip_data(name) for name in ['WebMenu', 'BurgerMenu']}
    destination = Path('tools/interface/menu-strips.json')
    if not destination.parent.is_dir():
        destination = Path('menu-strips.json')
    destination.write_text(json.dumps(strips, indent=2) + '\n')
