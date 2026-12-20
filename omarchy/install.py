"""Install the Maplepreneur recovery kit without modifying packaged Omarchy files."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
root = here.parent
home = Path.home()
cfg = home / ".config/omarchy"
state = home / ".local/state/omarchy"
current = state / "current"
records = state / "maplepreneur-install"
ledger = records / "files.json"
shell = cfg / "shell.json"
theme = cfg / "themes/maplepreneur"
hook = cfg / "hooks/theme-set.d/20-maplepreneur-icons"
desktop = Path(os.environ.get("XDG_DATA_HOME") or home / ".local/share") / "icons/Maplepreneur"
stock = Path(os.environ.get("OMARCHY_PATH", "/usr/share/omarchy")) / "config/omarchy/shell.json"
font_files = ("fontconfig/fonts.conf", "alacritty/alacritty.toml", "kitty/kitty.conf",
              "ghostty/config", "foot/foot.ini")


def run(*args, optional=False):
    if optional and not shutil.which(args[0]):
        return
    subprocess.run(args, check=not optional, env={**os.environ, "OMARCHY_THEME_WAIT": "1"})


def digest(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def atomic_copy(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as f:
        temp = Path(f.name)
    try:
        shutil.copyfile(source, temp)
        temp.chmod(0o755 if os.access(source, os.X_OK) else 0o644)
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)


def plan(layout):
    """Expand case-sensitive icon aliases on Linux instead of storing duplicate SVGs."""
    files = {}

    def add(src, dst):
        if not src.is_file() or src.is_symlink():
            sys.exit(f"Missing or unsafe source {src}")
        if dst in files:
            sys.exit(f"Duplicate install path {dst}")
        files[dst] = src

    for source, target in [(here / "theme", theme), (here / "theme/logo", cfg / "plugins/maplepreneur.logo"),
                           (here / "plugins", cfg / "plugins")]:
        for file in sorted(source.rglob("*")):
            if file.is_file() and "__pycache__" not in file.parts:
                add(file, target / file.relative_to(source))
    add(here / "layout.json", theme / "layout.json")
    if layout:
        add(here / "layout.json", theme / "use-layout")
    for prefix, kind, size in [("1-lakeside", "Desktop", "3840x2160"), ("2-cabin-portrait", "Portrait", "2160x3840")]:
        lake = root / "brand/lakeside"
        add(lake / f"Lakeside-{kind}-{size}.png", theme / f"backgrounds/{prefix}-4k.png")
        add(lake / f"animation/Lakeside-Loop-{size}.mp4", theme / f"backgrounds/loops/{prefix}-4k.mp4")
    add(here / "index.theme", desktop / "index.theme")
    groups = json.loads((here / "icon-map.json").read_text())
    for group, base in [("launcher", cfg / "icons/maplepreneur"), ("desktop", desktop)]:
        for master, aliases in groups[group].items():
            if not master.startswith("Maple-") or "/" in master:
                sys.exit(f"Invalid master {master}")
            for name in aliases:
                if Path(name).is_absolute() or ".." in Path(name).parts or not name.endswith(".svg"):
                    sys.exit(f"Invalid icon alias {name}")
                add(root / "icons/SVG" / (master + ".svg"), base / name)
    add(here / hook.name, hook)
    return files


def active():
    marker = current / "theme.name"
    return marker.read_text().strip() if marker.is_file() else ""


def font_state():
    result = {}
    for name in font_files:
        file = home / ".config" / name
        if file.is_symlink() or file.parent.is_symlink() or (file.exists() and not file.is_file()):
            sys.exit(f"Cannot safely change the font at {file}. Keep your existing setup.")
        result[name] = digest(file) if file.exists() else None
    return result


def set_font(info):
    if info.get("prior_font"):
        return
    backup = Path(tempfile.mkdtemp(prefix="fonts-", dir=records))
    for name, checksum in font_state().items():
        if checksum:
            (backup / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(home / ".config" / name, backup / name)
    info["prior_font"] = subprocess.check_output(["omarchy", "font", "current"], text=True).strip()
    info["font_backup"] = str(backup)
    try:
        run("omarchy", "font", "set", "Dank Mono")
    finally:
        info["font_state"] = font_state()
        save(info)


def restore_font(info):
    if not info.get("prior_font"):
        return
    backup = Path(info["font_backup"])
    if font_state() != info["font_state"] or subprocess.check_output(
            ["omarchy", "font", "current"], text=True).strip() != "Dank Mono":
        print(f"Font settings changed since installation. Leaving them alone. Originals in {backup}")
        return
    run("omarchy", "font", "set", info["prior_font"])
    for name in font_files:
        target = home / ".config" / name
        if (backup / name).exists():
            shutil.copy2(backup / name, target)
        else:
            target.unlink(missing_ok=True)


def restore_defaults(info):
    if active() == "maplepreneur":
        if not info["previous"] or info["previous"] == "maplepreneur":
            sys.exit("Choose another theme first, then rerun --uninstall.")
        run("omarchy", "theme", "set", info["previous"])
        if active() == "maplepreneur":
            sys.exit("The previous theme didn't activate. Installed files are intact.")
    restore = theme / "bin/restore-default-icons"
    if restore.is_file():
        run(restore)
    restore_font(info)


def remove_files(paths):
    for path in paths:
        path.unlink(missing_ok=True)
        # Prune only empty directories belonging to the theme.
        parent = path.parent
        while parent not in {cfg / "themes", cfg / "plugins", cfg / "icons", desktop.parent, hook.parent}:
            try:
                parent.rmdir()
            except OSError:
                break
            parent = parent.parent


def save(info):
    with tempfile.NamedTemporaryFile(dir=records, mode="w", delete=False) as f:
        json.dump(info, f, indent=2)
    Path(f.name).replace(ledger)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="inspect the install without writing files")
    mode.add_argument("--no-activate", action="store_true", help="stage files for later selection")
    mode.add_argument("--uninstall", action="store_true", help="restore the last theme and remove this installation")
    parser.add_argument("--layout", action="store_true", help="use the saved bar even on a customized desktop")
    parser.add_argument("--font", action="store_true", help="select an already installed copy of Dank Mono")
    args = parser.parse_args()
    if os.geteuid() == 0:
        sys.exit("Run from your normal Omarchy account without sudo.")
    if (args.no_activate or args.uninstall) and args.font:
        parser.error("--font requires activation")
    if (os.environ.get("XDG_CONFIG_HOME") or str(home / ".config")) != str(home / ".config"):
        sys.exit("This theme expects Omarchy's standard ~/.config path.")
    for cmd in ["omarchy", "flock", "gsettings", "dconf", "bash"]:
        if not shutil.which(cmd):
            sys.exit(f"Missing required program {cmd}")
    if not shutil.which("owe"):
        print("OWE is unavailable. The static wallpaper will still work.")
    if args.font:
        font_state()
        families = subprocess.check_output(["fc-list", "--format=%{family}\\n"], text=True)
        if not any("Dank Mono" in line.split(",") for line in families.splitlines()):
            sys.exit("Install your licensed Dank Mono desktop files first or omit --font.")
    if shell.is_symlink():
        sys.exit("Your shell.json is symlinked. No changes made.")
    config = shell if shell.is_file() else stock
    if not config.is_file() or not isinstance(json.loads(config.read_text()), dict):
        sys.exit("Set up Omarchy's shell first.")
    if args.uninstall and not ledger.is_file():
        sys.exit("This installer has no recorded installation here.")
    prior = json.loads(ledger.read_text()) if ledger.is_file() else {"previous": active(), "files": {}}
    owned = {Path(k): v for k, v in prior["files"].items()}
    files = plan(args.layout or (theme / "use-layout") in owned)
    allowed_roots = [theme, desktop, cfg / "icons/maplepreneur", cfg / "plugins/maplepreneur.logo",
                     *(cfg / "plugins" / p.name for p in (here / "plugins").glob("maplepreneur.*"))]
    conflicts = []
    for dst in owned.keys() | files.keys():
        if ".." in dst.parts or (dst != hook and not any(dst.is_relative_to(base) for base in allowed_roots)):
            sys.exit(f"Refusing path outside the theme: {dst}")
        if dst.is_symlink() or any(p.is_symlink() for p in dst.parents):
            sys.exit(f"Refusing to follow a symbolic link at {dst}")
        if dst.exists() and (not dst.is_file() or dst not in owned or digest(dst) != owned[dst]):
            conflicts.append(dst)
    if not ledger.exists():
        conflicts.extend(x for x in allowed_roots if x.exists())
    if conflicts:
        sys.exit(f"Found existing or edited files, including {sorted(conflicts)[0]}. No changes made.")
    if args.uninstall:
        restore_defaults(prior)
        remove_files(owned)
        ledger.unlink()
        run("omarchy-shell", "-q", "shell", "rescanPlugins", optional=True)
        print(f"Removed Maplepreneur. Original shell settings are backed up under {records}.")
        return

    for plugin in [here / "theme/logo", *(here / "plugins").glob("maplepreneur.*"),
                   *(here / "theme/bar/modules").glob("*")]:
        run("omarchy", "plugin", "validate", plugin)
    print(f"Checked {len(files)} files for {theme}", flush=True)
    if args.check:
        return
    records.mkdir(mode=0o700, parents=True, exist_ok=True)
    if not ledger.exists():
        backup = Path(tempfile.mkdtemp(prefix="before-", dir=records))
        shutil.copy2(config, backup / "shell.json")
        print(f"Original configuration saved in {backup}")
    if not shell.exists():
        atomic_copy(stock, shell)
    # Keep a rollback copy until every planned file is in place.
    with tempfile.TemporaryDirectory(dir=records) as temp:
        undo = {}
        try:
            installed = {}
            for dest, src in files.items():
                installed[str(dest)] = digest(src)
                if dest.is_file() and installed[str(dest)] == owned.get(dest):
                    continue
                old = None
                if dest.exists():
                    old = Path(temp) / str(len(undo))
                    shutil.copy2(dest, old)
                undo[dest] = old
                atomic_copy(src, dest)
            prior["files"] = installed
            save(prior)
        except BaseException:
            for dest, old in reversed(undo.items()):
                if old is None:
                    dest.unlink(missing_ok=True)
                else:
                    atomic_copy(old, dest)
            raise
    remove_files(owned.keys() - files.keys())
    if args.no_activate:
        print("Installed. To activate, run omarchy theme set maplepreneur")
        return
    run("omarchy-shell", "-q", "shell", "rescanPlugins", optional=True)
    if args.layout and (theme / "use-layout") not in owned and active() == "maplepreneur":
        run(theme / "bin/switch-icons", "restore")
    # Omarchy resets GTK and Qt before dispatching its theme-set hooks.
    run(theme / "bin/switch-icons", "snapshot")
    run("omarchy", "theme", "set", "maplepreneur")
    if active() != "maplepreneur":
        sys.exit("Theme was installed but Omarchy did not activate it.")
    run(theme / "bin/switch-icons", "sync")
    landscape = current / "theme/backgrounds/1-lakeside-4k.png"
    if (current / "background").resolve() != landscape.resolve():
        run("omarchy", "theme", "bg", "set", landscape)
    run("owe", "refresh", optional=True)
    if args.font:
        set_font(prior)
    print("Maplepreneur is active. Use owe render-status to check playback.")


if __name__ == "__main__":
    main()
