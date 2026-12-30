"""validate.py — sanity checks for baked models/textures."""
from __future__ import annotations

import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NS = "silvergear"
MDL = os.path.join(ROOT, "assets", NS, "models", "item")
TEX = os.path.join(ROOT, "assets", NS, "textures", "item")

FACES = {"north", "south", "west", "east", "up", "down"}


def main():
    ok = True
    files = sorted(f for f in os.listdir(MDL) if f.endswith(".json"))
    for fn in files:
        name = fn[:-5]
        path = os.path.join(MDL, fn)
        m = json.load(open(path, encoding="utf-8"))
        errs = []
        if "elements" not in m or not m["elements"]:
            errs.append("no elements")
        if "textures" not in m or "0" not in m["textures"] or "particle" not in m["textures"]:
            errs.append("textures incomplete")
        if m.get("textures", {}).get("0") != f"{NS}:item/{name}":
            errs.append("texture ref mismatch")
        for ei, el in enumerate(m.get("elements", [])):
            fr, to = el["from"], el["to"]
            for a in range(3):
                if not (-16 <= fr[a] < to[a] <= 32):
                    errs.append(f"el{ei} bad coords axis {a}: {fr}..{to}")
            if set(el["faces"]) != FACES:
                errs.append(f"el{ei} faces set != 6")
            for fname, fd in el["faces"].items():
                uv = fd.get("uv")
                if not uv or len(uv) != 4:
                    errs.append(f"el{ei} {fname} bad uv")
                    continue
                if uv[0] < 0 or uv[1] < 0 or uv[2] > 16.0001 or uv[3] > 16.0001:
                    errs.append(f"el{ei} {fname} uv out of 0..16: {uv}")
                if uv[2] <= uv[0] or uv[3] <= uv[1]:
                    errs.append(f"el{ei} {fname} empty uv: {uv}")
                if fd.get("texture") != "#0":
                    errs.append(f"el{ei} {fname} texture ref {fd.get('texture')}")
            rot = el.get("rotation")
            if rot:
                if rot.get("axis") not in ("x", "y", "z") or rot.get("angle") not in (-45, -22.5, 22.5, 45):
                    errs.append(f"el{ei} illegal rotation {rot}")
                if len(rot.get("origin", [])) != 3:
                    errs.append(f"el{ei} bad rotation origin")
        tpath = os.path.join(TEX, name + ".png")
        if not os.path.exists(tpath):
            errs.append("texture file missing")
        else:
            im = Image.open(tpath)
            if im.mode != "RGB":
                errs.append(f"texture mode {im.mode}")
            w, h = im.size
            if w != h or w % 16:
                errs.append(f"texture size {w}x{h}")
            if w > 256:
                errs.append("texture too big")
        status = "OK " if not errs else "ERR"
        print(f"[{status}] {name:22s} elements={len(m.get('elements', [])):3d} "
              f"texture={Image.open(tpath).size if os.path.exists(tpath) else '-'}")
        for e in errs:
            ok = False
            print("      -", e)
    print("ALL OK" if ok else "ERRORS FOUND")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
