"""sheet.py — contact sheet (PNG) + lookbook (HTML) for the Glory spell books."""
from __future__ import annotations

import base64
import io
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

ROOT = os.path.dirname(HERE)
NS = "glorybooks"
TEX = os.path.join(ROOT, "assets", NS, "textures", "item")
OUT = os.path.join(ROOT, "preview")

from designs_books import BOOKS   # noqa: E402

BG = "#14121c"
TILE = "#1d1a2b"
TILE_BORDER = "#322d4a"
TXT = "#f1eefc"
MUTED = "#9d97bb"
ACCENT = "#ffb37a"
TEAL = "#7fd6c9"

GROUPS = ["Mage", "Swordsman", "Gunner", "Fighter", "Night Walker", "Priest", "Unspecialized"]
GROUP_RU = {
    "Mage": "Маг", "Swordsman": "Мечник", "Gunner": "Стрелок", "Fighter": "Боец",
    "Night Walker": "Ночной странник", "Priest": "Жрец", "Unspecialized": "Бесклассовый",
}
GLYPH_RU = {
    "spear": "копьё", "bolt": "молния", "moon": "полумесяц", "portal": "портал",
    "crossed": "скрещённые клинки", "ghost": "призрак", "axe": "топор",
    "sparksword": "клинок с искрой", "reticle": "прицел", "rocket": "ракета",
    "cog": "шестерня", "bomb": "бомба", "fist": "кулак", "claw": "коготь",
    "bottle": "бутылка", "spiral": "спираль", "dagger": "кинжал", "star": "сюрикен",
    "key": "ключ", "skull": "череп", "cross": "крест", "shield": "щит",
    "bell": "колокол", "sun": "солнце", "umbrella": "зонт",
}


def font(size):
    try:
        return ImageFont.load_default(size=size)
    except Exception:
        return ImageFont.load_default()


def by_group(g):
    return [b for b in BOOKS if b["group"] == g]


def rounded(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def sprite(b, size=128):
    im = Image.open(os.path.join(TEX, b["item_id"] + ".png")).convert("RGBA")
    return im.resize((size, size), Image.NEAREST)


def build_sheet():
    cell_w, cell_h = 300, 186
    cols = 4
    margin = 28
    header = 132
    row_gap = 20
    W = margin * 2 + cols * cell_w

    # height: 6 class rows of 4 + 1 row of 1
    H = header + margin
    for g in GROUPS[:-1]:
        H += cell_h + row_gap + 34
    H += cell_h + row_gap + 34
    H += 46

    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    d.text((margin, 30), "GLORY · CLASS SPELL BOOKS", font=font(50), fill=TXT,
           stroke_width=1, stroke_fill=TXT)
    d.text((margin, 96), "24 class spell books + 1 unspecialized  ·  16x16 pixel art in the style of the "
                         "RPG Series tomes  ·  Minecraft Java 1.21.1 (Fabric)  ·  namespace glorybooks",
           font=font(18), fill=MUTED)

    y = header + margin
    for g in GROUPS:
        books = by_group(g)
        d.text((margin, y), g.upper(), font=font(22), fill=ACCENT, stroke_width=1, stroke_fill=ACCENT)
        y += 34
        for i, b in enumerate(books):
            x0 = margin + i * cell_w
            rounded(d, (x0, y, x0 + cell_w - 14, y + cell_h - 10), 16,
                    fill=TILE, outline=TILE_BORDER, width=2)
            img.paste(sprite(b, 128), (x0 + 14, y + 20), sprite(b, 128))
            tx = x0 + 152
            d.text((tx, y + 26), b["name"], font=font(21), fill=TXT, stroke_width=1, stroke_fill=TXT)
            d.text((tx, y + 56), f"glyph: {b['glyph']}", font=font(15), fill=TEAL)
            d.text((tx, y + 80), b["item_id"], font=font(13), fill=MUTED)
            d.text((tx, y + 100), "16x16  ·  item/generated", font=font(13), fill=MUTED)
        y += cell_h + row_gap

    d.text((margin, H - 38),
           "assets/glorybooks/textures/item/*.png (16x16)  ·  assets/glorybooks/models/item/*.json  "
           "·  assets/glorybooks/lang/{en_us,ru_ru}.json",
           font=font(15), fill=MUTED)

    p = os.path.join(OUT, "sheet.png")
    img.save(p)
    print("wrote", p, img.size)
    return p


def _b64(b, size=128):
    im = sprite(b, size)
    buf = io.BytesIO()
    im.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def build_lookbook():
    sections = []
    for g in GROUPS:
        cards = []
        for b in by_group(g):
            pal = b["palette"]
            sw = "".join(f'<span class="sw" style="background:{c}" title="{c}"></span>'
                         for c in (pal["cover"][0], pal["cover"][1], pal["cover"][2],
                                   pal["accent"][1], pal["trim"][1]))
            cards.append(f"""
      <article class="card">
        <div class="art"><img src="{_b64(b, 160)}" alt="{b['name']} Spell Book"></div>
        <div class="meta">
          <h3>{b['name']}</h3>
          <p class="ru">{b['name_ru']}</p>
          <p class="row"><span class="k">сигил</span> {GLYPH_RU.get(b['glyph'], b['glyph'])}</p>
          <p class="row"><span class="k">id</span> <code>{b['item_id']}</code></p>
          <p class="swatches">{sw}</p>
        </div>
      </article>""")
        sections.append(f"""
    <section>
      <h2>{g} <span class="ru">/ {GROUP_RU[g]}</span></h2>
      <div class="grid">{''.join(cards)}
      </div>
    </section>""")

    html = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Glory · книги заклинаний классов (16×16)</title>
<style>
  :root {{
    --bg: #12101a; --tile: #1c1929; --border: #322d4a; --txt: #f1eefc; --muted: #9d97bb;
    --accent: #ffb37a; --teal: #7fd6c9;
  }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; background: var(--bg); color: var(--txt);
         font-family: "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; line-height: 1.45; }}
  .wrap {{ max-width: 1180px; margin: 0 auto; padding: 36px 24px 80px; }}
  header h1 {{ font-size: 38px; margin: 0 0 6px; letter-spacing: .5px; }}
  header .sub {{ color: var(--muted); font-size: 15.5px; max-width: 900px; }}
  header .sub b {{ color: var(--txt); }}
  .note {{ margin-top: 14px; padding: 12px 16px; background: #1a1727; border: 1px solid var(--border);
           border-radius: 12px; color: var(--muted); font-size: 14px; max-width: 980px; }}
  h2 {{ font-size: 22px; margin: 34px 0 12px; }}
  h2 .ru {{ color: var(--muted); font-weight: 400; font-size: 16px; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px; }}
  .card {{ background: var(--tile); border: 1px solid var(--border); border-radius: 16px; overflow: hidden; }}
  .art {{ background: radial-gradient(120% 90% at 50% 20%, #241f38 0%, #1a1728 60%, #161322 100%);
          padding: 16px 0 6px; text-align: center; }}
  .art img {{ width: 160px; height: 160px; image-rendering: pixelated; }}
  .meta {{ padding: 10px 14px 14px; border-top: 1px solid var(--border); }}
  h3 {{ font-size: 18px; margin: 2px 0 0; }}
  .ru {{ color: var(--muted); margin: 0 0 8px; font-size: 14px; }}
  .row {{ margin: 2px 0; font-size: 13px; color: var(--muted); }}
  .k {{ display: inline-block; min-width: 56px; color: #7f79a0; text-transform: uppercase; font-size: 10.5px;
        letter-spacing: .8px; }}
  code {{ background: #14121f; border: 1px solid var(--border); border-radius: 6px; padding: 1px 6px;
          font-size: 12px; color: #d7cff5; }}
  .swatches {{ margin: 8px 0 0; }}
  .sw {{ display: inline-block; width: 18px; height: 18px; border-radius: 5px; margin-right: 5px;
         border: 1px solid #0e0c16; vertical-align: middle; }}
  footer {{ margin-top: 36px; color: var(--muted); font-size: 13px; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>Glory · книги заклинаний классов</h1>
    <p class="sub">25 книг: <b>24 класса Glory</b> (6 базовых классов × 4 подкласса) и одна
      книга для <b>бесклассового персонажа</b>. Формат — <b>16×16</b>, как книги заклинаний
      из модов серии <b>RPG Series</b> (Wizards, Paladins &amp; Priests, Archers, Rogues):
      ромбовидный том, обложка с цветом класса, светящийся сигил, книжный блок страниц снизу,
      металлические наугольники на четырёх углах.</p>
    <div class="note">Namespace <code>glorybooks</code>: текстуры — <code>textures/item/&lt;class&gt;_spell_book.png</code>,
      модели — <code>models/item/&lt;class&gt;_spell_book.json</code> (parent <code>minecraft:item/generated</code>),
      переводы — <code>lang/en_us.json</code>, <code>lang/ru_ru.json</code>. Предметы:
      <code>item.glorybooks.&lt;class&gt;_spell_book</code>.</div>
  </header>
{''.join(sections)}
  <footer>
    • Отрисовка: <code>tools/booklib.py</code> (силуэт, градиент обложки, блок страниц, наугольники, сигил)
      + <code>tools/designs_books.py</code> (палитры и 5×5 сигилы 25 книг).<br>
    • Пересборка: <code>python3 tools/build.py</code> → <code>python3 tools/sheet.py</code>.<br>
    • Фан-арт по мотивам «Аватара короля» (The King's Avatar); пиксель-арт оригинальный.
  </footer>
</div>
</body>
</html>"""
    p = os.path.join(OUT, "lookbook.html")
    with open(p, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", p, f"({os.path.getsize(p) / 1024:.0f} KB)")
    return p


if __name__ == "__main__":
    build_sheet()
    build_lookbook()
