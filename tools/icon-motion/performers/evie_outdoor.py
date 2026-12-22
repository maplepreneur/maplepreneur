"""Evie's outdoor adventures. Discrete poses drawn at native resolution."""
from math import cos, sin, tau
from .critters import Sprite, INK

ITEMS = [('EvieFetch', 'Evie · Fetch'), ('EvieZoomies', 'Evie · Zoomies'),
         ('EvieCanoe', 'Evie · Canoe ride'), ('EvieSnow', 'Evie · First snow'),
         ('EvieHockey', 'Evie · Hockey night'), ('EvieButterfly', 'Evie · Butterfly chase')]

# Additional material colours for tennis felt, skate equipment and enamel paint.
_BLUES = {'j': '#2052C2', 'z': '#1D3277', 'q': '#599AFF', 'o': '#A9DC76',
          'u': '#6AAA52', 't': '#943051'}
_PALETTE = {**INK, **{k: (*bytes.fromhex(s[1:]), 255) for k, s in _BLUES.items()}}


class Dog(Sprite):
    def stamp(self, x, y, *rows, edge=True):
        cells = [(x+i, y+j, _PALETTE[p]) for j, row in enumerate(rows)
                 for i, p in enumerate(row) if p != '.']
        if edge:
            for u, v, _ in cells:
                for a, b in ((u-1,v),(u+1,v),(u,v-1),(u,v+1)):
                    self.px[a,b] = INK['k']
        for u,v,colour in cells:
            self.px[u,v] = colour

    def paint(self, x, y, *rows):
        self.stamp(x, y, *rows, edge=False)


def _blink(t):
    return .76 <= t < .86 or 3.21 <= t < 3.34


def _portrait(s, top, t, lift=0, gaze=0, pant=False, eyes_closed=False):
    """Evie has one floppy ear, on the viewer's left when facing us."""
    put, p = s.stamp, s.paint
    put(6, top,
        '......ffwwfyy',
        '....fyffyyaaayf',
        '..yfyyyaaaaaaayff',
        '.fyaaaaaaaaaacccyy',
        'fyaaaaaaaaaaaacccay',
        'yaaaaaaaaaaaaaaccac',
        'caayyyyaaaaaayyyaac',
        'dcaaccaaaaaaacccacd',
        'dcaacaaaaaaaacccadh',
        'hccaaaaayffyaccccdh',
        'hccaaaayfwwfyacccdh',
        'hdccaayfwwfffyacddh',
        'hdccayfwffffffyacdh',
        'hddcyfwfffffffycdhh',
        'hhddcyfffffffyyadhh',
        'bhddcayyyyyyyyaadhh',
        '.bhhddaayyyyacdhhb',
        '..bbhhdcaaaacdhhhb')
    put(2,top+3-lift,
        '.....ya','....fyac','...fyaac','..fyaccd','..yaccdh','.fyacadh',
        '.facdadh','.yacdcdh','fyacacdh','yyadach','facdacd','yacadhd',
        'ycdcadh','acdacdh','cdacdh','dcdhbh','.dhb.h')
    # Loose golden curls on her left cheek follow the skull, not the ear lift.
    # A thin light strand turns back at the jaw, with a wisp below.
    p(22,top+3,
        'yfk','ayyk','cayfk','cafyk','dyack','cfyck','dayyk',
        'hcafyk','hdayck','ddyck','cayfk','cafyk','dayak',
        'hcaaak','hcykck','bakkk','dk','k')
    p(9,top+4-lift,'aa','ac','c')
    p(10,top+9-lift,'ac','cc','ca','da')
    for x, y in ((9,top+8),(18,top+7)):
        if eyes_closed or _blink(t):
            p(x,y,'aaaaa','ahhha','hbbbh','.....')
        else:
            p(x,y,'.hbbh','hwkkb','bkkkb','.hbh.')
            if gaze:
                p(x,y,'whwkb','wbkkb','fhbh.') if gaze > 0 else p(x,y,'bwkkb','bkkkh','hbhhf')
    p(10,top+11,
      '....fwwff','..fwfffyyf','.fwdssddhy','.ffhbhbhhf',
      '.fffhhhhhfy','..fyfhbfyy','...ybhbby')
    if pant:
        put(14,top+17,'bpspb','.prr','.rr' if sin(t*tau)>0 else '')
        p(14,top+16,'bbbbb')


def _ball(s, x, y, twirl):
    rows = (('..yoo','.wwooow','woyooow','owoyoou','oowyoou','.oowwu','..uuu'),
            ('..yoo','.yowwoo','wyooowu','wooyoow','ooyooou','.owwou','..uuu'),
            ('..yoo','.yyooow','wyooowu','oooowou','owwwouu','.oooou','..uuu'))
    s.stamp(x,y,*rows[twirl % 3])


def _fetch(s,t):
    # She tosses the ball, crouches to catch it, then holds it out in both paws.
    a=t*tau/4
    u=(t-1.38)/1.02
    toss=0<u<1
    arc=4*u*(1-u) if toss else 0
    drop=int(1.26<=t<1.43 or 2.37<=t<2.57)
    reach=round(2*arc)
    y=4+drop+reach
    s.stamp(9,19,'yaccffwwfyyaac','acdfwwfffyyccd','cdhfwfffyyddhh',
            'chhfffyfyydhhb','bhhrprrrrhhbb','bbbrpsprrbbbh','hhcyyyyyyaahh','hcyyyyyyyaahh')
    _portrait(s,y,t,int(.65<arc or .13<t<.45),eyes_closed=bool(drop))
    s.paint(13,y+16,'bhhhbb','hbpprb','.brrb')
    for x in (6,20):
        s.stamp(x,23+reach-int(.42<t<.73),'.ffy','fyyac','fyayac','acacdh','chdhd')
    _ball(s,12+round(sin(u*tau)) if toss else 12,21-round(18*arc)+drop,int(6*u) if toss else 0)
    if .08<t<.52 or 2.54<t<2.9:
        s.paint(5,3,'.y','ywy','.y')
        s.paint(25,2,'.o','owo','.o')


def _snow(s,t):
    bob=round(.65*sin(t*tau/2))
    catch=2.31<t<2.88
    s.stamp(7,22,'yadcffwwfyyyaacch','cadfwwffffffyaadh','hpppsppprrrrpppph',
            '.rtttttrrrrrrrrt','.prrrppppprrrrt','..ppppppprrrrt','....rrttrrrrt')
    _portrait(s,6+bob,t,lift=int(catch),eyes_closed=catch,pant=True)
    # Ribbed toque and a tuft of wool.
    y=2+bob
    s.stamp(6, y+2,'.......sspp','.....sppppppp','...sppppprrrrpr','..sppppppprrrrpr',
            '.spppprpprprrrrpr','ppprprpprprprrrrprr','rprprpprprprrrrrrrr')
    s.stamp(6, y+7,'ssppppppppppppprrrr','prprprprprprprprprt','rrrrrrrrrrttttttttt')
    s.stamp(13, max(2,y-1),'.wfw','wwfff','wffyf','.fyf')
    s.paint(13, y+5,'..w','.www','wwwww','.www','..w')
    if catch:
        s.paint(14,23+bob,'bpppb','bsspb','.bpb')
    for i in range(7):
        x=(3,7,26,28,2,23,28)[i]+round(sin(t*tau/4+i))
        y=2+int((7*t+i*9)%28)
        if (x<7 or x>24) and (y<10 or y>24):
            if i%2:s.paint(x-1,y-1,'.w','wiw','.i')
            else:s.paint(x,y,'w')
    if t<1.5:
        x=26-round(2*t)
        y=2+round(t*8.6)
        s.paint(x-1,y-1,'.w','wiw','.i')
    if 1.5<=t<=2.58:
        x=19+round(4*cos((t-1.5)*2.7))
        y=2+round(t*8.65)
        s.paint(x-1,y-1,'.w','wiw','.i')
    if 2.58<t<2.94:
        s.paint(12,24,'w')
        s.paint(20,23,'i')


def _helmet(s, y):
    s.stamp(5,y,
        '.......iwwiiqq',
        '.....iiqqqqqqqj',
        '...iqqqqjjjjjjjjj',
        '..iqqjjjjjjjjjjjzz',
        '.iqjjjjjjjjjjjjjjzz',
        'iqjjjjjjjjjjjjjjjjzz',
        'zjjzzzzzzzzzzzzzzzjjz',
        'zjz...............zjz',
        'zzz...............zzz')
    s.paint(13,y+1,'...w','.w.w.w','.wwwww','wwwwwww','..www','...w')
    s.paint(7,y+5,'kk.k')
    s.paint(20,y+5,'k.kk')


def _hockey(s,t):
    phase=cos(t*tau/2)
    shove=round(phase)
    s.stamp(8,17,'qqqqqqqqqqjjj','qqqqqjjjjjjjzzj','qjjjjjjjjjjjzzjj',
            'jjjjjjjjjjjzzzzj','jjjjjjjjjjzzzjjj','jjjjjjjjjjjjjzzj',
            'zzzzzzzzzzzzzzzz','wwwwwiiiiiiiiiii','jjjjjjjzzzzzzzz')
    y=4+int(abs(phase)>.8)
    _portrait(s,y,t,lift=int(abs(phase)<.3),gaze=shove)
    _helmet(s,2)
    s.paint(12,21,'jjjjjjjj','jjjjjjjj','jjjjjjjj','jzzzzzzj')
    s.paint(14,21,'..w','.www','wwwww','..w')
    # One taped stick and a black puck slide from side to side.
    handle=3+shove
    for i in range(17):
        x=handle+i//2
        s.stamp(x,10+i,'yw' if i<4 else 'ac')
    for i in range(17):
        s.paint(handle+i//2,10+i,'yw' if i<4 else 'ac')
    bx=handle+8
    s.stamp(bx,26,'xgggxggxg','.xxgxgxgx')
    s.stamp(handle,16,'.qjj','iqjjz','wwwwz','jjzz')
    s.stamp(bx-4,21,'.qjj','iqjjz','wwwwz','jjzz')
    # The puck coasts a little beyond the blade after contact.
    puck=22+round(3*cos(t*tau/2-.32))
    s.stamp(puck,27,'.nngg','gxxxx','xxxxx')
    if 0.08<t%2<.44:
        glide=round((t%2)*6)
        s.paint(18-glide,29,'iwi')
        s.paint(15-glide,28,'i')
    if 1.06<t%2<1.47:
        s.paint(26+round((t%2-1)*6),26,'.w','ii')
    if 2.20<t<2.67:
        x=8+round((t-2.2)*12)
        s.paint(x,4,'.i','iwi','.i')
    s.paint(3,28,'iiii' if shove>0 else '.ii')
    s.paint(27,27,'..i' if shove>0 else '.iii')


def _small(s,x,y,t,ear=0,look=0):
    # Sitting pose. Upper paws and the canoe rim are drawn later.
    s.stamp(x,y,'......ffyy','....ffyyyayf','..yfyyyaaaacyy','.fyaaaaaaaaaccc',
            '.yyaaaaaayaaccd','yyaayyaaaaayacd','caaaaaayyyaacdd',
            'dcaacaayfwfyacdh','dcaacayfwwffyacd','hccaayfwwffyyadh',
            'hdcaayfffyyyaadh','hhccaayyyyyadhh','.hddccaaaacdhh',
            '..bhhcccdddhhb','...bhhhhbbbbb')
    s.stamp(x-2,y+3-ear,'...ya','..fyac','.fyacc','.yacad','fyaccd','yaccdh',
            'yacdcd','yadacd','cdacdh','dcdadh','dchdh','.dhh')
    # The close-fitting cheek curls stay fixed while the right ear perks up.
    s.paint(x+13,y+3,'ayk','cayk','dayk','dyak','cayfk','hdyak',
            'hcyk','hdayk','cayk','dyk','ck')
    s.paint(x+3,y+4-ear,'aa','ca')
    for u in (3,10):
        if _blink(t):s.paint(x+u,y+6,'hhh','bbb')
        else:s.paint(x+u,y+6,'.bb','bwkk','bhhb')
    s.paint(x+6,y+8,'..wff','fyssdh','ffhbhh','.fbbf','.bppb','..rr')


def _canoe(s,t):
    a=t*tau/4
    bob=round(.72*sin(2*a))
    y=18+bob
    s.stamp(6,y-5,'..ppyppppppprrr','psppprrrrprrrtrrrr','prrppppppprrrrrtrr',
            'rrrpprprrprrrrtrrt','trprppppprrrrrtrtt','tttrrrrrrrrrrrrrtt')
    _small(s,7,3+bob,t,ear=int(cos(3*a)>.75))
    # Canoe gunwale, planking and hull stripe.
    s.stamp(2,y-1,
        'y.........................fy',
        'pyf.....................fyp',
        '.psfffffyyyyyyyyyyyyyyyysp',
        '..psppppppppppppppppppprr',
        '...rrpppppppppppppprrrrt',
        '....trrrrrrrrrrrrrrrrtt',
        '......ttttttttttttttt')
    for x in (9,17):s.stamp(x,y-1,'fyya','fayc','acdh')
    # Blade swings in an arc. A small ripple marks each catch.
    rock=round(2*sin(2*a))
    for i in range(11):
        x=25-round(i*(.6+rock*.14))
        s.stamp(x,y-5+i,'fy')
    for i in range(11):
        x=25-round(i*(.6+rock*.14))
        s.paint(x,y-5+i,'fy')
    s.stamp(24,y-5,'wya')
    end=19-round(rock*1.4)
    s.stamp(end-2,y+4,'..ya','.yya','fyac','yacc','accd')
    s.paint(3+round(cos(2*a)),y+7,'iiiwiii')
    s.paint(9,y+9,'..iiiiiii')
    s.paint(24,y+7,'iwiii')
    if rock==2:s.paint(end+3,y+7,'w.i','.ii')

def _profile(s,x,y,t,wind=0,surprise=False):
    # In right-facing profile only her right ear is visible. It lifts on each bound.
    s.stamp(x,y,
        '....fwwyy','..fyyffyyya','.fyyyaaaaaaa','fyyaaaaaaaayc',
        'yyaaaaaaayaaac','caacaaaaaacaaac','dcaaaaaayfyyffy',
        'hcaaaaaayfwwwfffc','hcaccaayfwffffyyd','hdcaacyffffyyyydh',
        'hddcccaayyyaahhh','.hddcccaayhhbb','..hhhhhccccdd')
    if _blink(t) and not surprise:s.paint(x+9,y+4,'aaa','bhhb','ccc')
    else:s.paint(x+9,y+4,'.bb','bwkk','bhkb')
    s.paint(x+14,y+6,'sdh','hbb','bh')
    s.paint(x+11,y+9,'hbbbh','bhhb')
    if not surprise:s.stamp(x+12,y+10,'bpp','.pr')
    if wind==2:
        s.stamp(x-6,y+4,'..yffyyyffyy','fyyaaayaaaaca','.ydcyacyaacd','.cdacdacacd','..daycdcdh','...bhdhh')
    elif wind:
        s.stamp(x-4,y+4,'......yyfy','...fyyyaaac','fyyaaccaycd','yacaydacdhd','cdcycadchh',
                '.dcdcdchh','.hhdchbh','..bhh')
    else:
        s.stamp(x-1,y+4,'...yyff','..fyyaac','.fyaaydc','fyaccyac','yaaaycdh',
                'yacdacdh','acyacdh','cdaydhh','dcdahh','.dhhb','.bb')
    s.paint(x+5,y+4,'ya','ac','cc')


def _zoomies(s,t):
    a=6*t*tau/4
    # Extended, landing, folded legs and push-off.
    frame=int(8*(t*1.5)%8)
    lift=round(1+cos(a))
    y=17-lift
    s.stamp(3,y-4+round(sin(a)),'fya','ffac','.yacd','..dyac','..cdcah','...hdhd')
    s.stamp(7,y,'.fyyyyaaaacccdfy','fyaaccccacccfffy','yacccddddhfywffc','acddddhdhfwwwffy',
            'ccdddhdhfywffyy','cddhhhhhffyyya','dhdhh....hhdb')
    back=[('.....ac','....ccd','fyacdh','ycd'),('...ac','..dcd','.ccd','yacd'),
          ('ac','acc','.acd','..cy','..yy'),('aca','.aac','..acy','...yya'),
          ('ac','cac','.aca','..cyy'),('ac','acc','acc','acyy'),('..ac','..ad','.ac','yac'),('....ac','...dc','.cdc','yad')]
    bx=[2,4,8,9,9,8,5,3][frame]
    # Light catches her far paw at the beginning of the stride.
    s.stamp(12,y+4,'cc','dd','hd','hfy')
    s.stamp(bx,y+5,*back[frame])
    lead=[('ac....fy','.ycdayac','..dddc'),('ac...','ac..','acyfy','.aac'),('ac','ac','ac','yya','fya'),
          ('..ac','.ac','ac','fy'),('..ac','.ac','ac','fy'),('ac','ac','fya'),('ac','.ac','..fy'),('ac....y','.acaayac','..dcd')]
    s.stamp([18,18,17,15,14,17,18,18][frame],y+5,*lead[frame])
    s.stamp(14,y+2,'ppprrrr','.prrrr','..rr')
    _profile(s,12,y-10,t,wind=1+int(cos(a)>.1))
    s.paint(2,y-6,'iii' if frame%2 else 'iwii')
    s.paint(3,26,'yii' if frame>3 else 'iiiiy')
    s.paint(8,28,'..i' if frame>4 else 'iw')
    s.paint(18,27,'iiiwiii' if lift else 'iiii')


def _butterfly(s,t):
    a=t*tau/4
    close=1.4<t<2.4
    y=9-int(close)
    # Upright pose with one paw raised toward the visitor.
    s.stamp(6,18,'.yaaaaccyyff','fyyaaccyfwffy','yaaccayfwwfffy','yacdcayffffyyy','cacdcayfffyycd',
            'dcadcdyfyyacdh','ddaccdcyyacddh','hcccddhhdahhd','dhdddhhdcahhd','hhddyaccycyyac')
    s.stamp(3,21+round(sin(4*a)),'yy','fac','cacd','dadc','dhcd','.dhh')
    s.stamp(9,26,'fyaac','yyaycd','cacadh')
    s.stamp(17,26,'fyya','yacdc','acdhh')
    s.stamp(18,22-2*int(close),'....fya','..fyyyc','ayacdh','cdhhd')
    s.stamp(11,18,'ppppprrr','.prrprr','...rrr')
    _profile(s,6,y,t,surprise=True)
    # Independent wing beats slow briefly as the butterfly alights.
    b=round(3*cos(a))
    x=23+b
    h=round(9-3*cos(a))
    if sin(6*a+.9)>.1:
        s.stamp(x-3,h-2,'pl...lp','rpv.vpr','.prkrp','.pvkvp','..r.r')
    else:
        s.stamp(x-1,h-3,'p.p','l.v','rkr','vkr','r.r')
    if close:s.paint(24,17,'.w','wiw','.w')


def draw(name,seconds):
    dog=Dog()
    actions=(_fetch,_zoomies,_canoe,_snow,_hockey,_butterfly)
    actions[[n for n,_ in ITEMS].index(name)](dog,seconds%4)
    return dog.im
