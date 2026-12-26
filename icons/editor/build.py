"""Package a static VS Code icon theme from the shared filename map."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import shutil
import subprocess
import zipfile

from verify import verify

HERE = Path(__file__).resolve().parent
TITLE = "Maplepreneur Files"
NAME = "maplepreneur-files"
PACKAGE = HERE / "Maplepreneur-Files.vsix"


def build():
    mapping = HERE / "files.json"
    assets = HERE.parent if (HERE.parent / "PNG").is_dir() else HERE.parent / "Publish"
    verify(mapping, artwork=assets / "PNG")
    data = json.loads(mapping.read_text())
    folders = data.pop("folders")
    # VS Code exposes root and expanded folders, but no selected-folder keys.
    data.update({k: v for k, v in folders.items() if not k.startswith("selected")})
    data["file"] = "FileBlank"
    icons = {v for group in data.values() for v in (
        group.values() if isinstance(group, dict) else (group,)
    )}
    data["iconDefinitions"] = {
        key: {"iconPath": f"./icons/Maple-{key}.svg"} for key in sorted(icons)
    }
    manifest = {
        "name": NAME, "displayName": TITLE, "version": "1.0.1",
        "publisher": "maplepreneur", "license": "SEE LICENSE IN LICENSE.txt",
        "repository": {"type": "git", "url": "https://github.com/maplepreneur/maplepreneur.git"},
        "description": "Pixel artwork for source files, project settings and folders.",
        "categories": ["Themes"], "engines": {"vscode": "^1.80.0"},
        "icon": "icon.png",
        "contributes": {
            "iconThemes": [{"id": NAME, "label": TITLE, "path": "./theme.json"}]
        },
    }
    with TemporaryDirectory() as temp:
        dest = Path(temp)
        for file, content in (("package", manifest), ("theme", data)):
            (dest / f"{file}.json").write_text(json.dumps(content, indent=2) + "\n")
        (dest / "LICENSE.txt").write_text(
            "© 2026 Maplepreneur. Permission to install and use this icon theme "
            "in your editor. Please ask before redistributing Maplepreneur artwork. "
            "Third-party marks belong to their owners.\n")
        (dest / "README.md").write_text(
            "# Maplepreneur Files\n\nRun **Preferences: File Icon Theme** "
            "and choose **Maplepreneur Files**. Select the previous theme to switch back.\n")
        shutil.copyfile(assets / "PNG/Maple-FileRuby.png", dest / "icon.png")
        (dest / "icons").mkdir()
        for spec in data["iconDefinitions"].values():
            path = dest / spec["iconPath"]
            shutil.copyfile(assets / "SVG" / path.name, path)
        output = dest / "out.vsix"
        subprocess.run(["vsce", "package", "--no-dependencies", "--out", str(output)],
                       cwd=dest, check=True)
        with zipfile.ZipFile(output) as z:
            assert z.testzip() is None
            assert json.loads(z.read("extension/theme.json")) == data
            assert json.loads(z.read("extension/package.json")) == manifest
            files = {p for p in z.namelist() if p.startswith("extension/icons/")}
            expected = {f"extension/icons/Maple-{name}.svg" for name in icons}
            assert files == expected
            for file in files:
                assert z.read(file) == (assets / "SVG" / Path(file).name).read_bytes()
        shutil.copyfile(output, PACKAGE)


if __name__ == "__main__":
    build()
