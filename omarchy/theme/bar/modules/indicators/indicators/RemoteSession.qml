import QtQuick
import qs.Commons as Commons
import qs.Ui

BarIndicator {
  id: root
  iconComponent: Component { Item {} }
  Image {
    anchors.horizontalCenter: parent.horizontalCenter
    anchors.verticalCenter: parent.verticalCenter
    width: 16
    height: 16
    smooth: false
    scale: parent.pressScale
    source: Qt.resolvedUrl("../../../art/" + ("remote") + ".png")
  }

  readonly property var remoteSessionService: bar?.shell?.firstPartyServiceFor("omarchy.remote-session")
  readonly property var peers: remoteSessionService && Array.isArray(remoteSessionService.peers) ? remoteSessionService.peers : []

  active: remoteSessionService ? remoteSessionService.active : false
  activeText: "󰢹"
  activeTooltipText: peers.length > 0 ? Commons.I18n.t("bar.remoteSessionFrom").arg(peers.join(", ")) : Commons.I18n.t("bar.remoteSession")
  useActiveColor: true
  activeColor: Commons.Color.urgent
  revealWhenInactive: false
  pressable: false

  Connections {
    target: root.indicatorHost
    ignoreUnknownSignals: true
    function onRefreshRequested() {
      if (root.remoteSessionService) root.remoteSessionService.refresh()
    }
  }
}
