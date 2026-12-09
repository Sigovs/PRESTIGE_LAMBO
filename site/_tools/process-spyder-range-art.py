#!/usr/bin/env python3
"""9 Dec 2026 (client): Temerario Spyder in the home "The Lamborghini range" showcase.
Sources: lamborghini.com's own transparent art (saved, gitignored, in ___OCT changes/sources/models/temerario-spyder/lambo-com/):
  Temerario_Spyder-search.png (2000x1200, front 3/4, roof open)  -> showcase-temerario-spyder-{800.png,800/1200/1830.webp}
  Temerario_Spyder-menu.png   (1968x764, side profile)           -> model-art-temerario-spyder-{600.png,600/1200.webp}
Each car body (alpha > 200) is scaled to the Temerario coupe's body width and bottom-aligned in the same box,
so the two read at one scale on one base (showcase 1830x863: x 258-1572, bottom 783; thumb 1200x430: x 73-1128, bottom 392)."""
from pathlib import Path
from PIL import Image
import numpy as np
SITE = Path(__file__).resolve().parent.parent
SRC = SITE.parent / '___OCT changes' / 'sources' / 'models' / 'temerario-spyder' / 'lambo-com'
IMG = SITE / 'assets' / 'img'

def body(im):
    a = np.array(im)[:, :, 3]; ys, xs = np.where(a > 200); return xs.min(), ys.min(), xs.max(), ys.max()

def feather(im, box):
    """lamborghini.com's soft floor shadow runs to the file's own edges (alpha ~5-8 there), so on the page it read as
    a faint plate with hard sides. Fade alpha to 0 between the car body's box and each edge of the file; the body
    itself stays untouched."""
    a = np.array(im).astype(np.float32); h, w = a.shape[:2]; bx0, by0, bx1, by1 = box
    ss = lambda t: (lambda c: c * c * (3 - 2 * c))(np.clip(t, 0, 1))
    xs = np.arange(w, dtype=np.float32); ys = np.arange(h, dtype=np.float32)
    mx = ss(xs / max(1, bx0)) * ss((w - 1 - xs) / max(1, w - 1 - bx1))
    my = ss(ys / max(1, by0)) * ss((h - 1 - ys) / max(1, h - 1 - by1))
    a[:, :, 3] *= my[:, None] * mx[None, :]
    return Image.fromarray(a.round().astype(np.uint8))

def place(src, size, x0, x1, bottom):
    im = Image.open(src).convert('RGBA'); bx0, by0, bx1, by1 = body(im); im = feather(im, (bx0, by0, bx1, by1))
    s = (x1 - x0) / (bx1 - bx0)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    canvas = Image.new('RGBA', size, (0, 0, 0, 0))
    canvas.alpha_composite(im, (round(x0 - bx0 * s), round(bottom - by1 * s)))
    return canvas

big = place(SRC / 'Temerario_Spyder-search.png', (1830, 863), 258, 1572, 783)
for w in (1830, 1200, 800):
    r = big.resize((w, round(863 * w / 1830)), Image.LANCZOS)
    r.save(IMG / f'showcase-temerario-spyder-{w}.webp', quality=86, method=6)
    if w == 800: r.save(IMG / 'showcase-temerario-spyder-800.png', optimize=True)
th = place(SRC / 'Temerario_Spyder-menu.png', (1200, 430), 73, 1128, 392)
th.save(IMG / 'model-art-temerario-spyder-1200.webp', quality=86, method=6)
t6 = th.resize((600, 215), Image.LANCZOS); t6.save(IMG / 'model-art-temerario-spyder-600.webp', quality=86, method=6)
t6.save(IMG / 'model-art-temerario-spyder-600.png', optimize=True)
print('ok')
