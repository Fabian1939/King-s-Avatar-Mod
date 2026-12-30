"""
paintlib.py — reusable pixel-art material painters for mcgen.P canvases.
Every factory returns a callable(p) that paints one model face.
"""
from __future__ import annotations

import numpy as np

from mcgen import P, C, mix, shade


# --------------------------------------------------------------------------- #
def f_solid(c, grain=0):
    def f(p: P):
        p.fill(c)
        if grain:
            p.noise(grain, 0.5)
    return f


def f_plate(base, hi, lo, rivet=None, grain=6, bevel_t=1, rivet_inset=2):
    """armour plate: flat colour, soft grain, 1px bevel, small corner rivets"""
    def f(p: P):
        p.fill(base)
        if grain:
            p.noise(grain, 0.5)
        p.bevel(hi, lo, bevel_t)
        if rivet is not None and p.w >= 10 and p.h >= 10:
            d = rivet_inset
            for (x, y) in ((d, d), (p.w - d - 1, d), (d, p.h - d - 1), (p.w - d - 1, p.h - d - 1)):
                p.px(x, y, rivet)
                p.px(x + (1 if x < p.w // 2 else -1), y, mix(rivet, base, 0.45))
    return f


def f_cloth(base, hi, lo, grain=8, streaks=True, bevel=True):
    """fabric: grain + faint vertical weave streaks"""
    def f(p: P):
        p.fill(base)
        p.noise(grain, 0.55)
        if streaks and p.w >= 6:
            rng = np.random.default_rng(p.rng.randrange(1 << 30))
            for x in range(p.w):
                if rng.random() < 0.30:
                    a = rng.uniform(0.10, 0.22)
                    colm = C(base).astype(float) * (1 - a) + C(lo).astype(float) * a
                    p.a[:, x] = colm.astype(np.uint8)
                    if rng.random() < 0.25 and x + 1 < p.w:
                        colm2 = C(base).astype(float) * (1 - a) + C(hi).astype(float) * a
                        p.a[:, x + 1] = np.clip(colm2, 0, 255).astype(np.uint8)
        if bevel:
            p.rect(0, 0, p.w, 1, hi)
            p.rect(0, p.h - 1, p.w, p.h, lo)
    return f


def f_leather(base, hi, lo, grain=10, bevel=True):
    def f(p: P):
        p.fill(base)
        p.noise(grain, 0.7)
        p.speckle(lo, 0.05)
        if bevel:
            p.rect(0, 0, p.w, 1, hi)
            p.rect(0, p.h - 1, p.w, p.h, lo)
    return f


def f_metal(base, hi, lo, grain=4, sheen=True):
    """polished metal: soft grain + diagonal-ish sheen bands"""
    def f(p: P):
        p.fill(base)
        p.noise(grain, 0.4)
        if sheen and p.w >= 5:
            for y in range(p.h):
                band = (y * 2 + 1) % 11
                if band in (0, 1):
                    row = mix(base, hi, 0.45)
                    p.a[y, :] = row
                elif band == 6:
                    row = mix(base, lo, 0.35)
                    p.a[y, :] = row
    return f


def f_grad(top, bottom, hi=None, lo=None, grain=5, bevel=False):
    def f(p: P):
        p.vgrad(top, bottom)
        if grain:
            p.noise(grain, 0.4)
        if bevel:
            if hi:
                p.rect(0, 0, p.w, 1, hi)
            if lo:
                p.rect(0, p.h - 1, p.w, p.h, lo)
    return f


def f_glow(edge, core, mid=None):
    """soft glowing inset (eyes, wisps, gems)"""
    def f(p: P):
        p.fill(edge)
        m = mid or mix(edge, core, 0.5)
        p.rect(1, 1, p.w - 1, p.h - 1, m)
        if p.w >= 6 and p.h >= 6:
            p.rect(2, 2, p.w - 2, p.h - 2, core)
            p.rect(2, 2, p.w - 2, 3, mix(core, '#ffffff', 0.35))
        else:
            p.rect(1, 1, p.w - 1, 2, core)
    return f


def f_gem(c_main, c_hi, c_lo, frame=None):
    """faceted gem on a face"""
    def f(p: P):
        if frame is not None:
            p.fill(frame)
            p.rect(1, 1, p.w - 1, p.h - 1, c_main)
        else:
            p.fill(c_main)
        w, h = p.w, p.h
        p.rect(0, 0, w, 1, c_hi)
        p.rect(0, 0, 1, h, c_hi)
        p.rect(0, h - 1, w, h, c_lo)
        p.rect(w - 1, 0, w, h, c_lo)
        if w >= 5 and h >= 5:
            p.rect(2, 2, 2 + max(1, w // 4), 2 + max(1, h // 4), '#ffffff')
            p.rect(w - 3, h - 3, w - 1, h - 1, c_lo)
    return f


def compose(*fs):
    """run several painters on the same face"""
    def f(p: P):
        for fn in fs:
            fn(p)
    return f


def on(fn, decor):
    """base painter + decor painter"""
    return compose(fn, decor)


def f_ascii(art, pal, bg=None, align="center", scale=None, top=None, cx=None,
            height_px=None, grain=0):
    """paint ascii pixel-art (optionally over a flat bg)"""
    def f(p: P):
        if bg is not None:
            p.fill(bg)
            if grain:
                p.noise(grain, 0.4)
        if height_px is not None:
            p.scaled_ascii_h(art, pal, height_px, center_x=cx, top=top)
        else:
            if align == "center":
                p.stamp(art, pal, cx=cx, scale=scale)
            else:
                p.stamp(art, pal, cx=(cx or 0), cy=(top or 0), scale=scale, align="explicit")
    return f


def f_stripes(base, accent, every=4, horizontal=True, offset=0, thick=1):
    def f(p: P):
        p.fill(base)
        if horizontal:
            for y in range(offset, p.h, every):
                p.rect(0, y, p.w, y + thick, accent)
        else:
            for x in range(offset, p.w, every):
                p.rect(x, 0, x + thick, p.h, accent)
    return f


def f_banded(base, hi, lo, mid_accent, band_h=None):
    """horizontal banded leather/armour strip (belts, straps)"""
    def f(p: P):
        p.fill(base)
        p.noise(6, 0.5)
        if p.h >= 6:
            m = p.h // 2
            p.rect(0, m - 1, p.w, m + 1, mid_accent)
        p.rect(0, 0, p.w, 1, hi)
        p.rect(0, p.h - 1, p.w, p.h, lo)
    return f
