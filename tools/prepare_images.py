#!/usr/bin/env python3
"""Reescala las ilustraciones generadas (images/gen/) para los PDF A5.

* images/<nombre>.jpg      -> másteres reescalados (Lanczos + enfoque suave)
* images/pdf/<nombre>.jpg  -> derivados ligeros que usan main.tex y jugadores.tex
"""
from pathlib import Path
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
GEN, OUT, PDF = ROOT / "images/gen", ROOT / "images", ROOT / "images/pdf"
PDF.mkdir(parents=True, exist_ok=True)
VERT, HORZ, PORT = (1860, 2480), (2880, 1620), (1200, 1600)
PDF_SIZE = {
    "portada": (1560, 2080),
    "contraportada": (1560, 2080),
    "escena": (2000, 1125),
    "pj_": (900, 1200),
    "pnj_": (900, 1200),
}

def fit(im, size):
    w, h = size
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))

for src in sorted(GEN.glob("*.jpg")):
    if "v1_neon" in src.name:
        continue
    im = Image.open(src).convert("RGB")
    if src.stem.startswith(("pj_", "pnj_")):
        size = PORT
    else:
        size = HORZ if im.width > im.height else VERT
    m = fit(im, size).filter(ImageFilter.UnsharpMask(radius=1.4, percent=35, threshold=3))
    m.save(OUT / src.name, quality=92, optimize=True, progressive=True, subsampling=0, dpi=(300, 300))
    kind = next(k for k in PDF_SIZE if src.stem.startswith(k))
    fit(m, PDF_SIZE[kind]).save(PDF / src.name, quality=84, optimize=True, progressive=True, dpi=(300, 300))
    print(f"{src.name:28s} {im.size} -> {m.size} -> pdf {PDF_SIZE[kind]}")
