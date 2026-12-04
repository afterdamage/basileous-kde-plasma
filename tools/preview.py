"""Render a mock KDE window for each Basileous Plasma scheme (preview only)."""
import sys
from PIL import Image, ImageDraw, ImageFont

import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate import DARK, LIGHT, build  # noqa: E402

F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font, bold, small = ImageFont.truetype(F, 15), ImageFont.truetype(FB, 15), ImageFont.truetype(F, 13)

W, H = 640, 420


def window(name, pal):
    _, g = build(name, pal, DARK)
    img = Image.new("RGB", (W, H), g["Window"]["BackgroundNormal"])
    d = ImageDraw.Draw(img)
    hdr, win, view, btn, sel = (g[k] for k in ("Header", "Window", "View", "Button", "Selection"))

    # header / titlebar + toolbar
    d.rectangle([0, 0, W, 76], fill=hdr["BackgroundNormal"])
    d.text((16, 12), f"Basileous {name} — Dolphin", font=bold, fill=hdr["ForegroundNormal"])
    for i, c in enumerate((pal["muted"], pal["muted"], pal["accent"])):
        d.ellipse([W - 80 + i * 24, 14, W - 66 + i * 24, 28], fill=c)
    for i, label in enumerate(("Back", "Forward", "Split")):
        x = 16 + i * 92
        d.rounded_rectangle([x, 42, x + 82, 68], 5, fill=btn["BackgroundNormal"],
                            outline=pal["muted"] if i else btn["DecorationFocus"])
        d.text((x + 12, 47), label, font=small, fill=btn["ForegroundNormal"])
    d.line([0, 76, W, 76], fill=win["BackgroundAlternate"])

    # sidebar (window bg)
    places = ["Home", "Documents", "Downloads", "Music", "Trash"]
    for i, p in enumerate(places):
        y = 92 + i * 30
        if i == 1:
            d.rounded_rectangle([8, y - 4, 160, y + 22], 4, fill=sel["BackgroundAlternate"])
        d.text((20, y), p, font=font, fill=win["ForegroundNormal"] if i != 4 else win["ForegroundInactive"])

    # view with alternating rows + selected row
    vx = 172
    d.rectangle([vx, 77, W, H - 40], fill=view["BackgroundNormal"])
    files = ["README.md", "omarchy.toml", "basileous.png", "notes.txt", "drafts/", "cover.svg", "theme.colors"]
    for i, f in enumerate(files):
        y = 84 + i * 32
        bg = view["BackgroundAlternate"] if i % 2 else view["BackgroundNormal"]
        fg = view["ForegroundNormal"]
        if i == 2:
            bg, fg = sel["BackgroundNormal"], sel["ForegroundNormal"]
        d.rectangle([vx, y, W, y + 32], fill=bg)
        d.text((vx + 16, y + 7), f, font=font, fill=fg)
        d.text((W - 110, y + 7), f"{(i + 3) * 7} KiB", font=small,
               fill=fg if i == 2 else view["ForegroundInactive"])

    # status bar with role samples
    y = H - 30
    x = 16
    for label, key in (("Link", "ForegroundLink"), ("Visited", "ForegroundVisited"),
                       ("Active", "ForegroundActive"), ("Positive", "ForegroundPositive"),
                       ("Neutral", "ForegroundNeutral"), ("Negative", "ForegroundNegative"),
                       ("Inactive", "ForegroundInactive")):
        d.text((x, y), label, font=small, fill=win[key])
        x += d.textlength(label, font=small) + 18
    return img


if __name__ == "__main__":
    out = Image.new("RGB", (W * 2 + 24, H + 24), "#808080")
    out.paste(window("Dark", DARK), (8, 12))
    out.paste(window("Light", LIGHT), (W + 16, 12))
    out.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "preview.png"))
    print("ok")
