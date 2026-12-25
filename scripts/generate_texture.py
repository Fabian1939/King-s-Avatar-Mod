#!/usr/bin/env python3
"""Генерация текстуры 16x16: серебристая карта с золотой надписью Glory.

Без зависимостей: PNG собирается вручную (zlib + struct).
"""
import struct
import zlib
from pathlib import Path

W = H = 16

# Палитра
TRANSPARENT = (0, 0, 0, 0)
GOLD = (255, 200, 40, 255)
GOLD_LIGHT = (255, 232, 140, 255)
GOLD_DARK = (176, 120, 16, 255)
SILVER_LIGHT = (236, 240, 246, 255)
SILVER = (205, 212, 222, 255)
SILVER_DARK = (150, 158, 172, 255)
SILVER_SHADOW = (108, 116, 132, 255)
BAND = (44, 50, 66, 255)
BAND_LIGHT = (62, 70, 90, 255)

px = [[TRANSPARENT for _ in range(W)] for _ in range(H)]


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        px[y][x] = color


# --- Форма карты (14 px в ширину, скруглённые углы) -------------------------
for y in range(H):
    for x in range(1, 15):
        if (x, y) in {(1, 0), (14, 0), (1, 15), (14, 15)}:
            continue  # прозрачные уголки
        put(x, y, SILVER)

# Вертикальный градиент серебра
for y in range(H):
    for x in range(1, 15):
        if px[y][x] == SILVER:
            t = y / 15.0
            if t < 0.35:
                c = SILVER_LIGHT
            elif t < 0.75:
                c = SILVER
            else:
                c = SILVER_DARK
            px[y][x] = c

# --- Золотая рамка ----------------------------------------------------------
for x in range(2, 14):
    put(x, 0, GOLD)
    put(x, 15, GOLD_DARK)
for y in range(1, 15):
    put(1, y, GOLD)
    put(14, y, GOLD_DARK)
# внутренняя светлая кромка сверху
for x in range(2, 14):
    put(x, 1, GOLD_LIGHT)
    put(x, 14, GOLD_DARK)

# --- Тёмная плашка под надписью --------------------------------------------
for y in range(5, 12):
    for x in range(2, 14):
        put(x, y, BAND)
for x in range(2, 14):
    put(x, 5, BAND_LIGHT)

# --- Надпись "Glory" (шрифт 3x5) -------------------------------------------
FONT = {
    "G": ["##.", "#..", "#.#", "#..", ".##"],
    "l": ["#", "#", "#", "#", "#"],
    "o": [".#.", "#.#", "#.#", "#.#", ".#."],
    "r": ["#.", "##", "#.", "#.", "#."],
    "y": ["#.#", "#.#", ".#.", ".#.", "#.."],
}
TEXT = "Glory"
cursor = 2
TOP = 6
for ch in TEXT:
    glyph = FONT[ch]
    for gy, row in enumerate(glyph):
        for gx, c in enumerate(row):
            if c == "#":
                put(cursor + gx, TOP + gy, GOLD)
    cursor += len(glyph[0])

# Блик на карте (диагональная светлая полоска слева вверху)
for i in range(3):
    put(2 + i, 3 + i, SILVER_LIGHT)
    put(3 + i, 3 + i, SILVER_LIGHT)


# --- Сборка PNG ------------------------------------------------------------
def png_bytes(rows):
    raw = b""
    for row in rows:
        raw += b"\x00" + b"".join(struct.pack("4B", *p) for p in row)

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        return out + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))


out = Path(__file__).resolve().parent.parent / "src/main/resources/assets/kingsavatar/textures/item/account_card.png"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_bytes(png_bytes(px))
print(f"OK: {out} ({out.stat().st_size} bytes)")
