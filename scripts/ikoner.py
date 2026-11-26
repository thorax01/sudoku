"""Ritar appikonerna icon-192.png och icon-512.png (kör: python scripts/ikoner.py)."""
from pathlib import Path
from PIL import Image, ImageDraw

MAPP = Path(__file__).resolve().parent.parent

# Några rutor som är "ifyllda" (rad, kolumn) i ikonens lilla 3x3-bräde
FYLLDA = {(0, 0): "#7fa6f5", (1, 1): "#f0c04a", (2, 2): "#7fa6f5", (0, 2): "#e9eaf0", (2, 0): "#e9eaf0"}


def rita(storlek):
    s = storlek / 512
    img = Image.new("RGB", (storlek, storlek), "#12141b")
    d = ImageDraw.Draw(img)
    x0, y0, sida = 106 * s, 106 * s, 300 * s
    ruta = sida / 3
    d.rounded_rectangle([x0, y0, x0 + sida, y0 + sida], radius=28 * s, fill="#1c1f29")
    for (r, c), farg in FYLLDA.items():
        m = 18 * s
        d.rounded_rectangle([x0 + c * ruta + m, y0 + r * ruta + m,
                             x0 + (c + 1) * ruta - m, y0 + (r + 1) * ruta - m], radius=12 * s, fill=farg)
    for k in (1, 2):
        d.line([x0 + k * ruta, y0 + 10 * s, x0 + k * ruta, y0 + sida - 10 * s], fill="#8a90a5", width=max(2, int(8 * s)))
        d.line([x0 + 10 * s, y0 + k * ruta, x0 + sida - 10 * s, y0 + k * ruta], fill="#8a90a5", width=max(2, int(8 * s)))
    d.rounded_rectangle([x0, y0, x0 + sida, y0 + sida], radius=28 * s, outline="#8a90a5", width=max(2, int(10 * s)))
    img.save(MAPP / f"icon-{storlek}.png")


for st in (192, 512):
    rita(st)
