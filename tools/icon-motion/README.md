# Maplepreneur motion exports

Rebuild the [1,283 published loops](../../icons/README.md) for a website, a social post, OBS or a video editor. Each silent loop lasts four seconds and has a transparent background.

The 60 Git and coding loops include [Git operations](performers/git_ops.py), [reviews and Actions](performers/git_actions.py) and [the coding workbench](performers/git_work.py). Run `uv run tools/icon-motion/motion.py GitCherryPick GitJobPassed CodeDebug --formats site` to render three examples.

[Coding files and one sec](performers/code_files.py) add 217 four-second loops. In `OneSec`, a person holds up one finger to ask for a moment. Try `uv run tools/icon-motion/motion.py FileRuby FileTSX OneSec --formats site --output "$HOME/Maplepreneur-Website"`. Keep sidebar file icons still.

The three [support and planning icons](../../icons/gallery/desktop-apps.md#support-and-planning) use the standard loop. Rebuild them with `uv run tools/icon-motion/motion.py Jira Zendesk Atlassian --formats site --output "$HOME/Maplepreneur-Support"`.

The [Blood and Anomaly set](../../icons/gallery/code-and-ai.md#blood-and-anomaly) uses the standard loop. Export all six with `uv run tools/icon-motion/motion.py Blood BloodFile BloodCLI BloodTest Anomaly AnomalyLab --formats site --output ./blood-loops`.

Rebuild the ten core [Vampiric illustrations](../../icons/gallery/code-and-ai.md#vampiric) including the glint on the Vampiric Web star, the lights on the Vampiric Tech badge, the three wingbeats and glide inside Vampiric Cloud, the flash of light rising through the Hemocortex castle and the wink, bite and bouncing drop on the Vamp CLI terminal using `uv run tools/icon-motion/motion.py Vampiric VampiricTech VampiricCLI VampiricCloud Hemocortex VampiricSite VampiricCloudSite VampiricRoute VampiricScaffold ShipIt --formats site --output ./vampiric-loops`. To recreate all eight historical loops, run `uv run tools/icon-motion/motion.py OriginalVampiric OriginalVampiricTech OriginalVampiricCloud OriginalVampiricCloudSky OriginalHemocortex OriginalHemocortexTidepool OriginalHemocortexSkim OriginalVampiricFangs --formats site,social --output ./original-loops`.

To render the [Nightliner airship](performers/ship_it.py) on its own, run `uv run tools/icon-motion/motion.py ShipIt --formats site --output ./ship-it`.

## Export a loop

Run these commands from the repository root with [uv](https://docs.astral.sh/uv/) installed. The first run sets up Python, Pillow and NumPy. Video exports also need FFmpeg on your path with the `libvpx-vp9` and `prores_ks` encoders.

```sh
uv run tools/icon-motion/motion.py --list
uv run tools/icon-motion/motion.py Leaf Evie --output "$HOME/Maplepreneur-Samples"
```

Choose a fresh folder outside the repository for each run. The exporter refuses to replace an existing folder. Use names exactly as printed by `--list`. For example, `Maple-Cabin-Motion.gif` uses `Cabin`.

| Format | Output folder | Size | Timing | Use |
| --- | --- | ---: | ---: | --- |
| `site` | `Website/` | 256 px | 25 fps | GIF for a note or article |
| `social` | `Social/` | 1024 px | 25 fps | GIF for a social post |
| `webm` | `WebM/` | 1024 px | 30 fps | VP9 overlay for OBS |
| `mov` | `ProRes/` | 1024 px | 30 fps | ProRes 4444 for editing |

The default exports all four formats. Select only GIFs to run without FFmpeg.

```sh
uv run tools/icon-motion/motion.py Cabin --formats site,social --output "$HOME/Maplepreneur-Cabin"
```

To rebuild the full library, allow about 5 GB of free space. The exporter processes one icon at a time by default. Add `--jobs 2` to work on two at once.

```sh
uv run tools/icon-motion/motion.py --all --output "$HOME/Maplepreneur-Loops"
```

## Superwhisper

The [Superwhisper renderer](performers/superwhisper.py) draws all six [dictation icons](../../icons/gallery/code-and-ai.md#superwhisper). Export the shortcut, recording indicator and transcript together for a walkthrough.

```sh
uv run tools/icon-motion/motion.py SuperwhisperShortcut SuperwhisperRecord SuperwhisperTranscript --formats site --output ./dictation
```

## Grok Bot workflows

The [48 drawings](../../icons/gallery/code-and-ai.md#grok-bot-avatars) share a [32 × 32 renderer](performers/grok_lab.py). Use `GrokBotHandoff` for delegation, `GrokBotReview` for a code check or `GrokBotLatency` for response time. For the [Grok Build app](../../icons/PNG/Maple-GrokBuild.png), use `GrokBuild`. The 16 px Zen model badge stays still.

```sh
uv run tools/icon-motion/motion.py GrokBotHandoff GrokBotReview GrokBotLatency GrokBuild --formats site --output ./grok-loops
```

The [six role portraits](../../icons/gallery/code-and-ai.md#grok-bot-roles) use a [dedicated renderer](performers/grok_roles.py). To export just the roles, run the command below.

```sh
uv run tools/icon-motion/motion.py GrokBotBusinessAdmin GrokBotVoxelStudio GrokBotMapleEditor GrokBotMembaseCare GrokBotClientDesk GrokBotChiefOfStaff --formats site --output ./grok-roles
```

## Grok Bot at the lake

The [four lakeside scenes](../../icons/gallery/code-and-ai.md#grok-bot-at-the-lake) share a [renderer](performers/grok_lake.py). Export all four website loops with the following command.

```sh
uv run tools/icon-motion/motion.py GrokBotCanoe GrokBotBugFishing GrokBotMarshmallow GrokBotMapleCup --formats site --output ./grok-lake
```

## Reactions and action poses

Try `uv run tools/icon-motion/motion.py KimiLaughCry GrokBotGoalie --formats site --output ./match-day` in a fresh location. [Reactions](performers/reactions.py) redraw faces, tears and props on the native grid. [Game night and team gear](performers/fun.py) time each bounce, toss and wave separately. The [coffee and ice routines](performers/pastimes.py) use layers from the [original pixel drawings](performers/pastimes.png). These 128 clips control their own movement in every output format. The hawk, fan eagle and World Cup moose stay still.

[Crowned Dot](performers/dots.py) shares the reaction and game night sets. In [Coffee and bubble tea](performers/drinks.py), each character lifts a drink and takes a sip. The [Membase and Voxel North](performers/business.py) clips include a ticket scanner, a ballot, a compass and a rocket.

For a video timeline, export a small selection with transparency. Place the MOV track above your footage or use WebM as a looping source in OBS.

```sh
uv run tools/icon-motion/motion.py DotHeartEyes KimiCoffeeSip GrokBotBubbleTea MembaseEvent VoxelNorthLaunch --formats mov,webm --output ./article-overlays
```

[Lakeside arcade](performers/arcade.py) celebrates the thousandth icon. Try `EvieDeploy` for the laptop, `CabinGlobe` for the northern lights and `MapleThousand` for the trophy. The [animals](performers/critters.py) and [pocket console and s’more](performers/toys.py) each have their own timing.

[Evie’s reactions](performers/evie_faces.py) range from a sideways glance to a big yawn. [At home](performers/evie_cozy.py), her right ear twitches while she naps. [Outdoors](performers/evie_outdoor.py), she follows a butterfly and chases a tennis ball.

```sh
uv run tools/icon-motion/motion.py EvieSideEye EvieNap EvieCanoe --formats mov,webm --output ./evie-overlays
```

[Web controls](performers/web_controls.py) includes two menu transitions. The web picker uses the same drawings for CSS animation driven by a native HTML disclosure. Rebuild its frame strips with `python tools/icon-motion/performers/web_controls.py` from the repository root with Pillow installed.

## Vampiric Cloud services

The [Blood artwork package](cloud/) draws a 32 × 32 still and forty poses for each service. With Blood 0.0.28, `rsvg-convert` and Dank Mono for the contact sheet, run the following from the repository root. Choose fresh output directories.

```sh
(cd tools/icon-motion/cloud && blood check && blood lint && blood test && blood run -- ../cloud-art)
cmp tools/icon-motion/cloud-art/cloud.png tools/icon-motion/performers/cloud.png
uv run tools/icon-motion/motion.py VampiricCloudSiteBuilder VampiricCloudHosting VampiricCloudBackend VampiricCloudStorage --formats site --output "$HOME/Maplepreneur-Cloud-Loops"
```

Each row in [the atlas](performers/cloud.png) includes its own movement. After changing a pose, copy the new atlas to `performers/cloud.png` before running the exporter. The [reference sheet](../../icons/Sheets/Maplepreneur-VampiricCloudServices.png) shows the four opening poses.

## How the files match

The [icon inventory](../../icons/SHA256SUMS) defines which designs have a published `-Motion.gif`. Static designs are excluded. The exporter recovers the 32 × 32 grid from each [256 px PNG](../../icons/PNG/) and checks that every pixel survives a round trip. The original letter tiles for Duolingo, GitHub, Poké Ball and Eggy are preserved in [effects.py](effects.py), [social_monogram.py](social_monogram.py) and [VarsityR.png](VarsityR.png). No fonts are needed.

Exports follow the production naming convention. For example, `Website/Maple-Cabin-Loop.gif` corresponds to [Maple-Cabin-Motion.gif](../../icons/Motion/Maple-Cabin-Motion.gif) in the gallery. The twelve larger GIFs stored alongside those gallery files are earlier social exports.

To check a sample after running the cabin command, compare the two website files. A successful comparison prints nothing.

```sh
cmp "$HOME/Maplepreneur-Cabin/Website/Maple-Cabin-Loop.gif" icons/Motion/Maple-Cabin-Motion.gif
```
