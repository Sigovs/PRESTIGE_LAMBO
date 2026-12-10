#!/usr/bin/env python3
"""The Temerario Spyder home slide (slide 2): a muted loop cut from Lamborghini's "Unfiltered Performance" film.

10 Dec 2026: the source is now the client's master, Dropbox "01_Final video in full HD 169 with subs & disc. C&E.mp4"
(1920x1080 25p, about 12 Mbit/s, 1:47). It is saved, gitignored, as
___OCT changes/sources/models/temerario-spyder/unfiltered_performance_master_1080.mp4.
It replaces the YouTube copy used on 9 Dec (youtube.com/watch?v=szuRmkMNkXA), which was the same edit but soft.
The master has burned-in captions and an EU disclaimer from 1:23 on. Every shot used here is earlier and carries no text.

The film is a 2.39:1 letterbox (picture 1920x804 at y=138). The loop has 8 shots, cut on the film's own cuts, in film order:
  - the roof blades rise over the deck;
  - the roof folds (side view);
  - the roof over the cabin (cropped from the left edge, so the couple sits right of the copy);
  - aerial, the car on the coast road;
  - rear three-quarter on the road;
  - the car open on the road (rear);
  - head-on at sunset;
  - the car turning away at dusk.
Desktop: a 16:9 crop, 1429 wide, per shot, scaled to 1920x1080.
Phone: an 800:943 crop, 682 wide, per shot, scaled to 720x848.
Encoding: muted H.264 at crf 21 (tune film), capped at 5 Mbit/s so the slide stays light, with a light unsharp for the 1.34x upscale, and faststart.
Posters: webp of the car open on the road (as before): 7.3 s desktop, 6.3 s phone.
Phones skip the rear three-quarter and the dusk turn (8.4 s loop), desktop has all 8 (10.8 s).
Run: python -X utf8 _tools/encode-spyder-film.py"""
import subprocess
from pathlib import Path
SITE = Path(__file__).resolve().parent.parent
SRC = SITE.parent / '___OCT changes' / 'sources' / 'models' / 'temerario-spyder' / 'unfiltered_performance_master_1080.mp4'
OUT = SITE / 'assets' / 'video'
# (start, end, desktop x, phone x) in the 1920x804 picture; phone x None = the shot is left out on phones,
# because the car is too wide or moves too far for the 682-wide crop to hold it whole.
SEGS = [(31.96, 33.20, 245, 619),   # roof blades over the deck
        (35.16, 36.12, 245, 709),   # roof folds, side
        (36.12, 38.00, 0, 619),     # roof over the cabin, the couple
        (53.92, 55.48, 0, 560),     # aerial, coast road
        (56.44, 57.44, 491, None),  # rear three-quarter (shot is 56.38-57.46)
        (60.40, 61.92, 245, 619),   # open, on the road (rear), after the camera clears the car
        (64.48, 65.60, 491, 1060),  # head-on, sunset
        (67.10, 68.56, 491, None)]  # turning away at dusk

def build(w, xi, scale, out):
    segs = [s for s in SEGS if s[xi] is not None]
    fc = ''.join(f'[0:v]trim={s[0]}:{s[1]},setpts=PTS-STARTPTS,crop=1920:804:0:138,crop={w}:804:{s[xi]}:0,'
                 f'scale={scale}:flags=lanczos,unsharp=5:5:0.35:5:5:0,format=yuv420p[v{i}];' for i, s in enumerate(segs))
    fc += ''.join(f'[v{i}]' for i in range(len(segs))) + f'concat=n={len(segs)}:v=1:a=0[o]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(SRC), '-filter_complex', fc, '-map', '[o]', '-an',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-tune', 'film', '-maxrate', '5M', '-bufsize', '10M', '-profile:v', 'high', '-movflags', '+faststart',
                    str(out)], check=True)

build(1429, 2, '1920:1080', OUT / 'temerario-spyder-loop-d.mp4')
build(682, 3, '720:848', OUT / 'temerario-spyder-loop-m.mp4')
for k, t in (('d', '7.3'), ('m', '6.3')):   # both: the car open on the road
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', t, '-i', str(OUT / f'temerario-spyder-loop-{k}.mp4'),
                    '-frames:v', '1', '-c:v', 'libwebp', '-quality', '80', str(OUT / f'temerario-spyder-poster-{k}.webp')], check=True)
print('ok')
