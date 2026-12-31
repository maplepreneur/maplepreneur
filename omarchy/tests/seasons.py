"""Exercise the season extension in a temporary desktop with no session IPC."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "seasons/season.py"
TARGETS = ("backgrounds/1-lakeside-4k.png", "backgrounds/2-cabin-portrait-4k.png",
           "backgrounds/loops/1-lakeside-4k.mp4", "backgrounds/loops/2-cabin-portrait-4k.mp4",
           "logo/maple-leaf.svg")
SUFFIXES = ("Desktop.png", "Portrait.png", "Loop.mp4", "Portrait-Loop.mp4", "Leaf.svg")
SHIM = """#!/bin/bash
set -eu
echo "${0##*/} $*" >> "$HOME/commands"
case "${0##*/} $*" in
    "omarchy theme bg set "*) ln -sfn "$4" "$HOME/.local/state/omarchy/current/background" ;;
    "omarchy restart shell") ;;
    *) exit 98 ;;
esac
"""


def write(path, data):
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_text(data)


class Seasons(unittest.TestCase):
    def setUp(self):
        test = tempfile.TemporaryDirectory(prefix="Maple desktop ")
        self.addCleanup(test.cleanup)
        self.home = home = Path(test.name)
        self.theme = home / ".config/omarchy/themes/maplepreneur"
        self.current = home / ".local/state/omarchy/current"
        self.command = home / ".local/bin/maplepreneur-season"
        self.player = home / ".config/omarchy/plugins/maplepreneur.background"
        self.leaf = home / ".config/omarchy/plugins/maplepreneur.logo/maple-leaf.svg"
        self.assets = home / "Seasonal brand pack"
        self.log = home / "commands"
        for i, dest in enumerate(TARGETS):
            write(self.theme / dest, f"Original {i}")
        write(self.leaf, "Original 4")
        for name in ("Christmas", "Winter", "Spring", "Summer", "Autumn"):
            for i, item in enumerate(SUFFIXES):
                write(self.assets / name / f"Maple-{name}-{item}", f"{name} {i}")
        for name in ("Background.qml", "MaplePortrait.qml"):
            write(self.player / name, (ROOT / "plugins/maplepreneur.background" / name).read_text())
        self.widget = self.leaf.with_name("BarWidget.qml")
        write(self.widget, (ROOT / "theme/logo/BarWidget.qml").read_text())
        self.enter("maplepreneur")
        (self.current / "background").symlink_to(self.current / "theme" / TARGETS[0])
        commands = home / "test bin"
        for name in ("omarchy", "omarchy-shell", "owe"):
            write(commands / name, SHIM)
            (commands / name).chmod(0o755)
        self.env = dict(HOME=str(home), XDG_RUNTIME_DIR=str(home), WAYLAND_DISPLAY="mock",
                        PATH=f"{commands}:/usr/bin")
        self.install = (SCRIPT, "install", "--assets", self.assets)

    def enter(self, theme):
        write(self.current / "theme.name", theme + "\n")
        dst = self.current / "theme"
        if dst.exists():
            shutil.rmtree(dst)
        if theme == "maplepreneur":
            shutil.copytree(self.theme, dst)
        else:
            write(dst / TARGETS[0], "A different background")

    def invoke(self, *args, success=True):
        result = subprocess.run(args, env=self.env, capture_output=True, text=True, timeout=7)
        self.assertEqual(success, result.returncode == 0, result.stderr + result.stdout)
        return result.stdout

    def test_grok_bot_recovery(self):
        self.invoke(*self.install)
        self.enter("other")
        bot = (self.command, "grok-bot")
        pack = self.theme / "grok-bot"
        log = self.log.read_bytes()
        self.assertIn("Verified", self.invoke(*bot, "verify"))
        self.assertIn("Verified", self.invoke(self.command, "Grok-Bot", "verify"))
        self.invoke(self.command, "--assets", self.assets, "grok-bot", success=False)
        self.assertIn("coach", self.invoke(*bot, "list"))
        self.assertIn("maplepreneur-season grok-bot restore", self.invoke(*bot, "prompt"))
        self.assertEqual(self.invoke(*bot, "path", "coach").strip(), str(pack / "coach.png"))
        self.invoke(*bot, "path", "../coach", success=False)
        dest = self.home / "Recovered artwork"
        extra = pack / "Standalone"
        write(extra / "portrait.gif", "abc")
        write(extra / "SHA256SUMS", "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad  portrait.gif\n")
        self.invoke(*bot, "restore", dest)
        self.assertEqual((dest / "coach.gif").read_bytes(), (pack / "coach.gif").read_bytes())
        self.assertEqual((dest / "Standalone/portrait.gif").read_text(), "abc")
        self.invoke(*bot, "restore", dest, success=False)
        (pack / "coach.gif").write_bytes(b"edited")
        self.invoke(*bot, "verify", success=False)
        self.invoke(*bot, "restore", success=False)
        self.assertFalse((self.home / "Downloads").exists())
        self.invoke(*bot, "restore", "--from", dest)
        self.assertTrue(next((self.home / "Downloads").glob("*/coach.gif")).is_file())
        self.assertEqual(self.log.read_bytes(), log)

    def test_roundtrip(self):
        self.invoke(*self.install, "--check")
        self.assertFalse(self.command.exists())
        self.invoke(*self.install)
        self.invoke(*self.install)
        shutil.rmtree(self.assets)
        for season in ("Christmas", "Winter", "Spring", "Summer", "Fall", "autumn"):
            self.invoke(self.command, season)
            name = "autumn" if season == "Fall" else season.lower()
            self.assertIn("Selected: " + name, self.invoke(self.command))
            path = (self.current / "background").resolve()
            self.assertEqual(path.read_text(), name.capitalize() + " 0")
            for i, sub in enumerate(("loops", "portraits", "portraits/loops", "leaves"), 1):
                suffix = {1: ".mp4", 2: ".png", 3: ".mp4", 4: ".svg"}[i]
                rel = Path("backgrounds") / sub / (path.stem + suffix)
                self.assertEqual((self.theme / rel).read_text(), name.capitalize() + f" {(2, 1, 3, 4)[i - 1]}")
                self.assertEqual((self.current / "theme" / rel).read_bytes(), (self.theme / rel).read_bytes())
        self.invoke(self.command, "original")
        self.assertIn("Selected: original", self.invoke(self.command))
        self.invoke(self.command, "christmas")
        self.invoke(self.command, "uninstall")
        self.assertFalse(self.command.exists())
        self.assertEqual(self.widget.read_bytes(), (ROOT / "theme/logo/BarWidget.qml").read_bytes())
        for name in ("Background.qml", "MaplePortrait.qml"):
            self.assertEqual((self.player / name).read_bytes(), (ROOT / "plugins/maplepreneur.background" / name).read_bytes())
        self.assertEqual(sorted(path for path in self.theme.rglob("*") if path.is_file()),
                         sorted(self.theme / path for path in TARGETS))

    def test_theme_change_and_native_picker(self):
        self.invoke(*self.install)
        self.invoke(self.command, "spring")
        self.enter("another-theme")
        self.invoke(self.command, "winter", success=False)
        self.assertEqual((self.current / "theme" / TARGETS[0]).read_text(), "A different background")
        self.enter("maplepreneur")
        self.assertIn("Selected: spring", self.invoke(self.command))
        link = self.current / "background"
        link.unlink()
        link.symlink_to(self.current / "theme/backgrounds/6-maple-summer.png")
        self.assertIn("Selected: summer", self.invoke(self.command))
        self.assertEqual(len(list((self.current / "theme/backgrounds").glob("*.png"))), 7)

    def test_custom_edits_and_external_wallpaper(self):
        self.invoke(*self.install)
        link = self.current / "background"
        link.unlink()
        custom = self.home / "My wallpaper"
        write(custom, "Custom")
        link.symlink_to(custom)
        self.invoke(self.command, "winter")
        self.assertEqual(link.resolve(), custom)
        self.assertEqual(self.log.read_text().splitlines(), ["omarchy restart shell"])
        self.widget.write_text("Personal customization")
        self.invoke(self.command, "uninstall", success=False)
        self.assertEqual(self.widget.read_text(), "Personal customization")

    def test_preflight(self):
        conflict = self.theme / "backgrounds/3-maple-christmas.png"
        write(conflict, "Unmanaged")
        self.invoke(*self.install, success=False)
        self.assertFalse(self.command.exists())
        conflict.unlink()
        (self.assets / "Summer/Maple-Summer-Leaf.svg").unlink()
        self.invoke(*self.install, success=False)
        self.assertFalse(self.command.exists())


if __name__ == "__main__":
    unittest.main()
