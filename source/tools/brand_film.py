"""Cut the homepage film from the site's own photographs.

    python3 source/tools/brand_film.py

Writes public/film-home.mp4 (H.264, which every current browser plays): a muted loop of slow camera moves and
crossfades across licensed Unsplash photographs already credited on the site (see SHOTS; build.py lists them on the
image credits page as used on the homepage). The first frame is the homepage photograph exactly as the page shows it
before the film starts, and the loop ends by dissolving back to that frame, so neither the start nor the restart jumps.

Motion is rendered here with subpixel affine sampling (ffmpeg's zoompan steps in whole pixels and judders at these
speeds), then encoded from a lossless intermediate. (A VP9 copy was tried and dropped: at the same budget it
smeared the closing hold, so the loop point jumped.)
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance

ROOT = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / 'public'
OUT_W, OUT_H, FPS = 1280, 720, 24
SHOT, FADE = 5.6, 1.4          # seconds each shot is on screen (including both dissolves), dissolve length

# key, (zoom start, zoom end), (centre start), (centre end): centres as fractions of the photograph
SHOTS = [
    ('us-interchange', (1.00, 1.07), (.50, .50), (.55, .52)),   # push in on the interchange (the homepage photograph)
    ('us-pylons',      (1.10, 1.10), (.42, .46), (.58, .46)),   # track along the line
    ('us-railyard',    (1.16, 1.16), (.50, .60), (.50, .40)),   # drift over the yard
    ('us-pcb',         (1.04, 1.20), (.50, .50), (.62, .40)),   # close in on the board
    ('us-controlroom', (1.00, 1.00), (.38, .50), (.62, .50)),   # pan the console
    ('us-cranehall',   (1.02, 1.12), (.50, .55), (.50, .52)),   # into the empty hall
]


def load(key):
    im = Image.open(PUBLIC / f'photo-{key}.webp').convert('RGB')
    if key != SHOTS[0][0]:   # a light common grade; the opening frame stays exactly as the page shows it
        im = ImageEnhance.Color(im).enhance(.86)
        im = ImageEnhance.Contrast(im).enhance(.96)
    return im


def frame(im, zoom, cx, cy):
    """The OUT_W x OUT_H view of im at zoom (1 = the largest 16:9 crop) centred at (cx, cy), kept inside the image."""
    W, H = im.size
    base = min(W / OUT_W, H / OUT_H)          # source pixels per output pixel at zoom 1
    s = base / zoom
    vw, vh = OUT_W * s, OUT_H * s
    x0 = min(max(cx * W - vw / 2, 0), W - vw)
    y0 = min(max(cy * H - vh / 2, 0), H - vh)
    return np.asarray(im.transform((OUT_W, OUT_H), Image.AFFINE, (s, 0, x0, 0, s, y0), resample=Image.BICUBIC),
                      dtype=np.float32)


def ease(t):
    return .5 * t + .5 * (3 * t * t - 2 * t * t * t)   # mostly constant speed, softened at the ends


def main():
    images = {k: load(k) for k, *_ in SHOTS}
    step = SHOT - FADE
    total = step * (len(SHOTS) - 1) + SHOT
    first = frame(images[SHOTS[0][0]], SHOTS[0][1][0], *SHOTS[0][2])
    n = round(total * FPS)
    tmp = Path(tempfile.mkdtemp()) / 'film.mkv'
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OUT_W}x{OUT_H}',
                            '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', str(tmp)],
                           stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        acc, wsum = None, 0.0
        for i, (key, (z0, z1), (ax, ay), (bx, by)) in enumerate(SHOTS):
            a = i * step
            if not (a - 1e-9 <= t <= a + SHOT + 1e-9):
                continue
            w = 1.0
            if i > 0 and t < a + FADE:
                w = (t - a) / FADE                      # dissolving in
            p = ease((t - a) / SHOT)
            img = frame(images[key], z0 + (z1 - z0) * p, ax + (bx - ax) * p, ay + (by - ay) * p)
            acc = img * w if acc is None else acc * (1 - w) + img * w
        if t > total - FADE:                            # dissolve back to the opening frame for the loop
            w = min(1.0, (t - (total - FADE)) / (FADE - 6 / FPS))   # complete a quarter second before the end
            acc = acc * (1 - w) + first * w
        enc.stdin.write(np.clip(acc + .5, 0, 255).astype(np.uint8).tobytes())
        if f % 96 == 0:
            print(f'frame {f}/{n}', file=sys.stderr)
    enc.stdin.close(); enc.wait()
    # Two-pass at a fixed bitrate: about 3 MB whatever the photographs hold.
    # A light spatial denoise removes grain that would otherwise spend the budget (a temporal one would carry each
    # shot as a ghost into the next, and into the loop point); the page darkens most of the frame anyway.
    log = str(tmp.with_suffix(''))
    hold = n - 6   # a keyframe where the closing hold begins, so the frame the loop returns from is as sharp as frame 0
    common = ['-an', '-r', str(FPS), '-pix_fmt', 'yuv420p', '-vf', 'hqdn3d=1.5:1.5:0:0', '-g', str(FPS * 2),
              '-force_key_frames', f'expr:eq(n,{hold})', '-passlogfile', log]
    h264 = ['-c:v', 'libx264', '-preset', 'veryslow', '-b:v', '880k', '-maxrate', '1300k', '-bufsize', '2600k',
            '-profile:v', 'high', '-tune', 'film']
    base = ['ffmpeg', '-v', 'error', '-y', '-i', str(tmp), *h264, *common]
    subprocess.run([*base, '-pass', '1', '-f', 'null', '/dev/null'], check=True)
    subprocess.run([*base, '-pass', '2', '-movflags', '+faststart', str(PUBLIC / 'film-home.mp4')], check=True)
    tmp.unlink()
    p = PUBLIC / 'film-home.mp4'
    print(f'{p.name}: {p.stat().st_size / 1e6:.2f} MB, {total:.1f} s')


if __name__ == '__main__':
    main()
