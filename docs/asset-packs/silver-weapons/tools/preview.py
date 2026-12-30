"""preview.py — render isometric previews for baked models."""
from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from render import render_model

ROOT = os.path.dirname(HERE)
NS = "silvergear"
TEX_DIR = os.path.join(ROOT, "assets", NS, "textures", "item")
MDL_DIR = os.path.join(ROOT, "assets", NS, "models", "item")
OUT_DIR = os.path.join(ROOT, "preview", "raw")

VIEWS = {
    "iso":   (1.00, 0.75, 1.05),
    "front": (0.42, 0.50, 1.25),
    "back":  (-0.95, 0.70, -1.15),
}


def main(names=None, size=640):
    os.makedirs(OUT_DIR, exist_ok=True)
    files = sorted(f[:-5] for f in os.listdir(MDL_DIR) if f.endswith(".json"))
    for name in files:
        if names and name not in names:
            continue
        mp = os.path.join(MDL_DIR, name + ".json")
        tp = os.path.join(TEX_DIR, name + ".png")
        for vname, cam in VIEWS.items():
            img = render_model(mp, tp, size=size, cam=cam, ss=3)
            img.save(os.path.join(OUT_DIR, f"{name}_{vname}.png"))
        print("rendered", name)


if __name__ == "__main__":
    main(sys.argv[1:] or None)
