# Maplepreneur at the lake

[Christmas](Christmas/) · [Winter](Winter/) · [Spring](Spring/) · [Summer](Summer/) · [Autumn](Autumn/) · [Thumbnails](Thumbnails/) · [Animated scenes](Scenes/)

![Five title cards, end screens and lower thirds, shown from Christmas through autumn.](Preview.png)

Choose a season and keep its leaf, landscape and accent together. The longer swatch in the six-colour signature identifies that season’s accent. Each scene is 1920 × 1080, with the same framing as the original Creator Kit. All video is silent.

## Pick a file

| What you need | File ending | How to use it |
| --- | --- | --- |
| A ready-to-use YouTube thumbnail | `Thumbnail.png` | Look in [Thumbnails](Thumbnails/). Each 1280 × 720 image is under 2 MB. |
| An opening title | `Title.png` or `Title.mp4` | The PNG holds for as long as you need. Trim the MP4 to suit your intro. |
| A custom headline | `Title-Blank.png` | Add two left-aligned text layers using the positions below. |
| A waiting screen | `Starting-Soon.mp4` | Add a looping Media Source in OBS. The matching still works offline. |
| A closing screen | `End-Screen.mp4` | Put the clip at the end of a video and add the two clickable elements in YouTube Studio. |
| A different animated background | `Title-Layer.png`, `Starting-Soon-Layer.png` or `End-Screen-Layer.png` | Place one transparent PNG above the footage at full size. |
| A camera and chat scene | `Just-Chatting.png` | Place the camera below the PNG and the chat source above it. |
| A small camera over a shared screen | `Screen-Share.png` | Use the lower-right cutout. The rest of the screen stays clear. |
| An animated lower third | `Name.webm` or `Name-Blank.webm` | Play once, restart on activation and hide when finished. Use the matching PNG for a still. |

The [15 finished MP4s](Scenes/) each run for 12 seconds at 24 fps. The seasonal folders hold the stills, transparent layers and six-second, 30 fps VP9 name cards with alpha. A player that ignores transparency may show black around the card. Check the result over your footage in OBS.

## Place the elements

Measure pixels from the top-left of a 1920 × 1080 canvas. Keep your sources at the same aspect ratio. Double all coordinates and sizes for a 4K timeline.

| Element | Left | Top | Width | Height |
| --- | ---: | ---: | ---: | ---: |
| Recommended video | 1104 | 126 | 640 | 360 |
| Channel subscribe circle | 132 | 633 | 300 | 300 |
| Just Chatting camera | 72 | 288 | 1280 | 720 |
| Chat text | 1420 | 390 | 412 | 596 |
| Screen Share camera | 1400 | 700 | 448 | 252 |

The video and channel targets are centred at (1424, 306) and (282, 783). Align the Studio elements inside the frames, then check the saved preview. The artwork alone has no clickable areas.

For a blank title use Dank Mono Bold at (115, 511) and Dank Mono Italic at (115, 664), measured to the baseline. Keep the first line within 805 px and the second within 755 px. Start at 162 and 139 px respectively and reduce the type size for longer words.

For a guest card, use Dank Mono Bold 57 px at (307, 886) and Regular 37 px at (307, 936). Keep each line within 410 px. Set your guest’s name in `#FCFCFA` and use the season’s accent for the second line. Show the text from 1.1 to 4.9 seconds. Hold the frame at 2.5 seconds to extend the card.

| Christmas | Winter | Spring | Summer | Autumn |
| --- | --- | --- | --- | --- |
| `#FF6188` | `#78DCE8` | `#AB9DF2` | `#A9DC76` | `#FC9867` |

## Rebuild or personalise

Use Python 3.11 or newer, Pillow, FFmpeg with libvpx-vp9 and libx264, and ffprobe. Only [the renderer](render.py) needs licensed Dank Mono files. Set `DANK_MONO_DIR` to the directory containing `DankMono-Bold.ttf`, `DankMono-Regular.ttf` and `DankMono-Italic.ttf`. Finished media has the lettering baked in.

Set `ART` to the parent of the five seasonal artwork folders. Each folder supplies its own desktop PNG, square leaf PNG and optional landscape MP4. For example, Christmas uses `Christmas/Maple-Christmas-Desktop.png`, `Christmas/Maple-Christmas-Leaf.png` and `Christmas/Maple-Christmas-Loop.mp4`. Run the commands from this directory, choosing a fresh output path to keep earlier renders.

```sh
ART=..
python3 render.py "$ART" ./Rebuilt --webm
python3 export.py ./Rebuilt ./Rebuilt --loops "$ART"
python3 verify.py ./Rebuilt
```

[The checker](verify.py) decodes the alpha channel, checks clear entry and exit frames and measures the camera openings. [The exporter](export.py) builds thumbnails and combines the three overlays with each matching loop. Omit `--loops "$ART"` to export only thumbnails.

To make one guest edition, pass `--season Winter` to each command and add `--name "Guest name" --handle "@guest" --title "Winter" --subtitle "field notes"` to the first command. These options change the name card and headline. The channel signature stays Maplepreneur.

© 2026 Maplepreneur™. Please [ask before reusing the artwork](https://x.com/Maplepreneur). Third-party names and marks belong to their respective owners. The licensed Dank Mono typeface is distributed separately by its creator.
