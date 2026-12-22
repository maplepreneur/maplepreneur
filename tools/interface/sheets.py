"""Draw three overview sheets from the 16 px sources and a local licensed font."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
from argparse import ArgumentParser
from catalog import items
import controls,social,editor
from grid import ICONS

parser=ArgumentParser(description=__doc__)
parser.add_argument('fonts',type=Path,help='directory with Dank Mono TrueType files')
parser.add_argument('leaf',type=Path,help='Maple-Leaf.png')
parser.add_argument('output',type=Path)
args=parser.parse_args()
@lru_cache(None)
def font(size, style='Regular'):
    return ImageFont.truetype(str(args.fonts/f'DankMono-{style}.ttf'), size)
def paste(im,x,y,size):
    im=im.resize((size,size),Image.Resampling.NEAREST)
    sheet.paste(im,(x,y),im)
def label(x,y,text,color,size,style='Regular',anchor='lm',maxw=1800):
    while d.textlength(text,font=font(size,style))>maxw:
        size-=1
    d.text((x,y),text,fill=color,font=font(size,style),anchor=anchor)
paper='#221F22'
white='#FCFCFA'
muted='#D5CFD6'
rule='#4D4850'
palette=['#FF6188','#FC9867','#FFD866','#A9DC76','#78DCE8','#AB9DF2']
W,H=2304,2000
left=88
right=W-left
for n in range(3):
    sheet=Image.new('RGB',(W,H),paper)
    d=ImageDraw.Draw(sheet)
    paste(Image.open(args.leaf).convert('RGBA'),left-4,40,96)
    label(left+114,86,'Maplepreneur',white,62,'Bold')
    label(left+580,86,'Interface controls',palette[2],54,'Italic')
    label(right-320,86,f'0{n+1} / 03',muted,34,anchor='rm')
    for i,c in enumerate(palette):d.rectangle((right-260+45*i,69,right-226+45*i,103),fill=c)
    for row in range(4):
        group=n*4+row
        data=items()[group*16:group*16+16]
        y=164+row*432
        d.line((left,y,right,y),rule,3)
        label(left,y+42,f'{group+1:02d}   //   '+data[0]['group'],palette[group%6],36)
        for pos,e in enumerate(data):
            center=left+133+pos%8*266
            top=y+83+(pos//8)*174
            paste(ICONS[e['name']].image(),center-56,top,112)
            label(center,top+132,e['label'],white,29,anchor='mm',maxw=256)
    d.line((left,1892,right,1892),rule,3)
    label(left,1940,'@Maplepreneur',muted,29)
    label(right,1940,'16 × 16 px    /    SVG + PNG    /    CSS',muted,29,anchor='rm')
    sheet.save(args.output/f'Maplepreneur-Icon-Sheet-{19+n}.png',optimize=True)
