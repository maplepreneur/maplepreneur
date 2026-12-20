import Quickshell
import Quickshell.Io
import QtQuick
import QtMultimedia

// OWE uses the same landscape texture on every output. Keep the cabin centered
// on the rotated monitor, using the matching portrait render from this theme.
Item {
  id: root
  readonly property string directory: Quickshell.env("HOME") + "/.local/state/omarchy/current/theme/backgrounds/"
  readonly property string still: directory + "2-cabin-portrait-4k.png"
  readonly property string moviePath: directory + "loops/2-cabin-portrait-4k.mp4"
  readonly property string primary: directory + "loops/1-lakeside-4k.mp4"

  function playback() {
    return { path: moviePath, position: player.position, playing: player.playing, error: player.errorString }
  }

  Image {
    anchors.fill: parent
    source: "file://" + root.still
    fillMode: Image.PreserveAspectCrop
    asynchronous: true
    sourceSize: Qt.size(width, height)
  }

  VideoOutput {
    id: output
    anchors.fill: parent
    fillMode: VideoOutput.PreserveAspectCrop
  }

  MediaPlayer {
    id: player
    source: "file://" + root.moviePath
    videoOutput: output
    loops: MediaPlayer.Infinite
    onErrorOccurred: function(error, message) {
      console.warn("Maplepreneur portrait loop:", message)
    }
  }

  // Follow OWE's pause policy, including manual pause, idle and fullscreen.
  // The loader owns this connection and timer only while this loop is active.
  Socket {
    id: renderer
    path: Quickshell.env("XDG_RUNTIME_DIR") + "/owe/owed.sock"
    onConnectionStateChanged: query()
    function query() {
      if (!connected) return
      write('{"cmd":"render-status"}\n')
      flush()
    }
    parser: SplitParser {
      onRead: function(data) {
        let info
        try { info = JSON.parse(data) } catch (e) { return }
        if (!info.ready || info.path !== root.primary || info.intro) {
          if (player.playing) player.pause()
          return
        }
        if (info.paused && player.playing) player.pause()
        else if (!info.paused && !player.playing) player.play()
        const target = Math.round(1000 * info.time_pos)
        const distance = Math.abs(target - player.position)
        if (player.seekable && target >= 0 && target < player.duration &&
            Math.min(distance, player.duration - distance) > 260)
          player.position = target
      }
    }
  }
  Timer {
    interval: 500
    running: true
    repeat: true
    triggeredOnStart: true
    onTriggered: {
      if (renderer.connected) renderer.query()
      else renderer.connected = true
    }
  }
}
