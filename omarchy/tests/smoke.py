"""Run as a normal Linux user with python3 omarchy/tests/smoke.py, outside or inside Omarchy."""
import hashlib
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
INSTALL = ROOT / "install.sh"
STOCK = {
    "version": 1,
    "bar": {"position": "top", "background": "none", "layout": {
        "left": [{"id": "omarchy.menu"}, {"id": "omarchy.workspaces"}],
        "center": [{"id": "omarchy.clock", "format": "dddd HH:mm"}],
        "right": [{"id": "omarchy.audio"}, {"id": "omarchy.power"}],
    }},
    "idle": {"lock": 300},
    "dock": {"pinned": ["my-editor"]},
    "plugins": [{"id": "personal.example"}],
}
# The test only exposes these utilities and our shims. In particular, no real
# Omarchy, DBus, font or desktop command can be reached through PATH.
TOOLS = """
awk basename bash cat chmod cmp cp cut dirname env find flock grep head install
ln mkdir mktemp mv printf python3 readlink realpath rm sed sha256sum sort stat
tail test touch tr uname unlink wc
"""
SHIM = r"""#!/usr/bin/env bash
set -eu
current="$HOME/.local/state/omarchy/current"
cfg="$HOME/.config/omarchy"
case "${0##*/} $*" in
  "omarchy version") echo 4.6.1-1 ;;
  "omarchy theme current"*) cat "$current/theme.name" ;;
  "omarchy theme set "*)
    name="$3"
    mkdir -p "$current/theme"
    if [[ -d $cfg/themes/$name ]]; then
      cp -a "$cfg/themes/$name/." "$current/theme/"
    fi
    echo "$name" > "$current/theme.name"
    if [[ -n ${SIMULATE_RETINT:-} ]]; then
      echo "'Adwaita'" > "$current/gtk"
      sed -i 's/"iconTheme": *"[^"]*"/"iconTheme": "Adwaita"/' "$HOME/.config/qtengine/config.json"
    fi
    hook="$cfg/hooks/theme-set.d/20-maplepreneur-icons"
    if [[ -x $hook ]]; then "$hook" "$name"; fi ;;
  "omarchy theme bg set "*)
    test -s "$4"
    ln -sfn "$4" "$current/background" ;;
  "omarchy icons current"*) cat "$current/icons.name" 2>/dev/null || echo papercraft ;;
  "omarchy icons set "*) echo "$3" > "$current/icons.name" ;;
  "omarchy font current") cat "$current/font" ;;
  "omarchy font set "*)
    echo "$3" > "$current/font"
    mkdir -p "$HOME/.config/fontconfig"
    echo "$3" > "$HOME/.config/fontconfig/fonts.conf" ;;
  "omarchy hook install "*)
    install -Dm755 "$4" "$cfg/hooks/$3.d/${4##*/}" ;;
  "omarchy plugin validate "*) test -f "$3/manifest.json" ;;
  "omarchy-shell "*|"owe refresh"|"systemctl --user is-active "*) ;;
  "fc-list "*|"fc-match "*) echo "Dank Mono" ;;
  "dconf read "*) if [[ -f $current/gtk ]]; then cat "$current/gtk"; fi ;;
  "gsettings get "*) cat "$current/gtk" 2>/dev/null || echo "'Adwaita'" ;;
  "gsettings set "*) v="$4"; echo "'${v//\'/}'" > "$current/gtk" ;;
  "gsettings reset "*) rm -f "$current/gtk" ;;
  *) echo "Unexpected test command: $0 $*" >&2; exit 97 ;;
esac
"""


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data if isinstance(data, str) else json.dumps(data))


def tree(path):
    return {p.relative_to(path): os.readlink(p) if p.is_symlink()
            else hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file()
            else None for p in path.rglob("*")}


class InstallTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="Maple test ")
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        self.home = base / "home"
        self.cfg = self.home / ".config/omarchy"
        self.current = self.home / ".local/state/omarchy/current"
        self.shell = self.cfg / "shell.json"
        self.qt = self.home / ".config/qtengine/config.json"
        self.theme = self.cfg / "themes/maplepreneur"
        self.hook = self.cfg / "hooks/theme-set.d/20-maplepreneur-icons"
        self.launcher = self.cfg / "icons/maplepreneur"
        self.desktop = self.home / ".local/share/icons/Maplepreneur"
        runtime = base / "runtime"
        runtime.mkdir(mode=0o700)
        stock = base / "omarchy"
        write(stock / "config/omarchy/shell.json", STOCK)
        write(stock / "themes/tokyo-night/colors.toml", 'mode = "dark"\n')
        write(self.current / "theme.name", "tokyo-night\n")
        write(self.current / "font", "Original Mono\n")
        write(self.qt, {"theme": {"iconTheme": "Breeze", "custom": True}})
        write(self.shell, STOCK)
        commands = base / "bin"
        commands.mkdir()
        for name in TOOLS.split():
            (commands / name).symlink_to(shutil.which(name))
        shim = commands / "shim"
        write(shim, SHIM)
        shim.chmod(0o755)
        for name in "omarchy omarchy-shell owe fc-list fc-match dconf gsettings systemctl".split():
            (commands / name).symlink_to(shim)
        self.env = dict(HOME=str(self.home), PATH=str(commands), OMARCHY_PATH=str(stock),
                        XDG_RUNTIME_DIR=str(runtime), LANG="C.UTF-8", PYTHONDONTWRITEBYTECODE="1")

    def execute(self, *cmd, fails=False):
        result = subprocess.run(cmd, env=self.env, cwd=self.home, timeout=60,
                                text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, not fails,
                         f"{cmd}: {result.returncode}\n{result.stdout}\n{result.stderr}")

    def check_agent_art(self):
        plugin = self.cfg / "plugins/maplepreneur.agents"
        providers = json.loads((plugin / "manifest.json").read_text())["barWidget"]["defaults"]["providers"]
        panel = (plugin / "Panel.qml").read_text()
        mapping = dict(re.findall(r'case "([^"]+)": return "([A-Za-z0-9]+)"', panel))
        self.assertEqual(set(mapping), set(providers))
        self.assertEqual(mapping["grok"], "GrokBuild")
        self.assertEqual(mapping["grokbot"], "GrokBot")
        self.assertEqual(mapping["kimi"], "Kimi")
        self.assertEqual(mapping["opencode"], "OpenCode")
        controls = {"BarAgent", "BarAgentAlert", "UiClose", "UiPlus", "UiTerminal",
                    "UiPalette", "UiExtensions", "UiGrid", "UiInfo"}
        files = {p.name for p in (plugin / "marks").glob("*.png")}
        self.assertEqual(files, {f"Maple-{art}.png" for art in controls.union(mapping.values())})
        for name in files:
            self.assertEqual((plugin / "marks" / name).read_bytes(),
                             (ROOT.parent / "icons/PNG" / name).read_bytes(), name)

    def test_stock_install_repeat_switch_and_remove(self):
        before = tree(self.home)
        self.execute(INSTALL, "--check")
        self.assertEqual(tree(self.home), before)
        self.execute(INSTALL)
        config = json.loads(self.shell.read_text())
        items = {v["id"]: v for group in config["bar"]["layout"].values() for v in group}
        self.assertEqual(config["dock"], STOCK["dock"])
        self.assertIn({"id": "maplepreneur.background"}, config["plugins"])
        self.check_agent_art()
        self.assertIn("omarchy.background", config["disabledPlugins"])
        self.assertNotIn("io.github.maplepreneur.omarchy-windscribe", items)
        self.assertTrue(os.access(self.hook, os.X_OK))
        self.assertEqual((self.current / "icons.name").read_text().strip(), "maplepreneur")
        self.assertEqual((self.current / "gtk").read_text().strip(), "'Maplepreneur'")
        self.assertEqual(json.loads(self.qt.read_text())["theme"]["iconTheme"], "Maplepreneur")
        self.assertEqual((self.current / "font").read_text().strip(), "Original Mono")
        for plugin in ("logo", "network", "agents", "workspaces", "monitor"):
            self.assertIn("maplepreneur." + plugin, items)
        self.assertTrue((self.home / items["omarchy.audio"]["source"].removeprefix("~/")).is_file())
        self.assertEqual(len(list((self.theme / "backgrounds/loops").glob("*.mp4"))), 2)
        self.assertEqual((self.current / "background").resolve(),
                         self.current / "theme/backgrounds/1-lakeside-4k.png")
        backups = list((self.current.parent / "maplepreneur-install").glob("before-*/shell.json"))
        self.assertEqual([json.loads(path.read_text()) for path in backups], [STOCK])
        for group, icons in json.loads((ROOT / "icon-map.json").read_text()).items():
            target = {"desktop": self.desktop, "launcher": self.launcher}[group]
            for design, aliases in icons.items():
                master = (ROOT.parent / "icons/SVG" / (design + ".svg")).read_bytes()
                for alias in aliases:
                    self.assertEqual((target / alias).read_bytes(), master, alias)
        self.execute(INSTALL)
        self.assertEqual(json.loads(self.shell.read_text()), config)
        self.execute(self.theme / "bin/bar-icons", "ready", "test-session")
        self.execute("omarchy", "theme", "set", "tokyo-night")
        self.assertEqual(json.loads(self.shell.read_text()), STOCK)
        self.assertFalse((self.current / "icons.name").exists())
        self.assertFalse((self.current / "gtk").exists())
        self.assertEqual(json.loads(self.qt.read_text())["theme"], {"iconTheme": "Breeze", "custom": True})
        self.execute(INSTALL, "--uninstall")
        for path in (self.theme, self.hook, self.launcher, self.desktop, self.cfg / "plugins/maplepreneur.logo",
                     self.cfg / "plugins/maplepreneur.agents"):
            self.assertFalse(path.exists(), path)
        self.assertEqual(json.loads(self.shell.read_text()), STOCK)

    def test_custom_bar_and_later_edits(self):
        custom = json.loads(self.shell.read_text())
        custom["bar"]["layout"]["right"].append({"id": "personal.widget", "value": 17})
        write(self.shell, custom)
        write(self.current / "gtk", "'Papirus'\n")
        self.execute(INSTALL, "--no-activate")
        self.assertEqual(json.loads(self.shell.read_text()), custom)
        self.assertEqual((self.current / "theme.name").read_text().strip(), "tokyo-night")
        self.execute("omarchy", "theme", "set", "maplepreneur")
        changed = json.loads(self.shell.read_text())
        self.assertEqual(changed["bar"]["layout"]["left"][0]["id"], "maplepreneur.logo")
        changed["bar"]["layout"]["right"][-1]["value"] = 42
        changed["idle"]["lock"] = 600
        write(self.shell, changed)
        self.execute(self.theme / "bin/restore-default-icons")
        custom["bar"]["layout"]["right"][-1]["value"] = 42
        custom["idle"]["lock"] = 600
        self.assertEqual(json.loads(self.shell.read_text()), custom)
        self.assertEqual((self.current / "gtk").read_text().strip(), "'Papirus'")

    def test_opt_in_layout_font_and_active_uninstall(self):
        wind = "io.github.maplepreneur.omarchy-windscribe"
        write(self.cfg / "plugins" / wind / "manifest.json", {"id": wind})
        custom = json.loads(self.shell.read_text())
        custom["bar"]["position"] = "bottom"
        custom["disabledPlugins"] = ["omarchy.background"]
        custom["plugins"].append({"id": "my.background"})
        write(self.shell, custom)
        self.execute(INSTALL, "--layout", "--font")
        config = json.loads(self.shell.read_text())
        self.assertEqual(config["bar"]["position"], "top")
        self.assertEqual(config["plugins"], custom["plugins"])
        self.assertEqual((self.current / "font").read_text().strip(), "Dank Mono")
        entry = next(v for v in config["bar"]["layout"]["right"] if v["id"] == wind)
        self.assertTrue((self.home / entry["source"].removeprefix("~/")).is_file())
        self.execute(INSTALL, "--uninstall")
        self.assertEqual((self.current / "theme.name").read_text().strip(), "tokyo-night")
        self.assertEqual((self.current / "font").read_text().strip(), "Original Mono")
        self.assertEqual(json.loads(self.shell.read_text()), custom)
        self.assertTrue((self.cfg / "plugins" / wind / "manifest.json").is_file())

    def test_edited_copy_is_left_alone(self):
        self.execute(INSTALL, "--no-activate")
        write(self.theme / "colors.toml", "# custom edits\n")
        before = tree(self.home)
        for options in ((), ("--uninstall",)):
            self.execute(INSTALL, *options, fails=True)
            self.assertEqual(tree(self.home), before)

    def test_retint_and_layout_restore(self):
        self.env["SIMULATE_RETINT"] = "1"
        write(self.current / "gtk", "'Papirus'")
        write(self.cfg / "plugins/io.github.maplepreneur.omarchy-windscribe/manifest.json", {})
        original = json.loads(self.shell.read_text())
        original["disabledPlugins"] = ["io.github.maplepreneur.omarchy-windscribe"]
        write(self.shell, original)
        self.execute(INSTALL)
        current = json.loads(self.shell.read_text())
        self.assertNotIn("omarchy-windscribe", str(current["bar"]))
        current["bar"]["position"] = "bottom"
        write(self.shell, current)
        self.execute("omarchy", "theme", "set", "tokyo-night")
        original["bar"]["position"] = "bottom"
        self.assertEqual(json.loads(self.shell.read_text()), original)
        self.assertEqual((self.current / "gtk").read_text().strip(), "'Papirus'")
        self.assertEqual(json.loads(self.qt.read_text())["theme"]["iconTheme"], "Breeze")

    def test_custom_font_file_round_trip(self):
        font = self.home / ".config/fontconfig/fonts.conf"
        write(font, "<fontconfig><!-- prior overrides --></fontconfig>")
        original = font.read_bytes()
        self.execute(INSTALL, "--font")
        self.assertEqual(font.read_text().strip(), "Dank Mono")
        self.execute(INSTALL, "--uninstall")
        self.assertEqual(font.read_bytes(), original)

    def test_user_font_change_wins(self):
        self.execute(INSTALL, "--font")
        font = self.home / ".config/fontconfig/fonts.conf"
        write(font, "<fontconfig><!-- user customization --></fontconfig>")
        original = font.read_bytes()
        self.execute(INSTALL, "--uninstall")
        self.assertEqual(font.read_bytes(), original)

    def test_unmanaged_directory(self):
        write(self.theme / "colors.toml", "# user theme\n")
        before = tree(self.home)
        self.execute(INSTALL, fails=True)
        self.assertEqual(tree(self.home), before)


if __name__ == "__main__":
    unittest.main(verbosity=2)
