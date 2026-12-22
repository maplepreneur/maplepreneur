"""Evie at home. Time in seconds, on a 32-cell grid."""
from math import sin, tau

from .critters import Sprite


ITEMS = [
    ('EvieNap', 'Evie · Blanket nap'),
    ('EvieBath', 'Evie · Bubble bath'),
    ('EvieBook', 'Evie · Story time'),
    ('EvieChef', 'Evie · Sous-chef'),
    ('EvieHeadphones', 'Evie · Lo-fi radio'),
    ('EvieBirthday', 'Evie · Birthday wish'),
]


def _face(s, t, x, y, *, look=0, expression='bright', ears=0, mouth='smile', tilt=0):
    """Shared honey curls, blaze and liver nose. Her right ear trails the head motion."""
    put = s.stamp
    put(x-8, y,
        '......yfwffy',
        '...ffyyfyyaaay',
        '..fyyaaaaaaayyf',
        '.fyaaaaaaaaaacaa',
        'yaaaaaaaaaaaaacca',
        'yaafyyyaaaayyyaca',
        'accaaaaaaaaccccdd',
        'ccaaaaaayfyaaacdd',
        'ccaaaaayfwwyaaadh',
        'dcaacaafwffyaacdh',
        'hdcacafwffffycdhh',
        'hddcafwffffffychh',
        'bhddcffyyyyyyyadh',
        '.bhddayyyyyaacdh',
        '...hddaaaaaaddh',
        '.....hhddddhh', edge=True)
    put(x-12, y+3+ears+tilt,
        '....yaa',
        '...fyac',
        '..fyacc',
        '.fyaccd',
        '.yacdcd',
        'fyacadh',
        'yaccdch',
        'yacdcdh',
        'fyacadh',
        'yacdcdh',
        'ccdacdh',
        'dcdach',
        'dcdhbh',
        '.dhbh',
        '..bh', edge=True)
    # A fine wave against her left cheek.
    put(x+6, y+2-tilt,
        'ay','cayf','daya','dcya','cayac','hday','dacy','dcya',
        'hday','hdcya','dcay','..ya','...c', edge=True)
    put(x+4, y+2-tilt,'aa','aa','ca','ac','cc','cc','dd','dh','dh','hd','hd')
    put(x-6, y+4+ears+tilt, 'yaa','aca','ca','d')
    put(x+4, y+3-tilt,'aa','cc','ac','cd','dc')
    # White bridge, pink-brown nose and a hint of tongue.
    put(x-5,y+7,
        '....fwf',
        '...fwfff',
        '..fwffffy',
        '.fwdsddhyf',
        '.ffhbhbhhf',
        '.ffyhhhyyf',
        '..yfybyfy',
        '...ybbby')
    if mouth == 'pant':
        put(x-3,y+12,'byybyyb','.bbbbb','..spp','..prr')
    elif mouth == 'smile':
        put(x-3,y+12,'yyhbhyy','bbyyybb','..bbb')
    elif mouth == 'o':
        put(x-2,y+12,'fybyf','ybbby','.brb.')
    elif mouth == 'lick':
        put(x-4,y+10,'..dssdh','.shbhbh','sphhhh','ppbyybb','.rbbb')
    else:
        put(x-2,y+12,'fyhyf','ybbby')
    for i,xx in enumerate((x-6,x+2)):
        yy = y+6+(tilt if not i else -tilt)
        if expression == 'sleep' or (expression != 'joy' and (.85<t<.98 or 3.31<t<3.46)):
            put(xx,yy,'yaaa','baab','hbbh','ahha')
        elif expression == 'joy':
            put(xx,yy,'.hh.','hbbh','baaab')
        else:
            put(xx,yy, '.hbh','hwkb','bkkb','.hb.')
            if look == 1:
                put(xx,yy+1,'bwkk','bhkk')
            if look == -1:
                put(xx,yy+1,'kkwb','kkhb')


def _nap(s,t):
    put=s.stamp
    # Tucked under a lavender star quilt.
    breath=round(.58*sin(tau*t/4))
    twitch=int(2.05<t<2.31 or 2.5<t<2.68)
    _face(s,t,16,7+breath,expression='sleep',ears=-twitch,mouth='quiet')
    put(3,21,
        '..wlllllllllllllllllll',
        '.llvvvvvvvvvvvvvvvvvvvuu',
        'lvvvvvvvvuvvvvvvvvvvuuuumm',
        'vvvvulvvuuuvvvvlvvuuvvvumm',
        'uvvvlllvuuvvvvllluuvvvvumm',
        '.uuuvluuuuuuuuulvuuuuuumm',
        '..uuuummuuuuummmmmmmummm',
        '...mmmmmmmmmmmmmmmmmmmm',edge=True)
    # Paws tucked around the muzzle.
    for x in (8,19):
        put(x,20,'.fyya','fyyaac','yacacd','cdcdhd',edge=True)
    put(12,20,'yfyyhyfy','yybbbyyy','.ayyyy')
    put(6,24,'..i','.iwi','..i')
    put(16,24,'..i','.iwi','..i')
    for i in (0,1):
        a=(t/2+i/2+.25)%1
        if a<.76:
            x,y=22+round(6*a),7-round(7*a)
            if .14<a<.61:
                put(x,y,'wwww','..l','.v','vvvv',edge=True)
            else:
                put(x,y,'lll','.v','vvv',edge=True)


def _bath(s,t):
    put=s.stamp
    bob=round(.64*sin(tau*t/2))
    _face(s,t,16,6+bob,expression='joy' if 1.48<t<2.24 else 'bright',
          look=-1 if t<1.48 or t>3.35 else 1,mouth='pant')
    # Suds on top of her head and a bubble rising from the bath.
    put(10,3+bob,
        '..ww',
        '.wwwii.ww',
        'wwweiiwwwi',
        '.eeiiieeii', edge=True)
    for i in range(2):
        a=(t/4+i*.5+.27)%1
        x=(3 if not i else 25)+round(sin(tau*a))
        y=10-round(9*a)
        if a<.68:
            put(x,y,'.ww.','wwii','wiin','.in.',edge=True)
        elif a<.82:
            put(x,y,'.i','w.e','.i')
    put(4,23,
        'wwwwwwwwwwwwwwwwwwwwwwww',
        'ewiiiiiiiiiiiiiiiiiiiiin',
        '.wiiiiiiiiiiiiiiiiiiiin',
        '.eiiiiiiiiiiiiiiiiinnnn',
        '..iiiiiiiiiiiiinnnnnnn',
        '...nnnnnnnnnnnnnnnnnn',edge=True)
    put(2,20,
        '....ww.............ww',
        'ww.wwww..www..www.wweew..ww',
        'wwwwweewwwewwweewwweiiwwwwii',
        'weeiiiiiieeiiiiiiieeiiieeiin',
        '.nnnnnnnnnnnnnnnnnnnnnnnnn',edge=True)
    # A duck drifts towards her as her eyes track it.
    x=4+round(1.5-1.5*sin(t*tau/4+.8))
    put(x,18-bob, '....wyy','...wyyky','....ayyydc','yy.yyyy','fyyyyyya','.ayyyac',edge=True)
    if 1.35<t<1.75 or 3.53<t<3.92:
        put(21,18,'.w','www','.w')


def _book(s,t):
    put=s.stamp
    leaf=2.04<t<2.94
    look=-1 if t<1 or t>2.6 else 1
    _face(s,t,16,3+int(1.15<t<1.72 or 3.2<t<3.6),
          look=look,ears=-int(leaf),mouth='quiet')
    # Round frames over the eyes as she reads.
    for x in (8,16):
        put(x,8+int(1.15<t<1.72 or 3.2<t<3.6),
            '.bbbbb','b....wb','b.....b','b.....b','b.....b','.b...b','..bbb')
    put(14,10+int(1.15<t<1.72 or 3.2<t<3.6),'bbb')
    put(4,17,
        '.wwwwww..........wwwwww',
        '.wswwwwwww....wwwwwwwww',
        'ppppppwwwww..wwwwwpppppp',
        'psppppppwwwwwwwwppppprrr',
        'psppppppppwwwwppppprrrrr',
        'pspppppppprrrrppprrrrrrr',
        'psppppppprrhhrrprryrrrrr',
        'prpppppprrrhhrrryyyrrrrr',
        'rrprrrrrrrrhhrrrrryrrrrr',
        'hrrrrrrrrrrhhrrrrrrrrrrh',
        '...hhhrrrrrhhrrrrrhhh',
        '......hhhhhbbhhhhh',
        '..........hhhh',edge=True)
    put(9,21,'..w','.www','..w')
    put(18,22,'..f','.fff','..f')
    if leaf:
        # Page lifts from the right and folds back across the spine.
        idx=int((t-2.04)/.18)
        x,shape=[
            (17,['......ww','...wwwff','.wwfffff','wffffyyy','fffyy','yy']),
            (16,['....ww','...wwf','..wwff','.wwfff','wwffyy','wfffy','ffyy','yy']),
            (15,['w','ww','ww','wf','wf','wf','fy','fy','y']),
            (10,['ww','fww','ffww','fffww','yfffww','.yfffw','..yyff','....yy']),
            (7,['ww','ffwww','fffffww','yyyffffw','...yyfff','......yy'])][min(4,idx)]
        put(x,22-len(shape),*shape,edge=True)
    for i,x in enumerate((3,24)):
        y=21-int(i and leaf)
        put(x,y,'.fyy','fyaac','yacac','.dhd',edge=True)
    put(15,27,'ii','ii','i.')


def _chef(s,t):
    put=s.stamp
    phase=t*tau/2
    stir=round(2*sin(phase))
    _face(s,t,16,7,look=1 if stir>=0 else -1,
          expression='joy' if 2.4<t<3.26 else 'bright',
          mouth='lick' if 2.51<t<3.11 else 'smile')
    # The toque is drawn in three puffs with a folded band.
    put(7,2,
        '......wwwwww',
        '..wwwwwwwwwwweww',
        '.wwwwwwwwwwwwweew',
        'wwwwwwwwwwwwwwwwee',
        'wwwwwewwwwewwwween',
        '.eeewewwweewweeenn',
        '...wwwwwwwwweeenn',
        '...ewwwwwwweeeen',
        '...eeeeeeeeennnn',edge=True)
    # A wooden spoon, its handle following the stirring arc.
    for j in range(9):
        x=17+round(j*.92)+stir
        put(x,24-j,'kyak')
    put(23+stir,12,'.fyya','fyaac','fydac','ayacc','yacc',edge=True)
    put(4,21,
        '..ffffwwwwwwwwwwwwyfff',
        '.wwyyyyyfffffyyyyyyaayw',
        'wwiiiiiiiiiiiiiiiiiiiinn',
        'wiiiiiiiiiiiiiiiiiinnnnn',
        '.iwiiiiiiiiiiiiiiinnnnn',
        '..iwiiiiiiiiiiinnnnnnn',
        '...iiiiiiiiiinnnnnnnn',
        '.....innnnnnnnnnnnn',
        '......gggggggggggg',edge=True)
    put(10+stir,21,'..yyfwwwwyy','yywffyyayfya')
    if .2<t<.5 or 2.2<t<2.5:
        put(11,19,'w.fw','.fy')
    put(15+stir,22,'...dca','...ahh')
    put(4,20,'.fyy','fyaac','yacac','.dhd',edge=True)
    put(21+stir,18+round(sin(phase+1)),'.fyy','fyaac','yacac','.dhd',edge=True)


def _headphones(s,t):
    put=s.stamp
    # Four beats and two smaller counter-swings of the ears.
    nod=int((t+.04)%1<.21)
    lean=round(sin(t*tau/2))
    x=16+lean
    y=5+nod
    _face(s,t,x,y,expression='joy' if t<1.6 or t>3.17 else 'bright',
          ears=int(.15<t%1<.37),tilt=lean,mouth='pant')
    put(x-11,y-3,
        '.......lllllllv',
        '....lllvvvvvvvvvuu',
        '...lvvuuummmmmuuuuuu',
        '..lvum..........mmuum',
        '.lvum.............mum',
        '.vum...............muu',
        'lvu.................uu',
        'luu.................umu',
        'uu...................um',
        'uu...................um',
        'um...................um')
    for i,hx in enumerate((x-13,x+7)):
        # Soft cushions with a glint on their upper edge.
        rows=['..llv','.lvvuu','lvvvum','lvvuum','vvuuum','vuummm','uummmm','.ummm','..mm']
        if i:rows=[r.ljust(6,'.')[::-1] for r in rows]
        put(hx,y+6-i*lean,*rows,edge=True)
        put(hx+2,y+8-i*lean,'ii','ii','ii')
    # Early and late eighth notes float past each ear.
    for i in range(2):
        pos=(t/2+.44*i+.12)%1
        if pos<.69:
            xx=(2 if i==0 else 26)+int(pos>.4)
            yy=6-round(pos*6)
            put(xx,yy,'.ii' if not i else '.pp','.i.' if not i else '.p.',
                'ii' if not i else 'pp','ii' if not i else 'pp',edge=True)
    # A short audio spectrum grows with the beat of the music.
    heights=[1,2,4,3,5,2,3,1,2]
    for i,h in enumerate(heights):
        a=max(1,h+round(sin(t*tau+i)*1.35))
        put(7+i*2,29-a,*(['i' if i%2 else 'p']*a),edge=True)


def _birthday(s,t):
    put=s.stamp
    puff=1.51<t<2.31
    _face(s,t,16,6+int(puff),mouth='o' if puff else 'pant',
          expression='joy' if 2.34<t<3.71 else 'bright',look=1,ears=-int(2.39<t<2.67))
    # A tilted striped party hat and its bouncy pompom.
    put(4,3,
        '...p',
        '...pp',
        '...yyy',
        '..fffpp',
        '..ppprrr',
        '.yyyyrrrrr',
        'fffrrrrrrr',
        'ssspppppppr',edge=True)
    put(6,2,'yy','yw',edge=True)
    put(6,21,
        '.wwwwwwwwwwwwwwwwww',
        'wwwwwwwwwwwwwwwwwfff',
        'ffwffffwwffwwffwwffy',
        'yfwyffyffyffyffyffyy',
        'ayyyyyyyyyyyyyyyyyya',
        'cpppppppppppppppprrc',
        'cyyyyyyyyyyyyyyyyyac',
        'hddddddddddddddddddh',edge=True)
    put(4,28,'llvvvvvvvvvvvvvvvvvvvvvu','.uuuuuuuuuuuuuuuuuuuuum',edge=True)
    for i,x in enumerate((9,15,24)):
        put(x,21,'pp' if i!=1 else 'vv','rr' if i!=1 else 'uu')
    put(23,18,'iv','vv','iv','vv','iv',edge=True)
    if t<1.93 or t>3.63:
        if puff:
            put(23,16,'..ya','.ayy','yy',edge=True)
        else:
            dx=int(sin(t*tau*3)>0)
            put(22,14+int(t>3.63 and t<3.85),'..a' if dx else '.a','.yy','ywwa','.ya',edge=True)
    else:
        y=16-int((t-1.93)*4)
        if t<3:
            put(24+int((t-1.93)*4),y,'.l','l','.l')
    for i in range(6):
        p=(t/2+.17*i+.22)%1
        if p<.8:
            x=(3 if i%2 else 27)+round(1.7*sin(i+p*tau))
            y=2+round(p*10)
            colour=['v','p','i','y'][i%4]
            put(x,y,colour,'.'+colour if i%2 else colour)


def draw(name, seconds):
    sprites={'EvieNap':_nap, 'EvieBath':_bath, 'EvieBook':_book, 'EvieChef':_chef,
             'EvieHeadphones':_headphones, 'EvieBirthday':_birthday}
    s=Sprite()
    sprites[name](s,seconds%4)
    return s.im
