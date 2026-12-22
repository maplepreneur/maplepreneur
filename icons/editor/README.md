# Maplepreneur Files

[Download for VS Code](https://github.com/maplepreneur/maplepreneur/raw/refs/heads/main/icons/editor/Maplepreneur-Files.vsix) · [Browse 216 designs](https://maplepreneur.github.io/maplepreneur/?set=code-files) · [Coverage](coverage.md) · [JSON associations](files.json)

![A selection of web source file icons](../Sheets/Maplepreneur-Icon-Sheet-56.png)

## Use in VS Code

1. Download the VSIX above. In the Command Palette, run **Extensions: Install from VSIX…** and choose the downloaded file.
2. Run **Preferences: File Icon Theme** and choose **Maplepreneur Files**.
3. Open a project containing files like `package.json`, `app.tsx` and `routes.rb`. Use the same command to restore your previous file icon theme.

The extension contributes a [file icon theme](https://code.visualstudio.com/api/extension-guides/file-icon-theme) using static SVGs. It contains no executable extension code. It leaves syntax colours, fonts and settings alone. VS Code exposes four folder states. Two additional selected-folder illustrations are available in the map for other clients.

## Use in other tools

Read [files.json](files.json) to map a filename to a Maplepreneur stem. Compare the lowercase basename with `fileNames` first. Then try `fileExtensions` from the longest suffix to the shortest. For `profile.test.tsx` try `test.tsx` before `tsx`. Use `languageIds` when the name is inconclusive. The [reference implementation](verify.py) includes examples.

For `FileRuby`, use [Maple-FileRuby.svg](../SVG/Maple-FileRuby.svg) or [Maple-FileRuby.png](../PNG/Maple-FileRuby.png). For class names and aliases, match the stem to `name` in [icons.json](../web/icons.json). In the [picker](https://maplepreneur.github.io/maplepreneur/?q=.rb) try `.rb`, `config/routes.rb` or `Gemfile`. For a blog post, paste `![[Maple-FileRuby.png|64]]` or `![[Maple-FileRuby-Motion.gif|64]]` into your vault after adding those files.

## Rebuild

From this directory, run `python3 verify.py --png ../PNG`. To rebuild the VSIX, install [@vscode/vsce](https://github.com/microsoft/vscode-vsce) on your PATH and run `python3 build.py`. The build checks the packaged files against the shared map and the original SVGs.

© 2026 Maplepreneur™. You may use the theme in your editor. Please ask before redistributing the artwork. Third-party names and marks belong to their owners.
