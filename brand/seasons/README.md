# Five seasons at the lake

[Field guide](Maplepreneur-Seasons.pdf) · [Social layouts](Social/) · [Creator kit](Creator/) · [Set up Omarchy](https://github.com/maplepreneur/maplepreneur/tree/main/omarchy/seasons) · [Obsidian gallery](https://publish.obsidian.md/maplepreneur/notes/maplepreneur-seasons) · [Original artwork](https://github.com/maplepreneur/maplepreneur/tree/main/brand/lakeside)

[![A year at the lake with five maple leaf designs](Seasonal-Preview.png)](Maplepreneur-Seasons.pdf)

The red canoe stays tied to the dock. The glow in the cabin windows stays warm even in January. Choose a scene, then use its leaf and accent on your profile, post or stream.

| Lake | Leaf | Edition | Accent |
| --- | --- | --- | --- |
| [<img src="Christmas/Maple-Christmas-Header.png" alt="Christmas on the lake" width="300">](Christmas/Maple-Christmas-Desktop.png) | [<img src="Christmas/Maple-Christmas-Profile.png" alt="Christmas leaf" width="56">](Christmas/Maple-Christmas-Leaf.svg) | **[Christmas](Christmas/)** · Snow falls past the gold star and lights on the eaves. | `#FF6188` |
| [<img src="Winter/Maple-Winter-Header.png" alt="Winter on the lake" width="300">](Winter/Maple-Winter-Desktop.png) | [<img src="Winter/Maple-Winter-Profile.png" alt="Winter leaf" width="56">](Winter/Maple-Winter-Leaf.svg) | **[Winter](Winter/)** · The northern lights ripple above a snow-covered spruce forest. | `#78DCE8` |
| [<img src="Spring/Maple-Spring-Header.png" alt="Spring on the lake" width="300">](Spring/Maple-Spring-Desktop.png) | [<img src="Spring/Maple-Spring-Profile.png" alt="Spring leaf" width="56">](Spring/Maple-Spring-Leaf.svg) | **[Spring](Spring/)** · Petals drift over a pink sunrise and fresh birch leaves. | `#AB9DF2` |
| [<img src="Summer/Maple-Summer-Header.png" alt="Summer on the lake" width="300">](Summer/Maple-Summer-Desktop.png) | [<img src="Summer/Maple-Summer-Profile.png" alt="Summer leaf" width="56">](Summer/Maple-Summer-Leaf.svg) | **[Summer](Summer/)** · Fireflies gather by the shore as the sun drops behind the mountains. | `#A9DC76` |
| [<img src="Autumn/Maple-Autumn-Header.png" alt="Autumn on the lake" width="300">](Autumn/Maple-Autumn-Desktop.png) | [<img src="Autumn/Maple-Autumn-Profile.png" alt="Autumn leaf" width="56">](Autumn/Maple-Autumn-Leaf.svg) | **[Autumn](Autumn/)** · Maple leaves turn in the air above the canoe and copper water. | `#FC9867` |

## Choose the right file

- For a desktop, use **Desktop** at 3840 × 2160 or **Portrait** at 2160 × 3840. The matching **Loop** and **Portrait-Loop** videos are silent, 24 fps, 12 seconds. In OBS add a Media Source and enable Loop. In an editor, join copies with straight cuts.
- On X, upload the **Header** at 1500 × 500 and use **Profile** for the avatar. The 1200 px profile puts the mark inside the circle crop. The small **Leaf** PNG is transparent. The SVG keeps editable pixel paths.
- For a video or stream, open the [Field guide](Maplepreneur-Seasons.pdf) · [Social layouts](Social/) · [Creator kit](Creator/). You’ll find YouTube thumbnails and end screens, Twitch camera and chat cutouts, holding screens, lower thirds and rendered scenes. Leave the item you want people to watch in the clear part of the frame.
- On a site, pair a still with each loop and honour reduced motion. Keep the coral maple leaf on permanent navigation and use one seasonal mark on a campaign.

## Change the desktop

The normal Omarchy picker lists all five backgrounds. Open it with `omarchy theme bg-switcher`. With the [season selector installed](https://github.com/maplepreneur/maplepreneur/tree/main/omarchy/seasons), run `maplepreneur-season christmas`. Replace `christmas` with `winter`, `spring`, `summer`, `autumn` or `original`. The selector remembers your choice.

## Rebuild the art

Copy [Source](Source/) to an empty working folder and open a terminal there. The stills generator uses Blood 0.0.28, ImageMagick (`magick`) and librsvg (`rsvg-convert`). The animation renderer also needs a C++20 compiler, libpng and FFmpeg with libx264.

```sh
blood run --offline --release
bash render.sh Christmas Winter Spring Summer Autumn
```

For one edition, use `blood run --offline --release -- Winter` followed by `bash render.sh Winter`. Find the full-size exports in `kit/Winter/` and the web preview and marks in `vault/`. To check the five vector marks and render a sample kit in a temporary folder, run `blood test --offline --engine native --timeout 120`.

The renderer keeps a fixed camera and draws smoke, water glints, weather and lights on periodic paths. The five paintings are new AI-assisted versions of the original Canadian lakeside illustration. The 4K exports are upscaled from those paintings. No fonts are bundled.

© 2026 Maplepreneur™. Please [ask before reusing the artwork](https://x.com/Maplepreneur).
