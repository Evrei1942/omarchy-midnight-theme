# -*- coding: utf-8 -*-
"""Builds the Midnight theme's wallpapers and preview card from tools/moth.png.

The cicada is the stock HyperOS / MIUI moth wallpaper, drawn white on #050505
(1-cicada.png), in the #a98fbd dusty amethyst accent with a soft glow (2-cicada-accent.png)
and typed out as 49x13 huge, widely spaced ASCII characters in the accent colour with a glow
(3-cicada-ascii.png). Needs numpy and Pillow; Arista Pro ExtraLight is used for the preview
when present, and Consolas Bold 30 px for the ASCII wallpaper.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)

W, H = 1220, 2712
BASE = (5, 5, 5)          # #050505  --bg-4, darkest allowed colour
BG2 = (15, 15, 15)        # #0f0f0f  --bg-2
ACCENT = (169, 143, 189)  # #a98fbd  --text-2 shifted to dusty amethyst hsl(274, 26%, 65%), accent
HALO = (112, 95, 145)     # #705f91  muted amethyst glow around the line work
TEXT1 = (237, 234, 241)   # #edeaf1  --text-1
TEXT3 = (175, 152, 189)   # #af98bd  --text-3
PURPLE = (122, 99, 191)   # #7a63bf  accent wash
ACTIVE = (34, 29, 38)     # #221d26  accent-tinted active over #050505
MUTED = (138, 135, 148)   # secondary label grey, lifted for contrast
DIM = (126, 119, 138)
TEXT_ON_ACCENT = (5, 5, 5)  # --text-0 = --bg-4

rng = np.random.default_rng(20261228)


def over(img, color, amount):
    """Blend float RGB image (0..255) toward color by amount (HxW or scalar)."""
    col = np.array(color, dtype=np.float32)
    a = amount[..., None] if amount.ndim == 2 else amount
    return img + (col - img) * a


def blur(arr, radius):
    """Gaussian blur a float 0..1 array."""
    im = Image.fromarray(np.clip(arr * 255.0, 0, 255).astype(np.uint8), "L")
    return np.asarray(im.filter(ImageFilter.GaussianBlur(radius)), dtype=np.float32) / 255.0


def load_mask():
    src = Image.open(os.path.join(HERE, "moth.png")).convert("L")
    mask = src.resize((W, H), Image.LANCZOS)
    m = np.asarray(mask, dtype=np.float32) / 255.0
    # drop the 1..8/255 JPEG mush of the stock file so only the line work remains
    floor = 9.0 / 255.0
    return np.clip((m - floor) / (1.0 - floor), 0.0, 1.0)


def build_original(m):
    """Stock cicada: white line work on the #050505 floor."""
    img = np.full((H, W, 3), BASE, dtype=np.float32)
    img = over(img, (250, 247, 252), m)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")


def build_accent(m):
    """The same cicada in the #a98fbd dusty amethyst accent, with a restrained amethyst halo."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.full((H, W, 3), BASE, dtype=np.float32)

    # broad, very dark amethyst wash behind the moth
    wash = np.exp(-0.5 * (((xx - 610) / 430) ** 2 + ((yy - 1370) / 330) ** 2)) * 0.11
    img = over(img, PURPLE, wash)

    # tighter glow hugging the line work (darker than the lines, so they still lead)
    halo = 0.58 * blur(m, 8) + 0.40 * blur(m, 22) + 0.26 * blur(m, 52)
    halo = np.clip(halo, 0.0, 1.0)
    img = over(img, HALO, halo * 0.80)

    # the line work itself in the accent colour
    img = over(img, ACCENT, m)

    # a whisper of grain so the glow does not band; nothing dips below #050505
    arr = np.clip(img + rng.normal(0.0, 0.7, (H, W, 1)), 0, 255)
    arr = np.maximum(arr, BASE[0])
    return Image.fromarray(arr.astype(np.uint8), "RGB")


def build_ascii(m):
    """The cicada typed out as a 49x13 ASCII grid: huge 30 px glyphs with wide spacing, glow matched to the old dense ASCII."""
    cols, rows = 49, 13
    pitch_x, pitch_y = 22.0, 34.5
    font_size = 30
    ramp = " .:-=+*#%@"
    gain, gamma = 1.9, 0.8
    sample_blur = 1.1
    glow_strength, glow_radius = 0.90, 15
    # 602, 1373 is the centre of the line-work bounding box on the 1220x2712 canvas
    cx, cy = 602, 1373
    x0 = cx - (cols * pitch_x) / 2.0
    y0 = cy - (rows * pitch_y) / 2.0

    soft = blur(m, sample_blur)
    cells = np.zeros((rows, cols), dtype=np.float32)
    for r in range(rows):
        ys, ye = int(round(y0 + r * pitch_y)), int(round(y0 + (r + 1) * pitch_y))
        for c in range(cols):
            xs, xe = int(round(x0 + c * pitch_x)), int(round(x0 + (c + 1) * pitch_x))
            cell = soft[ys:ye, xs:xe]
            cells[r, c] = float(cell.mean()) if cell.size else 0.0
    v = np.clip(cells * gain, 0.0, 1.0) ** gamma
    idx = np.rint(v * (len(ramp) - 1)).astype(int)

    bold = [r"C:\Windows\Fonts\consolab.ttf", r"C:\Windows\Fonts\courbd.ttf"]
    f = font(bold, font_size)

    # glyph centres snapped to the cell centres (half-pixel grid because the pitches are floats)
    marks = []
    for r in range(rows):
        py = y0 + r * pitch_y + pitch_y / 2.0
        for c in range(cols):
            ch = ramp[idx[r, c]]
            if ch == " ":
                continue
            marks.append((x0 + c * pitch_x + pitch_x / 2.0, py, ch))

    # glow: blur the glyph mask and tint the #050505 floor toward the accent colour
    layer = Image.new("L", (W, H), 0)
    ld = ImageDraw.Draw(layer)
    for px, py, ch in marks:
        ld.text((px, py), ch, font=f, fill=255, anchor="mm")
    halo = np.clip(blur(np.asarray(layer, dtype=np.float32) / 255.0, glow_radius) * glow_strength, 0.0, 1.0)
    img = np.full((H, W, 3), BASE, dtype=np.float32)
    img = over(img, ACCENT, halo)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")

    # crisp glyphs on top, in the accent colour
    d = ImageDraw.Draw(im)
    for px, py, ch in marks:
        d.text((px, py), ch, font=f, fill=ACCENT, anchor="mm")
    return im


def font(paths, size):
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def tracked(d, x, y, text, f, fill, spacing):
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + spacing
    return x


def make_preview(orig, accent, ascii_wp):
    PW, PH = 1600, 1000
    yy, xx = np.mgrid[0:PH, 0:PW].astype(np.float32)
    img = np.zeros((PH, PW, 3), dtype=np.float32)
    img[:] = BASE
    for color, cx, cy, sx, sy, peak in (
        (PURPLE, 1400, 470, 360, 430, 0.22),
        (ACCENT, 1200, 700, 210, 240, 0.07),
        (PURPLE, 170, 940, 360, 250, 0.08),
    ):
        g = np.exp(-0.5 * (((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2)) * peak
        img = over(img, color, g)
    arr = np.clip(img + rng.normal(0.0, 0.7, (PH, PW, 1)), 0, 255)
    arr = np.maximum(arr, BASE[0])
    im = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(im)

    # fonts
    font_dir = r"C:\Users\among\AppData\Local\Microsoft\Windows\Fonts"
    arista = os.path.join(font_dir, "AristaPro-ExtraLight.ttf")
    arista_paths = [arista, r"C:\Windows\Fonts\consola.ttf"]
    mono_paths = [r"C:\Windows\Fonts\consola.ttf", r"C:\Windows\Fonts\cour.ttf"]
    f_over = font(mono_paths, 19)
    f_title = font(arista_paths, 162)
    f_sub = font(arista_paths, 41)
    f_mono = font(mono_paths, 21)
    f_chip = font(mono_paths, 17)
    f_pill = font(mono_paths, 27)
    f_small = font(mono_paths, 18)

    # left column
    x = 84
    tracked(d, x, 92, "OMARCHY THEME  /  OMALAUNCHER", f_over, (150, 140, 160), 2.6)
    d.text((x - 6, 136), "Midnight", font=f_title, fill=ACCENT)
    tracked(d, x, 342, "an omarchy theme for omalauncher", f_sub, TEXT3, 2.4)

    d.line((x, 420, 706, 420), fill=(38, 33, 46), width=2)
    d.text((x, 444), "near-black #050505 · panels #0a0a0a", font=f_mono, fill=MUTED)
    d.text((x, 476), "dusty amethyst accent #a98fbd · body text #af98bd", font=f_mono, fill=MUTED)

    # palette chips: 4 x 2
    tracked(d, x, 546, "PALETTE", f_over, (150, 140, 160), 2.6)
    chips = [
        ("#050505", BASE), ("#0a0a0a", (10, 10, 10)), ("#0f0f0f", BG2), ("#221d26", ACTIVE),
        ("#6e667a", (110, 102, 122)), ("#af98bd", TEXT3), ("#a98fbd", ACCENT), ("#edeaf1", TEXT1),
    ]
    size, gap = 84, 16
    for i, (lab, c) in enumerate(chips):
        bx = x + (i % 4) * (size + gap)
        by = 586 + (i // 4) * (size + 42)
        d.rounded_rectangle((bx, by, bx + size, by + size), radius=16, fill=c, outline=(46, 40, 54), width=2)
        if c == ACCENT:
            d.rounded_rectangle((bx - 2, by - 2, bx + size + 2, by + size + 2), radius=18, outline=ACCENT, width=2)
        d.text((bx + 2, by + size + 8), lab, font=f_chip, fill=DIM)

    # accent callout pill
    px, py, pw, ph = 520, 600, 220, 132
    pill = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pill)
    pd.rounded_rectangle((px - 4, py - 4, px + pw + 4, py + ph + 4), radius=30, fill=ACCENT + (70,))
    im.alpha_composite(pill.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((px, py, px + pw, py + ph), radius=26, fill=ACCENT)
    d.text((px + 18, py + 30), "accent", font=f_chip, fill=(66, 52, 74))
    d.text((px + 18, py + 60), "#a98fbd", font=f_pill, fill=TEXT_ON_ACCENT)
    d.text((px + 4, py + ph + 14), "169, 143, 189", font=f_chip, fill=DIM)

    d.text((x, 916), "from refact0r's midnight-discord, in the author's colours", font=f_small, fill=DIM)
    d.text((x, 946), "no pure black — #050505 is the floor", font=f_small, fill=(100, 94, 112))

    # three phone mocks on the right
    phone_w = 250
    phone_h = round(phone_w * H / W)
    gap = 24
    top = 130
    lefts = [766 + i * (phone_w + gap) for i in range(3)]
    mocks = ((orig, "cicada", False), (accent, "cicada · accent", False), (ascii_wp, "cicada · ascii", True))
    for (wallpaper, label, selected), left in zip(mocks, lefts):
        tile = wallpaper.resize((phone_w, phone_h), Image.LANCZOS).convert("RGBA")
        glow = Image.new("RGBA", (PW, PH), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        color = ACCENT if selected else PURPLE
        gd.rounded_rectangle((left - 12, top - 12, left + phone_w + 12, top + phone_h + 12), radius=40, fill=color + (70 if selected else 48,))
        im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(30)))
        mask = Image.new("L", (phone_w, phone_h), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, phone_w - 1, phone_h - 1), radius=30, fill=255)
        im.paste(tile, (left, top), mask)
        d = ImageDraw.Draw(im)
        outline = (104, 84, 118) if selected else (56, 48, 66)
        d.rounded_rectangle((left, top, left + phone_w - 1, top + phone_h - 1), radius=30, outline=outline, width=2)
        lw = d.textlength(label, font=f_small)
        d.text((left + (phone_w - lw) / 2, top + phone_h + 22), label, font=f_small, fill=ACCENT if selected else (180, 168, 190))

    note = "three wallpapers are in backgrounds/"
    nw = d.textlength(note, font=f_chip)
    d.text(((lefts[0] + lefts[2] + phone_w) / 2 - nw / 2, top + phone_h + 62), note, font=f_chip, fill=DIM)

    path = os.path.join(REPO, "preview.png")
    im.convert("RGB").save(path, optimize=True)
    print("preview:", path, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    os.makedirs(os.path.join(REPO, "backgrounds"), exist_ok=True)
    mask = load_mask()

    orig = build_original(mask)
    p1 = os.path.join(REPO, "backgrounds", "1-cicada.png")
    orig.save(p1, optimize=True)
    print("wallpaper:", p1, orig.size, os.path.getsize(p1), "bytes")

    accent = build_accent(mask)
    p2 = os.path.join(REPO, "backgrounds", "2-cicada-accent.png")
    accent.save(p2, optimize=True)
    print("wallpaper:", p2, accent.size, os.path.getsize(p2), "bytes")

    ascii_wp = build_ascii(mask)
    p3 = os.path.join(REPO, "backgrounds", "3-cicada-ascii.png")
    ascii_wp.save(p3, optimize=True)
    print("wallpaper:", p3, ascii_wp.size, os.path.getsize(p3), "bytes")

    make_preview(orig, accent, ascii_wp)
