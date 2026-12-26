# Maplepreneur Files

[Download for Sublime Text](https://github.com/maplepreneur/maplepreneur/raw/refs/heads/main/icons/editor/Maplepreneur%20Files.sublime-package) · [Download for VS Code](https://github.com/maplepreneur/maplepreneur/raw/refs/heads/main/icons/editor/Maplepreneur-Files.vsix) · [Browse 217 designs](https://maplepreneur.github.io/maplepreneur/?set=code-files) · [Coverage](coverage.md) · [JSON associations](files.json)

![A selection of web source file icons](../Sheets/Maplepreneur-Icon-Sheet-56.png)

## Use in Sublime Text

1. [Download Maplepreneur Files.sublime-package](https://github.com/maplepreneur/maplepreneur/raw/refs/heads/main/icons/editor/Maplepreneur%20Files.sublime-package). In Sublime Text, choose **Preferences → Browse Packages** and go up one level. Place the unopened file inside **Installed Packages**.
2. In **Preferences → Settings**, add the following entry inside your user settings object. Keep a copy of any existing value so you can restore it.

```json
"file_icon_theme": "Maplepreneur Files.sublime-file-icons"
```

3. Open a folder and look for the coloured file badges. If your UI theme also provides icons, its [file icon rules](https://www.sublimetext.com/docs/themes.html#file-icon-themes) can take precedence. For a clean test, try the Default Dark theme. To undo, restore the previous setting and remove this package.

This package contains only PNGs and filename associations. It includes 16, 32 and 48 px artwork. Folder states belong to the UI theme in Sublime Text. The standalone **file_icon_theme** setting was tested with Sublime Text build 4215.

## Use in VS Code

1. Download the VSIX above. In the Command Palette, run **Extensions: Install from VSIX…** and choose the downloaded file.
2. Run **Preferences: File Icon Theme** and choose **Maplepreneur Files**.
3. Open a project containing files like `package.json`, `app.tsx`, `main.blood` and `routes.rb`. Use the same command to restore your previous file icon theme.

The extension contributes a [file icon theme](https://code.visualstudio.com/api/extension-guides/file-icon-theme) using static SVGs. It contains no executable extension code. It leaves syntax colours, fonts and settings alone. VS Code exposes four folder states. Two additional selected-folder illustrations are available in the map for other clients.

## Use in other tools

Read [files.json](files.json) to map a filename to a Maplepreneur stem. Compare the lowercase basename with `fileNames` first. Then try `fileExtensions` from the longest suffix to the shortest. For `profile.test.tsx` try `test.tsx` before `tsx`. Use `languageIds` when the name is inconclusive. The [reference implementation](verify.py) includes examples.

For `FileRuby`, use [Maple-FileRuby.svg](../SVG/Maple-FileRuby.svg) or [Maple-FileRuby.png](../PNG/Maple-FileRuby.png). For class names and aliases, match the stem to `name` in [icons.json](../web/icons.json). In the [picker](https://maplepreneur.github.io/maplepreneur/?q=.rb) try `.rb`, `config/routes.rb` or `Gemfile`. For a blog post, paste `![[Maple-FileRuby.png|64]]` or `![[Maple-FileRuby-Motion.gif|64]]` into your vault after adding those files.

## Rebuild

For Sublime Text, use Python 3.10 or later with Pillow installed and run `python3 sublime.py`. The generator reads the native file artwork and draws compact letterforms for the 16 px sidebar badges.

From this directory, run `python3 verify.py --png ../PNG`. To rebuild the VSIX, install [@vscode/vsce](https://github.com/microsoft/vscode-vsce) on your PATH and run `python3 build.py`. The build checks the packaged files against the shared map and the original SVGs.

© 2026 Maplepreneur™. You may use the theme in your editor. Please ask before redistributing the artwork. Third-party names and marks belong to their owners.
