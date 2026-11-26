"""Process Kyles Pub Google Maps photos -> optimized WebP.
Source: ../_ky_hi/ (temporary, deleted after processing).
"""
from PIL import Image, ImageEnhance, ImageFilter
import os

SRC = r"C:/Users/chenyuwe/WorkBuddy/2026-11-12-13-49-18/_ky_hi"
OUT = os.path.join(os.path.dirname(__file__), "img")
os.makedirs(OUT, exist_ok=True)

# (source, output, target size)
JOBS = [
    ("k_00.jpg", "hero-guinness.webp", (760, 1080)),   # guinness pint - hero
    ("k_04.jpg", "storefront.webp",    (1200, 720)),   # dark grey frontage - find us
    ("k_03.jpg", "bar-interior.webp",  (1200, 760)),   # wooden bar + checker floor
    ("k_07.jpg", "pints-table.webp",   (760, 1080)),   # pints on table
    ("k_06.jpg", "darts-lounge.webp",  (700, 1080)),   # seating + darts
    ("k_01.jpg", "old-front.webp",     (1100, 720)),   # old grey frontage
]


def cover(im, size):
    w, h = im.size
    tw, th = size
    scale = max(tw / w, th / h)
    nw, nh = round(w * scale), round(h * scale)
    im = im.resize((nw, nh), Image.LANCZOS)
    x = (nw - tw) // 2
    y = (nh - th) // 2
    return im.crop((x, y, x + tw, y + th))


for src, out, size in JOBS:
    p = os.path.join(SRC, src)
    im = Image.open(p).convert("RGB")
    im = cover(im, size)
    im = ImageEnhance.Color(im).enhance(1.07)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im = ImageEnhance.Sharpness(im).enhance(1.1)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.0, percent=80, threshold=3))
    dest = os.path.join(OUT, out)
    im.save(dest, "WEBP", quality=84, method=6)
    print(out, im.size, str(round(os.path.getsize(dest) / 1024)) + "KB")
