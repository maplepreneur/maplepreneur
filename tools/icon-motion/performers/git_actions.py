"""Collaboration and GitHub Actions · 32-cell diagrams and illustrated objects."""
from math import sin, cos, tau
from PIL import Image, ImageDraw, ImageColor, ImageFilter

ITEMS = [
    ('GitPullRequest', 'Pull request'),
    ('GitDraftPR', 'Draft pull request'),
    ('GitCodeReview', 'Code review'),
    ('GitReviewComment', 'Review comment'),
    ('GitApprove', 'Approve review'),
    ('GitRequestChanges', 'Request changes'),
    ('GitMergeQueue', 'Merge queue'),
    ('GitIssue', 'Open issue'),
    ('GitIssueClosed', 'Closed issue'),
    ('GitMilestone', 'Milestone'),
    ('GitRelease', 'Release'),
    ('GitBranchProtect', 'Protected branch'),
    ('GitHubActions', 'GitHub Actions'),
    ('GitWorkflow', 'Workflow'),
    ('GitTrigger', 'Workflow trigger'),
    ('GitRunner', 'Actions runner'),
    ('GitJobQueue', 'Queued job'),
    ('GitJobRunning', 'Running job'),
    ('GitJobPassed', 'Job passed'),
    ('GitJobFailed', 'Job failed'),
    ('GitJobCancelled', 'Job cancelled'),
    ('GitRerun', 'Rerun job'),
    ('GitArtifact', 'Build artifact'),
    ('GitDeploy', 'Deploy'),
]

# Each five-step ramp goes from a reflected rim through to the deepest cut.
RAMP = {
    'c': 'C7FFEF 78DCE8 34A4B8 246078 243856',
    'v': 'E0D3FF AB9DF2 8066C4 534280 392D54',
    'p': 'FFAF94 FF6188 DC436D 9B335D 682650',
    'y': 'FFF7D9 FFD866 FC9867 B86146 6F3A42',
    'n': 'E3FFAD A9DC76 5BB879 278178 225058',
}
INK = {k+str(i): ImageColor.getcolor('#'+v,'RGBA')
       for k,colors in RAMP.items() for i,v in enumerate(colors.split())}
INK.update(k=(27,21,36,255), w=INK['y0'], hole=(0,0,0,0))


def draw(name, seconds):
    t = seconds % 4
    beat = round(sin(t*tau/2))
    pulse = (1-cos(t*tau/2)) / 2
    high = round(pulse*2)
    art = Image.new('RGBA', (32, 32))
    d = ImageDraw.Draw(art)

    def box(k,x,y,u,v):
        d.rectangle((x,y,u,v),INK[k])

    def dot(k,x,y):
        d.point((x,y),INK[k])

    def disk(k,x,y,r):
        d.ellipse((x-r,y-r,x+r,y+r),INK[k])

    def line(k,points,width=1):
        d.line(points,INK[k],width)

    def fill(k,points):
        d.polygon(points,INK[k])

    def rect(k,x,y,u,v,cut=1):
        fill(k,[(x+cut,y),(u-cut,y),(u,y+cut),(u,v-cut),
                (u-cut,v),(x+cut,v),(x,v-cut),(x,y+cut)])

    def bevel(c,x,y,u,v,cut=1):
        rect(c+'4',x,y,u,v,cut)
        rect(c+'2',x,y,u,v-1,cut)
        rect(c+'1',x,y,u-1,v-2,cut)
        box(c+'0',x+cut,y,u-cut-1,y)
        box(c+'0',x,y+cut,x,y+cut+1)
        box('w',x+cut,y,x+cut+1,y)

    def spark(x,y,bright=True):
        if bright:
            line('y1',[(x-1,y),(x+1,y)])
            line('y1',[(x,y-1),(x,y+1)])
        dot('w',x,y)

    def button(c,x,y,r=4,hollow=False):
        disk('k',x,y,r+1)
        disk(c+'4',x,y,r)
        disk(c+'2',x,y-1,r)
        disk(c+'1',x,y-1,r-1)
        if name!='GitMergeQueue' or c=='n':
            box(c+'0',x-1,y-r,x+1,y-r)
        dot('w',x-r+1,y-2)
        if hollow:
            disk(c+'3',x,y-1,r-2)
            disk('k',x,y,r-2)
        else:
            dot('w',x-1,y-2)

    def check(x,y):
        for k,dy in [('k',1),('w',0)]:
            line(k,[(x-4,y+dy),(x-1,y+3+dy),(x+5,y-3+dy)],3)
            box(k,x-2,y+2+dy,x,y+3+dy)

    def pencil(x,y):
        fill('k',[(x-1,y+1),(x,y-5),(x+10,y-15),(x+15,y-10),(x+5,y),(x-1,y+1)])
        fill('w',[(x,y),(x+1,y-5),(x+5,y-1)])
        dot('v4',x,y)
        for i,k in enumerate(('y1','w','y1','y2','y3')):
            line(k,[(x+1+i,y-5),(x+8+i,y-12)])
        line('p3',[(x+9,y-13),(x+13,y-9)],3)
        line('p1',[(x+9,y-13),(x+12,y-10)],2)
        dot('p0',x+10,y-13)
        line('v0',[(x+7,y-11),(x+11,y-7)])

    def play(x,y,c='w'):
        fill('k',[(x-2,y-4),(x+4,y),(x-2,y+4)])
        fill(c,[(x-2,y-4),(x+3,y-1),(x+3,y),(x-2,y+3)])

    if name in ('GitPullRequest','GitDraftPR'):
        draft = name=='GitDraftPR'
        line('c3',[(7,7),(7,24)],4)
        line('c1',[(7,7),(7,24)],2)
        box('c0',6,11,6,20)
        button('c',7,8,4,True)
        button('c',7,24,4,True)
        col='v' if draft else 'n'
        dx=-high
        # A return path from the working branch to main.
        for j in range(0,15,5):
            if draft and j>0: continue
            box(col+'3',22,10+j,25,14+j)
            box(col+'1',22,10+j,24,13+j)
            box(col+'0',22,10+j,22,11+j)
        for k,dy in [(col+'4',2),(col+'2',1),(col+'1',0)]:
            fill(k,[(14+dx,7+dy),(19+dx,2+dy),(19+dx,5+dy),(23,5+dy),
                    (25,8+dy),(25,11+dy),(22,11+dy),(21,9+dy),
                    (19+dx,9+dy),(19+dx,12+dy)])
        line('w',[(15+dx,6),(19+dx,2)])
        box(col+'0',20+dx,5,22,5)
        if draft:
            pencil(13+beat,28)
        else:
            box('w',22,12+round(6*(1-pulse)),24,13+round(6*(1-pulse)))
            button('n',23,24,4,True)
    elif name=='GitCodeReview':
        bevel('v',4,4,21,27,2)
        rect('w',5,4,20,24,1)
        box('y1',8,3,16,5)
        box('y3',8,6,16,6)
        for j,k in enumerate(['n3','p2','n3','v3']):
            y=9+j*4
            box(k,7,y,9,y)
            if j in (0,2):box(k,8,y-1,8,y+1)
            box(k,11,y,18-(j%2)*2,y+1)
        x,y=17+beat,16-high
        for k,ofs,width in [('k',1,6),('v3',1,4),('v1',0,3),('v0',-1,1)]:
            line(k,[(x+4,y+4+ofs),(x+9,y+10+ofs)],width)
        disk('k',x,y,8)
        button('c',x,y,7)
        disk('c4',x,y,5)
        disk('c2',x,y,4)
        line('c0',[(x-3,y-2),(x-1,y-3),(x+1,y-3)])
        box('n1',x-2,y,x+2,y)
        box('n1',x,y-2,x,y+2)
    elif name=='GitReviewComment':
        fill('v3',[(16,21),(25,21),(26,28),(24,28)])
        bevel('v',8,10,28,24,3)
        fill('c4',[(5,17),(16,17),(7,24),(5,24)])
        bevel('c',3,4,25,20,3)
        fill('c1',[(6,17),(6,22),(12,17)])
        rect('c4',5,6,23,17,2)
        for j in range(3):
            x=8+6*j
            y=12-round(max(0,sin(t*tau/2-j))*3)
            box('c2',x-1,y,x+1,y+2)
            box('w',x-1,y-1,x+1,y+1)
        spark(26,5,beat>0)
    elif name=='GitApprove':
        y=1-high
        fill('n4',[(8,13+y),(12,10+y),(15,3+y),(19,3+y),(20,5+y),(19,11+y),
                   (26,11+y),(28,14+y),(26,24+y),(23,27+y),(13,27+y),(8,24+y)])
        fill('n2',[(8,13+y),(13,9+y),(15,3+y),(18,3+y),(19,6+y),(18,11+y),
                   (26,11+y),(27,14+y),(25,23+y),(23,25+y),(13,25+y),(8,23+y)])
        fill('n1',[(9,13+y),(13,9+y),(15,3+y),(18,3+y),(18,7+y),(16,12+y),
                   (25,12+y),(23,22+y),(13,22+y),(9,20+y)])
        line('n0',[(10,13+y),(14,9+y),(16,4+y),(18,4+y)],2)
        for j in range(3):
            x,h=26-j,12+4*j+y
            box('n3',x-5,h,x,h+3)
            box('n1',x-5,h,x,h+2)
            box('n0',x-5,h,x-1,h)
        box('k',9,13+y,10,25+y)
        bevel('v',3,12+y,9,26+y)
        box('v2',5,15+y,7,20+y)
        box('y1',5,22+y,7,23+y)
        dot('w',5,22+y)
        spark(25,6+beat,high>0)
        spark(8,6-beat,not high)
        if pulse>.5:
            line('y1',[(21,8+y),(22+high,7+y)])
            box('w',15,3+y,17,3+y)
    elif name=='GitRequestChanges':
        fill('p4',[(3,11),(11,4),(11,8),(19,8),(24,10),(26,15),(25,21),
                   (20,25),(12,25),(12,20),(19,20),(21,18),(21,15),(19,13),
                   (11,13),(11,19)])
        fill('p1',[(3,10),(10,3),(10,7),(19,7),(24,10),(25,14),(24,18),
                   (20,22),(11,22),(11,19),(18,19),(21,17),(21,13),(18,11),
                   (10,11),(10,16)])
        line('p0',[(3,10),(10,3)])
        box('p0',11,7,18,7)
        line('p2',[(4,11),(10,16)])
        box('y2',5,26,12+high,27)
        box('y1',5,26,10+high,26)
        pencil(13+beat,27-high)
    elif name=='GitMergeQueue':
        for x,c,j in [(7,'p',0),(16,'v',1),(24,'c',2)]:
            line(c+'3',[(x,8),(x,12),(16,18)],4)
            line(c+'1',[(x,8),(x,12),(16,18)],2)
            button(c,x,7,4)
            if int(3*t/4)==j:
                a=(3*t/4)%1
                box('w',round(x+(16-x)*a)-1,11+round(6*a),round(x+(16-x)*a),12+round(6*a))
        fill('n3',[(13,17),(19,17),(19,21),(24,21),(16,29),(8,21),(13,21)])
        fill('n1',[(14,16),(18,16),(18,20),(23,20),(16,27),(9,20),(14,20)])
        line('n0',[(14,16),(14,21),(10,21),(15,26)])
        box('w',14,17,15,20)
    elif name in ('GitIssue','GitIssueClosed'):
        closed = name=='GitIssueClosed'
        c = 'v' if closed else 'p'
        # Troubled or resolved, the issue keeps the torn edge of a ticket.
        bevel(c,3,6,28,26,3)
        rect('y1',5,8,19,22)
        rect('w',5,8,18,21)
        for j in range(3):
            box(c+'3',21,9+j*5,21,11+j*5)
            box(c+'0',22,9+j*5,22,11+j*5)
        for x in (3,28):
            disk('k',x,16,3)
            disk('hole',x,16,2)
            box('hole',0 if x==3 else 29,12,2 if x==3 else 31,20)
        if closed:
            button('n',12,15,7)
            check(12,15)
            line('n0',[(9,10),(14,10)])
            dot('w',9+round(5*pulse),10)
            spark(24,7-high,high>0)
        else:
            x=12+beat
            rect('p4',x-2,10-high,x+2,16-high)
            box('p2',x-1,10-high,x+1,15-high)
            box('p4',11,18,13,20)
            box('p1',11,18,12,19)
            box('y3',9,21,15,21)
            box('y2',9,21,14,21)
            box('y1',9,21,11,21)
            for j in (0,1):
                line('y2',[(24,11+j*7),(25,11+j*7),(25,13+j*7)])
            spark(25,5-high,high==2)
    elif name=='GitMilestone':
        # Flag planted at a snowy summit.
        box('v4',13,3,15,18)
        box('y1',13,3,14,17)
        box('w',13,3,13,10)
        for j in range(12):
            y=4+round(1.3*sin(j*.5-t*tau/2))
            box('p3',15+j,y,15+j,y+6)
            box('p1',15+j,y,15+j,y+4)
            dot('p0',15+j,y)
        for x,y,w,c in [(22,16,7,'c'),(13,11,11,'v')]:
            fill(c+'3',[(x-w,27),(x,y),(x+w,27)])
            fill(c+'2',[(x-w,26),(x,y),(x,26)])
            line(c+'1',[(x-w+2,25),(x,y+1)],2)
            fill(c+'4',[(x,19),(x+6,26),(x,26)])
            fill('c0',[(x-4,y+6),(x,y),(x+4,y+6),(x+2,y+5),(x,y+7),(x-2,y+5)])
            line('w',[(x-4,y+6),(x,y)],2)
        box('v4',3,27,28,28)
        spark(5,9,beat>=0)
    elif name=='GitRelease':
        # Foil star label dangling from a loop.
        disk('y3',22,9,6);disk('y1',22,8,6)
        disk('hole',22,8,4)
        line('w',[(17,5),(19,3),(22,3)])
        y=beat-1
        fill('p4',[(3,16+y),(14,5+y),(23,5+y),(26,8+y),(26,17+y),(14,29+y),(3,19+y)])
        fill('p2',[(3,16+y),(14,5+y),(23,5+y),(25,8+y),(25,16+y),(14,27+y),(3,17+y)])
        fill('p1',[(3,16+y),(14,5+y),(22,5+y),(22,11+y),(9,22+y)])
        line('p0',[(4,16+y),(14,6+y),(21,6+y)])
        line('w',[(5,15+y),(8,12+y)])
        disk('p0',21,10+y,3)
        disk('k',21,10+y,2)
        line('y1',[(21,10+y),(26,5)],2)
        for k,dy in [('y3',1),('y1',0)]:
            fill(k,[(13+x,17+dy+y+v)for x,v in [(0,-6),(2,-2),(6,-2),(3,1),(4,5),(0,3),(-4,5),(-3,1),(-6,-2),(-2,-2)]])
        line('w',[(8,15+y),(12,15+y),(13,12+y)])
        line('y2',[(16,20+y),(13,19+y),(11,20+y)])
        box('v3',21,10+y,22,10+y)
        if pulse>.4:
            spark(13,15+y,pulse>.6)
        spark(25,23,beat<=0)
    elif name=='GitBranchProtect':
        for k,l,z in [('c4',0,0),('c1',1,2),('c0',2,4),('v3',3,5)]:
            fill(k,[(4+l,7+l),(15,3+l),(27-l,7+l),(27-l,15),(25-l,21-l),
                    (21-l,26-l),(15,29-z),(10+l,26-l),(6+l,21-l),(4+l,15)])
        fill('v4',[(16,7),(24,10),(24,16),(21,21),(16,24)])
        line('n1',[(12,10),(12,20)],2)
        line('n1',[(12,17),(19,14),(19,10)],2)
        for x,y in ((12,10),(12,20),(19,10)):
            disk('n2',x,y,2);disk('n0',x,y-1,1)
        for k,r in [('k',5),('y1',4),('k',2)]:
            disk(k,23,20-high,r)
        rect('k',16,19,29,29)
        bevel('y',17,20,28,28)
        disk('y4',23,23,1)
        box('y4',22,24,23,25)
        spark(6,7,beat>0)
    elif name=='GitHubActions':
        # Connected play circle, job node and check.
        line('c3',[(10,13),(10,21),(13,24),(23,24)],4)
        line('c1',[(10,13),(10,21),(13,24),(23,24)],2)
        line('c1',[(13,10),(23,10)],3)
        line('c0',[(15,9),(23,9)])
        button('c',10,11,7)
        disk('c4',10,10,5)
        play(10,11)
        button('v',24,10,4,True)
        button('n',23,23,5)
        line('w',[(20,22),(22,24),(26,20)],2)
        if t<2:
            dot('w',10,18+round(t*1.5))
            dot('w',11,18+round(t*1.5))
        else:
            x=13+round((t-2)*2)
            box('w',x,23,x+1,24)
    elif name=='GitWorkflow':
        # A fan-out into parallel jobs, with a moving message.
        for edge in [8,24]:
            line('v3',[(5,16),(13,16),(13,edge),(23,edge)],4)
            line('v1',[(5,16),(13,16),(13,edge),(23,edge)],2)
        for x,y,c in [(7,16,'p'),(24,8,'c'),(24,24,'n')]:
            rect('k',x-5,y-5,x+5,y+5,2)
            bevel(c,x-4,y-4,x+4,y+4)
            if c=='p':play(x,y)
            elif c=='c':
                box('c3',x-2,y-2,x+2,y-2)
                box('w',x-2,y,x+1,y)
            else:line('w',[(x-2,y-1),(x,y+1),(x+3,y-2)],2)
        f=round((t%2)*6)
        x,y=13+max(0,f-8),16+(-1 if t<2 else 1)*min(8,f)
        box('y1',x-1,y-1,x+1,y+1);dot('w',x,y)
    elif name=='GitTrigger':
        # Lightning fires a spring-loaded mechanical switch.
        for x,y in [(4,9),(25,6),(27,14)]:
            spark(x,y,pulse>.72)
        bevel('v',3,20,28,28,2)
        box('v3',6,22,25,23)
        box('n1',20,25,24,25)
        box('n0',20+round(4*pulse),25,20+round(4*pulse),25)
        if high==2:
            line('y1',[(5,18),(3,16)])
            line('y1',[(26,18),(28,16)])
        y=high
        bevel('p',7,15+y,24,21,2)
        box('p0',9,16+y,22,16+y)
        box('p4',9,19+y,22,20+y)
        for k,h in [('y4',2),('y2',1),('y1',0)]:
            fill(k,[(15,3+y+h),(22,3+y+h),(17,9+y+h),(21,9+y+h),(11,17+y+h),
                    (14,11+y+h),(9,11+y+h)])
        line('w',[(10,10+y),(15,3+y),(20,3+y)])
    elif name=='GitRunner':
        # A winged running shoe with streaming laces.
        y=-high
        for j in range(3):
            x=3+round(2*sin(t*tau+j))
            x=max(x,2)
            box(('y1','p1','c1')[j],x,15+3*j+y,x+4,15+3*j+y)
        fill('v4',[(6,18+y),(10,11+y),(15,12+y),(17,9+y),(24,17+y),(28,18+y),
                   (29,23+y),(27,26+y),(7,24+y),(5,22+y)])
        fill('v1',[(6,18+y),(10,11+y),(15,12+y),(17,9+y),(24,17+y),(28,19+y),
                   (28,22+y),(22,23+y),(7,21+y)])
        fill('v2',[(7,18+y),(15,15+y),(18,20+y),(25,22+y),(8,21+y)])
        line('c0',[(6,21+y),(19,23+y),(26,23+y),(28,22+y)],2)
        line('c2',[(6,23+y),(19,25+y),(26,25+y)])
        for i in range(3):
            line('w',[(17+i*2,12+i*2+y),(15+i*2,14+i*2+y)],2)
        stamp=['yy........','wyy.......','wwyy......','.wwyy.....',
               '.gywyyy...','..ggyyyy..','..wwwwwyy.','...ggggyyy',
               '....wwwwwy','.....gggyy']
        for j,s in enumerate(stamp):
            for i,k in enumerate(s):
                if k!='.':dot({'w':'w','g':'y3','y':'y1'}[k],3+i,5+j+y+(beat if i<4 else 0))
    elif name=='GitJobQueue':
        # Waiting builds collect in a tray behind the sandglass.
        for j in range(3):
            x=9-j*3;y=5+j*5
            bevel(('v','c','p')[j],x,y,x+15,y+9,2)
            box('w',x+2,y+3,x+6,y+3)
            box('v4',x+2,y+5,x+8,y+5)
        for dy in [0,1]:
            for k,pad in [('k',2),('c2',1),('c0',0)]:
                y=10 if dy==0 else 26
                fill(k,[(14-pad,y),(26+pad,y),(26+pad,y+(3 if dy==0 else -3)),
                        (20,19 if dy==0 else 17),(14-pad,y+(3 if dy==0 else -3))])
        a=round(pulse*4)
        fill('y2',[(16+a,13+a),(24-a,13+a),(20,17)])
        fill('y1',[(15,25),(25,25),(20,24-a)])
        box('y2',20,17,20,18+round((t*5)%4))
        for y in (7,25):
            rect('k',11,y-1,29,y+4)
            bevel('y',12,y,28,y+3)
    elif name=='GitJobRunning':
        for j in range(12):
            a=j*tau/12
            x,y=round(15.5+10*cos(a)),round(15.5+10*sin(a))
            f=(round(6*t)-j)%12
            col=('w','c0','c1','c2','c3','v1','v2','v3','v4','v4','v3','v2')[f]
            rect('v4',x-2,y-1,x+2,y+3)
            rect(col,x-2,y-2,x+2,y+1)
            dot('c0' if f<4 else 'v1',x-1,y-2)
        disk('v3',16,16,5)
        disk('v4',16,15,5)
        play(16,16,'n1')
    elif name=='GitJobPassed':
        for x,sign,col in [(10,-1,'v'),(21,1,'p')]:
            fill(col+'3',[(x-4,15),(x+4,15),(x+sign*3+4,29),(x+sign*3,26),(x+sign*3-4,29)])
            fill(col+'1',[(x-3,16),(x+3,16),(x+sign*3+3,27),(x+sign*3,24),(x+sign*3-3,27)])
            line(col+'0',[(x-2,20),(x+sign*3-2,25)])
        button('n',15,13,10)
        disk('n3',15,12,8)
        disk('n2',15,12,7)
        check(15,12)
        x=11+round(8*pulse)
        box('w',x-1,5,x,5)
        spark(26,5,high==2)
        spark(4,15,high!=2)
        if high:
            spark(22,20,high==2)
    elif name=='GitJobFailed':
        shake=round(1.2*sin(t*tau*3)*pulse)
        for k,dy,size in [('p4',2,13),('p2',1,13),('p1',0,13),('p0',0,12),('p3',0,10)]:
            fill(k,[(15,25-8*size//5+dy),(16,25-8*size//5+dy),
                    (16+size,24+dy),(14+size,25+dy),(17-size,25+dy),(15-size,24+dy)])
        for k,dy in [('k',1),('w',0)]:
            for sign in [-1,1]:
                line(k,[(12+shake,17+dy-sign*3),(19+shake,17+dy+sign*4)],3)
        box('y1',6,23,8,24)
        box('y2',23,23,25,24)
        box('y3',12,25,19,25)
        box('y2',13,25,18,25)
        spark(5,7,high==1)
        spark(25,6,high==2)
    elif name=='GitJobCancelled':
        # The diagonal slides across a former run indicator.
        button('p',16,16,12)
        disk('p4',16,15,9)
        disk('v4',16,16,8)
        play(15,16,'v1')
        line('v2',[(14,13),(17,15)])
        box('v0',13,13,13,17)
        line('v3',[(18,16),(14,19)])
        x=round(5*pulse)
        for k,h,z in [('k',2,6),('p2',1,5),('p1',0,4),('p0',-1,1)]:
            line(k,[(8,23+h),(24,7+h)],z)
        box('w',11+x,18-x,12+x,19-x)
        spark(6,6,beat>0)
        spark(26,23,beat<0)
    elif name=='GitRerun':
        for s,c in [(0,'c'),(1,'n')]:
            curve=[(5,14),(5,10),(10,5),(19,5),(23,9)]
            arrow=[(16,12),(26,12),(26,2)]
            def turn(point,h):
                x,y=point
                if s:x,y=31-x,29-y
                return (x,y+h)
            for dy,k in [(2,c+'4'),(1,c+'2'),(0,c+'1')]:
                line(k,[turn(v,dy)for v in curve],4)
                fill(k,[turn(v,dy)for v in arrow])
            line(c+'0',[turn(v,-1) for v in curve[:4]])
            x,y=turn((10+round(9*((t/2)%1)),4),0)
            box('w',x-1,y,x,y+1)
        disk('v3',15,16,6)
        disk('v4',15,15,6)
        play(15,16)
    elif name=='GitArtifact':
        # A sealed shipping carton with a code label.
        y=-high
        def panel(k,*points):
            fill(k,[(x,h+y) for x,h in points])
        panel('y4',(4,11),(16,6),(27,11),(27,24),(16,29),(4,24))
        panel('y3',(16,13),(27,11),(27,22),(16,28))
        panel('y2',(4,11),(16,13),(16,27),(4,22))
        panel('y1',(3,10),(15,5),(28,10),(16,16))
        panel('w',(3,10),(15,5),(16,6),(5,11))
        panel('v2',(8,12),(20,7),(23,8),(12,14),(12,21),(8,19))
        panel('v0',(8,12),(20,7),(23,8),(12,14))
        panel('p1',(8,8),(12,6),(23,12),(23,17),(20,18),(20,14))
        panel('p0',(8,8),(12,6),(23,12),(20,14))
        line('y1',[(16,16+y),(16,26+y)])
        panel('w',(17,20),(25,17),(25,22),(17,25))
        for j in (18,20,21,23):
            line('v4',[(j,21+y-(j-18)//3),(j,23+y-(j-18)//3)])
        spark(26,5,high==2)
        spark(4,17,beat>0)
    elif name=='GitDeploy':
        # A cloud lifts with the rocket's exhaust.
        for x,y,r in [(7,24,4),(12,23,5),(20,24,4),(25,25,3)]:
            disk('c3',x,y,r)
            disk('c1',x,y-1,r)
            disk('c0',x-1,y-2,r-1)
        box('c3',6,27,24,28)
        box('c1',6,25,24,26)
        y=-high
        for k,w,dy in [('y3',3,0),('y2',2,1),('y1',1,2)]:
            fill(k,[(16-w,17+y),(16+w,17+y),(16,25-dy+y+beat)])
        fill('p3',[(8,21+y),(8,16+y),(12,12+y),(19,12+y),(23,16+y),(23,21+y),
                   (19,18+y),(12,18+y)])
        fill('p1',[(8,20+y),(8,16+y),(12,12+y),(12,17+y)])
        fill('p1',[(19,17+y),(19,12+y),(23,16+y),(23,20+y)])
        rect('v3',12,9+y,19,19+y)
        rect('v0',12,7+y,19,17+y)
        box('w',12,9+y,15,15+y)
        box('v1',18,9+y,19,16+y)
        fill('p1',[(12,8+y),(15,4+y),(16,4+y),(19,8+y)])
        line('p0',[(12,8+y),(15,4+y)])
        disk('v4',16,12+y,2)
        disk('c2',16,12+y,1)
        dot('w',15,11+y)
        spark(6,10,beat>0)
        spark(25,7,high>0)
    else:
        raise ValueError(name)
    edge = art.getchannel('A').filter(ImageFilter.MaxFilter(3))
    out = Image.new('RGBA', art.size)
    out.paste(INK['k'], (0,0,32,32), edge)
    out.alpha_composite(art)
    return out
