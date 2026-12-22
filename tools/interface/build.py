"""Rebuild the Maplepreneur interface controls in an empty directory."""
from argparse import ArgumentParser
from itertools import groupby
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape
import json
import controls, editor, social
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

def build(root, full=False):
    if root.exists() and any(root.iterdir()):
        raise SystemExit('Choose a fresh output directory.')
    for folder in ('PNG','SVG','web'):
        (root/folder).mkdir(parents=True,exist_ok=True)
    css=['''/* Maplepreneur pixel controls | https://github.com/maplepreneur/maplepreneur/tree/main/icons/web */
.mp {
  display: inline-block;
  width: var(--mp-size, 1em);
  height: var(--mp-size, 1em);
  vertical-align: -0.125em;
  background-position: center;
  background-size: contain;
  background-repeat: no-repeat;
  image-rendering: pixelated;
  flex-shrink: 0;
}
.mp::before { content: none; }''']
    sprite=['<svg xmlns="http://www.w3.org/2000/svg">']
    data=items()
    names=[e['name'] for e in data]
    assert set(names)==set(ICONS) and len(set(names))==len(names)
    assert len(set(n.lower() for n in names))==len(names)
    seen=set()
    for e in data:
        name,slug=e['name'],e['slug']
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
        sprite.append(f'<symbol id="mp-{slug}" viewBox="0 0 16 16" shape-rendering="crispEdges">{face}</symbol>')
        selectors=[f'.mp.{prefix}-{n}' for n in [slug,*e['aliases']] for prefix in ['mp','fa']]
        url=quote(svg+face+'</svg>',safe='/:=,;-')
        css.append(', '.join(selectors)+' { background-image: url("data:image/svg+xml,'+url+'"); }')
    out=root/'web'
    (out/'maple.svg').write_text('\n'.join(sprite+['</svg>','']))
    (out/'maple.css').write_text('\n'.join(css)+'\n')
    (out/'icons.json').write_text(json.dumps(data,indent=2)+'\n')
    here=Path(__file__).parent
    template=(here/'picker.html.in').read_text()
    leaf=(here/'leaf.svg').read_text().replace('<svg ', '<svg aria-hidden="true" width="32" height="32" ', 1)
    picker=template.replace('@@LEAF@@',leaf).replace('@@SYMBOLS@@',(out/'maple.svg').read_text())
    picker=picker.replace('@@DATA@@',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
    (out/'index.html').write_text(picker)
    print(f'Wrote {len(data)} icons to {root}.')

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--full',action='store_true',help='also export native and high-resolution PNGs')
    args=parser.parse_args()
    build(args.output,args.full)
