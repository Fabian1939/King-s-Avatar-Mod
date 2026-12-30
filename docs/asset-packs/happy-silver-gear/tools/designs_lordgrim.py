"""
designs_lordgrim.py — Lord Grim / Ye Xiu (Unspecialized) silver gear:
  * Ghost Spirit Armor   (chest)
  * Folding Cloud Boots  (shoes)
  * Continuous Thunder   (waist)
  * Dust Dawn            (cloak)
  * Shattered Divinity   (badge)
  * Hurricane Ring       (ring)
Palette (from the official Lord Grim art): olive/black tactical cloth,
crimson scarf, white-silver plates with red diamonds, gold trim.
"""
from __future__ import annotations

import math

import numpy as np

from mcgen import ItemDef, P, C, mix, shade
from paintlib import (f_solid, f_plate, f_cloth, f_leather, f_metal, f_grad,
                      f_glow, f_gem, compose, f_ascii, f_stripes, f_banded)

# --------------------------------------------------------------------------- #
#  palette
# --------------------------------------------------------------------------- #
SILVER    = "#d8dde6"
SILVER_HI = "#f4f7fd"
SILVER_LO = "#9aa5bd"
SILVER_D  = "#77819c"
GOLD      = "#d3a43f"
GOLD_HI   = "#f1cd72"
GOLD_LO   = "#8f6b24"
CRIMSON   = "#a3262f"
CRIMSON_HI = "#c8434a"
CRIMSON_LO = "#6f1a22"
OLIVE     = "#2f3527"
OLIVE_HI  = "#454d38"
OLIVE_LO  = "#1e2318"
STEEL     = "#4a5368"
STEEL_HI  = "#6a7490"
STEEL_LO  = "#333a4c"
LEATH     = "#4a372b"
LEATH_HI  = "#6b5140"
LEATH_LO  = "#2e2118"
STORM     = "#8fdcff"
STORM_HI  = "#eafaff"
STORM_LO  = "#3f7fb8"
NAVY      = "#232c45"
NAVY_HI   = "#3b4a6e"
NAVY_LO   = "#131a2c"

# cloud boots
CLOUD     = "#e9eef7"
CLOUD_HI  = "#ffffff"
CLOUD_LO  = "#a9b9d6"
SKY       = "#8fb8e8"
SKY_LO    = "#4f6f9f"
SLATE     = "#46587a"

# dust dawn cloak
DAWN_PLUM = "#5a3350"
DAWN_ROSE = "#a2506a"
DAWN_AMBER = "#e89a54"
DAWN_GOLD = "#f7cf8a"
DUST      = "#8a6a4f"

# --------------------------------------------------------------------------- #
#  common painters
# --------------------------------------------------------------------------- #
p_olive    = f_cloth(OLIVE, OLIVE_HI, OLIVE_LO)
p_crimson  = f_cloth(CRIMSON, CRIMSON_HI, CRIMSON_LO)
p_crimsond = f_cloth(CRIMSON_LO, CRIMSON, "#4a1017")
p_silver   = f_plate(SILVER, SILVER_HI, SILVER_LO, rivet=SILVER_D)
p_steel    = f_plate(STEEL, STEEL_HI, STEEL_LO, rivet="#262c3a")
p_leath    = f_leather(LEATH, LEATH_HI, LEATH_LO)
p_gold     = f_plate(GOLD, GOLD_HI, GOLD_LO, rivet=GOLD_LO)
p_cloud    = f_plate(CLOUD, CLOUD_HI, CLOUD_LO, rivet=None, grain=4)
p_sky      = f_plate(SKY, "#c9e2fa", SKY_LO, rivet=None, grain=5)
p_slate    = f_solid(SLATE, grain=5)

# Lord Grim's red diamond (gold rim, crimson core)
DIAMOND_BIG = [
    "....G....",
    "...GRG...",
    "..GRRRG..",
    ".GRRRRRG.",
    "GRRRRRRRG",
    ".GRRRRRG.",
    "..GRRRG..",
    "...GRG...",
    "....G....",
]
DIAMOND_SMALL = [
    "..G..",
    ".GRG.",
    "GRRRG",
    ".GRG.",
    "..G..",
]

# lightning bolt (6 x 7)
BOLT_ART = [
    "....CC",
    "...CC.",
    "..CC..",
    ".CCCC.",
    "...CC.",
    "..CC..",
    ".CC...",
]

# cloud swirl (5 x 5)
SWIRL_ART = [
    "..SSS",
    ".S...",
    "S.SS.",
    "S..S.",
    ".SS..",
]


# =========================================================================== #
#  1. GHOST SPIRIT ARMOR — chest
# =========================================================================== #
def paint_breastplate(p: P):
    p_silver(p)
    w, h = p.w, p.h
    p.rect(0, 0, w, 2, GOLD)
    p.rect(0, 0, w, 1, GOLD_HI)
    p.rect(0, h - 2, w, h, CRIMSON)
    p.rect(0, h - 2, w, h - 1, CRIMSON_HI)
    p.stamp(DIAMOND_BIG, {"G": GOLD, "R": CRIMSON}, cx=w // 2, cy=h // 2, scale=2)
    # glint on the diamond
    p.px(w // 2 - 2, h // 2 - 3, "#e86a70")


def paint_backplate(p: P):
    p_steel(p)
    w, h = p.w, p.h
    p.rect(0, 0, w, 2, GOLD)
    p.rect(0, 0, w, 1, GOLD_HI)
    p.rect(0, h - 2, w, h, GOLD_LO)
    p.stamp(DIAMOND_BIG, {"G": GOLD, "R": CRIMSON}, cx=w // 2, cy=h // 2, scale=2)


def paint_pauldron(p: P):
    p_silver(p)
    w, h = p.w, p.h
    p.stamp(DIAMOND_SMALL, {"G": GOLD, "R": CRIMSON}, cx=w // 2, cy=h // 2, scale=2)
    p.rect(0, h - 2, w, h, CRIMSON)
    p.rect(0, h - 2, w, h - 1, CRIMSON_HI)


def paint_belt_front(p: P):
    p_leath(p)
    w, h = p.w, p.h
    p.rect(0, 0, w, 1, GOLD)
    p.rect(0, h - 1, w, h, GOLD_LO)
    # silver buckle with red gem
    bw = 7
    x0 = w // 2 - bw // 2
    p.rect(x0, 1, x0 + bw, h - 1, SILVER)
    p.rect(x0, 1, x0 + bw, 2, SILVER_HI)
    p.rect(x0, h - 2, x0 + bw, h - 1, SILVER_LO)
    p.rect(x0 + 2, 2, x0 + bw - 2, h - 2, CRIMSON)
    p.rect(x0 + 3, 2, x0 + bw - 3, 3, CRIMSON_HI)


def paint_tasset(p: P):
    p_crimson(p)
    w, h = p.w, p.h
    p.rect(0, h - 3, w, h - 2, GOLD)
    p.rect(0, h - 2, w, h, CRIMSON_LO)
    p.rect(0, 0, w, 1, CRIMSON_HI)


def build_ghost_spirit_armor() -> ItemDef:
    it = ItemDef("ghost_spirit_armor")

    # --- core torso (olive cloth) ------------------------------------------ #
    it.box((4.2, 4.6, 3.6), (11.8, 13.0, 8.2), mat=p_olive)

    # --- breastplate -------------------------------------------------------- #
    it.box((3.8, 8.2, 7.8), (12.2, 13.6, 9.6),
           faces={"south": paint_breastplate}, mat=p_silver)

    # --- abdomen lames ------------------------------------------------------ #
    it.box((4.2, 6.4, 7.8), (11.8, 8.4, 9.3), mat=p_steel)
    it.box((4.0, 4.6, 7.8), (12.0, 6.6, 9.05), mat=p_steel)

    # --- backplate ---------------------------------------------------------- #
    it.box((4.0, 8.4, 2.8), (12.0, 13.4, 3.8),
           faces={"north": paint_backplate}, mat=p_steel)

    # --- waist belt --------------------------------------------------------- #
    it.box((3.8, 3.2, 3.4), (12.2, 4.8, 8.8),
           faces={"south": paint_belt_front}, mat=p_leath)

    # --- collar (crimson, high) -------------------------------------------- #
    it.box((5.4, 13.2, 4.4), (10.6, 15.2, 5.8), mat=p_crimson)
    it.box((5.4, 13.2, 5.8), (6.6, 14.6, 7.8), mat=p_crimson)
    it.box((9.4, 13.2, 5.8), (10.6, 14.6, 7.8), mat=p_crimson)
    it.box((6.4, 13.0, 8.6), (7.4, 14.6, 9.6), mat=p_crimson)
    it.box((8.6, 13.0, 8.6), (9.6, 14.6, 9.6), mat=p_crimson)

    # --- pauldrons (big, layered) ------------------------------------------ #
    for sx in (0, 1):
        def mx(x):
            return x if sx == 0 else 16 - x

        def bx(x1, y1, z1, x2, y2, z2, faces=None, mat=None):
            a, b = sorted((mx(x1), mx(x2)))
            return it.box((a, y1, z1), (b, y2, z2), faces=faces, mat=mat)

        bx(1.2, 11.8, 4.6, 4.6, 14.4, 8.8, faces={"south": paint_pauldron}, mat=p_silver)  # main
        bx(0.8, 11.0, 4.4, 4.8, 12.0, 9.0, mat=p_steel)                                    # lower lip
        bx(0.9, 10.3, 4.4, 4.8, 11.1, 9.0, mat=p_crimson)                                  # crimson under-rim
        bx(1.9, 14.4, 5.2, 4.3, 15.6, 8.4, mat=p_silver)                                   # top ridge
        bx(1.0, 12.6, 4.5, 1.5, 14.2, 8.7, mat=p_silver)                                   # outer edge plate

    # --- hip tassets (crimson, gold hem) ------------------------------------ #
    it.box((2.6, 1.0, 4.8), (4.5, 3.8, 8.4),
           faces={"south": paint_tasset}, mat=p_crimson)
    it.box((11.5, 1.0, 4.8), (13.4, 3.8, 8.4),
           faces={"south": paint_tasset}, mat=p_crimson)
    it.box((6.8, 1.2, 8.2), (9.2, 3.4, 9.1),
           faces={"south": paint_tasset}, mat=p_crimson)

    return it


# =========================================================================== #
#  2. FOLDING CLOUD BOOTS — shoes
# =========================================================================== #
def paint_cloud_cuff(p: P):
    p_cloud(p)
    w, h = p.w, p.h
    # spiral cloud curl
    p.stamp(SWIRL_ART, {"S": SKY}, cx=w // 2, cy=h // 2, scale=max(1, min(w // 8, h // 6)))
    # blue underside
    p.rect(0, h - 2, w, h, SKY_LO)
    p.rect(0, h - 2, w, h - 1, SKY)


def paint_cloud_shaft(p: P):
    p_cloud(p)
    w, h = p.w, p.h
    for fx in (0.3, 0.7):
        x = int(w * fx)
        p.rect(x, 1, x + 1, h - 1, CLOUD_LO)
    p.rect(0, h - 2, w, h, SKY_LO)


def paint_cloud_foot(p: P):
    p_cloud(p)
    w, h = p.w, p.h
    p.rect(0, h - 2, w, h, SKY)
    p.rect(0, h - 1, w, h, SKY_LO)


def paint_cloud_strap(p: P):
    p.fill(SKY)
    p.noise(5, 0.5)
    p.rect(0, 0, p.w, 1, "#c9e2fa")
    p.rect(0, p.h - 1, p.w, p.h, SKY_LO)


def paint_cloud_toe(p: P):
    p.fill(SKY)
    p.noise(5, 0.4)
    p.rect(0, 0, p.w, 1, "#d6ebff")
    p.rect(0, p.h - 3, p.w, p.h, GOLD)
    p.rect(0, p.h - 3, p.w, p.h - 2, GOLD_HI)
    p.rect(0, p.h - 1, p.w, p.h, GOLD_LO)


def build_folding_cloud_boots() -> ItemDef:
    it = ItemDef("folding_cloud_boots")
    left = []

    # sole
    left.append(it.box((1.8, 2.2, 4.0), (6.4, 3.0, 12.4), mat=p_slate))
    left.append(it.box((2.0, 1.4, 4.0), (6.2, 2.3, 5.8), mat=p_slate))

    # foot
    left.append(it.box((2.1, 3.0, 4.2), (6.1, 5.9, 11.9),
                       faces={"south": paint_cloud_foot}, mat=p_cloud))
    left.append(it.box((2.3, 4.5, 4.1), (5.9, 6.3, 4.8), mat=p_cloud))
    # toe cap + gold tip
    left.append(it.box((2.25, 3.1, 11.0), (5.95, 5.4, 12.15),
                       faces={"south": paint_cloud_toe}, mat=p_sky))
    left.append(it.box((3.5, 3.2, 12.15), (4.7, 4.2, 12.75), mat=p_gold))

    # ankle shaft
    left.append(it.box((2.5, 5.9, 5.6), (5.7, 8.4, 9.4),
                       faces={"south": paint_cloud_shaft}, mat=p_cloud))

    # rolled cloud cuff + puffs
    left.append(it.box((1.9, 8.2, 4.8), (6.3, 10.3, 9.9),
                       faces={"south": paint_cloud_cuff, "north": paint_cloud_cuff},
                       mat=p_cloud))
    left.append(it.box((1.1, 9.0, 5.4), (2.4, 11.0, 7.6), mat=p_cloud))   # outer puff
    left.append(it.box((2.6, 9.2, 3.8), (5.8, 11.2, 5.4), mat=p_cloud))   # back puff
    left.append(it.box((4.0, 9.9, 6.2), (6.4, 11.5, 8.6), mat=p_cloud))   # inner-top puff

    # strap + gold buckle
    left.append(it.box((2.35, 6.5, 5.55), (5.85, 7.3, 9.45),
                       faces={"south": paint_cloud_strap}, mat=paint_cloud_strap))
    left.append(it.box((1.55, 6.55, 7.1), (2.3, 7.35, 8.2), mat=p_gold))

    # little winglet on the outer ankle
    left.append(it.box((0.95, 7.5, 5.6), (1.55, 8.7, 7.4), mat=p_sky))

    for b in left:
        it.mirror_x(b)

    return it


# =========================================================================== #
#  3. CONTINUOUS THUNDER — waist
# =========================================================================== #
def paint_thunder_belt(p: P):
    p.fill(NAVY)
    p.noise(6, 0.5)
    w, h = p.w, p.h
    p.rect(0, 0, w, 2, GOLD)
    p.rect(0, 0, w, 1, GOLD_HI)
    p.rect(0, h - 2, w, h, GOLD_LO)
    p.rect(0, h - 2, w, h - 1, GOLD)


def paint_thunder_buckle(p: P):
    p.fill("#1b2438")
    p.noise(4, 0.5)
    p.border(GOLD, 1)
    w, h = p.w, p.h
    p.stamp(BOLT_ART, {"C": STORM}, cx=w // 2, cy=h // 2, scale=max(1, min(w // 7, h // 8)))
    p.px(w // 2 - 1, h // 2 - 2, STORM_HI)


def paint_thunder_tabard(p: P):
    p_crimson(p)
    w, h = p.w, p.h
    # central storm stripe + bolt
    p.rect(w // 2 - 5, 0, w // 2 + 5, h, CRIMSON_LO)
    sc = max(1, min(w // 6, h // 8))
    p.stamp(BOLT_ART, {"C": "#f2fbff"}, cx=w // 2, cy=int(h * 0.34), scale=sc)
    # chevrons near the bottom
    for y in range(int(h * 0.72), h - 3, 4):
        p.rect(w // 2 - 4, y, w // 2, y + 1, GOLD)
        p.rect(w // 2, y, w // 2 + 4, y + 1, GOLD)
    p.rect(0, h - 2, w, h, GOLD)
    p.rect(0, h - 1, w, h, GOLD_LO)


def paint_thunder_lame(p: P):
    p_steel(p)
    w, h = p.w, p.h
    p.rect(0, h - 2, w, h, GOLD)
    p.rect(0, h - 1, w, h, GOLD_LO)
    # small bolt at the centre
    p.stamp(BOLT_ART, {"C": STORM}, cx=w // 2, cy=h // 2 - 1, scale=1)


p_spark = f_glow(STORM_LO, STORM_HI, STORM)


def build_continuous_thunder() -> ItemDef:
    it = ItemDef("continuous_thunder")

    # --- belt band (four sides) ---------------------------------------------- #
    it.box((3.4, 9.8, 7.2), (12.6, 12.4, 8.8),
           faces={"south": paint_thunder_belt}, mat=paint_thunder_belt)
    it.box((2.4, 9.8, 4.0), (3.5, 12.4, 8.2), mat=paint_thunder_belt)
    it.box((12.5, 9.8, 4.0), (13.6, 12.4, 8.2), mat=paint_thunder_belt)
    it.box((3.4, 9.8, 3.0), (12.6, 12.4, 4.6), mat=paint_thunder_belt)

    # --- buckle with lightning glyph ----------------------------------------- #
    it.box((6.6, 9.4, 8.8), (9.4, 12.8, 9.6),
           faces={"south": paint_thunder_buckle}, mat=p_steel)

    # --- front tabard --------------------------------------------------------- #
    it.box((6.4, 3.4, 7.8), (9.6, 9.9, 9.0),
           faces={"south": paint_thunder_tabard}, mat=p_crimson)
    it.box((7.0, 2.4, 7.9), (8.0, 3.5, 8.9), mat=p_crimsond)
    it.box((8.2, 2.0, 7.9), (9.0, 3.5, 8.9), mat=p_crimsond)

    # --- side tassets (3 lames each) ------------------------------------------ #
    for sx in (0, 1):
        def mx(x):
            return x if sx == 0 else 16 - x
        lames = [
            ((2.0, 7.4, 5.6), (4.6, 9.9, 7.8)),
            ((1.8, 4.6, 5.5), (4.4, 7.6, 7.7)),
            ((1.9, 2.2, 5.4), (4.2, 4.8, 7.5)),
        ]
        for fr, to in lames:
            x1, x2 = sorted((mx(fr[0]), mx(to[0])))
            it.box((x1, fr[1], fr[2]), (x2, to[1], to[2]),
                   faces={"south": paint_thunder_lame}, mat=p_steel)

    # --- back tasset ------------------------------------------------------------ #
    it.box((5.6, 4.4, 2.8), (10.4, 9.9, 4.0),
           faces={"north": paint_thunder_tabard}, mat=p_crimson)

    # --- sparks ------------------------------------------------------------------ #
    it.box((12.2, 5.8, 7.8), (12.9, 6.5, 8.5), mat=p_spark)
    it.box((2.6, 5.0, 8.0), (3.2, 5.6, 8.6), mat=p_spark)
    it.box((13.8, 7.6, 6.6), (14.4, 8.2, 7.2), mat=p_spark)

    return it


# =========================================================================== #
#  4. DUST DAWN — cloak
# =========================================================================== #
def paint_dust_dawn_back(p: P):
    """gradient plum -> amber, rising sun emblem, dust strata"""
    p.vgrad("#4f2f4e", "#e89a54")
    p.noise(6, 0.45)
    w, h = p.w, p.h
    # fold shading
    for fx in (0.16, 0.38, 0.62, 0.84):
        x = int(w * fx)
        p.a[:, max(0, x):min(w, x + 2)] = (p.a[:, max(0, x):min(w, x + 2)].astype(float) * 0.86).astype(np.uint8)

    # --- rising sun ---
    cx, cy = w // 2, int(h * 0.44)
    r = max(4, w // 7)
    for k in range(8):
        ang = k * math.pi / 4 + math.pi / 8
        for rr in range(r + 2, r + 5):
            x = int(round(cx + rr * math.cos(ang)))
            y = int(round(cy + rr * math.sin(ang) * 0.95))
            if 0 <= x < w and 0 <= y < h:
                p.px(x, y, DAWN_GOLD)
    for dy in range(-r, 1):
        half = int(math.sqrt(max(0.0, r * r - dy * dy)))
        p.rect(cx - half, cy + dy, cx + half + 1, cy + dy + 1, DAWN_GOLD)
    p.rect(cx - r + 2, cy - r + 3, cx - r + 5, cy - r + 5, "#fff0c8")  # glint

    # horizon + dust strata
    p.rect(0, cy + 1, w, cy + 2, "#5a3038")
    for i, fy in enumerate((0.62, 0.74, 0.86)):
        y = int(h * fy)
        x0 = int(w * (0.05 + 0.09 * i))
        x1 = int(w * (0.46 + 0.18 * i))
        p.rect(x0, y, x1, y + 1, DUST)
        p.rect(x0 + 4, y - 1, x0 + 11, y, mix(DUST, DAWN_GOLD, 0.35))
        p.px(x1 + 1, y, DAWN_GOLD)
        p.px(x1 + 3, y, DAWN_GOLD)
    p.rect(0, h - 2, w, h, "#4a2c30")
    p.rect(0, h - 3, w, h - 2, "#7a4a3a")


def paint_dust_dawn_inner(p: P):
    p.vgrad("#3a2440", "#8a5340")
    p.noise(5, 0.45)
    w, h = p.w, p.h
    for fx in (0.25, 0.5, 0.75):
        x = int(w * fx)
        p.rect(x, 2, x + 1, h - 2, "#2c1a30")
    p.rect(0, h - 2, w, h, "#3a2028")


def paint_dust_drape(p: P):
    """shoulder drape of the half-cape"""
    p.vgrad("#a2506a", "#e89a54")
    p.noise(6, 0.5)
    w, h = p.w, p.h
    x = int(w * 0.55)
    p.a[:, x:x + 1] = (p.a[:, x:x + 1].astype(float) * 0.85).astype(np.uint8)
    p.rect(0, h - 2, w, h, GOLD)
    p.rect(0, h - 1, w, h, GOLD_LO)
    p.rect(0, 0, w, 1, DAWN_GOLD)


def paint_dust_lapel(p: P):
    p.fill("#b5624a")
    p.noise(6, 0.5)
    w, h = p.w, p.h
    p.rect(0, h - 3, w, h - 2, GOLD)
    p.rect(0, h - 2, w, h, "#7c4030")
    p.rect(0, 0, w, 1, "#e0a077")
    # sun studs
    for x in range(4, w - 3, 9):
        p.rect(x, h // 2 - 1, x + 2, h // 2 + 1, DAWN_GOLD)


def paint_dust_collar(p: P):
    p.fill("#8a4a44")
    p.noise(6, 0.5)
    p.rect(0, 0, p.w, 2, DAWN_GOLD)
    p.rect(0, 0, p.w, 1, "#f7e3b0")


def paint_dust_tooth(p: P):
    p.vgrad("#e89a54", "#a35a3c")
    p.noise(6, 0.5)
    p.rect(0, p.h - 2, p.w, p.h, "#5a3028")
    p.rect(0, p.h - 2, p.w, p.h - 1, DAWN_GOLD)


p_dust_mid = f_cloth("#5a3350", "#8a5a72", "#3a2038")
p_dust_mote = f_glow("#a87a3c", "#ffe6a8", "#e8bd6a")


def build_dust_dawn() -> ItemDef:
    it = ItemDef("dust_dawn")

    # --- main cape ----------------------------------------------------------- #
    it.box((2.8, 3.4, 1.6), (13.2, 13.6, 3.0),
           faces={"north": paint_dust_dawn_back, "south": paint_dust_dawn_inner}, mat=p_dust_mid)
    # side wraps
    it.box((1.9, 5.0, 1.6), (2.9, 13.2, 3.4),
           faces={"north": paint_dust_dawn_back, "south": paint_dust_dawn_inner}, mat=p_dust_mid)
    it.box((13.1, 5.0, 1.6), (14.1, 13.2, 3.4),
           faces={"north": paint_dust_dawn_back, "south": paint_dust_dawn_inner}, mat=p_dust_mid)

    # tattered hem
    teeth = [
        ((3.0, 0.8, 1.7), (4.6, 3.4, 2.9)),
        ((5.6, 1.6, 1.7), (6.8, 3.4, 2.9)),
        ((7.6, 0.5, 1.7), (9.2, 3.4, 2.9)),
        ((10.2, 1.4, 1.7), (11.4, 3.4, 2.9)),
        ((12.0, 0.9, 1.7), (13.2, 3.4, 2.9)),
    ]
    for fr, to in teeth:
        it.box(fr, to, faces={"north": paint_dust_tooth, "south": paint_dust_tooth},
               mat=paint_dust_tooth)

    # --- asymmetric half-cape over the left shoulder -------------------------- #
    it.box((1.8, 5.4, 3.0), (4.1, 13.2, 5.2),
           faces={"south": paint_dust_drape, "west": paint_dust_drape,
                  "north": paint_dust_drape},
           mat=p_dust_mid)
    # right shoulder cap (shorter)
    it.box((12.3, 9.8, 3.0), (14.1, 13.2, 5.2),
           faces={"south": paint_dust_drape, "east": paint_dust_drape},
           mat=p_dust_mid)

    # --- mantle: back band, shoulders, standing collar ------------------------- #
    it.box((2.4, 13.4, 2.4), (13.6, 15.2, 5.0), mat=paint_dust_collar)
    it.box((1.6, 12.4, 3.6), (4.4, 14.8, 6.4),
           faces={"south": paint_dust_lapel}, mat=paint_dust_lapel)
    it.box((11.6, 12.4, 3.6), (14.4, 14.8, 6.4),
           faces={"south": paint_dust_lapel}, mat=paint_dust_lapel)
    it.box((5.6, 15.0, 2.2), (10.4, 16.8, 4.0), mat=paint_dust_collar)

    # --- front lapels ------------------------------------------------------------- #
    it.box((2.8, 12.4, 6.2), (7.2, 15.2, 7.8),
           faces={"south": paint_dust_lapel}, mat=paint_dust_lapel)
    it.box((8.8, 12.4, 6.2), (13.2, 15.2, 7.8),
           faces={"south": paint_dust_lapel}, mat=paint_dust_lapel)

    # --- gold sun clasp ---------------------------------------------------------- #
    it.box((7.2, 12.4, 7.8), (8.8, 14.0, 8.8),
           faces={"south": f_gem("#f2b25c", "#fff0c8", "#a35a1c", frame=GOLD)}, mat=p_gold)

    # --- dust motes --------------------------------------------------------------- #
    it.box((2.0, 0.9, 3.3), (2.6, 1.5, 3.9), mat=p_dust_mote)
    it.box((13.5, 1.4, 2.4), (14.0, 1.9, 2.9), mat=p_dust_mote)
    it.box((6.2, 0.4, 3.4), (6.7, 0.9, 3.9), mat=p_dust_mote)

    return it


# =========================================================================== #
#  5. SHATTERED DIVINITY — badge
# =========================================================================== #
STAR_ART = [
    "......S......",
    "......S......",
    ".....SSS.....",
    ".....SSS.....",
    "..S..SSS..S..",
    "...S.SSS.S...",
    "SSSSSSSSSSSSS",
    "...S.SSS.S...",
    "..S..SSS..S..",
    ".....SSS.....",
    ".....SSS.....",
    "......S......",
    "......S......",
]


def paint_badge_face(p: P):
    """entire medallion face: gold rim, silver disc, engraved ring, gold star, crack"""
    w, h = p.w, p.h
    cx, cy = w // 2, h // 2

    # gold plate
    p.fill(GOLD)
    p.noise(4, 0.5)
    p.bevel(GOLD_HI, GOLD_LO)

    # silver disc with a darker outer ring for depth
    r = min(w, h) // 2 - 2
    for dy in range(-r - 1, r + 2):
        half = int(math.sqrt(max(0.0, (r + 1) ** 2 - dy * dy)))
        p.rect(cx - half, cy + dy, cx + half + 1, cy + dy + 1, SILVER_D)
    for dy in range(-r, r + 1):
        half = int(math.sqrt(max(0.0, r * r - dy * dy)))
        p.rect(cx - half, cy + dy, cx + half + 1, cy + dy + 1, SILVER)

    # engraved inner ring
    rr = r - 3
    for k in range(90):
        a = k * math.pi * 2 / 90
        p.px(int(round(cx + rr * math.cos(a))), int(round(cy + rr * math.sin(a))), SILVER_LO)
    # rim notches
    for k in range(8):
        a = k * math.pi / 4 + math.pi / 8
        for d in range(r - 3, r):
            p.px(int(round(cx + d * math.cos(a))), int(round(cy + d * math.sin(a))), SILVER_LO)

    # gold four-pointed star with a drop shadow
    p.stamp(STAR_ART, {"S": SILVER_D}, cx=cx + 1, cy=cy + 1, scale=1)
    p.stamp(STAR_ART, {"S": GOLD_HI}, cx=cx, cy=cy, scale=1)

    # break-away notch at the upper-right rim (where the fragment broke off)
    p.rect(cx + 4, cy - 10, cx + 8, cy - 5, "#22263c")
    p.rect(cx + 8, cy - 8, cx + 10, cy - 5, "#22263c")
    p.rect(cx + 5, cy - 5, cx + 8, cy - 4, GOLD_LO)

    # jagged crack from the star to the lower-left rim
    crack = [(-1, 3), (1, 5), (-2, 7), (-1, 9), (-4, 11), (-3, 13), (-6, 15)]
    for i in range(len(crack) - 1):
        x0, y0 = cx + crack[i][0], cy + crack[i][1]
        x1, y1 = cx + crack[i + 1][0], cy + crack[i + 1][1]
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for t in range(steps + 1):
            x = int(round(x0 + (x1 - x0) * t / steps))
            y = int(round(y0 + (y1 - y0) * t / steps))
            p.px(x, y, "#39415f")


def paint_loop(p: P):
    p.fill(GOLD)
    p.noise(3, 0.5)
    p.bevel(GOLD_HI, GOLD_LO)
    p.rect(2, 2, p.w - 2, p.h - 2, "#5a3f16")


def build_shattered_divinity() -> ItemDef:
    it = ItemDef("shattered_divinity")

    # --- main medallion (single decorated face) -------------------------------- #
    it.box((4.8, 4.4, 7.4), (11.2, 11.8, 8.9),
           faces={"south": paint_badge_face}, mat=p_gold)

    # --- raised centre gem -------------------------------------------------------- #
    it.box((7.3, 7.3, 8.9), (8.7, 8.7, 9.3),
           faces={"south": f_gem("#9fd8ff", "#ffffff", "#4a7fc0", frame=GOLD)}, mat=p_gold)

    # --- broken off star fragment, tilted ------------------------------------------ #
    it.box((9.2, 9.4, 8.9), (10.3, 10.5, 9.15),
           rotation={"origin": [9.2, 9.4, 9.0], "axis": "z", "angle": 22.5},
           mat=f_plate("#fff3cf", "#fffbea", "#c9a55a", rivet=None))

    # --- floating shards ------------------------------------------------------------ #
    it.box((11.9, 12.2, 8.0), (12.7, 13.0, 8.6), mat=p_gold)
    it.box((12.9, 10.6, 8.1), (13.5, 11.2, 8.6), mat=p_silver)
    it.box((10.9, 13.6, 8.1), (11.4, 14.1, 8.6), mat=p_gold)
    it.box((13.5, 12.4, 8.0), (13.9, 12.8, 8.4), mat=p_silver)

    # --- loop + ribbon ----------------------------------------------------------------- #
    it.box((7.4, 12.2, 7.6), (8.6, 13.4, 8.4),
           faces={"south": paint_loop}, mat=p_gold)
    it.box((6.0, 12.0, 7.0), (7.2, 14.6, 7.5), mat=p_crimson)
    it.box((8.8, 12.0, 7.0), (10.0, 14.6, 7.5), mat=p_crimson)

    return it


# =========================================================================== #
#  6. HURRICANE RING — ring
# =========================================================================== #
RING_GLYPHS = [
    [".S.", "SSS", ".S."],
    ["S.S", ".S.", "S.S"],
    ["SS.", ".S.", ".SS"],
    ["S..", ".S.", "..S"],
]


def paint_ring_band(p: P):
    p_silver(p)
    w, h = p.w, p.h
    if w >= 14:
        n = max(2, w // 11)
        sc = 2 if h >= 8 else 1
        x0 = (w - (n * (3 * sc + 2) - 2)) // 2
        for i in range(n):
            p.stamp(RING_GLYPHS[i % len(RING_GLYPHS)], {"S": "#7fb6d8"},
                    cx=x0 + i * (3 * sc + 2), cy=(h - 3 * sc) // 2, scale=sc, align="explicit")


def paint_ring_swirl(p: P):
    p.fill("#cdeef4")
    p.noise(5, 0.4)
    w, h = p.w, p.h
    p.rect(0, 0, w, 1, "#f2fdff")
    p.rect(0, h - 1, w, h, "#6fb8cf")


p_hurr_glow = f_glow("#3f97b8", "#eaffff", "#9fe6f2")
p_hurr_eye = f_gem("#5fc3dc", "#ffffff", "#2a6d8a", frame="#cdeef4")


def build_hurricane_ring() -> ItemDef:
    it = ItemDef("hurricane_ring")

    # --- band (octagonal loop, hole along z) ------------------------------------ #
    it.box((3.4, 9.8, 5.6), (12.6, 12.4, 9.2),
           faces={"south": paint_ring_band}, mat=p_silver)     # top bar
    it.box((3.4, 2.6, 5.6), (12.6, 5.2, 9.2), mat=p_silver)    # bottom bar
    it.box((3.4, 5.2, 5.6), (6.0, 9.8, 9.2), mat=p_silver)     # left bar
    it.box((10.0, 5.2, 5.6), (12.6, 9.8, 9.2), mat=p_silver)   # right bar
    # corner bevels
    it.box((3.0, 11.8, 5.7), (4.4, 12.9, 9.1), mat=p_silver)
    it.box((11.6, 11.8, 5.7), (13.0, 12.9, 9.1), mat=p_silver)
    it.box((3.0, 2.1, 5.7), (4.4, 3.2, 9.1), mat=p_silver)
    it.box((11.6, 2.1, 5.7), (13.0, 3.2, 9.1), mat=p_silver)

    # --- aqua gem on the band ------------------------------------------------------ #
    it.box((7.2, 9.9, 9.2), (8.8, 11.5, 9.75),
           faces={"south": f_gem("#5fc3dc", "#ffffff", "#2a6d8a", frame=SILVER)}, mat=p_silver)

    # --- hurricane spiral crest on top ------------------------------------------------ #
    sw = {"south": paint_ring_swirl}
    it.box((5.6, 14.5, 6.8), (11.7, 15.4, 8.0), faces=sw, mat=paint_ring_swirl)   # top arm
    it.box((10.8, 12.1, 6.8), (11.7, 14.5, 8.0), faces=sw, mat=paint_ring_swirl)  # right arm
    it.box((6.6, 12.1, 6.8), (10.8, 13.0, 8.0), faces=sw, mat=paint_ring_swirl)   # bottom arm
    it.box((6.6, 13.0, 6.8), (7.5, 14.0, 8.0), faces=sw, mat=paint_ring_swirl)    # inner curl
    it.box((4.4, 13.6, 6.8), (5.6, 14.5, 8.0), faces=sw, mat=paint_ring_swirl)    # tail
    # storm eye
    it.box((7.9, 13.2, 8.0), (9.5, 14.3, 8.6),
           faces={"south": p_hurr_eye}, mat=p_silver)

    # --- wind wisps ------------------------------------------------------------------ #
    it.box((1.7, 8.4, 7.0), (2.5, 9.2, 7.8), mat=p_hurr_glow)
    it.box((13.5, 5.8, 7.0), (14.2, 6.5, 7.7), mat=p_hurr_glow)

    return it
