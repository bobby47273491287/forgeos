import QtQuick
Rectangle {
    id: root
    property int stage: 0
    color: "#24282d"
    Column {
        anchors.centerIn: parent; spacing: 18
        Text { text: "ForgeOS"; color: "#e0e3e7"; font.pixelSize: 30; anchors.horizontalCenter: parent.horizontalCenter }
        Rectangle { width: 120; height: 2; color: "#42484f"
            Rectangle { width: parent.width * Math.min(root.stage / 6, 1); height: 2; color: "#8ba6c2" }
        }
    }
}
