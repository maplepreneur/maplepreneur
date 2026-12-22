"""Export a standalone ZIP of the reviewed web assets, without account files or fonts."""
from pathlib import Path
from argparse import ArgumentParser
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from catalog import items
import os, tempfile

def package(root):
    paths=['web/'+f for f in ('maple.css','maple.svg','index.html','icons.json','README.md')]
    for e in items():
        for ext in ('png','svg'):
            paths.append(f"{ext.upper()}/Maple-{e['name']}.{ext}")
    dest=root/'web/Maplepreneur-UI.zip'
    with tempfile.TemporaryDirectory(dir=dest.parent) as t:
        temp=Path(t)/dest.name
        with ZipFile(temp,'w') as z:
            for rel in paths:
                p=root/rel
                if p.is_symlink() or not p.resolve().is_relative_to(root.resolve()) or p.stat().st_size==0:
                    raise ValueError(rel)
                info=ZipInfo('Maplepreneur-UI/'+rel.removeprefix('web/'),(2026,12,21,0,0,0))
                info.external_attr=0o100644<<16
                z.writestr(info,p.read_bytes(),compress_type=ZIP_DEFLATED,compresslevel=9)
        with ZipFile(temp) as z:
            assert z.testzip() is None and len(z.namelist())==len(paths)
        os.replace(temp,dest)
    print(dest,len(paths),'files')

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('icons',type=Path)
    package(parser.parse_args().icons)
