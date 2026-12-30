"""build.py — bake models for selected (or all) items into the mod asset tree."""
from __future__ import annotations

import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

ROOT = os.path.dirname(HERE)                      # .../happy-silver-gear
NS = "happygear"
TEX_DIR = os.path.join(ROOT, "assets", NS, "textures", "item")
MDL_DIR = os.path.join(ROOT, "assets", NS, "models", "item")

REGISTRY = [
    ("hood_of_sins",        "designs_windward", "build_hood_of_sins"),
    ("endless_sorrows",     "designs_windward", "build_endless_sorrows"),
    ("soulful_short_boots", "designs_windward", "build_soulful_short_boots"),
    ("ghost_spirit_armor",  "designs_lordgrim", "build_ghost_spirit_armor"),
    ("folding_cloud_boots", "designs_lordgrim", "build_folding_cloud_boots"),
    ("continuous_thunder",  "designs_lordgrim", "build_continuous_thunder"),
    ("dust_dawn",           "designs_lordgrim", "build_dust_dawn"),
    ("shattered_divinity",  "designs_lordgrim", "build_shattered_divinity"),
    ("hurricane_ring",      "designs_lordgrim", "build_hurricane_ring"),
]


def main(names=None):
    ok = 0
    for key, modname, fn in REGISTRY:
        if names and key not in names:
            continue
        try:
            mod = importlib.import_module(modname)
        except ModuleNotFoundError:
            print(f"[skip] {key}: module {modname} not found")
            continue
        fn_obj = getattr(mod, fn, None)
        if fn_obj is None:
            print(f"[skip] {key}: builder missing")
            continue
        item = fn_obj()
        item.bake(out_dir=TEX_DIR, out_json_dir=MDL_DIR)
        ok += 1
    print(f"built {ok} item(s) -> {os.path.relpath(TEX_DIR, ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
