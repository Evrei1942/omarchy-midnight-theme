# Midnight

An Omarchy theme for [Omalauncher](https://github.com/SimonSchubert/omalauncher) made from
[refact0r's midnight-discord](https://github.com/refact0r/midnight-discord), in the colours of
my `midnight.theme.css`, tuned to the **Dusty Amethyst** palette: maximally dark (nothing below
`#050505`, no pure black), `#0a0a0a` panels, dusty amethyst text and a darker, dustier amethyst
accent, `#a98fbd` (`169, 143, 189`, hsl(274, 26%, 65%) — shifted away from Discord's `--text-2`
`#f3d4f7` to be less pink).

![Midnight](preview.png)

<img src="docs/home.jpg" width="320" alt="Midnight on the Omalauncher home screen"> <img src="docs/home-accent.jpg" width="320" alt="Midnight with the accent cicada wallpaper"> <img src="docs/home-ascii.jpg" width="320" alt="Midnight with the ASCII cicada wallpaper">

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
| `backgrounds/1-cicada.png` | 1220×2712 wallpaper: the stock HyperOS cicada in white on the `#050505` floor |
| `backgrounds/2-cicada-accent.png` | The same cicada drawn in the `#a98fbd` accent with a restrained amethyst halo (`#705f91`) |
| `backgrounds/3-cicada-ascii.png` | 1220×2712 wallpaper: the cicada typed out in 49×13 huge, widely spaced ASCII characters (Consolas Bold 30 px, 22×34.5 px cells, glow 0.90 / 15 px) in `#a98fbd` on `#050505` — the third choice in `обои` |
| `preview.png` | The card Omalauncher shows in its theme picker (shows all three wallpapers in the Dusty Amethyst palette) |
| `docs/home.jpg` | Midnight on the home screen, white cicada (POCO X6 5G, Omalauncher 1.22.0) |
| `docs/home-accent.jpg` | The same home screen with the accent cicada wallpaper |
| `docs/home-ascii.jpg` | The same home screen with `3-cicada-ascii.png`, the chosen 49×13 accent ASCII wallpaper |
| `docs/lock-ascii.jpg` | Lock screen showing the same ASCII wallpaper behind notifications |
| `tools/moth.png` | The stock 575×1278 cicada source, for `make_assets.py` |
| `tools/make_assets.py` | The script that draws all three wallpapers and the preview from `tools/moth.png` |

Omalauncher keeps only the root files and `backgrounds/*` from the tarball, so `tools/` and
`docs/` stay on GitHub and do not end up on the phone.

## Palette

| Role | Hex | Discord CSS |
| --- | --- | --- |
| Accent (links, active, icons) | `#a98fbd` | `--text-2` hsl(293, 70%, 90%) shifted to dusty amethyst hsl(274, 26%, 65%) — `169, 143, 189` |
| Panels / widgets | `#0a0a0a` | `--bg-3` rgb(10, 10, 10) |
| Wallpaper / gaps (the floor) | `#050505` | `--bg-4` rgb(5, 5, 5) |
| Secondary surfaces | `#0f0f0f` | `--bg-2` rgb(15, 15, 15) |
| Main text | `#edeaf1` | `--text-1` toned to hsl(266, 20%, 93%) |
| Headings, accent text | `#a98fbd` | the same dusty amethyst |
| Body text | `#af98bd` | `--text-3` toned to hsl(277, 22%, 67%) |
| Muted text, icon buttons | `#6e667a` | `--text-4` tinted to hsl(264, 9%, 44%) |
| Borders, selection | `#221d26` | `--active` toned to hsl(273, 13%, 13%) |
| Online / idle / dnd / streaming | `#4ab494` / `#c9ab56` / `#da7d9b` / `#b38bd2` | `--green-2` / `--yellow-2` / `--red-2` / `--purple-2` |

The CSS points `--accent-1` at `--blue-1` and keeps `#f3d4f7` (`--text-2`) for headings; here
the accent is a darker, dustier amethyst, `#a98fbd`, derived from the old lavender `#cfb1d3`
(hue 293° → 274°, saturation 28% → 26%, lightness 76% → 65%) to pull Midnight away from pink.
Links, highlights and monochrome icons all take that colour. The status and ANSI colours keep
the CSS values.

## To make Omalauncher look like the Discord theme

The theme carries colours and the wallpapers; the shape and spacing live in Omalauncher's
style (`оформление` → below the wallpaper, or `style.toml` in `~/.config/omalauncher/style`):

- **Corners** (`углы`): `мягкие` (soft) — the ~10 px rounding of Discord's panels; `скруглённые` is bolder.
- **Widget frame width** (`виджеты` → `толщина рамки`): `0 dp` — Discord's `--border-thickness: 0px`.
  Outlines of buttons and lists stay, in the `--active` colour.
- **Density** (`плотность`): `1` — flat solid `#0a0a0a` panels over the `#050505` wallpaper, like
  `--bg-3` on `--bg-4`.
- **Gaps in / out** (`отступы внутри` / `отступы снаружи`): `6 dp` — Midnight's `--gap: 10px`,
  tightened for a phone.
- **Frosted glass** (`матовое стекло`): `выкл`; **Icons** (`значки`): `монохромные` — they turn
  `#a98fbd` in this palette.
- **Screens** (`экраны`): `рамка` → `с отступом`, `толщина рамки` → `0 dp` — settings and stores sit
  on the dark gap without a neon outline.

The Discord font, Arista Pro ExtraLight, is proportional; Omalauncher's font picker only
lists monospace families, so the launcher keeps its system monospace font.

## Lock screen and Recents

Omalauncher paints the theme wallpaper inside the launcher only; the lock screen and the
recent-apps overview take the phone's system wallpaper. Omalauncher can supply that
wallpaper itself: under the wallpaper grid in **оформление → обои** tap
**`[ установить как обои android + системные цвета ]`**, tap **«Установить как обои»** in
Android's live-wallpaper preview (it shows **Omarchy**) and choose **«Главный экран и экран
блокировки»**. Omalauncher's own wallpaper service then draws the theme background on the
lock screen and behind the Recents cards, so they match the launcher and follow theme
updates and wallpaper changes automatically. The same button also passes the theme palette
(accent first) to Android's system colours. The lock screen follows the home wallpaper by
default (`экран блокировки → изображение`) and the service paints it from the same
background file.

Do not force-stop Omalauncher (or use MIUI's *Force stop*) while the live wallpaper is
active: Android then clears the service and the phone falls back to its stock MIUI wallpaper.
After `[ обновить ]` just go back to the home screen without force-stopping Omalauncher.
If the live wallpaper was cleared anyway, tap `[ установить как обои android + системные цвета ]`
again.

A static alternative that does not follow theme updates: copy `backgrounds/*.png` to the
phone and set it from Gallery → **Set as wallpaper** → **Lock screen + Home screen**.

## Credits

- Colours and mood: [midnight-discord](https://github.com/refact0r/midnight-discord) by refact0r (MIT).
- Cicada artwork: the stock HyperOS / MIUI moth wallpaper from the author's phone.
- Theme format: [Omarchy](https://omarchy.org) / [Omalauncher](https://github.com/SimonSchubert/omalauncher).
