"""designs_weapons.py — 11 silver weapons (The King's Avatar wiki → Silver Weapons).

Each build_* returns an mcgen.ItemDef (design space: x centred on 8, z centred on 8,
y from 0 upwards; the builder re-centres the model onto the item pivot (8,8,8)).
"""
from __future__ import annotations

import math

import numpy as np

from mcgen import ItemDef, P, C, mix, shade
from paintlib import (f_solid, f_plate, f_cloth, f_leather, f_metal, f_grad,
                      f_glow, f_gem, compose)


# --------------------------------------------------------------------------- #
#  painter helpers
# --------------------------------------------------------------------------- #

def circ_fill(p: P, cx, cy, r, col):
    for y in range(max(0, int(cy - r)), min(p.h, int(cy + r) + 1)):
        for x in range(max(0, int(cx - r)), min(p.w, int(cx + r) + 1)):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                p.px(x, y, col)


def arc(p: P, cx, cy, r, a0, a1, col):
    n = max(10, int(abs(a1 - a0) * max(1.0, r) / 12))
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n)
        p.px(round(cx + r * math.cos(a)), round(cy + r * math.sin(a)), col)


def spiral(p: P, cx, cy, r, turns=1.5, col='#000000', flip=1):
    n = int(44 * turns)
    for i in range(n + 1):
        t = i / n
        ang = t * turns * 2 * math.pi
        rr = r * (1 - 0.82 * t)
        p.px(round(cx + flip * rr * math.cos(ang)), round(cy + rr * math.sin(ang)), col)


def F(side=None, edge=None, cap=None, top=None, bottom=None):
    """build a faces dict: south/north -> side, east/west -> edge, up/down -> cap."""
    e = edge or side
    return {"south": side, "north": side, "east": e, "west": e,
            "up": top or cap or e, "down": bottom or cap or e}


def f_petal(base, hi, lo, vein=None):
    """flower petal: bright top, crease, dark bottom"""
    def f(p):
        p.fill(base)
        p.noise(8, 0.5)
        p.rect(0, 0, p.w, 2, hi)
        p.rect(0, p.h - 2, p.w, p.h, lo)
        cy = p.h // 2
        p.rect(0, cy, p.w, cy + 1, vein or lo)
        p.rect(0, cy - 1, p.w, cy, hi)
    return f


# --------------------------------------------------------------------------- #
#  1. Wall of Sigh — Plate Shield (Angelica, Tiny Herb, Knight)
# --------------------------------------------------------------------------- #

def build_wall_of_sigh():
    GOLD = '#a8842f'; GOLD_HI = '#e6c162'; GOLD_LO = '#5c451a'; GOLD_DK = '#3d2c12'
    BRONZE = '#7a5f2a'; RUBY = '#b0203a'; RUBY_HI = '#f06a76'; RUBY_LO = '#5c0f1e'

    def f_slab_s(p):
        p.fill(GOLD)
        p.noise(7, 0.5)
        p.border(GOLD_LO, 1)
        # inner highlight frame
        p.rect(2, 2, p.w - 2, 3, GOLD_HI)
        p.rect(2, p.h - 3, p.w - 2, p.h - 2, GOLD_HI)
        p.rect(2, 2, 3, p.h - 2, GOLD_HI)
        p.rect(p.w - 3, 2, p.w - 2, p.h - 2, GOLD_HI)
        # central band (mostly hidden behind the sword ridge)
        p.rect(p.w // 2 - 6, 4, p.w // 2 + 6, p.h - 4, shade(GOLD, 0.72))
        # corner scrolls
        spiral(p, 10, 12, 6, 1.4, GOLD_DK, flip=1)
        spiral(p, p.w - 11, 12, 6, 1.4, GOLD_DK, flip=-1)
        spiral(p, 10, p.h - 13, 6, 1.4, GOLD_DK, flip=1)
        spiral(p, p.w - 11, p.h - 13, 6, 1.4, GOLD_DK, flip=-1)
        # small scrolls beside the band
        spiral(p, p.w // 2 - 12, p.h // 2, 4, 1.2, GOLD_LO, flip=-1)
        spiral(p, p.w // 2 + 12, p.h // 2, 4, 1.2, GOLD_LO, flip=1)
        # top chevron
        for i in range(6):
            p.px(p.w // 2 - i, 8 + i, GOLD_HI)
            p.px(p.w // 2 + i, 8 + i, GOLD_HI)

    def f_slab_n(p):
        p.fill(GOLD)
        p.noise(7, 0.5)
        p.border(GOLD_LO, 1)
        p.rect(2, 2, p.w - 2, 3, GOLD_HI)
        p.rect(2, p.h - 3, p.w - 2, p.h - 2, GOLD_HI)
        spiral(p, p.w // 2, p.h // 2, 12, 2.1, GOLD_DK, flip=1)
        spiral(p, p.w // 2, p.h // 2, 6, 1.3, GOLD_LO, flip=-1)
        for cx, cy, fl in ((10, 10, 1), (p.w - 11, 10, -1), (10, p.h - 11, 1), (p.w - 11, p.h - 11, -1)):
            spiral(p, cx, cy, 4, 1.2, GOLD_DK, flip=fl)

    def f_slab_e(p):
        p.fill(BRONZE)
        p.noise(8, 0.6)
        p.rect(0, 0, 1, p.h, GOLD_LO)
        p.rect(p.w - 1, 0, p.w, p.h, GOLD_LO)
        for y in range(5, p.h, 9):
            p.px(p.w // 2, y, GOLD_DK)
            p.px(p.w // 2, y + 1, GOLD_HI)

    def f_arch(p):
        p.fill(GOLD)
        p.noise(7, 0.5)
        p.bevel(GOLD_HI, GOLD_LO, 1)

    def f_rim(p):
        p.fill(GOLD)
        p.noise(6, 0.5)
        p.bevel(GOLD_HI, GOLD_LO, 1)
        if p.h > p.w:      # vertical rim
            for y in range(4, p.h - 3, 7):
                p.px(p.w // 2 - 1, y, GOLD_DK)
                p.px(p.w // 2 - 1, y + 1, GOLD_HI)
        else:              # horizontal rim
            for x in range(4, p.w - 3, 7):
                p.px(x, p.h // 2, GOLD_DK)
                p.px(x + 1, p.h // 2, GOLD_HI)

    def f_ridge(p):
        p.fill('#b8923a')
        p.noise(5, 0.4)
        p.rect(0, 0, 1, p.h, GOLD_LO)
        p.rect(p.w - 1, 0, p.w, p.h, GOLD_HI)
        p.rect(p.w // 2 - 1, 0, p.w // 2 + 1, p.h, '#8a6a24')
        for y in range(4, p.h - 2, 7):
            p.rect(p.w // 2 - 1, y, p.w // 2 + 2, y + 1, GOLD_DK)

    def f_cross(p):
        p.fill(GOLD_HI)
        p.noise(6, 0.5)
        p.rect(0, p.h - 1, p.w, p.h, GOLD_LO)
        p.rect(0, 0, p.w, 1, '#f6dc9a')
        for x in range(3, p.w - 1, 6):
            p.px(x, p.h // 2, GOLD_DK)

    it = ItemDef("wall_of_sigh")

    # slab + arched top + bottom step
    it.box((2.6, 1.2, 7.2), (13.4, 15.4, 8.8),
           faces={"south": f_slab_s, "north": f_slab_n,
                  "east": f_slab_e, "west": f_slab_e, "up": f_slab_e, "down": f_slab_e})
    it.box((3.6, 15.4, 7.3), (12.4, 16.8, 8.7), mat=f_arch)
    it.box((5.2, 16.8, 7.4), (10.8, 17.8, 8.6), mat=f_arch)
    it.box((6.8, 17.8, 7.5), (9.2, 18.4, 8.5), mat=f_arch)
    it.box((3.6, 0.4, 7.3), (12.4, 1.2, 8.7), mat=f_arch)
    # rim frame
    it.box((2.6, 14.4, 7.0), (13.4, 15.4, 9.0), mat=f_rim)
    it.box((2.6, 1.2, 7.0), (13.4, 2.2, 9.0), mat=f_rim)
    it.box((2.6, 1.2, 7.0), (3.6, 15.4, 9.0), mat=f_rim)
    it.box((12.4, 1.2, 7.0), (13.4, 15.4, 9.0), mat=f_rim)
    # central sword ridge: blade + crossguard + pommel + gem
    it.box((7.2, 3.6, 8.8), (8.8, 14.4, 9.4),
           faces={"south": f_ridge, "north": f_solid('#8a6a24'),
                  "east": f_solid('#8a6a24'), "west": f_solid('#8a6a24'),
                  "up": f_solid('#c8a044'), "down": f_solid('#8a6a24')})
    it.box((5.4, 11.4, 8.8), (10.6, 12.4, 9.3), mat=f_cross)
    it.box((6.8, 2.6, 8.8), (9.2, 3.6, 9.4), mat=f_cross)
    it.box((7.4, 12.7, 9.2), (8.6, 13.7, 9.8),
           mat=f_gem(RUBY, RUBY_HI, RUBY_LO, frame=GOLD_HI))

    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  2. Burial Blossoms — Great Sword (Blossoming Chaos, Hundred Blossoms, Berserker)
# --------------------------------------------------------------------------- #

def build_burial_blossoms():
    STEEL = '#b9bec9'; STEEL_HI = '#eef1f6'; STEEL_LO = '#71767f'
    FULLER = '#4b2f45'; ROSE = '#c0506e'; ROSE_HI = '#ee9ab2'; ROSE_LO = '#7c2f48'
    GOLD = '#c59a3f'; GOLD_HI = '#e8c870'; GOLD_LO = '#7c5c1e'
    GRIP = '#5c1f33'; GRIP_HI = '#8a3a52'; GRIP_LO = '#3a1220'

    def blossom(p, x, y, big=False):
        p.px(x, y, ROSE_HI)
        for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1)):
            p.px(x + dx, y + dy, ROSE)
        if big:
            for dx, dy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
                p.px(x + dx, y + dy, ROSE_LO)

    def f_blade(p):
        p.vgrad('#cdd1da', '#a9aebb')
        p.noise(4, 0.4)
        # bright edges
        p.rect(0, 0, 2, p.h, STEEL_HI)
        p.rect(p.w - 2, 0, p.w, p.h, STEEL_HI)
        p.rect(2, 0, 3, p.h, STEEL_LO)
        p.rect(p.w - 3, 0, p.w - 2, p.h, STEEL_LO)
        # dark fuller band
        x0, x1 = int(p.w * 0.32), int(p.w * 0.68)
        p.rect(x0, 0, x1, p.h, FULLER)
        p.rect(x0, 0, x0 + 1, p.h, shade(FULLER, 0.7))
        p.rect(x1 - 1, 0, x1, p.h, mix(FULLER, ROSE, 0.5))
        # flower etchings along the fuller
        pts = [(x0 + 2, 6), (x1 - 4, 12), (x0 + 2, 20), (x1 - 4, 28), (x0 + 2, 36),
               (x1 - 4, 42), (x0 + 2, 49), (x1 - 4, 54)]
        for k, (bx, by) in enumerate(pts):
            if 2 <= bx <= p.w - 3:
                blossom(p, bx, by, big=(k % 2 == 0))

    def f_edge(p):
        p.fill(STEEL_HI)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, '#ffffff')
        p.rect(p.w - 1, 0, p.w, p.h, STEEL_LO)

    def f_tip(p):
        p.fill('#c3c7d2')
        p.noise(5, 0.4)
        p.rect(0, p.h - 1, p.w, p.h, STEEL_HI)
        p.border(STEEL_LO, 1, "lr")

    def f_guard(p):
        p.fill('#3d3446')
        p.noise(6, 0.5)
        p.bevel('#5a4c66', '#221c2a', 1)
        p.rect(0, p.h // 2, p.w, p.h // 2 + 1, GOLD)
        p.rect(0, p.h // 2 + 1, p.w, p.h // 2 + 2, GOLD_LO)

    def f_grip(p):
        p.fill(GRIP)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 5 == 0:
                    p.px(x, y, GRIP_HI)
                elif (y - x) % 5 == 0:
                    p.px(x, y, GRIP_LO)

    def f_pommel(p):
        p.fill(GOLD)
        p.noise(6, 0.5)
        p.bevel(GOLD_HI, GOLD_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 3.2, ROSE)
        circ_fill(p, cx - 1, cy - 1, 1.4, ROSE_HI)

    fpet = f_petal(ROSE, ROSE_HI, ROSE_LO)

    it = ItemDef("burial_blossoms")

    # hilt
    it.box((6.4, 0.2, 6.8), (9.6, 1.4, 9.2), mat=f_pommel)
    it.box((7.0, 1.4, 7.2), (9.0, 6.2, 8.8), mat=f_grip)
    it.box((5.8, 6.2, 6.9), (10.2, 7.8, 9.1), mat=f_guard)
    # petals — left & right: low (drooping), mid (flat), upper (raised)
    it.box((3.2, 5.5, 7.2), (6.0, 6.3, 8.8), mat=fpet,
           rotation={"origin": [6.0, 5.9, 8.0], "axis": "z", "angle": 22.5})
    it.box((10.0, 5.5, 7.2), (12.8, 6.3, 8.8), mat=fpet,
           rotation={"origin": [10.0, 5.9, 8.0], "axis": "z", "angle": -22.5})
    it.box((2.0, 6.6, 7.0), (5.8, 7.7, 9.0), mat=fpet)
    it.box((10.2, 6.6, 7.0), (14.0, 7.7, 9.0), mat=fpet)
    it.box((4.0, 7.8, 7.2), (6.2, 8.6, 8.8), mat=fpet,
           rotation={"origin": [6.2, 8.2, 8.0], "axis": "z", "angle": -22.5})
    it.box((9.8, 7.8, 7.2), (12.0, 8.6, 8.8), mat=fpet,
           rotation={"origin": [9.8, 8.2, 8.0], "axis": "z", "angle": 22.5})
    # blade
    it.box((5.2, 7.8, 7.35), (10.8, 22.6, 8.65),
           faces={"south": f_blade, "north": f_blade,
                  "east": f_edge, "west": f_edge, "up": f_tip, "down": f_guard})
    it.box((6.0, 22.6, 7.5), (10.0, 23.8, 8.5), mat=f_tip)
    it.box((6.9, 23.8, 7.7), (9.1, 24.7, 8.3), mat=f_tip)
    # raised centre rib on the front face
    it.box((7.5, 8.2, 8.65), (8.5, 22.3, 9.05),
           faces={"south": f_edge, "north": f_edge, "east": f_edge, "west": f_edge,
                  "up": f_edge, "down": f_edge})
    # drifting petals
    it.box((12.6, 15.8, 7.9), (13.4, 16.6, 8.5), mat=fpet,
           rotation={"origin": [13.0, 16.2, 8.2], "axis": "z", "angle": 22.5})
    it.box((3.2, 11.6, 7.9), (4.0, 12.4, 8.5), mat=fpet,
           rotation={"origin": [3.6, 12.0, 8.2], "axis": "z", "angle": -22.5})

    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  3. Dancing Fire Flowing Flame — Battle Lance (Soft Mist, Happy, Battle Mage)
# --------------------------------------------------------------------------- #

def build_dancing_fire_flowing_flame():
    RED = '#b3232c'; RED_HI = '#e2483c'; DARK_RED = '#6e141c'; SHAFT = '#961c25'
    FLAME = '#ff8a3c'; FLAME_HI = '#ffd27a'
    GOLD = '#d9a83c'; GOLD_HI = '#f2cf78'; GOLD_LO = '#8a6420'

    def f_shaft(p):
        p.fill(SHAFT)
        p.noise(5, 0.4)
        p.rect(0, 0, 1, p.h, RED_HI)
        p.rect(p.w - 1, 0, p.w, p.h, DARK_RED)
        for y in range(6, p.h, 13):
            p.px(p.w // 2, y, DARK_RED)

    def f_ring(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)

    def f_ribbon(p):
        p.vgrad('#ffc061', '#c22a22')
        p.noise(6, 0.5)
        p.rect(0, 0, p.w, 1, FLAME_HI)
        p.rect(0, p.h - 1, p.w, p.h, DARK_RED)

    def f_leaf(p):
        p.vgrad(FLAME_HI, '#d2352c')
        p.noise(5, 0.4)
        p.border(GOLD, 1)
        p.rect(p.w // 2, 0, p.w // 2 + 1, p.h, DARK_RED)
        p.rect(p.w // 2 - 1, 0, p.w // 2, p.h, GOLD_HI)

    def f_fin(p):
        p.fill(FLAME)
        p.noise(6, 0.5)
        p.rect(0, 0, p.w, 1, FLAME_HI)
        p.rect(0, p.h - 1, p.w, p.h, '#c22a22')

    def f_crescent(p):
        p.fill('#7c1a22')
        p.noise(6, 0.5)
        p.rect(0, 0, p.w, 1, RED_HI)
        p.rect(0, p.h - 1, p.w, p.h, DARK_RED)

    it = ItemDef("dancing_fire_flowing_flame")

    # butt crescent (horns pointing up)
    it.box((7.4, 0.2, 7.4), (8.6, 1.4, 8.6), mat=f_crescent)
    it.box((5.8, 0.5, 7.4), (7.4, 1.5, 8.6), mat=f_crescent)
    it.box((8.6, 0.5, 7.4), (10.2, 1.5, 8.6), mat=f_crescent)
    it.box((5.3, 1.5, 7.5), (6.0, 2.7, 8.5), mat=f_ring)
    it.box((10.0, 1.5, 7.5), (10.7, 2.7, 8.5), mat=f_ring)
    # shaft + golden rings
    it.box((7.35, 1.4, 7.35), (8.65, 21.2, 8.65), mat=f_shaft)
    for y in (4.6, 9.4, 14.2, 18.6):
        it.box((7.25, y, 7.25), (8.75, y + 0.6, 8.75), mat=f_ring)
    # flame ribbon winding up the shaft
    segs = [(8.65, 4.0), (6.40, 6.6), (8.65, 9.2), (6.40, 11.8), (8.65, 14.4), (6.40, 17.0)]
    for sx, sy in segs:
        it.box((sx, sy, 7.55), (sx + 0.95, sy + 2.2, 8.45), mat=f_ribbon)
    # collar + leaf blade
    it.box((6.6, 21.2, 7.0), (9.4, 22.0, 9.0), mat=f_ring)
    it.box((7.3, 22.0, 7.5), (8.7, 22.8, 8.5), mat=f_shaft)
    it.box((6.7, 22.8, 7.6), (9.3, 25.4, 8.4),
           faces={"south": f_leaf, "north": f_leaf, "east": f_leaf, "west": f_leaf,
                  "up": f_leaf, "down": f_ring})
    it.box((7.1, 25.4, 7.7), (8.9, 26.8, 8.3), mat=f_leaf)
    it.box((7.6, 26.8, 7.8), (8.4, 27.6, 8.2), mat=f_leaf)
    # flame fins
    it.box((5.9, 23.2, 7.7), (6.7, 24.4, 8.3), mat=f_fin,
           rotation={"origin": [6.7, 23.8, 8.0], "axis": "z", "angle": -22.5})
    it.box((9.3, 23.2, 7.7), (10.1, 24.4, 8.3), mat=f_fin,
           rotation={"origin": [9.3, 23.8, 8.0], "axis": "z", "angle": 22.5})

    it.center_on(8.0, 8.0, None)
    return it.display_scale(0.82)


# --------------------------------------------------------------------------- #
#  4. Mirrored Moon — Glove (Boundless Sea, Happy, Qi Master)
# --------------------------------------------------------------------------- #

def build_mirrored_moon():
    VIO = '#5b3f96'; VIO_HI = '#8a6fd0'; VIO_LO = '#33245c'
    SIL = '#cfd5e2'; SIL_HI = '#f2f5fa'; SIL_LO = '#8b91a3'
    PLATE = '#c6ccda'; MOON = '#efe9ff'; MOON_DK = '#4b3a8e'; GLOW = '#b9a6ff'

    f_violet = f_cloth(VIO, VIO_HI, VIO_LO, grain=8)

    def f_cuff(p):
        p.fill(VIO)
        p.noise(8, 0.55)
        p.rect(0, 0, p.w, 2, VIO_HI)
        p.rect(0, p.h - 2, p.w, p.h, VIO_LO)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 3.0, SIL)
        circ_fill(p, cx + 1.7, cy - 0.5, 2.6, VIO)

    def f_plate(p):
        p.fill(PLATE)
        p.noise(5, 0.4)
        p.bevel(SIL_HI, SIL_LO, 1)
        cy = p.h // 2
        r = 4.6
        # right: full moon — dark-violet disc with a glowing core
        cx1 = int(p.w * 0.66)
        circ_fill(p, cx1, cy, r, MOON_DK)
        circ_fill(p, cx1, cy, r - 1.7, MOON)
        circ_fill(p, cx1 - 1.1, cy - 1.1, 1.1, '#ffffff')
        # left: its mirror — a dark crescent (circle minus an offset circle)
        cx2 = int(p.w * 0.31)
        cx3, cy3 = cx2 + 1.9, cy - 0.6
        for y in range(p.h):
            for x in range(p.w):
                d1 = (x - cx2) ** 2 + (y - cy) ** 2
                d2 = (x - cx3) ** 2 + (y - cy3) ** 2
                if d1 <= r * r and d2 > r * r:
                    p.px(x, y, MOON_DK)
        # sparks on the mirror axis
        p.px(p.w // 2, cy - 5, '#ffffff')
        p.px(p.w // 2, cy + 5, '#ffffff')
        p.px(p.w // 2, cy, GLOW)

    def f_finger(p):
        p.fill(VIO)
        p.noise(8, 0.55)
        p.rect(0, 0, 1, p.h, VIO_LO)
        p.rect(p.w - 1, 0, p.w, p.h, VIO_LO)
        p.rect(1, 0, p.w - 1, 1, VIO_HI)

    def f_tip(p):
        p.fill(SIL)
        p.noise(5, 0.4)
        p.bevel(SIL_HI, SIL_LO, 1)
        p.rect(0, p.h // 2, p.w, p.h // 2 + 1, SIL_LO)

    def f_band(p):
        p.fill(SIL)
        p.noise(5, 0.4)
        p.bevel(SIL_HI, SIL_LO, 1)
        for x in range(3, p.w - 2, 6):
            p.px(x, p.h // 2, SIL_LO)

    it = ItemDef("mirrored_moon")

    # flared cuff with silver bands
    it.box((4.4, 0.6, 5.8), (11.6, 4.4, 10.2), mat=f_cuff)
    it.box((4.2, 0.6, 5.6), (11.8, 1.4, 10.4), mat=f_band)     # bottom lip
    it.box((4.6, 2.2, 5.5), (11.4, 2.7, 10.5), mat=f_band)     # mid coil
    it.box((4.2, 3.8, 5.6), (11.8, 4.6, 10.4), mat=f_band)     # top rim
    # hand body + mirror plate with the moon emblem
    it.box((5.0, 4.4, 6.4), (11.0, 8.6, 9.0), mat=f_violet)
    it.box((4.9, 5.0, 9.0), (11.1, 8.4, 9.7), mat=f_plate)
    # four fingers pointing up
    for k in range(4):
        x = 5.0 + 1.5 * k
        it.box((x, 8.6, 6.9), (x + 1.4, 11.6, 8.7), mat=f_finger)
        it.box((x, 11.6, 7.1), (x + 1.4, 12.4, 8.5), mat=f_tip)
    # knuckle guard bar across the finger bases
    it.box((4.9, 8.6, 8.7), (11.1, 9.2, 9.3), mat=f_tip)
    # thumb on the left
    it.box((3.8, 5.2, 6.8), (5.0, 8.2, 8.8), mat=f_violet)
    it.box((3.4, 7.6, 7.2), (4.4, 9.2, 8.6), mat=f_finger)

    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  5. Sixteen Leaves — Ninjato (Deception, Happy, Ninja)
# --------------------------------------------------------------------------- #

def build_sixteen_leaves():
    DS = '#454b58'; DS_HI = '#6a7382'; DS_LO = '#23272f'
    LEAF = '#7cc45c'; LEAF_HI = '#b8e78a'; LEAF_LO = '#3e6b34'
    WRAP = '#2c3a2c'; WRAP_HI = '#4a6046'; GOLD = '#c9982f'; PALE = '#cfd6c0'

    def f_blade(p):
        p.fill(DS)
        p.noise(5, 0.45)
        p.rect(0, 0, 1, p.h, DS_HI)                   # spine
        p.rect(p.w - 2, 0, p.w, p.h, PALE)             # cutting edge
        p.rect(p.w - 3, 0, p.w - 2, p.h, LEAF)         # green sheen line
        # sixteen leaf ticks: 9 on the left, 7 on the right
        for k in range(9):
            y = 5 + k * 6
            p.px(2, y, LEAF); p.px(3, y + 1, LEAF_HI); p.px(2, y + 2, LEAF_LO)
        for k in range(7):
            y = 8 + k * 7
            p.px(p.w - 5, y, LEAF); p.px(p.w - 4, y + 1, LEAF_HI); p.px(p.w - 5, y + 2, LEAF_LO)

    def f_edge(p):
        p.fill(PALE)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, '#f2f6ee')

    def f_handle(p):
        p.fill(WRAP)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, WRAP_HI)
                elif (y - x) % 4 == 0:
                    p.px(x, y, LEAF_LO)

    def f_guard(p):
        p.fill('#3c4350')
        p.noise(5, 0.5)
        p.bevel(GOLD, '#1c2029', 1)

    def f_guard_top(p):
        p.fill('#3c4350')
        p.noise(5, 0.5)
        p.border(GOLD, 1)
        cx, cy = p.w // 2, p.h // 2
        for dx, dy in ((0, -2), (0, -1), (-1, 0), (1, 0), (0, 1), (0, 2)):
            p.px(cx + dx, cy + dy, LEAF)
        p.px(cx - 1, cy - 1, LEAF_HI); p.px(cx + 1, cy + 1, LEAF_LO)

    def f_pommel(p):
        p.fill('#3c4350')
        p.noise(5, 0.5)
        p.border(DS_HI, 1)
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 2, cy - 2, cx + 2, cy + 2, DS_LO)

    def f_leaf(p):
        p.fill(LEAF)
        p.noise(8, 0.5)
        p.rect(0, p.h // 2, p.w, p.h // 2 + 1, LEAF_LO)
        p.rect(0, 0, p.w, 1, LEAF_HI)

    it = ItemDef("sixteen_leaves")

    it.box((7.2, 0.2, 7.2), (8.8, 1.6, 8.8), mat=f_pommel)          # square ring pommel
    it.box((7.2, 1.6, 7.3), (8.8, 7.0, 8.7), mat=f_handle)
    it.box((5.6, 7.0, 6.8), (10.4, 8.0, 9.2),
           faces={"south": f_guard, "north": f_guard, "east": f_guard, "west": f_guard,
                  "up": f_guard_top, "down": f_guard_top})
    it.box((7.05, 8.0, 7.5), (8.95, 22.4, 8.5),
           faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                  "up": f_edge, "down": f_guard})
    it.box((7.2, 22.4, 7.6), (8.8, 23.4, 8.4), mat=f_edge)
    it.box((7.5, 23.4, 7.7), (8.5, 24.0, 8.3), mat=f_edge)
    # drifting leaves
    it.box((4.4, 14.2, 7.8), (5.1, 14.9, 8.4), mat=f_leaf,
           rotation={"origin": [4.75, 14.55, 8.1], "axis": "z", "angle": 22.5})
    it.box((11.0, 10.2, 7.9), (11.7, 10.9, 8.5), mat=f_leaf,
           rotation={"origin": [11.35, 10.55, 8.2], "axis": "z", "angle": -22.5})

    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  6. Ghost Killer Seal — Tachi (Crying Devil, Void, Ghostblade)
# --------------------------------------------------------------------------- #

def build_ghost_killer_seal():
    BLACK = '#23222b'; BLACK_HI = '#3c3a48'
    RED = '#ff5a3c'; RED_DEEP = '#b3202c'; RED_DIM = '#7c2637'
    WRAP = '#1c1620'; WRAP_HI = '#4a2434'; IRON = '#3a3644'
    f_spine = f_solid('#1a1922', 4)

    def blade(stamp=False):
        def f(p):
            p.fill(BLACK)
            p.noise(4, 0.4)
            p.rect(p.w - 1, 0, p.w, p.h, RED)
            p.rect(p.w - 2, 0, p.w - 1, p.h, RED_DEEP)
            p.rect(p.w - 3, 0, p.w - 2, p.h, RED_DIM)
            p.rect(0, 0, 1, p.h, BLACK_HI)
            for y in range(2, p.h - 1, 6):
                p.px(p.w - 2, y, '#ffb37a')
            if stamp:
                sx, sy = p.w // 2 - 2, p.h - 8
                p.rect(sx, sy, sx + 5, sy + 5, '#c5232c')
                p.rect(sx + 1, sy + 1, sx + 4, sy + 4, '#7c1418')
                p.rect(sx + 2, sy + 2, sx + 3, sy + 3, RED)
        return f

    def f_handle(p):
        p.fill(WRAP)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 5 == 0:
                    p.px(x, y, WRAP_HI)
                elif (y - x) % 5 == 0:
                    p.px(x, y, '#0e0b12')

    def f_tsuba(p):
        p.fill(IRON)
        p.noise(5, 0.5)
        p.bevel('#55506a', '#1c1a24', 1)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 2.4, RED_DEEP)
        p.px(cx, cy, RED)

    def f_edge(p):
        p.fill(RED_DEEP)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, RED)

    def f_tip(p):
        p.fill('#2b2a34')
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, RED_DEEP)

    f_wisp = f_glow('#7c1418', '#ff8a5a')

    it = ItemDef("ghost_killer_seal")
    it.box((7.0, 0.2, 7.4), (8.6, 1.0, 8.6), mat=f_solid(IRON, 6))
    it.box((6.8, 1.0, 7.3), (8.8, 6.6, 8.7), mat=f_handle)
    it.box((5.8, 6.6, 6.9), (9.8, 7.8, 9.1), faces=F(f_tsuba))
    # curved blade in five steps + fang tip
    it.box((7.0, 7.8, 7.45), (9.0, 12.4, 8.55),
           faces={"south": blade(True), "north": blade(), "east": f_edge, "west": f_spine,
                  "up": f_tip, "down": f_spine})
    it.box((7.6, 12.4, 7.45), (9.8, 16.4, 8.55),
           faces={"south": blade(), "north": blade(), "east": f_edge, "west": f_spine,
                  "up": f_tip, "down": f_spine})
    it.box((8.6, 16.4, 7.45), (10.8, 19.6, 8.55),
           faces={"south": blade(), "north": blade(), "east": f_edge, "west": f_spine,
                  "up": f_tip, "down": f_spine})
    it.box((10.0, 19.6, 7.5), (12.0, 21.8, 8.5), mat=f_tip)
    it.box((11.4, 21.8, 7.6), (12.9, 23.2, 8.4), mat=f_tip)
    it.box((12.4, 23.2, 7.7), (13.2, 24.0, 8.3), mat=f_tip)
    # ghost wisps
    it.box((4.6, 15.0, 7.8), (5.4, 15.8, 8.4), mat=f_wisp)
    it.box((13.6, 12.6, 7.8), (14.4, 13.4, 8.4), mat=f_wisp)

    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  7. Divine Chain — Short Sword (Empty Waves, Samsara, Spellblade)
# --------------------------------------------------------------------------- #

def build_divine_chain():
    DARK = '#33343c'; DARK_HI = '#4c4e5c'
    EDGE = '#b9bfcc'; EDGE_HI = '#e8ecf4'
    GOLD = '#c9a13f'; GOLD_HI = '#ecd27c'; GOLD_LO = '#7a5c1c'
    RUBY = '#c5232c'; RUBY_HI = '#f26a6a'; RUBY_LO = '#5c0f16'
    WRAP = '#2a2730'; WRAP_HI = '#4a4458'

    def f_blade(p):
        p.fill(DARK)
        p.noise(5, 0.45)
        p.rect(0, 0, 1, p.h, EDGE_HI)
        p.rect(1, 0, 2, p.h, EDGE)
        p.rect(p.w - 1, 0, p.w, p.h, EDGE_HI)
        p.rect(p.w - 2, 0, p.w - 1, p.h, EDGE)
        cx = p.w // 2
        for y in range(4, p.h - 2, 5):
            p.px(cx, y, GOLD_HI)
            p.px(cx, y + 1, GOLD)
        p.px(cx - 2, p.h // 3, DARK_HI)
        p.px(cx + 2, p.h // 2, DARK_HI)

    def f_edge(p):
        p.fill(EDGE_HI)
        p.noise(4, 0.4)
        p.rect(p.w - 1, 0, p.w, p.h, EDGE)

    def f_barb(p):
        p.fill(DARK)
        p.noise(5, 0.45)
        p.rect(0, 0, 1, p.h, EDGE_HI)
        p.rect(1, 0, 2, p.h, EDGE)
        p.rect(p.w - 1, 0, p.w, p.h, EDGE_HI)
        p.rect(p.w - 2, 0, p.w - 1, p.h, EDGE)

    def f_guard(p):
        p.fill(DARK_HI)
        p.noise(5, 0.5)
        p.bevel(GOLD, DARK, 1)
        for x in range(3, p.w - 1, 5):
            p.px(x, p.h // 2, GOLD_HI)

    def f_grip(p):
        p.fill(WRAP)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, GOLD)
                elif (y - x) % 4 == 0:
                    p.px(x, y, WRAP_HI)

    def f_gold(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)

    def f_link(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        if p.w >= 4 and p.h >= 4:
            p.rect(cx - 1, cy - 1, cx + 1, cy + 1, GOLD_LO)

    def f_tip(p):
        p.fill(DARK)
        p.noise(5, 0.45)
        p.border(EDGE, 1, "lr")
        p.rect(0, p.h - 1, p.w, p.h, DARK)

    it = ItemDef("divine_chain")
    # dangling gold chain
    it.box((7.5, -1.4, 7.6), (8.5, -0.3, 8.4), mat=f_link)
    it.box((7.2, -2.4, 7.7), (8.2, -1.4, 8.3), mat=f_link)
    it.box((7.8, -3.2, 7.7), (8.8, -2.4, 8.3), mat=f_link)
    # hilt
    it.box((7.2, 0.2, 7.3), (8.8, 1.2, 8.7), mat=f_gold)
    it.box((7.0, 1.2, 7.2), (9.0, 5.2, 8.8), mat=f_grip)
    it.box((6.0, 5.2, 6.9), (10.0, 6.4, 9.1), mat=f_guard)
    it.box((4.6, 5.4, 7.1), (6.0, 6.2, 8.9), mat=f_guard,
           rotation={"origin": [6.0, 5.8, 8.0], "axis": "z", "angle": 22.5})
    it.box((10.0, 5.4, 7.1), (11.4, 6.2, 8.9), mat=f_guard,
           rotation={"origin": [10.0, 5.8, 8.0], "axis": "z", "angle": -22.5})
    it.box((7.3, 5.4, 9.1), (8.7, 6.6, 9.7),
           mat=f_gem(RUBY, RUBY_HI, RUBY_LO, frame=GOLD_HI))
    # blade with side barbs
    it.box((6.7, 6.4, 7.45), (9.3, 12.6, 8.55),
           faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                  "up": f_tip, "down": f_guard})
    it.box((5.2, 9.4, 7.5), (6.7, 10.8, 8.5), mat=f_barb)
    it.box((9.3, 9.4, 7.5), (10.8, 10.8, 8.5), mat=f_barb)
    it.box((7.1, 12.6, 7.5), (8.9, 14.6, 8.5), mat=f_blade)
    it.box((7.4, 14.6, 7.6), (8.6, 16.4, 8.4), mat=f_tip)
    it.box((7.7, 16.4, 7.7), (8.3, 17.2, 8.3), mat=f_tip)

    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  8. Death Savvy — Scythe (Peaceful Hermit, Royal Style, Exorcist)
# --------------------------------------------------------------------------- #

def build_death_savvy():
    WHITE = '#e6e9ef'; WHITE_LO = '#b9c0cf'
    GOLD = '#d9a83c'; GOLD_HI = '#f5d47c'; GOLD_LO = '#8a6420'
    CYAN = '#5fc3dc'; CYAN_HI = '#c8f2ff'; CYAN_LO = '#2a7c95'
    DARK = '#2c2833'; DARK_HI = '#4a4458'

    def f_shaft(p):
        p.fill(WHITE)
        p.noise(3, 0.35)
        p.rect(0, 0, 1, p.h, '#ffffff')
        p.rect(p.w - 1, 0, p.w, p.h, WHITE_LO)
        for y in range(10, p.h, 22):
            p.rect(0, y, p.w, y + 1, '#c6ccd8')

    def f_grip(p):
        p.fill(DARK)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, DARK_HI)

    f_gold = f_plate(GOLD, GOLD_HI, GOLD_LO, rivet=GOLD_LO, grain=5)

    def f_blade(p):
        p.vgrad('#f2f4f8', '#c2c8d4')
        p.noise(4, 0.4)
        p.rect(0, p.h - 2, p.w, p.h, '#ffffff')
        p.rect(0, p.h - 3, p.w, p.h - 2, '#dfe3ea')
        p.rect(0, 2, p.w, 3, GOLD)
        spiral(p, 6, p.h // 2, 3.2, 1.2, GOLD)
        spiral(p, p.w - 7, p.h // 2 + 1, 2.6, 1.1, '#c9a13f', flip=-1)

    def f_tooth(p):
        p.fill('#dfe3ea')
        p.noise(4, 0.4)
        p.rect(0, p.h - 1, p.w, p.h, '#ffffff')
        p.border('#9aa3b5', 1, "lr")

    def f_edge(p):
        p.fill('#eef1f6')
        p.noise(4, 0.4)
        p.rect(0, p.h - 1, p.w, p.h, '#b9c0cf')

    it = ItemDef("death_savvy")
    # shaft + grip + butt
    it.box((7.5, 0.4, 7.5), (8.5, 21.0, 8.5), mat=f_shaft)
    it.box((7.35, 0.4, 7.35), (8.65, 4.4, 8.65), mat=f_grip)
    it.box((7.3, 0.0, 7.3), (8.7, 0.8, 8.7), mat=f_gold)
    # head: collar, gold wings, cyan gem
    it.box((6.6, 20.6, 7.0), (9.4, 21.6, 9.0), mat=f_gold)
    it.box((4.6, 20.8, 7.2), (6.6, 21.6, 8.8), mat=f_gold)
    it.box((4.2, 21.6, 7.3), (5.0, 22.4, 8.7), mat=f_gold)
    it.box((9.4, 20.8, 7.2), (11.4, 21.6, 8.8), mat=f_gold)
    it.box((11.0, 21.6, 7.3), (11.8, 22.4, 8.7), mat=f_gold)
    it.box((7.3, 21.6, 8.6), (8.7, 22.8, 9.4),
           mat=f_gem(CYAN, CYAN_HI, CYAN_LO, frame=GOLD_HI))
    # crescent blade sweeping right, with teeth on the inner edge
    it.box((8.5, 21.7, 7.7), (11.8, 23.5, 8.3),
           faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                  "up": f_gold, "down": f_edge})
    it.box((11.8, 21.2, 7.7), (14.4, 22.9, 8.3), mat=f_blade)
    it.box((14.4, 20.3, 7.7), (16.4, 22.0, 8.3), mat=f_blade)
    it.box((16.4, 19.0, 7.7), (17.9, 20.9, 8.3), mat=f_blade)
    it.box((17.4, 17.4, 7.7), (18.5, 19.5, 8.3), mat=f_blade)
    it.box((17.7, 15.8, 7.75), (18.4, 17.6, 8.25), mat=f_tooth)
    it.box((12.4, 20.4, 7.8), (13.2, 21.2, 8.2), mat=f_tooth)
    it.box((14.8, 19.5, 7.8), (15.6, 20.3, 8.2), mat=f_tooth)
    it.box((16.7, 18.2, 7.8), (17.5, 19.0, 8.2), mat=f_tooth)
    it.box((17.7, 16.6, 7.8), (18.4, 17.4, 8.2), mat=f_tooth)

    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  9. Silent Roar — Dagger (Cruel Silence, Samsara, Assassin)
# --------------------------------------------------------------------------- #

def build_silent_roar():
    DARK = '#3b3947'; DARK_HI = '#5a5770'
    CYAN = '#7fe0e8'; CYAN_DIM = '#3f8f9c'
    WRAP = '#2a2233'; WRAP_HI = '#4a3a5c'
    EDGE = '#cfd3df'; EDGE_HI = '#f0f3fa'
    f_spine = f_solid(DARK, 4)

    def f_blade(p):
        p.fill(DARK)
        p.noise(5, 0.45)
        p.rect(p.w - 1, 0, p.w, p.h, EDGE_HI)
        p.rect(p.w - 2, 0, p.w - 1, p.h, EDGE)
        p.rect(0, 0, 1, p.h, DARK_HI)
        # sound-wave arcs rising from the guard
        cx, cy = p.w // 2 - 1, p.h - 1
        arc(p, cx, cy, 7.2, 240, 300, CYAN_DIM)
        arc(p, cx, cy, 4.9, 240, 300, CYAN)
        arc(p, cx, cy, 2.6, 240, 300, CYAN)
        p.px(cx, cy - 9, CYAN)

    def f_edge(p):
        p.fill('#aab0bf')
        p.noise(4, 0.4)
        p.rect(p.w - 1, 0, p.w, p.h, EDGE_HI)

    def f_guard(p):
        p.fill(DARK_HI)
        p.noise(5, 0.5)
        p.bevel('#7a7696', '#221f2c', 1)
        for x in range(3, p.w - 1, 5):
            p.px(x, p.h // 2, CYAN_DIM)

    def f_grip(p):
        p.fill(WRAP)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, WRAP_HI)
                elif (y - x) % 4 == 0:
                    p.px(x, y, '#141019')

    def f_tip(p):
        p.fill(DARK)
        p.noise(5, 0.45)
        p.rect(p.w - 2, 0, p.w, p.h, EDGE_HI)

    it = ItemDef("silent_roar")
    it.box((7.3, 0.4, 7.4), (8.7, 1.2, 8.6), mat=f_solid('#2a2233', 6))
    it.box((7.15, 1.2, 7.35), (8.85, 4.4, 8.65), mat=f_grip)
    it.box((6.0, 4.4, 7.0), (10.0, 5.2, 9.0), mat=f_guard)
    it.box((5.0, 4.5, 7.2), (6.0, 5.1, 8.8), mat=f_guard,
           rotation={"origin": [6.0, 4.8, 8.0], "axis": "z", "angle": 22.5})
    it.box((10.0, 4.5, 7.2), (11.0, 5.1, 8.8), mat=f_guard,
           rotation={"origin": [10.0, 4.8, 8.0], "axis": "z", "angle": -22.5})
    it.box((6.7, 5.2, 7.5), (9.3, 12.6, 8.5),
           faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_spine,
                  "up": f_tip, "down": f_guard})
    it.box((6.3, 8.2, 7.6), (6.7, 9.4, 8.4), mat=f_tip)           # spine barb
    it.box((7.2, 12.6, 7.6), (8.8, 13.6, 8.4), mat=f_tip)
    it.box((7.5, 13.6, 7.7), (8.5, 14.6, 8.3), mat=f_tip)

    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  10. Flying Drops' Tonfa — Tonfa (Flying Drops, Samsara, Grappler)
# --------------------------------------------------------------------------- #

def build_flying_drops_tonfa():
    STEEL = '#6b7891'; STEEL_HI = '#a7b6d0'; STEEL_LO = '#3f4a60'
    GOLD = '#d9a83c'; GOLD_HI = '#f2cf78'; GOLD_LO = '#8a6420'
    AQUA = '#6fd8e8'; AQUA_HI = '#d2f6ff'
    WRAP = '#2b2f3c'; WRAP_HI = '#4a5068'; SIL = '#cfd5e2'; SIL_HI = '#f2f5fa'; SIL_LO = '#8b91a3'

    def drop(p, cx, cy, col=AQUA):
        for dx, dy in ((0, -2), (0, -1), (-1, 0), (-1, 1), (0, 0), (1, 0), (0, 1), (1, 1), (0, 2)):
            p.px(cx + dx, cy + dy, col)
        p.px(cx - 1, cy + 1, AQUA_HI)

    def f_shaft(p):
        p.fill(STEEL)
        p.noise(5, 0.45)
        p.rect(0, 0, 1, p.h, STEEL_HI)
        p.rect(p.w - 1, 0, p.w, p.h, STEEL_LO)
        for y in range(6, p.h, 9):
            p.px(p.w // 2, y, STEEL_LO)
        drop(p, p.w // 2, p.h // 3)

    def f_cap(p):
        p.fill(STEEL_HI)
        p.noise(5, 0.45)
        p.border(GOLD, 1)
        cx, cy = p.w // 2, p.h // 2
        drop(p, cx, cy)

    def f_band(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)

    def f_handle(p):
        p.fill(WRAP)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, WRAP_HI)
                elif (y - x) % 4 == 0:
                    p.px(x, y, '#141824')

    f_silver = f_metal(SIL, SIL_HI, SIL_LO)
    f_dropg = f_glow('#2a8ca0', '#c8f6ff')

    it = ItemDef("flying_drops_tonfa")
    # the baton
    it.box((9.6, 1.6, 7.4), (11.2, 15.6, 8.6), mat=f_shaft)
    it.box((9.4, 15.6, 7.2), (11.4, 16.8, 8.8), mat=f_cap)
    it.box((9.4, 0.4, 7.2), (11.4, 1.6, 8.8), mat=f_cap)
    it.box((9.5, 4.0, 7.3), (11.3, 4.6, 8.7), mat=f_band)
    it.box((9.5, 11.4, 7.3), (11.3, 12.0, 8.7), mat=f_band)
    it.box((10.05, 16.8, 7.65), (10.75, 17.3, 8.35), mat=f_dropg)   # droplet on top
    # perpendicular handle
    it.box((6.4, 7.0, 7.35), (9.6, 8.6, 8.65), mat=f_handle)
    it.box((5.6, 6.9, 7.2), (6.4, 8.7, 8.8), mat=f_band)
    it.box((8.4, 6.8, 7.2), (9.0, 8.8, 8.8), mat=f_silver)
    # flying droplets
    it.box((12.2, 12.4, 7.8), (12.9, 13.4, 8.4), mat=f_dropg)
    it.box((12.6, 10.0, 7.75), (13.2, 10.8, 8.35), mat=f_dropg)
    it.box((8.3, 12.6, 7.8), (8.9, 13.5, 8.4), mat=f_dropg)

    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  11. Blood Vanishing Soul — Claw (Demon Subduer, Wind Howl, Brawler)
# --------------------------------------------------------------------------- #

def build_blood_vanishing_soul():
    BLACK = '#1f1c24'; BLACK_HI = '#39364a'
    EDGE = '#b9bfcc'; EDGE_HI = '#eef1f7'
    RED = '#c5232c'; RED_HI = '#f05a5a'; RED_LO = '#5c0f16'
    LEATHER = '#3d2a26'; LEATHER_HI = '#5f423a'; LEATHER_LO = '#221613'
    GOLD = '#c9a13f'
    f_spine = f_solid('#17151d', 4)

    def f_blade(p):
        p.fill(BLACK)
        p.noise(4, 0.4)
        p.rect(p.w - 3, 0, p.w - 2, p.h, '#565266')
        p.rect(p.w - 2, 0, p.w - 1, p.h, EDGE)
        p.rect(p.w - 1, 0, p.w, p.h, EDGE_HI)
        p.rect(0, 0, 1, p.h, BLACK_HI)
        p.rect(1, 0, 2, p.h, '#5c1f24')
        for y in range(3, p.h - 1, 5):
            p.px(1, y, RED)

    def f_edge(p):
        p.fill('#aab0bf')
        p.noise(4, 0.4)
        p.rect(p.w - 1, 0, p.w, p.h, EDGE_HI)

    def f_tip(p):
        p.fill(BLACK)
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, EDGE_HI)
        p.rect(p.w - 3, 0, p.w - 2, p.h, EDGE)

    f_wrap = f_leather(LEATHER, LEATHER_HI, LEATHER_LO, grain=9)

    def f_plate(p):
        p.fill('#2e2b38')
        p.noise(5, 0.5)
        p.bevel('#4a4658', '#15131c', 1)
        if p.w >= 8:
            for x in range(4, p.w - 3, 8):
                p.px(x, 2, GOLD)

    def f_strap(p):
        p.fill(LEATHER)
        p.noise(8, 0.6)
        p.rect(0, 0, p.w, 1, LEATHER_HI)
        p.rect(0, p.h - 1, p.w, p.h, LEATHER_LO)
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 1, cy - 1, cx + 1, cy + 1, GOLD)

    it = ItemDef("blood_vanishing_soul")
    # grip bar + knuckle plate + straps + gem
    it.box((3.6, 5.6, 6.6), (12.4, 7.8, 9.4), mat=f_wrap)
    it.box((3.8, 7.8, 6.9), (12.2, 9.2, 9.1), mat=f_plate)
    it.box((4.8, 5.4, 6.4), (5.9, 7.9, 9.6), mat=f_strap)
    it.box((10.1, 5.4, 6.4), (11.2, 7.9, 9.6), mat=f_strap)
    it.box((7.5, 7.9, 9.1), (8.5, 9.1, 9.6),
           mat=f_gem(RED, RED_HI, RED_LO, frame=GOLD))
    # three curved talons
    for x0 in (4.4, 7.4, 10.4):
        it.box((x0, 9.2, 7.55), (x0 + 2.0, 13.6, 8.45),
               faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_spine,
                      "up": f_tip, "down": f_plate})
        it.box((x0 + 0.8, 13.6, 7.6), (x0 + 2.8, 17.4, 8.4),
               faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_spine,
                      "up": f_tip, "down": f_spine})
        it.box((x0 + 1.6, 17.4, 7.65), (x0 + 3.4, 20.4, 8.35),
               faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_spine,
                      "up": f_tip, "down": f_spine})
        it.box((x0 + 2.2, 20.4, 7.7), (x0 + 3.0, 22.2, 8.3), mat=f_tip)
        it.box((x0 + 2.5, 22.2, 7.75), (x0 + 2.9, 23.0, 8.25), mat=f_tip)

    return it.center_on(8.0, 8.0, None)


