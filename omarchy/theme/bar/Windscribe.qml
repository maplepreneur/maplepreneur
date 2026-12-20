// Maplepreneur icon for the optional Omarchy Windscribe service.
import QtQuick
import Quickshell
import qs.Commons
import qs.Commons as Commons
import qs.Ui

// The bar may instantiate this on multiple screens. Only the service talks to Windscribe.
BarWidget {
  id: root
  moduleName: "io.github.maplepreneur.omarchy-windscribe"
  readonly property var vpn: bar && bar.shell && typeof bar.shell.serviceFor === "function"
                             ? bar.shell.serviceFor(moduleName) : null
  function configure() { if (vpn) vpn.settings = settings }
  onVpnChanged: configure()
  onSettingsChanged: configure()
  implicitWidth: button.implicitWidth
  implicitHeight: button.implicitHeight

  BarIconButton {
    id: button
    anchors.fill: parent
    bar: root.bar
    tooltipText: "Windscribe · " + (root.vpn ? root.vpn.summary : "Service unavailable")
    readonly property bool mapleAlert: !!(root.vpn && (root.vpn.wifi.active || root.vpn.attention))
    readonly property bool mapleBusy: !!(root.vpn && root.vpn.working)
    readonly property bool mapleActive: !!(root.vpn && root.vpn.connected)
    iconComponent: Component { Item {} }
    Image {
      anchors.centerIn: parent
      width: 16
      height: 16
      smooth: false
      scale: parent.pressScale
      opacity: button.mapleActive || button.mapleBusy || button.mapleAlert ? 1 : 0.58
      source: Qt.resolvedUrl("art/app-Windscribe.png")
    }
    Rectangle {
      visible: button.mapleAlert || button.mapleBusy || button.mapleActive
      anchors.horizontalCenter: parent.horizontalCenter
      y: Math.min(parent.height - height, Math.round(parent.height / 2) + 8)
      width: button.mapleBusy && !button.mapleAlert ? 6 : 10
      height: 2
      color: button.mapleAlert ? "#FF6188" : button.mapleBusy ? "#FFD866" : "#A9DC76"
    }
    onPressed: buttonCode => {
      if (!root.vpn) {
        Quickshell.execDetached(["omarchy-shell", root.moduleName, "open"])
      } else if (buttonCode === Qt.MiddleButton) root.vpn.refresh()
      else if (buttonCode === Qt.RightButton) root.vpn.quickAction()
      else root.vpn.open()
    }
  }
}
