"""Two mischievous regulars at the lake. Time is in seconds."""
from PIL import Image

ITEMS = [('EvieDeploy', 'Evie ships code'), ('RaccoonSnack', 'Midnight snack')]

# The same honey, plum and coral ramps carry through both scenes.
COLORS = {
    'k': '#1B1524', 'w': '#FFF7D9', 'f': '#FFE2A9', 'y': '#FFD584',
    'a': '#F3AD5C', 'c': '#DC8E4D', 'd': '#BB683D', 'h': '#873E3F',
    'b': '#452239', 'p': '#FF6188', 'r': '#DC436D', 's': '#FFAF94',
    'v': '#AB9DF2', 'l': '#DBC3FF', 'u': '#8164C4', 'm': '#563976',
    't': '#3D2A5D', 'i': '#78DCE8', 'e': '#CAD7EC', 'n': '#92A2C9',
    'g': '#66719F', 'x': '#3F4168', 'o': '#272039',
}
INK = {k: (*bytes.fromhex(v[1:]), 255) for k, v in COLORS.items()}


class Sprite:
    def __init__(self):
        self.im = Image.new('RGBA', (32, 32))
        self.px = self.im.load()

    def stamp(self, x, y, *rows, edge=False):
        pixels = [(x + i, y + j, INK[c]) for j, row in enumerate(rows)
                  for i, c in enumerate(row) if c != '.']
        if edge:
            for u, v, _ in pixels:
                for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                    self.px[u + dx, v + dy] = INK['k']
        for u, v, c in pixels:
            self.px[u, v] = c


# Evie faces us. The hair at screen right follows her cheek, with
# finer, loose sunlit ends. Only her right ear has its own movement.
CURLS = ('ya','ayf','cafy','caya','dayac','cdayc','dcyac','dcaya',
         'hcay','dcya','hdcya','cdyac','dacy','..ay','..cay','...c')


def _evie(s, t):
    put = s.stamp
    # Two short bursts of typing, then a delighted look up from the screen.
    beats = (0.32, 0.57, 0.80, 1.30, 1.53, 1.76, 2.0)
    typing = next((i for i, at in enumerate(beats) if 0 <= t-at < .12), None)
    peek = 2.15 <= t < 3.62
    rise = -1 if peek else int(typing is not None)
    wag = int(2.18 <= t < 2.48 or 2.72 <= t < 2.94)
    put(6, 3 + rise,
        '......yyfwffyy',
        '....ffyffyfaaayff',
        '..fyffyyaaaaaaaffy',
        '.fyyaaaaaaaaaaccayy',
        'fyaaaaaaaaaaaaaccay',
        'yaaaaaaaaaaaaaaaccac',
        'yaaaaaaaaaaaayyyaccc',
        'caayyyyaaaaaacccacdd',
        'dcaaccaaaaaaacccacdh',
        'dcaaaaaaayffyaccacdh',
        'hccaaaaayfwwfyacccdh',
        'hcccaaayfwwfffyacddh',
        'hdccacyfwfffffyycddh',
        'hddccyfwfffffffycdhh',
        'hhddcyfffffffyyadbh',
        'bhddcayyyyyyyyaadhh',
        '.bhhddaayyyyacdhhb',
        '..bbhhdcaaaacdhhhb', edge=True)
    # Her right ear trails the head and lifts slightly during the double perk.
    fall = rise if peek else 0
    put(2, 7+fall-wag,
        '.....ya',
        '....fyac',
        '...fyaac',
        '..fyaccd',
        '..yaccdh',
        '.fyacadh',
        '.facdadh',
        '.yacdcdh',
        'fyacacdh',
        'yyadach',
        'facdacd',
        'yacadhd',
        'ycdcadh',
        'acdacdh',
        'cdacdh',
        'dcdhbh',
        '.dhb.h', edge=True)
    put(23, 6+rise, *CURLS, edge=True)
    put(21, 6+rise, "aa","aca","acc","cc","cc","cd","dc","dc","hc","hd","hd","hd")
    put(9,8+fall-wag,"ac","cc","d")
    put(21,7+rise,"ca","cc","d")
    put(10,14+fall-wag,"cc","ac","cd","da")
    put(21,14+rise,"cd","ac","da")
    # Cream blaze and liver-coloured nose.
    put(11, 12+rise,
        '....fwf',
        '...fwwwff',
        '..fwfffyyf',
        '.fwdssddhy',
        '.ffhbhbhhf',
        '.fffhhhhhfy',
        '..fyfhbfyy',
        '...ybrrby')
    if peek:
        put(14, 17+rise,'bbbbrb','bsppb','.prr')
    for x, y in ((9,11), (18,10)):
        y += rise
        if .97 <= t < 1.1 or 3.60 <= t < 3.72:
            put(x,y,'accca','caaac','hbbbh','ahhha')
        elif 2.41 <= t < 2.92:
            put(x,y,'ahhha','hbbbh','b...b')
        else:
            put(x,y,'.hbbh','hwkkb','bkkkb','.hbh.')
            if peek:
                put(x,y+1,'bkkwb','bkkkb')
    # Paws on either side of the display.
    for j,x in enumerate((3,23)):
        y = 23 - int(typing is not None and typing % 2 == j)
        put(x,y, '.fyya','fyyaac','fayacd','accdhd',edge=True)
        if y == 22:
            put(1 if j==0 else 29,24, 'ww','.y' if j==0 else 'y.')
    # Flat back of the laptop with a bevel, pocket-sized maple leaf and status LED.
    put(6,19,
        'wllllllllllllllllllv',
        'lvvvvvvvvuuuuuuuuuum',
        'lvvvvvuuuuuuuuuuuuum',
        'lvvvuuuuuuuuuuuuuuum',
        'lvvuuuuuuuuuuuuuummm',
        'vuuuuuuuuuuuuuummmmm',
        'vuuuuuuuuuuummmmmmmm',
        'vuuuuuuuuummmmmmmmmt',
        'ummmmmmmmmmmmmmmmmmt',edge=True)
    put(11,20,'....s','..s.sp.p','..pspppr','.prppprr.p',
        'pspppppprr','.prppprrr','..rrrrrr','....r')
    put(3,28,'llvvvvvvmmmmmmmmmmvvvvvvvu','.uuuuuuuuuuuuuuuuuuuuuuum',edge=True)
    put(25,28,'ii' if peek else 'mm')
    if 2.03 <= t < 3.62:
        y=5-int((t-2.03)*2.15)
        if t < 2.25 or t >= 3.44:
            put(4,y+1,'p.p','ppp','.r',edge=True)
        else:
            put(2,y, 'sp.pp','spppp','ppppr','.ppr','..r',edge=True)
    return s.im


def _raccoon(s, t):
    put = s.stamp
    # Tail flicks just before each nibble.
    moment = min((t - a for a in (1.02, 2.77)), key=abs)
    flick = int(-.61 <= moment < .45) + int(-.34 <= moment < -.1)
    chomp = -.1 <= moment < .29
    nibble = 0 <= moment < .18
    put(17, 12-flick,
        '.........xx',
        '........xook',
        '........xookk',
        '.......enggok',
        '.......eennng',
        '......xngggng',
        '......ooxgggg',
        '.....noooooxg',
        '.....enngooox',
        '....gennnggox',
        '....ggnngggx',
        '...xoxgggggx',
        '..ngoooxggx',
        '.ennnoooox',
        'ennngggox',
        'nggggggx',
        'xxxxxxx',edge=True)

    put(4,16,
        '..gggnneeeeenngg',
        '.ngggnneeweeenngx',
        'nggggneeewweenngxg',
        'nggggneeeeeeenngxg',
        'gggggnneeeeennggxx',
        'xgggggnneeeeeengxx',
        'xxggggnneeennnggxx',
        'xxgggggneennngggxx',
        'oxgggggnnnnnngggxx',
        'oxxxgggggggggggxxo',
        'ooxxxgggggggggxxoo',
        '.oxxxxxgxxxxxxxoo',
        '.ooxxxoo..ooxxxoo',
        '..ooooo....ooooo',edge=True)
    bow = int(nibble)
    # Round ears with a peach-pink centre and a little cowlick.
    put(4, 3+bow,
        '.eeen',
        'enssgn',
        'ensppnn',
        'enpssng',
        'ngxsng',
        'gnngg',edge=True)
    put(17, 3+bow-int(.36<=moment<.54),
        '..eenng',
        '.nnggggx',
        'ngxpppxg',
        'ngpsspxg',
        '.gnssxng',
        '..gnnng',edge=True)
    put(3, 4+bow,
        '........ee..n',
        '......eeeeeengg',
        '....wenneeeennnng',
        '...wennnnennnngnng',
        '..wennnnnnnnngggnng',
        '.eennneennnggenngggg',
        '.ennweeeennneeeeengg',
        '.nnwexxxeeeeexxxxengg',
        'nweexooooewexooooxeng',
        'wenxokkkoxwxokkkoxxeng',
        'eeexooooxewexooooxxnn',
        'weeeexxeewwweeexxnnne',
        '.eweeeewwwwwwwennnee',
        '...eeewwwwwwwwweeen',
        '.....eewwwwwwweee',
        '.......nnneeenn',edge=True)
    for x in (7,16):
        if chomp:
            put(x,11+bow,'oxxoo','xwwwx','wooxw','ooooo')
        elif -.62<=moment<-.51:
            put(x,11+bow,'ooooo','ooooo','xwwwx','ooooo')
        else:
            put(x,11+bow,'oxxoo','owkkx','okkkx','oxkxo')
    put(7,15+bow,'ss')
    put(19,15+bow,'ss')
    put(11,14+bow,'.xxkk','.okk','..k')
    put(11,17+bow,'.kkk','kprrk' if chomp else 'k...k')

    # Ring doughnut moves between paws and mouth. Its chocolate centre
    # stays visible even on the closed-eye frame.
    lift = sum(-a <= moment < b for a,b in ((.44,.61),(.3,.5),(.18,.34)))
    y=18-lift
    put(7,y,
        '....sspppp',
        '..ssppwwpppr',
        '.sppipppppypr',
        '.sppprrrrppir',
        'sppyrdhhhdpspr',
        'rppirhkkkhippr',
        'rprwphhhhrpwpr',
        'rpypiprppryprc',
        'yyaacprprppacd',
        '.caacyaracrcd',
        '..dcaaccccdh',
        '....dddhhh',edge=True)
    put(4,y+4,'.gx','gxxx','xgxxo','oxxgo','.ooo',edge=True)
    put(18,y+4,'..xx','.xxxg','oxxgx','oxxxo','.ooo',edge=True)
    if .14 <= moment < .75:
        phase=int((moment-.14)*8)
        put(8-phase,16+phase,'yy' if phase<2 else 'y')
        put(19+phase,16+int((phase-2)**2/2),'y' if phase<4 else 'a')
        if phase <= 2:
            put(21+phase,13+phase,'p')
    if .42 <= moment < .96:
        put(25,5, '.y','ywy','.y')
        if moment > .68:
            put(28,3,'w')
    return s.im


def draw(name, seconds):
    return {'EvieDeploy': _evie, 'RaccoonSnack': _raccoon}[name](Sprite(), seconds % 4)
