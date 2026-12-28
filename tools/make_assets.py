"""Builds the Midnight theme's wallpapers and preview card.

Needs the WinLocker.svg skull rendered white on transparent as skull_white.png
(Chrome headless with --default-background-color=00000000); see README.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
MID = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(HERE))), "midnight")

os.makedirs(os.path.join(REPO, "backgrounds"), exist_ok=True)
rng = np.random.default_rng(20261227)

# Palette
BASE = (5, 5, 5)            # #050505  bg-4
SURFACE = (15, 15, 15)      # #0f0f0f  bg-2
PURPLE = (179, 139, 210)    # #b38bd2  purple-2
CYAN = (36, 178, 232)       # #24b2e8  blue-1 / accent
TEXT = (239, 233, 241)      # #efe9f1  text-1
TEXT2 = (243, 212, 247)     # #f3d4f7  text-2
TEXT3 = (204, 178, 205)     # #ccb2cd  text-3
MUTED = (87, 97, 117)       # #576175  text-4


def build_wallpaper(with_skull: bool):
    W, H = 1220, 2712
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), dtype=np.float32)
    img[:] = BASE

    def add_glow(color, cx, cy, sx, sy, peak):
        g = np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2) / 2.0)[..., None] * peak
        col = np.array(color, dtype=np.float32)
        img[:] += (255.0 - img) * g * (col / 255.0)

    # soft ambient light around the skull and faint rim lights in the corners
    add_glow(PURPLE, 610, 1480, 420, 470, 0.24)
    add_glow(CYAN, 610, 1510, 230, 270, 0.09)
    add_glow(PURPLE, 1020, 2260, 380, 360, 0.09)
    add_glow(CYAN, 120, 300, 300, 340, 0.045)

    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

    if with_skull:
        skull = Image.open(os.path.join(MID, "skull_white.png")).convert("RGBA")
        skull = skull.crop(skull.getchannel("A").getbbox())
        target_h = 590
        target_w = round(skull.width * target_h / skull.height)
        skull = skull.resize((target_w, target_h), Image.LANCZOS)
        mask = skull.getchannel("A")

        # centered in the gap between the widget grid and the dock strip
        cx, cy = 610, 1490
        x0, y0 = cx - target_w // 2, cy - target_h // 2

        # halo behind the skull (blurred mask, pastel purple)
        halo_a = Image.new("L", (W, H), 0)
        halo_a.paste(mask, (x0, y0))
        for radius, strength in ((70, 0.16), (28, 0.22), (10, 0.20)):
            blurred = halo_a.filter(ImageFilter.GaussianBlur(radius))
            arr = np.asarray(blurred, dtype=np.float32) * strength
            layer = np.zeros((H, W, 4), dtype=np.uint8)
            layer[..., 0], layer[..., 1], layer[..., 2] = PURPLE
            layer[..., 3] = np.clip(arr, 0, 255).astype(np.uint8)
            im.alpha_composite(Image.fromarray(layer, "RGBA"))

        # crisp skull, slightly off-white
        fg = Image.new("RGBA", (target_w, target_h), TEXT + (0,))
        fg.putalpha(mask.point(lambda v: int(v * 0.95)))
        im.alpha_composite(fg, (x0, y0))

    arr = np.asarray(im.convert("RGB"), dtype=np.float32)
    noise = rng.normal(0.0, 1.35, size=(H, W, 1)).astype(np.float32)
    arr = np.clip(arr + noise, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGB")


def make_preview(wall):
    W, H = 1600, 1000
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), dtype=np.float32)
    img[:] = BASE
    for color, cx, cy, sx, sy, peak in (
        (PURPLE, 1270, 520, 360, 420, 0.34),
        (CYAN, 1320, 560, 170, 200, 0.13),
        (PURPLE, 260, 880, 340, 240, 0.08),
    ):
        g = np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2) / 2.0)[..., None] * peak
        img += (255.0 - img) * g * (np.array(color, dtype=np.float32) / 255.0)
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

    # phone-ish wallpaper on the right
    pw, ph = 380, 844
    tile = wall.resize((pw, ph), Image.LANCZOS).convert("RGBA")
    tx, ty = 1120, 78
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(glow).rounded_rectangle((tx - 10, ty - 10, tx + pw + 10, ty + ph + 10), radius=34, fill=PURPLE + (90,))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(26)))
    mask = Image.new("L", (pw, ph), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=26, fill=255)
    im.paste(tile, (tx, ty), mask)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((tx, ty, tx + pw - 1, ty + ph - 1), radius=26, outline=MUTED + (150,), width=2)

    font_dir = r"C:\Users\among\AppData\Local\Microsoft\Windows\Fonts"
    arista = os.path.join(font_dir, "AristaPro-ExtraLight.ttf")
    if not os.path.exists(arista):
        arista = r"C:\Windows\Fonts\consola.ttf"
    f_title = ImageFont.truetype(arista, 150)
    f_sub = ImageFont.truetype(arista, 44)
    f_small = ImageFont.truetype(r"C:\Windows\Fonts\consola.ttf", 22)

    x = 96
    d.text((x, 232), "Midnight", font=f_title, fill=TEXT2)
    sub = "an omarchy theme for omalauncher"
    sx = x + 6
    for ch in sub:
        d.text((sx, 428), ch, font=f_sub, fill=TEXT3)
        sx += d.textlength(ch, font=f_sub) + 3.2

    chips = [("#0a0a0a", (10, 10, 10)), ("#0f0f0f", SURFACE), ("#576175", MUTED),
             ("#24b2e8", CYAN), ("#4ab494", (74, 180, 148)), ("#da7d9b", (218, 125, 155)),
             ("#c9ab56", (201, 171, 86)), ("#b38bd2", PURPLE), ("#efe9f1", TEXT), ("#f3d4f7", TEXT2)]
    size, gap = 74, 16
    for i, (lab, c) in enumerate(chips):
        bx = x + (i % 5) * (size + gap)
        by = 540 + (i // 5) * (size + 10 + 34)
        d.rounded_rectangle((bx, by, bx + size, by + size), radius=16, fill=c, outline=(48, 52, 62), width=2)
        d.text((bx + 2, by + size + 8), lab, font=f_small, fill=MUTED)

    d.text((x, 790), "from refact0r's midnight-discord, in the user's colours", font=f_small, fill=MUTED)
    d.text((x, 828), "bg #050505 / panels #0a0a0a / accent #24b2e8", font=f_small, fill=MUTED)

    path = os.path.join(REPO, "preview.png")
    im.convert("RGB").save(path, optimize=True)
    print("preview:", path, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    wall = build_wallpaper(with_skull=True)
    p1 = os.path.join(REPO, "backgrounds", "1-midnight.png")
    wall.save(p1, optimize=True)
    print("wallpaper:", p1, wall.size, os.path.getsize(p1), "bytes")

    void = build_wallpaper(with_skull=False)
    p2 = os.path.join(REPO, "backgrounds", "2-void.png")
    void.save(p2, optimize=True)
    print("wallpaper:", p2, void.size, os.path.getsize(p2), "bytes")

    make_preview(wall)
