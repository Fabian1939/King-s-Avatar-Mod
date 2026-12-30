"""designs_umbrella_forms.py — Myriad Manifestation Umbrella: 12 forms + Mechanical Box.

Wiki (Myriad Manifestation Umbrella, Level 80): 12 forms + 1 Mechanical Box:
  Fighter  : Claw, Tonfa
  Gunner   : Gatling Gun, Mechanical Box
  Mage     : Magic Staff, Battle Lance
  Night Walker : Magic Staff (shared), Ninjato, Dual Swords
  Priest   : War Scythe, Shield, Knight's Sword
  Swordsman: Tachi, Broadsword

All forms share the umbrella palette: charcoal + silver ribs + gold + leather
+ amber glow, and the gold-bordered "mechanical collar" motif.
"""
from __future__ import annotations

import math

from mcgen import ItemDef, P, C, mix, shade
from paintlib import (f_solid, f_plate, f_cloth, f_leather, f_metal, f_grad,
                      f_glow, f_gem, compose)

from designs_weapons import circ_fill, arc, spiral, F, f_petal
from designs_weapons2 import _tachi_hilt, _tachi_blade

# shared palette
CHAR = '#3f4553'; CHAR_HI = '#606878'; CHAR_LO = '#1f2330'
SIL = '#c8cfda'; SIL_HI = '#f3f6fb'; SIL_LO = '#8a92a3'
GOLD = '#c9a13f'; GOLD_HI = '#ecd27c'; GOLD_LO = '#7a5c1c'
LEATH = '#4a3626'; LEATH_HI = '#6f5540'; LEATH_LO = '#2a1c12'
AMB = '#ffd27a'; AMB_EDGE = '#8a5c1c'


# --------------------------------------------------------------------------- #
#  shared painters
# --------------------------------------------------------------------------- #

def _p_char():
    return f_metal(CHAR, CHAR_HI, CHAR_LO)


def _p_sil():
    return f_plate(SIL, SIL_HI, SIL_LO, grain=5)


def _p_gold():
    return f_plate(GOLD, GOLD_HI, GOLD_LO, grain=5)


def _p_leather():
    return f_leather(LEATH, LEATH_HI, LEATH_LO, grain=8)


def _p_glow():
    return f_glow(AMB_EDGE, AMB)


def _collar():
    """the gold-bordered mechanical collar from the folded umbrella"""
    def f(p):
        p.fill('#2c303c')
        p.noise(5, 0.5)
        p.bevel('#4e5568', '#14161c', 1)
        p.border(GOLD, 1)
        for x in range(3, p.w - 2, 4):
            p.px(x, p.h // 2, GOLD_HI)
    return f


def _ribbed_char():
    """charcoal with the umbrella's fold ribs"""
    def f(p):
        p.fill(CHAR)
        p.noise(4, 0.4)
        for x in range(3, p.w - 2, 6):
            p.rect(x, 0, x + 1, p.h, CHAR_LO)
            p.rect(x + 1, 0, x + 2, p.h, CHAR_HI)
        p.rect(0, 0, p.w, 1, CHAR_HI)
    return f


def _ribbed_silver():
    """silver blade with charcoal ribs (folded canopy feel)"""
    def f(p):
        p.fill(SIL)
        p.noise(4, 0.4)
        for x in range(4, p.w - 3, 6):
            p.rect(x, 0, x + 1, p.h, CHAR)
            p.rect(x + 1, 0, x + 2, p.h, CHAR_HI)
        p.rect(0, 0, 1, p.h, SIL_HI)
    return f


def _umb_glyph(p, cx, cy, r=3.0):
    """little umbrella-rib circle glyph"""
    circ_fill(p, cx, cy, r, SIL)
    circ_fill(p, cx, cy, r - 1.2, CHAR)
    for k in range(6):
        a = math.radians(k * 60 + 30)
        p.px(round(cx + (r - 1.0) * math.cos(a)), round(cy + (r - 1.0) * math.sin(a)), GOLD_HI)
    p.px(cx, cy, GOLD_HI)


# --------------------------------------------------------------------------- #
#  1. Claw form
# --------------------------------------------------------------------------- #

def build_mmu_claw():
    f_arm = _p_leather()
    f_col = _collar()

    def f_plate(p):
        p.fill(SIL)
        p.noise(5, 0.5)
        p.bevel(SIL_HI, SIL_LO, 1)
        for x in range(4, p.w - 3, 8):
            p.px(x, 2, GOLD)
        for y in range(4, p.h - 3, 5):
            p.rect(3, y, p.w - 3, y + 1, CHAR_HI)

    def f_strap(p):
        p.fill(LEATH)
        p.noise(8, 0.6)
        p.rect(0, 0, p.w, 1, LEATH_HI)
        p.rect(0, p.h - 1, p.w, p.h, LEATH_LO)
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 1, cy - 1, cx + 1, cy + 1, GOLD)

    def f_talon(p):
        p.fill(CHAR)
        p.noise(4, 0.4)
        p.rect(p.w - 3, 0, p.w - 2, p.h, SIL_LO)
        p.rect(p.w - 2, 0, p.w - 1, p.h, SIL)
        p.rect(p.w - 1, 0, p.w, p.h, SIL_HI)
        p.rect(0, 0, 1, p.h, CHAR_HI)
        for y in range(3, p.h - 1, 6):
            p.px(p.w // 2, y, CHAR_LO)
            p.px(p.w // 2 + 1, y + 3, GOLD)

    def f_tip(p):
        p.fill(CHAR)
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, SIL_HI)
        p.rect(p.w - 3, 0, p.w - 2, p.h, SIL)

    it = ItemDef("mmu_claw")
    it.box((3.6, 5.6, 6.6), (12.4, 7.8, 9.4), mat=f_arm)
    it.box((3.8, 7.8, 6.9), (12.2, 9.2, 9.1), mat=f_plate)
    it.box((4.8, 5.4, 6.4), (5.9, 7.9, 9.6), mat=f_strap)
    it.box((10.1, 5.4, 6.4), (11.2, 7.9, 9.6), mat=f_strap)
    it.box((2.4, 5.4, 6.4), (3.6, 8.0, 9.6), mat=f_col)          # mechanical collar
    it.box((7.5, 7.9, 9.1), (8.5, 9.1, 9.6), mat=_p_glow())
    for x0 in (4.4, 7.4, 10.4):
        it.box((x0, 9.2, 7.55), (x0 + 2.0, 13.6, 8.45),
               faces={"south": f_talon, "north": f_talon, "east": f_tip, "west": f_solid(CHAR_LO, 4),
                      "up": f_tip, "down": f_plate})
        it.box((x0 + 0.8, 13.6, 7.6), (x0 + 2.8, 17.4, 8.4),
               faces={"south": f_talon, "north": f_talon, "east": f_tip, "west": f_solid(CHAR_LO, 4),
                      "up": f_tip, "down": f_tip})
        it.box((x0 + 1.6, 17.4, 7.65), (x0 + 3.4, 20.4, 8.35),
               faces={"south": f_talon, "north": f_talon, "east": f_tip, "west": f_solid(CHAR_LO, 4),
                      "up": f_tip, "down": f_tip})
        it.box((x0 + 2.2, 20.4, 7.7), (x0 + 3.0, 22.2, 8.3), mat=f_tip)
        it.box((x0 + 2.5, 22.2, 7.75), (x0 + 2.9, 23.0, 8.25), mat=f_tip)
    f_w = _p_glow()
    it.box((1.8, 12.4, 7.8), (2.6, 13.2, 8.4), mat=f_w)
    it.box((14.6, 16.0, 7.8), (15.4, 16.8, 8.4), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  2. Tonfa form
# --------------------------------------------------------------------------- #

def build_mmu_tonfa():
    f_bat = _ribbed_char()
    f_gold = _p_gold()
    f_sil = _p_sil()
    f_lea = _p_leather()

    def f_ring(p):
        p.fill(SIL)
        p.noise(4, 0.4)
        p.bevel(SIL_HI, SIL_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 2.6, CHAR_LO)

    def f_cap(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        if p.w >= 8:
            _umb_glyph(p, cx, cy, min(p.w, p.h) // 2 - 2)

    it = ItemDef("mmu_tonfa")
    it.box((7.1, 0.2, 7.2), (8.9, 1.6, 8.8), mat=f_ring)          # ring pommel
    it.box((7.3, 1.6, 7.3), (8.7, 21.0, 8.7), mat=f_bat)          # baton
    for y in (5.0, 12.0, 19.0):
        it.box((7.15, y, 7.15), (8.85, y + 1.0, 8.85), mat=f_gold)
    it.box((7.2, 21.0, 7.2), (8.8, 22.2, 8.8), mat=f_cap)         # gold cap
    it.box((7.5, 22.2, 7.5), (8.5, 23.0, 8.5), mat=f_gold)
    # perpendicular grip + cap
    it.box((8.7, 10.0, 7.4), (10.9, 11.6, 8.6), mat=f_lea)
    it.box((10.9, 9.9, 7.3), (11.5, 11.7, 8.7), mat=f_gold)
    f_w = _p_glow()
    it.box((5.2, 15.4, 7.8), (5.9, 16.1, 8.4), mat=f_w)
    it.box((10.6, 17.2, 7.8), (11.3, 17.9, 8.4), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  3. Gatling Gun form
# --------------------------------------------------------------------------- #

def build_mmu_gatling_gun():
    f_char = _p_char()
    f_sil = _p_sil()
    f_gold = _p_gold()
    f_lea = _p_leather()

    def f_barrel(p):
        p.fill(CHAR)
        p.noise(4, 0.4)
        p.rect(0, 0, p.w, 1, CHAR_HI)
        p.rect(0, p.h - 1, p.w, p.h, CHAR_LO)
        for x in range(4, p.w - 3, 7):
            p.rect(x, 0, x + 1, p.h, SIL_LO)

    def f_receiver(p):
        f_char(p)
        p.border(GOLD, 1)
        cx, cy = p.w // 2, p.h // 2
        if p.w >= 10 and p.h >= 10:
            _umb_glyph(p, cx, cy, 3.0)

    def f_ring(p):
        p.fill(SIL)
        p.noise(5, 0.5)
        p.bevel(SIL_HI, SIL_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 2, cy - 2, cx + 2, cy + 2, CHAR_LO)

    it = ItemDef("mmu_gatling_gun")
    # 2x2 barrel cluster
    for y0 in (8.7, 9.7):
        for z0 in (7.0, 8.2):
            it.box((6.2, y0, z0), (13.6, y0 + 0.8, z0 + 0.8), mat=f_barrel)
    it.box((13.6, 8.5, 6.8), (14.4, 10.7, 9.2), mat=f_ring)        # muzzle ring
    it.box((9.6, 8.5, 6.8), (10.4, 10.7, 9.2), mat=f_ring)         # mid clamp
    it.box((4.6, 8.0, 6.9), (6.2, 10.8, 9.1), mat=f_receiver)      # receiver
    it.box((3.4, 8.4, 7.2), (4.6, 10.4, 8.8), mat=f_char)          # rear block
    it.box((4.8, 5.4, 6.4), (8.4, 8.0, 9.6), mat=f_char)           # ammo drum
    it.box((5.2, 5.6, 6.5), (8.0, 5.9, 9.5), mat=f_gold)           # drum strap
    it.box((2.4, 5.6, 7.4), (4.6, 8.4, 8.6), mat=f_lea)            # grip
    it.box((1.8, 5.4, 7.2), (2.4, 8.6, 8.8), mat=f_gold)           # grip cap
    it.box((4.0, 10.8, 7.4), (5.4, 11.6, 8.6), mat=f_gold)         # top rail block
    f_w = _p_glow()
    it.box((14.4, 9.0, 7.6), (14.8, 9.4, 8.4), mat=f_w)            # muzzle glow
    it.box((1.4, 9.2, 7.8), (1.8, 9.6, 8.2), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  4. Magic Staff form (half-open umbrella head)
# --------------------------------------------------------------------------- #

def build_mmu_magic_staff():
    f_shaft = _p_char()
    f_sil = _p_sil()
    f_gold = _p_gold()
    f_lea = _p_leather()
    f_col = _collar()
    f_orb = _p_glow()

    def f_rib(p):
        p.fill(SIL)
        p.noise(4, 0.4)
        p.rect(0, 0, p.w, 1, SIL_HI)
        p.rect(0, p.h - 1, p.w, p.h, SIL_LO)
        cx = p.w // 2
        p.rect(cx - 1, 0, cx + 1, p.h, GOLD)

    it = ItemDef("mmu_magic_staff")
    it.box((7.62, 1.0, 7.62), (8.38, 17.2, 8.38), mat=f_shaft)
    it.box((7.4, 0.3, 7.4), (8.6, 1.0, 8.6), mat=f_gold)
    it.box((7.45, 1.8, 7.45), (8.55, 4.0, 8.55), mat=f_lea)
    for y in (7.0, 11.4, 15.4):
        it.box((7.45, y, 7.45), (8.55, y + 0.6, 8.55), mat=f_sil)
    it.box((7.0, 17.2, 7.0), (9.0, 18.0, 9.0), mat=f_col)
    it.box((7.3, 18.0, 7.3), (8.7, 19.4, 8.7), mat=f_orb)
    # umbrella-frame ribs around the orb
    it.box((8.7, 18.3, 7.75), (10.3, 18.9, 8.25), mat=f_rib)
    it.box((5.7, 18.3, 7.75), (7.3, 18.9, 8.25), mat=f_rib)
    it.box((7.75, 19.4, 7.75), (8.25, 20.6, 8.25), mat=f_rib)
    it.box((8.2, 19.4, 7.75), (9.4, 20.0, 8.25), mat=f_rib,
           rotation={"origin": [8.2, 19.7, 8.0], "axis": "z", "angle": 22.5})
    it.box((6.6, 19.4, 7.75), (7.8, 20.0, 8.25), mat=f_rib,
           rotation={"origin": [7.8, 19.7, 8.0], "axis": "z", "angle": -22.5})
    it.box((8.0, 20.6, 7.8), (8.4, 21.2, 8.2), mat=f_gold)         # finial
    f_w = _p_glow()
    it.box((4.8, 14.6, 7.8), (5.6, 15.4, 8.4), mat=f_w)
    it.box((10.8, 10.4, 7.8), (11.6, 11.2, 8.4), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  5. Battle Lance form
# --------------------------------------------------------------------------- #

def build_mmu_battle_lance():
    f_shaft = _p_char()
    f_sil = _p_sil()
    f_gold = _p_gold()
    f_lea = _p_leather()
    f_head = _ribbed_char()

    def f_head_edge(p):
        p.fill(CHAR_HI)
        p.noise(4, 0.4)
        p.rect(p.w - 1, 0, p.w, p.h, SIL_HI)

    def f_tip(p):
        p.fill(CHAR)
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, SIL)
        p.rect(p.w - 3, 0, p.w - 2, p.h, CHAR_HI)

    def f_wing(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)

    it = ItemDef("mmu_battle_lance")
    it.box((7.58, 1.0, 7.58), (8.42, 20.0, 8.42), mat=f_shaft)
    it.box((7.35, 0.3, 7.35), (8.65, 1.0, 8.65), mat=f_gold)
    it.box((7.42, 1.8, 7.42), (8.58, 4.6, 8.58), mat=f_lea)
    for y in (5.4, 10.6, 16.0):
        it.box((7.42, y, 7.42), (8.58, y + 0.6, 8.58), mat=f_sil)
    it.box((6.6, 20.0, 7.0), (9.4, 20.8, 9.0), mat=_collar())
    it.box((6.9, 20.8, 7.5), (9.1, 24.4, 8.5),
           faces={"south": f_head, "north": f_head, "east": f_head_edge, "west": f_head_edge,
                  "up": f_tip, "down": f_shaft})
    it.box((7.3, 24.4, 7.6), (8.7, 25.8, 8.4),
           faces={"south": f_head, "north": f_head, "east": f_head_edge, "west": f_head_edge,
                  "up": f_tip, "down": f_tip})
    it.box((7.6, 25.8, 7.7), (8.4, 26.6, 8.3), mat=f_tip)
    it.box((7.85, 26.6, 7.8), (8.15, 27.0, 8.2), mat=f_tip)
    # small collar wings
    it.box((5.8, 21.2, 7.7), (6.9, 22.0, 8.3), mat=f_wing,
           rotation={"origin": [6.9, 21.6, 8.0], "axis": "z", "angle": -22.5})
    it.box((9.1, 21.2, 7.7), (10.2, 22.0, 8.3), mat=f_wing,
           rotation={"origin": [9.1, 21.6, 8.0], "axis": "z", "angle": 22.5})
    f_w = _p_glow()
    it.box((10.8, 16.6, 7.8), (11.6, 17.4, 8.4), mat=f_w)
    it.box((4.4, 12.2, 7.8), (5.2, 13.0, 8.4), mat=f_w)

    it.center_on(8.0, 8.0, None)
    return it.display_scale(0.82)


# --------------------------------------------------------------------------- #
#  6. Ninjato form
# --------------------------------------------------------------------------- #

def build_mmu_ninjato():
    f_grip = _p_leather()

    def f_blade(p):
        p.fill(CHAR)
        p.noise(4, 0.4)
        p.rect(p.w - 3, 0, p.w - 2, p.h, SIL_LO)
        p.rect(p.w - 2, 0, p.w - 1, p.h, SIL)
        p.rect(p.w - 1, 0, p.w, p.h, SIL_HI)
        p.rect(0, 0, 1, p.h, CHAR_HI)
        for y in range(4, p.h - 2, 7):
            p.rect(2, y, p.w - 3, y + 1, CHAR_LO)

    def f_edge(p):
        p.fill(SIL)
        p.noise(4, 0.4)
        p.rect(p.w - 1, 0, p.w, p.h, SIL_HI)

    def f_guard(p):
        p.fill('#2c303c')
        p.noise(5, 0.5)
        p.bevel('#4e5568', '#14161c', 1)
        p.border(GOLD, 1)

    def f_guard_top(p):
        p.fill('#2c303c')
        p.noise(5, 0.5)
        p.border(GOLD, 1)
        _umb_glyph(p, p.w // 2, p.h // 2, min(p.w, p.h) // 2 - 2)

    def f_tip(p):
        p.fill(CHAR)
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, SIL_HI)

    def f_pommel(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)

    it = ItemDef("mmu_ninjato")
    it.box((7.2, 0.2, 7.2), (8.8, 1.4, 8.8), mat=f_pommel)
    it.box((7.25, 1.4, 7.3), (8.75, 6.8, 8.7), mat=f_grip)
    it.box((6.0, 6.8, 6.8), (10.0, 7.8, 9.2),
           faces={"south": f_guard, "north": f_guard, "east": f_guard, "west": f_guard,
                  "up": f_guard_top, "down": f_guard_top})
    it.box((5.4, 7.0, 7.2), (6.0, 7.6, 8.8), mat=f_guard)
    it.box((10.0, 7.0, 7.2), (10.6, 7.6, 8.8), mat=f_guard)
    it.box((7.05, 7.8, 7.5), (8.95, 21.4, 8.5),
           faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                  "up": f_tip, "down": f_guard})
    it.box((7.2, 21.4, 7.6), (8.8, 22.6, 8.4), mat=f_tip)
    it.box((7.5, 22.6, 7.7), (8.5, 23.3, 8.3), mat=f_tip)
    f_w = _p_glow()
    it.box((4.8, 13.6, 7.8), (5.5, 14.3, 8.4), mat=f_w)
    it.box((11.0, 10.2, 7.9), (11.7, 10.9, 8.5), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  7. Dual Swords form (crossed X)
# --------------------------------------------------------------------------- #

def build_mmu_dual_swords():
    f_blade = _ribbed_silver()

    def f_edge(p):
        p.fill(SIL_HI)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, '#ffffff')

    def f_dark(p):
        p.fill('#2c303c')
        p.noise(5, 0.5)
        p.bevel('#4e5568', '#14161c', 1)
        p.border(GOLD, 1)

    def f_grip(p):
        p.fill(LEATH)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, LEATH_HI)
                elif (y - x) % 4 == 0:
                    p.px(x, y, SIL_LO)

    def f_ring(p):
        p.fill(GOLD)
        p.noise(4, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        circ_fill(p, cx, cy, 2.4, CHAR_LO)

    it = ItemDef("mmu_dual_swords")

    def add_sword(angle, zoff):
        rot = {"origin": [8.0, 8.0, 8.0], "axis": "z", "angle": angle}
        z = zoff
        it.box((7.1, 1.2, 7.45 + z), (8.9, 2.6, 8.55 + z), mat=f_ring, rotation=dict(rot))
        it.box((7.2, 2.6, 7.5 + z), (8.8, 6.4, 8.5 + z), mat=f_grip, rotation=dict(rot))
        it.box((5.8, 6.4, 7.5 + z), (10.2, 7.4, 8.5 + z), mat=f_dark, rotation=dict(rot))
        it.box((5.0, 6.7, 7.6 + z), (5.8, 7.5, 8.4 + z), mat=f_dark, rotation=dict(rot))
        it.box((10.2, 6.7, 7.6 + z), (11.0, 7.5, 8.4 + z), mat=f_dark, rotation=dict(rot))
        faces = {"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                 "up": f_edge, "down": f_dark}
        it.box((7.1, 7.4, 7.55 + z), (8.9, 13.2, 8.45 + z), faces=faces, rotation=dict(rot))
        it.box((7.25, 13.2, 7.55 + z), (8.75, 17.4, 8.45 + z), faces=faces, rotation=dict(rot))
        it.box((7.45, 17.4, 7.6 + z), (8.55, 18.9, 8.4 + z), faces=faces, rotation=dict(rot))
        it.box((7.7, 18.9, 7.65 + z), (8.3, 19.6, 8.35 + z), mat=f_edge, rotation=dict(rot))

    add_sword(45, 0.0)
    add_sword(-45, 0.3)
    f_w = _p_glow()
    it.box((12.6, 6.2, 7.8), (13.4, 7.0, 8.4), mat=f_w)
    it.box((2.6, 9.8, 7.8), (3.4, 10.6, 8.4), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  8. War Scythe form
# --------------------------------------------------------------------------- #

def build_mmu_war_scythe():
    f_shaft = _p_char()
    f_sil = _p_sil()
    f_gold = _p_gold()
    f_lea = _p_leather()
    f_blade = _ribbed_silver()

    def f_edge(p):
        p.fill(SIL_HI)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, '#ffffff')
        p.rect(p.w - 1, 0, p.w, p.h, SIL_LO)

    def f_tip(p):
        p.fill(SIL)
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, SIL_HI)

    it = ItemDef("mmu_war_scythe")
    it.box((7.58, 1.0, 7.58), (8.42, 20.6, 8.42), mat=f_shaft)
    it.box((7.3, 0.3, 7.3), (8.7, 1.0, 8.7), mat=f_gold)
    it.box((7.42, 2.0, 7.42), (8.58, 5.0, 8.58), mat=f_lea)
    for y in (6.2, 12.0, 17.8):
        it.box((7.42, y, 7.42), (8.58, y + 0.6, 8.58), mat=f_sil)
    it.box((6.6, 20.6, 7.0), (9.4, 21.4, 9.0), mat=_collar())
    # crescent blade sweeping right
    faces = {"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
             "up": f_tip, "down": f_tip}
    it.box((8.0, 21.4, 7.45), (11.0, 22.6, 8.55), faces=faces)
    it.box((9.8, 22.6, 7.45), (12.6, 23.8, 8.55), faces=faces)
    it.box((11.2, 23.8, 7.5), (13.6, 25.2, 8.5), faces=faces)
    it.box((12.0, 25.2, 7.55), (13.8, 26.6, 8.45), faces=faces)
    it.box((12.4, 26.6, 7.65), (13.6, 27.6, 8.35), mat=f_tip)
    # inner hook barb below the collar
    it.box((8.0, 20.0, 7.7), (8.9, 20.8, 8.3), mat=f_gold)
    # gold serration teeth on the inner curve
    it.box((10.4, 22.0, 7.6), (11.2, 22.7, 8.4), mat=f_gold)
    it.box((12.4, 23.2, 7.6), (13.2, 23.9, 8.4), mat=f_gold)
    f_w = _p_glow()
    it.box((9.6, 14.6, 7.8), (10.4, 15.4, 8.4), mat=f_w)
    it.box((5.6, 11.0, 7.8), (6.4, 11.8, 8.4), mat=f_w)

    it.center_on(8.0, 8.0, None)
    return it.display_scale(0.82)


# --------------------------------------------------------------------------- #
#  9. Shield form
# --------------------------------------------------------------------------- #

def build_mmu_shield():
    f_sil = _p_sil()
    f_gold = _p_gold()

    def f_slab(p):
        p.fill(CHAR)
        p.noise(6, 0.5)
        p.border(SIL_LO, 1)
        p.rect(2, 2, p.w - 2, 3, CHAR_HI)
        p.rect(2, p.h - 3, p.w - 2, p.h - 2, CHAR_HI)
        # engraved ribs radiating from the emblem (8 clean rays)
        cx, cy = p.w // 2, p.h // 2
        for k in range(8):
            a = math.radians(k * 45 + 22.5)
            for rr in range(11, 17):
                x = round(cx + rr * math.cos(a))
                y = round(cy + rr * math.sin(a))
                if 2 <= x < p.w - 2 and 2 <= y < p.h - 2:
                    p.px(x, y, SIL_LO)
        # gold corner studs
        for (x, y) in ((5, 5), (p.w - 6, 5), (5, p.h - 6), (p.w - 6, p.h - 6)):
            p.rect(x, y, x + 2, y + 2, GOLD)

    def f_slab_n(p):
        p.fill(CHAR)
        p.noise(6, 0.5)
        p.border(SIL_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        _umb_glyph(p, cx, cy, 5.0)

    def f_edge(p):
        p.fill(CHAR_LO)
        p.noise(8, 0.6)
        p.rect(0, 0, 1, p.h, CHAR_HI)
        for y in range(5, p.h, 9):
            p.px(p.w // 2, y, GOLD)

    def f_arch(p):
        p.fill(CHAR)
        p.noise(6, 0.5)
        p.bevel(CHAR_HI, CHAR_LO, 1)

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
        p.fill('#2c303c')
        p.noise(6, 0.5)
        p.bevel('#4e5568', '#14161c', 1)
        p.border(GOLD, 1)
        _umb_glyph(p, p.w // 2, p.h // 2, min(p.w, p.h) // 2 - 3)

    it = ItemDef("mmu_shield")
    it.box((3.2, 2.0, 7.2), (12.8, 13.6, 8.8),
           faces={"south": f_slab, "north": f_slab_n,
                  "east": f_edge, "west": f_edge, "up": f_edge, "down": f_edge})
    it.box((4.2, 13.6, 7.3), (11.8, 14.8, 8.7), mat=f_arch)
    it.box((5.8, 14.8, 7.4), (10.2, 15.6, 8.6), mat=f_arch)
    it.box((4.6, 1.2, 7.3), (11.4, 2.0, 8.7), mat=f_arch)
    it.box((6.2, 0.4, 7.4), (9.8, 1.2, 8.6), mat=f_arch)
    # rim frame
    it.box((3.2, 12.6, 7.0), (12.8, 13.6, 9.0), mat=f_rim)
    it.box((3.2, 2.0, 7.0), (12.8, 3.0, 9.0), mat=f_rim)
    it.box((3.2, 2.0, 7.0), (4.2, 13.6, 9.0), mat=f_rim)
    it.box((11.8, 2.0, 7.0), (12.8, 13.6, 9.0), mat=f_rim)
    # emblem disc + amber gem
    it.box((6.4, 5.6, 8.8), (9.6, 9.2, 9.2), mat=f_emblem)
    it.box((7.5, 10.2, 8.8), (8.5, 11.4, 9.3),
           mat=f_gem(AMB, '#fff4d0', AMB_EDGE, frame=GOLD_HI))
    # running-rib boss strips on the shoulders
    it.box((4.6, 12.2, 8.8), (6.2, 12.8, 9.1), mat=f_gold)
    it.box((9.8, 12.2, 8.8), (11.4, 12.8, 9.1), mat=f_gold)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  10. Knight's Sword form
# --------------------------------------------------------------------------- #

def build_mmu_knights_sword():
    f_sil = _p_sil()
    f_gold = _p_gold()
    f_lea = _p_leather()
    f_blade = _ribbed_silver()

    def f_edge(p):
        p.fill(SIL_HI)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, '#ffffff')
        p.rect(p.w - 1, 0, p.w, p.h, SIL_LO)

    def f_tip(p):
        p.fill(SIL)
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, SIL_HI)

    def f_guard(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)
        p.rect(0, p.h // 2 - 1, p.w, p.h // 2 + 1, CHAR)
        p.rect(0, p.h // 2 + 1, p.w, p.h // 2 + 2, CHAR_LO)

    it = ItemDef("mmu_knights_sword")
    it.box((7.2, 0.2, 7.2), (8.8, 1.2, 8.8), mat=f_gold)
    it.box((7.3, 1.2, 7.3), (8.7, 4.8, 8.7), mat=f_lea)
    it.box((5.6, 4.8, 6.8), (10.4, 6.0, 9.2), mat=f_guard)
    it.box((4.8, 4.9, 7.2), (5.6, 5.7, 8.8), mat=f_guard,
           rotation={"origin": [5.6, 5.3, 8.0], "axis": "z", "angle": 22.5})
    it.box((10.4, 4.9, 7.2), (11.2, 5.7, 8.8), mat=f_guard,
           rotation={"origin": [10.4, 5.3, 8.0], "axis": "z", "angle": -22.5})
    it.box((6.3, 6.0, 7.5), (9.7, 17.8, 8.5),
           faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                  "up": f_tip, "down": f_guard})
    it.box((6.7, 17.8, 7.6), (9.3, 19.4, 8.4), mat=f_tip)
    it.box((7.2, 19.4, 7.7), (8.8, 20.6, 8.3), mat=f_tip)
    it.box((7.55, 20.6, 7.75), (8.45, 21.4, 8.25), mat=f_tip)
    it.box((7.3, 5.0, 9.2), (8.7, 5.9, 9.6),
           mat=f_gem(AMB, '#fff4d0', AMB_EDGE, frame=GOLD_HI))
    f_w = _p_glow()
    it.box((11.4, 11.3, 7.8), (12.1, 12.0, 8.4), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  11. Tachi form
# --------------------------------------------------------------------------- #

def build_mmu_tachi():
    f_lea = _p_leather()
    f_sil = _p_sil()
    f_gold = _p_gold()
    f_blade = _ribbed_char()

    def f_handle(p):
        p.fill(LEATH)
        for y in range(p.h):
            for x in range(p.w):
                if (y + x) % 4 == 0:
                    p.px(x, y, LEATH_HI)
                elif (y - x) % 4 == 0:
                    p.px(x, y, SIL_LO)

    def f_tsuba(p):
        p.fill('#2c303c')
        p.noise(5, 0.5)
        p.bevel('#4e5568', '#14161c', 1)
        p.border(GOLD, 1)
        _umb_glyph(p, p.w // 2, p.h // 2, min(p.w, p.h) // 2 - 2)

    def f_edge(p):
        p.fill(SIL)
        p.noise(4, 0.4)
        p.rect(p.w - 1, 0, p.w, p.h, SIL_HI)

    def f_tip(p):
        p.fill(CHAR)
        p.noise(5, 0.4)
        p.rect(p.w - 2, 0, p.w, p.h, SIL_HI)

    it = ItemDef("mmu_tachi")
    _tachi_hilt(it, f_handle, f_tsuba, f_sil)
    _tachi_blade(it, f_blade, f_edge, f_solid(CHAR_LO, 4), f_tip)
    f_w = _p_glow()
    it.box((5.0, 14.8, 7.8), (5.8, 15.6, 8.4), mat=f_w)
    it.box((13.8, 12.4, 7.8), (14.6, 13.2, 8.4), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  12. Broadsword form
# --------------------------------------------------------------------------- #

def build_mmu_broadsword():
    f_sil = _p_sil()
    f_gold = _p_gold()
    f_lea = _p_leather()

    def f_blade(p):
        p.fill(SIL)
        p.noise(4, 0.4)
        for x in range(4, p.w - 4, 7):
            p.rect(x, 0, x + 1, p.h, CHAR)
            p.rect(x + 1, 0, x + 2, p.h, CHAR_HI)
        p.rect(0, 0, 2, p.h, CHAR)
        p.rect(2, 0, 3, p.h, CHAR_HI)
        p.rect(p.w - 2, 0, p.w, p.h, SIL_HI)
        # gold rune dashes down the fuller
        for y in range(6, p.h - 4, 9):
            p.rect(p.w // 2 - 1, y, p.w // 2 + 1, y + 2, GOLD)

    def f_edge(p):
        p.fill(SIL_HI)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, '#ffffff')

    def f_tip(p):
        p.fill(SIL)
        p.noise(5, 0.4)
        p.rect(0, 0, p.w, 1, SIL_HI)
        p.rect(p.w - 2, 0, p.w, p.h, SIL_LO)

    def f_guard(p):
        p.fill('#2c303c')
        p.noise(5, 0.5)
        p.bevel('#4e5568', '#14161c', 1)
        p.border(GOLD, 1)
        p.rect(0, p.h // 2, p.w, p.h // 2 + 1, GOLD)

    it = ItemDef("mmu_broadsword")
    it.box((6.6, 0.2, 6.9), (9.4, 1.2, 9.1), mat=f_gold)
    it.box((7.0, 1.2, 7.2), (9.0, 6.2, 8.8), mat=f_lea)
    it.box((5.6, 6.2, 6.9), (10.4, 8.0, 9.1), mat=f_guard)
    it.box((4.2, 6.5, 7.1), (5.6, 7.3, 8.9), mat=f_guard,
           rotation={"origin": [5.6, 6.9, 8.0], "axis": "z", "angle": 22.5})
    it.box((10.4, 6.5, 7.1), (11.8, 7.3, 8.9), mat=f_guard,
           rotation={"origin": [10.4, 6.9, 8.0], "axis": "z", "angle": -22.5})
    it.box((5.4, 8.0, 7.4), (10.6, 20.4, 8.6),
           faces={"south": f_blade, "north": f_blade, "east": f_edge, "west": f_edge,
                  "up": f_tip, "down": f_guard})
    it.box((6.0, 20.4, 7.5), (10.0, 21.6, 8.5), mat=f_tip)
    it.box((6.8, 21.6, 7.6), (9.2, 22.6, 8.4), mat=f_tip)
    it.box((7.3, 6.6, 9.1), (8.7, 7.6, 9.6),
           mat=f_gem(AMB, '#fff4d0', AMB_EDGE, frame=GOLD_HI))
    f_w = _p_glow()
    it.box((12.4, 14.6, 7.9), (13.2, 15.4, 8.5), mat=f_w)
    it.box((3.2, 10.6, 7.9), (4.0, 11.4, 8.5), mat=f_w)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  13. Mechanical Box
# --------------------------------------------------------------------------- #

def build_mmu_mechanical_box():
    f_char = _p_char()
    f_sil = _p_sil()
    f_gold = _p_gold()

    def f_box(p):
        p.fill(CHAR)
        p.noise(6, 0.5)
        p.bevel(CHAR_HI, CHAR_LO, 1)
        # panel seams + rivets
        if p.w > p.h:
            p.rect(2, p.h // 2, p.w - 2, p.h // 2 + 1, CHAR_LO)
        else:
            p.rect(p.w // 2, 2, p.w // 2 + 1, p.h - 2, CHAR_LO)
        for x in range(5, p.w - 4, 9):
            p.px(x, 3, GOLD)
            p.px(x, p.h - 4, GOLD)

    def f_panel(p):
        p.fill(SIL)
        p.noise(5, 0.4)
        p.bevel(SIL_HI, SIL_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        # big gear
        circ_fill(p, cx - max(4, p.w // 5), cy, max(3.0, min(p.w, p.h) / 6.0), GOLD)
        circ_fill(p, cx - max(4, p.w // 5), cy, max(1.6, min(p.w, p.h) / 11.0), CHAR)
        for k in range(8):
            a = math.radians(k * 45)
            rr = max(3.6, min(p.w, p.h) / 6.0) + 1.2
            p.px(round(cx - max(4, p.w // 5) + rr * math.cos(a)),
                 round(cy + rr * math.sin(a)), GOLD_HI)
        # small gear
        circ_fill(p, cx + max(4, p.w // 5), cy + 2, max(2.4, min(p.w, p.h) / 8.0), CHAR_HI)
        circ_fill(p, cx + max(4, p.w // 5), cy + 2, 1.2, GOLD_HI)
        # corner bolts
        for (x, y) in ((3, 3), (p.w - 5, 3), (3, p.h - 5), (p.w - 5, p.h - 5)):
            p.rect(x, y, x + 2, y + 2, CHAR_LO)

    def f_latch(p):
        p.fill(GOLD)
        p.noise(5, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)

    it = ItemDef("mmu_mechanical_box")
    it.box((3.8, 3.0, 6.0), (12.2, 13.0, 10.0), mat=f_box)        # main case
    it.box((7.2, 13.0, 7.2), (7.8, 14.0, 8.8), mat=f_sil)          # handle posts
    it.box((8.2, 13.0, 7.2), (8.8, 14.0, 8.8), mat=f_sil)
    it.box((7.2, 14.0, 7.3), (8.8, 14.6, 8.7), mat=f_gold)         # handle bar
    it.box((5.0, 4.6, 10.0), (11.0, 11.4, 10.5), mat=f_panel)      # front panel
    # gold corner caps (front)
    for cx in (3.8, 11.0):
        for cy in (3.0, 11.8):
            it.box((cx, cy, 10.0), (cx + 1.2, cy + 1.2, 10.6), mat=f_latch)
    # side hinges
    it.box((3.4, 5.0, 7.6), (3.8, 6.4, 8.4), mat=f_sil)
    it.box((3.4, 9.6, 7.6), (3.8, 11.0, 8.4), mat=f_sil)
    # top latches
    it.box((4.6, 12.4, 7.4), (5.8, 13.0, 8.6), mat=f_latch)
    it.box((10.2, 12.4, 7.4), (11.4, 13.0, 8.6), mat=f_latch)
    # amber light slot on the panel
    f_w = _p_glow()
    it.box((6.4, 9.4, 10.5), (9.6, 10.2, 10.8), mat=f_w)
    return it.center_on(8.0, 8.0, None)
