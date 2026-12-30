"""designs_weapons3.py — remaining silver weapons, part B (17 items).

Great Swords x2, Auto Pistols x2, Rifles x2, Revolvers x2, Battle Lance,
Cane, Magic Staff, Brooms x2, Ninjato, Glove, Claw.
"""
from __future__ import annotations

import math

from mcgen import ItemDef, P, C, mix, shade
from paintlib import (f_solid, f_plate, f_cloth, f_leather, f_metal, f_grad,
                      f_glow, f_gem, compose)

from designs_weapons import circ_fill, arc, spiral, F, f_petal


def line(p, x0, y0, x1, y1, col, thick=1):
    n = int(max(abs(x1 - x0), abs(y1 - y0)) * 1.5) + 1
    for i in range(n + 1):
        t = i / n
        x = round(x0 + (x1 - x0) * t)
        y = round(y0 + (y1 - y0) * t)
        p.rect(x, y, x + thick, y + thick, col)


class Boxer:
    """adds boxes, optionally mirrored around x = 8"""

    def __init__(self, it, flip=False):
        self.it = it
        self.flip = flip

    def box(self, fr, to, **kw):
        if self.flip:
            fr, to = (16.0 - to[0], fr[1], fr[2]), (16.0 - fr[0], to[1], to[2])
        return self.it.box(fr, to, **kw)


# --------------------------------------------------------------------------- #
#  28. Flame Shadow — Great Sword (Flowing Cloud, Blue Rain, Blade Master)
# --------------------------------------------------------------------------- #

def build_flame_shadow():
    BLADE = '#2a2c33'; BLADE_HI = '#4a4d5a'
    EMBER = '#ff7a2c'; EMBER_HI = '#ffc46a'; EMBER_LO = '#8a2a10'
    GUN = '#3e5a7a'; GUN_HI = '#6f8fb8'; GUN_LO = '#22364c'
    GOLD = '#c9a13f'; GOLD_HI = '#ecd27c'; GOLD_LO = '#7a5c1c'
    GRIP = '#2d2a33'; GRIP_HI = '#d2622c'; GRIP_LO = '#15131a'

    def f_blade(p):
        p.fill(BLADE)
        p.noise(4, 0.4)
        # glowing hot edge (right) and steel spine (left)
        p.rect(p.w - 1, 0, p.w, p.h, EMBER_HI)
        p.rect(p.w - 2, 0, p.w - 1, p.h, EMBER)
        p.rect(p.w - 3, 0, p.w - 2, p.h, EMBER_LO)
        p.rect(0, 0, 1, p.h, BLADE_HI)
        # centre groove
        p.rect(p.w // 2 - 2, 0, p.w // 2 + 2, p.h, '#1d1d24')
        # ember cracks
        for k in range(8):
            y = 5 + k * 6
            x = 5 + (k * 7) % 8
            p.px(x, y, EMBER)
            p.px(x + 1, y + 1, EMBER_HI)
            p.px(x - 1, y + 1, '#c2410f')

    def f_edge(p):
        p.fill(EMBER_LO)
        p.noise(4, 0.4)
        p.rect(p.w - 1, 0, p.w, p.h, EMBER)

    def f_tip(p):
        p.fill('#2f3038')
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, EMBER)

    def f_guard(p):
        p.fill(GUN)
        p.noise(5, 0.5)
        p.bevel(GUN_HI, GUN_LO, 1)
        p.rect(0, p.h // 2 - 1, p.w, p.h // 2 + 1, GOLD)
        p.rect(0, p.h // 2 + 1, p.w, p.h // 2 + 2, GOLD_LO)
        for x in range(3, p.w - 1, 6):
            p.px(x, 1, GOLD_HI)

    def f_grip(p):
        p.fill(GRIP)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 5 == 0:
                    p.px(x, y, GRIP_HI)
                elif (y - x) % 5 == 0:
                    p.px(x, y, GRIP_LO)

    def f_pommel(p):
        p.fill('#2f3038')
        p.noise(5, 0.5)
        p.bevel(BLADE_HI, '#111116', 1)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 3.0, EMBER)
        circ_fill(p, cx - 1, cy - 1, 1.3, EMBER_HI)

    it = ItemDef("flame_shadow")
    it.box((6.6, 0.2, 6.9), (9.4, 1.2, 9.1), mat=f_pommel)
    it.box((7.0, 1.2, 7.2), (9.0, 5.8, 8.8), mat=f_grip)
    it.box((5.4, 5.8, 6.9), (10.6, 7.6, 9.1), mat=f_guard)
    it.box((4.2, 6.1, 7.1), (5.4, 6.9, 8.9), mat=f_guard,
           rotation={"origin": [5.4, 6.5, 8.0], "axis": "z", "angle": 22.5})
    it.box((10.6, 6.1, 7.1), (11.8, 6.9, 8.9), mat=f_guard,
           rotation={"origin": [10.6, 6.5, 8.0], "axis": "z", "angle": -22.5})
    it.box((5.4, 7.6, 7.4), (10.6, 20.8, 8.6),
           faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                  "up": f_tip, "down": f_guard})
    it.box((6.0, 20.8, 7.5), (10.0, 22.0, 8.5), mat=f_tip)
    it.box((6.8, 22.0, 7.6), (9.2, 23.0, 8.4), mat=f_tip)
    # serrated spine notches
    for y in (9.6, 13.6, 17.6):
        it.box((4.6, y, 7.5), (5.4, y + 1.0, 8.5), mat=f_tip)
    # drifting embers
    f_em = f_glow(EMBER_LO, EMBER_HI)
    it.box((12.4, 15.8, 7.9), (13.2, 16.6, 8.5), mat=f_em)
    it.box((3.4, 12.2, 7.9), (4.2, 13.0, 8.5), mat=f_em)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  29. Rushing Thunder Sword — Great Sword (Brilliant Edge, Heavenly Sword, Berserker)
# --------------------------------------------------------------------------- #

def build_rushing_thunder_sword():
    STEEL = '#a8b0c2'; STEEL_HI = '#e4e9f2'; STEEL_LO = '#646a7e'
    ZIG = '#ffe066'; ZIG_HI = '#fff8c0'; BLUE = '#6fd0ff'
    GOLD = '#d9a83c'; GOLD_HI = '#f5d47c'; GOLD_LO = '#8a6420'
    GRIP = '#2b3450'; GRIP_HI = '#46567e'; GRIP_LO = '#141a2c'

    def f_blade(p):
        p.fill(STEEL)
        p.noise(4, 0.4)
        p.rect(0, 0, 2, p.h, STEEL_HI)
        p.rect(p.w - 2, 0, p.w, p.h, STEEL_HI)
        p.rect(2, 0, 3, p.h, STEEL_LO)
        p.rect(p.w - 3, 0, p.w - 2, p.h, STEEL_LO)
        # lightning zig-zag down the fuller
        cx = p.w // 2
        pts = []
        y = 4
        side = -1
        while y < p.h - 4:
            pts.append((cx + side * 3, y))
            y += 7
            side = -side
        for i in range(len(pts) - 1):
            line(p, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], BLUE, 3)
        for i in range(len(pts) - 1):
            line(p, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], ZIG, 2)
        for (x, y) in pts:
            p.px(x, y, ZIG_HI)

    def f_edge(p):
        p.fill(STEEL_HI)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, '#ffffff')
        p.rect(p.w - 1, 0, p.w, p.h, STEEL_LO)

    def f_tip(p):
        p.fill('#c3c8d4')
        p.noise(5, 0.4)
        p.rect(0, p.h - 1, p.w, p.h, STEEL_HI)
        p.border(STEEL_LO, 1, "lr")

    def f_gold(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)

    def f_grip(p):
        p.fill(GRIP)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 5 == 0:
                    p.px(x, y, GRIP_HI)
                elif (y - x) % 5 == 0:
                    p.px(x, y, GRIP_LO)

    it = ItemDef("rushing_thunder_sword")
    it.box((6.6, 0.2, 6.9), (9.4, 1.2, 9.1), mat=f_gold)
    it.box((7.0, 1.2, 7.2), (9.0, 6.2, 8.8), mat=f_grip)
    it.box((5.6, 6.2, 6.9), (10.4, 7.8, 9.1), mat=f_gold)
    it.box((4.0, 6.6, 7.1), (5.6, 7.4, 8.9), mat=f_gold,
           rotation={"origin": [5.6, 7.0, 8.0], "axis": "z", "angle": 22.5})
    it.box((10.4, 6.6, 7.1), (12.0, 7.4, 8.9), mat=f_gold,
           rotation={"origin": [10.4, 7.0, 8.0], "axis": "z", "angle": -22.5})
    it.box((5.3, 7.8, 7.4), (10.7, 21.6, 8.6),
           faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                  "up": f_tip, "down": f_gold})
    it.box((6.0, 21.6, 7.5), (10.0, 22.8, 8.5), mat=f_tip)
    it.box((6.9, 22.8, 7.6), (9.1, 23.8, 8.4), mat=f_tip)
    # gem on the guard
    it.box((7.3, 6.5, 9.1), (8.7, 7.5, 9.6),
           mat=f_gem(BLUE, '#d6f4ff', '#2a7c9c', frame=GOLD_HI))
    # electric sparks
    f_sp = f_glow('#b08a1c', ZIG_HI)
    it.box((12.4, 14.6, 7.9), (13.2, 15.4, 8.5), mat=f_sp)
    it.box((3.2, 10.6, 7.9), (4.0, 11.4, 8.5), mat=f_sp)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  30. Hunting Seeker — Automatic Pistol (Dazzling Hundred Blossoms, Tyranny, Spitfire)
# --------------------------------------------------------------------------- #

def build_hunting_seeker():
    GUN = '#2e323c'; GUN_HI = '#565e70'; GUN_LO = '#15171d'
    MAR = '#7a2a34'; MAR_HI = '#a84a58'; MAR_LO = '#3f1218'
    DARK = '#1c1e24'

    f_gun = f_metal(GUN, GUN_HI, GUN_LO)
    f_mar = f_plate(MAR, MAR_HI, MAR_LO, grain=5)
    f_dark = f_solid(DARK, 4)
    f_rub = f_leather('#22242a', '#3a3e48', '#101216', grain=8)

    def f_slide(p):
        f_gun(p)
        p.rect(0, p.h // 2 - 1, p.w, p.h // 2 + 1, MAR)
        p.rect(0, p.h // 2, p.w, p.h // 2 + 1, MAR_HI)
        # serrations at the back
        for x in range(1, 7, 2):
            p.rect(x, 1, x + 1, p.h - 1, GUN_LO)

    def f_muzzle(p):
        p.fill(DARK)
        p.noise(4, 0.4)
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 1, cy - 1, cx + 1, cy + 1, '#08090c')

    it = ItemDef("hunting_seeker")
    it.box((4.6, 8.8, 7.2), (12.4, 10.6, 8.8), mat=f_slide)       # slide
    it.box((6.4, 10.6, 7.4), (11.4, 11.4, 8.6), mat=f_mar)        # top rail
    it.box((12.4, 9.0, 7.3), (13.2, 10.4, 8.7), mat=f_muzzle)     # muzzle
    it.box((6.0, 7.2, 7.3), (10.2, 8.8, 8.7), mat=f_gun)          # body
    it.box((8.2, 9.4, 8.8), (11.6, 10.2, 9.2), mat=f_mar)         # maroon rail accent
    it.box((6.2, 3.4, 7.4), (8.6, 7.2, 8.6), mat=f_rub)           # grip
    it.box((6.0, 2.8, 7.3), (8.8, 3.4, 8.7), mat=f_mar)           # magazine base
    it.box((8.6, 6.4, 7.8), (9.4, 7.2, 8.2), mat=f_dark)          # trigger
    it.box((5.4, 10.6, 7.6), (6.4, 11.4, 8.4), mat=f_dark)        # rear sight
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  31. Bright Blossoms' Auto Pistol — (Bright Blossoms, Hundred Blossoms, Spitfire)
# --------------------------------------------------------------------------- #

def build_bright_blossoms_pistol():
    CREAM = '#e8e4d8'; CREAM_HI = '#fffdf4'; CREAM_LO = '#b0a890'
    ROSE = '#c9556f'; ROSE_HI = '#f0a0b4'; ROSE_LO = '#7c2f48'
    GRN = '#6fae4f'; GRN_LO = '#2f5c28'
    GOLD = '#c9a13f'

    def blossom(p, x, y, col=ROSE, hi=ROSE_HI):
        p.px(x, y, hi)
        for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1)):
            p.px(x + dx, y + dy, col)

    def f_slide(p):
        p.fill(CREAM)
        p.noise(4, 0.4)
        p.bevel(CREAM_HI, CREAM_LO, 1)
        # engraved blossoms along the slide
        for k, x in enumerate(range(5, p.w - 4, 9)):
            blossom(p, x, p.h // 2, ROSE, ROSE_HI)
            p.px(x + 3, p.h // 2 - 2, GRN); p.px(x + 4, p.h // 2 - 1, GRN_LO)
        p.rect(0, p.h - 2, p.w, p.h - 1, GRN)

    def f_body(p):
        p.fill(CREAM)
        p.noise(4, 0.4)
        p.bevel(CREAM_HI, CREAM_LO, 1)
        blossom(p, p.w // 2, p.h // 2, ROSE, ROSE_HI)

    def f_grip(p):
        p.fill(ROSE_LO)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 5 == 0:
                    p.px(x, y, ROSE)
                elif (y - x) % 5 == 0:
                    p.px(x, y, '#4a1a2c')
        p.rect(0, 0, p.w, 1, ROSE_HI)

    def f_muzzle(p):
        p.fill(ROSE_LO)
        p.noise(4, 0.4)
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 1, cy - 1, cx + 1, cy + 1, '#2a0f18')

    def f_base(p):
        p.fill(GRN)
        p.noise(5, 0.4)
        p.bevel('#a8e084', GRN_LO, 1)
        p.rect(p.w // 2 - 1, 0, p.w // 2 + 1, p.h, GOLD)

    it = ItemDef("bright_blossoms_pistol")
    it.box((5.4, 9.0, 7.3), (12.0, 10.6, 8.7), mat=f_slide)
    it.box((12.0, 9.2, 7.4), (12.6, 10.4, 8.6), mat=f_muzzle)
    it.box((6.4, 7.6, 7.4), (10.4, 9.0, 8.6), mat=f_body)
    it.box((6.6, 3.8, 7.5), (8.8, 7.6, 8.5), mat=f_grip)
    it.box((6.4, 3.2, 7.4), (9.2, 3.8, 8.6), mat=f_base)
    it.box((8.8, 6.6, 7.8), (9.6, 7.6, 8.2), mat=f_solid('#2a0f18', 4))
    it.box((5.8, 10.6, 7.6), (6.8, 11.4, 8.4), mat=f_solid(GRN_LO, 4))
    # drifting petal
    it.box((12.9, 11.0, 7.8), (13.6, 11.7, 8.4), mat=f_petal(ROSE, ROSE_HI, ROSE_LO),
           rotation={"origin": [13.25, 11.35, 8.1], "axis": "z", "angle": 22.5})
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  32. Drifting — Rifle (Bullet Rain, Blue Rain, Spitfire)
# --------------------------------------------------------------------------- #

def build_drifting():
    NAVY = '#3a4a66'; NAVY_HI = '#647aa0'; NAVY_LO = '#1c2638'
    STEEL = '#8a94a8'; STEEL_HI = '#c8d0de'; STEEL_LO = '#4a5468'
    WOOD = '#7a5a3c'; WOOD_HI = '#a67e58'; WOOD_LO = '#3f2c1a'
    DARK = '#22262e'; LENS = '#7fd0ff'; LENS_HI = '#e6f8ff'

    f_navy = f_metal(NAVY, NAVY_HI, NAVY_LO)
    f_steel = f_metal(STEEL, STEEL_HI, STEEL_LO)
    f_wood = f_leather(WOOD, WOOD_HI, WOOD_LO, grain=8)
    f_dark = f_solid(DARK, 4)

    def f_scope(p):
        p.fill('#262b36')
        p.noise(5, 0.5)
        p.bevel('#454e60', '#12151c', 1)
        for x in range(4, p.w - 2, 8):
            p.rect(x, 0, x + 1, p.h, '#0e1016')

    it = ItemDef("drifting")
    it.box((1.4, 7.6, 7.4), (2.4, 9.8, 8.6), mat=f_dark)          # butt plate
    it.box((2.4, 8.2, 7.4), (5.2, 9.4, 8.6), mat=f_wood)          # stock
    it.box((5.2, 8.2, 7.3), (9.0, 9.6, 8.7), mat=f_navy)          # receiver
    it.box((9.0, 8.9, 7.55), (13.0, 9.9, 8.45), mat=f_steel)      # barrel
    it.box((13.0, 8.7, 7.4), (13.8, 10.1, 8.6), mat=f_dark)       # muzzle
    it.box((6.2, 9.6, 7.5), (9.8, 10.8, 8.5), mat=f_scope)        # scope tube
    it.box((9.8, 9.8, 7.6), (10.2, 10.6, 8.4), mat=f_glow('#2a7cac', LENS_HI))  # lens
    it.box((5.8, 9.8, 7.6), (6.2, 10.6, 8.4), mat=f_dark)         # eyepiece
    it.box((6.6, 5.8, 7.5), (8.0, 8.2, 8.5), mat=f_wood)          # grip
    it.box((8.8, 6.4, 7.5), (10.2, 8.2, 8.5), mat=f_dark)         # magazine
    it.box((7.2, 9.6, 7.6), (7.8, 10.2, 8.4), mat=f_steel)        # bolt knob
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  33. Flashing Shadow — Rifle (Life Extinguisher, Thunderclap, Mechanic)
# --------------------------------------------------------------------------- #

def build_flashing_shadow():
    OLIVE = '#7c7a3a'; OLIVE_HI = '#a8a458'; OLIVE_LO = '#3e3c18'
    GUN = '#2e323c'; GUN_HI = '#565e70'; GUN_LO = '#14161c'
    BRASS = '#c9a13f'; BRASS_HI = '#ecd27c'; BRASS_LO = '#7a5c1c'
    DARK = '#1c1e24'; LENS = '#c8f06a'; LENS_HI = '#f4ffd0'

    f_olive = f_metal(OLIVE, OLIVE_HI, OLIVE_LO)
    f_gun = f_metal(GUN, GUN_HI, GUN_LO)
    f_brass = f_plate(BRASS, BRASS_HI, BRASS_LO, grain=5)
    f_dark = f_solid(DARK, 4)

    def f_scope(p):
        p.fill('#262b36')
        p.noise(5, 0.5)
        p.bevel('#454e60', '#12151c', 1)
        for x in range(4, p.w - 2, 9):
            p.rect(x, 0, x + 1, p.h, '#0e1016')

    it = ItemDef("flashing_shadow")
    it.box((1.0, 7.8, 7.4), (1.8, 9.8, 8.6), mat=f_dark)          # butt plate
    it.box((1.8, 8.0, 7.35), (6.0, 9.6, 8.65), mat=f_olive)       # stock
    it.box((6.0, 8.4, 7.3), (10.0, 9.6, 8.7), mat=f_olive)        # receiver
    it.box((10.0, 9.4, 7.6), (13.4, 10.4, 8.4), mat=f_gun)        # barrel
    it.box((13.4, 9.2, 7.4), (14.2, 10.6, 8.6), mat=f_gun)        # muzzle brake
    it.box((6.4, 10.6, 7.4), (11.0, 11.8, 8.6), mat=f_scope)      # scope
    it.box((11.0, 10.8, 7.6), (11.4, 11.6, 8.4), mat=f_glow('#4a6a1c', LENS_HI))
    it.box((6.0, 10.8, 7.6), (6.4, 11.6, 8.4), mat=f_dark)        # eyepiece
    it.box((8.6, 6.6, 7.45), (10.0, 8.4, 8.55), mat=f_brass)      # magazine
    it.box((6.6, 6.2, 7.5), (8.0, 8.4, 8.5), mat=f_dark)          # grip
    it.box((4.6, 7.2, 7.5), (5.8, 8.0, 8.5), mat=f_brass)         # canister
    it.box((11.6, 6.8, 7.6), (12.2, 9.4, 8.4), mat=f_gun)         # folded bipod leg
    it.box((2.6, 9.6, 7.5), (3.6, 10.1, 8.5), mat=f_brass)        # stock latch
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  Revolvers (shared geometry, mirrored pair)
# --------------------------------------------------------------------------- #

def _revolver_geo(b, P):
    """P: dict of painters; b: Boxer"""
    b.box((8.0, 9.4, 7.4), (12.6, 10.4, 8.6), mat=P["barrel"])
    b.box((12.6, 9.3, 7.3), (13.2, 10.5, 8.7), mat=P["dark"])
    b.box((5.4, 7.6, 7.1), (8.2, 9.4, 8.9), mat=P["cylinder"])
    b.box((5.4, 9.4, 7.4), (9.2, 10.0, 8.6), mat=P["frame"])
    b.box((5.4, 7.0, 7.4), (8.2, 7.6, 8.6), mat=P["frame"])
    b.box((8.2, 7.4, 7.4), (9.4, 9.4, 8.6), mat=P["frame"])
    b.box((4.6, 9.4, 7.6), (5.4, 10.3, 8.4), mat=P["dark"])     # hammer
    b.box((4.6, 3.4, 7.5), (6.8, 7.2, 8.5), mat=P["grip"])
    b.box((7.0, 6.4, 7.75), (8.4, 7.4, 8.25), mat=P["dark"])    # trigger guard


def _revolver_painters(steel, steel_hi, steel_lo, cyl, cyl_hi, cyl_lo,
                       grip, grip_hi, grip_lo, accent, accent_hi, accent_lo,
                       glow_edge, glow_core, emblem=None):
    f_steel = f_metal(steel, steel_hi, steel_lo)

    def f_barrel(p):
        f_steel(p)
        p.rect(0, 3, p.w, 4, accent)
        p.rect(0, p.h - 4, p.w, p.h - 3, accent)
        if emblem == "frost":
            for x in range(4, p.w - 3, 7):
                p.px(x, p.h // 2, '#ffffff')
                p.px(x - 1, p.h // 2, accent_hi); p.px(x + 1, p.h // 2, accent_hi)
        elif emblem == "flame":
            for x in range(4, p.w - 3, 7):
                p.rect(x, p.h // 2 - 1, x + 2, p.h // 2 + 1, accent_hi)
                p.px(x + 1, p.h // 2 - 2, glow_core)

    def f_cyl(p):
        f_steel(p)
        p.fill(cyl)
        p.noise(5, 0.5)
        p.rect(0, 0, p.w, 1, cyl_hi)
        p.rect(0, p.h - 1, p.w, p.h, cyl_lo)
        # chamber flutes
        for x in range(2, p.w - 1, 3):
            p.rect(x, 2, x + 1, p.h - 2, cyl_lo)
            p.px(x, p.h // 2, cyl_hi)

    f_grip = f_leather(grip, grip_hi, grip_lo, grain=8)

    def f_frame(p):
        p.fill(shade(steel, 0.85))
        p.noise(5, 0.5)
        p.bevel(steel_hi, steel_lo, 1)

    return {
        "barrel": f_barrel, "cylinder": f_cyl, "frame": f_frame,
        "grip": f_grip, "dark": f_solid('#191b22', 4),
    }


# --------------------------------------------------------------------------- #
#  34. Shattered Frost — Left Revolver (Cloud Piercer, Samsara, Sharpshooter)
# --------------------------------------------------------------------------- #

def build_shattered_frost():
    P = _revolver_painters(
        steel='#c4d6ea', steel_hi='#f2f8ff', steel_lo='#7a92b0',
        cyl='#9fc0dc', cyl_hi='#dff0ff', cyl_lo='#54708c',
        grip='#28324a', grip_hi='#44587a', grip_lo='#101828',
        accent='#6fd0ff', accent_hi='#e6f8ff', accent_lo='#2a6a94',
        glow_edge='#2a6a94', glow_core='#e6f8ff', emblem="frost")
    it = ItemDef("shattered_frost")
    _revolver_geo(Boxer(it, flip=True), P)
    # ice shard
    it.box((2.4, 11.0, 7.8), (3.2, 11.8, 8.4), mat=f_glow('#2a6a94', '#e6f8ff'))
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  35. Wildfire — Right Revolver (Cloud Piercer, Samsara, Sharpshooter)
# --------------------------------------------------------------------------- #

def build_wildfire():
    P = _revolver_painters(
        steel='#4a3c3a', steel_hi='#7a6458', steel_lo='#221a18',
        cyl='#8a4a24', cyl_hi='#c47a3c', cyl_lo='#3f1f0e',
        grip='#4a2e1e', grip_hi='#6f4a30', grip_lo='#1c100a',
        accent='#e8622c', accent_hi='#ffc46a', accent_lo='#8a2a10',
        glow_edge='#8a2a10', glow_core='#ffd27a', emblem="flame")
    it = ItemDef("wildfire")
    _revolver_geo(Boxer(it, flip=False), P)
    # ember
    it.box((13.4, 11.0, 7.8), (14.2, 11.8, 8.4), mat=f_glow('#8a2a10', '#ffd27a'))
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  36. Evil Annihilation — Battle Lance (One Autumn Leaf, Samsara, Battle Mage)
# --------------------------------------------------------------------------- #

def build_evil_annihilation():
    WOOD = '#2a1c1a'; WOOD_HI = '#4a332c'; WOOD_LO = '#120c0a'
    CRIM = '#b3232c'; CRIM_HI = '#e8563c'; CRIM_LO = '#5c0f14'
    ORG = '#e8862c'; ORG_HI = '#ffc46a'; ORG_LO = '#8a4210'
    GOLD = '#d9a83c'; GOLD_HI = '#f5d47c'; GOLD_LO = '#8a6420'

    f_shaft = f_metal(WOOD, WOOD_HI, WOOD_LO)
    f_gold = f_plate(GOLD, GOLD_HI, GOLD_LO, grain=5)

    def f_wrap(p):
        p.fill('#5c1f24')
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, CRIM_HI)
                elif (y - x) % 4 == 0:
                    p.px(x, y, CRIM_LO)

    def f_head(p):
        p.vgrad(ORG_HI, CRIM)
        p.noise(5, 0.4)
        p.border(GOLD, 1)
        p.rect(p.w // 2, 0, p.w // 2 + 1, p.h, '#6e141c')
        p.rect(p.w // 2 - 1, 0, p.w // 2, p.h, GOLD_HI)
        # autumn leaf veins
        for y in range(4, p.h - 3, 8):
            p.px(2, y, ORG_HI); p.px(p.w - 3, y + 2, ORG_HI)

    def f_prong(p):
        p.fill(ORG)
        p.noise(6, 0.5)
        p.rect(0, 0, p.w, 1, ORG_HI)
        p.rect(0, p.h - 1, p.w, p.h, ORG_LO)

    def f_leaf(p):
        p.fill(ORG)
        p.noise(8, 0.5)
        p.rect(0, p.h // 2, p.w, p.h // 2 + 1, ORG_LO)
        p.rect(0, 0, p.w, 1, ORG_HI)

    it = ItemDef("evil_annihilation")
    it.box((7.55, 0.8, 7.55), (8.45, 21.0, 8.45), mat=f_shaft)
    it.box((7.3, 0.2, 7.3), (8.7, 0.8, 8.7), mat=f_gold)
    it.box((7.4, 1.6, 7.4), (8.6, 4.4, 8.6), mat=f_wrap)
    for y in (7.8, 12.6, 17.4):
        it.box((7.4, y, 7.4), (8.6, y + 0.6, 8.6), mat=f_gold)
    it.box((6.5, 21.0, 6.9), (9.5, 21.8, 9.1), mat=f_gold)
    # leaf-shaped blade head
    it.box((6.6, 21.8, 7.55), (9.4, 24.6, 8.45),
           faces={"south": f_head, "north": f_head, "east": f_head, "west": f_head,
                  "up": f_head, "down": f_gold})
    it.box((7.0, 24.6, 7.6), (9.0, 26.0, 8.4), mat=f_head)
    it.box((7.4, 26.0, 7.7), (8.6, 26.8, 8.3), mat=f_head)
    it.box((7.7, 26.8, 7.8), (8.3, 27.4, 8.2), mat=f_head)
    # trident barbs
    it.box((5.2, 22.6, 7.7), (6.6, 23.8, 8.3), mat=f_prong,
           rotation={"origin": [6.6, 23.2, 8.0], "axis": "z", "angle": -22.5})
    it.box((9.4, 22.6, 7.7), (10.8, 23.8, 8.3), mat=f_prong,
           rotation={"origin": [9.4, 23.2, 8.0], "axis": "z", "angle": 22.5})
    # drifting autumn leaves
    it.box((12.0, 17.2, 7.9), (12.8, 18.0, 8.5), mat=f_leaf,
           rotation={"origin": [12.4, 17.6, 8.2], "axis": "z", "angle": 22.5})
    it.box((3.2, 12.6, 7.9), (4.0, 13.4, 8.5), mat=f_leaf,
           rotation={"origin": [3.6, 13.0, 8.2], "axis": "z", "angle": -22.5})

    it.center_on(8.0, 8.0, None)
    return it.display_scale(0.82)


# --------------------------------------------------------------------------- #
#  37. Curse of Destruction — Cane (Swoksaar, Blue Rain, Warlock)
# --------------------------------------------------------------------------- #

def build_curse_of_destruction():
    IND = '#26224e'; IND_HI = '#4a4488'; IND_LO = '#100e22'
    SIL = '#c8d1e2'; SIL_HI = '#f2f5fa'; SIL_LO = '#8b91a3'
    VIO = '#c9a6ff'; VIO_DEEP = '#3a2a7a'

    f_shaft = f_metal(IND, IND_HI, IND_LO)
    f_sil = f_plate(SIL, SIL_HI, SIL_LO, grain=5)
    f_orb = f_glow(VIO_DEEP, VIO)

    def f_wrap(p):
        p.fill('#33245c')
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, '#5a459c')
                elif (y - x) % 4 == 0:
                    p.px(x, y, '#1c1436')

    it = ItemDef("curse_of_destruction")
    # shaft
    it.box((7.55, 0.6, 7.55), (8.45, 11.2, 8.45), mat=f_shaft)
    it.box((7.5, 0.0, 7.5), (8.5, 0.6, 8.5), mat=f_sil)          # ferrule
    it.box((7.4, 2.2, 7.4), (8.6, 4.2, 8.6), mat=f_wrap)         # grip wrap
    for y in (6.6, 9.6):
        it.box((7.4, y, 7.4), (8.6, y + 0.5, 8.6), mat=f_sil)
    # collar + orb
    it.box((7.3, 10.6, 7.3), (8.7, 11.2, 8.7), mat=f_sil)
    it.box((7.1, 11.2, 7.1), (8.9, 13.0, 8.9), mat=f_orb)
    # crook curling over the orb
    it.box((7.5, 13.0, 7.5), (10.0, 14.2, 8.5), mat=f_shaft)
    it.box((9.2, 11.6, 7.55), (10.0, 13.2, 8.45), mat=f_shaft)
    it.box((8.4, 10.8, 7.6), (9.4, 11.6, 8.4), mat=f_shaft)
    it.box((8.0, 9.9, 7.7), (8.9, 10.8, 8.3),
           mat=f_gem('#7f6fe0', '#d6ccff', '#2f2470', frame=SIL_HI))
    # wisps
    it.box((5.6, 12.6, 7.8), (6.4, 13.4, 8.4), mat=f_orb)
    it.box((10.4, 15.0, 7.8), (11.2, 15.8, 8.4), mat=f_orb)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  38. Ravaging Wind — Magic Staff (Windy Rain, Misty Rain, Elementalist)
# --------------------------------------------------------------------------- #

def build_ravaging_wind():
    BONE = '#d8d0b8'; BONE_HI = '#f4eede'; BONE_LO = '#9a927a'
    TEAL = '#2f7c78'; TEAL_HI = '#5fc8c0'; TEAL_LO = '#164240'
    PALE = '#d8fff8'

    f_shaft = f_metal(BONE, BONE_HI, BONE_LO)
    f_teal = f_plate(TEAL, TEAL_HI, TEAL_LO, grain=5)
    f_orb = f_glow(TEAL, PALE)

    def f_swirl(p):
        p.fill(TEAL_HI)
        p.noise(6, 0.5)
        p.rect(0, 0, p.w, 2, PALE)
        p.rect(0, p.h - 2, p.w, p.h, TEAL_LO)
        # wind curl
        spiral(p, p.w // 2, p.h // 2, min(p.w, p.h) // 2 - 2, 1.4, TEAL_LO, flip=1)

    it = ItemDef("ravaging_wind")
    it.box((7.55, 0.6, 7.55), (8.45, 16.8, 8.45), mat=f_shaft)
    it.box((7.35, 0.2, 7.35), (8.65, 0.8, 8.65), mat=f_teal)
    for y in (4.0, 9.0, 13.6):
        it.box((7.45, y, 7.45), (8.55, y + 0.5, 8.55), mat=f_teal)
    it.box((7.0, 16.8, 7.0), (9.0, 17.6, 9.0), mat=f_teal)
    it.box((7.2, 17.6, 7.2), (8.8, 19.2, 8.8), mat=f_orb)
    # wind blades swirling around the orb
    it.box((5.9, 18.2, 7.5), (7.1, 19.4, 8.5), mat=f_swirl)
    it.box((8.9, 18.2, 7.5), (10.1, 19.4, 8.5), mat=f_swirl)
    it.box((7.4, 19.4, 7.55), (8.6, 20.6, 8.45), mat=f_swirl)
    # wind wisps
    it.box((4.8, 14.6, 7.8), (5.6, 15.4, 8.4), mat=f_glow(TEAL, PALE))
    it.box((10.8, 10.4, 7.8), (11.6, 11.2, 8.4), mat=f_glow(TEAL, PALE))
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  Broom helpers
# --------------------------------------------------------------------------- #

def _broom_geo(it, p_handle, p_band, p_knob, p_ferrule, p_bristle):
    it.box((7.62, 6.2, 7.62), (8.38, 19.6, 8.38), mat=p_handle)
    it.box((7.5, 10.6, 7.5), (8.5, 11.2, 8.5), mat=p_band)
    it.box((7.5, 16.0, 7.5), (8.5, 16.6, 8.5), mat=p_band)
    it.box((7.2, 19.6, 7.2), (8.8, 20.6, 8.8), mat=p_knob)
    it.box((7.1, 5.0, 7.1), (8.9, 6.2, 8.9), mat=p_ferrule)
    it.box((6.3, 2.8, 6.3), (9.7, 5.0, 9.7), mat=p_bristle)
    it.box((5.7, 1.4, 5.7), (10.3, 2.8, 10.3), mat=p_bristle)
    it.box((5.1, 0.4, 5.1), (10.9, 1.4, 10.9), mat=p_bristle)


# --------------------------------------------------------------------------- #
#  39. Morning Dew — Broom (Kind Tree, Tiny Herb, Witch)
# --------------------------------------------------------------------------- #

def build_morning_dew():
    WOOD = '#6b5a3c'; WOOD_HI = '#9a8458'; WOOD_LO = '#3f3320'
    GRN = '#4e8a44'; GRN_HI = '#a8d070'; GRN_LO = '#2a5226'
    STR1 = '#6a7a44'; STR2 = '#8aa250'; TIP = '#b8d878'
    DEW = '#6fd8e8'; DEW_HI = '#e6fbff'

    f_wood = f_metal(WOOD, WOOD_HI, WOOD_LO)
    f_grn = f_plate(GRN, GRN_HI, GRN_LO, grain=5)
    f_dew = f_glow('#2a8ca0', DEW_HI)

    def f_knob(p):
        p.fill(GRN)
        p.noise(6, 0.5)
        p.bevel(GRN_HI, GRN_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 2.6, DEW)
        circ_fill(p, cx - 1, cy - 1, 1.1, DEW_HI)

    def f_bristle(p):
        p.fill(STR1)
        for x in range(p.w):
            col = STR2 if x % 3 == 0 else STR1
            p.rect(x, 0, x + 1, p.h, col)
        p.noise(8, 0.5)
        # lighter tips at the bottom
        p.rect(0, p.h - 3, p.w, p.h, TIP)
        p.rect(0, 0, p.w, 2, GRN_LO)

    it = ItemDef("morning_dew")
    _broom_geo(it, f_wood, f_grn, f_knob, f_grn, f_bristle)
    # dew drops
    it.box((4.6, 3.0, 7.8), (5.3, 3.8, 8.4), mat=f_dew)
    it.box((10.6, 4.4, 7.8), (11.3, 5.2, 8.4), mat=f_dew)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  40. Stardust Extermination — Broom (Vaccaria, Tiny Herb, Witch)
# --------------------------------------------------------------------------- #

def build_stardust_extermination():
    VIO = '#3a3260'; VIO_HI = '#5e548c'; VIO_LO = '#1c1834'
    GOLD = '#c9a13f'; GOLD_HI = '#ecd27c'; GOLD_LO = '#7a5c1c'
    STR1 = '#3b3f6e'; STR2 = '#565a9c'; TIP = '#a8a8e8'
    STAR = '#ffe066'; STAR_HI = '#fff8c0'

    f_wood = f_metal(VIO, VIO_HI, VIO_LO)
    f_gold = f_plate(GOLD, GOLD_HI, GOLD_LO, grain=5)
    f_star = f_glow('#b08a1c', STAR_HI)

    def f_knob(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        p.px(cx, cy, STAR_HI)
        for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            p.px(cx + dx, cy + dy, STAR)
        for dx, dy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
            p.px(cx + dx, cy + dy, STAR)

    def f_bristle(p):
        p.fill(STR1)
        for x in range(p.w):
            col = STR2 if x % 3 == 0 else STR1
            p.rect(x, 0, x + 1, p.h, col)
        p.noise(8, 0.5)
        p.rect(0, p.h - 3, p.w, p.h, TIP)
        p.rect(0, 0, p.w, 2, VIO_LO)
        # stardust specks
        for k in range(6):
            x = 2 + (k * 7) % max(1, p.w - 4)
            y = 3 + (k * 5) % max(1, p.h - 8)
            p.px(x, y, STAR)
            if k % 2:
                p.px(x + 1, y, STAR_HI)

    it = ItemDef("stardust_extermination")
    _broom_geo(it, f_wood, f_gold, f_knob, f_gold, f_bristle)
    # stardust sparkles
    it.box((4.8, 7.2, 7.8), (5.4, 7.8, 8.4), mat=f_star)
    it.box((10.8, 2.0, 7.8), (11.4, 2.6, 8.4), mat=f_star)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  41. Sixteen Nights — Ninjato (Dark Forest, Misty Rain, Ninja)
# --------------------------------------------------------------------------- #

def build_sixteen_nights():
    NV = '#2e2c3e'; NV_HI = '#4a4660'; NV_LO = '#15131f'
    VIO = '#8f84d8'; VIO_HI = '#c8bfff'; VIO_LO = '#4a3f86'
    GRIP = '#2a2440'; GRIP_HI = '#4a3f78'; GRIP_LO = '#100d1c'
    SIL = '#cfd5e2'; GOLD = '#c9a13f'

    def f_blade(p):
        p.fill(NV)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, NV_HI)
        p.rect(p.w - 2, 0, p.w, p.h, VIO)
        p.rect(p.w - 3, 0, p.w - 2, p.h, VIO_LO)
        # sixteen night stars: 8 on each side
        for k in range(8):
            y = 5 + k * 7
            p.px(2, y, '#ffffff'); p.px(2, y + 1, VIO_LO)
        for k in range(8):
            y = 3 + k * 7
            p.px(p.w - 5, y, VIO_HI); p.px(p.w - 5, y + 1, VIO_LO)

    def f_edge(p):
        p.fill('#7a70b8')
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, VIO_HI)

    def f_handle(p):
        p.fill(GRIP)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, GRIP_HI)
                elif (y - x) % 4 == 0:
                    p.px(x, y, VIO_LO)

    def f_guard(p):
        p.fill('#3a3552')
        p.noise(5, 0.5)
        p.bevel(SIL, '#17151f', 1)

    def f_guard_top(p):
        p.fill('#3a3552')
        p.noise(5, 0.5)
        p.border(SIL, 1)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 2.2, VIO)
        p.px(cx, cy, '#ffffff')

    def f_pommel(p):
        p.fill('#3a3552')
        p.noise(5, 0.5)
        p.border(SIL, 1)
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 2, cy - 2, cx + 2, cy + 2, NV_LO)

    def f_tip(p):
        p.fill(NV)
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, VIO_HI)

    it = ItemDef("sixteen_nights")
    it.box((7.2, 0.2, 7.2), (8.8, 1.6, 8.8), mat=f_pommel)
    it.box((7.2, 1.6, 7.3), (8.8, 7.0, 8.7), mat=f_handle)
    it.box((6.0, 7.0, 6.8), (10.0, 8.0, 9.2),
           faces={"south": f_guard, "north": f_guard, "east": f_guard, "west": f_guard,
                  "up": f_guard_top, "down": f_guard_top})
    it.box((5.4, 7.2, 7.2), (6.0, 7.8, 8.8), mat=f_guard)
    it.box((10.0, 7.2, 7.2), (10.6, 7.8, 8.8), mat=f_guard)
    it.box((7.05, 8.0, 7.5), (8.95, 22.4, 8.5),
           faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                  "up": f_tip, "down": f_guard})
    it.box((7.2, 22.4, 7.6), (8.8, 23.4, 8.4), mat=f_tip)
    it.box((7.5, 23.4, 7.7), (8.5, 24.0, 8.3), mat=f_tip)
    # night wisps
    f_w = f_glow(VIO_LO, VIO_HI)
    it.box((4.8, 14.0, 7.8), (5.5, 14.7, 8.4), mat=f_w)
    it.box((11.0, 10.4, 7.9), (11.7, 11.1, 8.5), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  42. Flame Fists — Glove (Desert Dust, Tyranny, Striker)
# --------------------------------------------------------------------------- #

def build_flame_fists():
    LEATH = '#4a2a26'; LEATH_HI = '#6e4038'; LEATH_LO = '#26140f'
    IRON = '#3a3238'; IRON_HI = '#5e545c'; IRON_LO = '#1b161a'
    ORG = '#ff8a3c'; ORG_HI = '#ffd27a'; ORG_LO = '#8a3a14'
    RED = '#c5232c'; GOLD = '#c9a13f'

    p_leather = f_leather(LEATH, LEATH_HI, LEATH_LO, grain=9)
    f_iron = f_plate(IRON, IRON_HI, IRON_LO, grain=5)

    def f_kplate(p):
        f_iron(p)
        cx, cy = p.w // 2, p.h // 2
        # flame emblem
        p.rect(cx - 3, cy + 2, cx + 4, cy + 5, ORG)
        p.rect(cx - 2, cy - 1, cx + 3, cy + 2, ORG)
        p.rect(cx - 1, cy - 3, cx + 2, cy - 1, ORG_HI)
        p.px(cx, cy - 4, ORG_HI)
        p.rect(cx - 1, cy + 3, cx + 2, cy + 5, '#ffe6a8')

    def f_finger(p):
        p.fill(LEATH)
        p.noise(8, 0.55)
        p.rect(0, 0, 1, p.h, LEATH_LO)
        p.rect(p.w - 1, 0, p.w, p.h, LEATH_LO)
        p.rect(1, 0, p.w - 1, 1, LEATH_HI)

    def f_spike(p):
        p.fill(IRON)
        p.noise(5, 0.5)
        p.bevel(IRON_HI, IRON_LO, 1)
        p.rect(0, 0, p.w, 2, ORG)
        p.rect(0, 0, p.w, 1, ORG_HI)

    it = ItemDef("flame_fists")
    it.box((4.6, 0.6, 5.9), (11.4, 4.2, 10.1), mat=p_leather)     # cuff
    it.box((4.4, 0.6, 5.7), (11.6, 1.4, 10.3), mat=f_iron)        # bottom band
    it.box((4.4, 3.4, 5.7), (11.6, 4.2, 10.3), mat=f_iron)        # top band
    it.box((5.1, 4.2, 6.3), (10.9, 8.4, 9.7), mat=p_leather)      # hand
    it.box((5.0, 4.8, 9.7), (11.0, 8.4, 10.4), mat=f_kplate)       # knuckle plate + flame
    for k in range(4):
        x = 5.1 + 1.45 * k
        it.box((x, 8.4, 6.4), (x + 1.35, 11.0, 8.6), mat=f_finger)
        it.box((x + 0.15, 11.0, 6.8), (x + 1.2, 12.2, 8.2), mat=f_spike)
    it.box((5.0, 8.4, 8.6), (11.0, 9.0, 9.4), mat=f_iron)         # knuckle bar
    it.box((10.9, 4.4, 6.8), (12.3, 7.2, 9.4), mat=p_leather)     # thumb
    it.box((11.1, 7.2, 7.4), (12.5, 8.6, 9.0), mat=f_finger)
    # embers
    f_em = f_glow(ORG_LO, ORG_HI)
    it.box((4.6, 10.6, 7.8), (5.4, 11.4, 8.4), mat=f_em)
    it.box((11.2, 9.6, 7.8), (12.0, 10.4, 8.4), mat=f_em)
    # red stud on cuff
    it.box((7.5, 2.0, 10.1), (8.5, 3.0, 10.6), mat=f_gem(RED, '#ff8090', '#5c0f16', frame=GOLD))
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  43. Night Beyond Borders — Claw (Dark Thunder, Tyranny, Brawler)
# --------------------------------------------------------------------------- #

def build_night_beyond_borders():
    NV = '#1c2030'; NV_HI = '#343a55'
    EDGE = '#9fb0e8'; EDGE_HI = '#d0daff'
    VIO = '#7f6fe0'; VIO_HI = '#c4b8ff'; VIO_LO = '#2f2470'
    LEATH = '#2a2e44'; LEATH_HI = '#434a68'; LEATH_LO = '#141726'
    GOLD = '#c9a13f'
    f_spine = f_solid('#101320', 4)

    def f_blade(p):
        p.fill(NV)
        p.noise(4, 0.4)
        p.rect(p.w - 3, 0, p.w - 2, p.h, '#454c6e')
        p.rect(p.w - 2, 0, p.w - 1, p.h, EDGE)
        p.rect(p.w - 1, 0, p.w, p.h, EDGE_HI)
        p.rect(0, 0, 1, p.h, NV_HI)
        p.rect(1, 0, 2, p.h, '#2f2a5c')
        for y in range(3, p.h - 1, 5):
            p.px(1, y, VIO)
        # night stars
        p.px(p.w // 2 + 1, 4, '#ffffff')
        p.px(p.w // 2 + 2, p.h // 2, VIO_HI)

    def f_edge(p):
        p.fill('#8f97b8')
        p.noise(4, 0.4)
        p.rect(p.w - 1, 0, p.w, p.h, EDGE_HI)

    def f_tip(p):
        p.fill(NV)
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, EDGE_HI)
        p.rect(p.w - 3, 0, p.w - 2, p.h, EDGE)

    f_wrap = f_leather(LEATH, LEATH_HI, LEATH_LO, grain=9)

    def f_kplate(p):
        p.fill('#262a3c')
        p.noise(5, 0.5)
        p.bevel('#40486a', '#10131f', 1)
        if p.w >= 8:
            for x in range(4, p.w - 3, 8):
                p.px(x, 2, GOLD)
        cx = p.w // 2
        p.px(cx, p.h // 2, EDGE_HI)

    def f_strap(p):
        p.fill(LEATH)
        p.noise(8, 0.6)
        p.rect(0, 0, p.w, 1, LEATH_HI)
        p.rect(0, p.h - 1, p.w, p.h, LEATH_LO)
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 1, cy - 1, cx + 1, cy + 1, GOLD)

    it = ItemDef("night_beyond_borders")
    it.box((3.6, 5.6, 6.6), (12.4, 7.8, 9.4), mat=f_wrap)
    it.box((3.8, 7.8, 6.9), (12.2, 9.2, 9.1), mat=f_kplate)
    it.box((4.8, 5.4, 6.4), (5.9, 7.9, 9.6), mat=f_strap)
    it.box((10.1, 5.4, 6.4), (11.2, 7.9, 9.6), mat=f_strap)
    it.box((7.5, 7.9, 9.1), (8.5, 9.1, 9.6), mat=f_gem(VIO, VIO_HI, VIO_LO, frame=GOLD))
    for x0 in (4.4, 7.4, 10.4):
        it.box((x0, 9.2, 7.55), (x0 + 2.0, 13.6, 8.45),
               faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_spine,
                      "up": f_tip, "down": f_kplate})
        it.box((x0 + 0.8, 13.6, 7.6), (x0 + 2.8, 17.4, 8.4),
               faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_spine,
                      "up": f_tip, "down": f_spine})
        it.box((x0 + 1.6, 17.4, 7.65), (x0 + 3.4, 20.4, 8.35),
               faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_spine,
                      "up": f_tip, "down": f_spine})
        it.box((x0 + 2.2, 20.4, 7.7), (x0 + 3.0, 22.2, 8.3), mat=f_tip)
        it.box((x0 + 2.5, 22.2, 7.75), (x0 + 2.9, 23.0, 8.25), mat=f_tip)
    # night wisps
    f_w = f_glow(VIO_LO, VIO_HI)
    it.box((1.8, 12.4, 7.8), (2.6, 13.2, 8.4), mat=f_w)
    it.box((14.6, 16.0, 7.8), (15.4, 16.8, 8.4), mat=f_w)
    return it.center_on(8.0, 8.0, None)
