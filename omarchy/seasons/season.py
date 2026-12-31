#!/usr/bin/env python3
"""Install, select and restore Maplepreneur wallpapers in Omarchy's own picker."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

HOME = Path.home()
CFG = HOME / ".config/omarchy"
BASE = CFG / "themes/maplepreneur/backgrounds"
CURRENT = HOME / ".local/state/omarchy/current"
LIVE = CURRENT / "theme/backgrounds"
STATE = CURRENT.parent / "maplepreneur-season"
COMMAND = HOME / ".local/bin/maplepreneur-season"
GROK_HELPER = HOME / ".local/share/maplepreneur-season/grok_bot.py"
GROK_PACK = BASE.parent / "grok-bot"
LEDGER = STATE / "installed.json"
VISIBLE = STATE / "visible"
SOURCE = Path(__file__).resolve()
SEASONS = ("christmas", "winter", "spring", "summer", "autumn")
STEMS = {season: f"{i}-maple-{season}" for i, season in enumerate(SEASONS, 3)}
ALIASES = {"fall": "autumn", "default": "original", "restore": "original"}
ORIGINAL = "1-lakeside-4k.png"


def read_json(path):
    return json.loads(path.read_text()) if path.exists() else {}


def checksum(path):
    if path.is_symlink() or not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Expected a nonempty regular file at {path}")
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def replace(path, source, mode=0o644):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as file:
        temp = Path(file.name)
    try:
        if isinstance(source, Path):
            shutil.copyfile(source, temp)
        else:
            temp.write_text(source)
        temp.chmod(mode)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def inventory():
    for season, stem in STEMS.items():
        label = season.capitalize()
        for suffix, target in (
            ("Desktop.png", stem + ".png"),
            ("Loop.mp4", f"loops/{stem}.mp4"),
            ("Portrait.png", f"portraits/{stem}.png"),
            ("Portrait-Loop.mp4", f"portraits/loops/{stem}.mp4"),
            ("Leaf.svg", f"leaves/{stem}.svg"),
        ):
            yield Path(label) / f"Maple-{label}-{suffix}", Path(target)


def active():
    return (CURRENT / "theme.name").read_text().strip() == "maplepreneur"


def selected():
    current = (CURRENT / "background").resolve()
    if not active():
        return "inactive"
    if current == LIVE / ORIGINAL:
        return "original"
    if current == LIVE / "2-cabin-portrait-4k.png":
        return "portrait"
    return next((s for s, stem in STEMS.items() if current == LIVE / f"{stem}.png"), "custom")


def choose(season):
    if not active():
        raise ValueError("Select Maplepreneur first with omarchy theme set maplepreneur")
    if selected() == "custom":
        print("Keeping your custom wallpaper. Select a lake from omarchy theme bg-switcher.")
        return
    name = ORIGINAL if season == "original" else STEMS[season] + ".png"
    checksum(LIVE / name)
    if selected() != season:
        # Omarchy owns the transition, selection marker and theme history.
        subprocess.run(["omarchy", "theme", "bg", "set", LIVE / name], check=True)
        deadline = time.monotonic() + 12
        while selected() != season:
            if time.monotonic() >= deadline:
                raise ValueError("Omarchy did not confirm the selection. Check the wallpaper picker.")
            time.sleep(.1)
    print("Maplepreneur · " + season.capitalize())


def renderer():
    # Respect an existing clone that already handles MaplePortrait on a
    # particular monitor. Never patch a stock or unrelated service.
    items = read_json(CFG / "shell.json").get("plugins", [])
    ids = [item["id"] if isinstance(item, dict) else item for item in items]
    for key in [*ids, "maplepreneur.background"]:
        if not re.fullmatch(r"[\w.-]+\.background", key):
            continue
        folder = CFG / "plugins" / key
        if (folder / "MaplePortrait.qml").is_file():
            return key
    raise ValueError("Install the Maplepreneur portrait player before adding seasonal artwork.")


def plugins(key):
    if not re.fullmatch(r"[\w.-]+\.background", key):
        raise ValueError("Invalid portrait player identifier")
    return (CFG / "plugins" / key / "Background.qml",
            CFG / "plugins" / key / "MaplePortrait.qml",
            CFG / "plugins/maplepreneur.logo/BarWidget.qml")


def checked(path, sums):
    if path.is_symlink() or (path.exists() and checksum(path) != sums.get(str(path))):
        raise ValueError(f"Preserving an unmanaged or modified file at {path}")


def reload_plugins():
    # A plugin rescan alone can reuse the previous compiled QML.
    if shutil.which("omarchy-shell") and os.getenv("WAYLAND_DISPLAY"):
        subprocess.run(["omarchy", "restart", "shell"], check=True)


def install(assets, dry_run):
    import grok_bot
    import picker
    prior = read_json(LEDGER)
    key = prior.get("renderer") or renderer()
    old = prior.get("files", {})
    checksum(BASE / ORIGINAL)
    plan = {COMMAND: SOURCE, GROK_HELPER: SOURCE.with_name("grok_bot.py")}
    pack = SOURCE.with_name("grok-bot")
    for relative in grok_bot.verified_files(pack):
        plan[GROK_PACK / relative] = pack / relative
    for rel, target in inventory():
        plan[BASE / target] = assets / rel
        if active():
            plan[LIVE / target] = assets / rel
    for dst in plan:
        checked(dst, old)

    sums = {str(dst): checksum(src) for dst, src in plan.items()}
    saved = {}
    for path, render in zip(plugins(key), (picker.background, picker.portrait, picker.logo)):
        backup = STATE / "original" / path.name
        if prior:
            checked(path, old)
            checked(backup, old)
            original = backup.read_text()
        else:
            checksum(path)
            if backup.exists() or backup.is_symlink():
                raise ValueError(f"Preserving an existing backup at {backup}")
            original = path.read_text()
            saved[backup] = original
        plan[path] = render(original)
        sums[str(backup)] = hashlib.sha256(original.encode()).hexdigest()
        sums[str(path)] = hashlib.sha256(plan[path].encode()).hexdigest()
    if dry_run:
        print("Five complete seasonal sets and compatible Maplepreneur plugins found.")
        return

    if not VISIBLE.exists():
        replace(VISIBLE, "\n")
    qml_changed = False
    for path, source in {**saved, **plan}.items():
        if not path.exists() or checksum(path) != sums[str(path)]:
            replace(path, source, 0o755 if path == COMMAND else 0o644)
            qml_changed |= path.suffix == ".qml"
    replace(LEDGER, json.dumps({"renderer": key, "files": sums}, indent=2) + "\n", 0o600)
    if qml_changed:
        reload_plugins()
    print("Open omarchy theme bg-switcher or run maplepreneur-season christmas.")


def uninstall():
    installed = read_json(LEDGER)
    if not installed:
        return
    sums = installed["files"]
    files = [COMMAND]
    files.extend(Path(key) for key in sums if Path(key) == GROK_HELPER
                 or Path(key).is_relative_to(GROK_PACK))
    for _, target in inventory():
        files.append(BASE / target)
        if active():
            # Themes regenerated after installation have identical content.
            sums[str(LIVE / target)] = sums[str(BASE / target)]
            files.append(LIVE / target)
    qml = plugins(installed["renderer"])
    for path in files + list(qml):
        checked(path, sums)
    for path in qml:
        backup = STATE / "original" / path.name
        checked(backup, sums)
        checksum(backup)
    if selected() in SEASONS:
        raise ValueError("Select the original lake before removing the seasons.")
    for path in qml:
        backup = STATE / "original" / path.name
        replace(path, backup)
        backup.unlink()
    reload_plugins()
    for path in files:
        path.unlink(missing_ok=True)
    # Preserve unrelated files and directories in a customized pack.
    dirs = {parent for path in files for parent in path.parents if parent.is_relative_to(GROK_PACK)}
    for folder in sorted(dirs, key=lambda p: -len(p.parts)) + [GROK_HELPER.parent]:
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
    for folder in [BASE, LIVE] if active() else [BASE]:
        for child in ("portraits/loops", "portraits", "leaves"):
            path = folder / child
            if path.is_dir() and not any(path.iterdir()):
                path.rmdir()
    VISIBLE.unlink(missing_ok=True)
    LEDGER.unlink()
    print("Season selector removed.")


def main():
    if len(sys.argv) > 1 and sys.argv[1].lower() == "grok-bot":
        helper = GROK_HELPER if SOURCE == COMMAND else SOURCE.with_name("grok_bot.py")
        os.execv(sys.executable, [sys.executable, helper, *sys.argv[2:]])
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", nargs="?", default="status", type=str.lower,
                        choices=("install", "status", "grok-bot", "original", *SEASONS, *ALIASES, "uninstall"))
    parser.add_argument("--assets", type=Path, default=SOURCE.parents[2] / "brand/seasons")
    parser.add_argument("--check", action="store_true", help="Verify install inputs without writing.")
    args = parser.parse_args()
    action = ALIASES.get(args.action, args.action)
    if action == "grok-bot":
        parser.error("Use grok-bot as the first argument. See maplepreneur-season grok-bot --help.")
    if args.check and action != "install":
        parser.error("--check is only available with install")
    if action == "status":
        print("Selected:", selected())
        print("Available: original", *SEASONS)
        print("Grok Bot artwork: maplepreneur-season grok-bot")
        return
    if args.check:
        install(args.assets, True)
        return
    if action != "install" and not LEDGER.is_file():
        raise ValueError("Run python3 omarchy/seasons/season.py install from the checkout first.")
    if action in (*SEASONS, "original"):
        choose(action)
        return
    if action == "uninstall" and selected() in SEASONS:
        choose("original")
    # Never call bg set while holding this lock. Omarchy needs it too.
    lock = Path(os.getenv("XDG_RUNTIME_DIR") or "/tmp") / "omarchy-theme-set.lock"
    with lock.open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        if action == "install":
            install(args.assets, False)
        elif action == "uninstall":
            uninstall()


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
