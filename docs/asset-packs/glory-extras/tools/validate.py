"""validate.py — sanity checks for glory-extras assets."""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from catalog import CATALOG

ROOT = os.path.dirname(HERE)
NS = "glorygear"
A = os.path.join(ROOT, "assets", NS)
ERR = []


def err(msg):
    ERR.append(msg)
    print("  ERR:", msg)


def ok(msg):
    print("  ok :", msg)


def load_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def check_model(mp, kind):
    if not os.path.exists(mp):
        err(f"missing model {os.path.relpath(mp, ROOT)}")
        return
    m = load_json(mp)
    if "elements" not in m:
        err(f"{os.path.basename(mp)}: no elements")
        return
    tex = m.get("textures", {})
    for k, v in tex.items():
        if v.startswith("minecraft:"):
            continue
        ns, rest = v.split(":")
        p = os.path.join(A, "textures", os.path.join(*rest.split("/")) + ".png")
        if not os.path.exists(p):
            err(f"{os.path.basename(mp)}: texture {v} not found")
    for el in m["elements"]:
        f = el["faces"]
        if not f:
            err(f"{os.path.basename(mp)}: element without faces")
        for fk, fv in f.items():
            if fv.get("texture", "").lstrip("#") not in tex:
                err(f"{os.path.basename(mp)}: face refs unknown texture {fv.get('texture')}")
    ok(f"{os.path.relpath(mp, ROOT)} · {len(m['elements'])} elements · {len(tex)} tex")


def main():
    print("== items ==")
    for c in CATALOG:
        cid = c["id"]
        if c["kind"] == "block":
            bs = os.path.join(A, "blockstates", cid + ".json")
            bm = os.path.join(A, "models", "block", cid + ".json")
            im = os.path.join(A, "models", "item", cid + ".json")
            tp = os.path.join(A, "textures", "block", cid + ".png")
            for p in (bs, bm, im, tp):
                if not os.path.exists(p):
                    err(f"missing {os.path.relpath(p, ROOT)}")
            if os.path.exists(bs):
                d = load_json(bs)
                vs = d.get("variants", {})
                if set(vs) != {"facing=north", "facing=east", "facing=south", "facing=west"}:
                    err("blockstate variants mismatch: " + ", ".join(sorted(vs)))
                for k, v in vs.items():
                    if v["model"] != f"{NS}:block/{cid}":
                        err(f"blockstate {k} → {v['model']}")
                ok("blockstate · 4 facings")
            if os.path.exists(im):
                d = load_json(im)
                if d.get("parent") != f"{NS}:block/{cid}":
                    err("block item model parent wrong")
                else:
                    ok("item model → block model")
            check_model(bm, "block")
        else:
            mp = os.path.join(A, "models", "item", cid + ".json")
            tp = os.path.join(A, "textures", "item", cid + ".png")
            if not os.path.exists(tp):
                err(f"missing {os.path.relpath(tp, ROOT)}")
            check_model(mp, "item")

    print("== lang ==")
    for langfile in ("en_us.json", "ru_ru.json"):
        p = os.path.join(A, "lang", langfile)
        if not os.path.exists(p):
            err(f"missing lang/{langfile}")
            continue
        d = load_json(p)
        missing = [f"item.{NS}.{c['id']}" for c in CATALOG if f"item.{NS}.{c['id']}" not in d]
        if missing:
            err(f"{langfile}: missing {missing}")
        else:
            ok(f"lang/{langfile} · {len(d)} keys")

    print("== items.json ==")
    p = os.path.join(ROOT, "items.json")
    if os.path.exists(p):
        d = load_json(p)
        ids = [i["id"] for i in d["items"]]
        if ids != [c["id"] for c in CATALOG]:
            err("items.json id list mismatch")
        else:
            ok(f"items.json · {len(ids)} items")
    else:
        err("items.json missing")

    print()
    if ERR:
        print(f"FAILED: {len(ERR)} error(s)")
        return 1
    print("ALL OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
