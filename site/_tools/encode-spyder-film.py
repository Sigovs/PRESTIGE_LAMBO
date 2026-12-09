#!/usr/bin/env python3
"""9 Dec 2026 (client): the Temerario Spyder home slide as a film in Lamborghini's "Unfiltered Performance" look.
Source: Lamborghini's official film youtube.com/watch?v=szuRmkMNkXA (19 Nov 2026), 1080p, saved (gitignored) in
___OCT changes/sources/models/temerario-spyder/unfiltered_performance_yt1080.mp4. The film is a 2.39:1 letterbox
(1920x804 at y=138). Loop = 5 shots on the retractable hardtop and the car, cut on the film's own cuts:
blades rise over the deck, the roof folds (side), the roof over the cabin (cropped from the left edge so the couple sits right of the copy), the car open on the road (rear), head-on.
Desktop = 16:9 crop (1429 wide) per shot -> 1920x1080; phone = 800:943 crop (682 wide) per shot -> 720x848.
Muted H.264 crf 19 with a light unsharp (the YouTube source is soft and is upscaled 1.34x), faststart; posters = webp at 4.7 s (the car on the road).  Run: python3 _tools/encode-spyder-film.py"""
import subprocess
from pathlib import Path
SITE = Path(__file__).resolve().parent.parent
SRC = SITE.parent / '___OCT changes' / 'sources' / 'models' / 'temerario-spyder' / 'unfiltered_performance_yt1080.mp4'
OUT = SITE / 'assets' / 'video'
# (start, end, desktop x, phone x) in the 1920x804 picture
SEGS = [(31.96, 33.20, 245, 619), (35.16, 36.12, 245, 709), (36.12, 38.00, 0, 619),
        (60.30, 61.92, 245, 619), (64.48, 65.60, 491, 1060)]

def build(w, xi, scale, out):
    fc = ''.join(f'[0:v]trim={s[0]}:{s[1]},setpts=PTS-STARTPTS,crop=1920:804:0:138,crop={w}:804:{s[xi]}:0,'
                 f'scale={scale}:flags=lanczos,unsharp=5:5:0.5:5:5:0,format=yuv420p[v{i}];' for i, s in enumerate(SEGS))
    fc += ''.join(f'[v{i}]' for i in range(len(SEGS))) + f'concat=n={len(SEGS)}:v=1:a=0[o]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(SRC), '-filter_complex', fc, '-map', '[o]', '-an',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-profile:v', 'high', '-movflags', '+faststart',
                    str(out)], check=True)

build(1429, 2, '1920:1080', OUT / 'temerario-spyder-loop-d.mp4')
build(682, 3, '720:848', OUT / 'temerario-spyder-loop-m.mp4')
for k in 'dm':
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '4.7', '-i', str(OUT / f'temerario-spyder-loop-{k}.mp4'),
                    '-frames:v', '1', '-c:v', 'libwebp', '-quality', '80', str(OUT / f'temerario-spyder-poster-{k}.webp')], check=True)
print('ok')
