# <img src="../icons/PNG/Maple-Omarchy.png" width="36" alt=""> Maplepreneur for Omarchy

![The lake, the cabin and the canoe at sunset](../brand/lakeside/maplepreneur-dusk.webp)

[Watch the loop](../brand/lakeside/animation/Lakeside-Preview.gif) · [Desktop movie](../brand/lakeside/animation/Lakeside-Loop-3840x2160.mp4) · [Portrait movie](../brand/lakeside/animation/Lakeside-Loop-2160x3840.mp4) · [Icon gallery](../icons/) · [Cursors](cursors/) · [Restore](#restore)

A Monokai desktop with a maple leaf menu, pixel art in the launcher and top bar, and two silent 4K backgrounds. The landscape loop follows the Omarchy wallpaper engine. Portrait screens use a separate cabin crop. Both views follow the same pause state.

## Install on a fresh desktop

Run these commands in an **Omarchy desktop terminal as your normal user**. This package targets the Quickshell layout in Omarchy 4.6.1. Older Waybar desktops use a different bar system.

Install [Blood 0.0.28](https://github.com/anomalyco/blood#get-started) and have Git, Clang, Bash, `gsettings` and `dconf` available. If you already use a different Blood version, add the pinned toolchain with `blood toolchain install 0.0.28`. The installer builds the native desktop and display commands offline. Once installed, the theme runs without the compiler.

```bash
mkdir -p ~/Work
git clone --depth 1 https://github.com/maplepreneur/maplepreneur.git ~/Work/maplepreneur
cd ~/Work/maplepreneur
./omarchy/install.sh --check
./omarchy/install.sh
```

The installer uses local files and Omarchy’s theme commands. No font package or credentials are included. If you already have this checkout, run the last two commands from its root. If you installed the [season selector](seasons/), remove that extension before updating the base theme and reinstall it afterwards.

The two 4K movie files and the icon masters live in [brand/lakeside](../brand/lakeside/) and [icons/SVG](../icons/SVG/). Keep those directories with the installer. For a smaller recovery checkout without the social and video production files, use this **alternative** on a fresh machine.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/maplepreneur/maplepreneur.git ~/Work/maplepreneur
cd ~/Work/maplepreneur
git sparse-checkout set omarchy icons/SVG brand/lakeside
./omarchy/install.sh
```

| Option | Effect |
| --- | --- |
| `--check` | Check prerequisites, file conflicts, icon masters and plugin manifests without installing. |
| `--no-activate` | Install the files and theme hook. Choose `omarchy theme set maplepreneur` when ready. |
| `--layout` | Use the saved [bar layout](layout.json) even if your existing layout is customized. Stock desktops get it automatically. |
| `--font` | Select an installed, licensed copy of Dank Mono through Omarchy. This changes the global monospace font and terminal settings. Without this option your font stays as it is. |
| `--uninstall` | Restore the previous theme if Maplepreneur is active, then remove the installer’s files. |

### What gets installed

- `~/.config/omarchy/themes/maplepreneur/` contains the palette, Neovim and VS Code theme selections, wallpaper files, pixel sources and switching commands. Its `bin/` directory includes [maple-desktop](runtime/) for the bar and icon settings and [displayctl](display/) for the monitor panel. Refresh-rate trials revert automatically after 15 seconds unless you keep them.
- `~/.config/omarchy/plugins/maplepreneur.*` contains the leaf menu, workspace, network, agent, monitor and background plugins. The leaf opens the menu on a left click and a terminal on a right click.
- The [icon map](icon-map.json) expands to 568 launcher aliases in `~/.config/omarchy/icons/maplepreneur/` and 1,399 desktop aliases in `~/.local/share/icons/Maplepreneur/` or the equivalent XDG data directory. This keeps the SVG artwork in one place in Git. The `hex` and `anomaly.hex` aliases use the [Hex dictation mark](../icons/SVG/Maple-Hex.svg). Grok Build uses the [folded cube](../icons/SVG/Maple-GrokBuild.svg) in the launcher, terminal title bar and agent panel. Grok Bot and the Grok website keep separate icons. The Superwhisper launcher uses the folded triangle. Voxtype keeps the microphone. RubyMine’s local Toolbox name is discovered at runtime.
- `~/.config/omarchy/hooks/theme-set.d/20-maplepreneur-icons` applies or restores the bar, wallpaper service and icon selections as the theme changes. A pre-existing custom wallpaper service is left in place.
- The pre-install shell configuration, optional font backups and file inventory are stored per user under `~/.local/state/omarchy/maplepreneur-install/`. The current bar and icon choices are kept separately in `~/.local/state/omarchy/maplepreneur-icons/` while active. Neither folder belongs in Git.

## Seasonal artwork

[The seasonal selector](seasons/) changes the menu leaf, desktop and portrait wallpaper, and both animation loops together. The original lakeside theme remains the default. Install the selector after the base theme, with [the seasonal artwork](../brand/seasons/) available in the checkout.

```bash
omarchy/seasons/season install --check
omarchy/seasons/season install
maplepreneur-season christmas
```

Choose `winter`, `spring`, `summer` or `autumn` for another look. `fall` also works. Use `maplepreneur-season original` to restore the lakeside artwork. All five seasons also appear in Omarchy’s wallpaper picker, `omarchy theme bg-switcher`. Omarchy remembers your choice when you leave Maplepreneur and return. Run `maplepreneur-season uninstall` before updating or removing the base theme.

For [Grok Bot portraits](seasons/#grok-bot-portraits), run `maplepreneur-season grok-bot restore`. It checks the artwork and saves a fresh copy in Downloads. From a checkout, `omarchy/seasons/season grok-bot restore` works without installing the desktop. Use `omarchy/seasons/season grok-bot prompt` for instructions to give a recovery agent.

## Optional cursors

[Maplepreneur Noir, Voxel North and Maplepreneur Dusk](cursors/) share the same click points and size settings. With Cairo and zlib installed, run `omarchy/cursors/install noir` from the repository root to install all three and select Noir. Use `maple-cursor voxel` for the notched arrow, `maple-cursor dusk` for the original coral pointer or `maple-cursor restore` to return to your previous cursor.

## The bar

![Selected Wi-Fi, power, volume, Bluetooth, microphone and weather states](top-bar.png)

The bar uses 122 small [status sprites](../icons/gallery/omarchy-status-icons.md) and 58 app images. Ten built-in widget sources retain their service IDs. Dedicated plugins handle the menu, workspace, monitor, network and agent views. The agents panel uses Omarchy’s installed usage updater. The tray uses the launcher’s nested hexagons for Hex dictation and distinguishes a ChatGPT item from a normal Chrome item.

The [Agents panel](plugins/maplepreneur.agents/Panel.qml) uses [bundled pixel art](plugins/maplepreneur.agents/marks/) for all 23 providers and its controls. The header follows the bar’s normal and low-quota robot states. Kimi and OpenCode use the [K](plugins/maplepreneur.agents/marks/Maple-Kimi.png) and [O](plugins/maplepreneur.agents/marks/Maple-OpenCode.png) app icons. Grok Build uses the folded cube. Unknown providers use the robot until a matching icon is added.

If the [Windscribe plugin](https://github.com/maplepreneur/omarchy-windscribe) is installed and enabled, the Maplepreneur layout includes its status button. Its bar artwork loads from the theme. The VPN service, accounts and configuration are separate.

## Wallpaper checks

The first still is `1-lakeside-4k.png`. OWE finds its companion `loops/1-lakeside-4k.mp4`. An upright screen is detected by its dimensions, so no connector names need to be set. A missing video backend leaves the still available. The recorded setup used OWE 0.2.20 and Qt 6 Multimedia with FFmpeg.

```bash
systemctl --user status owed.service
owe render-status
omarchy-shell background portraitStatus
```

If you have OWE installed but stopped, start it with `systemctl --user start owed.service`. If a different wallpaper is selected, run the following while Maplepreneur is active.

```bash
omarchy theme bg set "$HOME/.local/state/omarchy/current/theme/backgrounds/1-lakeside-4k.png"
owe refresh
```

Use `owe pause` or `owe resume` for manual playback. A paused video can also be intentional during fullscreen playback or idle time. A portrait status of `{}` is expected without a portrait screen. For the animation source see [Rebuild the loops](../brand/lakeside/README.md#rebuild-the-loops).

## Restore

Choose another theme normally to restore the bar and icon settings. To keep the colours while reverting the icons and custom background service, run the first command below. The second command reapplies them when Maplepreneur is active.

```bash
~/.config/omarchy/themes/maplepreneur/bin/restore-default-icons
~/.config/omarchy/themes/maplepreneur/bin/switch-icons sync
```

To remove this installation, run `./omarchy/install.sh --uninstall` from the checkout. The optional global font change is reversed during uninstall if the affected settings still match the installer’s copies. Review local changes separately if you have edited them. Backups stay in the state directory.

Rerunning the installer updates its own unmodified files. If an existing manual installation, modified file or symlink conflicts, the installer stops before replacing it. Keep the original files safe and compare the reported path with the checkout. Avoid copying an old shell configuration over an active session.

## Verification and maintenance

Run the full suite from the root of a full checkout. The Blood tests use temporary homes and simulate desktop commands, including monitor changes and rollback. Node runs the existing Quickshell status logic. The suite also verifies the Grok Bot archive and theme checksums. Omarchy validates the actual plugin manifests during installation.

The full suite needs Node, libpng, FFmpeg with libwebp, ImageMagick, librsvg and the [native cursor test dependencies](cursors/#artwork-and-checks). These artwork tools are optional for a normal desktop install.

```bash
./omarchy/test.sh
```

To run only the installer tests, use `(cd omarchy/tests && blood test --offline --release --engine native --timeout 180)`. For a quick file check, use `(cd omarchy && sha256sum -c --quiet SHA256SUMS)`.

### Rebuild the artwork

The [bar generator](artwork/) draws the sprites, app thumbnails and preview sheets in a new folder. From the repository root, run

```bash
out=$(mktemp -d)
(cd omarchy/artwork && blood run --offline --release -- --output "$out")
printf 'Generated artwork in %s\n' "$out"
```

Compare `$out/art/` with `omarchy/theme/bar/art/` before replacing any originals. The [cursor generator](cursors/#artwork-and-checks) and [seasonal wallpaper and leaf generator](../brand/seasons/#rebuild-the-art) have separate rebuild instructions. When Omarchy changes its plugin API, check the widget sources against the new stock widgets before upgrading the recovery copy.

## Credits

The [Omarchy](https://github.com/omacom/omarchy) shell and its widget sources are covered by the [Omarchy MIT licence](LICENSE-Omarchy). The monitor panel includes [coricogit’s licence](plugins/maplepreneur.monitor/LICENSE). The optional Windscribe bar adaptation includes its [upstream MIT licence](LICENSE-Windscribe). The desktop also references the Monokai Pro editor themes and Dank Mono, which are supplied separately by their authors.

© 2026 Maplepreneur™. Please [ask before reusing the original artwork](https://x.com/Maplepreneur). Third-party names and marks belong to their respective owners.
