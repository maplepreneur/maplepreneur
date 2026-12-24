"""Small, version-checked additions to Maplepreneur's installed Quickshell widgets.

Keep the user's choice of portrait monitor and preserve any unrelated custom code.
The installer stores the original QML and checks the installed files on restore.
"""

import json

SEASONS = ("christmas", "winter", "spring", "summer", "autumn")
STEMS = {season: f"{i}-maple-{season}" for i, season in enumerate(SEASONS, 3)}
PAIRS = json.dumps(list(STEMS.values()))


def edit(text, old, new):
    if text.count(old) != 1:
        raise ValueError("Unexpected Maplepreneur plugin version. No QML was changed.")
    return text.replace(old, new)


def background(text):
    # The selected wallpaper is authoritative, including menu, shortcut and
    # theme-set changes. Share only a validated stem with the bar widget.
    token = '  property string secondaryBackground: ""'
    text = edit(text, token, token + '''
  readonly property string lakeStem: {
    const prefix = currentThemeBackgrounds + "/"
    if (!displayedBackground.startsWith(prefix) || !displayedBackground.endsWith(".png")) return ""
    const name = displayedBackground.slice(prefix.length, -4)
    return STEMS.includes(name) ? name : ""
  }
  readonly property string lakePortrait: lakeStem
      ? currentThemeBackgrounds + "/portraits/" + lakeStem + ".png" : secondaryBackground
  readonly property string lakeLoop: currentThemeBackgrounds + "/loops/" + (lakeStem || "1-lakeside-4k") + ".mp4"
  FileView {
    id: mapleSelection
    path: root.stateHome + "/omarchy/maplepreneur-season/visible"
    preload: false
  }
  onDisplayedBackgroundChanged: Qt.callLater(function() {
    if (lakeStem || displayedBackground === currentThemeBackgrounds + "/1-lakeside-4k.png"
                 || displayedBackground === currentThemeBackgrounds + "/2-cabin-portrait-4k.png")
      mapleSelection.setText(lakeStem + "\\n")
  })'''.replace("STEMS", PAIRS))
    text = edit(text, 'lakesideStill: displayedBackground === currentThemeBackgrounds + "/1-lakeside-4k.png"',
                'lakesideStill: (lakeStem !== "" || displayedBackground === currentThemeBackgrounds + "/1-lakeside-4k.png")')
    text = edit(text, 'info.path === root.currentThemeBackgrounds + "/loops/1-lakeside-4k.mp4"',
                'info.path === root.lakeLoop')
    text = edit(text, 'panelDisplayedBackground: isSecondary && root.secondaryBackground',
                'panelDisplayedBackground: isSecondary && root.lakePortrait')
    text = edit(text, '? root.secondaryBackground', '? root.lakePortrait')
    text = edit(text, '!isSecondary || !root.secondaryBackground', '!isSecondary || !root.lakePortrait')
    text = edit(text, 'secondaryBackground: root.secondaryBackground', 'secondaryBackground: root.lakePortrait')
    return edit(text, '''          && root.displayedBackground === root.currentThemeBackgrounds + "/1-lakeside-4k.png"
          && root.secondaryBackground === root.currentThemeBackgrounds + "/2-cabin-portrait-4k.png"
        source: Qt.resolvedUrl("MaplePortrait.qml")''', '''          && (root.lakeStem !== "" || (root.displayedBackground === root.currentThemeBackgrounds + "/1-lakeside-4k.png"
          && root.secondaryBackground === root.currentThemeBackgrounds + "/2-cabin-portrait-4k.png"))
        source: Qt.resolvedUrl("MaplePortrait.qml")
        onLoaded: item.season = Qt.binding(function() { return root.lakeStem })''')


def portrait(text):
    text = edit(text, '  readonly property string still: directory + "2-cabin-portrait-4k.png"',
                '''  property string season: ""
  readonly property string still: directory + (season ? "portraits/" + season + ".png" : "2-cabin-portrait-4k.png")''')
    text = edit(text, 'directory + "loops/2-cabin-portrait-4k.mp4"',
                'directory + (season ? "portraits/loops/" + season + ".mp4" : "loops/2-cabin-portrait-4k.mp4")')
    return edit(text, 'directory + "loops/1-lakeside-4k.mp4"',
                'directory + "loops/" + (season || "1-lakeside-4k") + ".mp4"')


def logo(text):
    text = edit(text, 'import QtQuick', 'import QtQuick\nimport Quickshell\nimport Quickshell.Io')
    text = edit(text, '  WidgetButton {', '''  readonly property string mapleHome: Quickshell.env("HOME") + "/.local/state/omarchy/"
  FileView {
    id: selection
    path: root.mapleHome + "maplepreneur-season/visible"
    watchChanges: true
    onFileChanged: reload()
  }
  readonly property string leafName: selection.text().trim()

  WidgetButton {''')
    return edit(text, 'source: Qt.resolvedUrl("maple-leaf.svg")',
                '''source: STEMS.includes(root.leafName)
        ? "file://" + root.mapleHome + "current/theme/backgrounds/leaves/" + root.leafName + ".svg"
        : Qt.resolvedUrl("maple-leaf.svg")'''.replace("STEMS", PAIRS))
