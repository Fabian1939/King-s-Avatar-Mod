"""preview.py — render isometric previews for glory-extras (items + the block)."""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from render import render_model

ROOT = os.path.dirname(HERE)
NS = "glorygear"
A = os.path.join(ROOT, "assets", NS)
TEX_ITEM = os.path.join(A, "textures", "item")
TEX_BLK = os.path.join(A, "textures", "block")
MDL_ITEM = os.path.join(A, "models", "item")
MDL_BLK = os.path.join(A, "models", "block")
OUT_DIR = os.path.join(ROOT, "preview", "raw")

IDS = ["character_card", "pistol_ammo", "rifle_ammo", "machine_gun_ammo",
       "hand_cannon_ammo", "mechanics_table"]
BLOCK_FROM = {"mechanics_table"}

VIEWS = {
    "iso":   (1.00, 0.75, 1.05),
    "front": (0.42, 0.50, 1.25),
    "back":  (-0.95, 0.70, -1.15),
}


def main(names=None, size=640):
    os.makedirs(OUT_DIR, exist_ok=True)
    for name in IDS:
        if names and name not in names:
            continue
        if name in BLOCK_FROM:
            mp = os.path.join(MDL_BLK, name + ".json")
            tp = os.path.join(TEX_BLK, name + ".png")
        else:
            mp = os.path.join(MDL_ITEM, name + ".json")
            tp = os.path.join(TEX_ITEM, name + ".png")
        for vname, cam in VIEWS.items():
            img = render_model(mp, tp, size=size, cam=cam, ss=3)
            img.save(os.path.join(OUT_DIR, f"{name}_{vname}.png"))
        print("rendered", name)


if __name__ == "__main__":
    main(sys.argv[1:] or None)
