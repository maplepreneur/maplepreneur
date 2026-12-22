"""Tiny Git tools. The moving edges and lights illustrate the operation on a four-second loop."""
from math import sin, cos, tau
from PIL import Image, ImageColor, ImageDraw, ImageFilter

ITEMS = [
    ('Git', 'Git'), ('GitRepository', 'Git repository'), ('GitInit', 'Git init'),
    ('GitClone', 'Git clone'), ('GitFork', 'Git fork'), ('GitBranch', 'Git branch'),
    ('GitSwitch', 'Git switch'), ('GitAdd', 'Git add'), ('GitCommit', 'Git commit'),
    ('GitStatus', 'Git status'), ('GitDiff', 'Git diff'), ('GitLog', 'Git log'),
    ('GitFetch', 'Git fetch'), ('GitPull', 'Git pull'), ('GitPush', 'Git push'),
    ('GitMerge', 'Git merge'), ('GitRebase', 'Git rebase'), ('GitConflict', 'Git conflict'),
    ('GitStash', 'Git stash'), ('GitCherryPick', 'Git cherry-pick'), ('GitRevert', 'Git revert'),
    ('GitReset', 'Git reset'), ('GitTag', 'Git tag'), ('GitWorktree', 'Git worktree'),
]

INK = dict(zip('kw' 'ygob' 'fprh' 'icet' 'zlvU' 'ansj' 'qmx',
               [ImageColor.getcolor('#'+c, 'RGBA') for c in (
                 '1B1524 FFF7D9  FFD866 FC9867 B86146 693652  FFAF94 FF6188 DC436D 682650 '
                 'C7FFEF 78DCE8 34A4B8 246078  EFD6FF AB9DF2 775CBC 41346B '
                 'E1FFA5 A9DC76 45B783 225953  FDE4BA C69288 433448').split()]))


def ease(n):
    n = min(max(n, 0), 1)
    return n*n*(3-2*n)


def draw(name, seconds):
    pic = Image.new('RGBA', (32, 32))
    pen = ImageDraw.Draw(pic)
    t = seconds % 4

    def run(start, length=.64):
        return ease((t-start)/length)

    def beat(start=.4, duration=.48, hold=.6):
        return run(start, duration) - run(start+duration+hold, duration)

    def slide(length, start=.4, duration=.48, hold=.6):
        return round(length*beat(start, duration, hold))

    def box(c, x, y, u, v):
        pen.rectangle((x, y, u, v), INK[c])

    def disk(c, x, y, radius):
        pen.ellipse((x-radius, y-radius, x+radius, y+radius), INK[c])

    def wire(c, *xy, width=1):
        pen.line(xy, INK[c], width=width)

    def poly(c, *xy):
        pen.polygon(xy, INK[c])

    def stamp(x, y, *lines):
        for dy, row in enumerate(lines):
            for dx, char in enumerate(row):
                if char != '.':
                    pic.putpixel((x+dx, y+dy), INK[char])

    def star(x, y):
        stamp(x-2, y-2, '..y..', '..w..', 'ywwwy', '..w..', '..y..')

    def pin(x, y, colors, glow=False):
        hi, mid, shade, dark = colors
        disk('k', x, y, 5)
        disk(dark, x, y, 4)
        disk(shade, x, y-1, 3)
        disk(mid, x-1, y-1, 3)
        wire(hi, x-3, y-1, x-1, y-3, x+1, y-3)
        box('w', x-2, y-2, x-1, y-1)
        disk(dark, x, y, 1)
        if glow:
            disk('w', x, y, 2)

    def track(points, colors):
        for width, col in zip((6,4,2), colors[::-1]):
            wire(col, *points, width=width)
            for x, y in zip(points[2:-2:2], points[3:-2:2]):
                disk(col, x, y, width//2-1)

    def signal(points, start=.4, duration=1.15):
        if not start<t<start+duration:
            return
        count = len(points)//2 - 1
        p = count*(t-start)/duration
        i = int(p)
        x,y,u,v = points[i*2:i*2+4]
        star(round(x+(u-x)*(p-i)), round(y+(v-y)*(p-i)))

    def page(x, y, width, height, style='wqml'):
        paper, fill, fold, edge = style
        right, bottom = x+width-1, y+height-1
        for n, color in enumerate(('k',edge,fill)):
            poly(color,x+n,y+n, right-5,y+n,right-n,y+5,right-n,bottom-n,x+n,bottom-n)
        box(paper,x+2,y+2,right-6,bottom-5)
        box(paper,x+2,y+7,right-3,bottom-5)
        box(edge,right-6,y+2,right-6,y+6)
        box(edge,right-6,y+6,right-2,y+6)
        poly(fold,right-5,y+2,right-2,y+5,right-5,y+5)

    def check(x, y):
        stamp(x,y, '....jss','...jssj','sjsssj.','ssssj..','.ssj...','..j....')

    def screen(x, y):
        box('U',x+1,y,x+22,y+17)
        box('U',x,y+1,x+23,y+16)
        box('v',x,y+1,x+22,y+14)
        box('l',x+1,y,x+21,y+2)
        box('z',x+1,y,x+14,y)
        box('w',x+2,y,x+4,y)
        box('k',x+2,y+4,x+20,y+13)
        box('x',x+3,y+5,x+19,y+12)
        box('c',x+16,y+1,x+17,y+2)
        box('f',x+19,y+1,x+20,y+2)

    if name == 'Git':
        # Orange enamel diamond and deep inlaid branching rail.
        poly('b', 15,3, 28,16, 28,17, 16,29, 15,29, 3,17, 3,15)
        poly('o', 15,2, 16,2, 28,14, 28,16, 16,28, 15,28, 3,16, 3,14)
        poly('g', 15,2, 16,2, 27,13, 15,25, 3,14)
        wire('f', 4,13, 15,2, 16,2, 22,8, width=2)
        wire('y', 6,11, 15,2, 16,2)
        wire('w', 6,11, 10,7)
        for off,key in [(1,'f'),(0,'k')]:
            wire(key,10,7+off,22,16+off,width=2)
            wire(key,15,11+off,15,22+off,width=2)
            for x,y in ((15,11),(22,16),(15,22)):
                disk(key,x,y+off,3)
        for x,y,start in ((15,11,.4),(22,16,.95),(15,22,1.55)):
            box('U',x-1,y-2,x+1,y-1)
            box('v',x-1,y-2,x,y-2)
            if beat(start,.28,.09)>.25:
                disk('w',x,y,round(2*beat(start,.28,.09)))
        wire('r',18,26,23,21)
        if 2.4<t<3:star(23,10)

    elif name == 'GitRepository':
        # Stitched book, forked spine and a swinging ribbon.
        box('U',6,4,26,26)
        box('v',5,5,24,27)
        box('q',7,20,25,25)
        box('w',7,21,24,23)
        box('m',21,24,25,24)
        stamp(16+slide(1),23,'hgggyh','hyyggh','hyyggh','hgg.gh','ho...h')
        box('U',5,4,26,20)
        box('v',5,4,25,18)
        box('l',6,3,24,16)
        box('z',7,3,23,3)
        box('w',8,3,12,3)
        box('U',7,5,9,20)
        box('h',5,6,7,21)
        box('p',5,5,6,21)
        box('f',5,7,5,16)
        wire('U',15,7,15,15,width=2)
        wire('U',15,13,20,10,20,8,width=2)
        for x,y,offset in [(15,7,.2),(20,8,.6),(15,15,1)]:
            disk('k',x,y,2)
            disk('w' if beat(offset,.3,.2)>.35 else 'y',x,y,1)
            box('w',x-1,y-1,x,y-1)

    elif name == 'GitInit':
        # The very first prompt puts down roots.
        screen(3,10)
        stamp(7,16,'c.....','ic....','.ic...','..ic..','.ic...','ic....','c.....')
        if int(t*3+.5)%2==0:
            box('w',12,22,16,22)
        d=slide(2)
        wire('j',21,19,21,10-d,width=3)
        wire('n',20,15,20,9-d)
        stamp(12,6-d, 'aaaa....','annnns..','snanns..','ssnanns.','.jsnnnss','..jsssss','....jjjj')
        stamp(21,5-d,'....aaaaa','..annnnna','.snnnaans','snnnaans.','snnaans..','ssnnss...','sjss.....')
        box('o',18,19,24,21)
        box('y',17,18,25,19)
        box('w',18,18,20,18)
        if 1.1<t<1.65:star(8,7)

    elif name == 'GitClone':
        d=slide(2)
        page(11+d,4-d,15,20,'czlv')
        for y in (12,15,18):
            box('t',15+d,y-d,22+d,y-d)
        page(5-d,9+d,16,19)
        stamp(8-d,17+d,'..e...t.e..','.et..et.te.','et...et..te','.et.et..te.','..e.et..e..')
        if .8<t<1.4:star(24,18)

    elif name == 'GitFork':
        left=[16,24,16,17,8,13,8,7]
        right=[16,24,16,17,24,13,24,7]
        track(left,'cvU')
        track(right,'lvU')
        pin(16,24,'wygb',.34<t<.62)
        pin(8,7,'icet',1.35<t<1.82)
        pin(24,7,'fprh',1.35<t<1.82)
        signal(left);signal(right)

    elif name == 'GitBranch':
        fork=[9,24,9,18,18,18,23,13,23,8]
        track(fork,'lvU')
        track([9,24,9,7],'cet')
        pin(9,24,'icet')
        pin(9,7,'icet',.88<t<1.2)
        pin(23,8,'fprh',1.65<t<2.03)
        signal([9,24,9,7],.28,.68)
        signal(fork,.53,1.24)

    elif name == 'GitSwitch':
        # Tabbed opposing rails pass each other.
        arrow=('............f......','............ff.....','............fpp....',
               '.wwwwwwwwwwwfppp...','fpppppppppppppprr..','ppppppppppppppprrr.',
               '.rrrrrrrrrrrppprr..','..hhhhhhhhhhprrr...','............prr....',
               '............rr.....','............h......')
        x=6+slide(4)
        stamp(x,4,*arrow)
        stamp(13-x,17,*[row[::-1].translate(str.maketrans('fprh','icet')) for row in arrow])
        disk('o',6,9,3);disk('y',6,8,2);box('w',5,7,6,7)
        disk('o',25,22,3);disk('y',25,21,2);box('w',24,20,25,20)

    elif name == 'GitAdd':
        page(5,3,18,24)
        for y,width in [(8,5),(12,10),(16,7),(20,4)]:
            box('l',9,y,8+width,y+1)
            box('v',9,y+1,8+width,y+1)
        d=1+slide(3)
        for key,dy,radius in [('k',1,8),('j',1,7),('s',0,7),('n',-1,6)]:
            disk(key,21,21+dy-d,radius)
        box('a',17,16-d,22,16-d)
        box('j',19,16-d,23,25-d)
        box('j',16,18-d,26,23-d)
        box('w',20,17-d,22,24-d)
        box('w',17,19-d,25,21-d)
        if .9<t<1.5:star(25,10)

    elif name == 'GitCommit':
        track([3,16,28,16],'lvU')
        box('w',3,15,9,15)
        box('c',22,15,28,15)
        k=slide(1)
        disk('k',16,16,10+k)
        disk('b',16,16,9+k)
        disk('o',16,15,8+k)
        disk('g',16,15,7+k)
        disk('y',15,14,7+k)
        disk('q',15,14,6+k)
        disk('k',16,16,5)
        disk('U',16,16,4)
        disk('v',16,15,3)
        disk('p',16,15,2)
        box('w',15,14,16,14)
        wire('w',10,12,13,9,16,9,width=2)
        signal([4,16,14,16],.19,.5);signal([18,16,27,16],1.28,.5)
        if .75<t<1.34:star(16,15)

    elif name == 'GitStatus':
        box('t',5,6,26,27)
        box('e',6,5,25,28)
        box('c',5,5,24,26)
        box('i',6,5,21,6)
        box('q',7,7,23,25)
        box('w',7,7,22,24)
        stamp(11,3,'...gggg...','..gywwyg..','ogyyggyygo','gyyyyyyyyg','oooooooooo','..bbbbbb..')
        for j in range(3):
            x,y=8,9+j*5
            box('m',16,y+1,21-j,y+2)
            if j!=2 or beat(.68,.24,1.59)>.3:
                check(x,y)
            else:
                box('h',9,y,13,y+3)
                box('p',9,y,12,y+2)
        if 1.05<t<1.55:star(25,20)

    elif name == 'GitDiff':
        page(5,3,22,26)
        gap=slide(2)
        for yy,c1,c2,c3 in [(11-gap,'a','s','j'),(19+gap,'f','r','h')]:
            box(c1,7,yy,23,yy+5)
            box(c2,8,yy+2,13,yy+3)
            if c3=='j':box(c2,10,yy,11,yy+5)
            box(c3,16,yy+2,21,yy+3)
            box(c2,16,yy+2,22,yy+2)
        box('l',8,6,16,7)
        box('v',8,7,14,7)
        # Let the two contrasting lines expand at different times.
        if .38<t<2.1:
            line_width=round(6*beat(.38,.4,.72))
            if line_width:
                box('a',23-line_width,13-gap,23,14-gap)
                box('j',16,13-gap,16+line_width//2,14-gap)

    elif name == 'GitLog':
        # A spiral logbook with nodes that light up in sequence.
        box('h',6,4,26,27)
        box('r',5,3,25,26)
        box('p',6,3,23,25)
        box('f',7,3,22,4)
        box('q',8,5,23,24)
        box('w',8,5,22,23)
        box('v',12,8,13,20)
        for j,colors in enumerate(('icet','fprh','wygb')):
            y=8+6*j
            stamp(3,y-1,'..U..U','vlzzzl','..v..U')
            box('U',16,y,21-j,y+1)
            box('l',16,y-1,21-j,y)
            disk(colors[-1],12,y,2)
            disk(colors[1],12,y-1,1)
            if beat(.4+j*.45,.24,.08)>.18:star(12,y)


    elif name == 'GitFetch':
        # A satellite dish catches the bits without changing the worktree.
        box('U',12,19,15,25)
        box('v',12,20,13,25)
        box('U',6,25,21,28)
        box('v',7,24,20,26)
        box('l',8,24,18,25)
        box('w',9,24,11,24)
        poly('U',4,8, 21,21, 16,23, 11,23, 6,20, 4,16)
        poly('v',4,8, 21,20, 14,21, 10,20, 6,17, 4,14)
        poly('l',4,8, 15,20, 10,18, 6,16)
        wire('U',5,7,22,20,width=4)
        wire('z',5,7,22,20,width=2)
        wire('w',5,7,11,11)
        wire('o',13,13,17,9,width=3)
        disk('b',17,10,2);disk('g',17,9,2)
        box('y',16,8,18,9);box('w',16,8,17,8)
        for i in range(2):
            dy=i*4
            active=beat(.6-i*.4,.27,.23)>.1 or beat(2.2-i*.4,.27,.23)>.1
            stamp(18+dy,7-dy,*('cci..','..cc.','...ic','....c','....e') if active else
                  ('cce..','..cc.','...ec','....c','....e'))
        if .61<t<.94 or 2.24<t<2.57:star(17,9)

    elif name in ('GitPull','GitPush'):
        up=name=='GitPush'
        # A small terminal tray and a shared cloud ground both directions.
        for delta,fill in ((2,'t'),(1,'e'),(0,'c')):
            disk(fill,9,10+delta,5)
            disk(fill,15,8+delta,6)
            disk(fill,22,11+delta,5)
            box(fill,9,10+delta,22,16+delta)
        stamp(6,4,'......iiiii','.....ii....','....iw.....','..iiw......','.iw........','iw.........')
        box('U',4,24,27,28)
        box('v',4,23,27,26)
        box('l',4,23,26,24)
        box('z',5,23,12,23)
        box('w',6,23,8,23)
        box('k',9,23,22,24)
        box('g',23,26,25,26)
        box('y',23,26,24,26)
        rows=('....kkkkkk...', '....kffffk...', '....kfpppk...', '....kfpppk...',
              '....kfpppk...', '....kfpppk...', 'kkkkkfpppkkkk','kfpppppppprrk',
              '.kfpppppprrk.', '..kfpppprrk..', '...kfppprk...', '....kfprk....', '.....kfk.....', '......k......')
        # Move the arrow into the cloud or down into its slot.
        if up:
            rows=[row.translate(str.maketrans('fpr','wyg')) for row in rows[::-1]]
        y=(11-slide(5)) if up else (8+slide(5))
        stamp(9,y,*rows)
        if beat(.97,.18,.4)>.2:
            star(9 if up else 6,5 if up else 22)
            star(23 if up else 25,7 if up else 22)

    elif name == 'GitMerge':
        path=[23,24,23,19,9,12,9,7]
        track(path,'lvU')
        track([9,24,9,7],'cet')
        pin(9,24,'icet')
        pin(23,24,'fprh')
        pin(9,7,'icet',1.53<t<2.07)
        signal(path,.41,1.22)
        signal([9,24,9,7],.54,1.09)
        if 1.65<t<2.2:
            star(16,5)

    elif name == 'GitRebase':
        # Replay the old tip on top of the new base.
        x=23-slide(7,.5,.7,1.0)
        track([7,16,16,16,24,16],'lvU')
        track([x,7,x,16],'cet')
        for u in (7,16,24):
            disk('U',u,16,4)
            disk('v',u,15,3)
            disk('l',u-1,15,2)
            box('w',u-1,14,u,14)
        pin(x,7,'wygb')
        stamp(6,21,'....i..............','...ic..............','..icc..............',
              '.icccccccccccccccc.','ccceeeeeeeeeeeeeeee','.ccee..............',
              '..cet..............','...et..............','....t..............')
        if 1.14<t<1.63:star(9,7)

    elif name == 'GitConflict':
        # Two competing changes, with a spark along the fault.
        x=slide(2,.27,.4,.25)+slide(2,1.61,.28,.2)
        poly('h',4-x,7,11-x,7,15-x,12,15-x,17,10-x,24,4-x,24)
        poly('r',4-x,7,11-x,7,14-x,12,14-x,17,9-x,22,4-x,22)
        poly('p',4-x,7,11-x,7,13-x,10,9-x,20,4-x,20)
        box('f',4-x,7,11-x,8);box('w',4-x,7,7-x,7)
        box('h',6-x,14,10-x,16);box('w',6-x,13,10-x,15)
        poly('t',27+x,7,20+x,7,16+x,12,16+x,17,21+x,24,27+x,24)
        poly('e',27+x,7,20+x,7,17+x,12,17+x,17,22+x,22,27+x,22)
        poly('c',26+x,7,20+x,7,18+x,10,22+x,20,26+x,20)
        box('i',20+x,7,26+x,8)
        box('t',21+x,14,25+x,16);box('t',22+x,13,24+x,17)
        box('w',21+x,13,25+x,15);box('w',22+x,12,24+x,16)
        poly('k',16,2,22,2,18,12,23,12,11,29,13,18,9,18)
        poly('o',17,3,21,3,17,13,21,13,12,27,14,17,10,17)
        poly('y',16,3,20,3,16,13,20,13,13,23,15,16,11,16)
        wire('w',17,3,13,13)
        if not x and .27<t<2.68:star(15,14)

    elif name == 'GitStash':
        # Stow a patch in a brass-bound oak chest.
        gap=slide(5,.35,.68,1.0)
        box('b',5,10,26,24)
        poly('o',4,13,4,9,7,6,23,6,27,9,27,13)
        box('g',6,8,24,10)
        box('y',7,6,23,7)
        box('w',7,6,11,6)
        box('k',5,12,26,18)
        page(11,3+gap,12,17,'wizg')
        box('p',13,7+gap,16,8+gap)
        box('r',13,8+gap,16,8+gap)
        box('t',13,11+gap,20,11+gap)
        box('e',13,13+gap,18,13+gap)
        box('b',4,16,27,26);box('o',4,16,26,24)
        box('g',4,16,26,18);box('y',5,16,25,16)
        box('b',4,21,27,21)
        for xx in [6,22]:
            box('b',xx,16,xx+3,25)
            box('g',xx,16,xx+2,24)
            box('y',xx,16,xx+1,23)
            box('w',xx,16,xx+1,17)
        box('k',12,16,19,23);box('y',13,16,18,21)
        box('w',13,16,17,16);box('b',15,18,16,20)
        if 1.24<t<1.77:star(16,19)

    elif name == 'GitCherryPick':
        # A ripe commit swings clear of its partner.
        dx=slide(2,.37,.45,1.08)
        dy=slide(4,.37,.45,1.08)
        wire('j',9,19,12,11,18,5,22+dx,18-dy,width=3)
        wire('n',9,19,12,11,18,5,21+dx,18-dy,width=1)
        stamp(4,4,'..aaaaaa....','annnnnnnns..','.annnssnnnn.','..snnsjjssns',
               '...ssnnnsssj','.....jssssj.','.......jj...')
        box('o',17,3,19,6)
        box('y',17,3,18,4)
        for x,y in [(9,21),(21+dx,22-dy)]:
            disk('h',x,y,6)
            disk('r',x,y-1,5)
            disk('p',x-1,y-2,4)
            stamp(x-4,y-5,'..ff.','.ww..','ww...','f....')
            box('h',x-1,y-5,x+1,y-5)
            box('r',x+2,y+3,x+3,y+3)
        if 1<t<1.5:star(26,10)

    elif name == 'GitRevert':
        page(10,4,17,22)
        for y,width in [(9,5),(13,9),(16,7)]:
            box('l',13,y,13+width,y+1)
            box('v',13,y+1,13+width,y+1)
        d=slide(3)
        for a,color in [(2,'k'),(1,'t'),(0,'e'),(-1,'c')]:
            poly(color,4-d//2,18+a,12-d,11+a,12-d,15+a,19,15+a,24,19+a,24,24+a,
                 20,27+a,21,24+a,20,21+a,16,20+a,12-d,20+a,12-d,24+a)
        wire('i',5-d//2,17,12-d,11)
        box('w',12-d,14,17,14)
        box('e',20,24,21,25)
        if .87<t<1.3:star(5,10)

    elif name == 'GitReset':
        # A clock dial rewinds beneath its counter-clockwise arc.
        disk('U',16,17,11)
        disk('v',16,16,10)
        disk('l',15,15,9)
        disk('w',16,16,8)
        for x,y in [(15,9),(21,15),(15,21),(9,15)]:
            box('m',x,y,x+1,y+1)
        angle=tau*(run(.31,2.2))
        wire('U',16,16,round(16+6*sin(-angle)),round(16-6*cos(angle)),width=2)
        wire('h',16,16,21,17,width=2)
        disk('r',16,16,2);disk('p',16,15,1)
        for dy,col in [(1,'b'),(0,'g'),(-1,'y')]:
            wire(col,27,21+dy,27,11+dy,21,5+dy,12,5+dy,6,11+dy,width=4)
            poly(col,3,5+dy,12,13+dy,3,13+dy)
        box('w',12,3,19,3)
        box('w',3,5,3,10)
        if 2.51<t<2.95:star(24,7)

    elif name == 'GitTag':
        # Lacquered release tag with a brass eyelet and braided cord.
        y=slide(2,.5,.42,.88)
        poly('h',3,17-y,16,4-y,26,4-y,26,17-y,14,29-y)
        poly('r',3,17-y,16,4-y,25,4-y,25,16-y,14,27-y)
        poly('p',3,17-y,16,4-y,24,4-y,24,14-y,13,25-y)
        wire('f',4,16-y,16,4-y,24,4-y,width=2)
        wire('w',9,11-y,14,6-y)
        disk('h',20,10-y,4);disk('y',20,9-y,3);disk('k',20,9-y,2)
        wire('U',20,10-y,25,5-y,28,6-y,28,13-y,25,15-y,width=3)
        wire('l',20,9-y,25,4-y,28,5-y,28,12-y,25,14-y)
        stamp(8,13-y,'....w....','...wyw...','...wyw...','wwyyyyyyw','.wyyyyyw.',
              '..yyyyy..','..yygyy..','.yyg.gyy.','.gg...gg.')
        if .99<t<1.46:star(7,15-y)

    elif name == 'GitWorktree':
        # Three checkouts on a bonsai, new leaves on each tip.
        wire('b',16,23,16,14,8,10,width=4)
        wire('o',15,22,15,13,8,10,width=2)
        wire('g',15,13,16,6,width=2)
        wire('b',16,17,24,12,24,9,width=3)
        wire('g',16,16,23,12,23,9)
        for j,(x,y) in enumerate([(8,11),(16,9),(23,11)]):
            lift=slide(2,.32+j*.28,.31,.24)
            y-=lift
            disk('j',x,y,5)
            disk('s',x,y-1,4)
            disk('n',x-1,y-2,3)
            box('a',x-2,y-4,x,y-4)
            box('w',x-3,y-3,x-2,y-3)
            disk('j',x,y,2)
            disk(('y','p','c')[j],x,y,1)
        poly('h',8,21,23,21,21,28,10,28)
        poly('r',8,21,22,21,20,26,10,26)
        box('p',11,22,18,25)
        box('h',7,19,24,22)
        box('p',7,19,23,21)
        box('f',8,19,21,19)
        box('w',8,19,11,19)

    else:
        raise ValueError(name)

    silhouette = pic.getchannel('A').filter(ImageFilter.MaxFilter(3))
    out = Image.new('RGBA', pic.size)
    out.paste(INK['k'], (0,0,32,32), silhouette)
    out.alpha_composite(pic)
    return out
