"""Maplepreneur pixel controls. Each drawing starts at 16 logical pixels."""
from PIL import Image, ImageDraw, ImageColor, ImageFont
from pathlib import Path
import textwrap

ICONS = {}
INK = '#1B1524'
FLAT = dict(k=INK, h='#FFF7D9', i='#FCFCFA')
# Highlight, light inside edge, face, bevel, shadow.
RAMP = {
    'r': 'FFCEC3 FF9DAB FF6188 DF426C 9D3059',
    'c': 'D9FFFA A7F6FF 78DCE8 39B6CE 287C9D',
    'b': 'CDF2FF 96D8FF 66ABF5 4774C6 394E8B',
    'g': 'E9FFBA CCF68F A9DC76 69B06C 39806A',
    'y': 'FFF7D9 FFEFA0 FFD866 F4A545 C56B40',
    'o': 'FFE0A5 FFBC77 FC9867 DA624A 9C4252',
    'v': 'F5DDFF CEB7FF AB9DF2 8475D1 5E4798',
    'p': 'FFE4F2 FFB4DF F77EC2 C451A5 773E79',
    'w': 'FFFFFF FFF7D9 FFF0C9 E8C8AB BD95A3',
    's': 'F7FAFF DCE4F6 C1C2D8 908FB2 5C5684',
    'a': 'FFE7BF EAB989 CB9261 A6644C 713C43',
}
COLORS = {k:[ImageColor.getrgb('#' + s) for s in row.split()] for k,row in RAMP.items()}
KEYS = '.khicrgyovwbspa'

class Icon:
    """Layer solid, indexed masks, then cut a one-pixel outline and stepped light."""
    def __init__(self, name):
        if name in ICONS:
            raise ValueError(f'Duplicate control {name}')
        ICONS[name] = self
        self.name = name
        self.mask = Image.new('L', (16,16))
        self.draw = ImageDraw.Draw(self.mask)

    def rect(self,x1,y1,x2,y2,c):
        self.draw.rectangle((x1,y1,x2,y2), KEYS.index(c))
    def oval(self,x1,y1,x2,y2,c):
        self.draw.ellipse((x1,y1,x2,y2), KEYS.index(c))
    def poly(self,points,c):
        self.draw.polygon(points, KEYS.index(c))
    def line(self,points,c,width=1):
        self.draw.line(points, KEYS.index(c), width=width)
    def dot(self,x,y,c):
        self.draw.point((x,y), KEYS.index(c))
    def stamp(self,x,y,rows):
        if isinstance(rows,str):
            rows=textwrap.dedent(rows).strip('\n').splitlines()
        for j,row in enumerate(rows):
            for i,c in enumerate(row):
                if c!=' ':
                    self.dot(x+i,y+j,c)

    def image(self):
        mask=self.mask.load()
        image=Image.new('RGBA',(16,16))
        pixels=image.load()
        def get(x,y):
            return KEYS[mask[x,y]] if 0<=x<16 and 0<=y<16 else '.'
        for y in range(16):
            for x in range(16):
                c=get(x,y)
                n,s,w,e=get(x,y-1),get(x,y+1),get(x-1,y),get(x+1,y)
                if c=='.':
                    if any(k not in ('.','k') for k in (n,s,w,e)):
                        pixels[x,y]=ImageColor.getrgb(INK)+(255,)
                elif c in FLAT:
                    pixels[x,y]=ImageColor.getrgb(FLAT[c])+(255,)
                else:
                    level = (0 if w!=c else 1) if n!=c else (
                        (4 if e!=c else 3) if s!=c else
                        (3 if e!=c else 2) if w==c else 1)
                    pixels[x,y]=COLORS[c][level]+(255,)
        return image

def proof(names, dest):
    cols=8
    rows=(len(names)+cols-1)//cols
    im=Image.new('RGB',(cols*142,rows*131),'#221f22')
    d=ImageDraw.Draw(im)
    for k,name in enumerate(names):
        x=k%cols*142
        y=k//cols*131
        pic=ICONS[name].image()
        for size,xx,yy in [(96,x+4,y+3),(32,x+104,y+10),(16,x+112,y+65)]:
            if size!=96:
                d.rectangle((x+102,yy-2,x+138,yy+size+2),'#fcfaf6')
            p=pic.resize((size,size),Image.Resampling.NEAREST)
            im.paste(p,(xx,yy),p)
        d.text((x+4,y+104),name,fill='#fcfaf6',font=ImageFont.load_default(size=13))
    im.save(dest)

if __name__ == '__main__':
    import sys, importlib
    sys.modules['grid']=sys.modules[__name__]
    for module in sys.argv[1:]:
        importlib.import_module(module)
    proof(list(ICONS), Path(__file__).with_name(sys.argv[1]+'-proof.png'))
    print(len(ICONS),'controls')
