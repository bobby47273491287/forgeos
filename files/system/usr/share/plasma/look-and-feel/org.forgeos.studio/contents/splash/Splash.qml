import QtQuick
Rectangle {
    id: root
    property int stage: 0
    color: "#101718"
    Image { anchors.fill: parent; source: "/usr/share/wallpapers/ForgeOS/contents/images/3840x2160.jpg"; fillMode: Image.PreserveAspectCrop; opacity: 0.28 }
    Column {
        anchors.centerIn: parent; spacing: 28
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: "forgeOS"; color: "#a1f3c9"; font.pixelSize: 76; font.weight: Font.DemiBold }
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: "YOUR SPACE TO PLAY AND MAKE"; color: "#d6e9df"; font.pixelSize: 16; font.letterSpacing: 3 }
        Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 200; height: 4; radius: 2; color: "#30473c"
            Rectangle { width: Math.max(12, parent.width * Math.min(root.stage / 6, 1)); height: parent.height; radius: 2; color: "#a1f3c9"; Behavior on width { NumberAnimation { duration: 180 } } }
        }
    }
}
