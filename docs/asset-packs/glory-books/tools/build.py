"""build.py — render the 25 Glory spell book textures and write the asset tree.

Outputs (namespace glorybooks):
  assets/glorybooks/textures/item/<class>_spell_book.png   (16x16 RGBA)
  assets/glorybooks/models/item/<class>_spell_book.json    (item/generated)
  assets/glorybooks/lang/en_us.json, ru_ru.json
  items.json
"""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from booklib import draw_book, save_png            # noqa: E402
from designs_books import BOOKS                    # noqa: E402

ROOT = os.path.dirname(HERE)
NS = "glorybooks"
A = os.path.join(ROOT, "assets", NS)
TEX = os.path.join(A, "textures", "item")
MDL = os.path.join(A, "models", "item")
LANG = os.path.join(A, "lang")


def main(only=None):
    for d in (TEX, MDL, LANG):
        os.makedirs(d, exist_ok=True)

    en, ru = {}, {}
    entries = []
    for b in BOOKS:
        if only and b["id"] not in only:
            continue
        item_id = b["item_id"]
        arr = draw_book(b["palette"], b["glyph_art"])
        save_png(arr, os.path.join(TEX, item_id + ".png"))

        model = {
            "parent": "minecraft:item/generated",
            "textures": {"layer0": f"{NS}:item/{item_id}"},
        }
        with open(os.path.join(MDL, item_id + ".json"), "w", encoding="utf-8") as f:
            json.dump(model, f, indent=2)

        en_name = f"{b['name']} Spell Book"
        ru_name = f"Книга заклинаний: {b['name_ru']}"
        en[f"item.{NS}.{item_id}"] = en_name
        ru[f"item.{NS}.{item_id}"] = ru_name
        entries.append({
            "id": b["id"], "item_id": item_id, "name": b["name"], "name_ru": b["name_ru"],
            "group": b["group"], "glyph": b["glyph"],
            "texture": f"assets/{NS}/textures/item/{item_id}.png",
            "model": f"assets/{NS}/models/item/{item_id}.json",
            "lang": f"item.{NS}.{item_id}", "en": en_name, "ru": ru_name,
        })

    with open(os.path.join(LANG, "en_us.json"), "w", encoding="utf-8") as f:
        json.dump(en, f, ensure_ascii=False, indent=2)
    with open(os.path.join(LANG, "ru_ru.json"), "w", encoding="utf-8") as f:
        json.dump(ru, f, ensure_ascii=False, indent=2)

    if not only:
        out = {
            "pack": "Glory class spell books (The King's Avatar, RPG Series style 16x16 tomes)",
            "namespace": NS,
            "minecraft": "Java 1.21.1 (Fabric)",
            "books": entries,
        }
        with open(os.path.join(ROOT, "items.json"), "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)

    print(f"built {len(entries)} book(s) -> assets/{NS}/ (textures/item, models/item, lang)")


if __name__ == "__main__":
    main(sys.argv[1:] or None)
