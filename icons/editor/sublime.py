"""Build the standalone Sublime Text file icon package using Pillow."""
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo
from io import BytesIO
import json
from PIL import Image

ROOT = Path(__file__).resolve().parent
TITLE = "Maplepreneur Files"


def mappings(data):
    associations = {**data["fileExtensions"], **data["fileNames"]}
    # Sublime supports case-sensitive names, while the common map is lowercase.
    capitalized = """AGENTS CLAUDE GEMINI KIMI SKILL TODO CODEOWNERS CONTRIBUTING README
                     LICENSE LICENCE COPYRIGHT COPYING AUTHORS INSTALL NOTICE SECURITY
                     CHANGELOG VERSION NEWS HISTORY SUPPORT FUNDING CODE_OF_CONDUCT""".split()
    mixed = """Containerfile Dockerfile Makefile CMakeLists Rakefile Vagrantfile Procfile
               Gemfile Jenkinsfile Podfile Gopkg Cargo Fastfile Brewfile Guardfile
               Capfile Gruntfile Gulpfile Dangerfile Pipfile Appfile Justfile Taskfile""".split()
    special = {key.lower(): key for key in capitalized + mixed}
    icons = {}
    for key, name in sorted(associations.items()):
        head, sep, tail = key.partition('.')
        variants = {key, key.upper()}
        if head in special:
            variants.add(special[head] + sep + tail)
        for variant in sorted(variants):
            icons[variant] = 'maple_' + name.lower()
    return icons



# Three 3×5 glyphs plus their two gaps fit the eleven available pixels.
# Each digit is a three-bit scanline, from top to bottom.
SMALL = dict(zip(
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789#$%+-/<>!{}',
    ('25755 65656 34443 65556 74647 74644 34553 55755 72227 11152 '
     '55655 44447 57555 57775 25552 65644 25573 65655 34216 72222 '
     '55557 55552 55575 55255 55222 71247 75557 26227 71247 71217 '
     '55711 74617 34757 71111 75757 75711 57575 37276 51245 02720 '
     '00700 11244 12421 42124 22202 32423 62126').split(), strict=True))


def small_badge(image, mark, palette):
    from PIL import ImageDraw
    low, mid, bright, high = palette
    ink, cream, panel = '#1B1524', '#FFF7D9', '#30283E'
    art = image.resize((16, 16), Image.Resampling.NEAREST)
    pen = ImageDraw.Draw(art)
    pen.rounded_rectangle((0, 4, 15, 13), radius=2, fill=ink)
    pen.rounded_rectangle((1, 5, 14, 12), radius=1, fill=panel)
    pen.line((2, 5, 13, 5), mid)
    pen.line((2, 5, 6, 5), bright)
    pen.point((2, 5), cream)
    pen.line((2, 12, 13, 12), low)
    if mark.islower():
        # A separate sampling window gives the pictograms an extra row.
        glyph = image.resize((32, 32), Image.Resampling.NEAREST).crop((6, 12, 26, 22)).resize((12, 6), Image.Resampling.NEAREST)
        art.paste(glyph, (2, 6))
    else:
        left = 8 - 2 * len(mark)
        for i, letter in enumerate(mark):
            for y, row in enumerate(SMALL[letter]):
                for x in range(3):
                    if int(row) & (4 >> x):
                        pen.point((left + 4*i + x, y + 6), high if y == 0 else bright)
    return art


def build():
    # Layouts of the public source tree and the production art archive.
    source = ROOT.parents[1] / 'tools/icon-motion/performers/code_files.py'
    png_dir = ROOT.parent / 'PNG'
    if not source.is_file():
        source = ROOT.parent / 'Collection/Source/performers/code_files.py'
        png_dir = ROOT.parent / 'Publish/PNG'
    art = run_path(str(source))
    data = json.loads((ROOT / 'files.json').read_text())
    icons = mappings(data)
    artwork = set(data['fileExtensions'].values()) | set(data['fileNames'].values())
    package = ROOT / (TITLE + '.sublime-package')
    with ZipFile(package, 'w') as z:
        def add(path, content):
            entry = ZipInfo(path, (2026, 12, 22, 0, 0, 0))
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, content, compress_type=ZIP_DEFLATED)
        add(TITLE + '.sublime-file-icons', json.dumps({"icons": icons}, indent=2) + '\n')
        for name in sorted(artwork):
            with Image.open(png_dir / f'Maple-{name}.png') as src:
                for suffix, size in (('', 16), ('@2x', 32), ('@3x', 48)):
                    buf = BytesIO()
                    png = src.convert('RGBA')
                    if size == 16 and name in art['MARKS']:
                        key, mark = art['MARKS'][name]
                        png = small_badge(png, mark, art['PALETTES'][key])
                    else:
                        png = png.resize((size, size), Image.Resampling.NEAREST)
                    png.save(buf, 'PNG')
                    add('icons/maple_' + name.lower() + suffix + '.png', buf.getvalue())
    with ZipFile(package) as z:
        assert z.testzip() is None
        for icon in set(icons.values()):
            for suffix in ('', '@2x', '@3x'):
                assert z.getinfo('icons/' + icon + suffix + '.png').file_size > 0
    print(len(icons), 'case variants for', len(artwork), 'file icons')


if __name__ == '__main__':
    build()
