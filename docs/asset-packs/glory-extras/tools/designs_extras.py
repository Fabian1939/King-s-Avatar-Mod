"""designs_extras.py — Glory extras: account card, 4 ammo types, mechanic's table.

5 item models (character_card, *_ammo) + 1 block model (mechanics_table,
16x16x16 block space, front = north).
"""
from __future__ import annotations

import math

from mcgen import ItemDef, P, C, mix, shade
from paintlib import (f_solid, f_plate, f_cloth, f_leather, f_metal, f_grad,
                      f_glow, f_gem, compose)

# --------------------------------------------------------------------------- #
#  3x5 pixel font (small caps + digits)
# --------------------------------------------------------------------------- #

_FONT = {
    "G": ["111", "100", "101", "100", "111"],
    "L": ["100", "100", "100", "100", "111"],
    "O": ["111", "101", "101", "101", "111"],
    "R": ["110", "101", "110", "101", "101"],
    "Y": ["101", "101", "010", "010", "010"],
    "A": ["010", "101", "111", "101", "101"],
    "C": ["111", "100", "100", "100", "111"],
    "U": ["101", "101", "101", "101", "111"],
    "N": ["101", "111", "111", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "I": ["111", "010", "010", "010", "111"],
    "D": ["110", "101", "101", "101", "110"],
    "F": ["111", "100", "110", "100", "100"],
    "E": ["111", "100", "110", "100", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "0": ["111", "101", "101", "101", "111"],
    "1": ["010", "110", "010", "010", "111"],
    "2": ["111", "001", "111", "100", "111"],
    "3": ["111", "001", "111", "001", "111"],
    "4": ["101", "101", "111", "001", "001"],
    "5": ["111", "100", "111", "001", "111"],
    "6": ["111", "100", "111", "101", "111"],
    "7": ["111", "001", "001", "010", "010"],
    "8": ["111", "101", "111", "101", "111"],
    "9": ["111", "101", "111", "001", "111"],
    " ": ["000", "000", "000", "000", "000"],
}


def pix_text(p, x0, y0, text, col, scale=1, sp=1):
    """draw a 3x5 pixel-font string; returns x after the last glyph"""
    x = x0
    for ch in text:
        g = _FONT.get(ch.upper())
        if g is None:
            x += 3 * scale + sp
            continue
        for r, row in enumerate(g):
            for c, bit in enumerate(row):
                if bit == "1":
                    p.rect(x + c * scale, y0 + r * scale, x + (c + 1) * scale, y0 + (r + 1) * scale, col)
        x += 3 * scale + sp
    return x


def pix_text_w(text, scale=1, sp=1):
    return len(text) * (3 * scale + sp) - sp


def circ_fill(p, cx, cy, r, col):
    """filled disc on a face canvas (centre in px, radius in px)"""
    x0, x1 = max(0, int(cx - r - 1)), min(p.w, int(cx + r + 2))
    y0, y1 = max(0, int(cy - r - 1)), min(p.h, int(cy + r + 2))
    r2 = r * r
    for y in range(y0, y1):
        for x in range(x0, x1):
            if (x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2 <= r2:
                p.px(x, y, col)


# --------------------------------------------------------------------------- #
#  1. Glory account card
# --------------------------------------------------------------------------- #

def build_character_card():
    SIL = "#c8cfda"; SIL_HI = "#f2f5fa"; SIL_LO = "#7f8798"
    CY = "#7fe6d8"; CY_HI = "#e6fffb"
    GOLD = "#c9a13f"; GOLD_HI = "#ecd27c"; GOLD_LO = "#7a5c1c"
    NAVY = "#141c3c"

    def f_face(p):
        p.vgrad("#2a3f8c", "#3a2a80")
        p.noise(4, 0.35)
        p.border(SIL, 1)
        p.rect(1, 1, p.w - 1, 2, CY)
        # GLORY logotype
        x0 = (p.w - pix_text_w("GLORY")) // 2
        pix_text(p, x0, 4, "GLORY", "#ffffff")
        p.rect(3, 10, p.w - 3, 11, CY)
        # crossed blades glyph (right of the chip)
        for k in range(6):
            p.px(15 + k, 14 + k, SIL_HI); p.px(16 + k, 14 + k, SIL_HI)
            p.px(23 - k, 14 + k, SIL_HI); p.px(22 - k, 14 + k, SIL_HI)
        # signature line
        p.rect(3, 22, p.w - 4, 23, "#9fb2e8")
        # ID panel
        p.rect(3, 25, p.w - 3, 34, "#16204e")
        p.rect(3, 25, p.w - 3, 26, "#3c508f")
        p.rect(3, 33, p.w - 3, 34, "#3c508f")
        pix_text(p, 5, 27, "ID", CY)
        pix_text(p, 14, 27, "07", "#c8d4f4")
        # barcode
        for x in range(3, p.w - 3, 2):
            if (x // 2) % 3 != 0:
                p.rect(x, 36, x + 1, 42, "#dfe8f6")

    def f_back(p):
        p.fill(NAVY)
        p.noise(4, 0.4)
        p.border(SIL, 1)
        pix_text(p, (p.w - pix_text_w("ACCOUNT")) // 2, 4, "ACCOUNT", "#9fb2e8")
        cx, cy = p.w // 2, p.h // 2 + 2
        circ_fill(p, cx, cy, 10.0, CY)
        circ_fill(p, cx, cy, 8.2, NAVY)
        pix_text(p, cx - 3, cy - 5, "G", CY_HI, scale=2)
        pix_text(p, (p.w - pix_text_w("G001")) // 2, p.h - 10, "G001", CY)

    def f_edge(p):
        p.fill("#1a2450")
        p.noise(4, 0.3)
        p.rect(0, p.h // 2 - 1, p.w, p.h // 2 + 1, CY)

    def f_chip(p):
        p.fill(GOLD)
        p.noise(4, 0.4)
        p.bevel(GOLD_HI, GOLD_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        p.rect(cx - 2, cy - 2, cx + 2, cy + 2, GOLD_HI)
        p.rect(cx - 1, cy - 1, cx + 1, cy + 1, GOLD_LO)
        for k in (-4, 3):
            p.px(cx + k, cy - 3, GOLD_LO)
            p.px(cx + k, cy + 3, GOLD_LO)

    it = ItemDef("character_card")
    it.box((4.2, 2.4, 7.35), (11.8, 13.6, 8.65),
           faces={"south": f_face, "north": f_back, "east": f_edge, "west": f_edge,
                  "up": f_edge, "down": f_edge})
    it.box((4.9, 13.6, 7.45), (11.1, 14.2, 8.55), mat=f_edge)
    it.box((4.9, 1.8, 7.45), (11.1, 2.4, 8.55), mat=f_edge)
    it.box((5.0, 8.6, 8.65), (6.8, 10.4, 8.95), mat=f_chip)
    f_m = f_glow("#2a8ca0", CY_HI)
    it.box((3.5, 11.9, 7.75), (4.45, 12.7, 8.25), mat=f_m)
    it.box((11.55, 11.9, 7.75), (12.5, 12.7, 8.25), mat=f_m)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  cartridge painters
# --------------------------------------------------------------------------- #

def _bullet(tip="#c47a4a", tip_hi="#e8a878", case="#c9a13f", case_hi="#ecd27c",
            case_lo="#7a5c1c", tip_frac=0.38):
    def f(p):
        p.fill(case)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, case_hi)
        p.rect(p.w - 1, 0, p.w, p.h, case_lo)
        th = max(2, int(round(p.h * tip_frac)))
        p.rect(0, 0, p.w, th, tip)
        p.rect(1, 0, max(2, p.w - 1), max(1, th - 1), tip_hi)
    return f


# --------------------------------------------------------------------------- #
#  2. Pistol ammo
# --------------------------------------------------------------------------- #

def build_pistol_ammo():
    BOX = "#3a4454"; BOX_HI = "#5e6a7e"; BOX_LO = "#1c2128"
    AMB = "#e8a23c"; AMB_HI = "#ffc46a"; AMB_LO = "#8a5a14"
    f_box = f_metal(BOX, BOX_HI, BOX_LO)

    def f_front(p):
        f_box(p)
        p.rect(1, 2, p.w - 1, p.h - 2, AMB)
        p.rect(1, 2, p.w - 1, 3, AMB_HI)
        p.rect(1, p.h - 3, p.w - 1, p.h - 2, AMB_LO)
        pix_text(p, (p.w - pix_text_w("9MM")) // 2, 3, "9MM", "#2a1c08")
        for k in range(3):
            x = 4 + k * 5
            p.rect(x, 9, x + 2, 12, "#2a1c08")
            p.px(x + 1, 8, "#5c3a10")

    def f_side(p):
        f_box(p)
        p.rect(0, p.h // 2 - 1, p.w, p.h // 2 + 1, AMB)

    def f_top(p):
        f_box(p)
        p.border(BOX_LO, 1)
        for k in range(4):
            cx = int(round(3.1 + 4.6 * k))
            circ_fill(p, cx, 6, 1.6, "#141a22")
            circ_fill(p, cx, 6, 1.0, AMB_LO)

    it = ItemDef("pistol_ammo")
    it.box((5.4, 3.0, 6.4), (10.6, 6.4, 9.6),
           faces={"south": f_front, "north": f_side, "east": f_side, "west": f_side,
                  "up": f_top, "down": f_box})
    f_b = _bullet()
    for k in range(4):
        x = 5.7 + 1.15 * k
        it.box((x, 6.4, 7.5), (x + 0.95, 8.0, 8.45), mat=f_b)
    it.box((11.4, 3.0, 7.4), (12.35, 4.6, 8.35), mat=f_b)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  3. Rifle ammo
# --------------------------------------------------------------------------- #

def build_rifle_ammo():
    BOX = "#2f4a52"; BOX_HI = "#4f7a82"; BOX_LO = "#16262a"
    TEAL = "#3fa8c8"; TEAL_HI = "#7fd8ee"; TEAL_LO = "#1c5c74"
    STEEL_TIP = "#8a94a8"; STEEL_TIP_HI = "#c8d0de"
    f_box = f_metal(BOX, BOX_HI, BOX_LO)

    def f_front(p):
        f_box(p)
        p.rect(1, 2, p.w - 1, p.h - 2, TEAL)
        p.rect(1, 2, p.w - 1, 3, TEAL_HI)
        p.rect(1, p.h - 3, p.w - 1, p.h - 2, TEAL_LO)
        pix_text(p, (p.w - pix_text_w("RIFLE")) // 2, 3, "RIFLE", "#0c2630")
        p.rect(3, 8, p.w - 3, 9, TEAL_LO)

    def f_side(p):
        f_box(p)
        p.rect(0, p.h // 2 - 1, p.w, p.h // 2 + 1, TEAL)

    def f_top(p):
        f_box(p)
        p.border(BOX_LO, 1)

    def f_clip(p):
        p.fill("#5a6172")
        p.noise(5, 0.5)
        p.bevel("#8a94a8", "#2a2f3a", 1)

    it = ItemDef("rifle_ammo")
    it.box((5.0, 3.0, 6.6), (11.0, 6.0, 9.4),
           faces={"south": f_front, "north": f_side, "east": f_side, "west": f_side,
                  "up": f_top, "down": f_box})
    f_b = _bullet(tip=STEEL_TIP, tip_hi=STEEL_TIP_HI, tip_frac=0.3)
    for k in range(3):
        x = 5.6 + 1.3 * k
        it.box((x, 6.0, 7.4), (x + 1.1, 9.4, 8.5), mat=f_b)
    it.box((5.4, 7.4, 7.2), (9.4, 7.9, 8.7), mat=f_clip)
    it.box((11.5, 3.0, 7.4), (12.6, 6.4, 8.5), mat=f_b)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  4. Machine gun ammo
# --------------------------------------------------------------------------- #

def build_machine_gun_ammo():
    CAN = "#3e4c34"; CAN_HI = "#647a54"; CAN_LO = "#1e2818"
    LINK = "#5a6172"; LINK_HI = "#8a94a8"
    RED = "#c5232c"; RED_HI = "#ff8090"
    YEL = "#e8c23c"
    f_can = f_metal(CAN, CAN_HI, CAN_LO)

    def f_front(p):
        f_can(p)
        p.border(CAN_LO, 1)
        for x in range(3, p.w - 3, 5):
            p.px(x, 2, LINK_HI)
        pix_text(p, (p.w - pix_text_w("500")) // 2, 3, "500", YEL)
        # bullet stencils
        for k in range(3):
            x = 5 + k * 5
            p.rect(x, 10, x + 2, 14, YEL)
            p.px(x + 1, 9, YEL)
        p.rect(2, p.h - 5, p.w - 2, p.h - 2, RED)

    def f_side(p):
        f_can(p)
        p.rect(0, p.h - 7, p.w, p.h - 4, RED)
        p.rect(0, 3, p.w, 4, CAN_LO)

    def f_top(p):
        f_can(p)
        p.border(CAN_LO, 1)

    def f_link(p):
        p.fill(LINK)
        p.noise(5, 0.5)
        p.bevel(LINK_HI, "#22262e", 1)

    it = ItemDef("machine_gun_ammo")
    it.box((5.2, 2.8, 6.2), (10.8, 7.6, 9.8),
           faces={"south": f_front, "north": f_side, "east": f_side, "west": f_side,
                  "up": f_top, "down": f_can})
    it.box((5.4, 7.6, 7.4), (10.9, 8.1, 8.6), mat=f_link)
    f_b = _bullet(tip=RED, tip_hi=RED_HI, tip_frac=0.3)
    for k in range(5):
        x = 5.6 + 1.1 * k
        it.box((x, 8.1, 7.5), (x + 0.95, 9.6, 8.5), mat=f_b)
    # hanging belt on the right side
    it.box((10.8, 3.4, 7.6), (11.2, 7.2, 8.4), mat=f_link)
    it.box((10.85, 5.4, 7.4), (11.8, 7.0, 8.6), mat=f_b)
    it.box((10.85, 3.8, 7.4), (11.8, 5.4, 8.6), mat=f_b)
    it.box((4.0, 2.8, 7.6), (4.95, 4.3, 8.5), mat=f_b)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  5. Hand cannon ammo
# --------------------------------------------------------------------------- #

def build_hand_cannon_ammo():
    CRATE = "#3b3f4c"; CRATE_HI = "#5c6478"; CRATE_LO = "#1c2028"
    ORG = "#e8622c"; ORG_HI = "#ffb04a"
    CASE = "#b08a3c"; CASE_HI = "#dcb45c"
    MID = "#7a3f24"; MID_HI = "#9a5636"; MID_LO = "#4a2412"
    YEL = "#e8c23c"
    f_crate = f_metal(CRATE, CRATE_HI, CRATE_LO)

    def f_crate_front(p):
        f_crate(p)
        p.border(CRATE_LO, 1)
        y0 = max(1, p.h - 5)
        y1 = min(p.h - 1, y0 + 3)
        for k in range(0, p.w, 6):
            p.rect(k, y0, min(k + 3, p.w), y1, YEL)

    def f_shell(p):
        p.fill(MID)
        p.noise(4, 0.4)
        p.rect(0, 0, 1, p.h, MID_HI)
        p.rect(p.w - 1, 0, p.w, p.h, MID_LO)
        top = max(3, int(p.h * 0.34))
        p.rect(0, 0, p.w, top, ORG)
        p.rect(1, 0, max(2, p.w - 1), max(2, top - 2), ORG_HI)
        bot = max(2, int(p.h * 0.16))
        p.rect(0, p.h - bot, p.w, p.h, CASE)
        p.rect(0, p.h - bot, p.w, p.h - bot + 1, CASE_HI)

    def f_shell_lying(p):
        p.fill(MID)
        p.noise(4, 0.4)
        p.rect(0, 0, p.w, 1, MID_HI)
        p.rect(0, p.h - 1, p.w, p.h, MID_LO)
        tw = max(3, int(p.w * 0.36))
        p.rect(p.w - tw, 0, p.w, p.h, ORG)
        p.rect(p.w - tw, 0, p.w, 1, ORG_HI)
        bw = max(2, int(p.w * 0.2))
        p.rect(0, 0, bw, p.h, CASE)
        p.rect(0, 0, bw, 1, CASE_HI)

    def f_shell_top(p):
        p.fill(ORG)
        p.noise(4, 0.4)
        p.border(MID_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        r = max(1.4, min(p.w, p.h) * 0.3)
        circ_fill(p, cx, cy, r, ORG_HI)

    it = ItemDef("hand_cannon_ammo")
    # open crate: base + 4 low walls
    it.box((4.8, 2.2, 5.8), (11.2, 3.4, 10.2), mat=f_crate)
    it.box((4.8, 3.4, 5.8), (5.5, 5.0, 10.2), mat=f_crate)
    it.box((10.5, 3.4, 5.8), (11.2, 3.4 + 1.6, 10.2), mat=f_crate)
    it.box((4.8, 3.4, 5.8), (11.2, 5.0, 6.5), mat=f_crate)
    it.box((4.8, 3.4, 9.5), (11.2, 5.0, 10.2),
           faces={"south": f_crate_front, "north": f_crate, "east": f_crate,
                  "west": f_crate, "up": f_crate, "down": f_crate})
    # two fat shells standing inside + one lying next to the crate
    it.box((5.8, 3.4, 7.4), (7.3, 8.6, 8.9), mat=f_shell,
           faces={"up": f_shell_top, "south": f_shell, "north": f_shell,
                  "east": f_shell, "west": f_shell, "down": f_shell})
    it.box((8.3, 3.4, 7.4), (9.8, 8.6, 8.9), mat=f_shell,
           faces={"up": f_shell_top, "south": f_shell, "north": f_shell,
                  "east": f_shell, "west": f_shell, "down": f_shell})
    it.box((11.8, 2.2, 7.2), (14.8, 3.6, 8.6), mat=f_shell_lying)
    return it.center_on(8.0, 8.0, None)


# --------------------------------------------------------------------------- #
#  6. Mechanic's table (BLOCK, 16x16x16, front = north)
# --------------------------------------------------------------------------- #

def build_mechanics_table():
    STEEL = "#8a94a8"; STEEL_HI = "#c8d0de"; STEEL_LO = "#4a5468"
    FRAME = "#3a4050"; FRAME_HI = "#5c6478"; FRAME_LO = "#1c2028"
    BRASS = "#c9a13f"; BRASS_HI = "#ecd27c"; BRASS_LO = "#7a5c1c"
    CY = "#7fe6d8"; CY_HI = "#e6fffb"
    PAPER = "#e4e8f0"; PAPER_LO = "#b8c4d8"; INK = "#3f6aa8"
    DARKC = "#2c303c"
    RED = "#c5452c"
    OLIVE = "#5c6a44"; OLIVE_HI = "#7e8e5e"; OLIVE_LO = "#2e3820"
    COPPER = "#b0763c"

    f_steel = f_metal(STEEL, STEEL_HI, STEEL_LO)
    f_frame = f_metal(FRAME, FRAME_HI, FRAME_LO)
    f_brass = f_plate(BRASS, BRASS_HI, BRASS_LO, grain=5)
    f_dark = f_metal(DARKC, "#4e5568", "#14161c")
    f_glow_cy = f_glow("#1f6a66", CY_HI)
    f_solid_steel = f_solid(STEEL_LO, 5)

    def f_top(p):
        p.fill(STEEL)
        p.noise(6, 0.5)
        p.border(STEEL_LO, 1)
        p.rect(2, 2, p.w - 2, 3, STEEL_HI)
        for x in range(8, p.w - 4, 12):
            p.vline(x, 2, p.h - 2, STEEL_LO)
        for y in range(8, p.h - 4, 12):
            p.hline(2, p.w - 2, y, STEEL_LO)
        for (x, y) in ((4, 4), (p.w - 5, 4), (4, p.h - 5), (p.w - 5, p.h - 5)):
            p.rect(x, y, x + 2, y + 2, STEEL_HI)

    def f_steel_side(p):
        f_steel(p)
        p.rect(0, 0, p.w, 2, STEEL_HI)
        p.rect(0, p.h - 2, p.w, p.h, STEEL_LO)
        for x in range(4, p.w - 3, 8):
            p.px(x, p.h // 2, BRASS)

    def f_leg(p):
        f_frame(p)
        p.rect(0, 0, 1, p.h, FRAME_HI)
        p.rect(p.w - 1, 0, p.w, p.h, FRAME_LO)
        for y in range(4, p.h - 2, 9):
            p.px(p.w // 2, y, BRASS)

    def f_apron(p):
        f_frame(p)
        dw = max(6, (p.w - 8) // 2)
        p.rect(3, 2, 3 + dw, p.h - 2, FRAME_HI)
        p.rect(4, 3, 3 + dw - 1, p.h - 3, "#333948")
        x2 = 5 + dw
        p.rect(x2, 2, x2 + dw, p.h - 2, FRAME_HI)
        p.rect(x2 + 1, 3, x2 + dw - 1, p.h - 3, "#333948")

    def f_shelf(p):
        f_frame(p)
        p.rect(0, 0, p.w, 2, FRAME_HI)
        for x in range(5, p.w - 3, 10):
            p.px(x, p.h // 2, BRASS)

    def f_crate(p):
        p.fill(OLIVE)
        p.noise(6, 0.5)
        p.bevel(OLIVE_HI, OLIVE_LO, 1)
        if p.w > p.h:
            p.rect(3, 0, 4, p.h, BRASS)
            p.rect(p.w - 4, 0, p.w - 3, p.h, BRASS)
        else:
            p.rect(0, 3, p.w, 4, BRASS)
            p.rect(0, p.h - 4, p.w, p.h - 3, BRASS)

    def f_coil(p):
        p.fill(COPPER)
        p.noise(5, 0.45)
        cx, cy = p.w // 2, p.h // 2
        r = max(2.5, min(p.w, p.h) * 0.42)
        circ_fill(p, cx, cy, r, "#8a5828")
        circ_fill(p, cx, cy, r - 1.6, COPPER)
        circ_fill(p, cx, cy, max(1.0, r - 3.4), "#8a5828")

    def f_paper(p):
        p.fill(PAPER)
        p.noise(5, 0.4)
        p.border(PAPER_LO, 1)
        cx, cy = p.w // 2, p.h // 2
        r = max(3.0, min(p.w, p.h) * 0.26)
        circ_fill(p, cx, cy, r, INK)
        circ_fill(p, cx, cy, max(1.4, r - 1.8), PAPER)
        for k in range(8):
            a = math.radians(k * 45)
            p.px(round(cx + (r + 1.2) * math.cos(a)), round(cy + (r + 1.2) * math.sin(a)), INK)
        p.hline(2, p.w - 3, p.h - 4, INK)
        p.vline(p.w - 4, 3, p.h - 3, INK)

    def f_paper_side(p):
        p.fill(PAPER)
        p.noise(5, 0.4)

    def f_roll_top(p):
        p.fill(PAPER)
        p.noise(5, 0.4)
        cx, cy = p.w // 2, p.h // 2
        r = min(p.w, p.h) * 0.42
        circ_fill(p, cx, cy, r, PAPER_LO)
        circ_fill(p, cx, cy, max(1.4, r - 1.8), PAPER)
        circ_fill(p, cx, cy, max(0.8, r - 4.0), INK)

    def f_roll_side(p):
        p.fill(PAPER)
        p.noise(5, 0.4)
        p.rect(0, 0, p.w, 1, PAPER_LO)
        p.rect(0, p.h - 1, p.w, p.h, PAPER_LO)

    def make_gear(r_frac=0.4):
        def f(p):
            p.fill(STEEL)
            p.noise(5, 0.4)
            p.border(STEEL_LO, 1)
            cx, cy = p.w // 2, p.h // 2
            r = max(2.6, min(p.w, p.h) * r_frac)
            circ_fill(p, cx, cy, r, BRASS)
            circ_fill(p, cx, cy, max(1.2, r - 1.6), BRASS_LO)
            circ_fill(p, cx, cy, 1.2, "#2a2c36")
            for k in range(8):
                a = math.radians(k * 45)
                p.px(round(cx + (r + 0.8) * math.cos(a)), round(cy + (r + 0.8) * math.sin(a)), BRASS_HI)
        return f

    def f_robot_body(p):
        f_dark(p)
        p.rect(1, p.h // 2 - 1, p.w - 1, p.h // 2 + 1, CY)
        for x in range(3, p.w - 2, 5):
            p.px(x, 2, CY_HI)

    def f_robot_head(p):
        f_dark(p)
        p.rect(1, p.h // 2 - 2, p.w - 1, p.h // 2 + 1, CY)
        p.rect(2, p.h // 2 - 1, max(3, p.w - 2), p.h // 2, CY_HI)

    def f_wrench(p):
        f_steel(p)
        p.rect(p.w - 4, 0, p.w - 2, 2, STEEL_LO)
        p.rect(2, 0, p.w - 4, 1, STEEL_HI)

    def f_handle(p):
        p.fill(RED)
        p.noise(5, 0.5)
        p.bevel("#e88070", "#6e1c14", 1)

    def f_lamp_side(p):
        f_dark(p)
        p.rect(0, p.h - 3, p.w, p.h, CY)
        p.rect(0, p.h - 3, p.w, p.h - 2, CY_HI)

    it = ItemDef("mechanics_table")
    # legs + brass feet
    for (x0, z0) in ((1.4, 1.4), (12.8, 1.4), (1.4, 12.8), (12.8, 12.8)):
        it.box((x0, 0.0, z0), (x0 + 1.8, 11.2, z0 + 1.8), mat=f_leg)
        it.box((x0 - 0.2, 0.0, z0 - 0.2), (x0 + 2.0, 1.2, z0 + 2.0), mat=f_brass)
    # tabletop
    it.box((1.0, 11.2, 1.0), (15.0, 12.8, 15.0),
           faces={"south": f_steel_side, "north": f_steel_side, "east": f_steel_side,
                  "west": f_steel_side, "up": f_top, "down": f_steel_side})
    # aprons (front apron carries the drawers)
    it.box((2.6, 9.2, 2.2), (13.4, 11.2, 3.4),
           faces={"north": f_apron, "south": f_frame, "east": f_frame, "west": f_frame,
                  "up": f_frame, "down": f_frame})
    it.box((2.6, 9.2, 12.6), (13.4, 11.2, 13.8), mat=f_frame)
    it.box((1.5, 9.8, 3.4), (2.7, 11.2, 12.6), mat=f_frame)
    it.box((13.3, 9.8, 3.4), (14.5, 11.2, 12.6), mat=f_frame)
    # drawer handles
    it.box((4.2, 10.1, 3.4), (6.4, 10.6, 3.9), mat=f_brass)
    it.box((9.6, 10.1, 3.4), (11.8, 10.6, 3.9), mat=f_brass)
    # lower shelf + things on it
    it.box((2.4, 3.6, 2.4), (13.6, 4.4, 13.6),
           faces={"up": f_shelf, "down": f_frame, "south": f_frame, "north": f_frame,
                  "east": f_frame, "west": f_frame})
    it.box((3.2, 4.4, 3.2), (6.4, 7.4, 6.4), mat=f_crate)
    it.box((7.6, 4.4, 3.0), (9.4, 5.0, 5.0), mat=f_steel)
    it.box((10.0, 4.4, 10.2), (12.6, 5.6, 12.8), mat=f_coil)
    # ---- on the tabletop ---- #
    # vice (front-left)
    it.box((2.2, 12.8, 2.2), (4.6, 13.4, 4.2), mat=f_frame)
    it.box((2.6, 13.4, 2.4), (4.2, 14.8, 3.2), mat=f_steel)
    it.box((2.6, 13.4, 3.8), (4.2, 14.8, 4.6), mat=f_steel)
    it.box((3.2, 13.6, 4.6), (4.0, 14.4, 5.4), mat=f_steel)
    it.box((2.6, 13.9, 5.4), (4.6, 14.3, 5.8), mat=f_steel)
    # helper bot
    it.box((5.6, 12.8, 2.6), (8.0, 14.8, 4.2), mat=f_robot_body)
    it.box((5.9, 14.8, 2.8), (7.7, 15.8, 4.0), mat=f_robot_head)
    it.box((6.7, 15.8, 3.2), (7.1, 16.0, 3.6), mat=f_brass)
    it.box((5.2, 13.4, 3.0), (5.6, 14.6, 3.8), mat=f_steel)
    it.box((8.0, 13.4, 3.0), (8.4, 14.6, 3.8), mat=f_steel)
    # wrench + screwdriver
    it.box((5.0, 12.8, 5.6), (9.4, 13.3, 6.3), mat=f_wrench)
    it.box((9.4, 12.8, 5.4), (10.4, 13.5, 6.5), mat=f_wrench)
    it.box((5.2, 12.8, 7.5), (6.0, 13.4, 8.2), mat=f_handle)
    it.box((6.0, 12.8, 7.7), (8.4, 13.05, 8.0), mat=f_steel)
    # blueprint + rolled blueprint
    it.box((6.4, 12.8, 9.0), (11.4, 13.0, 13.0),
           faces={"up": f_paper, "down": f_paper_side, "south": f_paper_side,
                  "north": f_paper_side, "east": f_paper_side, "west": f_paper_side})
    it.box((2.4, 12.8, 11.6), (4.4, 13.6, 13.6),
           faces={"up": f_roll_top, "down": f_paper_side, "south": f_roll_side,
                  "north": f_roll_side, "east": f_roll_side, "west": f_roll_side})
    # gears
    gear_big = make_gear(0.4)
    gear_small = make_gear(0.3)
    it.box((11.4, 12.8, 8.6), (13.6, 13.4, 10.8),
           faces={"up": gear_big, "down": f_steel, "south": f_steel, "north": f_steel,
                  "east": f_steel, "west": f_steel})
    it.box((12.0, 12.8, 6.0), (13.4, 13.3, 7.4),
           faces={"up": gear_small, "down": f_steel, "south": f_steel, "north": f_steel,
                  "east": f_steel, "west": f_steel})
    # desk lamp with cyan light
    it.box((13.2, 12.8, 12.2), (13.9, 15.6, 12.9), mat=f_frame)
    it.box((12.2, 15.4, 11.4), (14.2, 16.0, 13.2),
           faces={"down": f_glow_cy, "up": f_dark, "south": f_lamp_side, "north": f_lamp_side,
                  "east": f_lamp_side, "west": f_lamp_side})
    # scattered brass bolts
    it.box((9.8, 12.8, 7.2), (10.3, 13.2, 7.7), mat=f_brass)
    it.box((10.4, 12.8, 7.0), (10.9, 13.3, 7.5), mat=f_brass)
    it.box((9.4, 12.8, 6.6), (9.9, 13.1, 7.1), mat=f_brass)
    return it
