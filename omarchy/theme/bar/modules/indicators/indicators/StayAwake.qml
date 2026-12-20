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
    source: Qt.resolvedUrl("../../../art/" + ("coffee") + ".png")
  }

  readonly property var idleService: bar?.shell?.firstPartyServiceFor("omarchy.idle")

  active: idleService ? idleService.stayAwake : false
  // A mug without a saucer, which drew a line under the cup.
  activeText: ""
  inactiveText: ""
  activeTooltipText: I18n.t("bar.allowIdleLock")
  inactiveTooltipText: I18n.t("bar.stayAwake")

  function toggle() {
    if (root.idleService) root.idleService.setIdleEnabled(root.active)
  }

  onPressed: function() { root.toggle() }
}
