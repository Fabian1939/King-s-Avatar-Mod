"""sheet.py — contact sheet (PNG) + lookbook (HTML) for the Happy silver gear."""
from __future__ import annotations

import base64
import io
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
ACCENT = "#c9a2ff"


def font(size, bold=False):
    try:
        f = ImageFont.load_default(size=size)
    except Exception:
        f = ImageFont.load_default()
    return f


def rounded(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def build_sheet():
    cols, rows = 3, 3
    tw, th = 620, 660
    gap, margin, header, footer = 28, 28, 150, 70
    W = margin * 2 + cols * tw + (cols - 1) * gap
    H = header + margin + rows * th + (rows - 1) * gap + footer
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # header
    d.text((margin, 34), "HAPPY SILVER EQUIPMENT", font=font(54), fill=TXT, stroke_width=1, stroke_fill=TXT)
    d.text((margin, 102), "The King's Avatar  ·  Silver Equipment → Happy  ·  9 items  ·  Minecraft Java 1.21.1 (Fabric)  ·  fan-made voxel models",
           font=font(21), fill=MUTED)

    for i, c in enumerate(CATALOG):
        r, col = divmod(i, cols)
        x0 = margin + col * (tw + gap)
        y0 = header + margin + r * (th + gap)

        rounded(d, (x0, y0, x0 + tw, y0 + th), 20, fill=TILE, outline=TILE_BORDER, width=2)

        iso = Image.open(os.path.join(RAW, f"{c['id']}_iso.png")).convert("RGBA").resize((500, 500), Image.LANCZOS)
        back = Image.open(os.path.join(RAW, f"{c['id']}_back.png")).convert("RGBA").resize((150, 150), Image.LANCZOS)

        img.paste(iso, (x0 + 42, y0 + 14), iso)

        bx, by = x0 + tw - 172, y0 + 356
        rounded(d, (bx, by, bx + 160, by + 160), 22, fill="#171525", outline=TILE_BORDER, width=1)
        img.paste(back, (bx + 5, by + 5), back)

        d.text((x0 + 36, y0 + 536), f"{i + 1:02d}", font=font(26), fill=ACCENT, stroke_width=1, stroke_fill=ACCENT)
        d.text((x0 + 82, y0 + 534), c["title"], font=font(29), fill=TXT, stroke_width=1, stroke_fill=TXT)
        d.text((x0 + 36, y0 + 578), f"{c['owner']}  ·  {c['cls']}  ·  {c['wiki_type']}", font=font(19), fill=MUTED)
        d.text((x0 + 36, y0 + 606), f"→ {c['slot_en']}", font=font(18), fill="#7fd6c9")

        # colour swatches
        sx = x0 + tw - 36 - len(c["colors"]) * 24
        for j, hx in enumerate(c["colors"]):
            d.rounded_rectangle((sx + j * 24, y0 + 582, sx + j * 24 + 18, y0 + 600), radius=4, fill=hx,
                                outline="#0e0c16")

    d.text((margin, H - 46), "assets/happygear/  ·  models/item/*.json (elements)  ·  textures/item/*.png  ·  previews: tools/render.py",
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
        sw = "".join(
            f'<span class="sw" style="background:{hx}" title="{hx}"></span>' for hx in c["colors"]
        )
        cards.append(f"""
    <article class="card">
      <div class="art">
        <img class="iso" src="{iso}" alt="{c['title']} — изометрический рендер">
        <div class="backwrap"><img class="back" src="{back}" alt="{c['title']} — вид сзади"></div>
      </div>
      <div class="meta">
        <div class="num">{i + 1:02d}</div>
        <h2>{c['title']} <span class="ru">/ {c['ru']}</span></h2>
        <p class="who">{c['owner']} · {c['cls']} · <em>{c['wiki_type']}</em></p>
        <p class="desc">{c['desc']}</p>
        <p class="row"><span class="k">слот</span> {c['slot']}</p>
        <p class="row"><span class="k">Trinkets</span> ~ {c['trinket']}</p>
        <p class="row"><span class="k">id</span> <code>happygear:{c['id']}</code></p>
        <p class="row"><span class="k">файлы</span>
          <code>models/item/{c['id']}.json</code> · <code>textures/item/{c['id']}.png</code></p>
        <p class="swatches">{sw}</p>
      </div>
    </article>""")

    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Happy Silver Equipment — 3D-модели для Minecraft</title>
<style>
  :root {{
    --bg: #12101a; --tile: #1c1929; --border: #322d4a; --txt: #f1eefc; --muted: #9d97bb;
    --accent: #c9a2ff; --teal: #7fd6c9;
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
  .note a {{ color: var(--accent); text-decoration: none; }}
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
  .who em {{ color: var(--teal); font-style: normal; }}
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
  footer code {{ font-size: 12.5px; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>Happy Silver Equipment</h1>
    <p class="sub">9 авторских 3D-моделей с текстурами по серебряному снаряжению команды <b>Happy</b>
      из «Аватара короля» — раздел <b>Silver Equipment → Happy</b> фандомной вики
      (<a href="https://the-kings-avatar.fandom.com/wiki/Silver_Equipment" style="color:var(--accent)">The King's Avatar Wikia</a>):
      Windward Formation (Warlock) — 3 предмета, Lord Grim (Unspecialized) — 6 предметов.</p>
    <div class="note">На вики у этих предметов есть только названия и типы (без изображений), поэтому внешний вид
      придуман с нуля в духе игры и официальных артов. Формат: <b>Minecraft Java 1.21.1</b>, обычные item-модели
      (<code>elements</code>) + PNG-атласы, структура <code>assets/happygear/…</code> (замените namespace на modid).
      Подробности подключения — в <code>README.md</code>.</div>
  </header>

  <section class="grid">{''.join(cards)}
  </section>

  <footer>
    • Рендеры: собственный изометрический рендерер (<code>tools/render.py</code>), текстуры и модели собраны скриптами
      <code>tools/mcgen.py</code> + <code>tools/designs_*.py</code>.<br>
    • Пересборка: <code>python3 tools/build.py</code> → <code>python3 tools/preview.py</code> → <code>python3 tools/sheet.py</code>.<br>
    • Фан-арт по мотивам «Аватара короля» (The King's Avatar); права на исходную вселенную принадлежат её авторам.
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
        "pack": "Happy Silver Equipment (The King's Avatar — Silver Equipment → Happy)",
        "namespace": "happygear",
        "minecraft": "Java 1.21.1 (Fabric)",
        "items": [
            {
                "id": c["id"],
                "title": c["title"],
                "title_ru": c["ru"],
                "owner": c["owner"],
                "class": c["cls"],
                "wiki_type": c["wiki_type"],
                "suggested_slot": c["slot"],
                "suggested_trinket": c["trinket"],
                "model": f"assets/happygear/models/item/{c['id']}.json",
                "texture": f"assets/happygear/textures/item/{c['id']}.png",
                "lang_en": f"item.happygear.{c['id']}",
                "lang_ru": f"item.happygear.{c['id']}",
            }
            for c in CATALOG
        ],
    }
    p = os.path.join(ROOT, "items.json")
    with open(p, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("wrote", p)


if __name__ == "__main__":
    build_sheet()
    build_lookbook()
    export_items_json()
