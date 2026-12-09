#!/usr/bin/env python3
"""9 Dec 2026 (Alex): the Revuelto SV rail thumb was a front three-quarter, the only one in the row not in profile.
Rebuilt from our own side-profile cut (assets/img/cut-revuelto-sv-1600.webp, lamborghini.com art), placed on the
Revuelto's box. Previous thumbs kept outside the repo."""
from pathlib import Path
SITE = Path(__file__).resolve().parent.parent
IMG = SITE / 'assets' / 'img'
src = open(SITE / '_tools' / 'process-spyder-range-art.py').read().split('big = place(')[0]   # helpers only
ns = {'__file__': str(SITE / '_tools' / 'process-spyder-range-art.py')}; exec(src, ns)
# the rear wing overhangs the bumper, so fitting the SV to the others' length made the car itself small: span the
# enlarged Revuelto's box instead (x 32-1171, bottom 393, see process-revuelto-thumb.py) — same platform, same size
th = ns['place'](IMG / 'cut-revuelto-sv-1600.webp', (1200, 430), 32, 1171, 393)
a = ns['np'].array(th).astype(ns['np'].float32); ys = ns['np'].arange(430)[:, None]
sh = (a[:, :, 3] < 160) & (ys >= 372)                    # floor shadow: denser, like the neighbours'
a[:, :, 3] = ns['np'].where(sh, ns['np'].minimum(255, a[:, :, 3] * 1.9), a[:, :, 3])
th = ns['Image'].fromarray(a.round().astype(ns['np'].uint8))
th.save(IMG / 'model-art-revuelto-sv-1200.webp', quality=86, method=6)
t6 = th.resize((600, 215), ns['Image'].LANCZOS); t6.save(IMG / 'model-art-revuelto-sv-600.webp', quality=86, method=6)
t6.save(IMG / 'model-art-revuelto-sv-600.png', optimize=True)
print('ok')
