# File icon coverage

Maplepreneur recognizes 2,557 filename suffixes, including 391 compound suffixes, 1,570 exact filenames and 459 language IDs. The map uses 217 coding illustrations and 36 existing ones across files and six folder states.

## Which icon wins?

An exact filename takes priority. The longest matching suffix comes next. For example, `package.json` gets the package icon, `menu.component.spec.ts` gets the test icon and `menu.ts` gets TypeScript. Case and parent directories don’t affect those matches.

A filename alone can be ambiguous. The defaults are Objective-C for `.m` and `.mm`, Perl for `.pl`, F# for `.fs`, TypeScript for `.ts` and `.mts`, C headers for `.h`, OpenGL for `.gs` and a polyglot notebook for `.dib`. MATLAB and Prolog have separate language IDs, as well as suffixes such as `.mlx` and `.prolog`. A language ID is useful when a filename gives no answer. Editor support for language IDs, folders and symbolic links varies.

## Comparison with editor themes

All 509 filename and extension entries in [Monokai Pro for Sublime Text](https://monokai.pro/sublime-text) 2.3.1 have a direct match. These represent 482 distinct keys after folding case. The review also covered the package’s 90 syntax preferences and 130 icon families, including its six folder states. Some categories split into more specific designs here. For instance, Sass and SCSS have different icons, as do JSX and TSX.

| Reference | Suffixes recognized | Filenames recognized | Language IDs matched |
| --- | ---: | ---: | ---: |
| [VS Code Seti](https://github.com/microsoft/vscode/blob/ccacff8dda00c96addad72b350801b29376e3993/extensions/theme-seti/icons/vs-seti-icon-theme.json) | 238 / 238 | 101 / 101 | 83 / 83 |
| [Material Icon Theme 5.41.0](https://cdn.jsdelivr.net/npm/material-icon-theme@5.41.0/dist/material-icons.json) | 1,393 / 1,393 | 2,158 / 2,158 | 200 / 200 |
| [vscode-icons 13](https://github.com/vscode-icons/vscode-icons/blob/79db4aed9f78fd24fe25a70b1d13774422af94fe/src/iconsManifest/supportedExtensions.ts) | 1,052 / 1,052 | 2,135 / 2,135 | 235 / 565 |

The comparison uses unique lowercase keys. A recognized filename can use a family icon. For example, a JSON config can match its `.json` suffix. The generic fallback and language detection don’t count toward the filename or suffix totals. Direct key matches alone cover every Seti entry, 1,296 Material suffixes and 771 basenames, and 999 vscode-icons suffixes and 653 basenames.

For Material, the comparison strips directory prefixes. For vscode-icons, the sample includes explicit enabled suffixes and filenames, simple combinations of listed stems and endings, and the [declared language IDs and known extensions](https://github.com/vscode-icons/vscode-icons/blob/79db4aed9f78fd24fe25a70b1d13774422af94fe/src/iconsManifest/languages.ts). The figures describe the cited metadata snapshots. Each editor may apply additional rules. The artwork is original to Maplepreneur.
