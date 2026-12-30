"""sheet.py — contact sheet (PNG) + lookbook (HTML) + items.json for glory-extras."""
from __future__ import annotations

import base64
import io
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from catalog import CATALOG

ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "preview", "raw")
OUT = os.path.join(ROOT, "preview")

BG = "#14121c"
TILE = "#1d1a2b"
TILE_BORDER = "#322d4a"
TXT = "#f1eefc"
MUTED = "#9d97bb"
ACCENT = "#ffb37a"
TEAL = "#7fd6c9"


def font(size, bold=False):
    try:
        f = ImageFont.load_default(size=size)
    except Exception:
        f = ImageFont.load_default()
    return f


def rounded(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def build_sheet():
    cols = 3
    rows = math.ceil(len(CATALOG) / cols)
    tw, th = 620, 660
    gap, margin, header, footer = 28, 28, 150, 70
    W = margin * 2 + cols * tw + (cols - 1) * gap
    H = header + margin + rows * th + (rows - 1) * gap + footer
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.text((margin, 34), "GLORY · EXTRAS", font=font(54), fill=TXT, stroke_width=1, stroke_fill=TXT)
    d.text((margin, 102), "The King's Avatar  ·  account card, 4 ammo types, mechanic's table"
                          "  ·  Minecraft Java 1.21.1 (Fabric)  ·  fan-made voxel models",
           font=font(21), fill=MUTED)

    for i, c in enumerate(CATALOG):
        r, col = divmod(i, cols)
        x0 = margin + col * (tw + gap)
        y0 = header + margin + r * (th + gap)

        rounded(d, (x0, y0, x0 + tw, y0 + th), 20, fill=TILE, outline=TILE_BORDER, width=2)

        iso = Image.open(os.path.join(RAW, f"{c['id']}_iso.png")).convert("RGBA").resize((430, 430), Image.LANCZOS)
        back = Image.open(os.path.join(RAW, f"{c['id']}_back.png")).convert("RGBA").resize((150, 150), Image.LANCZOS)

        img.paste(iso, (x0 + 18, y0 + 30), iso)

        bx, by = x0 + tw - 168, y0 + 300
        rounded(d, (bx, by, bx + 160, by + 160), 22, fill="#171525", outline=TILE_BORDER, width=1)
        img.paste(back, (bx + 5, by + 5), back)

        d.text((x0 + 36, y0 + 536), f"{i + 1:02d}", font=font(26), fill=ACCENT, stroke_width=1, stroke_fill=ACCENT)
        d.text((x0 + 82, y0 + 534), c["title"], font=font(29), fill=TXT, stroke_width=1, stroke_fill=TXT)
        d.text((x0 + 36, y0 + 578), c["tag"], font=font(19), fill=MUTED)
        d.text((x0 + 36, y0 + 606), f"glorygear:{c['id']}", font=font(18), fill=TEAL)

        sx = x0 + tw - 36 - len(c["colors"]) * 24
        for j, hx in enumerate(c["colors"]):
            d.rounded_rectangle((sx + j * 24, y0 + 582, sx + j * 24 + 18, y0 + 600), radius=4, fill=hx,
                                outline="#0e0c16")

    d.text((margin, H - 46),
           "assets/glorygear/  ·  models/item/*.json  ·  models/block/mechanics_table.json  ·  blockstates/  ·  textures/{item,block}/*.png",
           font=font(18), fill=MUTED)

    p = os.path.join(OUT, "sheet.png")
    img.save(p)
    print("wrote", p)
    return p


def _b64(path, size=None):
    im = Image.open(path).convert("RGBA")
    if size:
        im = im.resize((size, size), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def build_lookbook():
    cards = []
    for i, c in enumerate(CATALOG):
        iso = _b64(os.path.join(RAW, f"{c['id']}_iso.png"), 460)
        back = _b64(os.path.join(RAW, f"{c['id']}_back.png"), 190)
        sw = "".join(f'<span class="sw" style="background:{hx}" title="{hx}"></span>' for hx in c["colors"])
        if c["kind"] == "block":
            files = (f'<code>models/block/{c["id"]}.json</code> · <code>blockstates/{c["id"]}.json</code> · '
                     f'<code>textures/block/{c["id"]}.png</code>')
        else:
            files = (f'<code>models/item/{c["id"]}.json</code> · '
                     f'<code>textures/item/{c["id"]}.png</code>')
        cards.append(f"""
    <article class="card">
      <div class="art">
        <img class="iso" src="{iso}" alt="{c['title']} — изометрический рендер">
        <div class="backwrap"><img class="back" src="{back}" alt="{c['title']} — вид сзади"></div>
      </div>
      <div class="meta">
        <div class="num">{i + 1:02d}</div>
        <h2>{c['title']} <span class="ru">/ {c['ru']}</span></h2>
        <p class="who">{c['tag']}</p>
        <p class="desc">{c['desc']}</p>
        <p class="row"><span class="k">id</span> <code>glorygear:{c['id']}</code></p>
        <p class="row"><span class="k">файлы</span> {files}</p>
        <p class="swatches">{sw}</p>
      </div>
    </article>""")

    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Glory extras — 3D-модели для Minecraft</title>
<style>
  :root {{
    --bg: #12101a; --tile: #1c1929; --border: #322d4a; --txt: #f1eefc; --muted: #9d97bb;
    --accent: #ffb37a; --teal: #7fd6c9;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--bg); color: var(--txt);
         font-family: "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; line-height: 1.45; }}
  .wrap {{ max-width: 1280px; margin: 0 auto; padding: 36px 24px 80px; }}
  header h1 {{ font-size: 40px; margin: 0 0 6px; letter-spacing: .5px; }}
  header .sub {{ color: var(--muted); font-size: 16px; max-width: 900px; }}
  header .sub b {{ color: var(--txt); }}
  .note {{ margin-top: 14px; padding: 12px 16px; background: #1a1727; border: 1px solid var(--border);
           border-radius: 12px; color: var(--muted); font-size: 14px; max-width: 980px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(380px, 1fr)); gap: 20px; margin-top: 28px; }}
  .card {{ background: var(--tile); border: 1px solid var(--border); border-radius: 18px; overflow: hidden;
           display: flex; flex-direction: column; }}
  .art {{ position: relative; background: radial-gradient(120% 90% at 50% 20%, #241f38 0%, #1a1728 60%, #161322 100%);
          padding: 14px 14px 0; }}
  .iso {{ display: block; width: 100%; max-width: 460px; margin: 0 auto; }}
  .backwrap {{ position: absolute; right: 14px; bottom: 10px; width: 120px; height: 120px; border-radius: 16px;
               background: #14121f; border: 1px solid var(--border); display: flex; align-items: center;
               justify-content: center; }}
  .back {{ width: 112px; height: 112px; }}
  .meta {{ padding: 14px 18px 18px; border-top: 1px solid var(--border); position: relative; }}
  .num {{ position: absolute; right: 16px; top: -34px; font-size: 22px; font-weight: 700; color: var(--accent);
          background: #14121f; border: 1px solid var(--border); border-radius: 10px; padding: 2px 9px; }}
  h2 {{ font-size: 21px; margin: 4px 0 2px; }}
  h2 .ru {{ color: var(--muted); font-weight: 400; font-size: 16px; }}
  .who {{ color: var(--muted); margin: 0 0 8px; font-size: 14px; }}
  .desc {{ font-size: 14.5px; margin: 0 0 10px; color: #d9d4ef; }}
  .row {{ margin: 3px 0; font-size: 13.5px; color: var(--muted); }}
  .k {{ display: inline-block; min-width: 70px; color: #7f79a0; text-transform: uppercase; font-size: 11px;
        letter-spacing: .8px; }}
  code {{ background: #14121f; border: 1px solid var(--border); border-radius: 6px; padding: 1px 6px;
          font-size: 12.5px; color: #d7cff5; }}
  .swatches {{ margin: 10px 0 0; }}
  .sw {{ display: inline-block; width: 22px; height: 22px; border-radius: 6px; margin-right: 6px;
         border: 1px solid #0e0c16; vertical-align: middle; }}
  footer {{ margin-top: 36px; color: var(--muted); font-size: 13.5px; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>Glory — extras</h1>
    <p class="sub">6 ассетов по «Аватару короля»: <b>карточка персонажа Glory</b>,
      <b>Pistol Ammo</b>, <b>Rifle Ammo</b>, <b>Machine Gun Ammo</b>, <b>Hand Cannon Ammo</b>
      и <b>стол механика</b> (блок). Формат: <b>Minecraft Java 1.21.1</b>, namespace
      <code>glorygear</code> — item-модели (<code>elements</code>) + PNG-атласы; стол —
      block-модель + blockstate (4 фейсинга) + item-модель-наследник.</p>
    <div class="note">Стол механика — блок 16×16×16 (фронт — север): <code>blockstates/mechanics_table.json</code>
      с вариантами <code>facing=north/east/south/west</code>, модель
      <code>models/block/mechanics_table.json</code> (parent <code>minecraft:block/block</code>),
      item-модель <code>models/item/mechanics_table.json</code> ссылается на неё как parent.
      Остальные пять — обычные item-модели, отцентрированные на пивот (8, 8, 8).</div>
  </header>

  <section class="grid">{''.join(cards)}
  </section>

  <footer>
    • Рендеры: собственный изометрический рендерер (<code>tools/render.py</code>); модели и текстуры — скрипты
      <code>tools/mcgen.py</code> + <code>tools/designs_extras.py</code>.<br>
    • Пересборка: <code>python3 tools/build.py</code> → <code>python3 tools/preview.py</code> → <code>python3 tools/sheet.py</code>.<br>
    • Фан-арт по мотивам «Аватара короля» (The King's Avatar); 3D-модели оригинальные.
  </footer>
</div>
</body>
</html>"""
    p = os.path.join(OUT, "lookbook.html")
    with open(p, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", p, f"({os.path.getsize(p) / 1024:.0f} KB)")
    return p


def export_items_json():
    import json
    out = {
        "pack": "Glory extras (The King's Avatar): account card, ammo, mechanic's table",
        "namespace": "glorygear",
        "minecraft": "Java 1.21.1 (Fabric)",
        "items": [],
    }
    for c in CATALOG:
        if c["kind"] == "block":
            out["items"].append({
                "id": c["id"], "title": c["title"], "title_ru": c["ru"], "kind": "block",
                "block_model": f"assets/glorygear/models/block/{c['id']}.json",
                "blockstate": f"assets/glorygear/blockstates/{c['id']}.json",
                "item_model": f"assets/glorygear/models/item/{c['id']}.json",
                "texture": f"assets/glorygear/textures/block/{c['id']}.png",
                "lang_en": f"item.glorygear.{c['id']}",
                "lang_ru": f"item.glorygear.{c['id']}",
            })
        else:
            out["items"].append({
                "id": c["id"], "title": c["title"], "title_ru": c["ru"], "kind": "item",
                "model": f"assets/glorygear/models/item/{c['id']}.json",
                "texture": f"assets/glorygear/textures/item/{c['id']}.png",
                "lang_en": f"item.glorygear.{c['id']}",
                "lang_ru": f"item.glorygear.{c['id']}",
            })
    p = os.path.join(ROOT, "items.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("wrote", p)


if __name__ == "__main__":
    build_sheet()
    build_lookbook()
    export_items_json()
