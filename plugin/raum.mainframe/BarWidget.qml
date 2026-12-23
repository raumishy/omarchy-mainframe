// Mainframe: 90s movie-hacker mode on the Omarchy bar. By Raum & Wren, MIT.
// Left click: the panel. Right click: jack in / log off.
// It runs the `mainframe` command; nothing here touches the network or reads untrusted text.
import QtQuick
import Quickshell
import Quickshell.Io
import qs.Commons
import qs.Commons as Commons
import qs.Ui

BarWidget {
  id: root
  moduleName: "raum.mainframe"
  implicitWidth: button.implicitWidth
  implicitHeight: button.implicitHeight

  property bool popupOpen: false
  property bool jackedIn: false
  readonly property string cmd: Quickshell.env("HOME") + "/.local/bin/mainframe"
  function close() { popupOpen = false }

  Translations { id: strings; directory: Qt.resolvedUrl("i18n") }

  // Ask the command whether we're in. Runs only on load, when the panel opens, and after a toggle.
  function refresh() { if (!statusProc.running) statusProc.running = true }
  Process {
    id: statusProc
    command: [root.cmd, "status"]
    stdout: SplitParser { onRead: data => root.jackedIn = data.indexOf("IN THE MAINFRAME") >= 0 }
  }
  Timer { id: settle; interval: 10000; onTriggered: root.refresh() }
  Component.onCompleted: refresh()

  function toggle() {
    // Run it as its own job: switching themes reloads this shell, which would cut a child process off mid-way.
    root.bar.run("setsid uwsm-app -- " + root.cmd + (root.jackedIn ? " off" : " on"))
    root.jackedIn = !root.jackedIn
    settle.restart()
  }
  function inTerminal(sub) {
    root.popupOpen = false
    root.bar.run("setsid uwsm-app -- xdg-terminal-exec --app-id=org.omarchy.mainframe --title=MAINFRAME -e " + root.cmd + " hold " + sub)
  }

  WidgetButton {
    id: button
    anchors.fill: parent
    bar: root.bar
    text: "\u{F05F9}"
    active: root.jackedIn
    tooltipText: root.jackedIn ? strings.t("tooltip.in") : strings.t("tooltip.out")
    onPressed: function(mouseButton) {
      if (mouseButton === Qt.RightButton) { root.toggle() }
      else { root.popupOpen = !root.popupOpen; if (root.popupOpen) root.refresh() }
    }
  }

  PopupCard {
    id: popup
    anchorItem: root
    bar: root.bar
    owner: root
    open: root.popupOpen
    contentWidth: popup.fittedContentWidth(Style.space(260))
    contentHeight: popup.fittedContentHeight(column.implicitHeight)

    Column {
      id: column
      width: parent.width
      spacing: Style.space(8)

      Text {
        textFormat: Text.PlainText
        text: strings.t("title")
        color: Commons.Color.accent
        font.family: Style.font.family
        font.pixelSize: Style.font.subtitle
        font.bold: true
        font.letterSpacing: 4
      }
      Text {
        textFormat: Text.PlainText
        text: root.jackedIn ? strings.t("status.in") : strings.t("status.out")
        color: Commons.Color.popups.text
        font.family: Style.font.family
        font.pixelSize: Style.font.body
      }
      Button {
        width: parent.width
        bordered: true
        text: root.jackedIn ? strings.t("button.logoff") : strings.t("button.jackin")
        onClicked: root.toggle()
      }
      Row {
        width: parent.width
        spacing: Style.space(6)
        Button { width: (parent.width - 2 * parent.spacing) / 3; bordered: true; text: strings.t("button.crack"); onClicked: root.inTerminal("crack") }
        Button { width: (parent.width - 2 * parent.spacing) / 3; bordered: true; text: strings.t("button.rain"); onClicked: root.inTerminal("rain") }
        Button { width: (parent.width - 2 * parent.spacing) / 3; bordered: true; text: strings.t("button.enhance"); onClicked: root.inTerminal("enhance") }
      }
      Text {
        width: parent.width
        wrapMode: Text.WordWrap
        textFormat: Text.PlainText
        text: strings.t("footer")
        color: Commons.Color.popups.text
        opacity: 0.6
        font.family: Style.font.family
        font.pixelSize: Style.font.small !== undefined ? Style.font.small : Style.font.body
      }
    }
  }
}
