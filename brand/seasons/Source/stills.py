"""Build Maplepreneur's seasonal marks and exports with librsvg and ImageMagick."""
from pathlib import Path
from subprocess import run
import sys
import re,shutil
def command(*args):
    run(list(map(str,args)),check=True)
styles={
'Christmas':('#FF6188','#DA355F','#FF9C84','#231B2C'),
'Winter':('#78DCE8','#539ECA','#C8F9FA','#181D36'),
'Spring':('#B6A3F7','#8568C6','#E2CCFF','#2B2036'),
'Summer':('#A9DC76','#4CAC80','#E1F896','#142C2B'),
'Autumn':('#FC9867','#EB545E','#FFD866','#311D2A')}
for k in sys.argv[1:] or styles:
    dest=Path('kit')/k
    dest.mkdir(parents=True,exist_ok=True)
    web=Path('vault');web.mkdir(exist_ok=True)
    def path(n):return dest/f'Maple-{k}-{n}'
    main,shade,glint,bg=styles[k]
    leaf=Path('Maple-Leaf.svg').read_text().split('>',1)[1].split('</svg>')[0]
    for a,b in zip(['#ff6188','#ed416c','#ff9c84'],[main,shade,glint]):leaf=leaf.replace(a,b)
    bits=[]
    def box(x,y,w,h,col):bits.append(f'<path fill="{col}" d="M{x} {y}h{w}v{h}h-{w}z"/>')
    def rows(x,y,shape,col):
        for a,b,width in shape:box(x+a,y+b,width,1,col)
    def star(x,y,col):
        box(x-1,y,3,1,col);box(x,y-1,1,3,col)
    snow,white,rose,gold,blue,plum='#BED6F4','#FFF7D9','#FF6188','#FFD866','#78DCE8','#30223D'
    if k=='Christmas':
        # A dark spruce garland with individually cut bright bulbs and a star on top.
        for i,(x,y,width) in enumerate([(6,16,2),(8,17,3),(11,18,3),(14,19,4),(18,20,4),(22,19,4),(26,18,3),(29,17,3),(32,16,2)]):
            box(x,y,width,1,'#43283A')
        for (x,y,t) in [(8,18,gold),(13,19,blue),(19,21,white),(25,20,'#A9DC76'),(30,18,gold)]:
            box(x,y,2,2,t);box(x,y,1,1,white)
        rows(16,1,[(3,0,2),(3,1,2),(0,2,8),(1,3,6),(2,4,4),(1,5,2),(5,5,2)],gold)
        box(19,3,2,2,white)
    if k=='Winter':
        for x,y,width in [(4,16,4),(8,14,3),(13,9,2),(17,8,2),(19,5,2),(21,8,2),(25,9,2),(29,14,3),(32,16,4)]:
            box(x,y,width,2,white);box(x+width-1,y+2,1,1,snow)
        star(9,7,white);star(32,9,white)
        for dx,dy in [(0,0),(-1,-1),(1,1),(1,-1),(-1,1),(-2,-2),(2,-2),(2,2),(-2,2)]:
            box(20+dx,21+dy,1,1,white)
        box(20,17,1,9,white);box(16,21,9,1,white);box(20,21,1,1,blue)
    if k=='Spring':
        for x,y in [(12,15),(26,22),(29,10)]:
            box(x-2,y-1,5,3,'#FFACC6');box(x-1,y-2,3,5,'#FFACC6')
            star(x,y,white);box(x,y,1,1,gold);box(x-1,y-2,2,1,white)
        box(8,10,2,1,rose);box(25,6,1,2,white)
    if k=='Summer':
        for x,y in [(30,3),(30,12),(25,8),(35,8),(26,5),(34,5),(34,11),(26,11)]:box(x,y,1,1,gold)
        box(29,5,3,7,gold);box(27,7,7,3,gold);box(28,6,5,5,gold)
        box(29,6,2,1,white);box(28,7,1,2,white)
        star(10,12,white);box(14,9,1,1,white)
    if k=='Autumn':
        box(19,5,2,3,gold);box(17,8,6,3,gold);box(21,11,2,3,gold)
        for x,y in [(11,21),(14,23),(23,25),(25,24),(27,22),(29,20),(31,18)]:
            box(x,y,2,2,shade)
        box(19,30,2,5,'#CE435E')
        star(29,10,gold);box(32,7,1,2,rose);box(8,9,2,1,gold)
    body='<g transform="translate(4 4)">'+leaf+'</g>'+'\n'.join(bits)
    def svg(box,content):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" shape-rendering="crispEdges">{content}</svg>\n'
    path('Leaf.svg').write_text(svg('0 0 40 40',body))
    command('rsvg-convert','-w',1024,'-h',1024,'-o',path('Leaf.png'),path('Leaf.svg'))
    cover=svg('-4 -4 48 48',f'<rect x="-4" y="-4" width="48" height="48" fill="{bg}"/>'+body)
    run(['rsvg-convert','-w','1200','-h','1200','-o',str(path('Profile.png'))],input=cover.encode(),check=True)
    for nm in ['Profile.png','Leaf.png','Leaf.svg']:shutil.copy2(path(nm),web/path(nm).name)
    if not Path(k+'.png').exists():continue
    command('magick',k+'.png','-alpha','off','-filter','Mitchell','-resize','3840x2160!','-unsharp','0x0.7+0.65+0.01','-strip','-depth','8','PNG24:'+str(path('Desktop.png')))
    command('magick',path('Desktop.png'),'-crop','1215x2160+2130+0','+repage','-resize','2160x3840!','-strip',path('Portrait.png'))
    command('magick',path('Desktop.png'),'-crop','3840x1280+0+610','+repage','-resize','1500x500!','-strip',path('Header.png'))
    command('magick',path('Desktop.png'),'-resize','1600x900','-quality','91',web/path('Lake.webp').name)
    print(k,flush=True)
