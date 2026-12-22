"""Maplepreneur coding workbench. Draw on the 32-cell grid, then ink the silhouette."""
from math import sin, cos, pi, tau
from PIL import Image, ImageDraw, ImageColor, ImageFilter

ITEMS = [('CodeEditor','Code editor'),('CodeTerminal','Command line'),
         ('CodeSnippet','Code snippet'),('CodeSearch','Search code'),
         ('CodeDebug','Debugger'),('CodeBreakpoint','Breakpoint'),
         ('CodeTest','Unit tests'),('CodeLint','Lint check'),
         ('CodeBuild','Build'),('CodePackage','Package'),
         ('CodeHotReload','Hot reload'),('CodeDocs','Documentation')]

COLOURS=dict(zip('kwxyogbdrphqmvlictenasufz',(
    '1B1524 FFF7D9 FFE3B2 FFD866 FC9867 DA623F 934033 572D3B ED416C FF6188 9C2950 '
    '302839 63547F AB9DF2 D6BFFF E3FBFF 78DCE8 3988B6 294676 A9DC76 4BB581 20605A '
    '83F6CB BCA18A A97E69').split()))
INK={k:ImageColor.getcolor('#'+v,'RGBA') for k,v in COLOURS.items()}

def draw(name, seconds):
    t=seconds%4
    swing=sin(t*pi/2)
    bob=round(sin(t*pi))
    pulse=(1-cos(pi*t))/2
    pic=Image.new('RGBA',(32,32))
    pen=ImageDraw.Draw(pic)
    def box(k,x,y,r,b):
        pen.rectangle((x,y,r,b),INK[k])
    def oval(k,x,y,r,b):
        pen.ellipse((x,y,r,b),INK[k])
    def bar(k,a,b,c,d,w=1):
        pen.line((a,b,c,d),fill=INK[k],width=w)
    def path(k,*coord):
        pen.polygon(coord,INK[k])
    def star(x,y):
        box('y',x-1,y,x+1,y)
        box('y',x,y-1,x,y+1)
        box('w',x,y,x,y)
    def stamp(x,y,*rows):
        for j,row in enumerate(rows):
            for i,k in enumerate(row):
                if k!='.':pic.putpixel((x+i,y+j),INK[k])
    def tick(x,y):
        stamp(x,y,'......nw','.....nww','....nww.','wn.nww..','nwwws...','.nws....','..s.....')
    if name=='CodeEditor':
        box('m',3,6,28,25);box('v',4,5,27,24);box('l',4,5,27,6)
        box('k',4,10,27,24);box('q',5,11,26,23)
        for j,k in enumerate('ryn'):box(k,5+j*3,7,6+j*3,8)
        box('w',5,5,10,5);box('m',18,7,26,8);box('i',19,7,24,7)
        box('m',9,11,9,23)
        for j in range(4):box('v',6,12+3*j,7,12+3*j)
        for j,(k,x,end) in enumerate([('p',11,16),('c',13,21),('y',13,18),('n',11,16)]):
            box(k,x,12+j*3,end,13+j*3)
        box('w',18,12,22,13);box('a',20,18,23,19)
        x=17+round(pulse*6)
        if x>17:box('v',17,21,x,22)
        if t%1<.75:box('i',x+1,20,x+1,23)
    elif name=='CodeTerminal':
        box('b',5,6,27,23);box('o',4,5,26,22);box('y',5,5,25,6)
        box('w',6,5,14,5);box('g',5,21,25,22);box('k',6,7,24,20)
        box('s',7,8,23,19);box('q',8,9,23,19)
        stamp(9,11,'un....','.un...','..un..','...un.','..un..','.un...','un....')
        if t%.8<.58:box('n',16,16,20,17)
        box('d',12,23,20,25);box('l',10,25,21,26);box('m',10,27,22,27)
        box('w',11,25,16,25);box('a',22,21,23,21);box('x',5,8,5,15)
    elif name=='CodeSnippet':
        box('e',6,7,26,26);box('c',6,6,25,25)
        box('q',4,5,23,23);box('v',5,4,22,22);box('l',5,4,22,5);box('w',6,4,13,4)
        box('q',5,6,22,21);box('m',6,7,21,8)
        box('p',7,7,10,8);box('o',12,7,14,8);box('n',16,7,19,8)
        dx=round(pulse)
        stamp(7-dx,12,'..ci.','.ci..','ci...','ci...','.ci..','..ci.')
        stamp(17+dx,12,'ic...','.ic..','..ic.','..ic.','.ic..','ic...')
        bar('y',15,11,12,18,2);box('t',24,14,25,24);box('i',7,24,12,24)
        star(26,6+bob)
    elif name=='CodeSearch':
        box('m',5,4,21,25);box('f',4,4,20,24);box('w',4,3,19,22)
        path('v',14,3,19,8,14,8);box('l',5,4,6,21)
        box('r',8,6,12,7);box('t',8,10,16,11);box('a',8,14,13,15);box('m',8,18,17,19)
        x=15+round(swing*2);y=15+bob
        bar('k',x+4,y+4,x+10,y+10,6);bar('b',x+5,y+5,x+10,y+10,4)
        bar('o',x+5,y+4,x+10,y+9,2)
        for i,k in [(7,'k'),(6,'c'),(5,'t'),(4,'i')]:oval(k,x-i,y-i,x+i,y+i)
        stamp(x-3,y-2,'..ee.ee.','.ee..ee.','ee....ee','.ee..ee.','..ee.ee.')
        box('w',x-2,y-5,x+1,y-5)
    elif name=='CodeDebug':
        for j in range(3):
            y=12+j*5;dy=round(sin(t*pi+j*2))
            box('t',5,y,25,y+1)
            for x in [4,25]:box('c',x,y-1+dy,x+1,y+1);box('i',x,y-1+dy,x+1,y-1+dy)
        bar('c',9,5,13,10,2);bar('c',22,5,18,10,2)
        oval('e',10,7,21,17);box('k',11,9,20,13)
        for x in [13,17]:box('w',x,10,x+1,11)
        oval('h',7,13,24,27);oval('r',7,12,23,25);oval('p',8,12,20,22)
        box('k',15,12,16,26);box('x',10,14,12,15)
        for x in [10,19]:box('q',x,18,x+1,20)
        y=13+round(pulse*11)
        box('l',6,y,25,y);box('i',8,y,21,y)
        box('v',5,y-1,6,y+1);box('v',25,y-1,26,y+1)
    elif name=='CodeBreakpoint':
        box('m',4,4,15,27);box('e',5,3,14,26);box('v',5,3,14,4)
        for j in range(4):box('c',7,7+j*5,10,8+j*5)
        box('y',5,13,13,18)
        path('h',14,7,23,7,28,12,28,22,23,27,14,27,9,22,9,12)
        path('r',14,6,23,6,28,11,28,20,23,25,14,25,9,20,9,11)
        path('p',15,7,22,7,26,11,26,19,22,23,15,23,11,19,11,11)
        bar('x',11,11,15,7);box('w',15,7,20,7)
        for x in [14,20]:
            box('h',x,11,x+3,21);box('w' if pulse<.8 else 'y',x,11,x+2,19)
        stamp(3+round(pulse*2),13,'k...','kk..','kkk.','kkk.','kk..','k...')
    elif name=='CodeTest':
        path('t',11,5,20,5,20,13,27,24,25,27,6,27,4,24,11,13)
        path('i',12,5,18,5,18,13,25,23,24,25,6,25,6,23,12,13)
        path('a',10,16,20,16,25,23,24,25,7,25,6,23)
        path('n',10,16,20,16,23,22,7,22)
        box('c',10,4,21,7);box('w',10,4,20,5)
        for j in range(3):
            y=20-round(((t/2+j/3)%1)*11);x=13+(j%2)*3
            box('s' if y>15 else 'c',x,y,x+1,y+1)
        bar('w',10,18,8,21,2)
        x=21;y=8-bob
        oval('e',x-2,y-3,x+8,y+8);oval('q',x-2,y-4,x+8,y+6);tick(x-1,y-2)
        star(7,11+bob)
    elif name=='CodeLint':
        x=round(swing*2)
        bar('b',13+x,20,25+x,5,4);bar('o',12+x,19,24+x,4,3);bar('x',11+x,18,23+x,3)
        path('g',12+x,13,20+x,18,15+x,27,4+x,24,9+x,20)
        path('y',12+x,13,19+x,18,14+x,25,4+x,23)
        for j in range(3):bar('o',12+x+j*2,17+j,6+x+j*3,23+j)
        bar('e',10+x,14,19+x,21,4);bar('c',10+x,13,19+x,20,3)
        bar('w',10+x,12,14+x,15)
        star(6,8+bob);star(24,22-bob)
        box('v',20,26,22,27);box('p',26,25,27,26)
    elif name=='CodeBuild':
        box('d',5,24,25,27);box('m',5,23,24,25);box('v',6,23,23,23)
        box('t',12,20,15,23);box('i',10,19,17,20)
        dy=round(8*pulse**3)
        bar('b',14,6+dy,27,18+dy//2,5)
        bar('o',14,5+dy,27,17+dy//2,3)
        bar('x',14,4+dy,22,11+dy//2)
        stamp(4,2+dy,'...llllllvvv..','..liiiiivvvvm.','.llvvvvvmmmme.','lvvmmmvvmmmme.','vmme..vvvvvve.','mm....llvvvvm.','.....liiiiivvm','.....vvvvvmmme','.....mmmmmmmee')
        if dy>=5:
            star(6,16-bob);star(22,20)
        else:star(6,16);box('y',20,21,22,21)
    elif name=='CodePackage':
        path('b',4,10,15,5,27,10,27,23,16,28,4,23)
        path('o',4,10,16,15,16,27,4,22)
        path('g',17,15,27,10,27,22,17,27)
        y=round(3*pulse)
        path('d',4,10,16,5,27,10,16,15)
        path('y',4,10-y,16,5-y,27,10-y,16,15-y)
        bar('w',5,10-y,16,5-y);bar('x',9,8-y,20,13-y,3)
        box('b',8,13,11,18);box('x',8,13,10,17);box('w',5,14,5,21)
        stamp(18,16,'...iiiii','...i....','..i..c..','.i..ci..','i..ci...','...i....')
        box('f',12,22,14,24);box('q',12,22,14,22)
    elif name=='CodeHotReload':
        for i,k in enumerate(('c','v')):
            a=round(360*t/4)+i*180
            pen.arc((3,3,28,28),a,a+114,INK['t' if not i else 'm'],width=4)
            pen.arc((3,3,28,28),a,a+114,INK[k],width=2)
            b=(a+114)*pi/180
            x,y=15.5+10*cos(b),15.5+10*sin(b)
            path(k,*[coord for u,v in [(0,3),(-3,-2),(3,-2)]for coord in (round(x+u*cos(b)-v*sin(b)),round(y+u*sin(b)+v*cos(b)))])
        path('r',10,20,9,16,12,17,14,9+bob,18,14,20,12-bob,22,18,19,23,13,23)
        path('o',11,19,14,14+bob,15,16,17,13,20,18,18,22,13,22)
        path('y',13,20,16,16-bob,18,20,16,22)
        box('w',15,20,16,21);box('x',15,19,16,19)
    elif name=='CodeDocs':
        box('e',4,8,28,25);box('c',3,7,27,24);box('t',5,23,25,25)
        path('f',4,6,12,6,16,8,19,6,26,6,26,22,19,22,16,24,12,22,4,22)
        path('w',4,5,12,5,15,7,15,22,12,20,4,20)
        path('x',16,7,19,5,26,5,26,20,19,20,16,22)
        box('l',14,7,14,20)
        for j in range(3):
            box('m',6,13+2*j,11-j%2,13+2*j);box('b',18,13+2*j,24-j%2,13+2*j)
        stamp(6,7,'.ee.ee.','ee...ee','.ee.ee.')
        box('o',18,8,23,10);box('g',18,10,23,10)
        path('h',20,18,24,18,24,28+bob,22,26+bob,20,28+bob)
        box('p',20,18,23,25+bob)
        if pulse>.6:star(26,4)
    else:raise ValueError(name)
    out=Image.new('RGBA',pic.size)
    out.paste(INK['k'],(0,0,32,32),pic.getchannel('A').filter(ImageFilter.MaxFilter(3)))
    out.alpha_composite(pic)
    return out
