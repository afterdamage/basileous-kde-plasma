# Basileous for KDE Plasma

Dark and light [Basileous](https://basileous.com) colour schemes for KDE Plasma.

![Basileous Dark and Light — mock preview](preview.png)

*The preview is a drawn mockup of where each colour role lands, not a screenshot of Plasma.*

## Install

```bash
git clone https://github.com/afterdamage/basileous-kde-plasma
mkdir -p ~/.local/share/color-schemes
cp basileous-kde-plasma/Basileous*.colors ~/.local/share/color-schemes/
plasma-apply-colorscheme BasileousDark   # or BasileousLight
```

You can also pick them in **System Settings → Colours & Themes → Colours**. With the Breeze Plasma style and Breeze window decorations, the panels, widgets and title bars all take these colours too.

For the terminal, see [basileous-konsole](https://github.com/afterdamage/basileous-konsole).

## Colour roles

| Role | Dark | Light |
|---|---|---|
| Window | `#150c0d` stain | `#f8f3f3` stained cream |
| View (lists, text fields) | `#100a0b` | `#fffbfb` |
| Button | `#1e1214` | `#fffbfb` |
| Header (title bar, toolbar) | `#100a0b` | `#efe7e8` |
| Tooltip | `#0b0708` | `#fffbfb` |
| Complementary (lock screen, OSDs) | `#0b0708` | `#0b0708` (always dark, as in Breeze Light) |
| Selection | `#ff4d6d` blood, dark text | `#d6234a` blood, white text |
| Selection alternate | `#3f1820` oxblood | `#f2d0d6` oxblood |
| Focus / hover outline | blood / `bright_red` | blood / `bright_red` |

Text roles in every group:

| Role | Colour |
|---|---|
| Normal | `foreground` |
| Inactive | `muted` |
| Active | ember (orange) |
| Link | sapphire |
| Visited | amethyst |
| Positive | absinthe |
| Neutral | gold |
| Negative | blood |

Selected items use the bright blood accent, not oxblood, because Breeze also draws checkboxes, sliders and progress bars in the selection colour, and oxblood nearly disappears against the background. Oxblood is the softer secondary highlight.

Brown and cyan from the full palette aren't used: Plasma doesn't have a colour role that fits either of them.

## Regenerating

The schemes are generated from the palette in `tools/generate.py`. After you edit it, run this from the repo root:

```bash
python3 tools/generate.py --report   # writes the .colors files and prints text contrast per group
python3 tools/preview.py             # redraws preview.png (needs Pillow)
```

## License

MIT — see [LICENSE](LICENSE).
