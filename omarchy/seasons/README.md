# Maplepreneur seasons

Use the regular Omarchy wallpaper picker to change the lake and the maple leaf menu. Each season has one tile. It selects both screen orientations and their matching silent animations. The two original backgrounds remain available.

## Install

Start with [Maplepreneur for Omarchy](../) and the [seasonal artwork](../../brand/seasons/). On a sparse checkout, run `git sparse-checkout add brand/seasons` first. From the repository root, run these commands in your desktop terminal.

```bash
python3 omarchy/seasons/season.py install --check
python3 omarchy/seasons/season.py install
omarchy theme bg-switcher
```

The first command checks the artwork, base theme, three compatible widget files and potential conflicts. The installer adds the five sets to the local Maplepreneur theme and adds `~/.local/bin/maplepreneur-season`. It stores backups of the original widgets before updating the Maplepreneur menu, background service and portrait player. Omarchy restarts the shell once to load the changed widgets. The checkout can move afterwards. To use a separate backup of the artwork, add `--assets "/path/to/Seasons"` to both install commands.

## Choose a wallpaper

With Maplepreneur active, open the wallpaper picker with `omarchy theme bg-switcher`. Choose a seasonal image in the picker or run a command below. Omarchy remembers the selected path when you switch themes.

| Command | Picker entry |
| --- | --- |
| `maplepreneur-season christmas` | Maple Christmas |
| `maplepreneur-season winter` | Maple Winter |
| `maplepreneur-season spring` | Maple Spring |
| `maplepreneur-season summer` | Maple Summer |
| `maplepreneur-season autumn` or `maplepreneur-season fall` | Maple Autumn |
| `maplepreneur-season original` | Original lakeside and coral leaf |
| `maplepreneur-season` | Show the current choice |

If you chose an external wallpaper, the command preserves it. Select a seasonal image directly in the picker to return to the lake.

## Grok Bot portraits

The season installer includes the [portrait pack](grok-bot/). Recover artwork with any desktop theme active.

```sh
maplepreneur-season grok-bot list
maplepreneur-season grok-bot path coach
maplepreneur-season grok-bot path coach gif
maplepreneur-season grok-bot verify
maplepreneur-season grok-bot restore
maplepreneur-season grok-bot prompt
```

`restore` checks the SHA-256 sums and copies the pack to a fresh folder in Downloads. Pass a new folder as the last argument to choose a different destination. Use `restore --from /path/to/pack` with an unpacked backup containing `SHA256SUMS`. For recovery without installing the theme, run `python3 omarchy/seasons/season.py grok-bot restore` from the checkout. The `prompt` command prints instructions you can give an agent.

In Grok Bot, select the profile picture, choose **Upload**, pick the 256 px PNG, leave zoom at minimum and choose **Set avatar**. PNG keeps the app’s activity animations. GIF loops continuously. Changing themes leaves profile pictures alone.

## How it works

The installer reads each set from `brand/seasons`. Inside `~/.config/omarchy/themes/maplepreneur/backgrounds/`, the top level holds one PNG per season and OWE reads the matching video from `loops/`. The other files live in `portraits/`, `portraits/loops/` and `leaves/` so they stay out of the picker. If the theme is active, the installer also populates its current copy. Your monitor mapping, cursor, layout, palette and playback preferences stay in place. The [wallpaper checks](../#wallpaper-checks) still apply. OWE can pause both loops while windows cover the desktop.

## Restore or remove

Run `maplepreneur-season original` to return to the lake. To remove all five entries, restore the original widget files and remove the command itself, run `maplepreneur-season uninstall`. Uninstall this extension before updating or removing the base theme.

The file inventory and widget backups live in `~/.local/state/omarchy/maplepreneur-season/`. The installer checks file contents before replacing managed files. If it reports a custom edit, save a separate copy and compare it with the installed artwork or widget before continuing.
