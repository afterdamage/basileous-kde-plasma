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

## Global Theme

`global-theme/` holds two Global Themes (look-and-feel packages), **Basileous Dark** and **Basileous Light**. Applying one sets, in one go:

- the matching Basileous colour scheme (bundled, so the `.colors` files don't need installing separately)
- Breeze application style and Breeze Plasma style, both following the colour scheme
- Breeze window decorations, task switcher and desktop switcher
- `breeze-dark` icons on Dark, `breeze` on Light, and Breeze cursors
- a Basileous boot splash: a blood "B", the BASILEOUS wordmark and a blood progress bar

The lock screen, logout screen and login screen fall back to Breeze, in Basileous colours.

Install from the repo:

```bash
kpackagetool6 -t Plasma/LookAndFeel -i global-theme/org.basileous.dark.desktop
kpackagetool6 -t Plasma/LookAndFeel -i global-theme/org.basileous.light.desktop
plasma-apply-lookandfeel -a org.basileous.dark.desktop   # or org.basileous.light.desktop
```

On Plasma 5 use `kpackagetool5`. You can also apply them from **System Settings → Colours & Themes → Global Theme**.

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
python3 tools/build_global_theme.py  # rebuilds global-theme/ and the .tar.gz archives in dist/
```

## License

MIT — see [LICENSE](LICENSE).
