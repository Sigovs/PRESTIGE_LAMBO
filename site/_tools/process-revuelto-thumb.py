#!/usr/bin/env python3
"""9 Dec 2026 (Alex): in the rail the Revuelto read smaller than its neighbours (the lowest car, fitted to the same
length) and its floor shadow lighter. From the original thumb (kept outside the repo as rv-orig): scale x1.06 about
the rear-wheel base line (bottom stays at 392), and deepen the floor shadow (low-alpha pixels under the sills)."""
import sys
from PIL import Image
import numpy as np
from pathlib import Path
IMG = Path(__file__).resolve().parent.parent / 'assets' / 'img'
src = Image.open(sys.argv[1]).convert('RGBA')          # the original 1200x430 thumb
S, BOTTOM, CX = 1.06, 392, 600
im = src.resize((round(1200 * S), round(430 * S)), Image.LANCZOS)
canvas = Image.new('RGBA', (1200, 430), (0, 0, 0, 0))
canvas.alpha_composite(im, (round(CX - CX * S), round(BOTTOM - BOTTOM * S)))
a = np.array(canvas).astype(np.float32)
ys = np.arange(430)[:, None]
shadow = (a[:, :, 3] < 160) & (ys >= 370)
a[:, :, 3] = np.where(shadow, np.minimum(255, a[:, :, 3] * 2.2), a[:, :, 3])
out = Image.fromarray(a.round().astype(np.uint8))
out.save(IMG / 'model-art-revuelto-1200.webp', quality=86, method=6)
t6 = out.resize((600, 215), Image.LANCZOS); t6.save(IMG / 'model-art-revuelto-600.webp', quality=86, method=6)
t6.save(IMG / 'model-art-revuelto-600.png', optimize=True)
print('ok')
