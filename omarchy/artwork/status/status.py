"""Render the Maplepreneur status sprite family at native 16 pixel size."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageColor
from collections import OrderedDict

out = Path(__file__).resolve().parent
colors = dict(
  k='1B1524', v='413352', z='635176', a='AB9DF2', b='7763BD', B='514486',
  i='E6D8FF', s='BBC4DE', S='818AAF', w='FCFCFA', W='FFF2CF',
  m='FF9C84', p='FF6188', r='ED416C', R='AF2C57', D='782448',
  t='FFBC9C', o='FC9867', u='C85F41', U='783D36', y='FFD866', Y='FFB440',
  c='78DCE8', C='379EBB', d='286681', f='C9FFF8', l='EEFFBD',
  g='A9DC76', G='54B386', n='317666')
palette={k:ImageColor.getrgb('#'+v)+(255,) for k,v in colors.items()}
palette['.']=(0,0,0,0)
art=OrderedDict()
def blank():
    global im, pen
    im=Image.new('RGBA',(16,16))
    pen=ImageDraw.Draw(im)
def r(c,x,y,X=None,Y=None):
    pen.rectangle((x,y,x if X is None else X,y if Y is None else Y),fill=palette[c])
def l(c,*points):
    pen.line(points,fill=palette[c])
def poly(c,*points):
    pen.polygon(points,fill=palette[c])
def oval(c,x,y,X,Y):
    pen.ellipse((x,y,X,Y),fill=palette[c])
def stamp(x,y,*rows):
    for j,row in enumerate(rows):
        for i,c in enumerate(row):
            if c!='.':r(c,x+i,y+j)
def save(name,rim=True):
    if rim:
        edge=Image.new('RGBA',im.size)
        for y in range(16):
            for x in range(16):
                if im.getpixel((x,y))[3]:
                    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                        X,Y=x+dx,y+dy
                        if 0<=X<16 and 0<=Y<16:edge.putpixel((X,Y),palette['k'])
        edge.alpha_composite(im)
    else:edge=im.copy()
    edge.save(out/(name+'.png'),optimize=True)
    art[name]=edge
def sparkle(x,y,col='y'):
    r(col,x-1,y,x+1,y);r(col,x,y-1,x,y+1);r('W',x,y)
def indicators():
    global im
    # Each bar status retains a distinct silhouette and a semantic colour.
    blank()
    stamp(4,1,'.W..W.','w....w','.W..W.')
    stamp(2,5,'wwwwwwwwwW','WUUUUUUUUWyy','Wwwwwwwwwyo.Y',
          'WwwwrwwwWyo.Y','WwprprpwWyo.Y','WwwprpwWWyYY',
          'WwwwrwwWWY','.WWWWWWYY.','..YYYYYY..')
    save('coffee')
    blank()
    stamp(1,1,'.....WWY','...WWY.','..WWy.','.WWyy','WWyyY','WyyyY',
          'WyyyYY','yyyyyYY','yyyyyyYYY...W','.yyyyyyyyyYYy','.YyyyyyyyyyYY',
          '..YyyyyyyyYY','...YYYYYYYY','.....oooo')
    sparkle(11,4); r('i',8,7);r('w',14,2)
    save('nightlight')
    blank()
    stamp(1,1,'......YY......','.....yWWY.....','....ywwyyy....','...yWyyyyYY...',
       '..yWyyyyyYYY..','..yWyyyyyYYo..','..yWyyyyyYYo..','..yyyyyyyYYo..',
       '.yyyyyyyyYYoo.','.YYYYYYYYYYYoo','WWyyyyyyyyyyYY','ooooooooooooou',
       '.....kyYYk....','......oo......')
    save('bell')
    l('k',2,2,13,13);l('k',1,2,12,13);l('k',2,1,13,12);l('k',3,1,14,12)
    l('r',2,2,13,13);l('p',2,1,14,13);l('D',1,2,12,13)
    save('dnd')
    blank()
    oval('w',1,1,14,14);oval('R',2,2,13,13);oval('k',3,3,12,12)
    oval('r',4,4,11,11);oval('p',4,4,10,10)
    r('W',6,5,7,5);r('W',5,6);r('m',5,7);r('m',8,5)
    save('record')
    blank()
    for x in [3,9]:
        r('Y',x,3,x+3,13);r('y',x,2,x+2,12);r('W',x,2,x+2,2);r('W',x,3,x,7)
        r('o',x+1,13,x+3,13)
    save('pause')
    blank()
    stamp(1,2,'..iissssss..','..sSSSSSSS..')
    oval('S',2,1,13,11);oval('i',2,1,13,10);oval('v',3,2,12,10)
    oval('c',4,3,11,9);oval('d',5,4,10,9);oval('k',6,4,9,8)
    r('w',5,4,6,5);r('f',9,8)
    r('r',12,4,13,4);r('p',12,3,13,3)
    r('S',6,12,9,13);r('i',3,13,12,13);r('S',3,14,12,14)
    save('webcam')
    blank()
    r('s',1,3,14,11);r('w',2,2,13,2);r('B',2,3,13,10);r('v',2,8,13,10)
    r('S',6,12,9,13);r('w',4,13,11,13);r('S',4,14,11,14)
    stamp(3,4,'..m....f..','.mpp..ccc.','mppp..cccc','.prr..cCC.','..r....C..')
    save('remote')
    blank()
    l('c',3,7,12,3);l('C',3,8,12,4);l('c',3,7,12,11);l('C',3,8,12,12)
    for x,y in ((3,7),(12,3),(12,12)):
        oval('C',x-2,y-2,x+2,y+2);oval('c',x-2,y-2,x+1,y+1);r('w',x-1,y-1)
    save('share')
    blank()
    for x,h in enumerate([2,4,6,3,5,3,1]):
        X=x*2+2
        r('c',X,8-h,X,7+h); r('C',X,7+h);r('w',X,8-h)
        if x==2:r('y',X,4,X,11)
    save('dictation')
    blank()
    r('w',6,1,9,1);r('S',7,2,8,2);l('o',12,3,13,4)
    oval('Y',2,3,13,14);oval('y',2,3,13,13);oval('v',3,4,12,13)
    l('W',8,5,8,8,10,10);r('p',7,8,8,9);r('w',4,5,5,5)
    save('timer')
    for name in ('lock','unlock'):
        blank()
        # Closed lock in brass, open lock in coral.
        stamp(4,1,'..wwww..','.wssssS.','ws....sS','ws....sS','ss....SS','SS....SS')
        if name=='unlock':r('.',10,4,11,6)
        stamp(3,6,'.Wyyyyyyy.','WyyyyyyyYo','WyyykkkYYo','yyyykkkYYo','yyyyykYYYo','yyyyykYYYo','YYYYYYYYYo','.oooooooo.')
        if name=='unlock':
            for old,new in [('Y','r'),('y','p'),('o','R'),('W','m')]:
                for x in range(16):
                    for y in range(6,16):
                        if im.getpixel((x,y))==palette[old]:r(new,x,y)
        save(name)
    for name in ('sudo','vpn'):
        blank()
        stamp(2,1,'.....ww.....','...wwyyYY...','.wwyyyyYYYY.','wyyyyyyYYYYo',
              'wyyyyyyYYYYo','wyyyyyyYYYYo','yyyyyyyYYYYo','yyyyyyyYYYYo',
              '.yyyyyyYYYo.','.yyyyyyYYYo.','..yyyyyYYo..','...yyyyYo...','....yyyY....','.....Yo.....')
        for x in range(16):
            for y in range(16):
                for index,ch in enumerate('yYo'):
                    if im.getpixel((x,y))==palette[ch]:
                        r(('prR' if name=='sudo' else 'gGn')[index],x,y)
        if name=='sudo':
            stamp(6,5,'.kk.','kkkk','kkkk','.kk.','.kk.','.kk.')
        else:
            stamp(4,5,'......k.','.....kk.','k...kk..','kk.kk...','.kkk....','..k.....')
        save(name)
    blank()
    stamp(1,1,'...........ff','..........fwwc','.........fwwc','........fwwc','wwwwwwwwwwc',
         '.ccccwwwwc','....fwwwc','....wwwcc','...wwwccc','.cwwwc.cc','cwwwc..cc',
         '.cc....cc','..c....c.')
    save('airplane')
    blank()
    stamp(1,3,'...iii..iii...','..iaaaaaaaab..','.iaaaaaaaaabb.','.aakaaaaayaaab','aakkkaapaaaabb',
          'aaakaaaaagaaaa','aaabaaaaaabbab','aaabbbbbbbbaab','aab........abb','bb..........bb')
    save('game')
    blank()
    stamp(1,3,'.....iiii.....','...iwwwwwwi...','..wwwccccwww..','.wwwcwwvvcwww.','wwwcwwkkvccwww',
          'wwwwcvkkvcwwww','.wwwccvvccwww.','..wwwcCCcwww..','...sswwwwss...','.....ssss.....')
    save('eye')
    blank()
    stamp(2,1,'......iiiiii','...iiiiiiiia','.iaaaaaaaaab','.iaaabbbb..b','.ia........b','.ia........b','.ia........b',
          '.ia.....iiab','.ia....iaaab','.ia....aaabb','iiab....bbb.','aaab........','aabb........','bb..........')
    save('music')
    blank()
    stamp(2,1,'....swws....','.oyyssssyyo.','oWssssssssYo','oWwwwwwwwwYo','oWwbbbbbbwYo',
          'oWwwwwwwwwYo','oWwbbbbbbwYo','oWwwwwwwwwYo','oWwbbbbwwwYo','oWwwwwwwwwYo','oWwwwwwwwwYo',
          'oWWWWWWWWWYo','oYYYYYYYYYYo','.uuuuuuuuuu.')
    save('clipboard')
    blank()
    poly('o',7,1,8,1,14,12,14,13,1,13,1,12)
    poly('y',7,1,8,1,14,12,1,12)
    l('W',7,1,1,12);r('k',7,5,8,8);r('k',7,10,8,11)
    save('warning')
    blank()
    stamp(4,3,'.WW.....','WyYy....','.yyyY...','..yyyY..','...yyyY.','...yyYo.','..yyYo..','.yyYo...','yyYo....','.Yo.....')
    save('right')
    for name in ('up','left','down'):
        im=im.transpose(Image.Transpose.ROTATE_90)
        save(name)
    blank()
    stamp(1,1,'......pp......','.....pmmr.....','...p.pmrr.p...','...ppmmprpp...','.ppppmpprpppp.',
          'ppmmpppppppprr','.pppmpppppprr.','pppppppppprrrr','.rrpppprrrrrr.','...rrrrrrrr...',
          '.....rrrr.....','......rr......','......rr......','......rr......')
    save('leaf')
def preview():
    for n,bg in enumerate(['#221F22','#FCFAF6']):
        sheet=Image.new('RGB',(20*9,20*((len(art)+8)//9)),bg)
        for j,img in enumerate(art.values()):
            sheet.paste(img,((j%9)*20+2,(j//9)*20+2),img)
        if not n: board=Image.new('RGB',(sheet.width,sheet.height*2))
        board.paste(sheet,(0,sheet.height*n))
    (out/'review').mkdir(exist_ok=True)
    board.save(out/'review'/'native.png')
    board.resize((board.width*6,board.height*6),Image.Resampling.NEAREST).save(out/'review'/'detail.png')
if __name__=='__main__':
    indicators()
    preview()
    print(' '.join(art))
