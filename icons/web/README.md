# Maplepreneur interface controls

[Download the kit](https://github.com/maplepreneur/maplepreneur/raw/refs/heads/main/icons/web/Maplepreneur-UI.zip) · [Browse all 192 controls](https://github.com/maplepreneur/maplepreneur/blob/main/icons/gallery/interface-controls.md) · [Live gallery](https://publish.obsidian.md/maplepreneur/notes/maplepreneur-brand-guide#Interface+controls)

Unzip the kit and open [index.html](index.html) locally. Search by name, paste a class such as `fa-solid fa-house`, or filter by task. Choose a size and a background, then copy the HTML, class names, sprite reference, inline SVG or Obsidian embed. The picker also saves individual SVGs. It works offline.

## Add a control

Copy [maple.css](maple.css) into your project. The images are embedded in the stylesheet and require no script, icon font or external requests.

```html
<link rel="stylesheet" href="/assets/maple.css">
<button type="button">
  <span class="mp mp-search" aria-hidden="true"></span> Search
</button>
<button type="button" aria-label="Close">
  <span class="mp mp-xmark" aria-hidden="true"></span>
</button>
```

The native grid is 16 × 16. Icons are one em square by default. Set `--mp-size: 32px` on a control or its parent for a double-size drawing. Use multiples of 16 for the sharpest edges. Give icon-only buttons an accessible name and leave enough space for touch input.

## Move existing markup across

For supported names, replace the library or style class with `mp` and keep the icon name. Both `mp mp-house` and `mp fa-house` select the home icon. For a gradual migration, change one control at a time.

| Action | Existing classes | Maplepreneur classes |
| --- | --- | --- |
| Home | `fa-solid fa-house` | `mp mp-house` |
| Find | `fas fa-magnifying-glass` | `mp mp-search` |
| Menu | `fa fa-bars` | `mp mp-bars` |
| Settings | `fas fa-cog` | `mp mp-gear` |
| Save | `fa-regular fa-floppy-disk` | `mp mp-floppy-disk` |
| Cart | `fas fa-shopping-cart` | `mp mp-cart-shopping` |

The [index](icons.json) lists 192 primary names and 204 additional aliases. Each works with either prefix when the base class is `mp`. Coverage is limited to this set. Font Awesome font glyphs, JavaScript components, animation utilities, weights and brand logos are separate. Check for unsupported names before removing another library.

## Use the SVG sprite

Serve [maple.svg](maple.svg) from the same origin as the page. Use the primary name in the symbol ID. This option also works where a site's image policy blocks the embedded data URLs in the stylesheet.

```html
<a href="/">
  <svg width="16" height="16" aria-hidden="true">
    <use href="/assets/maple.svg#mp-house"></use>
  </svg>
  Home
</a>
```

For one or two icons, use the picker’s inline SVG or a standalone file from the kit’s SVG folder. The PNG folder contains the matching 256 px transparent files. In an Obsidian vault containing the PNGs, paste `![[Maple-UiHome.png|32]]`.

© Maplepreneur™. Original pixel artwork. Please [ask before reusing or redistributing](https://x.com/Maplepreneur). Other names and marks belong to their respective owners.
