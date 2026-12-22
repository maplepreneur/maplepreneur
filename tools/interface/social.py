"""16 px Maplepreneur controls. Coordinates give the filled area before inking."""
from grid import Icon


# People and access
Icon('UiUser').stamp(2, 2, '''
    cccc
   cccccc
   chcccc
   cccccc
   cccccc
    cccc

   cccccc
 cccccccccc
 cccccccccc
cccccccccccc
cccccccccccc
''')


Icon('UiUsers').stamp(2, 2, """
       vvvv
      vvvvvv
  ccccvvvvvv
 cccccckvvv
 chcccck
 cccccckvvv
  cccckvvvvv
  kkkkvvvvvv
 cccccckvvvv
cccccccckkkk
cccccccc
cccccccc""")


def user_action(name, badge, y):
    a = Icon(name)
    a.stamp(2, 2, """
  cccc
 cccccc
 chcccc
 cccccc
 cccccc
  cccc

 cccccc
cccccccc
ccccccccc
ccccccccc
ccccccccc""")
    a.stamp(7, y, badge)


plus = ['  kkkk ', '  kggk ', 'kkkggkkk', 'kggggggk', 'kggggggk', 'kkkggkkk', '  kggk ', '  kkkk ']
minus = ['kkkkkkkk', 'krrrrrrk', 'krrrrrrk', 'kkkkkkkk']
check = ['      k ', '     kgk', '    kggk', 'kk kgggk', 'kgggggk ', 'kggggk  ', ' kggk   ', '  kk    ']

user_action('UiUserPlus', plus, 7)
user_action('UiUserMinus', minus, 9)
user_action('UiUserCheck', check, 7)

Icon('UiIdCard').stamp(2, 3, """
 cccccccccc
cccccccccccc
wwwwwwwwwwww
wwvvwwwwwwww
wvvvvwkkkkkw
wwvvwwwwwwww
wwwwwwkkkwww
wvvvvwwwwwww
vvvvvvwwwwww
 wwwwwwwwww""")


def doorway(name, entry):
    a = Icon(name)
    pivot = 13 if entry else 2
    edge = 5 if entry else 10
    a.line([(edge, 2), (pivot, 2), (pivot, 13), (edge, 13)], 'v')
    a.line([(edge, 3), (pivot, 3), (pivot, 12), (edge, 12)], 'v')
    a.stamp(2 if entry else 5, 4, '''
     c
     cc
     ccc
ccccccccc
ccccccccc
     ccc
     cc
     c
'''.replace('c', 'c' if entry else 'o'))


doorway('UiSignIn', True)
doorway('UiSignOut', False)

Icon('UiKey').stamp(2, 4, '''
  yy
 yyyy
yyyyyy
yy..yyyyyyyy
yy..yyyyyyyy
yyyyyy yy yy
 yyyy  oo oo
  yy
''')


def padlock(name, unlocked):
    a = Icon(name)
    if unlocked:
        a.stamp(2, 2, [' ssss', 'ssssss', 'ss  ss', 'ss  ss', '    ss'])
    else:
        a.stamp(5, 2, [' ssss', 'ssssss', 'ss  ss', 'ss  ss', 'ss  ss'])
    a.stamp(3, 7, '''
 yyyyyyyy
yyyyyyyyyy
yyyykkyyyy
yyyykkyyyy
yyyykkyyyy
yyyyyyyyyy
 yyyyyyyy
'''.replace('y', 'g' if unlocked else 'y'))


padlock('UiLock', False)
padlock('UiUnlock', True)


def shield(name, checked):
    a = Icon(name)
    shape = """
     cv
   cccvvv
ccccccvvvvvv
chccccvvvvvv
chccccvvvvvv
ccccccvvvvvv
 cccccvvvvv
 cccccvvvvv
  ccccvvvv
   cccvvv
    ccvv
     cv"""
    a.stamp(2, 2, shape.translate(str.maketrans('cv', 'gg')) if checked else shape)

    if checked:
        a.stamp(4, 6, ['      kk', '     kk ', 'kk  kk  ', ' kkkk   ', '  kk    '])


shield('UiShield', False)
shield('UiShieldCheck', True)

Icon('UiFingerprint').stamp(2, 2, """
   cccccc
  c      c
 c  cccc  c
c  c    c  c
c c  cc  c c
  c c  c c c
c c c  c c
c c c  c c c
 c  c  c c c
   c  c  c
 cc  c  c c
    c  c""")


def strike(a):
    # The rising diagonal keeps both ends of the handset legible.
    for i in range(2, 14):
        if i < 13:
            a.dot(i, 14-i, 'k')
        a.dot(i, 15-i, 'r')
        if i > 2:
            a.dot(i, 16-i, 'r')
            a.dot(i, 17-i, 'k')


def sight(name, hidden):
    a = Icon(name)
    a.stamp(2, 3, """
    wwww
  wwccccww
 wwccccccww
wwwchkkccwww
wwwckkkkcwww
wwwckkkkcwww
wwwcckkccwww
 wwccccccww
  wwccccww
    wwww""")
    if hidden:
        strike(a)


sight('UiEye', False)
sight('UiEyeSlash', True)


# Messages and activity
Icon('UiEnvelope').stamp(2, 3, """
 wwwwwwwwww
cwwwwwwwwwwc
ckwwwwwwwwkc
cckkwwwwkkcc
cccckkkkcccc
cccccccccccc
cccsccccsccc
ccsccccccscc
csccccccccsc
 cccccccccc""")

Icon('UiEnvelopeOpen').stamp(2, 2, """
     yy
   yyyyyy
  kkkkkkkk
 ykwwwwwwky
yykwkkkkwkyy
ckkwwwwwwkkc
ccckwwwwkccc
ccccckkccccc
cccccccccccc
ccsccccccscc
csccccccccsc
 cccccccccc""")

Icon('UiInbox').stamp(2, 2, """
     yy
     yy
   yyyyyy
    yyyy
  c  yy  c
  c      c
 c        c
 c        c
cccc    cccc
cccccccccccc
cccccccccccc
 cccccccccc""")

Icon('UiSend').stamp(2, 2, """
          ww
        wwww
      wwwkcw
    wwwkkccw
  wwwkkcccw
wwwkkcccccw
 wwccccccw
   vkcccw
   vvkccw
   vv kcw
   v   kw
        w""")


def response(name, mirrored=False, repeat=False):
    img = [
        '     c      ',
        '    cc      ',
        '   ccc      ',
        '  cccccccc  ',
        ' cccccccccc ',
        'cccccccccccc',
        ' ccccccccccc',
        '  cccckkcccc',
        '   ccc   ccc',
        '    cc    cc',
        '     c     c',
    ]
    a = Icon(name)
    if repeat:
        img = [
            '   v   c    ',
            '  vv  cc    ',
            ' vvv ccc    ',
            'vvv ccccccc ',
            'vv ccccccccc',
            'vvv cccccccc',
            ' vvv ccc ccc',
            '  vv  cc  cc',
            '   v   c   c',
        ]
    if mirrored:
        img = [r[::-1].replace('c', 'g') for r in img]
    a.stamp(2, 3 if repeat else 2, img)


response('UiReply')
response('UiReplyAll', repeat=True)
response('UiForwardMail', mirrored=True)

Icon('UiComment').stamp(2, 2, """
  cccccccc
 cccccccccc
cccccccccccc
cckkkkkkkkcc
cccccccccccc
cckkkkkccccc
cccccccccccc
 cccccccccc
  cccccccc
  ccc
  cc
  c""")

Icon('UiComments').stamp(2, 2, """
 cccccccc
cccccccccc
cccccccccc
cccckkkkkkk
ccckvvvvvvvk
cckvvvvvvvvv
 ckvvvvvvvvv
 ckvvvvvvvvv
 ckvvvvvvvvv
   kvvvvvvvk
        vvv
          v""")

Icon('UiMessageDots').stamp(2, 2, """
 vvvvvvvvvv
vvvvvvvvvvvv
vvvvvvvvvvvv
vvvvvvvvvvvv
vvkkvkkvkkvv
vvkkvkkvkkvv
vvvvvvvvvvvv
vvvvvvvvvvvv
 vvvvvvvvvv
        vv
         v""")


def telephone(name, silent):
    a = Icon(name)
    a.stamp(2, 2, """
 ggg
gggg
ggggg
ggggg
gggg
 ggg
 gggg
  gggg   gg
   ggggggggg
    gggggggg
      gggggg
        ggg""".replace('g', 's' if silent else 'g'))
    if silent:
        strike(a)


telephone('UiPhone', False)
telephone('UiPhoneSlash', True)


def ringer(name, silent):
    a = Icon(name)
    a.stamp(2, 2, """
     yy
   yyyyyy
  yyyyyyyy
  yhyyyyyy
  yhyyyyyy
  yyyyyyyy
  yyyyyyyy
 yyyyyyyyyy
yyyyyyyyyyyy
yyyyyyyyyyyy
     kk
     oo""".replace('y', 's' if silent else 'y'))
    if silent:
        strike(a)


ringer('UiBell', False)
ringer('UiBellSlash', True)

thumb = [
    '     yy',
    '     yyy',
    '    yyyy',
    '    yyy',
    '   yyyyyyyy',
    'cckyyyyyyyyy',
    'cckyyyyyyyy',
    'cckyyyyyyyy',
    'cckyyyyyyy',
    'cckyyyyyyy',
    'cckyyyyyy',
    '   yyyyyy',
]
Icon('UiThumbsUp').stamp(2, 2, thumb)
Icon('UiThumbsDown').stamp(2, 2, [row.replace('c', 'r') for row in reversed(thumb)])


# Shopping and places
def trolley(name, add):
    a = Icon(name)
    a.stamp(2, 2, """
ooo
  s
  sccccccccc
  sccccccccc
  sckcckcckc
   ckcckcckc
   cccccccc
   ccccccc
   s
   ssssssss
   kk    kk
   ss    ss""")
    if add:
        a.stamp(7, 1, plus)
    else:
        a.stamp(6, 2, ['     y', '   yyyy'])


trolley('UiCart', False)
trolley('UiCartPlus', True)

Icon('UiBasket').stamp(2, 2, """
    s  s
   ss  ss
  ss    ss
 ss      ss
oooooooooooo
oooooooooooo
 yykyykyyky
 yykyykyyky
 yykyykyyky
 yykyykyyky
  yyyyyyyy
  oooooooo""")

Icon('UiBag').stamp(3, 2, """
   yyyy
  yy  yy
  yy  yy
 rrrrrrrr
 rykrrkyr
 rrrrrrrr
 rrrrrrrr
 rrrrrrrr
rrrrrrrrrr
rrrrrrrrrr
rrrrrrrrrr
 rrrrrrrr""")

Icon('UiStore').stamp(2, 2, """
  yyyyyyyy
  rrwwwwrr
 rrwwrrwwrr
rrrwwrrwwrrr
rrrwwrrwwrrr
 rrwwrrwwrr
 wwwwkcccww
 wccwkcccww
 wccwkcccww
 wccwkcccww
 wccwwwwwww
 ssssssssss""")

Icon('UiTag').stamp(2, 2, """
      yyyyy
     yyyyyyy
    yyyykkoy
   yyyyykkoy
  yyyyyyyyoy
 yyyyyyyyyyy
yyyyyyyyyyy
 yyyyyyyyy
  yyyyyyy
   yyyyy
    yyy
     y""")

Icon('UiTags').stamp(2, 2, """
    cccccc
   ccccccc
  cckkkkkkk
 cckyyyyyyyy
cckyyyyykkyy
ckyyyyyykkyy
ckyyyyyyyyyy
kyyyyyyyyyy
 yyyyyyyyy
  yyyyyyy
   yyyyy
    yyy""")

Icon('UiCreditCard').stamp(2, 3, """
 bbbbbbbbbb
bbbbbbbbbbbb
kkkkkkkkkkkk
kkkkkkkkkkkk
bbbbbbbbbbbb
byyybbbbbbbb
byyybbbbbbbb
bbbbbbwhhwhb
 bbbbbbbbbb""")

Icon('UiWallet').stamp(2, 2, """
        gg
     ggggg
  gggggggg
 aaaaaaaaaa
akkkkkkkkkka
aaaaaaaaaaaa
aaahaaakkkkk
aaaaaakykkky
aaaaaakkyyyy
aaaaaaakkkkk
aaaaaaaaaaaa
 aaaaaaaaaa""")

Icon('UiCoins').stamp(2, 2, """
 yyyyyy
yyyyyyyy
 oooooo
yyyyyyyy
 oooookkkkk
yyyyykyyyyyy
 ooooyyyyyyy
yyyyykoooooo
 ooooyyyyyyy
yyyyykoooooo
 ooooyyyyyyy
      ooooo""")


Icon('UiGift').stamp(2, 2, """
  yy    yy
 y  y  y  y
 yyyyyyyyyy
rrrrryyrrrrr
rrrrryyrrrrr
rrrrryyrrrrr
 kkkkyykkkk
 rrrryyrrrr
 rrrryyrrrr
 rrrryyrrrr
 rrrryyrrrr
 rrrryyrrrr""")

Icon('UiBox').stamp(2, 2, """
     yy
   yyyyoo
 yyyyoooyyo
wwyooooyyyyo
oowwwyyooaaa
ooowwyoaaaaa
ooowwyoaaaaa
oooooyoaaaaa
oooooyoaaaaa
 ooooyoaaaa
   ooyaaa
     ya""")

Icon('UiTruck').stamp(2, 3, """
yyyyyyy
yyyyyyy
yyyyyyyrrr
yyyyyyyrccr
yyyyyyyrcccr
yyyyyyyrrrrr
yyyyyyyrrrrr
sskkssssskks
 kssk   kssk
  kk     kk""")

Icon('UiPin').stamp(3, 2, """
   rrrr
 rrrrrrrr
 rrrkkrrr
rrrkkkkrrr
rrrkkkkrrr
 rrrkkrrr
 rrrrrrrr
  rrrrrr
   rrrr
   rrrr
    rr
    rr""")

Icon('UiMap').stamp(2, 2, """
   g    g
  ggyy  gg
 gggyyyyggg
ggggyyyygggg
gcccyyyygggg
ggcccyyygggg
ggggcccygggg
ggggyycccggg
ggggyyyycccg
 gggyyyyggg
  gg  yygg
   g   yg""")

Icon('UiGlobe').stamp(2, 2, """
    bbbb
  bbbggggb
 bbgggggbbb
bbggggbbggbb
bbgggbbbbgbb
bbbbbggbbbbb
bbbbgggggbbb
bbbbgggggbbb
 bbbggggbbb
 bbbbggbbbb
  bbbggbbb
    bbbb""")
