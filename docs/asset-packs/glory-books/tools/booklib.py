"""booklib.py — 16x16 pixel-art spell books in the style of the RPG Series tomes.

Anatomy (same read as the spell books of Wizards / Paladins & Priests / Archers /
Rogues / Forcemaster of the RPG Series by Daedalus): a rounded diamond tome seen
from above — coloured cover with a glowing class sigil, cream page block along the
bottom, metal caps on the four tips and (optional) a soft rim glow.

Draw order: cover gradient -> spine edge (upper-left) -> cover shadow line ->
page block (y >= PAGE_Y) -> metal caps -> sigil (+ 1 px drop shadow) -> rim glow.
"""
from __future__ import annotations

import numpy as np
from PIL import Image

S = 16
PAGE_Y = 11          # first row of the page block
GLYPH_Y = 3          # top row of the 5x5 sigil (centred on the cover)

# silhouette rows (x0, x1 inclusive) — the same blob the RPG Series books use
MASK = [(8, 10), (6, 11), (4, 12), (2, 13), (0, 14), (0, 15), (0, 15), (0, 15),
        (0, 15), (0, 15), (0, 15), (1, 15), (2, 13), (3, 11), (4, 9), (5, 7)]

# metal caps on the four tips: (x0, x1, y0, y1)
CAPS = [(8, 10, 0, 1), (0, 1, 4, 6), (14, 15, 6, 8), (5, 7, 14, 15)]


def hx(s):
    s = s.lstrip("#")
    return np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], dtype=float)


def mixc(a, b, t):
    ca = hx(a) if isinstance(a, str) else a
    cb = hx(b) if isinstance(b, str) else b
    t = float(np.clip(t, 0.0, 1.0))
    return ca * (1 - t) + cb * t


def draw_book(pal, glyph, glow=False, caps=True, shadow=True):
    """pal: dict(cover=(light, mid, dark), spine, page=(light, shade),
                 trim=(hi, mid, lo), accent=(bright, mid, deep), ink,
                 glyph_dark=bool — use the ink colour for the sigil on light covers)
    glyph: 5 strings x 5 chars ('#' = sigil pixel)
    Returns RGBA uint8 array (16, 16, 4)."""
    a = np.zeros((S, S, 4), dtype=np.uint8)
    inside = np.zeros((S, S), bool)
    for y, (x0, x1) in enumerate(MASK):
        inside[y, x0:x1 + 1] = True

    def inb(x, y):
        return 0 <= x < S and 0 <= y < S and inside[y, x]

    CL, CM, CD = hx(pal["cover"][0]), hx(pal["cover"][1]), hx(pal["cover"][2])
    SP = hx(pal["spine"])
    PL, PS = hx(pal["page"][0]), hx(pal["page"][1])
    TH, TM, TL = hx(pal["trim"][0]), hx(pal["trim"][1]), hx(pal["trim"][2])
    AB, AM, AD = hx(pal["accent"][0]), hx(pal["accent"][1]), hx(pal["accent"][2])
    INK = hx(pal["ink"])
    GC = INK if pal.get("glyph_dark") else AB

    def put(x, y, c, al=255):
        a[y, x, :3] = np.clip(c, 0, 255).astype(np.uint8)
        a[y, x, 3] = al

    # 1. cover gradient (light top-left, dark toward the page block)
    for y in range(S):
        for x in range(S):
            if not inside[y, x]:
                continue
            t = (x + y * 1.6) / 26.0
            put(x, y, mixc(CL, CM, min(1.0, t * 1.6)) if t < 0.62
                else mixc(CM, CD, (t - 0.62) / 0.38))

    # 2. spine edge along the upper-left
    for y in range(S):
        for x in range(S):
            if inside[y, x] and (not inb(x - 1, y) or not inb(x, y - 1)):
                put(x, y, SP)

    # 3. cover shadow line + page block
    for y in range(S):
        for x in range(S):
            if not inside[y, x]:
                continue
            if y >= PAGE_Y:
                if y == PAGE_Y:
                    put(x, y, CD)
                else:
                    put(x, y, PL if (y % 2 == PAGE_Y % 2) else PS)
            elif y == PAGE_Y - 1:
                put(x, y, mixc(CM, CD, 0.85))

    # 4. metal caps on the four tips
    if caps:
        for (x0, x1, y0, y1) in CAPS:
            for y in range(y0, y1 + 1):
                for x in range(x0, x1 + 1):
                    if inside[y, x]:
                        put(x, y, TM)

    # 5. sigil (+ drop shadow)
    if shadow:
        for r, row in enumerate(glyph):
            for c, ch in enumerate(row):
                if ch == "#":
                    x, y = 5 + c + 1, GLYPH_Y + r + 1
                    if 0 <= x < S and 0 <= y < S and inside[y, x]:
                        put(x, y, CD)
    for r, row in enumerate(glyph):
        for c, ch in enumerate(row):
            if ch == "#":
                put(5 + c, GLYPH_Y + r, GC)

    # 6. rim glow
    if glow:
        for y in range(S):
            for x in range(S):
                if inside[y, x] or a[y, x, 3]:
                    continue
                if inb(x - 1, y) or inb(x + 1, y) or inb(x, y - 1) or inb(x, y + 1):
                    put(x, y, mixc(AM, AB, 0.5), 235)

    return a


def save_png(arr, path, scale=1):
    im = Image.fromarray(arr, "RGBA")
    if scale != 1:
        im = im.resize((arr.shape[1] * scale, arr.shape[0] * scale), Image.NEAREST)
    im.save(path)
    return path
