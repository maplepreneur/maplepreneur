"""Validate file associations. Run beside files.json, or pass the map as an argument."""
from pathlib import Path
import argparse
import json
import plistlib
import re
import zipfile

def unique(pairs):
    result = dict(pairs)
    assert len(result) == len(pairs), "Duplicate JSON member"
    return result

def verify(path, package=None, artwork=None):
    data = json.loads(path.read_text(), object_pairs_hook=unique)
    suffix, name, language, folders = (
        data[key] for key in ("fileExtensions", "fileNames", "languageIds", "folders")
    )
    assert len(data) == 4
    assert set(folders) == {"folder", "folderExpanded", "rootFolder", "rootFolderExpanded",
                            "selected", "selectedExpanded"}
    assert len(set(folders.values())) == 6
    icons = {v for group in data.values() for v in group.values()}
    assert all(re.fullmatch("[A-Za-z0-9]+", icon) for icon in icons)
    if artwork:
        missing = {icon for icon in icons if not (artwork / ("Maple-" + icon + ".png")).is_file()}
        assert not missing, missing
    for group in (suffix, name, language):
        assert group and all(k == k.lower() == k.strip() and k and not set(k).intersection('\\/*?') for k in group)
    assert all(not k.startswith('.') and not k.endswith('.') and '..' not in k for k in suffix)
    assert all(suffix[k] == name[k] for k in suffix.keys() & name.keys())

    def lookup(filename, lang=""):
        base = filename.replace('\\', '/').rsplit('/', 1)[-1].lower()
        if base in name:
            return name[base]
        if lang and re.search(r'^[^.]*\.(m|pl|fs|ts)$', base) and lang.lower() in language:
            return language[lang.lower()]
        parts = base.split('.')
        for pos in range(1, len(parts)):
            key = '.'.join(parts[pos:])
            if key in suffix:
                return suffix[key]
        return language.get(lang.lower(), 'FileBlank')

    for key, icon in name.items():
        assert lookup('project/' + key.upper()) == icon, key
    for key, icon in suffix.items():
        assert lookup('sample.' + key.upper()) == icon, key
    for key, icon in language.items():
        assert lookup('untitled', key) == icon, key
    cases = {
        'src/main.blood': 'BloodFile',
        'config/.env.production.local': 'FileEnv', '.gitignore': 'FileGitIgnore',
        'Gemfile.lock': 'FileGemfile', 'Rakefile': 'FileRuby', 'lib/book.rb': 'FileRuby',
        'views/header.html.erb': 'FileERB', 'app.exs': 'FileElixir', 'index.html.heex': 'FileElixir',
        'list.blade.php': 'FileBlade', 'src/types.d.ts': 'FileTypeScript',
        'src/menu.component.html': 'FileAngular', 'app.component.spec.ts': 'FileTest',
        'header.test.tsx': 'FileTest', 'hero.tsx': 'FileTSX', 'layout.svelte.ts': 'FileSvelte',
        'build.gradle.kts': 'FileGradleKTS', 'bin/Makefile': 'FileMakefile',
        r'C:\source\Dockerfile.production': 'FileDocker', 'docker-compose.override.yml': 'FileDockerCompose',
        'main.tfvars.json': 'FileTerraform', 'shader.vert': 'FileOpenGL', 'logic.pl': 'FilePerl',
        'data.ipynb': 'FileJupyter', 'go.mod': 'FileGoMod', 'archive.tar.zst': 'FileArchive',
        'README.md': 'FileREADME', 'CLAUDE.md': 'FileClaude', 'AGENTS.md': 'FileAgents',
        'unknown.filenamezzz': 'FileBlank', 'somethingjs': 'FileBlank'
    }
    for filename, expected in cases.items():
        assert lookup(filename) == expected, filename
    if package:
        with zipfile.ZipFile(package) as archive:
            raw = json.loads(archive.read('Monokai Pro.sublime-file-icons'))['icons']
            expected = {k.lower() for k in raw}
            assert expected <= suffix.keys() | name.keys(), sorted(expected - suffix.keys() - name.keys())
            artwork_ids = {
                Path(k).stem.split('@')[0] for k in archive.namelist()
                if Path(k).name.startswith('icon_file_type_') and k.endswith('.png')
            }
            scopes = {
                plistlib.loads(archive.read(k))['settings']['icon'] for k in archive.namelist()
                if k.endswith('.tmPreferences')
            }
            assert {'icon_' + k for k in scopes} <= artwork_ids
            print(f"Monokai Pro: {len(raw)} rules, {len(expected)} case-insensitive keys, "
                  f"{len(artwork_ids)} icon families, {len(scopes)} syntax preference targets")
    print(f"{len(suffix)} extensions, {len(name)} names, {len(language)} language IDs, "
          f"{len(folders)} folder states, {len(icons)} referenced icons")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mapping', nargs='?', type=Path, default=Path(__file__).with_name('files.json'))
    parser.add_argument('--monokai', type=Path, help='Optional local Sublime package')
    parser.add_argument('--png', type=Path, help='Optional folder containing the Maple-*.png files')
    args = parser.parse_args()
    verify(args.mapping, args.monokai, args.png)
