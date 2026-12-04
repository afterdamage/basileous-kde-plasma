"""Generate KDE Plasma .colors schemes for Basileous Dark and Light."""
import sys

DARK = dict(
    accent="#ff4d6d", selection="#3f1820", muted="#958a8c",
    background="#150c0d", dark_background="#100a0b",
    darker_background="#0b0708", lighter_background="#1e1214",
    foreground="#eee6e8", dark_foreground="#958a8c",
    light_foreground="#d4cacc", bright_foreground="#ffffff",
    red="#ff4d6d", yellow="#ffd166", orange="#ff8a4c", green="#a6f26b",
    cyan="#4de8e0", blue="#6cb6ff", magenta="#ff6ac1", brown="#935230",
    bright_red="#ff7a92", bright_yellow="#ffdc8c", bright_green="#bcf590",
    bright_cyan="#7aeee8", bright_blue="#b48cff", bright_magenta="#ff8fd0",
)

LIGHT = dict(
    accent="#d6234a", selection="#f2d0d6", muted="#6f6466",
    background="#f8f3f3", dark_background="#efe7e8",
    darker_background="#e5dbdc", lighter_background="#fffbfb",
    foreground="#1c1415", dark_foreground="#6f6466",
    light_foreground="#3d3133", bright_foreground="#000000",
    red="#d6234a", yellow="#946500", orange="#b84a0a", green="#3f7d08",
    cyan="#087a75", blue="#1c66cc", magenta="#c2288a", brown="#7a3f1e",
    bright_red="#b01a3c", bright_yellow="#7a5300", bright_green="#336806",
    bright_cyan="#066461", bright_blue="#7c4ddb", bright_magenta="#a01f72",
)


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def fmt(h):
    return ",".join(str(c) for c in rgb(h))


def fg_roles(p, normal, inactive):
    """The eight foreground roles every colour group carries."""
    return {
        "ForegroundNormal": normal,
        "ForegroundInactive": inactive,
        "ForegroundActive": p["orange"],       # ember
        "ForegroundLink": p["blue"],           # sapphire
        "ForegroundVisited": p["bright_blue"], # amethyst
        "ForegroundNegative": p["red"],        # blood
        "ForegroundNeutral": p["yellow"],      # gold
        "ForegroundPositive": p["green"],      # absinthe
    }


def group(p, bg, alt, normal=None, inactive=None):
    g = {"BackgroundNormal": bg, "BackgroundAlternate": alt,
         "DecorationFocus": p["accent"], "DecorationHover": p["bright_red"]}
    g.update(fg_roles(p, normal or p["foreground"], inactive or p["muted"]))
    return g


def build(name, p, comp):
    """p = this variant's palette, comp = palette for Complementary areas."""
    dark = p is DARK
    groups = {}

    if dark:
        groups["Window"] = group(p, p["background"], p["lighter_background"])
        groups["View"] = group(p, p["dark_background"], p["background"])
        groups["Button"] = group(p, p["lighter_background"], p["background"])
        groups["Header"] = group(p, p["dark_background"], p["background"])
        groups["Header][Inactive"] = group(p, p["background"], p["dark_background"])
        groups["Tooltip"] = group(p, p["darker_background"], p["dark_background"])
    else:
        groups["Window"] = group(p, p["background"], p["dark_background"])
        groups["View"] = group(p, p["lighter_background"], p["background"])
        groups["Button"] = group(p, p["lighter_background"], p["dark_background"])
        groups["Header"] = group(p, p["dark_background"], p["background"])
        groups["Header][Inactive"] = group(p, p["background"], p["dark_background"])
        groups["Tooltip"] = group(p, p["lighter_background"], p["background"])

    # Complementary = contrasting surfaces (lock screen, some OSDs).
    # Always dark, like Breeze Light does it.
    groups["Complementary"] = group(comp, comp["darker_background"],
                                    comp["dark_background"])

    # Selection: blood accent fill. Dark text on Dark, light text on Light,
    # so it stays readable. Oxblood is the alternate (secondary highlight).
    sel_text = p["darker_background"] if dark else p["lighter_background"]
    sel = {"BackgroundNormal": p["accent"],
           "BackgroundAlternate": p["selection"],
           "DecorationFocus": p["accent"],
           "DecorationHover": p["bright_red"]}
    sel.update({k: sel_text for k in fg_roles(p, "", "")})
    groups["Selection"] = sel

    hdr = groups["Header"]["BackgroundNormal"]
    out = [
        "[ColorEffects:Disabled]",
        f"Color={fmt(p['background'])}",
        "ColorAmount=0", "ColorEffect=0",
        "ContrastAmount=0.65", "ContrastEffect=1",
        "IntensityAmount=0.1", "IntensityEffect=2", "",
        "[ColorEffects:Inactive]",
        "ChangeSelectionColor=true",
        f"Color={fmt(p['muted'])}",
        "ColorAmount=0.025", "ColorEffect=2",
        "ContrastAmount=0.1", "ContrastEffect=2",
        "Enable=false",
        "IntensityAmount=0", "IntensityEffect=0", "",
    ]
    for gname in ["Button", "Complementary", "Header", "Header][Inactive",
                  "Selection", "Tooltip", "View", "Window"]:
        out.append(f"[Colors:{gname}]")
        for k in sorted(groups[gname]):
            out.append(f"{k}={fmt(groups[gname][k])}")
        out.append("")
    out += [
        "[General]",
        f"ColorScheme=Basileous{name}",
        f"Name=Basileous {name}",
        "shadeSortColumn=true", "",
        "[KDE]", "contrast=4", "",
        "[WM]",
        f"activeBackground={fmt(hdr)}",
        f"activeBlend={fmt(p['foreground'])}",
        f"activeForeground={fmt(p['foreground'])}",
        f"inactiveBackground={fmt(p['background'])}",
        f"inactiveBlend={fmt(p['muted'])}",
        f"inactiveForeground={fmt(p['muted'])}", "",
    ]
    return "\n".join(out), groups


# --- contrast check -------------------------------------------------------
def lum(h):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


if __name__ == "__main__":
    import os
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    outdir = args[0] if args else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    report = "--report" in sys.argv
    for name, pal in (("Dark", DARK), ("Light", LIGHT)):
        text, groups = build(name, pal, DARK)
        path = f"{outdir}/Basileous{name}.colors"
        with open(path, "w") as f:
            f.write(text)
        print("wrote", os.path.normpath(path))
        if report:
            for gname, g in groups.items():
                bg = g["BackgroundNormal"]
                worst = min((contrast(g[k], bg), k) for k in g
                            if k.startswith("Foreground"))
                print(f"  {gname:18} normal {contrast(g['ForegroundNormal'], bg):5.2f}"
                      f"  worst {worst[0]:5.2f} ({worst[1]})")
