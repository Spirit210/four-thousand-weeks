#!/usr/bin/env python3
"""Generate PNG icons matching the Muse space palette. Usage: make_icons.py [outdir]"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
BG, SURFACE, TEXT, ACCENT, BORDER = "#121212", "#1b1b19", "#ece9e2", "#9db89a", "#2c2c29"

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"):
        if pathlib.Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def draw(size, maskable=False):
    img = Image.new("RGB", (size, size), BG)
    d = ImageDraw.Draw(img)
    pad = int(size * (0.20 if maskable else 0.11))
    d.rounded_rectangle([pad, pad, size - pad, size - pad],
                        radius=int(size * 0.09), fill=SURFACE, outline=BORDER, width=max(2, size // 128))
    f1, f2 = font(int(size * 0.23)), font(int(size * 0.085))
    d.text((size / 2, size * 0.46), "4000", font=f1, fill=TEXT, anchor="mm")
    d.text((size / 2, size * 0.63), "W E E K S", font=f2, fill=ACCENT, anchor="mm")
    return img

OUT.mkdir(parents=True, exist_ok=True)
draw(192).save(OUT / "icon-192.png")
draw(512).save(OUT / "icon-512.png")
draw(512, maskable=True).save(OUT / "icon-maskable-512.png")
print("icons written to", OUT)
