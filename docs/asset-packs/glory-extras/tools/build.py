"""build.py — bake glory-extras models (5 items + 1 block) into the mod asset tree."""
from __future__ import annotations

import importlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

ROOT = os.path.dirname(HERE)                      # .../glory-extras
NS = "glorygear"
A = os.path.join(ROOT, "assets", NS)
TEX_ITEM = os.path.join(A, "textures", "item")
TEX_BLK = os.path.join(A, "textures", "block")
MDL_ITEM = os.path.join(A, "models", "item")
MDL_BLK = os.path.join(A, "models", "block")
BLOCKSTATES = os.path.join(A, "blockstates")

REGISTRY = [
    ("character_card",   "designs_extras", "build_character_card",   "item"),
    ("pistol_ammo",      "designs_extras", "build_pistol_ammo",      "item"),
    ("rifle_ammo",       "designs_extras", "build_rifle_ammo",       "item"),
    ("machine_gun_ammo", "designs_extras", "build_machine_gun_ammo", "item"),
    ("hand_cannon_ammo", "designs_extras", "build_hand_cannon_ammo", "item"),
    ("mechanics_table",  "designs_extras", "build_mechanics_table",  "block"),
]


def finish_block(name):
    """turn the baked model into a proper block model + blockstate + block item model"""
    bp = os.path.join(MDL_BLK, name + ".json")
    with open(bp, encoding="utf-8") as f:
        m = json.load(f)
    m.pop("display", None)                    # block items inherit display from block/block
    m["parent"] = "minecraft:block/block"
    m["textures"] = {"0": f"{NS}:block/{name}", "particle": f"{NS}:block/{name}"}
    with open(bp, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=2)
    # block item model -> block model
    with open(os.path.join(MDL_ITEM, name + ".json"), "w", encoding="utf-8") as f:
        json.dump({"parent": f"{NS}:block/{name}"}, f, indent=2)
    # blockstate: 4 horizontal facings (front = north)
    bs = {"variants": {
        "facing=north": {"model": f"{NS}:block/{name}"},
        "facing=east": {"model": f"{NS}:block/{name}", "y": 90},
        "facing=south": {"model": f"{NS}:block/{name}", "y": 180},
        "facing=west": {"model": f"{NS}:block/{name}", "y": 270},
    }}
    os.makedirs(BLOCKSTATES, exist_ok=True)
    with open(os.path.join(BLOCKSTATES, name + ".json"), "w", encoding="utf-8") as f:
        json.dump(bs, f, indent=2)


def main(names=None):
    ok = 0
    for key, modname, fn, kind in REGISTRY:
        if names and key not in names:
            continue
        mod = importlib.import_module(modname)
        item = getattr(mod, fn)()
        if kind == "block":
            item.bake(out_dir=TEX_BLK, out_json_dir=MDL_BLK)
            finish_block(key)
        else:
            item.bake(out_dir=TEX_ITEM, out_json_dir=MDL_ITEM)
        ok += 1
    print(f"built {ok} asset(s) -> {os.path.relpath(A, ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
