import QtQuick
import qs.Commons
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
    source: Qt.resolvedUrl("../../../art/" + ("nightlight") + ".png")
  }

  readonly property var nightlightService: bar?.shell?.firstPartyServiceFor("omarchy.nightlight")

  active: nightlightService ? nightlightService.enabled : false
  activeText: "󰔎"
  inactiveText: "󰔎"
  activeTooltipText: I18n.t("bar.dayLight")
  inactiveTooltipText: I18n.t("bar.nightLight")

  function toggle() {
    if (root.nightlightService) root.nightlightService.setNightlight(!root.active)
  }

  onPressed: function() { root.toggle() }
}
