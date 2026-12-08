"""House photo grade for Data Haven Labs (RC13).

Reads ungraded masters from source/photo-masters/ and writes graded files to public/.
Two grades, matching the two halves of the identity:
  institutional  - most of the site: slightly muted colour, shadows cooled toward brand navy
                   (#101c25), highlights held neutral-cool, gentle lift in the blacks.
  heritage       - heritage, history and archive photographs: muted further, shadows warmed
                   toward the heritage ink (#514d40), highlights toward heritage paper (#eeeae0).
Black-and-white masters keep their monochrome; the toning is what unifies them.

Usage: python3 source/tools/photo_grade.py            (grade everything)
       python3 source/tools/photo_grade.py us-road    (grade selected keys)
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
MASTERS, PUBLIC = ROOT / 'source' / 'photo-masters', ROOT / 'public'

HERITAGE = {'us-dial', 'us-boston', 'us-little-rock', 'us-jacksonville', 'us-portland', 'us-melbourne',
            'us-confluence', 'us-vintage', 'us-oregonmap', 'us-cabinets'}

# Technical perspectives: a branded duotone series (navy shadows to porcelain, signal green in the top
# highlights), so the essays read as one editorial series. Stops are colour-map tokens.
DUOTONE = {'us-timetable', 'us-tape', 'us-containers', 'us-pcb', 'us-powerstrip', 'us-dish', 'us-tunnel', 'us-calculations', 'us-patchpanel', 'us-gearwheel', 'us-twinstacks', 'us-topomap', 'us-citymodel', 'us-cranes'}
DUO_STOPS = [(0.00, '#070e14'), (0.30, '#1a2b37'), (0.58, '#4d6475'), (0.84, '#b9c4cc'), (1.00, '#e7f6ce')]


def duotone(im):
    a = np.asarray(im.convert('RGB'), dtype=np.float32) / 255.0
    L = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    lo, hi = np.percentile(L, 1), np.percentile(L, 99.5)                 # use the full tonal range
    L = np.clip((L - lo) / max(hi - lo, 1e-3), 0, 1)
    xs = [p for p, _ in DUO_STOPS]
    out = np.stack([np.interp(L, xs, [int(h[i:i + 2], 16) / 255 for _, h in DUO_STOPS]) for i in (1, 3, 5)], -1)
    return Image.fromarray((out * 255 + 0.5).astype(np.uint8))


# Per-photo extra muting for masters that are much more saturated than the rest of the set.
EXTRA_MUTE = {'us-insulators': 0.72, 'us-rivers': 0.70, 'us-portland': 0.78, 'us-little-rock': 0.88}

GRADES = {
    #               saturation, shadow tint (rgb 0-1), shadow amount, highlight tint, highlight amount, black lift
    'institutional': (0.74, (0.06, 0.11, 0.16), 0.30, (0.94, 0.96, 0.98), 0.08, 0.022),
    'heritage':      (0.64, (0.24, 0.21, 0.16), 0.30, (0.97, 0.93, 0.85), 0.16, 0.028),
}


# ---------------------------------------------------------------- brand harmony (OKLab)
# Hue zones that conflict with the colour map are tempered: chroma reduced in proportion to how vivid the
# pixel is, and the hue nudged toward the nearest brand family. Zones (degrees, OKLab hue): see
# PHOTO_HARMONY in source/brand/colors.py.
TEMPER = [  # (centre, half-width, strength, hue target)
    (25, 30, 0.55, 70),     # reds and oranges -> toward ochre / heritage warm
    (335, 35, 0.60, 260),   # magentas and pinks -> toward steel violet-blue
    # Greens, teals and cyans are left alone: they sit comfortably beside signal green (client preference).
]


def _to_oklab(rgb):
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    M1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929], [0.2119034982, 0.6806995451, 0.1073969566], [0.0883024619, 0.2817188376, 0.6299787005]])
    M2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468], [1.9779984951, -2.4285922050, 0.4505937099], [0.0259040371, 0.7827717662, -0.8086757660]])
    return np.cbrt(lin @ M1.T) @ M2.T


def _from_oklab(lab):
    M2i = np.array([[1, 0.3963377774, 0.2158037573], [1, -0.1055613458, -0.0638541728], [1, -0.0894841775, -1.2914855480]])
    M1i = np.array([[4.0767416621, -3.3077115913, 0.2309699292], [-1.2684380046, 2.6097574011, -0.3413193965], [-0.0041960863, -0.7034186147, 1.7076147010]])
    lin = ((lab @ M2i.T) ** 3) @ M1i.T
    lin = np.clip(lin, 0, 1)
    return np.where(lin <= 0.0031308, 12.92 * lin, 1.055 * lin ** (1 / 2.4) - 0.055)


def conflict_share(rgb, cmin=0.07):
    """Share of pixels whose colour sits in a tempered zone and is vivid (OKLab chroma > cmin)."""
    lab = _to_oklab(rgb.reshape(-1, 3)); C = np.hypot(lab[:, 1], lab[:, 2]); H = np.degrees(np.arctan2(lab[:, 2], lab[:, 1])) % 360
    hit = np.zeros(len(C), bool)
    for c, hw, _, _ in TEMPER:
        hit |= (np.abs((H - c + 180) % 360 - 180) < hw) & (C > cmin)
    return float(hit.mean())


def harmonize(a):
    sh = a.shape; lab = _to_oklab(a.reshape(-1, 3))
    C = np.hypot(lab[:, 1], lab[:, 2]); H = np.degrees(np.arctan2(lab[:, 2], lab[:, 1])) % 360
    vivid = np.clip((C - 0.03) / 0.10, 0, 1)                       # leave near-greys alone
    newH, factor = H.copy(), np.ones_like(C)
    for c, hw, strength, target in TEMPER:
        d = (H - c + 180) % 360 - 180
        w = np.clip(1 - np.abs(d) / hw, 0, 1) ** 0.7 * vivid        # soft-edged zone weight
        factor *= 1 - strength * w
        shift = ((target - H + 180) % 360 - 180)
        newH = newH + np.clip(shift, -14, 14) * w * 0.8
    C2 = C * factor; hr = np.radians(newH)
    lab[:, 1], lab[:, 2] = C2 * np.cos(hr), C2 * np.sin(hr)
    return _from_oklab(lab).reshape(sh)


def grade(im, kind, mute=1.0):
    sat, s_tint, s_amt, h_tint, h_amt, lift = GRADES[kind]
    sat *= mute
    a = np.asarray(im.convert('RGB'), dtype=np.float32) / 255.0
    a = harmonize(a)                                        # bring hues into the brand families first
    L = (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2])[..., None]
    a = L + (a - L) * (sat * (1 - 0.30 * L))                # mute colour, most in the highlights (calms skies)
    ws = s_amt * (1 - L) ** 2                               # split-tone weights
    wh = h_amt * L ** 2
    a = a * (1 - ws - wh) + np.array(s_tint) * ws + np.array(h_tint) * wh
    a = a - 0.05 * a ** 3                                   # roll off the brightest highlights
    a = lift + (1 - lift) * a                               # soften the blacks a touch
    return Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8))


def run(keys=None):
    done = 0
    for src in sorted(MASTERS.glob('photo-*.webp')):
        key = src.stem[len('photo-'):].removesuffix('-sm')
        if keys and key not in keys:
            continue
        kind = 'heritage' if key in HERITAGE else 'institutional'
        if key in DUOTONE:
            duotone(Image.open(src)).save(PUBLIC / src.name, 'WEBP', quality=86, method=6); done += 1; continue
        grade(Image.open(src), kind, EXTRA_MUTE.get(key, 1.0)).save(PUBLIC / src.name, 'WEBP', quality=86, method=6)
        done += 1
    print(f'graded {done} photographs')


if __name__ == '__main__':
    run(set(sys.argv[1:]) or None)
