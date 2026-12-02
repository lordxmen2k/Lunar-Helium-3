#!/usr/bin/env python3
"""Prepare the cover plates and the legibility scrims.

Both plates are 6 x 9 in at 300 DPI (1800 x 2700 px), saved as JPEG so that
LaTeX embeds them as DCTDecode rather than as raw RGB. The front keeps the
dark sky clear for the title and carries a scrim at the foot for the
credits; the back uses a different crop of the same artwork and a scrim
across the whole plate.

Run from the repository root:  python3 build/make_cover_art.py
"""
import pathlib

from PIL import Image
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
FIG = HERE.parent / 'figures'
SRC = FIG / 'cover_art.jpg'
DPI = 300
W, H = 6 * DPI, 9 * DPI

FIG.mkdir(parents=True, exist_ok=True)

if not SRC.exists():
    raise SystemExit(f'missing {SRC}')

im = Image.open(SRC).convert('RGB')
w, h = im.size

# The scrim is an alpha ramp as a function of height, in inches measured
# from the foot of the page.
INK = (0x0B, 0x0E, 0x14)


def ramp(stops, y):
    """Alpha at height y (inches from the foot) for a list of (y, alpha) stops."""
    if y <= stops[0][0]:
        return stops[0][1]
    if y >= stops[-1][0]:
        return stops[-1][1]
    for (y0, a0), (y1, a1) in zip(stops[:-1], stops[1:]):
        if y0 <= y <= y1:
            return a0 + (a1 - a0) * (y - y0) / (y1 - y0)
    return stops[-1][1]


def scrim(plate, stops):
    """Bake the legibility ramp into the plate."""
    a = np.asarray(plate).astype('float32')
    hh = a.shape[0]
    ys = (1.0 - np.arange(hh) / hh) * 9.0        # inches from the foot
    alphas = np.array([ramp(stops, float(y)) for y in ys], dtype='float32')
    alphas = alphas[:, None, None]
    ink = np.array(INK, dtype='float32')[None, None, :]
    out = a * (1.0 - alphas) + ink * alphas
    return Image.fromarray(out.clip(0, 255).astype('uint8'))


# Front: the sky is already dark, so the top needs almost no help; the foot
# gets a scrim so the credits read over the foreground trench.
FRONT_STOPS = [(0.00, 0.90), (1.00, 0.86), (1.80, 0.64), (2.30, 0.54),
               (2.85, 0.26), (3.50, 0.00), (9.00, 0.00)]

# Back: the whole plate carries a scrim, heaviest where the blurb runs.
BACK_STOPS = [(0.00, 0.90), (2.60, 0.88), (5.40, 0.86), (7.40, 0.88),
              (8.10, 0.92), (9.00, 0.94)]

def side_patch(plate, x0, x1, y0, y1, alpha):
    """Darken a rectangle of the plate so that a text block reads over it.

    The front plate carries the plant and the rover at the foot of the page,
    which is exactly where the credits go. The global ramp is not enough
    there, so a soft patch is baked under the text column.
    """
    a = np.asarray(plate).astype('float32')
    hh, ww = a.shape[:2]
    ys = (1.0 - np.arange(hh) / hh) * 9.0        # inches from the foot
    xs = np.arange(ww) / float(ww) * 6.0         # inches from the left
    ay = np.zeros(hh, dtype='float32')
    ax = np.zeros(ww, dtype='float32')
    ay = np.clip((ys - y0) / 0.28, 0.0, 1.0) * np.clip((y1 - ys) / 0.28, 0.0, 1.0)
    ax = np.clip((xs - x0) / 0.30, 0.0, 1.0) * np.clip((x1 - xs) / 0.30, 0.0, 1.0)
    m = (ay[:, None] * ax[None, :]) * alpha
    m = m[:, :, None]
    ink = np.array(INK, dtype='float32')[None, None, :]
    out = a * (1.0 - m) + ink * m
    return Image.fromarray(out.clip(0, 255).astype('uint8'))


front = scrim(im.resize((W, H), Image.BICUBIC), FRONT_STOPS)
front = side_patch(front, 0.0, 3.60, 0.20, 2.35, 0.80)
front.save(FIG / 'cover_front_art.jpg', 'JPEG', quality=90, optimize=True,
           progressive=True, subsampling=1)

# Back: a different crop so the back is not a repeat of the front. The
# upper-left holds the plant and the sun.
back = im.crop((int(w * 0.30), int(h * 0.00), int(w * 1.00), int(h * 0.78)))
back = scrim(back.resize((W, H), Image.BICUBIC), BACK_STOPS)
back.save(FIG / 'cover_back_art.jpg', 'JPEG', quality=90, optimize=True,
          progressive=True, subsampling=1)

for p in (FIG / 'cover_front_art.jpg', FIG / 'cover_back_art.jpg'):
    print(f'wrote {p}  ({p.stat().st_size // 1024} KB)')
