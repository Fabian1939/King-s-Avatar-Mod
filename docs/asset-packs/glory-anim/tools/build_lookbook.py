#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Сборка preview/lookbook.html: карточки с GIF-превью 20 PA-анимаций (GIF вшиты data-URI,
внешних ресурсов нет) + таблица «категория модели → рекомендуемая анимация» из index.json."""
import base64
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
PREV = os.path.join(PROJ, "preview")

CAT_ANIM = {
    "sword": "attack_sword", "greatsword": "attack_greatsword", "dual": "attack_dual",
    "spear": "attack_spear", "scythe": "attack_scythe", "shield": "attack_shield",
    "pistol": "attack_pistol", "rifle": "attack_rifle", "cannon": "attack_cannon",
    "umbrella": "attack_umbrella", "fist": "attack_fist", "staff": "attack_staff",
    "dagger": "attack_dagger", "ammo": "attack_pistol", "armor": "—", "card": "cast_release",
    "table": "—", "book": "cast_book",
}

CSS = """
*{box-sizing:border-box}
body{margin:0;background:#0f1117;color:#e8ecf4;font:15px/1.45 -apple-system,'Segoe UI',Roboto,Arial,sans-serif}
.wrap{max-width:1180px;margin:0 auto;padding:28px 20px 60px}
h1{font-size:30px;margin:0 0 6px;letter-spacing:.2px}
.sub{color:#93a0b8;margin:0 0 26px;font-size:14px}
h2{font-size:20px;margin:34px 0 14px;padding-bottom:8px;border-bottom:1px solid #232838}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(215px,1fr));gap:14px}
.card{background:#151924;border:1px solid #232838;border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.card img{width:100%;aspect-ratio:120/140;object-fit:contain;background:radial-gradient(circle at 50% 30%,#1c2230,#11151e);display:block}
.meta{padding:9px 11px 12px}
.name{font-weight:600;font-size:14px;color:#ffd666;font-family:ui-monospace,Menlo,Consolas,monospace}
.desc{font-size:12.5px;color:#9dabc2;margin-top:4px}
.badges{margin-top:7px;display:flex;gap:6px;flex-wrap:wrap}
.b{font-size:11px;padding:2px 7px;border-radius:999px;background:#1f2636;color:#8fa0bd;border:1px solid #2a3245}
.b.loop{background:#1d2a22;color:#8fd6a5;border-color:#2a4034}
table{border-collapse:collapse;width:100%;font-size:13.5px;margin-top:8px}
th,td{border-bottom:1px solid #202634;padding:7px 9px;text-align:left}
th{color:#8fa0bd;font-weight:500;font-size:12.5px;text-transform:uppercase;letter-spacing:.4px}
td code{color:#ffd666;font-family:ui-monospace,Menlo,Consolas,monospace}
.foot{margin-top:34px;color:#6d7a92;font-size:12.5px}
"""


def b64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("ascii")


def main():
    meta = json.load(open(os.path.join(PROJ, "player_anims.json"), encoding="utf-8"))
    idx = json.load(open(os.path.join(PROJ, "index.json"), encoding="utf-8"))
    models = idx["models"] if isinstance(idx, dict) and "models" in idx else idx
    cats = {}
    for m in models:
        cats.setdefault(m.get("category", "?"), 0)
        cats[m.get("category", "?")] += 1

    anims = meta["animations"]
    attacks = [a for a in anims if a["kind"] == "attack"]
    casts = [a for a in anims if a["kind"] in ("cast", "loop")]

    def cards(lst):
        out = []
        for a in lst:
            gif = os.path.join(PREV, "gif", a["name"] + ".gif")
            data = b64(gif) if os.path.exists(gif) else ""
            badges = [f'<span class="b">{a["length_ticks"]} тиков</span>',
                      f'<span class="b">{a["length_ticks"] * 0.05:.1f} с</span>']
            if a["kind"] == "loop":
                badges.append('<span class="b loop">loop</span>')
            out.append(f'''<div class="card"><img src="data:image/gif;base64,{data}" alt="{a["name"]}">
<div class="meta"><div class="name">{a["name"]}</div><div class="desc">{a["description"]}</div>
<div class="badges">{"".join(badges)}</div></div></div>''')
        return "\n".join(out)

    rows = []
    for c, n in sorted(cats.items(), key=lambda x: (-x[1], x[0])):
        rows.append(f"<tr><td><code>{c}</code></td><td>{n}</td><td><code>{CAT_ANIM.get(c, '—')}</code></td></tr>")

    html = f"""<!doctype html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Glory anim · PlayerAnimator</title><style>{CSS}</style></head><body><div class="wrap">
<h1>Glory anim · анимации игрока</h1>
<p class="sub">PlayerAnimator (KosmX) 1.21.x · {len(anims)} анимаций: {len(attacks)} атак по типам оружия + {len(casts)} кастов заклинаний ·
файлы в assets/gloryanim/player_animations/ · id = <code>gloryanim:&lt;name&gt;</code></p>

<h2>Атаки</h2>
<div class="grid">
{cards(attacks)}
</div>

<h2>Касты заклинаний</h2>
<div class="grid">
{cards(casts)}
</div>

<h2>Категория модели → анимация</h2>
<table><thead><tr><th>категория (index.json)</th><th>моделей</th><th>анимация</th></tr></thead>
<tbody>
{"".join(rows)}
</tbody></table>

<p class="foot">Превью — раскадровка собственного «коробочного» человечка (ванильные пропорции HumanoidModel 1.21.1,
плоская иерархия частей). Смотрите GIF: движение читается по рукам; оружие в превью — условная полоска в кисти.
Точные данные анимаций — <code>glory-anim/player_anims.json</code>.</p>
</div></body></html>"""

    out = os.path.join(PREV, "lookbook.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(out, len(html) // 1024, "KB")


if __name__ == "__main__":
    main()
