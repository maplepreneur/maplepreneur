"""Rebuild the Maplepreneur icon library in an empty directory."""
from argparse import ArgumentParser
from itertools import groupby
from pathlib import Path
from library import render
import shutil
from xml.sax.saxutils import escape
import controls, editor, social, model_badges
from grid import ICONS, Image
from catalog import items

def paths(image):
    runs = {}
    for y in range(16):
        x=0
        for color, pixels in groupby(image.getpixel((i,y)) for i in range(16)):
            width=sum(1 for _ in pixels)
            if color[3]:
                key='#%02x%02x%02x'%color[:3]
                runs.setdefault(key,[]).append(f'M{x} {y}h{width}v1h-{width}z')
            x+=width
    return ''.join(f'<path fill="{key}" d="{"".join(commands)}"/>' for key,commands in runs.items())

def build(root, library, full=False):
    if root.exists() and any(root.iterdir()):
        raise SystemExit('Choose a fresh output directory.')
    for folder in ('PNG','SVG','web'):
        (root/folder).mkdir(parents=True,exist_ok=True)
    data=items()
    names=[e['name'] for e in data]
    assert set(names)==set(ICONS) and len(set(names))==len(names)
    assert len(set(n.lower() for n in names))==len(names)
    seen=set()
    for e in data:
        name=e['name']
        image=ICONS[name].image()
        x,y,x1,y1=image.getbbox()
        assert min(x,y,16-x1,16-y1)>=1 and {c[3] for n,c in image.getcolors(256)}=={0,255},name
        assert image.tobytes() not in seen,name
        seen.add(image.tobytes())
        stem='Maple-'+name
        face=paths(image)
        desc=escape("Maplepreneur "+e['label'])
        svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" shape-rendering="crispEdges">'
        (root/'SVG'/(stem+'.svg')).write_text(f'{svg}<title>{desc}</title>{face}</svg>\n')
        image.resize((256,256),Image.Resampling.NEAREST).save(root/'PNG'/(stem+'.png'),optimize=True)
        if full:
            (root/'Source').mkdir(exist_ok=True)
            image.save(root/'Source'/(name+'.png'))
            for size in (16,32,64,128,160,256,512,1024,2048):
                folder=root/'Sizes'/str(size)
                folder.mkdir(parents=True,exist_ok=True)
                image.resize((size,size),Image.Resampling.NEAREST).save(folder/(stem+'.png'))
    # The 16px controls have drawing sources here. Other artwork stays in its
    # original grid and is copied without rasterizing or resampling the master.
    for ext in ('SVG','PNG'):
        for source in (library/ext).glob('Maple-*.'+ext.lower()):
            dest=root/ext/source.name
            if not dest.exists():
                shutil.copyfile(source,dest)
    render(library,root/'web',art_root=root)
    print(f'Wrote the web kit to {root}.')

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--full',action='store_true',help='also export native and high-resolution PNGs')
    parser.add_argument('--library',type=Path,default=Path(__file__).resolve().parents[2]/'icons',
                        help='location of the full icons checkout')
    args=parser.parse_args()
    build(args.output,args.library,args.full)
