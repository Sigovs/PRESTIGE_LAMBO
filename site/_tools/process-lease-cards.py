"""One Pay Lease page: the four offer cards, from the official lamborghini.com press images
already in research/press-images (sources in its MANIFEST.md). 16:9, 1280 + 800, jpg + webp."""
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'research' / 'press-images'
OUT = ROOT / 'site' / 'assets' / 'img'
CARDS = {
    'revuelto': 'revuelto_front-green-mountain-road_2560x1440.jpg',
    'temerario': 'temerario_front-3q-yellow-night-track_2560x1463.jpg',
    'urus-se': 'urus-se_front-3q-orange-dust_2560x1440.jpg',
    'urus-se-performante': 'urus-se-performante_top-3q-lime-night_2560x1440.jpg',
}
for slug, name in CARDS.items():
    im = Image.open(SRC / name).convert('RGB')
    w, h = im.size
    th = round(w * 9 / 16)
    if th < h:                       # 2560x1463 -> centre 16:9
        top = (h - th) // 2; im = im.crop((0, top, w, top + th))
    for width in (1280, 800):
        r = im.resize((width, round(width * 9 / 16)), Image.LANCZOS)
        r.save(OUT / f'lease-card-{slug}-{width}.jpg', quality=84, optimize=True, progressive=True)
        r.save(OUT / f'lease-card-{slug}-{width}.webp', quality=80, method=6)
    print('ok', slug)
