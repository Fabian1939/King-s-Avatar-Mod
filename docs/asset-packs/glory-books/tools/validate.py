"""validate.py — sanity checks for the Glory spell book assets."""
from __future__ import annotations

import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from designs_books import BOOKS   # noqa: E402

ROOT = os.path.dirname(HERE)
NS = "glorybooks"
A = os.path.join(ROOT, "assets", NS)
TEX = os.path.join(A, "textures", "item")
MDL = os.path.join(A, "models", "item")
LANG = os.path.join(A, "lang")

ERR = []


def err(m):
    ERR.append(m)
    print("  ERR:", m)


def ok(m):
    print("  ok :", m)


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def main():
    print("== textures / models ==")
    for b in BOOKS:
        iid = b["item_id"]
        tp = os.path.join(TEX, iid + ".png")
        mp = os.path.join(MDL, iid + ".json")
        if not os.path.exists(tp):
            err(f"missing texture {iid}.png")
            continue
        im = Image.open(tp)
        if im.size != (16, 16) or im.mode != "RGBA":
            err(f"{iid}.png: {im.size} {im.mode}")
        cols = {c for _, c in im.getcolors(maxcolors=4096) if c[3] > 0}
        if len(cols) < 12:
            err(f"{iid}.png: only {len(cols)} colours")
        if not os.path.exists(mp):
            err(f"missing model {iid}.json")
            continue
        m = load(mp)
        if m.get("parent") != "minecraft:item/generated":
            err(f"{iid}.json: parent {m.get('parent')}")
        if m.get("textures", {}).get("layer0") != f"{NS}:item/{iid}":
            err(f"{iid}.json: layer0 {m.get('textures')}")
        ok(f"{iid} · 16x16 · {len(cols)} colours")

    extra = sorted(set(f[:-4] for f in os.listdir(TEX) if f.endswith(".png"))
                   - {b["item_id"] for b in BOOKS})
    if extra:
        err("orphan textures: " + ", ".join(extra))

    print("== lang ==")
    for lf in ("en_us.json", "ru_ru.json"):
        d = load(os.path.join(LANG, lf))
        miss = [f"item.{NS}.{b['item_id']}" for b in BOOKS if f"item.{NS}.{b['item_id']}" not in d]
        if miss:
            err(f"{lf}: missing {len(miss)} keys")
        else:
            ok(f"lang/{lf} · {len(d)} keys")

    print("== items.json ==")
    p = os.path.join(ROOT, "items.json")
    if not os.path.exists(p):
        err("items.json missing")
    else:
        d = load(p)
        ids = [e["item_id"] for e in d["books"]]
        if ids != [b["item_id"] for b in BOOKS]:
            err("items.json order / ids mismatch")
        else:
            ok(f"items.json · {len(ids)} books")

    print()
    if ERR:
        print(f"FAILED: {len(ERR)} error(s)")
        return 1
    print("ALL OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
