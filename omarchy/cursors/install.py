#!/usr/bin/env python3
"""Install ready-made native cursors for the current Omarchy user."""

import argparse
import hashlib
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from build import THEMES, aliases

HERE = Path(__file__).resolve().parent
HOME = Path.home()
ICONS = HOME / ".local/share/icons"
LEGACY = HOME / ".icons"
STATE = HOME / ".local/state/omarchy"
CHOICE = STATE / "maplepreneur-cursor/theme"
COMMAND = HOME / ".local/bin/maple-cursor"
HOOK = HOME / ".config/omarchy/hooks/theme-set.d/21-maplepreneur-cursor"
ENV = HOME / ".config/uwsm/env.d/60-maplepreneur-cursor.sh"
# Recognise the original single-theme installer without touching a hand-edited hook.
ORIGINAL = {
    HOOK: "2c99615a77928c9f0617c4784cba479fd6fad1051c59734fe32e52629ad88fe0",
    ENV: "22d30da400dcb2bbcd1557b3d057f0d4d974fbc2fae32417198b5995d649f6f9",
}


def inventory(directory):
    result = {}
    for path in directory.rglob("*"):
        key = path.relative_to(directory)
        if path.is_symlink():
            result[key] = os.readlink(path)
        elif path.is_file():
            result[key] = hashlib.sha256(path.read_bytes()).digest()
    return result


def prepare(out):
    # Store each cursor once in the checkout. Expand the alternative names on Linux.
    for name in THEMES.values():
        root = out / name
        shutil.copytree(HERE / "packs" / name, root, symlinks=True)
        cursors = root / "cursors"
        for cursor in list(cursors.iterdir()):
            if cursor.is_symlink():
                continue
            for alias in aliases(cursor.name):
                (cursors / alias).symlink_to(cursor.name)


def conflict(path):
    raise SystemExit(f"Existing or edited file. Kept {path}")


def check(out):
    for name in THEMES.values():
        root = ICONS / name
        if root.is_symlink() or (
            root.exists() and inventory(root) != inventory(out / name)
        ):
            conflict(root)
        link = LEGACY / name
        if os.path.lexists(link) and (not link.is_symlink() or link.readlink() != root):
            conflict(link)
    for path in (COMMAND, HOOK, ENV):
        if path.is_symlink():
            conflict(path)
        if not path.exists():
            continue
        if not path.is_file():
            conflict(path)
        data = path.read_bytes()
        if data != (HERE / path.name).read_bytes() and hashlib.sha256(
            data
        ).hexdigest() != ORIGINAL.get(path):
            conflict(path)


def install(request):
    with tempfile.TemporaryDirectory() as temp:
        out = Path(temp)
        prepare(out)
        check(out)
        for d in (ICONS, LEGACY, COMMAND.parent, ENV.parent, STATE / "backups"):
            d.mkdir(parents=True, exist_ok=True)
        prior = [
            path
            for path in (HOOK, ENV)
            if path.exists() and path.read_bytes() != (HERE / path.name).read_bytes()
        ]
        if prior:
            backup = Path(
                tempfile.mkdtemp(dir=STATE / "backups", prefix="maple-cursor-upgrade-")
            )
            for path in prior:
                shutil.copy2(path, backup)
            print("Backed up the original Dusk integration in", backup)
        for name in THEMES.values():
            root = ICONS / name
            if not root.exists():
                shutil.copytree(out / name, root, symlinks=True)
            if not (LEGACY / name).is_symlink():
                (LEGACY / name).symlink_to(root)
        for path in (COMMAND, ENV):
            shutil.copy2(HERE / path.name, path)
        subprocess.run(
            ["omarchy", "hook", "install", "theme-set", HERE / HOOK.name], check=True
        )
    mode = request or ("sync" if CHOICE.exists() else "dusk")
    subprocess.run([COMMAND, mode], check=True)
    subprocess.run([COMMAND, "status"], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "variant",
        choices=THEMES,
        nargs="?",
        help="cursor to use with the Maplepreneur desktop",
    )
    install(parser.parse_args().variant)
