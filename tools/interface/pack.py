"""Export portable web kits from reviewed public artwork only."""
from argparse import ArgumentParser
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED, ZIP_STORED
import os

from library import render


def package(root, dest, *, controls_only=False, include_motion=False):
    with TemporaryDirectory(dir=dest.parent) as directory:
        work = Path(directory)
        web = work / 'web'
        data = render(root, web, controls_only, motion_dir='Motion', portable=not include_motion)
        edition = 'All icons with offline motion' if include_motion else (
            'Interface controls only' if controls_only else 'All icons with optional GIF downloads')
        readme = (root / 'web/README.md').read_text()
        if controls_only:
            readme = readme.split('## Optional motion')[0] + readme[readme.index('## Artwork'):]
        (web / 'README.md').write_text(f'**This download** · {edition}\n\n' + readme)
        paths = {p.name: p for p in sorted(web.iterdir())}
        for item in data:
            for ext in ('png', 'svg'):
                key = f"{ext.upper()}/Maple-{item['name']}.{ext}"
                paths[key] = root / key
            if include_motion and item['motion']:
                key = f"Motion/Maple-{item['name']}-Motion.gif"
                paths[key] = root / key
        temp = work / dest.name
        with ZipFile(temp, 'w') as z:
            for key, p in paths.items():
                if (p.is_symlink() or not p.stat().st_size or
                        not p.resolve().is_relative_to((web if p.parent == web else root).resolve())):
                    raise ValueError(key)
                info = ZipInfo('Maplepreneur-UI/' + key, (2026, 12, 22, 0, 0, 0))
                info.external_attr = 0o100644 << 16
                mode = ZIP_STORED if p.suffix == '.gif' else ZIP_DEFLATED
                z.writestr(info, p.read_bytes(), compress_type=mode, compresslevel=9)
        with ZipFile(temp) as z:
            if z.testzip() is not None or len(z.namelist()) != len(paths):
                raise ValueError(f'Invalid ZIP for {dest}')
        os.replace(temp, dest)
    print(dest, len(paths), 'files')


def publish_picker(root, destination):
    """Stage only the self-contained picker, with on-demand previews of published loops."""
    base = 'https://raw.githubusercontent.com/maplepreneur/maplepreneur/main/icons/Motion'
    with TemporaryDirectory() as directory:
        output = Path(directory)
        render(root, output, motion_dir=base)
        destination.mkdir(parents=True, exist_ok=True)
        (destination / '.nojekyll').touch()
        (destination / 'index.html').write_bytes((output / 'index.html').read_bytes())


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('icons', type=Path)
    parser.add_argument('--offline', type=Path, help='also save a local ZIP with all the standard GIFs')
    parser.add_argument('--pages', type=Path, help='stage the hosted picker in this GitHub Pages folder')
    args = parser.parse_args()
    if args.pages:
        publish_picker(args.icons, args.pages)
    package(args.icons, args.icons / 'web/Maplepreneur-UI.zip')
    package(args.icons, args.icons / 'web/Maplepreneur-Controls.zip', controls_only=True)
    if args.offline:
        if args.offline.suffix.lower() != '.zip' or args.offline.resolve().is_relative_to(args.icons.resolve()):
            parser.error('--offline must name a ZIP outside the public icon folder')
        package(args.icons, args.offline, include_motion=True)
