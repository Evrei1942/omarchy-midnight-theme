# Midnight

An Omarchy theme for [Omalauncher](https://github.com/SimonSchubert/omalauncher) made from
[refact0r's midnight-discord](https://github.com/refact0r/midnight-discord), in the colours of
my `midnight.theme.css`: near-black panels, dusty lavender text, a cyan accent and soft
rounded corners.

![Midnight](preview.png)

<img src="docs/home.jpg" width="320" alt="Midnight on the Omalauncher home screen">

## Install

In Omalauncher: **оформление → тема → `[ установить ]`** and paste:

```
https://github.com/Evrei1942/omarchy-midnight-theme
```

The launcher downloads the repository's tarball; the repo name `omarchy-midnight-theme`
becomes the theme name `midnight` (shown as **Midnight**). After that `[ обновить ]`
updates it from here.

## What is inside

| File | What it is |
| --- | --- |
| `colors.toml` | The palette — every value is taken from the Discord CSS, see the comments in the file |
| `backgrounds/1-midnight.png` | 1220×2712 wallpaper: the skull from [Evrei1942/troll](https://github.com/Evrei1942/troll) (`WinLocker.svg`) in a lavender glow on `#050505` |
| `backgrounds/2-void.png` | The same night sky without the skull — Midnight's `--background-image: off` |
| `preview.png` | The card Omalauncher shows in its theme picker |
| `docs/home.jpg` | Midnight on the home screen (POCO X6 5G, Omalauncher 1.22.0) |
| `tools/make_assets.py` | The script that draws the wallpapers and preview |

## Palette

| Role | Hex | Discord CSS |
| --- | --- | --- |
| Accent (links, active) | `#24b2e8` | `--accent-1` = `--blue-1` |
| Panels / widgets | `#0a0a0a` | `--bg-3` |
| Wallpaper / gaps | `#050505` | `--bg-4` |
| Secondary surfaces | `#0f0f0f` | `--bg-2` |
| Main text | `#efe9f1` | `--text-1` |
| Headings | `#f3d4f7` | `--text-2` |
| Body text | `#ccb2cd` | `--text-3` |
| Muted text | `#576175` | `--text-4` |
| Borders, selection | `#1c2027` | `--active` |
| Online / idle / dnd / streaming | `#4ab494` / `#c9ab56` / `#da7d9b` / `#b38bd2` | `--green-2` / `--yellow-2` / `--red-2` / `--purple-2` |

## To make Omalauncher look like the Discord theme

The theme carries colours and the wallpaper; the shape and spacing live in Omalauncher's
style (`оформление` → below the wallpaper, or `style.toml` in `~/.config/omalauncher/style`):

- **Corners** (`углы`): `мягкие` (soft) — the ~10 px rounding of Discord's panels; `скруглённые` is bolder.
- **Widget frame width** (`виджеты` → `толщина рамки`): `0 dp` — Discord's `--border-thickness: 0px`.
  Outlines of buttons and lists stay, in the `--active` colour.
- **Density** (`плотность`): `1` — flat solid `#0a0a0a` panels over the `#050505` wallpaper, like
  `--bg-3` on `--bg-4`.
- **Gaps in / out** (`отступы внутри` / `отступы снаружи`): `6 dp` — Midnight's `--gap: 10px`,
  tightened for a phone.
- **Frosted glass** (`матовое стекло`): `выкл`; **Icons** (`значки`): `монохромные` looks best in
  this palette.
- **Screens** (`экраны`): `рамка` → `с отступом`, `толщина рамки` → `0 dp` — settings and stores sit
  on the dark gap without a neon outline.

The Discord font, Arista Pro ExtraLight, is proportional; Omalauncher's font picker only
lists monospace families, so the launcher keeps its system monospace font.

## Credits

- Colours and mood: [midnight-discord](https://github.com/refact0r/midnight-discord) by refact0r (MIT).
- Skull artwork: `WinLocker.svg` from [Evrei1942/troll](https://github.com/Evrei1942/troll).
- Theme format: [Omarchy](https://omarchy.org) / [Omalauncher](https://github.com/SimonSchubert/omalauncher).
