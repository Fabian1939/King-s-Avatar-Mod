"""designs_books.py — 24 Glory class spell books + 1 unspecialized spell book.

Every entry: id, name, name_ru, group (base class), palette, glyph (5x5 pixel art).
Palettes: cover (light, mid, dark), spine, page (light, shade), trim (hi, mid, lo),
accent (bright, mid, deep) — the medallion glow — and ink (glyph colour).
"""
from __future__ import annotations

import numpy as np

from booklib import hx


def lighten(c, f):
    v = hx(c) * f
    return "#%02x%02x%02x" % tuple(int(np.clip(x, 0, 255)) for x in v)


TRIMS = {
    "gold":  ("#ffeda8", "#d7a838", "#8a6420"),
    "silver": ("#eef4ff", "#a9b6cc", "#5d6a80"),
    "brass": ("#ffd98a", "#c08a2c", "#6e4a14"),
    "iron":  ("#d8dee8", "#8a94a8", "#40485a"),
    "bone":  ("#fff6dc", "#d8c8a0", "#8a7a58"),
    "bronze": ("#ffcf9a", "#b4763c", "#5e3a18"),
    "obsidian": ("#9a86b8", "#5a4a78", "#2a2038"),
}
PAGES = ("#f6eed6", "#cbbc98")


def mk(cover, accent, trim="gold", page=PAGES, ink=None, glyph_dark=False):
    bright, mid, deep = accent
    return dict(
        cover=(lighten(cover, 1.42), cover, lighten(cover, 0.56)),
        spine=lighten(cover, 0.33),
        page=page,
        trim=TRIMS[trim],
        accent=(bright, mid, deep),
        ink=ink or lighten(deep, 0.28),
        glyph_dark=glyph_dark,
    )


# --------------------------------------------------------------------------- #
#  glyphs (5x5, '#' = ink)
# --------------------------------------------------------------------------- #

GLYPHS = {
    "spear":   ["..#..", ".###.", "#####", "..#..", "..#.."],
    "bolt":    ["..##.", ".##..", "..#..", "..##.", ".##.."],
    "moon":    ["..##.", ".##..", "##...", ".##..", "..##."],
    "portal":  [".###.", "#...#", "#.#.#", "#...#", ".###."],
    "crossed": ["#...#", ".#.#.", "..#..", ".#.#.", "#...#"],
    "ghost":   [".###.", ".#.#.", "#####", "#####", "#.#.#"],
    "axe":     ["#####", ".###.", "..#..", "..#..", "..#.."],
    "sparksword": ["..#..", "..#.#", "..#..", ".###.", "..#.."],
    "reticle": ["..#..", ".###.", "#.#.#", ".###.", "..#.."],
    "rocket":  ["..#..", ".###.", ".###.", "..#..", "#.#.#"],
    "cog":     ["..#..", ".###.", "##.##", ".###.", "..#.."],
    "bomb":    ["....#", "...#.", ".###.", ".###.", ".###."],
    "fist":    ["#.#.#", "#.#.#", "#####", "#...#", ".###."],
    "claw":    ["#.#.#", "#.#.#", ".#.#.", "..#..", "..#.."],
    "bottle":  ["..#..", "..#..", ".###.", ".###.", ".###."],
    "spiral":  [".###.", "#....", "#.##.", "#..#.", ".###."],
    "dagger":  ["....#", "...#.", "..#..", ".#...", "#...."],
    "star":    ["..#..", ".#.#.", "##.##", ".#.#.", "..#.."],
    "key":     [".##..", "#..#.", ".##..", "..#..", "..##."],
    "skull":   [".###.", "#####", "#.#.#", ".###.", ".#.#."],
    "cross":   ["..#..", "..#..", "#####", "..#..", "..#.."],
    "shield":  ["#####", "#...#", "#...#", ".#.#.", "..#.."],
    "bell":    ["..#..", ".###.", ".###.", "#####", "..#.."],
    "sun":     ["#.#.#", ".###.", ".###.", ".###.", "#.#.#"],
    "umbrella": ["..#..", ".###.", "#####", "..#..", ".##.."],
}

# --------------------------------------------------------------------------- #
#  25 books
# --------------------------------------------------------------------------- #

BOOKS = [
    # ---------------- Mage (Маг) — violet / indigo ----------------
    dict(id="battle_mage", name="Battle Mage", name_ru="Боевой маг", group="Mage",
         palette=mk("#3c3f8a", ("#eaf6ff", "#6ec8ff", "#1b3a6e"), trim="gold"),
         glyph="spear"),
    dict(id="elementalist", name="Elementalist", name_ru="Элементалист", group="Mage",
         palette=mk("#5e2f80", ("#ffe9a8", "#ff9a3c", "#7a2c14"), trim="gold"),
         glyph="bolt"),
    dict(id="witch", name="Witch", name_ru="Ведьма", group="Mage",
         palette=mk("#3d3358", ("#d8ffb0", "#7ce04a", "#1e4a18"), trim="obsidian"),
         glyph="moon"),
    dict(id="summoner", name="Summoner", name_ru="Призыватель", group="Mage",
         palette=mk("#2e3a7c", ("#ffd8f4", "#e06cd0", "#5c1c5a"), trim="gold"),
         glyph="portal"),

    # ---------------- Swordsman (Мечник) — red ----------------
    dict(id="blade_master", name="Blade Master", name_ru="Мастер клинка", group="Swordsman",
         palette=mk("#8c2226", ("#f4f8ff", "#b8c8e0", "#3c4a66"), trim="gold"),
         glyph="crossed"),
    dict(id="ghostblade", name="Ghostblade", name_ru="Призрачный клинок", group="Swordsman",
         palette=mk("#3e2a52", ("#e6f0ff", "#8a7cff", "#2a1c66"), trim="silver"),
         glyph="ghost"),
    dict(id="berserker", name="Berserker", name_ru="Берсерк", group="Swordsman",
         palette=mk("#701c1c", ("#ffe0a0", "#ff6a2c", "#6a1c10"), trim="gold"),
         glyph="axe"),
    dict(id="spellblade", name="Spellblade", name_ru="Магический клинок", group="Swordsman",
         palette=mk("#8c3a26", ("#d8fbff", "#4ad0e8", "#124a5c"), trim="gold"),
         glyph="sparksword"),

    # ---------------- Gunner (Стрелок) — steel / blue ----------------
    dict(id="sharpshooter", name="Sharpshooter", name_ru="Снайпер", group="Gunner",
         palette=mk("#2c3c5c", ("#fff0b0", "#ffc23c", "#6a4a10"), trim="brass"),
         glyph="reticle"),
    dict(id="launcher", name="Launcher", name_ru="Гренадёр", group="Gunner",
         palette=mk("#4a4a36", ("#ffe2b0", "#ff8a3c", "#6a3410"), trim="brass"),
         glyph="rocket"),
    dict(id="mechanic", name="Mechanic", name_ru="Механик", group="Gunner",
         palette=mk("#5a4226", ("#d8fffb", "#54d8d0", "#0e4a4a"), trim="brass"),
         glyph="cog"),
    dict(id="spitfire", name="Spitfire", name_ru="Огнемётчик", group="Gunner",
         palette=mk("#3a3a42", ("#fff4d0", "#ff7a2c", "#7a2408"), trim="iron"),
         glyph="bomb"),

    # ---------------- Fighter (Боец) — warm ----------------
    dict(id="striker", name="Striker", name_ru="Боец", group="Fighter",
         palette=mk("#a04a22", ("#fff0c8", "#ffb03c", "#6a3408"), trim="bronze"),
         glyph="fist"),
    dict(id="grappler", name="Grappler", name_ru="Захватчик", group="Fighter",
         palette=mk("#6a4526", ("#ffe8c0", "#e0a050", "#4a2a0c"), trim="bronze"),
         glyph="claw"),
    dict(id="brawler", name="Brawler", name_ru="Уличный боец", group="Fighter",
         palette=mk("#7a2e1c", ("#ffe66a", "#e8b020", "#5a3c08"), trim="bone"),
         glyph="bottle"),
    dict(id="qi_master", name="Qi Master", name_ru="Мастер ци", group="Fighter",
         palette=mk("#2a5a4c", ("#f0fff4", "#7ce0b0", "#16503c"), trim="bone"),
         glyph="spiral"),

    # ---------------- Night Walker (Ночной странник) — midnight ----------------
    dict(id="assassin", name="Assassin", name_ru="Убийца", group="Night Walker",
         palette=mk("#2a2a3e", ("#e8d8ff", "#a070ff", "#3c1c6a"), trim="iron"),
         glyph="dagger"),
    dict(id="ninja", name="Ninja", name_ru="Ниндзя", group="Night Walker",
         palette=mk("#1c3a3e", ("#d8fffa", "#48d0d8", "#0e3a44"), trim="iron"),
         glyph="star"),
    dict(id="thief", name="Thief", name_ru="Вор", group="Night Walker",
         palette=mk("#2c3a20", ("#fff0b0", "#e8c23c", "#5a4210"), trim="iron"),
         glyph="key"),
    dict(id="warlock", name="Warlock", name_ru="Чернокнижник", group="Night Walker",
         palette=mk("#3c1c3a", ("#ffd8f0", "#e050c0", "#5c104c"), trim="obsidian"),
         glyph="skull"),

    # ---------------- Priest (Жрец) — light / gold ----------------
    dict(id="cleric", name="Cleric", name_ru="Жрец", group="Priest",
         palette=mk("#d8cfa8", ("#ffffff", "#ffe07a", "#8a6a20"), trim="gold",
                    ink="#6a4a10", glyph_dark=True),
         glyph="cross"),
    dict(id="knight", name="Knight", name_ru="Рыцарь", group="Priest",
         palette=mk("#4a5c84", ("#f0f8ff", "#b8d0f0", "#3a4a6a"), trim="silver"),
         glyph="shield"),
    dict(id="exorcist", name="Exorcist", name_ru="Экзорцист", group="Priest",
         palette=mk("#6a1c2a", ("#fff6c0", "#ffd24a", "#6a4a10"), trim="gold"),
         glyph="bell"),
    dict(id="paladin", name="Paladin", name_ru="Паладин", group="Priest",
         palette=mk("#b8962e", ("#ffffff", "#fff0a8", "#6e5210"), trim="gold",
                    ink="#5c3a08", glyph_dark=True),
         glyph="sun"),

    # ---------------- Unspecialized (Бесклассовый) ----------------
    dict(id="unspecialized", name="Unspecialized", name_ru="Бесклассовый", group="Unspecialized",
         palette=mk("#565e6e", ("#eafffb", "#7fe6d8", "#1c4a4c"), trim="silver"),
         glyph="umbrella"),
]

for _b in BOOKS:
    _b["item_id"] = _b["id"] + "_spell_book"
    _b["glyph_art"] = GLYPHS[_b["glyph"]]

BY_ID = {b["id"]: b for b in BOOKS}
