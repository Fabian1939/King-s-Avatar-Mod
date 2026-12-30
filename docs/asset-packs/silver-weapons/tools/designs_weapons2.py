"""designs_weapons2.py — remaining silver weapons, part A (15 items).

Light Sabers x5, Tachi x3, Crosses x3, Sceptre, Hand Cannon, Umbrella,
Dual Swords, Plate Shield.
"""
from __future__ import annotations

import math

from mcgen import ItemDef, P, C, mix, shade
from paintlib import (f_solid, f_plate, f_cloth, f_leather, f_metal, f_grad,
                      f_glow, f_gem, compose)

from designs_weapons import circ_fill, arc, spiral, F, f_petal


# --------------------------------------------------------------------------- #
#  Light sabers (shared builder)
# --------------------------------------------------------------------------- #

def _lightsaber(name, *, hilt, hilt_hi, hilt_lo, grip, grip_hi, grip_lo,
                accent, accent_hi, accent_lo, core, mid, edge,
                beam_len=13.0, guard="star", wisp=None):
    p_hilt = f_metal(hilt, hilt_hi, hilt_lo)
    p_acc = f_plate(accent, accent_hi, accent_lo, grain=5)

    def p_grip(p):
        p.fill(grip)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, grip_hi)
                elif (y - x) % 4 == 0:
                    p.px(x, y, grip_lo)

    def p_beam(p):
        p.fill(edge)
        p.rect(1, 0, p.w - 1, p.h, mid)
        if p.w >= 5:
            p.rect(2, 0, p.w - 2, p.h, core)
        else:
            p.rect(1, 0, p.w - 1, p.h, core)
        p.rect(0, 0, p.w, 2, core)

    it = ItemDef(name)
    it.box((7.2, 0.2, 7.2), (8.8, 1.2, 8.8), mat=p_acc)          # pommel
    it.box((7.15, 1.2, 7.15), (8.85, 3.4, 8.85), mat=p_grip)     # grip
    it.box((6.4, 3.4, 6.5), (9.6, 4.4, 9.5), mat=p_hilt)         # guard block
    it.box((6.9, 4.4, 6.9), (9.1, 5.0, 9.1), mat=p_acc)          # emitter collar
    bw = 1.4
    it.box((8 - bw / 2, 5.0, 8 - bw / 2), (8 + bw / 2, 5.0 + beam_len, 8 + bw / 2), mat=p_beam)

    if guard == "star":
        it.box((5.2, 3.5, 7.0), (6.4, 4.3, 9.0), mat=p_acc)
        it.box((9.6, 3.5, 7.0), (10.8, 4.3, 9.0), mat=p_acc)
        it.box((5.9, 4.3, 7.6), (6.5, 4.9, 8.4), mat=p_acc)
        it.box((9.5, 4.3, 7.6), (10.1, 4.9, 8.4), mat=p_acc)
    elif guard == "icicle":
        it.box((5.4, 2.2, 7.2), (6.4, 3.5, 8.8), mat=p_acc)
        it.box((9.6, 2.2, 7.2), (10.6, 3.5, 8.8), mat=p_acc)
        it.box((5.7, 1.4, 7.4), (6.1, 2.2, 8.6), mat=p_acc)
        it.box((9.9, 1.4, 7.4), (10.3, 2.2, 8.6), mat=p_acc)
    elif guard == "bolt":
        it.box((5.4, 4.2, 7.2), (6.4, 5.0, 8.8), mat=p_acc)
        it.box((4.6, 5.0, 7.2), (5.4, 5.8, 8.8), mat=p_acc)
        it.box((9.6, 4.2, 7.2), (10.6, 5.0, 8.8), mat=p_acc)
        it.box((10.6, 5.0, 7.2), (11.4, 5.8, 8.8), mat=p_acc)
    elif guard == "crescent":
        it.box((5.2, 4.2, 7.2), (6.4, 5.0, 8.8), mat=p_acc)
        it.box((4.8, 5.0, 7.2), (5.4, 6.2, 8.8), mat=p_acc)
        it.box((9.6, 4.2, 7.2), (10.8, 5.0, 8.8), mat=p_acc)
        it.box((10.6, 5.0, 7.2), (11.2, 6.2, 8.8), mat=p_acc)
    elif guard == "soul":
        it.box((5.4, 3.6, 7.2), (6.4, 4.4, 8.8), mat=p_acc)
        it.box((9.6, 3.6, 7.2), (10.6, 4.4, 8.8), mat=p_acc)
        if wisp:
            f_w = f_glow(wisp[0], wisp[1])
            it.box((4.6, 5.4, 7.8), (5.4, 6.2, 8.4), mat=f_w)
            it.box((10.6, 5.4, 7.8), (11.4, 6.2, 8.4), mat=f_w)
    return it


# --------------------------------------------------------------------------- #
#  12. White Lightsaber — Light Saber (Stellar Sword, 301 Degrees, Blade Master)
# --------------------------------------------------------------------------- #

def build_white_lightsaber():
    it = _lightsaber(
        "white_lightsaber",
        hilt='#c8cfda', hilt_hi='#f4f7fb', hilt_lo='#8890a2',
        grip='#46506a', grip_hi='#6a7896', grip_lo='#242c40',
        accent='#d9b45c', accent_hi='#f2d488', accent_lo='#8a6a28',
        core='#ffffff', mid='#dcecff', edge='#8fc0ff',
        beam_len=13.6, guard="star")
    # two little star sparkles
    f_st = f_glow('#8fc0ff', '#ffffff')
    it.box((4.6, 8.2, 7.8), (5.4, 9.0, 8.4), mat=f_st)
    it.box((10.8, 11.0, 7.8), (11.6, 11.8, 8.4), mat=f_st)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  13. Ice Rain — Light Saber (Troubling Rain, Blue Rain, Blade Master)
# --------------------------------------------------------------------------- #

def build_ice_rain():
    it = _lightsaber(
        "ice_rain",
        hilt='#2c4a78', hilt_hi='#5f86c0', hilt_lo='#172a48',
        grip='#1f3a5f', grip_hi='#3f6a9c', grip_lo='#0f1f36',
        accent='#cfd9ea', accent_hi='#eef4fc', accent_lo='#8a98b0',
        core='#f4fbff', mid='#a8dcff', edge='#4a90e0',
        beam_len=13.2, guard="icicle")
    # drifting frost shards
    f_fr = f_glow('#bfe8ff', '#ffffff')
    it.box((5.6, 8.8, 7.8), (6.4, 9.6, 8.4), mat=f_fr)
    it.box((10.0, 11.4, 7.8), (10.8, 12.2, 8.4), mat=f_fr)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  14. Aqua Lightning — Light Saber (Go Forth, Everlasting, Spellblade)
# --------------------------------------------------------------------------- #

def build_aqua_lightning():
    it = _lightsaber(
        "aqua_lightning",
        hilt='#2f6f6a', hilt_hi='#5fb8ae', hilt_lo='#17403c',
        grip='#204a46', grip_hi='#3a7a72', grip_lo='#0e2725',
        accent='#c8e8e2', accent_hi='#eefaf7', accent_lo='#7aa8a0',
        core='#eefffc', mid='#8ff2e4', edge='#2fb8ac',
        beam_len=12.6, guard="bolt")
    # aqua sparks
    f_sp = f_glow('#2fb8ac', '#eafff8')
    it.box((4.6, 8.0, 7.8), (5.4, 8.8, 8.4), mat=f_sp)
    it.box((11.0, 10.2, 7.8), (11.8, 11.0, 8.4), mat=f_sp)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  15. Lingering Ice — Light Saber (Moon-Luring Frost, Samsara, Blade Master)
# --------------------------------------------------------------------------- #

def build_lingering_ice():
    it = _lightsaber(
        "lingering_ice",
        hilt='#3a3f6e', hilt_hi='#6a70b0', hilt_lo='#1e2140',
        grip='#2a2c50', grip_hi='#4a4d84', grip_lo='#131426',
        accent='#d8dcef', accent_hi='#f4f6fd', accent_lo='#8f94b0',
        core='#f6f2ff', mid='#cdd4ff', edge='#8f9ae8',
        beam_len=13.6, guard="crescent")
    # cold mist
    f_mi = f_glow('#b9c0ff', '#f4f2ff')
    it.box((5.4, 9.6, 7.8), (6.2, 10.4, 8.4), mat=f_mi)
    it.box((10.6, 13.2, 7.8), (11.4, 14.0, 8.4), mat=f_mi)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  16. Chasing Spirits — Light Saber (Flying Sword, Tiny Herb, Blade Master)
# --------------------------------------------------------------------------- #

def build_chasing_spirits():
    it = _lightsaber(
        "chasing_spirits",
        hilt='#3a5c34', hilt_hi='#6a9a58', hilt_lo='#1e3320',
        grip='#28421f', grip_hi='#456c36', grip_lo='#12200e',
        accent='#d9c46a', accent_hi='#f2e29a', accent_lo='#8a7a30',
        core='#f6ffe6', mid='#b8f0a0', edge='#5fae4a',
        beam_len=12.6, guard="soul", wisp=('#5fae4a', '#e2ffc0'))
    # spirit wisp
    f_w = f_glow('#5fae4a', '#e2ffc0')
    it.box((10.4, 11.6, 7.8), (11.2, 12.4, 8.4), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  Tachi helpers
# --------------------------------------------------------------------------- #

def _tachi_hilt(it, handle_p, tsuba_p, pommel_p):
    it.box((7.0, 0.2, 7.4), (8.6, 1.0, 8.6), mat=pommel_p)
    it.box((6.8, 1.0, 7.3), (8.8, 6.6, 8.7), mat=handle_p)
    it.box((5.8, 6.6, 6.9), (9.8, 7.8, 9.1), mat=tsuba_p)


def _tachi_blade(it, blade_p, edge_p, spine_p, tip_p, stamp=None):
    it.box((7.0, 7.8, 7.45), (9.0, 12.4, 8.55),
           faces={"south": stamp or blade_p, "north": blade_p, "east": edge_p, "west": spine_p,
                  "up": tip_p, "down": spine_p})
    it.box((7.6, 12.4, 7.45), (9.8, 16.4, 8.55),
           faces={"south": blade_p, "north": blade_p, "east": edge_p, "west": spine_p,
                  "up": tip_p, "down": spine_p})
    it.box((8.6, 16.4, 7.45), (10.8, 19.6, 8.55),
           faces={"south": blade_p, "north": blade_p, "east": edge_p, "west": spine_p,
                  "up": tip_p, "down": spine_p})
    it.box((10.0, 19.6, 7.5), (12.0, 21.8, 8.5), mat=tip_p)
    it.box((11.4, 21.8, 7.6), (12.9, 23.2, 8.4), mat=tip_p)
    it.box((12.4, 23.2, 7.7), (13.2, 24.0, 8.3), mat=tip_p)


# --------------------------------------------------------------------------- #
#  17. Snow Stripe — Tachi (One Inch Ash, Happy, Ghostblade)
# --------------------------------------------------------------------------- #

def build_snow_stripe():
    SNOW = '#d8e0ec'; SNOW_HI = '#f6fbff'; SNOW_LO = '#7a88a0'
    ICE = '#9fc8f0'; DEEP = '#6a7a92'; f_spine = f_solid(DEEP, 4)

    def blade(p):
        p.fill(SNOW)
        p.noise(4, 0.4)
        p.rect(p.w - 1, 0, p.w, p.h, SNOW_HI)
        p.rect(p.w - 2, 0, p.w - 1, p.h, ICE)
        p.rect(p.w - 3, 0, p.w - 2, p.h, '#c2d8ee')
        p.rect(0, 0, 1, p.h, DEEP)
        # snowflake dots drifting up the blade
        for k in range(6):
            y = 4 + k * 7
            cx = p.w // 2 - 1 + (k % 2) * 2
            p.px(cx, y, SNOW_HI)
            p.px(cx - 1, y, ICE); p.px(cx + 1, y, ICE)
            p.px(cx, y - 1, ICE); p.px(cx, y + 1, ICE)

    def f_edge(p):
        p.fill('#bcd4ee')
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, SNOW_HI)

    def f_tip(p):
        p.fill(SNOW)
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, ICE)

    def f_handle(p):
        p.fill('#e4e8f0')
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 5 == 0:
                    p.px(x, y, '#4a79b8')
                elif (y - x) % 5 == 0:
                    p.px(x, y, '#b8c6dc')

    def f_tsuba(p):
        p.fill('#dfe6f0')
        p.noise(4, 0.4)
        p.bevel(SNOW_HI, '#7a88a0', 1)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 2.2, ICE)
        p.px(cx, cy, '#ffffff')
        p.px(cx - 2, cy, '#ffffff'); p.px(cx + 2, cy, '#ffffff')
        p.px(cx, cy - 2, '#ffffff'); p.px(cx, cy + 2, '#ffffff')

    it = ItemDef("snow_stripe")
    _tachi_hilt(it, f_handle, f_tsuba, f_solid('#cfd6e2', 5))
    _tachi_blade(it, blade, f_edge, f_spine, f_tip)
    # snowflakes drifting by
    f_fl = f_glow('#9fc8f0', '#ffffff')
    it.box((4.8, 14.4, 7.8), (5.6, 15.2, 8.4), mat=f_fl)
    it.box((13.6, 11.0, 7.8), (14.4, 11.8, 8.4), mat=f_fl)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  18. Four Heavenly Wheels — Tachi (Crying Devil, Void, Ghostblade)
# --------------------------------------------------------------------------- #

def build_four_heavenly_wheels():
    BLACK = '#24222e'; BLACK_HI = '#413d52'
    AMBER = '#ffb84a'; AMBER_DEEP = '#b06a1c'; AMBER_DIM = '#7c4a12'
    GOLD = '#e0a83c'; GOLD_HI = '#f7d47c'; GOLD_LO = '#8a6420'
    f_spine = f_solid('#17161f', 4)

    def wheel(p, cx, cy, r=3.2):
        circ_fill(p, cx, cy, r, GOLD)
        circ_fill(p, cx, cy, r - 1.2, BLACK)
        p.px(cx, cy, GOLD_HI)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p.px(cx + dx, cy + dy, GOLD)
            p.px(cx + 2 * dx, cy + 2 * dy, GOLD)

    def blade(stamp=False):
        def f(p):
            p.fill(BLACK)
            p.noise(4, 0.4)
            p.rect(p.w - 1, 0, p.w, p.h, AMBER)
            p.rect(p.w - 2, 0, p.w - 1, p.h, AMBER_DEEP)
            p.rect(p.w - 3, 0, p.w - 2, p.h, AMBER_DIM)
            p.rect(0, 0, 1, p.h, BLACK_HI)
            for y in range(2, p.h - 1, 6):
                p.px(p.w - 2, y, '#ffe0a0')
            if stamp:
                wheel(p, p.w // 2, p.h // 2, 3.4)
        return f

    def f_edge(p):
        p.fill(AMBER_DEEP)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, AMBER)

    def f_tip(p):
        p.fill('#2c2a38')
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, AMBER_DEEP)

    def f_handle(p):
        p.fill('#1c1620')
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 5 == 0:
                    p.px(x, y, GOLD)
                elif (y - x) % 5 == 0:
                    p.px(x, y, '#0e0b12')

    def f_tsuba(p):
        p.fill('#2e2a38')
        p.noise(5, 0.5)
        p.bevel('#55506a', '#17151f', 1)
        cx, cy = p.w // 2, p.h // 2
        for dx in (-7, 7):
            wheel(p, cx + dx, cy, 2.4)

    it = ItemDef("four_heavenly_wheels")
    _tachi_hilt(it, f_handle, f_tsuba, f_solid('#2e2a38', 5))
    # four raised golden wheel bosses: two on the tsuba wings, two on the blade base
    p_w = f_plate(GOLD, GOLD_HI, GOLD_LO, grain=5)
    it.box((5.2, 6.8, 7.2), (6.0, 7.6, 8.8), mat=p_w)
    it.box((9.6, 6.8, 7.2), (10.4, 7.6, 8.8), mat=p_w)
    it.box((7.2, 8.6, 8.5), (8.8, 10.2, 8.9), mat=p_w)
    it.box((7.9, 13.0, 8.5), (9.5, 14.6, 8.9), mat=p_w)
    _tachi_blade(it, blade(False), f_edge, f_spine, f_tip, stamp=blade(True))
    # amber wisps
    f_w = f_glow('#8a4a12', '#ffd27a')
    it.box((4.6, 15.6, 7.8), (5.4, 16.4, 8.4), mat=f_w)
    it.box((14.0, 13.0, 7.8), (14.8, 13.8, 8.4), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  19. Heavenly Crimson Lotus — Tachi (Carved Ghost, Void, Ghostblade)
# --------------------------------------------------------------------------- #

def build_heavenly_crimson_lotus():
    DARK = '#26202c'; DARK_HI = '#443a52'
    RED = '#ff4a5a'; RED_DEEP = '#a01c30'; RED_DIM = '#6e1626'
    PINK = '#e8607a'; PINK_HI = '#ffb0be'; GOLD = '#c9982f'
    f_spine = f_solid('#161219', 4)

    def lotus(p, cx, cy, r=3.4):
        # simple 4-petal lotus glyph
        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            p.rect(cx + dx * 2 - 1, cy + dy * 2 - 1, cx + dx * 2 + 2, cy + dy * 2 + 2, PINK)
        p.rect(cx - 1, cy - 1, cx + 2, cy + 2, PINK_HI)
        p.px(cx, cy, RED)

    def blade(stamp=False):
        def f(p):
            p.fill(DARK)
            p.noise(4, 0.4)
            p.rect(p.w - 1, 0, p.w, p.h, RED)
            p.rect(p.w - 2, 0, p.w - 1, p.h, RED_DEEP)
            p.rect(p.w - 3, 0, p.w - 2, p.h, RED_DIM)
            p.rect(0, 0, 1, p.h, DARK_HI)
            for y in range(3, p.h - 1, 7):
                p.px(p.w - 2, y, '#ff9aa0')
                p.px(2, (y + p.h // 2) % (p.h - 2) + 1, PINK)
            if stamp:
                lotus(p, p.w // 2 - 1, p.h // 2, 3.0)
        return f

    def f_edge(p):
        p.fill(RED_DEEP)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, RED)

    def f_tip(p):
        p.fill('#2e2836')
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, RED_DEEP)

    def f_handle(p):
        p.fill('#1c1620')
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 5 == 0:
                    p.px(x, y, '#a01c30')
                elif (y - x) % 5 == 0:
                    p.px(x, y, '#0e0b12')

    def f_tsuba(p):
        p.fill('#2e2836')
        p.noise(5, 0.5)
        p.bevel('#5a4c66', '#17131c', 1)
        lotus(p, p.w // 2, p.h // 2, 3.0)

    fpet = f_petal(PINK, PINK_HI, '#7c2f48')

    it = ItemDef("heavenly_crimson_lotus")
    _tachi_hilt(it, f_handle, f_tsuba, f_solid('#2e2836', 5))
    # crimson lotus petals flanking the guard
    it.box((4.6, 6.7, 7.1), (5.6, 7.5, 8.9), mat=fpet,
           rotation={"origin": [5.6, 7.1, 8.0], "axis": "z", "angle": 22.5})
    it.box((10.0, 6.7, 7.1), (11.0, 7.5, 8.9), mat=fpet,
           rotation={"origin": [10.0, 7.1, 8.0], "axis": "z", "angle": -22.5})
    it.box((5.2, 7.8, 7.2), (6.0, 8.6, 8.8), mat=fpet,
           rotation={"origin": [6.0, 8.2, 8.0], "axis": "z", "angle": -22.5})
    it.box((10.0, 7.8, 7.2), (10.8, 8.6, 8.8), mat=fpet,
           rotation={"origin": [10.0, 8.2, 8.0], "axis": "z", "angle": 22.5})
    # red gem in the guard
    it.box((7.3, 6.7, 9.1), (8.7, 7.7, 9.6),
           mat=f_gem('#c5232c', '#ff8090', '#5c0f16', frame=GOLD))
    _tachi_blade(it, blade(False), f_edge, f_spine, f_tip, stamp=blade(True))
    f_w = f_glow('#7c1418', '#ff8a9a')
    it.box((4.8, 15.8, 7.8), (5.6, 16.6, 8.4), mat=f_w)
    it.box((13.8, 12.6, 7.8), (14.6, 13.4, 8.4), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  Cross helpers
# --------------------------------------------------------------------------- #

def _cross_body(it, p_body, p_accent, p_gem):
    it.box((7.0, 0.2, 7.3), (9.0, 1.4, 8.7), mat=p_accent)    # foot
    it.box((7.4, 1.4, 7.5), (8.6, 9.0, 8.5), mat=p_body)      # lower shaft
    it.box((4.8, 9.0, 7.5), (11.2, 10.2, 8.5), mat=p_body)    # crossbar
    it.box((7.4, 10.2, 7.5), (8.6, 14.4, 8.5), mat=p_body)    # upper shaft
    it.box((7.1, 14.4, 7.4), (8.9, 15.6, 8.6), mat=p_accent)  # top block
    it.box((7.3, 9.1, 8.5), (8.7, 10.1, 9.4), mat=p_gem)      # gem


# --------------------------------------------------------------------------- #
#  20. Holy Contract — Cross (Little Cold Hands, Happy, Cleric)
# --------------------------------------------------------------------------- #

def build_holy_contract():
    IVORY = '#e8e2d0'; IVORY_HI = '#fffaf0'; IVORY_LO = '#b0a888'
    GOLD = '#d9b45c'; GOLD_HI = '#f5d98a'; GOLD_LO = '#8a6c28'
    SKY = '#7fc8ff'; SKY_HI = '#d6efff'; SKY_LO = '#2f6c9c'

    def f_body(p):
        p.fill(IVORY)
        p.noise(5, 0.4)
        p.bevel(IVORY_HI, IVORY_LO, 1)
        # gold inlay line down the middle
        if p.h > p.w:
            p.rect(p.w // 2 - 1, 2, p.w // 2 + 1, p.h - 2, GOLD)
            p.rect(p.w // 2, 2, p.w // 2 + 1, p.h - 2, GOLD_HI)
        else:
            p.rect(2, p.h // 2 - 1, p.w - 2, p.h // 2 + 1, GOLD)
            p.rect(2, p.h // 2, p.w - 2, p.h // 2 + 1, GOLD_HI)
        p.px(1, 1, GOLD); p.px(p.w - 2, 1, GOLD)
        p.px(1, p.h - 2, GOLD); p.px(p.w - 2, p.h - 2, GOLD)

    p_acc = f_plate(GOLD, GOLD_HI, GOLD_LO, grain=5)
    p_gem = f_gem(SKY, SKY_HI, SKY_LO, frame=GOLD_HI)

    it = ItemDef("holy_contract")
    _cross_body(it, f_body, p_acc, p_gem)
    # small wing nubs at the bar ends
    it.box((4.0, 9.4, 7.6), (4.8, 10.0, 8.4), mat=p_acc)
    it.box((11.2, 9.4, 7.6), (12.0, 10.0, 8.4), mat=p_acc)
    # top ring
    def f_ring(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 1, cy - 1, cx + 1, cy + 1, IVORY)
    it.box((7.4, 15.6, 7.5), (8.6, 16.6, 8.5), mat=f_ring)
    # two soft light motes
    f_m = f_glow('#9fd4ff', '#f0faff')
    it.box((4.4, 12.0, 7.8), (5.2, 12.8, 8.4), mat=f_m)
    it.box((11.0, 6.8, 7.8), (11.8, 7.6, 8.4), mat=f_m)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  21. Angel's Wings — Cross (Laughing Song, Samsara, Cleric)
# --------------------------------------------------------------------------- #

def build_angels_wings():
    WHITE = '#f0ede4'; WHITE_HI = '#ffffff'; WHITE_LO = '#b8b4a4'
    GOLD = '#d9b45c'; GOLD_HI = '#f5d98a'; GOLD_LO = '#8a6c28'
    WARM = '#fff0c8'; WARM_HI = '#fffdf0'; WARM_LO = '#b08c4c'

    def f_body(p):
        p.fill(WHITE)
        p.noise(5, 0.4)
        p.bevel(WHITE_HI, WHITE_LO, 1)
        p.rect(0, 0, p.w, 1, GOLD)
        if p.h > p.w:
            p.rect(2, 3, 3, p.h - 3, GOLD)
            p.rect(p.w - 3, 3, p.w - 2, p.h - 3, GOLD)
        else:
            p.rect(3, 2, p.w - 3, 3, GOLD)
            p.rect(3, p.h - 3, p.w - 3, p.h - 2, GOLD)

    p_acc = f_plate(GOLD, GOLD_HI, GOLD_LO, grain=5)
    p_gem = f_gem(WARM, WARM_HI, WARM_LO, frame=GOLD_HI)

    def f_feather(p):
        p.fill(WHITE)
        p.noise(4, 0.4)
        p.rect(0, 0, p.w, 2, WHITE_HI)
        p.rect(0, p.h - 2, p.w, p.h, WHITE_LO)
        for x in range(2, p.w - 1, 3):
            p.px(x, p.h // 2, WHITE_LO)
            p.px(x + 1, p.h // 2 - 1, WHITE_HI)

    it = ItemDef("angels_wings")
    _cross_body(it, f_body, p_acc, p_gem)
    # feathered wings fanning from the bar ends (3 steps each side)
    for sy, x1 in ((10.0, 2.0), (9.2, 2.6), (8.4, 3.2)):
        it.box((x1, sy, 7.6), (4.8, sy + 0.8, 8.4), mat=f_feather)
        it.box((11.2, sy, 7.6), (16.0 - x1, sy + 0.8, 8.4), mat=f_feather)
    # halo ring above
    it.box((7.3, 15.6, 7.5), (8.7, 16.2, 8.5), mat=p_acc)
    # feather motes
    f_m = f_glow('#e8d8a8', '#fffdf0')
    it.box((4.6, 12.2, 7.8), (5.4, 13.0, 8.4), mat=f_m)
    it.box((10.8, 6.6, 7.8), (11.6, 7.4, 8.4), mat=f_m)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  22. Backlight Cross — Cross (Immovable Rock, Tyranny, Cleric)
# --------------------------------------------------------------------------- #

def build_backlight_cross():
    IRON = '#33343e'; IRON_HI = '#5a5c6e'; IRON_LO = '#1a1b22'
    GOLD = '#c9982f'; GOLD_HI = '#f2d478'; GOLD_LO = '#7c5c1c'
    SUN = '#ffc44a'; SUN_HI = '#fff0b8'; SUN_LO = '#9c5c14'

    def f_body(p):
        p.fill(IRON)
        p.noise(5, 0.5)
        p.bevel(IRON_HI, IRON_LO, 1)
        p.border(GOLD, 1)
        if p.h > p.w:
            for y in range(4, p.h - 3, 6):
                p.px(p.w // 2, y, GOLD_HI)
        else:
            for x in range(4, p.w - 3, 6):
                p.px(x, p.h // 2, GOLD_HI)

    p_acc = f_plate(GOLD, GOLD_HI, GOLD_LO, grain=5)
    p_gem = f_gem(SUN, SUN_HI, SUN_LO, frame=GOLD_HI)

    it = ItemDef("backlight_cross")
    _cross_body(it, f_body, p_acc, p_gem)
    # heavy square corner blocks on the bar ends
    it.box((4.2, 8.6, 7.3), (4.8, 10.6, 8.7), mat=p_acc)
    it.box((11.2, 8.6, 7.3), (11.8, 10.6, 8.7), mat=p_acc)
    # radiant halo cubes (backlight)
    f_halo = f_glow('#c98a1c', '#ffe9a8')
    it.box((4.2, 11.8, 7.7), (5.0, 12.6, 8.3), mat=f_halo)
    it.box((11.0, 11.8, 7.7), (11.8, 12.6, 8.3), mat=f_halo)
    it.box((4.2, 6.8, 7.7), (5.0, 7.6, 8.3), mat=f_halo)
    it.box((11.0, 6.8, 7.7), (11.8, 7.6, 8.3), mat=f_halo)
    it.box((7.5, 15.8, 7.7), (8.5, 16.6, 8.3), mat=f_halo)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  23. Death's Hand — Sceptre (Windward Formation, Happy, Warlock)
# --------------------------------------------------------------------------- #

def build_deaths_hand():
    IND = '#2a2350'; IND_HI = '#4a3f86'; IND_LO = '#141030'
    VIO = '#6a4fb8'; VIO_HI = '#8f74dc'; VIO_LO = '#33245c'
    SIL = '#c8d1e2'; SIL_HI = '#f2f5fa'; SIL_LO = '#8b91a3'
    CY = '#7fe6d8'; CY_HI = '#e6fffb'; CY_LO = '#1f6a66'

    f_shaft = f_metal(IND, IND_HI, IND_LO)
    f_sil = f_plate(SIL, SIL_HI, SIL_LO, grain=5)

    def f_wrap(p):
        p.fill(VIO)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, VIO_HI)
                elif (y - x) % 4 == 0:
                    p.px(x, y, VIO_LO)

    def f_palm(p):
        p.fill('#3a3068')
        p.noise(6, 0.5)
        p.bevel('#6a5cb8', '#1c1638', 1)
        # knuckle ridges
        for x in range(3, p.w - 1, 5):
            p.rect(x, 1, x + 1, p.h - 2, SIL)

    f_claw = f_plate('#3a3068', '#6a5cb8', '#1c1638', grain=5)
    f_orb = f_glow(CY_LO, CY_HI)
    f_wisp = f_glow(CY_LO, CY_HI)

    it = ItemDef("deaths_hand")
    # shaft
    it.box((7.55, 1.0, 7.55), (8.45, 21.4, 8.45), mat=f_shaft)
    for y in (5.6, 10.4, 15.2, 19.8):
        it.box((7.4, y, 7.4), (8.6, y + 0.6, 8.6), mat=f_sil)
    it.box((7.4, 2.0, 7.4), (8.6, 4.4, 8.6), mat=f_wrap)     # grip wrap
    it.box((7.35, 0.4, 7.35), (8.65, 1.0, 8.65), mat=f_sil)  # ferrule
    # death's hand: palm + three claw fingers curling over the orb
    it.box((6.8, 21.4, 7.0), (9.2, 22.8, 9.0), mat=f_palm)
    it.box((6.3, 22.8, 7.2), (7.4, 24.8, 8.8), mat=f_claw)
    it.box((8.6, 22.8, 7.2), (9.7, 24.8, 8.8), mat=f_claw)
    it.box((7.4, 22.8, 6.5), (8.6, 24.6, 7.3), mat=f_claw)
    it.box((7.0, 24.8, 7.3), (7.7, 25.9, 8.7), mat=f_claw)
    it.box((8.3, 24.8, 7.3), (9.0, 25.9, 8.7), mat=f_claw)
    it.box((7.5, 24.6, 6.9), (8.5, 25.5, 7.5), mat=f_claw)
    # captured soul-orb
    it.box((7.15, 23.0, 7.55), (8.85, 24.6, 8.85), mat=f_orb)
    # wisps
    it.box((5.4, 21.6, 7.7), (6.2, 22.4, 8.3), mat=f_wisp)
    it.box((9.9, 23.6, 7.7), (10.7, 24.4, 8.3), mat=f_wisp)

    it.center_on(8.0, 8.0, None)
    return it.display_scale(0.85)


# --------------------------------------------------------------------------- #
#  24. Devouring Sun — Hand Cannon (Dancing Rain, Happy, Launcher)
# --------------------------------------------------------------------------- #

def build_devouring_sun():
    GUN = '#3a3f4c'; GUN_HI = '#5e667a'; GUN_LO = '#1d2028'
    ORG = '#e88a2c'; ORG_HI = '#ffc46a'; ORG_LO = '#8a3a14'
    RED_D = '#8a2a1c'; GOLD = '#d9a83c'; GOLD_HI = '#f2cf78'; GOLD_LO = '#8a6420'
    LEATH = '#3d2a26'; LEATH_HI = '#5f423a'; LEATH_LO = '#221613'

    f_gun = f_metal(GUN, GUN_HI, GUN_LO)
    f_iron = f_plate('#2c303c', '#4a5062', '#14161c', grain=5)
    f_glow_or = f_glow(ORG_LO, ORG_HI)

    def f_barrel(p):
        f_gun(p)
        # heat rings
        for y in (6, 20, 34):
            p.rect(0, y, p.w, y + 1, ORG_LO)
            p.rect(0, y + 1, p.w, y + 2, ORG)
        # sun emblem in the middle
        if p.h > 30:
            cx, cy = p.w // 2, p.h // 2
            circ_fill(p, cx, cy, 5.2, GOLD)
            circ_fill(p, cx, cy, 3.4, '#ffe6a8')
            for a in range(0, 360, 45):
                p.px(round(cx + 6.4 * math.cos(math.radians(a))),
                     round(cy + 6.4 * math.sin(math.radians(a))), ORG_HI)

    def f_muzzle(p):
        p.fill(GUN)
        p.noise(5, 0.5)
        p.bevel(GUN_HI, GUN_LO, 1)

    p_leather = f_leather(LEATH, LEATH_HI, LEATH_LO, grain=9)

    it = ItemDef("devouring_sun")
    # barrel + heat bands
    it.box((6.5, 8.4, 6.7), (9.5, 20.4, 9.3), mat=f_barrel)
    it.box((6.3, 12.0, 6.5), (9.7, 13.0, 9.5), mat=f_iron)
    it.box((6.3, 16.4, 6.5), (9.7, 17.4, 9.5), mat=f_iron)
    # muzzle block + sun crown
    it.box((5.8, 20.4, 6.0), (10.2, 21.8, 10.0),
           faces={"south": f_muzzle, "north": f_muzzle, "east": f_muzzle, "west": f_muzzle,
                  "up": f_glow_or, "down": f_muzzle})
    for cx in (5.4, 9.6):
        for cz in (6.4, 8.6):
            it.box((cx, 21.8, cz), (cx + 1.0, 22.6, cz + 1.0), mat=f_glow_or)
    # body + grip + trigger
    it.box((6.8, 4.8, 6.9), (9.2, 8.4, 9.1), mat=f_gun)
    it.box((4.8, 2.6, 7.3), (6.8, 7.0, 9.1), mat=p_leather)
    it.box((6.8, 4.4, 7.9), (7.6, 5.6, 8.5), mat=f_iron)
    it.box((4.6, 2.0, 7.2), (7.0, 2.6, 9.2), mat=f_iron)     # grip base plate
    # glowing ember
    it.box((10.4, 14.6, 7.7), (11.2, 15.4, 8.3), mat=f_glow_or)
    it.box((4.8, 10.4, 7.7), (5.6, 11.2, 8.3), mat=f_glow_or)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  25. Myriad Manifestation Umbrella (Lord Grim, Happy, Unspecialized)
# --------------------------------------------------------------------------- #

def build_myriad_manifestation_umbrella():
    CHAR = '#3c4150'; CHAR_HI = '#5c6378'; CHAR_LO = '#1e222c'
    SLATE = '#565c6e'; SIL = '#c8cfda'; SIL_HI = '#f2f5fa'; SIL_LO = '#8a92a3'
    GOLD = '#c9a13f'; GOLD_HI = '#ecd27c'; GOLD_LO = '#7a5c1c'
    LEATH = '#4a3626'; LEATH_HI = '#6f5540'; LEATH_LO = '#2a1c12'

    f_canopy = f_metal(CHAR, CHAR_HI, CHAR_LO)
    f_silver = f_plate(SIL, SIL_HI, SIL_LO, grain=5)
    f_gold = f_plate(GOLD, GOLD_HI, GOLD_LO, grain=5)
    p_leather = f_leather(LEATH, LEATH_HI, LEATH_LO, grain=8)

    def f_ribs(p):
        # fold ribs running along the closed canopy
        f_canopy(p)
        for x in range(3, p.w - 2, 6):
            p.rect(x, 0, x + 1, p.h, CHAR_LO)
            p.rect(x + 1, 0, x + 2, p.h, CHAR_HI)

    def f_collar(p):
        p.fill('#2c303c')
        p.noise(5, 0.5)
        p.bevel('#4e5568', '#14161c', 1)
        p.border(GOLD, 1)
        # tiny mechanical rivets
        for x in range(3, p.w - 2, 4):
            p.px(x, p.h // 2, GOLD_HI)

    it = ItemDef("myriad_manifestation_umbrella")
    # J-hook handle
    it.box((7.4, 0.4, 7.5), (8.6, 1.6, 8.5), mat=f_gold)
    it.box((6.2, 0.4, 7.5), (7.4, 1.2, 8.5), mat=f_gold)
    it.box((6.2, 1.2, 7.6), (6.9, 2.2, 8.4), mat=f_gold)
    # shaft + band
    it.box((7.62, 1.6, 7.62), (8.38, 6.8, 8.38), mat=f_canopy)
    it.box((7.5, 3.6, 7.5), (8.5, 4.1, 8.5), mat=f_silver)
    # mechanical collar ("box") + lower disc plate
    it.box((6.9, 6.8, 6.9), (9.1, 8.6, 9.1), mat=f_collar)
    it.box((6.4, 6.2, 6.4), (9.6, 6.8, 9.6), mat=f_silver)
    # folded canopy (ribbed, tapering)
    it.box((6.5, 8.6, 6.5), (9.5, 11.6, 9.5), mat=f_ribs)
    it.box((6.85, 11.6, 6.85), (9.15, 14.2, 9.15), mat=f_ribs)
    it.box((7.15, 14.2, 7.15), (8.85, 16.2, 8.85), mat=f_ribs)
    it.box((7.4, 16.2, 7.4), (8.6, 17.8, 8.6), mat=f_ribs)
    # leather straps
    it.box((6.4, 9.6, 6.4), (9.6, 10.3, 9.6), mat=p_leather)
    it.box((6.75, 12.6, 6.75), (9.25, 13.2, 9.25), mat=p_leather)
    # top disc + finial
    it.box((6.2, 17.8, 6.2), (9.8, 18.4, 9.8), mat=f_silver)
    it.box((7.6, 18.4, 7.6), (8.4, 19.6, 8.4), mat=f_gold)
    it.box((7.75, 19.6, 7.75), (8.25, 20.2, 8.25), mat=f_silver)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  26. Dancing Shadows — Dual Swords (Scene Killer, 301 Degrees, Assassin)
# --------------------------------------------------------------------------- #

def build_dancing_shadows():
    SIL = '#d0d5e0'; SIL_HI = '#f4f6fa'; SIL_LO = '#8d93a3'
    DARK = '#26242e'; DARK_HI = '#46435a'; DARK_LO = '#121118'
    RED = '#c5232c'

    def f_blade(p):
        p.fill(SIL)
        p.noise(4, 0.4)
        p.rect(0, 0, 2, p.h, SIL_HI)
        p.rect(p.w - 2, 0, p.w, p.h, SIL_HI)
        p.rect(2, 0, 3, p.h, SIL_LO)
        p.rect(p.w - 3, 0, p.w - 2, p.h, SIL_LO)
        p.rect(p.w // 2 - 2, 0, p.w // 2 + 2, p.h, '#b9bfcd')   # groove
        p.px(p.w // 2, p.h - 6, RED); p.px(p.w // 2, p.h - 5, RED)  # red gem glint

    def f_edge(p):
        p.fill(SIL_HI)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, '#ffffff')

    def f_dark(p):
        p.fill(DARK)
        p.noise(5, 0.5)
        p.bevel(DARK_HI, DARK_LO, 1)

    def f_grip(p):
        p.fill(DARK)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, DARK_HI)
                elif (y - x) % 4 == 0:
                    p.px(x, y, SIL_LO)

    def f_ring(p):
        p.fill(SIL)
        p.noise(4, 0.4)
        p.bevel(SIL_HI, SIL_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 2.6, DARK_LO)

    it = ItemDef("dancing_shadows")

    def add_sword(angle, zoff):
        rot = {"origin": [8.0, 8.0, 8.0], "axis": "z", "angle": angle}
        z = zoff
        # ring pommel
        it.box((7.1, 1.2, 7.45 + z), (8.9, 2.6, 8.55 + z), mat=f_ring, rotation=dict(rot))
        # grip
        it.box((7.2, 2.6, 7.5 + z), (8.8, 6.4, 8.5 + z), mat=f_grip, rotation=dict(rot))
        # curved guard + wing tips
        it.box((5.8, 6.4, 7.5 + z), (10.2, 7.4, 8.5 + z), mat=f_dark, rotation=dict(rot))
        it.box((5.0, 7.4, 7.6 + z), (5.8, 8.2, 8.4 + z), mat=f_ring, rotation=dict(rot))
        it.box((10.2, 7.4, 7.6 + z), (11.0, 8.2, 8.4 + z), mat=f_ring, rotation=dict(rot))
        # blade (slightly curved, three steps + tip)
        faces = {"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                 "up": f_edge, "down": f_dark}
        it.box((7.0, 7.4, 7.55 + z), (9.0, 12.2, 8.45 + z), faces=faces, rotation=dict(rot))
        it.box((7.35, 12.2, 7.55 + z), (9.25, 15.6, 8.45 + z), faces=faces, rotation=dict(rot))
        it.box((7.7, 15.6, 7.6 + z), (9.2, 17.8, 8.4 + z), faces=faces, rotation=dict(rot))
        it.box((7.95, 17.8, 7.65 + z), (8.85, 19.1, 8.35 + z), faces=faces, rotation=dict(rot))
        it.box((8.2, 19.1, 7.7 + z), (8.6, 19.7, 8.3 + z), mat=f_edge, rotation=dict(rot))

    add_sword(45, 0.0)
    add_sword(-45, 0.3)
    # two shadow motes
    f_sh = f_glow('#3a3450', '#b9a6ff')
    it.box((12.6, 6.2, 7.8), (13.4, 7.0, 8.4), mat=f_sh)
    it.box((2.6, 9.8, 7.8), (3.4, 10.6, 8.4), mat=f_sh)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  27. Silver of Life — Plate Shield (Tide, 301 Degrees, Knight)
# --------------------------------------------------------------------------- #

def build_silver_of_life():
    SIL = '#c8cfda'; SIL_HI = '#f2f5fa'; SIL_LO = '#8a92a3'; SIL_DK = '#5a6274'
    GRN = '#5fae5c'; GRN_HI = '#b8e8a8'; GRN_LO = '#2f6b34'
    AQUA = '#7fd6c8'; AQUA_HI = '#e0fff8'; GOLD = '#d9b45c'

    def f_slab_s(p):
        p.fill(SIL)
        p.noise(6, 0.5)
        p.border(SIL_LO, 1)
        p.rect(2, 2, p.w - 2, 3, SIL_HI)
        p.rect(2, p.h - 3, p.w - 2, p.h - 2, SIL_HI)
        p.rect(2, 2, 3, p.h - 2, SIL_HI)
        p.rect(p.w - 3, 2, p.w - 2, p.h - 2, SIL_HI)
        # life emblem: green leaf + tendrils
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 7, cy - 7, cx + 7, cy + 7, shade(SIL, 0.8))  # recessed panel
        # leaf glyph
        for k in range(-6, 7):
            p.px(cx + k, cy - abs(k) + 2, GRN)
            p.px(cx + k, cy + abs(k) - 2, GRN)
        p.rect(cx - 1, cy - 8, cx + 1, cy + 8, GRN_LO)
        p.px(cx, cy - 8, GRN_HI); p.px(cx, cy + 8, GRN_HI)
        # curling tendrils in the corners
        spiral(p, 9, 10, 5, 1.3, GRN_LO, flip=1)
        spiral(p, p.w - 10, 10, 5, 1.3, GRN_LO, flip=-1)
        spiral(p, 9, p.h - 11, 5, 1.3, GRN_LO, flip=1)
        spiral(p, p.w - 10, p.h - 11, 5, 1.3, GRN_LO, flip=-1)

    def f_slab_n(p):
        p.fill(SIL)
        p.noise(6, 0.5)
        p.border(SIL_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        spiral(p, cx, cy, 11, 1.9, GRN_LO, flip=1)
        spiral(p, cx, cy, 5, 1.2, GRN, flip=-1)

    def f_edge(p):
        p.fill(SIL_DK)
        p.noise(8, 0.6)
        p.rect(0, 0, 1, p.h, SIL_LO)
        for y in range(5, p.h, 9):
            p.px(p.w // 2, y, GRN)

    def f_arch(p):
        p.fill(SIL)
        p.noise(6, 0.5)
        p.bevel(SIL_HI, SIL_LO, 1)

    def f_rim(p):
        p.fill(SIL)
        p.noise(5, 0.4)
        p.bevel(SIL_HI, SIL_LO, 1)
        if p.h > p.w:
            for y in range(4, p.h - 3, 7):
                p.px(p.w // 2 - 1, y, GOLD)
        else:
            for x in range(4, p.w - 3, 7):
                p.px(x, p.h // 2, GOLD)

    def f_emblem(p):
        p.fill(GRN_LO)
        p.noise(6, 0.5)
        p.bevel(GRN_HI, '#173a1c', 1)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 3.4, GRN)
        circ_fill(p, cx, cy, 2.0, GRN_HI)
        p.px(cx, cy, AQUA_HI)

    it = ItemDef("silver_of_life")

    it.box((3.0, 1.6, 7.2), (13.0, 14.4, 8.8),
           faces={"south": f_slab_s, "north": f_slab_n,
                  "east": f_edge, "west": f_edge, "up": f_edge, "down": f_edge})
    it.box((4.0, 14.4, 7.3), (12.0, 15.6, 8.7), mat=f_arch)
    it.box((5.6, 15.6, 7.4), (10.4, 16.4, 8.6), mat=f_arch)
    it.box((4.4, 0.8, 7.3), (11.6, 1.6, 8.7), mat=f_arch)
    it.box((6.0, 0.2, 7.4), (10.0, 0.8, 8.6), mat=f_arch)
    # rim frame
    it.box((3.0, 13.4, 7.0), (13.0, 14.4, 9.0), mat=f_rim)
    it.box((3.0, 1.6, 7.0), (13.0, 2.6, 9.0), mat=f_rim)
    it.box((3.0, 1.6, 7.0), (4.0, 14.4, 9.0), mat=f_rim)
    it.box((12.0, 1.6, 7.0), (13.0, 14.4, 9.0), mat=f_rim)
    # raised life emblem disc + aqua gem
    it.box((6.6, 6.4, 8.8), (9.4, 9.6, 9.2), mat=f_emblem)
    it.box((7.4, 10.6, 8.8), (8.6, 11.8, 9.3),
           mat=f_gem(AQUA, AQUA_HI, '#2f7c74', frame=GOLD))
    return it.center_on(8.0, 8.0, None)
