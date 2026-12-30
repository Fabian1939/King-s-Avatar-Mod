"""
designs_windward.py — Windward Formation (Wei Chen / Warlock) silver gear:
  * Hood of Sins        (headwear)
  * Endless Sorrows     (cloak)
  * Soulful Short Boots (shoes)
Palette: deep indigo / violet cloth, silver filigree, ghostly cyan glow.
"""
from __future__ import annotations

import numpy as np

from mcgen import ItemDef, P, C, mix, shade
from paintlib import (f_solid, f_plate, f_cloth, f_leather, f_metal, f_grad,
                      f_glow, f_gem, compose, f_ascii, f_stripes, f_banded)

# --------------------------------------------------------------------------- #
#  palettes
# --------------------------------------------------------------------------- #
CLOTH_D   = "#281d45"
CLOTH_M   = "#3a2a63"
CLOTH_H   = "#584590"
CLOTH_L   = "#1b1332"
SILVER    = "#c8d1e2"
SILVER_HI = "#eef2fa"
SILVER_LO = "#8b95b2"
SILVER_D  = "#6b7492"
INNER     = "#0a0714"
EYE_EDGE  = "#8a5ce0"
EYE_MID   = "#c9a2ff"
EYE_CORE  = "#f6ecff"
GEM       = "#a678ff"
GEM_HI    = "#e2ccff"
GEM_LO    = "#5b34b8"
GHOST     = "#7fe6d8"   # ghostly cyan glow
GHOST_HI  = "#d8fff8"
GHOST_LO  = "#2e7f86"

D, M = -1, 0.0   # tiny helpers for readability (unused)


# --------------------------------------------------------------------------- #
#  painters
# --------------------------------------------------------------------------- #
p_cloth      = f_cloth(CLOTH_D, CLOTH_H, CLOTH_L)
p_cloth_mid  = f_cloth(CLOTH_M, CLOTH_H, CLOTH_L)
p_cloth_deep = f_cloth(CLOTH_L, CLOTH_M, "#120d22")
p_fold       = f_cloth("#463378", "#6652a6", CLOTH_M)
p_silver     = f_plate(SILVER, SILVER_HI, SILVER_LO, rivet=SILVER_D)
p_silver_pl  = f_metal(SILVER, SILVER_HI, SILVER_LO)
p_inner      = f_solid(INNER, grain=2)
p_eye_l      = f_glow(EYE_EDGE, EYE_MID, EYE_MID)
p_eye_r      = f_glow(EYE_EDGE, EYE_MID, EYE_MID)


# small rune glyphs (3x3)
RUNES = [
    ["S.S", ".S.", "S.S"],
    ["SSS", "S..", "S.S"],
    [".S.", "SSS", ".S."],
    ["S.S", "SSS", "S.S"],
    ["SS.", ".S.", ".SS"],
    ["S.S", "..S", "SS."],
    [".SS", "S..", "SS."],
    ["SSS", ".S.", "S.S"],
]


def rune_strip(p: P, glyphs, x0, y0, scale, color, gap=1):
    """draw a horizontal rune strip"""
    for i, g in enumerate(glyphs):
        p.stamp(g, {"S": color}, cx=x0 + i * (3 * scale + gap), cy=y0, scale=scale, align="explicit")


def rune_col(p: P, glyphs, x0, y0, scale, color, gap=1):
    for i, g in enumerate(glyphs):
        p.stamp(g, {"S": color}, cx=x0, cy=y0 + i * (3 * scale + gap), scale=scale, align="explicit")


# --------------------------------------------------------------------------- #
#  local painters
# --------------------------------------------------------------------------- #
def paint_inner(p: P):
    """near-black inside of the hood with a faint arcane glow at the bottom"""
    p.fill(INNER)
    p.noise(3, 0.4)
    h = p.h
    for y in range(int(h * 0.62), h):
        a = (y - h * 0.62) / max(1, h * 0.38) * 0.35
        p.a[y, :] = (C(INNER).astype(float) * (1 - a) + C("#33205e").astype(float) * a).astype(np.uint8)
    # tiny ghost motes
    for (fx, fy) in ((0.25, 0.72), (0.72, 0.80), (0.5, 0.90)):
        x, y = int(p.w * fx), int(p.h * fy)
        p.px(x, y, "#9a78d8")
        p.px(x + 1, y, "#5f4699")


def paint_hood_back(p: P):
    """big embroidered silver sigil on the back of the hood"""
    p_cloth(p)
    w, h = p.w, p.h
    cx = w // 2
    # vertical stem
    p.rect(cx - 1, int(h * 0.16), cx + 1, int(h * 0.66), SILVER_LO)
    p.rect(cx - 1, int(h * 0.16), cx, int(h * 0.66), SILVER)
    # large diamond
    dia = ["..S..", ".SSS.", "SSSSS", ".SSS.", "..S.."]
    p.stamp(dia, {"S": SILVER}, cx=cx, cy=int(h * 0.30), scale=max(1, w // 16))
    p.px(cx, int(h * 0.30), GEM)
    # crescent + tears at the bottom
    tears = ["SS.SS", ".SSS.", "..S..", "..S..", ".S.S."]
    p.stamp(tears, {"S": SILVER_LO}, cx=cx, cy=int(h * 0.72), scale=max(1, w // 18))
    rune_strip(p, [RUNES[2], RUNES[0], RUNES[6]], cx - 3 * 4 - 2, int(h * 0.88), 2, SILVER_D, gap=2)


def paint_hood_side(p: P):
    """cloth + stitched rune column near the face opening"""
    p_cloth(p)
    w, h = p.w, p.h
    x = int(w * 0.70)
    p.rect(x, int(h * 0.12), x + 2, int(h * 0.88), CLOTH_L)
    p.rect(x - 1, int(h * 0.12), x, int(h * 0.88), CLOTH_M)
    rune_col(p, [RUNES[1], RUNES[3], RUNES[2], RUNES[5]], x - 2, int(h * 0.14), 2, SILVER_LO, gap=3)


def paint_roof_top(p: P):
    """hood roof: lengthwise seams + thin silver edging"""
    p_cloth_mid(p)
    w, h = p.w, p.h
    for fx in (0.30, 0.50, 0.70):
        x = int(w * fx)
        p.rect(x, 2, x + 2, h - 2, CLOTH_H)
        p.rect(x, 2, x + 1, h - 2, mix(CLOTH_H, "#ffffff", 0.15))
    p.rect(2, 2, w - 2, 3, SILVER_LO)
    p.rect(2, h - 3, w - 2, h - 2, CLOTH_L)


def paint_brim(p: P):
    """silver rune band over the face opening"""
    p.fill(CLOTH_M)
    p.noise(6, 0.4)
    p.border(SILVER, 1)
    p.rect(1, 1, p.w - 1, 2, SILVER_HI)
    p.rect(1, p.h - 2, p.w - 1, p.h - 1, SILVER_LO)
    n = max(5, p.w // 7)
    scale = 2 if p.w >= 30 else 1
    strip_w = n * (3 * scale + 2) - 2
    x0 = (p.w - strip_w) // 2
    rune_strip(p, [RUNES[i % len(RUNES)] for i in range(n)], x0, max(2, (p.h - 3 * scale) // 2),
               scale, SILVER, gap=2)


def paint_shoulder(p: P):
    """shoulder drape: cloth with silver hem"""
    p_cloth(p)
    p.rect(0, p.h - 2, p.w, p.h, SILVER_LO)
    p.rect(0, p.h - 2, p.w, p.h - 1, SILVER)


def paint_eye(p: P):
    """sinister glowing slit (fills the small eye box face)"""
    p.fill(INNER)
    w, h = p.w, p.h
    p.rect(1, max(0, h // 3), w - 1, h - max(1, h // 4), EYE_EDGE)
    p.rect(1, max(1, h // 3), w - 2, h - max(1, h // 4) - 0, EYE_MID)
    p.rect(2, h // 2, max(3, w - 2), h // 2 + 1, EYE_CORE)


def paint_fold(p: P):
    p_fold(p)


def paint_tip(p: P):
    p.fill(CLOTH_L)
    p.noise(5, 0.5)
    p.rect(0, 0, p.w, 1, CLOTH_M)
    if p.h >= 6:
        p.rect(0, p.h // 2 - 1, p.w, p.h // 2 + 1, SILVER_LO)


# --------------------------------------------------------------------------- #
#  item
# --------------------------------------------------------------------------- #
def build_hood_of_sins() -> ItemDef:
    it = ItemDef("hood_of_sins")

    # --- back wall -------------------------------------------------------- #
    it.box((3.5, 3.0, 1.0), (12.5, 14.8, 2.4),
           faces={"north": paint_hood_back}, mat=p_cloth)

    # --- side walls ------------------------------------------------------- #
    it.box((3.5, 3.0, 2.4), (5.0, 14.8, 9.6),
           faces={"west": paint_hood_side}, mat=p_cloth)
    it.box((11.0, 3.0, 2.4), (12.5, 14.8, 9.6),
           faces={"east": paint_hood_side}, mat=p_cloth)

    # --- roof ------------------------------------------------------------- #
    it.box((3.5, 14.8, 1.0), (12.5, 16.6, 9.8),
           faces={"up": paint_roof_top}, mat=p_cloth_mid)
    # soft cloth folds across the crown
    it.box((3.8, 16.6, 3.2), (12.2, 17.1, 3.9),
           faces={"south": paint_fold, "north": paint_fold}, mat=p_fold)
    it.box((3.8, 16.6, 6.4), (12.2, 17.1, 7.1),
           faces={"south": paint_fold, "north": paint_fold}, mat=p_fold)
    # brow / visor band
    it.box((3.2, 13.7, 9.4), (12.8, 16.8, 10.9),
           faces={"south": paint_brim}, mat=p_cloth_mid)

    # --- silver piping framing the face opening --------------------------- #
    it.box((4.6, 3.4, 9.4), (5.8, 14.6, 10.5), mat=p_silver)
    it.box((10.2, 3.4, 9.4), (11.4, 14.6, 10.5), mat=p_silver)

    # --- dark inside + glowing eyes --------------------------------------- #
    it.box((5.2, 4.0, 6.8), (10.8, 14.0, 7.8),
           faces={"south": paint_inner}, mat=p_inner)
    it.box((6.2, 9.2, 7.8), (7.7, 10.7, 8.4),
           faces={"south": paint_eye}, mat=p_inner)
    it.box((8.3, 9.2, 7.8), (9.8, 10.7, 8.4),
           faces={"south": paint_eye}, mat=p_inner)

    # --- silver clasp with violet gem on the brow -------------------------- #
    it.box((7.4, 14.1, 10.9), (8.6, 15.7, 11.6),
           faces={"south": f_gem(GEM, GEM_HI, GEM_LO, frame=SILVER)}, mat=p_silver)

    # --- drooping pointed tail (backwards, -z), bent with element rotations  #
    # joints stay connected: every segment rotates around the centre of its
    # leading face, which coincides with the previous segment's far end.
    it.box((5.8, 15.8, -1.4), (10.2, 17.8, 2.4), mat=p_cloth_mid)
    it.box((6.4, 15.9, -4.8), (9.6, 17.7, -1.4), mat=p_cloth_mid,
           rotation={"origin": [8.0, 16.8, -1.4], "axis": "x", "angle": -22.5})
    it.box((7.0, 14.75, -7.34), (9.0, 16.25, -4.54), mat=p_cloth_mid,
           rotation={"origin": [8.0, 15.5, -4.54], "axis": "x", "angle": -45})
    it.box((7.4, 12.92, -8.32), (8.6, 14.12, -6.52),
           faces={"north": paint_tip}, mat=p_cloth_mid,
           rotation={"origin": [8.0, 13.52, -6.52], "axis": "x", "angle": -45})

    # --- shoulder drape ---------------------------------------------------- #
    it.box((2.5, 1.2, 2.4), (4.7, 5.0, 8.2),
           faces={"south": paint_shoulder}, mat=p_cloth)
    it.box((11.3, 1.2, 2.4), (13.5, 5.0, 8.2),
           faces={"south": paint_shoulder}, mat=p_cloth)
    it.box((4.7, 1.6, 1.0), (11.3, 3.6, 2.4), mat=p_cloth_deep)

    return it


# =========================================================================== #
#  ENDLESS SORROWS  — cloak (Windward Formation)
# =========================================================================== #

# weeping-eye emblem (S silver outline, E pale spirit light, T ghost tear)
EYE_ART = [
    "..SSSSSSSSS..",
    ".SS.......SS.",
    "SS...EEE...SS",
    "S...E...E...S",
    "S...E...E...S",
    "S....EEE....S",
    "SS....T....SS",
    ".SS...T...SS.",
    "..S...T...S..",
    ".....TTT.....",
]


def paint_cape_outer(p: P):
    """outer (back) side of the cloak: violet -> ghost teal gradient, eye sigil"""
    p.vgrad("#34245e", "#1b5a6c")
    p.noise(7, 0.45)
    w, h = p.w, p.h
    # vertical fold shading
    for fx in (0.14, 0.34, 0.60, 0.84):
        x = int(w * fx)
        p.a[:, max(0, x):min(w, x + 2)] = (p.a[:, max(0, x):min(w, x + 2)].astype(float) * 0.86).astype(np.uint8)
        p.a[:, min(w - 1, x + 2)] = (p.a[:, min(w - 1, x + 2)].astype(float) * 1.10).clip(0, 255).astype(np.uint8)
    # eye sigil
    scale = 2 if w >= 32 else 1
    p.stamp(EYE_ART, {"S": SILVER, "E": "#d5ecff", "T": GHOST}, cx=w // 2, cy=int(h * 0.30), scale=scale)
    # rune row near the hem
    n = max(3, w // 12)
    sc = 2 if w >= 34 else 1
    x0 = (w - (n * (3 * sc + 2) - 2)) // 2
    rune_strip(p, [RUNES[(i + 3) % len(RUNES)] for i in range(n)], x0, int(h * 0.78), sc, "#8fe2d8", gap=2)
    # hem shadow
    p.rect(0, h - 2, w, h, "#123642")
    p.rect(0, h - 3, w, h - 2, "#1d4d5c")


def paint_cape_inner(p: P):
    """inner lining (seen from the front, under the mantle)"""
    p.vgrad("#241a49", "#1d4757")
    p.noise(6, 0.45)
    w, h = p.w, p.h
    for fx in (0.22, 0.50, 0.78):
        x = int(w * fx)
        p.a[:, max(0, x):min(w, x + 1)] = (p.a[:, max(0, x):min(w, x + 1)].astype(float) * 0.85).astype(np.uint8)
    # faint silver thread tears
    for fx in (0.30, 0.50, 0.70):
        x = int(w * fx)
        p.rect(x, int(h * 0.52), x + 1, int(h * 0.58), SILVER_D)
        p.rect(x, int(h * 0.62), x + 1, int(h * 0.66), SILVER_D)
    p.rect(0, h - 2, w, h, "#12303c")


def paint_lapel(p: P):
    """front lapels of the mantle"""
    p_cloth(p)
    w, h = p.w, p.h
    p.rect(0, h - 3, w, h - 2, SILVER_LO)
    p.rect(0, h - 2, w, h, CLOTH_L)
    rune_strip(p, [RUNES[0], RUNES[2], RUNES[5]], 3, max(2, h // 5), 2, SILVER_D, gap=2)


def paint_collar(p: P):
    p_cloth_mid(p)
    w, h = p.w, p.h
    p.rect(0, 0, w, 2, CLOTH_L)
    p.rect(0, 1, w, 2, SILVER_LO)


def paint_hem_tooth(p: P):
    p.fill("#1b4d5e")
    p.noise(6, 0.6)
    w, h = p.w, p.h
    p.vgrad("#1f5668", "#143c48")
    p.rect(0, h - 2, w, h, SILVER_LO)
    p.rect(0, h - 2, w, h - 1, "#79cfc6")


p_wisp = f_glow(GHOST_LO, GHOST_HI, GHOST)


def build_endless_sorrows() -> ItemDef:
    it = ItemDef("endless_sorrows")

    # --- cape (behind the body, -z side) ----------------------------------- #
    it.box((2.8, 3.2, 1.2), (13.2, 13.6, 2.6),
           faces={"north": paint_cape_outer, "south": paint_cape_inner}, mat=p_cloth_mid)
    it.box((1.8, 4.2, 1.2), (2.8, 13.4, 3.8),
           faces={"north": paint_cape_outer, "south": paint_cape_inner}, mat=p_cloth_mid)
    it.box((13.2, 4.2, 1.2), (14.2, 13.4, 3.8),
           faces={"north": paint_cape_outer, "south": paint_cape_inner}, mat=p_cloth_mid)

    # tattered teeth of the hem
    teeth = [
        ((3.0, 0.9, 1.3), (4.6, 3.2, 2.5)),
        ((5.2, 1.7, 1.3), (6.4, 3.2, 2.5)),
        ((7.2, 0.5, 1.3), (8.8, 3.2, 2.5)),
        ((9.8, 1.4, 1.3), (11.0, 3.2, 2.5)),
        ((11.6, 0.8, 1.3), (12.9, 3.2, 2.5)),
    ]
    for fr, to in teeth:
        it.box(fr, to,
               faces={"north": paint_hem_tooth, "south": paint_hem_tooth},
               mat=paint_hem_tooth)

    # --- floating ghost wisps under the hem -------------------------------- #
    it.box((1.3, 0.4, 2.0), (2.2, 1.3, 2.9), mat=p_wisp)
    it.box((13.8, 0.7, 2.2), (14.6, 1.6, 3.0), mat=p_wisp)
    it.box((7.9, 0.1, 1.6), (8.8, 1.0, 2.5), mat=p_wisp)

    # --- mantle (shoulder capelet) ----------------------------------------- #
    # back top
    it.box((2.2, 13.4, 1.4), (13.8, 15.6, 4.6), mat=p_cloth_mid)
    # standing collar at the nape
    it.box((4.8, 15.4, 2.0), (11.2, 16.9, 4.0),
           faces={"north": paint_collar, "south": paint_collar, "up": paint_collar},
           mat=p_cloth_mid)
    # shoulders
    it.box((1.6, 12.6, 3.2), (4.8, 15.2, 7.0), mat=p_cloth_mid)
    it.box((11.2, 12.6, 3.2), (14.4, 15.2, 7.0), mat=p_cloth_mid)

    # front lapels (meet at the clasp)
    it.box((2.4, 12.2, 6.6), (7.2, 15.4, 8.0),
           faces={"south": paint_lapel, "up": paint_collar}, mat=p_cloth_mid)
    it.box((8.8, 12.2, 6.6), (13.6, 15.4, 8.0),
           faces={"south": paint_lapel, "up": paint_collar}, mat=p_cloth_mid)

    # silver clasp (sorrowful gem)
    it.box((7.2, 12.4, 8.0), (8.8, 14.4, 9.0),
           faces={"south": f_gem("#7f5bd6", "#e3d1ff", "#40238f", frame=SILVER)},
           mat=p_silver)
    # small silver tear-drops hanging from the clasp
    it.box((7.75, 11.5, 8.2), (8.25, 12.4, 8.7), mat=p_silver)

    return it


# =========================================================================== #
#  SOULFUL SHORT BOOTS — shoes (Windward Formation)
# =========================================================================== #
p_leather_dk = f_leather("#211d38", "#3b3560", "#131026")
p_sole       = f_solid("#100e1c", grain=4)
p_sole_top   = compose(f_solid("#100e1c", grain=4),
                       lambda p: (p.rect(0, 0, p.w, 1, "#221d3a")))
p_toe        = f_plate("#b9c2d6", "#e6ebf5", "#7c86a1", rivet="#6b7591")
p_boot_wisp  = f_glow(GHOST_LO, GHOST_HI, GHOST)


def paint_cuff(p: P):
    p.fill("#4a2f86")
    p.noise(6, 0.5)
    p.rect(0, 0, p.w, 1, "#7a5cc4")
    p.rect(0, p.h - 1, p.w, p.h, "#2b1a55")
    # tiny silver studs
    for x in range(3, p.w - 2, 6):
        p.rect(x, p.h // 2 - 1, x + 1, p.h // 2 + 1, SILVER_LO)


def paint_strap(p: P):
    p.fill("#3f2a78")
    p.noise(5, 0.5)
    p.rect(0, 0, p.w, 1, "#5a41a5")
    p.rect(0, p.h - 1, p.w, p.h, "#241547")


def paint_shaft(p: P):
    p_leather_dk(p)
    w, h = p.w, p.h
    # stitched centre seam with a little silver tear
    cx = w // 2
    p.rect(cx, 2, cx + 1, h - 3, "#4a4370")
    p.stamp(["..S..", ".SSS.", "SSSSS", ".SSS.", "..S.."], {"S": SILVER_LO}, cx=cx, cy=int(h * 0.42), scale=1)


def build_soulful_short_boots() -> ItemDef:
    it = ItemDef("soulful_short_boots")
    left = []

    # sole + heel
    left.append(it.box((1.8, 2.2, 4.0), (6.4, 3.0, 12.4), mat=p_sole))
    left.append(it.box((2.0, 1.4, 4.0), (6.2, 2.3, 5.8), mat=p_sole))

    # foot
    left.append(it.box((2.1, 3.0, 4.2), (6.1, 5.9, 11.9), mat=p_leather_dk))
    # heel counter
    left.append(it.box((2.3, 4.5, 4.1), (5.9, 6.3, 4.8), mat=p_leather_dk))
    # toe cap + upturned tip
    left.append(it.box((2.25, 3.1, 11.2), (5.95, 5.3, 12.15), mat=p_toe))
    left.append(it.box((3.3, 3.2, 12.15), (4.9, 4.6, 12.9), mat=p_toe))
    # little silver instep band
    left.append(it.box((2.05, 3.0, 9.7), (6.15, 6.05, 10.35),
                       faces={"up": paint_strap}, mat=paint_strap))

    # ankle shaft + cuff + strap
    left.append(it.box((2.5, 5.9, 5.6), (5.7, 8.7, 9.4),
                       faces={"south": paint_shaft}, mat=p_leather_dk))
    left.append(it.box((2.15, 8.5, 5.0), (6.05, 9.7, 9.9),
                       faces={"south": paint_cuff, "north": paint_cuff}, mat=paint_cuff))
    left.append(it.box((2.35, 6.6, 5.55), (5.85, 7.4, 9.45),
                       faces={"south": paint_strap}, mat=paint_strap))
    # buckle on the outer side
    left.append(it.box((1.5, 6.5, 7.0), (2.4, 7.6, 8.3), mat=p_silver))

    # soul wisps rising from the cuff
    left.append(it.box((3.3, 9.9, 6.6), (4.0, 10.6, 7.3), mat=p_boot_wisp))
    left.append(it.box((4.7, 10.5, 7.4), (5.2, 11.0, 7.9), mat=p_boot_wisp))

    for b in left:
        it.mirror_x(b)

    return it
