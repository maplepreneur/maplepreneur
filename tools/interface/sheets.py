"""Draw interface overview sheets from the 16 px sources and a local licensed font."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
from argparse import ArgumentParser
from catalog import items, MODEL_SHEETS
import controls,social,editor,model_badges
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

# Match the three-column contact sheets that follow the original control set.
desktop = [entry for entry in items() if entry['group'] == 'OpenCode Desktop']
rows = (len(desktop) + 2) // 3
sheet = Image.new('RGB', (1320, 248 + 348 * rows), paper)
d = ImageDraw.Draw(sheet)
label(64, 52, 'MAPLEPRENEUR    /    ICON LIBRARY     +     75', palette[0], 22)
label(62, 119, 'OpenCode Desktop', white, 52)
label(1256, 121, f'{len(desktop)} controls   ·   16 × 16 px', muted, 22, anchor='rm')
d.line((64, 180, 1256, 180), rule, 2)
for pos, entry in enumerate(desktop):
    x, y = 64 + (pos % 3) * 404, 212 + (pos // 3) * 348
    d.rounded_rectangle((x, y, x + 384, y + 328), 14, '#2D2A2E')
    paste(ICONS[entry['name']].image(), x + 96, y + 32, 192)
    label(x + 192, y + 272, entry['label'], white, 30, anchor='mm')
sheet.save(args.output/'Maplepreneur-Icon-Sheet-75.png', optimize=True)


# Lab and model contact sheets share a four-column grid. Keep model names
# intact, including the version and tier, even when the caption runs long.
for series in MODEL_SHEETS:
    badges = series['badges']
    rows = (len(badges) + 3) // 4
    sheet = Image.new('RGB', (1724, 248 + 348 * rows), paper)
    d = ImageDraw.Draw(sheet)
    number = series['number']
    label(64, 52, f'MAPLEPRENEUR    /    ICON LIBRARY     +     {number}', palette[0], 22)
    label(62, 119, series['group'], white, 52)
    label(1660, 121, f'{len(badges)} badges   ·   16 × 16 px', muted, 22, anchor='rm')
    d.line((64, 180, 1660, 180), rule, 2)
    for pos, entry in enumerate(badges):
        x, y = 64 + (pos % 4) * 404, 212 + (pos // 4) * 348
        d.rounded_rectangle((x, y, x + 384, y + 328), 14, '#2D2A2E')
        paste(ICONS[entry['name']].image(), x + 96, y + 32, 192)
        label(x + 192, y + 272, entry['label'], white, 30, anchor='mm', maxw=344)
    sheet.save(args.output/f'Maplepreneur-Icon-Sheet-{number}.png', optimize=True)
