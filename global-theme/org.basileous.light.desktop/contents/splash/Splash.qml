// Basileous boot splash. ksplashqml sets `stage` from 1 to 6 while Plasma starts.
import QtQuick 2.15

Rectangle {
    id: root
    color: "#f8f3f3"

    property int stage: 0

    Item {
        id: content
        anchors.centerIn: parent
        width: 360
        height: logo.height + title.height + track.height + 64
        opacity: 0

        Image {
            id: logo
            anchors.horizontalCenter: parent.horizontalCenter
            source: "images/logo.png"
            width: 128
            height: 128
            sourceSize.width: 256
            sourceSize.height: 256
            smooth: true
        }

        Text {
            id: title
            anchors.top: logo.bottom
            anchors.topMargin: 24
            anchors.horizontalCenter: parent.horizontalCenter
            text: "BASILEOUS"
            color: "#1c1415"
            font.pixelSize: 22
            font.letterSpacing: 8
        }

        Rectangle {
            id: track
            anchors.top: title.bottom
            anchors.topMargin: 32
            anchors.horizontalCenter: parent.horizontalCenter
            width: 240
            height: 4
            radius: 2
            color: "#e5dbdc"

            Rectangle {
                id: fill
                anchors.left: parent.left
                anchors.verticalCenter: parent.verticalCenter
                height: parent.height
                radius: parent.radius
                color: "#d6234a"
                width: parent.width * Math.min(Math.max(root.stage, 0), 6) / 6
                Behavior on width {
                    NumberAnimation { duration: 600; easing.type: Easing.OutCubic }
                }
            }
        }
    }

    OpacityAnimator {
        id: fadeIn
        target: content
        from: 0
        to: 1
        duration: 800
        easing.type: Easing.InOutQuad
        running: true
    }
}
