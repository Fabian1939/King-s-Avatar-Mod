#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Glory Anim · шаг 1: конвертация Java-моделей (block/item JSON + PNG из прошлых частей)
в формат GeckoLib 4 (geometry 1.12.0, раскладка geo/item + geo/block).

Правила конвертации — те же, что в Bedrock-кодеке Blockbench (js/formats/bedrock/bedrock.js):

  * ось X в Bedrock-геометрии зеркальна:  origin.x = -(from.x + size.x)
  * поворот вокруг X и Y меняет знак, вокруг Z — нет
  * pivot = -относительный pivot (с учётом центрирования)
  * per-face UV:  north/south/east/west:  uv = [u1, v1],            uv_size = [w, h]
                  up / down:               uv = [u1 + w, v1 + h],    uv_size = [-w, -h]
  * предметы центрируются сдвигом (-8, -8, -8); блок — только X/Z (-8, 0, -8)
  * UV в Java-модели заданы в долях 0..16 → переводятся в пиксели: px = uv * tex / 16

Результат:
  assets/glorygeo/geo/item/<id>.geo.json      (95 файлов)
  assets/glorygeo/geo/block/<id>.geo.json     (1: mechanics_table)
  assets/glorygeo/textures/item/<id>.png      (копии атласов)
  assets/glorygeo/textures/block/<id>.png
  index.json                                  (реестр: id, категория, файлы, число кубов)
"""
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
WS = os.path.dirname(PROJ)

NS = "glorygeo"
OUT = os.path.join(PROJ, "assets", NS)

# ---------------------------------------------------------------- категории (для анимаций)
# weapon_type (silver-weapons) -> категория GeckoLib-анимации
WT_CAT = {
    "Light Saber": "sword", "Tachi": "sword", "Short Sword": "sword", "Ninjato": "sword",
    "Great Sword": "greatsword",
    "Dual Swords": "dual",
    "Battle Lance": "spear",
    "Scythe": "scythe",
    "Plate Shield": "shield",
    "Dagger": "dagger",
    "Magic Staff": "staff", "Sceptre": "staff", "Cane": "staff", "Broom": "staff", "Cross": "staff",
    "Glove": "fist", "Claw": "fist", "Tonfa": "fist",
    "Automatic Pistol": "pistol", "Left Revolver": "pistol", "Right Revolver": "pistol",
    "Rifle": "rifle",
    "Hand Cannon": "cannon",
    "12 Forms + Mechanical Box": "umbrella",
}


def weapon_cat(wt: str) -> str:
    if wt.startswith("Umbrella form"):
        sub = wt.split("·", 1)[1].strip()
        if sub == "Mechanical Box":
            return "umbrella"
        if sub in WT_CAT:
            return WT_CAT[sub]
        return "sword"
    return WT_CAT.get(wt, "sword")


# ---------------------------------------------------------------- источники
def load_sources():
    out = []
    for proj, key, kind_default in (
        ("happy-silver-gear", "items", "item"),
        ("silver-weapons", "items", "item"),
        ("glory-extras", "items", None),
        ("glory-books", "books", "item"),
    ):
        data = json.load(open(os.path.join(WS, proj, "items.json"), encoding="utf-8"))[key]
        for it in data:
            if proj == "glory-books":
                aid = it["item_id"]
                cat = "book"
                model = it["model"]
                tex = it["texture"]
                kind = "item"
            else:
                aid = it["id"]
                kind = it.get("kind", kind_default or "item")
                if proj == "happy-silver-gear":
                    cat = "armor"
                elif proj == "silver-weapons":
                    cat = weapon_cat(it.get("weapon_type", ""))
                else:  # glory-extras
                    if kind == "block":
                        cat = "table"
                    elif aid == "character_card":
                        cat = "card"
                    else:
                        cat = "ammo"
                if kind == "block":
                    model = it["block_model"]
                    tex = it["texture"]
                else:
                    model = it.get("model") or it.get("item_model")
                    tex = it["texture"]
            out.append(dict(id=aid, project=proj, kind=kind, category=cat,
                            model=model, texture=tex,
                            title=it.get("title") or it.get("name"),
                            title_ru=it.get("title_ru") or it.get("name_ru")))
    return out


# ---------------------------------------------------------------- конвертация
def r4(v):
    """округление до 3 знаков без -0.0"""
    x = round(float(v), 3)
    return 0.0 if x == 0 else x


def tex_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    return w, h


def conv_face(face, tw, th, flip):
    """uv -> (uv, uv_size) в пикселях. flip=True для up/down (bedrock-конвенция)."""
    u1, v1, u2, v2 = face["uv"]
    u = u1 * tw / 16.0
    v = v1 * th / 16.0
    w = (u2 - u1) * tw / 16.0
    h = (v2 - v1) * th / 16.0
    if flip:
        return {"uv": [r4(u + w), r4(v + h)], "uv_size": [r4(-w), r4(-h)]}
    return {"uv": [r4(u), r4(v)], "uv_size": [r4(w), r4(h)]}


def conv_cube(el, tw, th, cshift):
    """element Java -> cube Bedrock/GeckoLib."""
    cx, cy, cz = cshift
    fx, fy, fz = el["from"]
    tx, ty, tz = el["to"]
    size = [r4(tx - fx), r4(ty - fy), r4(tz - fz)]
    cube = {
        "origin": [r4(cx - tx), r4(fy - cy), r4(fz - cz)],
        "size": size,
        "uv": {},
    }
    for fname, face in el["faces"].items():
        cube["uv"][fname] = conv_face(face, tw, th, fname in ("up", "down"))
    rot = el.get("rotation")
    if rot:
        ox, oy, oz = rot["origin"]
        a = rot["angle"]
        axis = rot["axis"]
        if axis == "x":
            rv = [-a, 0, 0]
        elif axis == "y":
            rv = [0, -a, 0]
        else:
            rv = [0, 0, a]
        cube["pivot"] = [r4(cx - ox), r4(oy - cy), r4(oz - cz)]
        cube["rotation"] = [r4(rv[0]), r4(rv[1]), r4(rv[2])]
    return cube


def build_geo(aid, cubes, tw, th, is_block):
    desc = {
        "identifier": "geometry.%s.%s" % (NS, aid),
        "texture_width": tw,
        "texture_height": th,
        "visible_bounds_width": 3.0,
        "visible_bounds_height": 3.5,
        "visible_bounds_offset": [0.0, 1.5, 0.0],
    }
    if is_block:
        desc["visible_bounds_offset"] = [0.0, 1.0, 0.0]
    return {
        "format_version": "1.12.0",
        "minecraft:geometry": [{
            "description": desc,
            "bones": [
                {"name": "root", "pivot": [0, 0, 0]},
                {"name": "main", "parent": "root", "pivot": [0, 0, 0], "cubes": cubes},
            ],
        }],
    }


def card_geo(aid, trans_px):
    """Книги (25 PNG 16x16, item/generated) -> плоская карта 16x16x1 (1 px толщины)."""
    u, v = trans_px
    face_uv = {"uv": [r4(u), r4(v)], "uv_size": [1, 1]}
    updown = {"uv": [r4(u + 1), r4(v + 1)], "uv_size": [-1, -1]}
    full = {"uv": [0, 0], "uv_size": [16, 16]}
    cube = {
        "origin": [-8.0, -8.0, -0.5],
        "size": [16.0, 16.0, 1.0],
        "uv": {
            "north": dict(full),
            "south": dict(full),
            "east": dict(face_uv), "west": dict(face_uv),
            "up": dict(updown), "down": dict(updown),
        },
    }
    return build_geo(aid, [cube], 16, 16, False)


def transparent_px(png_path):
    """координаты прозрачного пикселя (для боковых граней книг)."""
    from PIL import Image
    im = Image.open(png_path).convert("RGBA")
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            if px[x, y][3] == 0:
                return (x, y)
    return (0, 0)


def main():
    src = load_sources()
    os.makedirs(os.path.join(OUT, "geo", "item"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "geo", "block"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "textures", "item"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "textures", "block"), exist_ok=True)

    index = []
    for s in src:
        aid = s["id"]
        kind = s["kind"]
        model_path = os.path.join(WS, s["project"], s["model"])
        tex_path = os.path.join(WS, s["project"], s["texture"])
        tw, th = tex_size(tex_path)
        md = json.load(open(model_path, encoding="utf-8"))
        els = md.get("elements")
        if els:
            cshift = (8, 0, 8) if kind == "block" else (8, 8, 8)
            cubes = [conv_cube(e, tw, th, cshift) for e in els]
            geo = build_geo(aid, cubes, tw, th, kind == "block")
            ncubes = len(cubes)
        else:
            geo = card_geo(aid, transparent_px(tex_path))
            ncubes = 1
        sub = "block" if kind == "block" else "item"
        geo_rel = "assets/%s/geo/%s/%s.geo.json" % (NS, sub, aid)
        geo_path = os.path.join(PROJ, geo_rel)
        with open(geo_path, "w", encoding="utf-8") as f:
            json.dump(geo, f, separators=(",", ":"), ensure_ascii=False)
        # текстура
        tex_dst = os.path.join(OUT, "textures", sub, aid + ".png")
        shutil.copyfile(tex_path, tex_dst)
        index.append({
            "id": aid,
            "title": s["title"],
            "title_ru": s["title_ru"],
            "project": s["project"],
            "kind": kind,
            "category": "book" if not els else s["category"],
            "geo": geo_rel,
            "texture": "assets/%s/textures/%s/%s.png" % (NS, sub, aid),
            "cubes": ncubes,
            "tex_size": [tw, th],
        })

    with open(os.path.join(PROJ, "index.json"), "w", encoding="utf-8") as f:
        json.dump({"pack": "Glory Anim", "namespace": NS,
                   "minecraft": "Java 1.21.1 (Fabric) · GeckoLib 4.7.x",
                   "models": index}, f, ensure_ascii=False, indent=1)

    print("models:", len(index), "| cubes:", sum(x["cubes"] for x in index))
    from collections import Counter
    print("kind:", dict(Counter(x["kind"] for x in index)))
    print("category:", dict(Counter(x["category"] for x in index)))
    print("kinds of tex sizes:", dict(Counter(tuple(x["tex_size"]) for x in index)))


if __name__ == "__main__":
    main()
