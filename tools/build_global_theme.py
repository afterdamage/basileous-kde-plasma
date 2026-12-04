"""Build the Basileous Dark / Light Plasma Global Themes (look-and-feel packages).

Output, relative to the repo root:
  global-theme/org.basileous.dark.desktop/    installable package folders
  global-theme/org.basileous.light.desktop/
  dist/Basileous-Dark-Global-Theme.tar.gz      archives for the KDE Store / kpackagetool
  dist/Basileous-Light-Global-Theme.tar.gz

Run from anywhere:  python3 tools/build_global_theme.py
Needs Pillow for the logo and preview images.
"""
import json
import os
import shutil
import sys
import tarfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
from generate import DARK, LIGHT, build  # noqa: E402
from preview import window  # noqa: E402

AUTHOR = "Vasil Vasilev"
VERSION = "1.0"
WEBSITE = "https://basileous.com"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

VARIANTS = {
    "Dark": dict(pal=DARK, icons="breeze-dark"),
    "Light": dict(pal=LIGHT, icons="breeze"),
}

SPLASH_QML = """\
// Basileous boot splash. ksplashqml sets `stage` from 1 to 6 while Plasma starts.
import QtQuick 2.15

Rectangle {
    id: root
    color: "%(background)s"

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
            color: "%(foreground)s"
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
            color: "%(track)s"

            Rectangle {
                id: fill
                anchors.left: parent.left
                anchors.verticalCenter: parent.verticalCenter
                height: parent.height
                radius: parent.radius
                color: "%(accent)s"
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
"""

DEFAULTS = """\
[kdeglobals][KDE]
widgetStyle=Breeze

[kdeglobals][General]
ColorScheme=Basileous%(name)s

[kdeglobals][Icons]
Theme=%(icons)s

[plasmarc][Theme]
name=default

[kcminputrc][Mouse]
cursorTheme=breeze_cursors

[kwinrc][WindowSwitcher]
LayoutName=org.kde.breeze.desktop

[kwinrc][DesktopSwitcher]
LayoutName=org.kde.breeze.desktop

[kwinrc][org.kde.kdecoration2]
library=org.kde.breeze
theme=Breeze

[KSplashRC][KSplash]
Engine=KSplashQML
Theme=%(id)s
"""

METADATA_DESKTOP = """\
[Desktop Entry]
Comment=%(comment)s
Name=Basileous %(name)s
Type=Service
X-KDE-PluginInfo-Author=%(author)s
X-KDE-PluginInfo-Category=
X-KDE-PluginInfo-License=MIT
X-KDE-PluginInfo-Name=%(id)s
X-KDE-PluginInfo-Version=%(version)s
X-KDE-PluginInfo-Website=%(website)s
X-KDE-ServiceTypes=Plasma/LookAndFeel
X-Plasma-APIVersion=2
X-Plasma-MainScript=defaults
"""


def logo(pal, size=256):
    """Blood-red serif B on a transparent background."""
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.text((size / 2, size / 2 + 4), "B", font=ImageFont.truetype(SERIF, int(size * 0.8)),
           fill=pal["accent"], anchor="mm")
    return img


def desktop_preview(name, pal, w=1920, h=1080):
    """Mock desktop: soft gradient, one window, Plasma panel along the bottom."""
    _, g = build(name, pal, DARK)
    top, bottom = pal["background"], pal["darker_background"]
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    t_rgb = [int(top[i:i + 2], 16) for i in (1, 3, 5)]
    b_rgb = [int(bottom[i:i + 2], 16) for i in (1, 3, 5)]
    for y in range(h):
        t = y / h
        d.line([0, y, w, y], fill=tuple(round(a + (b - a) * t) for a, b in zip(t_rgb, b_rgb)))

    # window with a soft shadow
    win = window(name, pal).resize((1280, 840), Image.LANCZOS)
    shadow = Image.new("RGBA", (1400, 960), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle([60, 60, 1340, 900],
                                     fill=(0, 0, 0, 140 if name == "Dark" else 55))
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    img.paste(shadow, (160, 36), shadow)
    img.paste(win, (220, 80))

    # panel (Breeze Plasma style draws it in Window colours)
    ph = 48
    wnd = g["Window"]
    d.rectangle([0, h - ph, w, h], fill=wnd["BackgroundNormal"])
    d.line([0, h - ph, w, h - ph], fill=wnd["BackgroundAlternate"])
    lg = logo(pal, 40)
    img.paste(lg, (14, h - ph + 4), lg)
    for i in range(4):
        x = 80 + i * 56
        d.rounded_rectangle([x, h - ph + 8, x + 40, h - 8], 6,
                            fill=wnd["BackgroundAlternate"] if i else g["Selection"]["BackgroundAlternate"])
    d.rectangle([80, h - 6, 120, h - 3], fill=pal["accent"])
    f = ImageFont.truetype(SANS_BOLD, 18)
    d.text((w - 24, h - ph / 2), "19:22", font=f, fill=wnd["ForegroundNormal"], anchor="rm")
    for i in range(3):
        cx = w - 120 - i * 34
        d.ellipse([cx - 7, h - ph / 2 - 7, cx + 7, h - ph / 2 + 7], outline=wnd["ForegroundInactive"], width=2)
    return img


def build_variant(name, cfg, outdir, distdir):
    pal = cfg["pal"]
    pid = f"org.basileous.{name.lower()}.desktop"
    pkg = os.path.join(outdir, pid)
    shutil.rmtree(pkg, ignore_errors=True)
    os.makedirs(os.path.join(pkg, "contents", "splash", "images"))
    os.makedirs(os.path.join(pkg, "contents", "previews"))

    comment = f"Basileous {name}: stain, blood and gold. Colours, Breeze style and a Basileous splash."
    meta = {
        "KPackageStructure": "Plasma/LookAndFeel",
        "KPlugin": {
            "Authors": [{"Name": AUTHOR}],
            "Category": "",
            "Description": comment,
            "Id": pid,
            "License": "MIT",
            "Name": f"Basileous {name}",
            "Version": VERSION,
            "Website": WEBSITE,
        },
        "X-Plasma-APIVersion": "2",
    }
    with open(os.path.join(pkg, "metadata.json"), "w") as f:
        json.dump(meta, f, indent=4)
        f.write("\n")
    with open(os.path.join(pkg, "metadata.desktop"), "w") as f:  # Plasma 5
        f.write(METADATA_DESKTOP % dict(comment=comment, name=name, author=AUTHOR,
                                        id=pid, version=VERSION, website=WEBSITE))

    with open(os.path.join(pkg, "contents", "defaults"), "w") as f:
        f.write(DEFAULTS % dict(name=name, icons=cfg["icons"], id=pid))

    # Bundled colour scheme: the Global Themes page applies contents/colors
    colors, _ = build(name, pal, DARK)
    with open(os.path.join(pkg, "contents", "colors"), "w") as f:
        f.write(colors)

    with open(os.path.join(pkg, "contents", "splash", "Splash.qml"), "w") as f:
        f.write(SPLASH_QML % dict(background=pal["background"], foreground=pal["foreground"],
                                  accent=pal["accent"], track=pal["lighter_background"]
                                  if name == "Dark" else pal["darker_background"]))
    logo(pal).save(os.path.join(pkg, "contents", "splash", "images", "logo.png"))

    full = desktop_preview(name, pal)
    full.save(os.path.join(pkg, "contents", "previews", "fullscreenpreview.jpg"), quality=90)
    full.resize((480, 270), Image.LANCZOS).save(os.path.join(pkg, "contents", "previews", "preview.png"))
    shutil.copy(os.path.join(pkg, "contents", "splash", "images", "logo.png"),
                os.path.join(pkg, "contents", "previews", "splash.png"))

    os.makedirs(distdir, exist_ok=True)
    archive = os.path.join(distdir, f"Basileous-{name}-Global-Theme.tar.gz")
    with tarfile.open(archive, "w:gz") as tar:
        tar.add(pkg, arcname=pid)
    print("built", os.path.relpath(pkg, ROOT), "and", os.path.relpath(archive, ROOT))
    return pkg


if __name__ == "__main__":
    out = os.path.join(ROOT, "global-theme")
    dist = os.path.join(ROOT, "dist")
    for name, cfg in VARIANTS.items():
        build_variant(name, cfg, out, dist)
