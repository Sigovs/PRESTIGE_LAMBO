#!/usr/bin/env python3
"""The One Pay Lease promo bar on every page (client ticket, Dec 2026: "top of page banner for the website").
    python3 _tools/add-promo-bar.py          idempotent; run again after any page builder
The bar's markup is taken from index_v4.html, so the wording lives in one place. Styles: assets/css/promo_bar.css.
Not on the campaign page itself (one-pay-lease.html) nor on the superseded homes (index, index_v2, index_v3)."""
import re
from pathlib import Path
SITE = Path(__file__).resolve().parent.parent
SKIP = {'one-pay-lease.html', 'index.html', 'index_v2.html', 'index_v3.html', 'index_v4.html'}
home = (SITE / 'index_v4.html').read_text(encoding='utf-8')
BAR = re.search(r'\n<!-- =+ PROMO BAR.*?</a>\n', home, re.S).group(0)
CSS = re.search(r' *<link rel="stylesheet" href="assets/css/promo_bar\.css[^>]*>\n', home).group(0)
SKIP_LINK = re.compile(r'<a class="skip-link"[^>]*>.*?</a>\n')
for p in sorted(SITE.glob('*.html')):
    if p.name in SKIP:
        continue
    s = old = p.read_text(encoding='utf-8')
    s = re.sub(r'\n<!-- =+ PROMO BAR.*?</a>\n', '', s, flags=re.S)
    s = re.sub(r' *<link rel="stylesheet" href="assets/css/promo_bar\.css[^>]*>\n', '', s)
    assert len(SKIP_LINK.findall(s)) == 1 and s.count('</head>') == 1, p.name
    s = SKIP_LINK.sub(lambda m: m.group(0) + BAR, s)
    s = s.replace('</head>', CSS + '</head>')
    if s != old:
        with open(p, 'w', encoding='utf-8', newline='') as f:
            f.write(s)
    print('changed' if s != old else 'same   ', p.name)
