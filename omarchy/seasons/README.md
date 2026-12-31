# Maplepreneur seasons

Use the regular Omarchy wallpaper picker to change the lake and the maple leaf menu. Each season has one tile. It selects both screen orientations and their matching silent animations. The two original backgrounds remain available.

## Install

Start with [Maplepreneur for Omarchy](../), [the seasonal artwork](../../brand/seasons/) and Blood 0.0.28. On a sparse checkout, run `git sparse-checkout add brand/seasons` first. From the repository root, run these commands in your desktop terminal.

```bash
omarchy/seasons/season install --check
omarchy/seasons/season install
omarchy theme bg-switcher
```

The first command checks the artwork, base theme, three compatible widget files and potential conflicts. The installer adds the five sets to the local Maplepreneur theme and adds `~/.local/bin/maplepreneur-season`. It stores backups of the original widgets before updating the Maplepreneur menu, background service and portrait player. Omarchy restarts the shell once to load the changed widgets. The checkout can move afterwards. To use a separate backup of the artwork, add `--assets "/path/to/Seasons"` to both install commands.

The checkout launcher builds the command offline in a temporary directory. The installed executable runs without a compiler or interpreter. Use the same two install commands to upgrade an earlier installation in place. The installer reuses your widget backups and file inventory. It removes the old Grok Bot helper only if its contents match that inventory.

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

`restore` checks the SHA-256 sums and copies the pack to a fresh folder in Downloads. Pass a new folder as the last argument to choose a different destination. Use `restore --from /path/to/pack` with an unpacked backup containing `SHA256SUMS`. For recovery without installing the theme, run `omarchy/seasons/season grok-bot restore` from the checkout. The `prompt` command prints instructions you can give an agent.

Keep personal performances in a separate `Standalone/` subfolder with its own `SHA256SUMS`. Verification and recovery include those files. Installing or removing the season selector leaves them in place.

In Grok Bot, select the profile picture, choose **Upload**, pick the 256 px PNG, leave zoom at minimum and choose **Set avatar**. PNG keeps the app’s activity animations. GIF loops continuously. Changing themes leaves profile pictures alone.

## T3 Code

The season command and the Maplepreneur theme selection hook also select T3 Code when a local bundle exists in `~/.config/omarchy/themes/maplepreneur/t3/`. Keep matching `maplepreneur-winter.json` and `maplepreneur-winter.webp` files there. Add pairs for other seasons as available. Original and portrait use `maplepreneur-lakeside`. Missing variants fall back to Winter. Run `maplepreneur-season sync-t3` to reapply the styling without changing wallpapers.

The bundle stays local because the styles can include thread identifiers. The hook preserves live Lakeside labels and saves the last replaced files in `~/.local/state/omarchy/maplepreneur-season/previous-t3/`.

## How it works

The installer reads each set from `brand/seasons`. Inside `~/.config/omarchy/themes/maplepreneur/backgrounds/`, the top level holds one PNG per season and OWE reads the matching video from `loops/`. The other files live in `portraits/`, `portraits/loops/` and `leaves/` so they stay out of the picker. If the theme is active, the installer also populates its current copy. Your monitor mapping, cursor, layout, palette and playback preferences stay in place. The [wallpaper checks](../#wallpaper-checks) still apply. OWE can pause both loops while windows cover the desktop.

## Restore or remove

Run `maplepreneur-season original` to return to the lake. To remove all five entries, restore the original widget files and remove the command itself, run `maplepreneur-season uninstall`. Uninstall this extension before updating or removing the base theme.

The file inventory and widget backups live in `~/.local/state/omarchy/maplepreneur-season/`. The installer checks file contents before replacing managed files. If it reports a custom edit, save a separate copy and compare it with the installed artwork or widget before continuing.

## Test in an isolated desktop

Run `(cd omarchy/seasons && blood test --offline --engine native --timeout 120)` from the repository root. The tests build the command, run it in temporary home directories and substitute local stand-ins for Omarchy and T3 Code. They cover installation, upgrades, conflicts, portrait recovery and removal.
